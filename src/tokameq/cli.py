"""CLI. © 2026 Afshin Arjhangmehr"""
from __future__ import annotations
import argparse
from pathlib import Path
from rich.console import Console
from .config import MachineConfig, SensorConfig, SynthRunConfig, load_yaml_model
from .synth.generate import generate
from .backends.freegsnke_backend import FreeGSNKEBackend

console = Console()

def main() -> None:
    ap = argparse.ArgumentParser(prog="tokameq")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ps = sub.add_parser("synth")
    ps.add_argument("--machine", required=True)
    ps.add_argument("--sensors", required=True)
    ps.add_argument("--run-cfg", required=True)
    ps.add_argument("--out", required=True)
    a = ap.parse_args()

    if a.cmd == "synth":
        m = load_yaml_model(Path(a.machine), MachineConfig)  # type: ignore[arg-type]
        s = load_yaml_model(Path(a.sensors), SensorConfig)    # type: ignore[arg-type]
        r = load_yaml_model(Path(a.run_cfg), SynthRunConfig)  # type: ignore[arg-type]
        generate(Path(a.out), m, s, r, FreeGSNKEBackend())
        console.print("[green]synth done[/green]")
