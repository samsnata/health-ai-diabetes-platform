"""Dataset checks, deterministic baseline and proper probabilistic scoring.

Research-only benchmark; synthetic examples are not clinical validation.
"""
from dataclasses import dataclass
from math import exp, isfinite
from statistics import mean

@dataclass(frozen=True)
class PatientFeatures:
    age: float
    bmi: float
    glucose_mg_dl: float

def validate(p: PatientFeatures) -> None:
    if not all(isfinite(x) for x in (p.age, p.bmi, p.glucose_mg_dl)):
        raise ValueError("Nonfinite feature")
    if not 18 <= p.age <= 110 or not 10 <= p.bmi <= 80 or not 40 <= p.glucose_mg_dl <= 500:
        raise ValueError("Out-of-range feature")

def baseline_score(p: PatientFeatures) -> float:
    validate(p)
    logit = -7 + .018 * (p.age - 40) + .075 * (p.bmi - 25) + .035 * (p.glucose_mg_dl - 100)
    return 1 / (1 + exp(-logit))

def brier_score(labels: list[int], predictions: list[float]) -> float:
    if not labels or len(labels) != len(predictions):
        raise ValueError("Labels and predictions must be nonempty and aligned")
    if any(y not in (0, 1) for y in labels) or any(not isfinite(p) or not 0 <= p <= 1 for p in predictions):
        raise ValueError("Invalid binary labels or probabilities")
    return mean((p - y)**2 for y, p in zip(labels, predictions))
