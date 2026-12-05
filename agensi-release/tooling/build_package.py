#!/usr/bin/env python3
"""Reproducible Agensi package build (Python standard library only).

Usage (from anywhere):
    python build_package.py [--pack ../pack] [--out ../dist] [--reports ../reports]

Pipeline:
 1. validate the pack source tree          (validate_package.validate_tree)
 2. security/privacy audit                  (security_audit.audit)
 3. assert every EXPECTED essential file is present (fail loudly, never skip)
 4. refuse to build if the tree contains prohibited files (nothing is silently omitted)
 5. write a deterministic ZIP twice and require identical SHA-256
 6. reopen the ZIP, validate it independently in a fresh temp dir
 7. verify the ZIP contents equal the source tree byte for byte
 8. write manifest.json, <zip>.sha256 and reports/package_validation_report.md
Exit code 0 only if every stage passes.
"""
import hashlib
import json
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import security_audit  # noqa: E402
import validate_package  # noqa: E402

ZIP_NAME = "evidence-research-suite-v{version}.zip"
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
DENY_TERMS = ["shash", "bajpai", "gmail.com", "evidence-researcher\\", "D:\\personal"]
EXPECTED = [
    "README.md",
    "shared/evidence-evaluation.md",
    "shared/contradiction-taxonomy.md",
    "shared/citation-standards.md",
    "shared/research-method.md",
    "shared/report-standards.md",
    "skills/evidence-researcher/SKILL.md",
    "skills/evidence-researcher/templates/research-report.md",
    "skills/evidence-researcher/templates/research-plan.md",
    "skills/evidence-researcher/templates/evidence-dossier.md",
    "skills/claim-fact-checker/SKILL.md",
    "skills/claim-fact-checker/templates/claim-verdict-table.md",
    "skills/contradiction-provenance-tracer/SKILL.md",
    "skills/contradiction-provenance-tracer/templates/contradiction-register.md",
    "skills/research-report-auditor/SKILL.md",
    "skills/research-report-auditor/templates/audit-report.md",
]


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    return sha256_bytes(Path(p).read_bytes())


def write_zip(pack, dest):
    files = sorted(p for p in pack.rglob("*") if p.is_file())
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in files:
            rel = p.relative_to(pack).as_posix()
            zi = zipfile.ZipInfo(rel, date_time=FIXED_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 3  # unix; keeps attrs stable across OSes
            zi.external_attr = (0o100644 & 0xFFFF) << 16
            zf.writestr(zi, p.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return [p.relative_to(pack).as_posix() for p in files]


def skill_version(pack):
    fm, _ = validate_package.parse_frontmatter(
        (pack / "skills/evidence-researcher/SKILL.md").read_text(encoding="utf-8"))
    return str(fm.get("version", "0.0.0"))


def main(argv):
    def opt(name, default):
        return Path(argv[argv.index(name) + 1]) if name in argv else default
    pack = opt("--pack", HERE.parent / "pack").resolve()
    out = opt("--out", HERE.parent / "dist").resolve()
    reports = opt("--reports", HERE.parent / "reports").resolve()
    out.mkdir(parents=True, exist_ok=True)
    reports.mkdir(parents=True, exist_ok=True)
    log, ok = [], True

    def stage(name, passed, detail=""):
        nonlocal ok
        ok = ok and passed
        log.append((name, passed, detail))
        print(f"[{'PASS' if passed else 'FAIL'}] {name} {detail}")

    # 1. validate source
    rep = validate_package.validate_tree(pack)
    stage("validate source tree", not rep.errors,
          f"({len(rep.errors)} errors, {len(rep.warnings)} warnings)")
    for e in rep.errors:
        print("   ERROR:", e)
    # 2. security audit
    findings = security_audit.audit(pack, DENY_TERMS)
    blocking = [f for f in findings if f["severity"] in ("CRITICAL", "HIGH")]
    stage("security audit", not blocking, f"({len(blocking)} blocking, {len(findings)} total findings)")
    for f in blocking:
        print("   BLOCKING:", f)
    # 3. essentials present
    present = {p.relative_to(pack).as_posix() for p in pack.rglob("*") if p.is_file()}
    missing = [e for e in EXPECTED if e not in present]
    extra = sorted(present - set(EXPECTED))
    stage("essential files present", not missing, f"missing={missing}")
    stage("no unexpected files (nothing silently included)", not extra, f"extra={extra}")
    if not ok:
        write_report(reports, log, rep, findings, None, None, None, None)
        print("BUILD ABORTED: fix the failures above; no ZIP was produced.")
        return 1

    version = skill_version(pack)
    zip_path = out / ZIP_NAME.format(version=version)
    # 5. deterministic double build
    names = write_zip(pack, zip_path)
    h1 = sha256_file(zip_path)
    with tempfile.TemporaryDirectory() as td:
        second = Path(td) / "second.zip"
        write_zip(pack, second)
        h2 = sha256_file(second)
    stage("reproducible (two builds, identical SHA-256)", h1 == h2, f"{h1}")
    # 6. independent validation of the zip
    zrep = validate_package.validate_zip(zip_path)
    stage("validate ZIP independently", not zrep.errors, f"({len(zrep.errors)} errors)")
    for e in zrep.errors:
        print("   ERROR:", e)
    # 7. zip == source
    mism = []
    with zipfile.ZipFile(zip_path) as zf:
        zn = sorted(zf.namelist())
        if zn != sorted(names):
            mism.append("entry list differs from source")
        for n in zn:
            if sha256_bytes(zf.read(n)) != sha256_bytes((pack / n).read_bytes()):
                mism.append(n)
    stage("ZIP content identical to source", not mism, str(mism))
    size = zip_path.stat().st_size
    stage("size within 50 MB and 1000 files", size <= validate_package.MAX_ZIP_BYTES and len(names) <= 1000,
          f"{size} bytes, {len(names)} files")

    # 8. manifest + checksum
    manifest = {
        "package": zip_path.name,
        "version": version,
        "bytes": size,
        "sha256": h1,
        "file_count": len(names),
        "skills": sorted(n for n in names if n.endswith("SKILL.md")),
        "files": [{"path": n, "bytes": (pack / n).stat().st_size,
                   "sha256": sha256_bytes((pack / n).read_bytes())} for n in names],
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    (out / (zip_path.name + ".sha256")).write_text(f"{h1}  {zip_path.name}\n", encoding="utf-8", newline="\n")
    write_report(reports, log, rep, findings, zrep, manifest, h1, size)
    print(f"\nZIP: {zip_path}\nSHA-256: {h1}\nBYTES: {size}\nFILES: {len(names)}")
    print("BUILD", "OK" if ok else "FAILED")
    return 0 if ok else 1


def write_report(reports, log, rep, findings, zrep, manifest, sha, size):
    L = ["# Package Validation Report", "",
         f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} by `tooling/build_package.py`", "",
         "## Stages", "", "| Stage | Result | Detail |", "|---|---|---|"]
    for n, p, d in log:
        L.append(f"| {n} | {'PASS' if p else 'FAIL'} | {d.replace('|', '/')} |")
    if manifest:
        L += ["", "## Artifact", "", f"- File: `{manifest['package']}`", f"- Size: {size} bytes",
              f"- Files: {manifest['file_count']}", f"- SHA-256: `{sha}`",
              f"- Skills: {', '.join(manifest['skills'])}"]
    L += ["", "## Validator warnings (source tree)", ""]
    L += [f"- {w}" for w in rep.warnings] or ["- none"]
    L += ["", "## Security audit findings by severity", ""]
    counts = {}
    for f in findings:
        counts[f["severity"]] = counts.get(f["severity"], 0) + 1
    L.append(f"- {counts if counts else 'none'}")
    nonurl = [f for f in findings if f["severity"] not in ("INFO",) or f["kind"] != "url"]
    for f in nonurl:
        L.append(f"- {f['severity']} {f['file']}:{f['line']} {f['kind']}: {f['detail']}")
    (reports / "package_validation_report.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
