"""
Selección de características.
Extraído del notebook 06_seleccion_de_caracteristicas.ipynb.
"""
import pandas as pd
import numpy as np
from sklearn.feature_selection import chi2, mutual_info_classif, f_classif
from sklearn.preprocessing import MinMaxScaler


def correlacion_con_target(
    df: pd.DataFrame, target: str, metodo: str = "spearman"
) -> pd.Series:
    """Retorna correlación absoluta de cada feature numérica con el target."""
    cols_num = df.select_dtypes(include="number").columns.difference([target])
    return df[cols_num.tolist() + [target]].corr(method=metodo)[target].drop(target).abs()


def chi2_scores(X: pd.DataFrame, y: pd.Series) -> pd.Series:
    """Chi-cuadrado sobre features escaladas a [0,1]."""
    X_scaled = MinMaxScaler().fit_transform(X)
    stats, _ = chi2(X_scaled, y)
    return pd.Series(stats, index=X.columns)


def mutual_info_scores(X: pd.DataFrame, y: pd.Series, random_state: int = 42) -> pd.Series:
    """Información mutua entre cada feature y el target."""
    scores = mutual_info_classif(X, y, random_state=random_state)
    return pd.Series(scores, index=X.columns)


def anova_scores(X: pd.DataFrame, y: pd.Series) -> pd.Series:
    """ANOVA F-test: diferencia de medias por clase."""
    stats, _ = f_classif(X, y)
    return pd.Series(stats, index=X.columns)


def _normalizar(s: pd.Series) -> pd.Series:
    rng = s.max() - s.min()
    return (s - s.min()) / rng if rng > 0 else s * 0


def ranking_consolidado(df: pd.DataFrame, target: str) -> pd.DataFrame:
    """
    Combina Pearson, Spearman, Chi², MI y ANOVA en un ranking normalizado.

    Retorna DataFrame ordenado por score_promedio descendente.
    """
    X = df.drop(columns=[target]).select_dtypes(include="number")
    y = df[target]

    ranking = pd.DataFrame(index=X.columns)
    ranking["pearson_norm"]  = _normalizar(correlacion_con_target(df, target, "pearson"))
    ranking["spearman_norm"] = _normalizar(correlacion_con_target(df, target, "spearman"))
    ranking["chi2_norm"]     = _normalizar(chi2_scores(X, y))
    ranking["mi_norm"]       = _normalizar(mutual_info_scores(X, y))
    ranking["anova_norm"]    = _normalizar(anova_scores(X, y))
    ranking["score_promedio"] = ranking.mean(axis=1)
    return ranking.sort_values("score_promedio", ascending=False)


def seleccionar_features(
    df: pd.DataFrame, target: str, umbral: float = 0.30
) -> list:
    """
    Retorna la lista de features con score_promedio >= umbral.

    Parameters
    ----------
    df      : DataFrame limpio con target incluido
    target  : nombre de la columna objetivo
    umbral  : score mínimo para seleccionar (default 0.30)
    """
    rank = ranking_consolidado(df, target)
    return rank[rank["score_promedio"] >= umbral].index.tolist()
