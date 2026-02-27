"""Config schemas. © 2026 Afshin Arjhangmehr"""
from __future__ import annotations
from pathlib import Path
from typing import Literal
import yaml
from pydantic import BaseModel, Field, ValidationError

class CoilSetConfig(BaseModel):
    format: Literal["csv"] = "csv"
    path: Path

class MachineConfig(BaseModel):
    name: str
    major_radius_m: float = Field(..., gt=0)
    minor_radius_m: float = Field(..., gt=0)
    elongation_kappa_ref: float = Field(1.8, gt=0)
    triangularity_delta_ref: float = Field(0.4, ge=-1, le=1)
    coils: CoilSetConfig

class SensorConfig(BaseModel):
    name: str
    format: Literal["csv"] = "csv"
    path: Path

class SynthRunConfig(BaseModel):
    seed: int = 1
    n_cases: int = Field(128, gt=0)
    noise_sigma: float = Field(1e-4, ge=0)

def load_yaml_model(path: Path, model_type: type[BaseModel]) -> BaseModel:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    try:
        return model_type.model_validate(data)
    except ValidationError as e:
        raise ValueError(f"Config validation failed for {path}:\n{e}") from e
