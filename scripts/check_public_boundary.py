"""Defence in depth for this public synthetic research repo (not a DLP product)."""
from pathlib import Path
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_PARTS = {"private", "local-results", "customer-data", "client-data",
                   "raw-evidence", "employee-data", "credentials", "secrets"}
FORBIDDEN_SUFFIX = {".pem", ".key", ".p12", ".pfx", ".sqlite", ".sqlite3", ".db",
                    ".parquet", ".xlsx", ".csv"}
TOKEN_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{30,}"),
    re.compile(r"AKIA[A-Z0-9]{16}"),
    re.compile(r"sk-[A-Za-z0-9_-]{30,}"),
]
def admitted(paths):
    return [p for p in paths if not ({"__pycache__", ".git"} & set(p.parts))]
def paths():
    if (ROOT / ".git").exists():
        raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        return admitted([Path(x.decode()) for x in raw.split(b"\0") if x])
    return admitted([p.relative_to(ROOT) for p in ROOT.rglob("*") if p.is_file() or p.is_symlink()])
def violations(files):
    errors = []
    for rel in files:
        target = ROOT / rel
        if (FORBIDDEN_PARTS & set(rel.parts) or rel.suffix.lower() in FORBIDDEN_SUFFIX
                or rel.name == ".env" or rel.name.startswith(".env.") or target.is_symlink()):
            errors.append(f"forbidden path: {rel}")
            continue
        if target.is_file() and rel != Path("scripts/check_public_boundary.py"):
            try:
                text = target.read_text(encoding="utf-8")
            except UnicodeError:
                errors.append(f"unreviewed binary: {rel}")
                continue
            if any(pattern.search(text) for pattern in TOKEN_PATTERNS):
                errors.append(f"possible credential signature: {rel}")
        if rel.parts[:1] == ("results",) and rel.name == "summary.json":
            try:
                summary = json.loads(target.read_text())
                if any(summary.get(f"real_{x}_trials") != 0 for x in ("human", "model", "enterprise")):
                    errors.append(f"non-synthetic result summary: {rel}")
            except (OSError, ValueError):
                errors.append(f"invalid result summary: {rel}")
    return errors
if __name__ == "__main__":
    errors = violations(paths())
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print("PASS public path/credential signature/synthetic summary guard (not DLP or authorization proof)")
