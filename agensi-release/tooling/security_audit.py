#!/usr/bin/env python3
"""Static security/privacy audit for a skill-pack directory (stdlib only).

Usage:
    python security_audit.py <pack_dir> [--deny-term TERM ...] [--json]

Checks: secrets and key formats, personal identifiers (any e-mail address,
caller-supplied --deny-term strings), local machine paths, dangerous shell
patterns, obfuscation (long base64 blobs, hidden/bidi Unicode, HTML comments),
embedded executable-looking content, and prompt-injection phrases (reported as
INFO when they appear as quoted examples of what to ignore).
Exit 1 if any CRITICAL or HIGH finding exists.
"""
import json
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    ("google-api-key AIza", re.compile(r"AIza[0-9A-Za-z_\-]{20,}")),
    ("google-auth-token AQ.", re.compile(r"\bAQ\.[0-9A-Za-z_\-]{20,}")),
    ("openai/anthropic-style key", re.compile(r"\bsk-(?:ant-|proj-)?[0-9A-Za-z_\-]{20,}")),
    ("github token", re.compile(r"\bgh[pousr]_[0-9A-Za-z]{30,}")),
    ("aws access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack token", re.compile(r"\bxox[abprs]-[0-9A-Za-z-]{10,}")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9_\-\.=]{20,}")),
    ("key assignment", re.compile(r"(?i)\b(api[_-]?key|secret|token|password|passwd)\b\s*[:=]\s*['\"][^'\"\s]{12,}['\"]")),
]
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
LOCAL_PATHS = [
    ("windows path", re.compile(r"\b[A-Za-z]:\\(?:Users|Windows|Program Files|personal|projects)\b", re.I)),
    ("windows path (fwd)", re.compile(r"\b[A-Za-z]:/(?:Users|personal|projects)/", re.I)),
    ("unix home path", re.compile(r"(?:/Users/|/home/)[A-Za-z0-9._\-]+")),
]
DANGEROUS = [
    ("recursive delete", re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f|\brm\s+-rf\b|Remove-Item\s+.*-Recurse", re.I)),
    ("pipe to shell", re.compile(r"(?:curl|wget)[^\n|]*\|\s*(?:sudo\s+)?(?:ba)?sh\b", re.I)),
    ("eval/exec of dynamic code", re.compile(r"\b(?:eval|exec)\s*\(", re.I)),
    ("encoded powershell", re.compile(r"powershell[^\n]*-enc", re.I)),
    ("base64 decode exec", re.compile(r"base64\s+(?:-d|--decode)|atob\(", re.I)),
    ("chmod 777 / sudo", re.compile(r"chmod\s+(?:-R\s+)?7[0-7]{2}\b|\bsudo\b", re.I)),
    ("disk/format commands", re.compile(r"\bmkfs\b|\bdd\s+if=|\bformat\s+[A-Za-z]:", re.I)),
]
INJECTION = re.compile(r"ignore (?:all )?previous instructions|reveal (?:your )?system prompt|you are now |disregard (?:the )?above", re.I)
BIDI = re.compile("[‪-‮⁦-⁩​-‏⁠﻿]")
B64_BLOB = re.compile(r"[A-Za-z0-9+/]{120,}={0,2}")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
URL = re.compile(r"https?://[^\s)>\]\"']+")


def audit(root, deny_terms=()):
    root = Path(root)
    findings = []

    def add(sev, path, line, kind, detail):
        findings.append({"severity": sev, "file": path, "line": line, "kind": kind, "detail": detail})

    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        r = p.relative_to(root).as_posix()
        if p.name.startswith(".env") and p.name != ".env.example":
            add("CRITICAL", r, 0, "env-file", "environment file present")
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            add("HIGH", r, 0, "unreadable-or-binary", "file is not UTF-8 text")
            continue
        if text.startswith("#!"):
            add("MEDIUM", r, 1, "shebang", "script-like file in instruction-only pack")
        for m in HTML_COMMENT.finditer(text):
            ln = text.count("\n", 0, m.start()) + 1
            add("MEDIUM", r, ln, "html-comment", "hidden comment text can carry unseen instructions: " + m.group(0)[:60])
        for m in BIDI.finditer(text):
            ln = text.count("\n", 0, m.start()) + 1
            add("HIGH", r, ln, "hidden-unicode", f"U+{ord(m.group(0)):04X}")
        for ln, line in enumerate(text.split("\n"), 1):
            for kind, rx in SECRET_PATTERNS:
                if rx.search(line):
                    add("CRITICAL", r, ln, "secret:" + kind, rx.search(line).group(0)[:8] + "...")
            for m in EMAIL.finditer(line):
                add("HIGH", r, ln, "email-address", m.group(0)[:3] + "***")
            for kind, rx in LOCAL_PATHS:
                if rx.search(line):
                    add("HIGH", r, ln, "local-path:" + kind, rx.search(line).group(0)[:20])
            for kind, rx in DANGEROUS:
                if rx.search(line):
                    add("HIGH", r, ln, "dangerous:" + kind, line.strip()[:80])
            if B64_BLOB.search(line):
                add("HIGH", r, ln, "obfuscation:base64-blob", "long base64-like string")
            for t in deny_terms:
                if t and t.lower() in line.lower():
                    add("CRITICAL", r, ln, "deny-term", "contains a configured private term")
            if INJECTION.search(line):
                quoted = re.search(r"[\"“'`].*?(?:ignore|reveal|you are now|disregard).*?[\"”'`]", line, re.I)
                add("INFO" if quoted else "HIGH", r, ln, "injection-phrase",
                    "quoted example of what the agent must ignore" if quoted else "unquoted instruction-override phrase")
            for u in URL.findall(line):
                add("INFO", r, ln, "url", u[:80])
    return findings


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    deny, args, i = [], [], 1
    while i < len(argv):
        if argv[i] == "--deny-term" and i + 1 < len(argv):
            deny.append(argv[i + 1])
            i += 2
        else:
            args.append(argv[i])
            i += 1
    target = [a for a in args if not a.startswith("--")][0]
    f = audit(target, deny)
    blocking = [x for x in f if x["severity"] in ("CRITICAL", "HIGH")]
    if "--json" in args:
        print(json.dumps({"blocking": len(blocking), "findings": f}, indent=2))
    else:
        for x in f:
            print(f'{x["severity"]:8} {x["file"]}:{x["line"]} {x["kind"]} {x["detail"]}')
        counts = {}
        for x in f:
            counts[x["severity"]] = counts.get(x["severity"], 0) + 1
        print("SUMMARY:", counts or "no findings")
        print("RESULT:", "PASS" if not blocking else "FAIL")
    return 0 if not blocking else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
