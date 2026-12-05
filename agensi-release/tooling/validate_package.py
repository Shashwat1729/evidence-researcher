#!/usr/bin/env python3
"""Validate an Agensi skill-pack directory or ZIP. Python standard library only.

Usage:
    python validate_package.py <pack_dir_or_zip> [--json]

Exit code 0 = no errors; 1 = errors found. Warnings never fail the run.
Limits mirror the Agensi packaging docs (checked 2026-11-18):
50 MB zip, 1000 files, 50 skills/pack, no executables/node_modules/venvs,
200 non-SKILL text files and 6M characters are what a buyer's agent receives.
"""
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path

MAX_ZIP_BYTES = 50 * 1024 * 1024
MAX_FILES = 1000
MAX_SKILLS = 50
MAX_OTHER_TEXT_FILES = 200
MAX_TOTAL_CHARS = 6_000_000
MAX_NAME = 60
MAX_SUMMARY = 300
BLOCKED_EXT = {".exe", ".dll", ".so", ".dylib", ".bin", ".app", ".dmg", ".msi", ".deb",
               ".rpm", ".wasm", ".class", ".jar", ".war", ".pyc", ".pyo"}
BLOCKED_DIRS = {"node_modules", "site-packages", "__pycache__", ".git", "__MACOSX",
                ".venv", "venv", "env", ".idea", ".vscode"}
BLOCKED_NAMES = {".DS_Store", ".env", "Thumbs.db"}
# Policy for THIS product (stricter than Agensi): instruction-only pack.
ALLOWED_TEXT_EXT = {".md"}
KNOWN_FIELDS = {"name", "description", "summary", "version", "tags", "keywords",
                "use_cases", "docs_url"}
LIST_FIELDS = {"tags", "keywords", "use_cases"}
REF_RE = re.compile(r"`((?:shared|templates|references)/[A-Za-z0-9_./-]+\.md)`")
MDLINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


class Report:
    def __init__(self):
        self.errors, self.warnings, self.info = [], [], []

    def err(self, m): self.errors.append(m)
    def warn(self, m): self.warnings.append(m)
    def note(self, m): self.info.append(m)

    def as_dict(self):
        return {"errors": self.errors, "warnings": self.warnings, "info": self.info,
                "ok": not self.errors}


def parse_frontmatter(text):
    """Parse the YAML subset used here: scalars (plain/quoted) and '- item' lists."""
    if text.startswith("﻿"):
        raise ValueError("BOM at start of file")
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("file must start with '---'")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        raise ValueError("frontmatter is not closed with '---'")
    data, key = {}, None
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", raw)
        if m and not raw.startswith((" ", "\t")):
            key, val = m.group(1), m.group(2).strip()
            if key in data:
                raise ValueError(f"duplicate key '{key}'")
            if val == "":
                data[key] = []
            else:
                data[key] = _scalar(val, key)
        elif re.match(r"^\s+-\s+", raw) and key is not None and isinstance(data.get(key), list):
            data[key].append(_scalar(re.sub(r"^\s+-\s+", "", raw).strip(), key))
        else:
            raise ValueError(f"unparseable line: {raw!r}")
    body = "\n".join(lines[end + 1:])
    return data, body


def _scalar(val, key):
    if val[:1] in "\"'":
        q = val[0]
        if len(val) < 2 or val[-1] != q:
            raise ValueError(f"unterminated quoted value for '{key}'")
        inner = val[1:-1]
        if q == '"':
            if re.search(r'(?<!\\)"', inner):
                raise ValueError(f"unescaped quote inside value for '{key}'")
            inner = inner.replace('\\"', '"')
        return inner
    if re.search(r":\s", val) or val.startswith(("[", "{", "&", "*", "!", "|", ">", "%", "@", "`")):
        raise ValueError(f"unquoted value for '{key}' contains YAML-special characters; quote it")
    return val


def collect_files(root):
    files = []
    for p in sorted(root.rglob("*")):
        if p.is_file():
            files.append(p)
    return files


def validate_tree(root, rep=None, zip_size=None):
    rep = rep or Report()
    root = Path(root)
    files = collect_files(root)
    rel = {p: p.relative_to(root).as_posix() for p in files}
    rep.note(f"{len(files)} files")
    if len(files) > MAX_FILES:
        rep.err(f"file count {len(files)} exceeds {MAX_FILES}")
    if zip_size is not None and zip_size > MAX_ZIP_BYTES:
        rep.err(f"zip size {zip_size} exceeds {MAX_ZIP_BYTES}")

    total_chars = 0
    other_text = 0
    for p in files:
        r = rel[p]
        parts = set(r.split("/"))
        if parts & BLOCKED_DIRS:
            rep.err(f"prohibited directory in path: {r}")
        if p.name in BLOCKED_NAMES or (p.name.startswith(".env") and p.name != ".env.example"):
            rep.err(f"prohibited file: {r}")
        if p.name.startswith("._"):
            rep.warn(f"mac resource file: {r}")
        ext = p.suffix.lower()
        if ext in BLOCKED_EXT:
            rep.err(f"blocked file type {ext}: {r}")
        elif ext not in ALLOWED_TEXT_EXT:
            rep.err(f"not an allowed file type for this pack (instruction-only, .md): {r}")
        try:
            raw = p.read_bytes()
        except OSError as e:
            rep.err(f"unreadable {r}: {e}")
            continue
        if b"\x00" in raw:
            rep.err(f"binary content (NUL byte): {r}")
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            rep.err(f"not valid UTF-8: {r}")
            continue
        if "\r" in text:
            rep.err(f"CRLF/CR line endings (use LF for reproducible builds): {r}")
        if text.startswith("﻿"):
            rep.err(f"UTF-8 BOM: {r}")
        total_chars += len(text)
        if p.name != "SKILL.md":
            other_text += 1
    if other_text > MAX_OTHER_TEXT_FILES:
        rep.err(f"{other_text} non-SKILL text files; a buyer's agent receives at most {MAX_OTHER_TEXT_FILES}")
    if total_chars > MAX_TOTAL_CHARS:
        rep.err(f"{total_chars} characters exceeds {MAX_TOTAL_CHARS} per-listing delivery limit")
    rep.note(f"{total_chars} characters in {len(files)} files")

    # README / pack name
    readme = root / "README.md"
    if not readme.exists():
        rep.err("missing top-level README.md (its '# ' heading becomes the pack name)")
    else:
        m = re.search(r"^# (.+)$", readme.read_text(encoding="utf-8"), re.M)
        if not m:
            rep.err("README.md has no top-level '# ' heading")
        else:
            rep.note(f"pack name from README: {m.group(1).strip()}")
            if len(m.group(1).strip()) > MAX_NAME:
                rep.err("pack name longer than 60 characters")

    # SKILL.md files
    skills = [p for p in files if p.name == "SKILL.md"]
    wrong_case = [rel[p] for p in files if p.name.lower() == "skill.md" and p.name != "SKILL.md"]
    for w in wrong_case:
        rep.err(f"skill file must be named exactly SKILL.md: {w}")
    if not skills:
        rep.err("no SKILL.md found")
    if len(skills) > MAX_SKILLS:
        rep.err(f"{len(skills)} skills exceeds {MAX_SKILLS}")
    names = {}
    for sp in skills:
        r = rel[sp]
        try:
            fm, body = parse_frontmatter(sp.read_text(encoding="utf-8"))
        except ValueError as e:
            rep.err(f"{r}: invalid frontmatter: {e}")
            continue
        for k in fm:
            if k not in KNOWN_FIELDS:
                rep.warn(f"{r}: unknown frontmatter field '{k}'")
        name = fm.get("name")
        desc = fm.get("description")
        if not isinstance(name, str) or not name.strip():
            rep.err(f"{r}: missing/empty 'name'")
        else:
            if len(name) > MAX_NAME:
                rep.err(f"{r}: name longer than {MAX_NAME} characters")
            key = name.strip().lower()
            if key in names:
                rep.err(f"{r}: duplicate skill name '{name}' (also {names[key]})")
            names[key] = r
        if not isinstance(desc, str) or len(desc.strip()) < 40:
            rep.err(f"{r}: missing or too-short 'description' (agents choose skills from it)")
        elif len(desc) > 600:
            rep.warn(f"{r}: description is {len(desc)} chars; long descriptions cost context in every pack listing")
        summ = fm.get("summary")
        if summ is None:
            rep.warn(f"{r}: no 'summary'")
        elif not isinstance(summ, str) or len(summ) > MAX_SUMMARY:
            rep.err(f"{r}: summary must be a string of at most {MAX_SUMMARY} characters")
        ver = fm.get("version")
        if ver is not None and not re.fullmatch(r"\d+\.\d+\.\d+", str(ver)):
            rep.err(f"{r}: version '{ver}' is not semver x.y.z")
        for lf in LIST_FIELDS:
            v = fm.get(lf)
            if v is None:
                rep.warn(f"{r}: no '{lf}'")
            elif not isinstance(v, list) or not v or any(not isinstance(i, str) or not i.strip() for i in v):
                rep.err(f"{r}: '{lf}' must be a non-empty list of non-empty strings")
        if not re.search(r"^Requires\b", body, re.M):
            rep.warn(f"{r}: no 'Requires' line in body (Agensi surfaces required tools)")
        for needed in ("When to activate", "When NOT to activate"):
            if needed.lower() not in body.lower():
                rep.err(f"{r}: body lacks section '{needed}'")
        if "limitations" not in body.lower():
            rep.err(f"{r}: body lacks a limitations section")
        if "Core rules" not in body:
            rep.err(f"{r}: body lacks inline 'Core rules' (skill must be safe if shared files are not loaded)")
        # internal refs: shared/... resolves at pack root, others in skill dir
        skill_dir = sp.parent
        for ref in sorted(set(REF_RE.findall(body))):
            target = (root / ref) if ref.startswith("shared/") else (skill_dir / ref)
            if not target.exists():
                rep.err(f"{r}: references missing file '{ref}'")
        rep.note(f"skill ok-parsed: {name!r} ({r})")

    # markdown links in all files
    for p in files:
        if p.suffix.lower() != ".md":
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for link in MDLINK_RE.findall(text):
            if re.match(r"^(https?:|mailto:|#)", link):
                if link.startswith("http"):
                    rep.warn(f"{rel[p]}: external link {link} (untestable offline; verify manually)")
                continue
            tgt = (p.parent / link.split("#")[0]).resolve()
            if not tgt.exists():
                rep.err(f"{rel[p]}: broken relative link {link}")
    # every shared file referenced somewhere?
    all_text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in files if p.suffix == ".md")
    for p in files:
        r = rel[p]
        if r.startswith("shared/") and r not in all_text:
            rep.warn(f"{r}: shared file never referenced by path (unnecessary file?)")
    return rep


def validate_zip(zip_path, rep=None):
    rep = rep or Report()
    zp = Path(zip_path)
    if not zp.exists():
        rep.err(f"zip not found: {zp}")
        return rep
    try:
        zf = zipfile.ZipFile(zp)
    except zipfile.BadZipFile as e:
        rep.err(f"damaged zip: {e}")
        return rep
    with zf:
        bad = zf.testzip()
        if bad:
            rep.err(f"corrupt member: {bad}")
        seen = set()
        for info in zf.infolist():
            n = info.filename
            if n in seen:
                rep.err(f"duplicate entry: {n}")
            seen.add(n)
            if n.startswith("/") or ".." in n.split("/") or "\\" in n or re.match(r"^[A-Za-z]:", n):
                rep.err(f"unsafe path in zip: {n}")
            if info.is_dir():
                continue
            mode = (info.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                rep.err(f"symlink in zip: {n}")
            if (info.external_attr >> 16) & 0o111:
                rep.warn(f"executable permission bit on {n}")
        with tempfile.TemporaryDirectory() as td:
            zf.extractall(td)
            validate_tree(td, rep, zip_size=zp.stat().st_size)
    return rep


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    target = Path(argv[1])
    rep = validate_zip(target) if target.is_file() else validate_tree(target)
    if "--json" in argv:
        print(json.dumps(rep.as_dict(), indent=2))
    else:
        for tag, items in (("ERROR", rep.errors), ("WARN", rep.warnings), ("INFO", rep.info)):
            for m in items:
                print(f"{tag}: {m}")
        print("RESULT:", "PASS" if not rep.errors else "FAIL")
    return 0 if not rep.errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
