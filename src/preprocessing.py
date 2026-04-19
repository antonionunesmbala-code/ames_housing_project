from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


IDENTIFIER_COLUMNS = ["Order", "PID"]
NUMERIC_CODED_CATEGORICAL_COLUMNS = ["MS SubClass", "Mo Sold", "Yr Sold"]
NUMERIC_CODED_ORDINAL_COLUMNS = ["Overall Qual", "Overall Cond"]
STRING_ORDINAL_COLUMNS = [
    "Exter Qual",
    "Exter Cond",
    "Bsmt Qual",
    "Bsmt Cond",
    "Heating QC",
    "Kitchen Qual",
    "Fireplace Qu",
    "Garage Qual",
    "Garage Cond",
    "Pool QC",
    "Lot Shape",
    "Land Slope",
    "Bsmt Exposure",
    "BsmtFin Type 1",
    "BsmtFin Type 2",
    "Functional",
    "Fence",
    "Garage Finish",
    "Paved Drive",
    "Utilities",
]


@dataclass(frozen=True)
class FeatureGroups:
    numeric_features: list[str]
    categorical_features: list[str]


def build_variable_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, str]] = []
    for column in df.columns:
        if column in IDENTIFIER_COLUMNS:
            rows.append(
                {
                    "variavel": column,
                    "tipo_python": str(df[column].dtype),
                    "classificacao_analitica": "identificador",
                    "nota": "Deve ser tratado como identificador e excluido do modelo preditivo.",
                }
            )
            continue

        if column in NUMERIC_CODED_CATEGORICAL_COLUMNS:
            rows.append(
                {
                    "variavel": column,
                    "tipo_python": str(df[column].dtype),
                    "classificacao_analitica": "categorica codificada numericamente",
                    "nota": "O formato numerico nao implica distancia metrica entre categorias.",
                }
            )
            continue

        if column in NUMERIC_CODED_ORDINAL_COLUMNS:
            rows.append(
                {
                    "variavel": column,
                    "tipo_python": str(df[column].dtype),
                    "classificacao_analitica": "ordinal codificada numericamente",
                    "nota": "A ordem e informativa, mas a diferenca entre niveis nao deve ser interpretada como escala continua perfeita.",
                }
            )
            continue

        if column in STRING_ORDINAL_COLUMNS:
            rows.append(
                {
                    "variavel": column,
                    "tipo_python": str(df[column].dtype),
                    "classificacao_analitica": "categorica ordinal",
                    "nota": "A variavel admite ordenacao substantiva entre niveis.",
                }
            )
            continue

        if pd.api.types.is_numeric_dtype(df[column]):
            classificacao = "numerica"
            nota = "Pode ser tratada como variavel metrica, salvo decisao substantiva em contrario."
        else:
            classificacao = "categorica nominal"
            nota = "Nao existe ordem natural evidente entre categorias."

        rows.append(
            {
                "variavel": column,
                "tipo_python": str(df[column].dtype),
                "classificacao_analitica": classificacao,
                "nota": nota,
            }
        )

    return pd.DataFrame(rows)


def get_feature_groups(df: pd.DataFrame, target_column: str = "SalePrice") -> FeatureGroups:
    X = df.drop(columns=[target_column, *[c for c in IDENTIFIER_COLUMNS if c in df.columns]])
    numeric_features = X.select_dtypes(include="number").columns.tolist()
    categorical_features = X.select_dtypes(exclude="number").columns.tolist()
    return FeatureGroups(
        numeric_features=numeric_features,
        categorical_features=categorical_features,
    )


def build_regression_pipeline(X: pd.DataFrame, alpha: float = 10.0) -> Pipeline:
    feature_groups = get_feature_groups(X.assign(SalePrice=0), target_column="SalePrice")

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="constant", fill_value="Missing")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, feature_groups.numeric_features),
            ("cat", categorical_pipeline, feature_groups.categorical_features),
        ]
    )

    return Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regressor", Ridge(alpha=alpha)),
        ]
    )