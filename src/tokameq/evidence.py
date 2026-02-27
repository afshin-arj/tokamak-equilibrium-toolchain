"""Evidence packs. © 2026 Afshin Arjhangmehr"""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .util import ensure_dir, hash_manifest, write_text

def write_run_json(out_dir: Path, run_obj: dict[str, Any]) -> Path:
    ensure_dir(out_dir)
    p = out_dir / "run.json"
    write_text(p, json.dumps(run_obj, indent=2, sort_keys=True) + "\n")
    return p

def write_manifest(out_dir: Path) -> Path:
    files = [p for p in out_dir.rglob("*") if p.is_file() and p.name != "manifest.sha256"]
    p = out_dir / "manifest.sha256"
    write_text(p, hash_manifest(files))
    return p
