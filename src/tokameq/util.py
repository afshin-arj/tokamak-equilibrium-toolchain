"""Utilities. © 2026 Afshin Arjhangmehr"""
from __future__ import annotations
import hashlib
from pathlib import Path
from typing import Iterable

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")

def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)

def hash_manifest(paths: Iterable[Path]) -> str:
    items = [(str(p.as_posix()), sha256_file(p)) for p in sorted(paths, key=lambda x: x.as_posix())]
    return "\n".join([f"{d}  {n}".format(d=digest, n=name) for name, digest in items]) + ("\n" if items else "")
