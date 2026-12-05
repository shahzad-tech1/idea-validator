"""
Verdict Engine configuration — loaded from YAML / K8s ConfigMap at runtime.
Defaults here match the Description Section 5 and worked example (Sec 5.4).
"""
from __future__ import annotations

import os
from pathlib import Path

import yaml
from pydantic import BaseModel, model_validator


class WeightPreset(BaseModel):
    demand_pain: float
    competition: float
    differentiation: float
    feasibility: float
    risk: float
    learning: float


class VerdictConfig(BaseModel):
    t_go: float = 70.0
    t_no: float = 50.0
    floor: float = 1.5
    floor_dimensions: int = 5
    confidence_threshold: float = 0.5
    min_sources: int = 5
    min_evidence_sources: int = 3
    min_evidence_platforms: int = 2
    challenge_score_penalty: float = 0.5
    challenge_max_penalty: float = 1.0
    challenge_confidence_penalty: float = 0.1
    sensitivity_weight_pct: float = 0.20
    sensitivity_score_delta: float = 1.0
    presets: dict[str, WeightPreset] = {
        "startup": WeightPreset(
            demand_pain=25, competition=20, differentiation=20, feasibility=15,
            risk=15, learning=5
        ),
        "portfolio": WeightPreset(
            demand_pain=15, competition=15, differentiation=15, feasibility=25,
            risk=10, learning=20
        ),
        "course_project": WeightPreset(
            demand_pain=10, competition=10, differentiation=15, feasibility=35,
            risk=10, learning=20
        ),
    }

    @model_validator(mode="after")
    def validate_rules(self) -> "VerdictConfig":
        if not 0 <= self.t_no <= self.t_go <= 100:
            raise ValueError("thresholds must satisfy 0 <= t_no <= t_go <= 100")
        if self.floor < 0 or self.floor > 5 or self.min_evidence_sources < 1:
            raise ValueError("invalid floor or evidence threshold")
        for name, preset in self.presets.items():
            if abs(sum(preset.model_dump().values()) - 100) > 1e-6:
                raise ValueError(f"weights for {name} must sum to 100")
        return self


_CFG: VerdictConfig | None = None


def get_config() -> VerdictConfig:
    global _CFG
    if _CFG is not None:
        return _CFG
    cfg_path = os.environ.get("VERDICT_CONFIG_PATH", "")
    if cfg_path and Path(cfg_path).exists():
        raw = yaml.safe_load(Path(cfg_path).read_text())
        _CFG = VerdictConfig(**raw)
    else:
        _CFG = VerdictConfig()
    return _CFG
