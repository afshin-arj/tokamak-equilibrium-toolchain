"""Install pinned dependencies from deps.lock.yaml.

© 2026 Afshin Arjhangmehr
"""
from __future__ import annotations
import argparse, subprocess
from pathlib import Path
from typing import Any
import yaml

LOCK = Path("deps.lock.yaml")

def _run(cmd: list[str]) -> None:
    subprocess.check_call(cmd)

def load_lock() -> dict[str, Any]:
    return yaml.safe_load(LOCK.read_text(encoding="utf-8"))

def install_pypi(lock: dict[str, Any]) -> None:
    for name, spec in lock.get("pypi", {}).items():
        _run(["python", "-m", "pip", "install", f"{name}{spec}"])

def install_vendor() -> None:
    for d in [Path("vendor/freegsnke"), Path("vendor/gsfit")]:
        if (d/"pyproject.toml").exists() or (d/"setup.py").exists():
            _run(["python", "-m", "pip", "install", "-e", str(d)])
    print("Vendor deps installed (where applicable). RT-GSFit may require separate steps.")

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["pypi","vendor"], required=True)
    args = ap.parse_args()
    lock = load_lock()
    install_pypi(lock) if args.mode=="pypi" else install_vendor()

if __name__ == "__main__":
    main()
