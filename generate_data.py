from pathlib import Path
import numpy as np
import pandas as pd

TASK = "c"
TARGET = "retrain_needed"
FEATURES = {'feature_drift': (0, 1, 3), 'accuracy_drop': (0, 0.3, 3), 'latency_ms': (10, 900, 1), 'days_since_training': (0, 365, 2)}  # name: (low, high, weight)
PATH = Path(__file__).resolve().parents[1] / "data" / "dataset.csv"


def generate(n=800, seed=42):
    rng = np.random.default_rng(seed)
    df, score = pd.DataFrame(), np.zeros(n)
    for name, (low, high, weight) in FEATURES.items():
        unit = rng.beta(2, 2, n)
        values = low + unit * (high - low)
        whole = isinstance(low, int) and isinstance(high, int)
        df[name] = values.round(0 if whole else 3)
        score += weight * (unit - 0.5)
    score += rng.normal(0, 0.5, n)
    if TASK == "c":
        df[TARGET] = (score > np.median(score)).astype(int)
    else:
        df[TARGET] = (50 + 8 * score).round(2)
    PATH.parent.mkdir(exist_ok=True)
    df.to_csv(PATH, index=False)
    return df
