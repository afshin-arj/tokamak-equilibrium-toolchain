"""Synthetic dataset. © 2026 Afshin Arjhangmehr"""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
import numpy as np
from ..config import MachineConfig, SensorConfig, SynthRunConfig
from ..evidence import write_manifest, write_run_json
from ..util import ensure_dir

def generate(out_dir: Path, machine: MachineConfig, sensors: SensorConfig, run: SynthRunConfig, backend: Any) -> None:
    ensure_dir(out_dir)
    rng = np.random.default_rng(run.seed)

    write_run_json(out_dir, {"machine": machine.model_dump(mode="json"), "sensors": sensors.model_dump(mode="json"), "synth": run.model_dump(mode="json")})

    cases, sigs, bnds = [], [], []
    for k in range(run.n_cases):
        case = {"case_id": k, "ip_MA": float(rng.uniform(0.2, 1.0)), "kappa": float(rng.uniform(1.2, 2.8)), "R0_m": machine.major_radius_m, "a_m": machine.minor_radius_m}
        eq = backend.solve(case)
        # ultra-simple synthetic magnetics proxy
        y = np.mean(eq.boundary_RZ_m, axis=0)
        sig = np.asarray([y[0], y[1]]) + rng.normal(0.0, run.noise_sigma, size=(2,))
        cases.append(case); sigs.append(sig); bnds.append(eq.boundary_RZ_m)

    np.save(out_dir/"signals.npy", np.stack(sigs,0))
    np.save(out_dir/"truth_boundary.npy", np.stack(bnds,0))
    (out_dir/"cases.json").write_text(json.dumps(cases, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    write_manifest(out_dir)
