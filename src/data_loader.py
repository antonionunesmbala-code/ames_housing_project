from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "AmesHousing.csv"
TARGET_COLUMN = "SalePrice"


def load_ames_data(data_path: str | Path | None = None) -> pd.DataFrame:
    path = Path(data_path) if data_path is not None else DEFAULT_DATA_PATH
    df = pd.read_csv(path)
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"A coluna alvo '{TARGET_COLUMN}' nao foi encontrada em {path}.")
    return df


def dataset_context(df: pd.DataFrame) -> dict[str, object]:
    return {
        "observacoes": int(df.shape[0]),
        "variaveis_totais": int(df.shape[1]),
        "variaveis_explicativas": int(df.shape[1] - 1),
        "alvo": TARGET_COLUMN,
        "unidade_analise": "venda residencial individual",
        "natureza": "dados observacionais",
    }