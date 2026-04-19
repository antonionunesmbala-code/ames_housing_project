from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def regression_metrics(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]:
    return {
        "MAE": float(mean_absolute_error(y_true, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "R2": float(r2_score(y_true, y_pred)),
    }


def constant_baseline(y_train: pd.Series, y_eval: pd.Series, strategy: str = "mean") -> dict[str, float]:
    if strategy == "mean":
        constant_value = float(y_train.mean())
    elif strategy == "median":
        constant_value = float(y_train.median())
    else:
        raise ValueError("A estrategia deve ser 'mean' ou 'median'.")

    predictions = np.full(shape=len(y_eval), fill_value=constant_value)
    metrics = regression_metrics(y_eval, predictions)
    metrics["constante"] = constant_value
    return metrics


def summarise_split_sizes(X_train: pd.DataFrame, X_val: pd.DataFrame, X_test: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "subset": ["treino", "validacao", "teste"],
            "n_linhas": [len(X_train), len(X_val), len(X_test)],
        }
    )