from __future__ import annotations

import math

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


SEMANTIC_MISSING_NOTES = {
    "Alley": "A ausencia de registo tende a significar ausencia de acesso por beco.",
    "Bsmt Qual": "O missing pode refletir inexistencia de cave, nao necessariamente falha de recolha.",
    "Bsmt Cond": "Pode representar ausencia de cave; deve ser interpretado no contexto de outras variaveis de cave.",
    "Bsmt Exposure": "Pode indicar ausencia de cave acabada ou nao aplicavel.",
    "Fireplace Qu": "A ausencia de classificacao tende a significar inexistencia de lareira.",
    "Garage Type": "Missing pode corresponder a ausencia de garagem.",
    "Garage Finish": "Missing pode corresponder a ausencia de garagem.",
    "Garage Qual": "Missing pode corresponder a ausencia de garagem.",
    "Garage Cond": "Missing pode corresponder a ausencia de garagem.",
    "Pool QC": "A quase totalidade dos missing sugere ausencia de piscina.",
    "Fence": "A ausencia pode significar inexistencia de cerca.",
    "Misc Feature": "Missing sugere ausencia da feature especial em causa.",
    "Lot Frontage": "Pode refletir indisponibilidade de medicao ou dependencia de outras caracteristicas do lote.",
    "Mas Vnr Type": "Pode misturar ausencia real de alvenaria com falta de registo.",
}


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = pd.DataFrame(
        {
            "missing_count": df.isna().sum(),
            "missing_pct": df.isna().mean().mul(100),
            "dtype": df.dtypes.astype(str),
        }
    )
    summary = summary.loc[summary["missing_count"] > 0].sort_values(
        by=["missing_pct", "missing_count"], ascending=False
    )
    summary["semantic_note"] = summary.index.map(SEMANTIC_MISSING_NOTES).fillna(
        "Interpretacao substantiva depende do contexto; MCAR, MAR e MNAR devem ser vistos como hipoteses analiticas."
    )
    return summary.reset_index(names="variavel")


def numeric_summary(df: pd.DataFrame, columns: list[str] | None = None) -> pd.DataFrame:
    numeric_df = df[columns] if columns is not None else df.select_dtypes(include="number")
    rows: list[dict[str, float | int | str]] = []
    for column in numeric_df.columns:
        series = numeric_df[column].dropna()
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        outlier_count = int(((series < lower_bound) | (series > upper_bound)).sum())
        rows.append(
            {
                "variavel": column,
                "n": int(series.shape[0]),
                "mediana": float(series.median()),
                "iqr": float(iqr),
                "assimetria": float(series.skew()),
                "outliers_iqr": outlier_count,
            }
        )
    return pd.DataFrame(rows).sort_values(by="assimetria", key=np.abs, ascending=False)


def categorical_summary(df: pd.DataFrame, max_levels: int = 10) -> pd.DataFrame:
    categorical_columns = df.select_dtypes(exclude="number").columns.tolist()
    rows: list[dict[str, float | int | str]] = []
    for column in categorical_columns:
        value_counts = df[column].fillna("Missing").value_counts()
        rows.append(
            {
                "variavel": column,
                "cardinalidade": int(value_counts.shape[0]),
                "categoria_mais_frequente": str(value_counts.index[0]),
                "frequencia_categoria_mais_frequente": int(value_counts.iloc[0]),
                "categorias_raras_ate_1pct": int((value_counts / len(df) <= 0.01).sum()),
                "top_categorias": ", ".join(map(str, value_counts.head(max_levels).index.tolist())),
            }
        )
    return pd.DataFrame(rows).sort_values(by="cardinalidade", ascending=False)


def target_associations(df: pd.DataFrame, target: str, method: str = "pearson", top_n: int = 10) -> pd.DataFrame:
    corr = df.select_dtypes(include="number").corr(method=method)
    result = corr[target].drop(labels=[target]).sort_values(key=np.abs, ascending=False).head(top_n)
    return result.reset_index().rename(columns={"index": "variavel", target: f"{method}_com_{target}"})


def saleprice_by_category(
    df: pd.DataFrame,
    column: str,
    target: str = "SalePrice",
    top_n: int = 10,
) -> pd.DataFrame:
    grouped = (
        df.groupby(column, dropna=False)[target]
        .agg(["count", "median", "mean"])
        .sort_values(by="median", ascending=False)
        .head(top_n)
        .reset_index()
    )
    return grouped


def cramers_v(x: pd.Series, y: pd.Series) -> float:
    contingency = pd.crosstab(x.fillna("Missing"), y.fillna("Missing"))
    observed = contingency.to_numpy(dtype=float)
    n = observed.sum()
    if n == 0:
        return float("nan")

    row_sums = observed.sum(axis=1, keepdims=True)
    col_sums = observed.sum(axis=0, keepdims=True)
    expected = row_sums @ col_sums / n
    valid = expected > 0
    chi2 = ((observed - expected) ** 2 / expected)[valid].sum()
    phi2 = chi2 / n
    r, k = observed.shape
    phi2corr = max(0.0, phi2 - ((k - 1) * (r - 1)) / max(n - 1, 1))
    rcorr = r - ((r - 1) ** 2) / max(n - 1, 1)
    kcorr = k - ((k - 1) ** 2) / max(n - 1, 1)
    denominator = min((kcorr - 1), (rcorr - 1))
    if denominator <= 0:
        return float("nan")
    return float(math.sqrt(phi2corr / denominator))


def categorical_association_matrix(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    matrix = pd.DataFrame(index=columns, columns=columns, dtype=float)
    for left in columns:
        for right in columns:
            matrix.loc[left, right] = cramers_v(df[left], df[right]) if left != right else 1.0
    return matrix


def vif_table(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    numeric_data = df[columns].copy()
    numeric_data = numeric_data.fillna(numeric_data.median(numeric_only=True))

    rows: list[dict[str, float | str]] = []
    for column in columns:
        X = numeric_data.drop(columns=[column])
        y = numeric_data[column]
        if X.shape[1] == 0:
            vif = float("nan")
        else:
            model = LinearRegression().fit(X, y)
            r2 = model.score(X, y)
            vif = float("inf") if r2 >= 0.999 else float(1.0 / (1.0 - r2))
        rows.append({"variavel": column, "VIF": vif})
    return pd.DataFrame(rows).sort_values(by="VIF", ascending=False)