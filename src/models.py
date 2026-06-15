"""
Definición de pipelines de modelos de clasificación.
Extraído del notebook 07_modelado_predictivo.ipynb.
"""
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model  import LogisticRegression
from sklearn.tree          import DecisionTreeClassifier
from sklearn.ensemble      import RandomForestClassifier
from sklearn.neighbors     import KNeighborsClassifier

RANDOM_STATE = 42


def construir_modelos() -> dict:
    """
    Retorna un diccionario {nombre: Pipeline} con los cuatro clasificadores
    del proyecto, cada uno precedido por StandardScaler.
    """
    return {
        "Regresion_Logistica": Pipeline([
            ("scaler", StandardScaler()),
            ("clf",    LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
        ]),
        "Arbol_Decision": Pipeline([
            ("scaler", StandardScaler()),
            ("clf",    DecisionTreeClassifier(max_depth=5, random_state=RANDOM_STATE)),
        ]),
        "Random_Forest": Pipeline([
            ("scaler", StandardScaler()),
            ("clf",    RandomForestClassifier(
                n_estimators=200, max_depth=10, random_state=RANDOM_STATE
            )),
        ]),
        "KNN": Pipeline([
            ("scaler", StandardScaler()),
            ("clf",    KNeighborsClassifier(n_neighbors=5)),
        ]),
    }
