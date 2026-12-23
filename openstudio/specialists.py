"""Explicit, pinned specialist source installation and local composition adapter."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "specialists.json").read_text(encoding="utf-8"))
HOME = Path(os.environ.get("OPENSTUDIO_SPECIALISTS_DIR", str(Path.home() / ".openstudio" / "specialists")))

def run(args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)

def source(role):
    return HOME / role / CATALOG[role]["sha"]

def install(role):
    item = CATALOG[role]
    if item["status"] != "eligible":
        raise RuntimeError(f"{role}: {item['status']}; see specialists.json")
    path = source(role)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "init", str(path)])
        run(["git", "-C", str(path), "remote", "add", "origin", "https://github.com/" + item["repo"] + ".git"])
        run(["git", "-C", str(path), "fetch", "--depth", "1", "origin", item["sha"]])
        run(["git", "-C", str(path), "checkout", "--detach", "FETCH_HEAD"])
    actual = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    if actual != item["sha"]:
        raise RuntimeError("Source revision mismatch")
    return path

def compose(spec):
    path = source("composition")
    exe = path / ".venv" / ("Scripts/yao.exe" if os.name == "nt" else "bin/yao")
    if not exe.is_file():
        raise RuntimeError("Install YouAndOrchestra into its own environment first.")
    return run([str(exe), "compose", str(Path(spec).resolve())], cwd=path)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    i = sub.add_parser("fetch"); i.add_argument("role", choices=CATALOG)
    c = sub.add_parser("compose"); c.add_argument("spec")
    a = p.parse_args()
    if a.command == "status":
        print(json.dumps({k: {**v, "source_present": (source(k) / ".git").is_dir()} for k,v in CATALOG.items()}, indent=2))
    elif a.command == "fetch":
        print(install(a.role))
    else:
        compose(a.spec)

if __name__ == "__main__":
    main()
