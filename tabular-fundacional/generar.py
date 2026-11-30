"""Modelos fundacionales tabulares frente a árboles, a igual tamaño.

Pregunta: con el mismo número de filas de entrenamiento, ¿cuánto pierde un
modelo fundacional tabular (TabICLv2, TabPFN-3.5) frente a los árboles de
gradiente cuando la prueba trae grupos nuevos o fechas futuras, en lugar de
filas sacadas al azar del mismo conjunto?

Datos: siete conjuntos de BeyondArena (Purucker et al., NeurIPS 2026) con
licencia abierta y sin datos de personas, a la revisión fijada
``REVISION`` del repositorio ``TabArena/BeyondArena`` de Hugging Face.

Diseño, por conjunto: regímenes ``azar`` y ``grupo_nuevo`` (o ``futuro`` en
los temporales), tamaños de entrenamiento ``TAMANOS``, prueba fija de
``N_PRUEBA`` filas y ``SEMILLAS`` repeticiones. En los agrupados se añade la
variante con el identificador de grupo como columna categórica.

Etapas:

1. ``datos``: descarga los ficheros a la revisión fijada y escribe
   ``conjuntos.csv`` con su huella, licencia y forma.
2. ``medir``: entrena y evalúa cada modelo en cada celda y añade filas a
   ``resultados.csv`` (se reanuda donde se quedó).
3. ``resumir``: escribe ``resumen.csv``, ``por_conjunto.csv``,
   ``ventaja.csv``, ``efecto_id.csv``, ``tiempos.csv`` y ``solape.csv``.

Uso::

    python tabular-fundacional/generar.py --etapa datos
    python tabular-fundacional/generar.py --etapa medir
    TABPFN_TOKEN=... python tabular-fundacional/generar.py --etapa medir \\
        --modelos tabpfn tabpfn_id
    python tabular-fundacional/generar.py --etapa resumir
"""

import argparse
import csv
import hashlib
import json
import math
import os
import random
import time
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from tqdm import tqdm

AQUI = Path(__file__).resolve().parent
CRUDO = AQUI / "crudo"
REPO = "TabArena/BeyondArena"
REVISION = "2ecfe882ccfb814fc27c4de10a64ceefd5d7655c"
CONJUNTOS = [
    "5g_energy_consumption",
    "covertype",
    "electric_motor_temperature_prediction",
    "video_game_fps_prediction",
    "video_transcoding_time_prediction",
    "sf_permit_time",
    "kick",
]
FICHEROS = [
    "dataset.parquet",
    "dtypes.json",
    "task_metadata.predictive-ml-task-mold-v1.json",
    "dataset_metadata.dataset-mold-v1.json",
]
TAMANOS = [1000, 4000, 16000]
N_PRUEBA = 2000
SEMILLAS = [0, 1, 2, 3, 4]
N_CONFIG = 25
MODELOS = [
    "lineal", "lgbm", "lgbm_afinado", "xgb", "catboost",
    "tabicl", "lgbm_id", "tabicl_id",
]
RESULTADOS = AQUI / "resultados.csv"
CAMPOS = [
    "conjunto", "problema", "regimen", "n", "semilla", "modelo",
    "metrica", "error", "rmse_norm", "auc", "logloss", "acierto",
    "t_ajuste", "t_prediccion", "dispositivo", "grupos_entreno",
    "grupos_prueba", "python", "version",
]


def huella(ruta: Path) -> str:
    """Devuelve el sha256 de un fichero.

    Args:
        ruta: fichero a resumir.

    Returns:
        La huella en hexadecimal.
    """
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def etapa_datos() -> None:
    """Descarga los conjuntos a la revisión fijada y escribe su ficha."""
    api = json.load(urllib.request.urlopen(
        f"https://huggingface.co/api/datasets/{REPO}/revision/{REVISION}"))
    rutas = [s["rfilename"] for s in api["siblings"]]
    filas = []
    for k in tqdm(CONJUNTOS, desc="conjuntos"):
        destino = CRUDO / k
        destino.mkdir(parents=True, exist_ok=True)
        for nombre in FICHEROS:
            remoto = [r for r in rutas
                      if r.split("/")[0] == k and r.endswith("/" + nombre)]
            p = destino / nombre
            if not p.exists():
                url = (f"https://huggingface.co/datasets/{REPO}/resolve/"
                       f"{REVISION}/{remoto[0]}")
                urllib.request.urlretrieve(url, p)
        tarea, meta, df = leer_tarea(k)
        clave = tarea.get("group_on") or tarea.get("time_on")
        filas.append({
            "conjunto": k,
            "problema": tarea["problem_type"],
            "objetivo": tarea["target_column_name"],
            "tipo": "agrupado" if tarea.get("group_on") else "temporal",
            "columna_clave": clave,
            "valores_clave": int(df[clave].nunique()),
            "filas": len(df),
            "columnas": df.shape[1],
            "licencia": meta.get("license"),
            "dominio": meta.get("domain_str"),
            "fuente": meta.get("original_dataset_source_download_link"),
            "sha256_parquet": huella(destino / "dataset.parquet"),
        })
    pd.DataFrame(filas).to_csv(AQUI / "conjuntos.csv", index=False)
    # se muestran las observaciones guardadas
    print(pd.DataFrame(filas).drop(columns=["fuente"]).to_string())


def leer_tarea(k: str) -> tuple[dict, dict, pd.DataFrame]:
    """Lee la tarea, los metadatos y la tabla de un conjunto.

    Args:
        k: nombre del conjunto.

    Returns:
        Metadatos de la tarea, del conjunto y la tabla.
    """
    d = CRUDO / k
    tarea = json.load(open(d / FICHEROS[2]))
    meta = json.load(open(d / FICHEROS[3]))
    df = pd.read_parquet(d / "dataset.parquet")
    return tarea, meta, df


def preparar(k: str) -> dict:
    """Separa objetivo, columnas útiles y clave de agrupación o tiempo.

    Se quitan las columnas de texto libre y de fecha (BeyondArena las
    convierte con modelos de texto; aquí no se usan) y la clave de grupo o
    de tiempo, que solo entra en las variantes ``_id``.

    Args:
        k: nombre del conjunto.

    Returns:
        Diccionario con X codificada, y, la clave y sus metadatos.
    """
    tarea, _, df = leer_tarea(k)
    obj = tarea["target_column_name"]
    problema = tarea["problem_type"]
    grupo = tarea.get("group_on")
    tiempo = tarea.get("time_on")
    clave = grupo or tiempo
    df = df[df[obj].notna()].reset_index(drop=True)
    y = df[obj]
    if problema == "regression":
        y = y.astype(float).to_numpy()
    else:
        y = pd.Categorical(y).codes.astype(int)
    fuera = {obj, clave}
    X = df.drop(columns=[c for c in df.columns if c in fuera])
    texto = [c for c in X.columns
             if str(X[c].dtype) in ("string", "object")
             or str(X[c].dtype).startswith("datetime")]
    X = X.drop(columns=texto)
    cat = [c for c in X.columns
           if str(X[c].dtype) in ("category", "bool")]
    for c in cat:
        X[c] = pd.Categorical(X[c].astype(str)).codes.astype("int32")
    X = X.astype("float32")
    for c in cat:
        X.loc[X[c] < 0, c] = np.nan
    if grupo:
        codigo = pd.Categorical(df[grupo].astype(str)).codes
    else:
        codigo = pd.to_datetime(df[tiempo]).astype("int64").to_numpy()
    return {
        "X": X, "y": y, "cat": [X.columns.get_loc(c) for c in cat],
        "clave": codigo, "problema": problema,
        "tipo": "agrupado" if grupo else "temporal",
        "n_clases": int(y.max()) + 1 if problema != "regression" else 0,
    }


def particion(datos: dict, regimen: str, n: int,
              semilla: int) -> tuple[np.ndarray, np.ndarray, int, int]:
    """Elige las filas de entrenamiento y de prueba de una celda.

    Args:
        datos: salida de ``preparar``.
        regimen: ``azar``, ``grupo_nuevo`` o ``futuro``.
        n: filas de entrenamiento.
        semilla: semilla de la repetición.

    Returns:
        Índices de entrenamiento y prueba, y grupos distintos en cada lado.
    """
    rng = np.random.default_rng(semilla)
    total = len(datos["y"])
    clave = datos["clave"]
    if regimen == "azar":
        idx = rng.permutation(total)
        ent, pru = idx[:n], idx[n:n + N_PRUEBA]
    elif regimen == "futuro":
        # la prueba sale del último 20 % del tiempo; el entreno, de antes
        corte = np.quantile(clave, 0.8)
        antes = np.flatnonzero(clave < corte)
        despues = np.flatnonzero(clave >= corte)
        ent = rng.choice(antes, size=min(n, len(antes)), replace=False)
        pru = rng.choice(despues, size=min(N_PRUEBA, len(despues)),
                         replace=False)
    else:
        grupos = np.unique(clave)
        if len(grupos) <= 5:
            # pocos grupos: se deja fuera uno entero, rotando con la semilla
            fuera = grupos[semilla % len(grupos)]
            de_prueba = np.array([fuera])
        else:
            orden = rng.permutation(grupos)
            cuenta = pd.Series(clave).value_counts()
            acumulado, de_prueba = 0, []
            for g in orden:
                de_prueba.append(g)
                acumulado += cuenta[g]
                if (acumulado >= 0.2 * total
                        and len(de_prueba) >= 0.2 * len(grupos)):
                    break
            de_prueba = np.array(de_prueba)
        en_prueba = np.isin(clave, de_prueba)
        bolsa_ent = np.flatnonzero(~en_prueba)
        bolsa_pru = np.flatnonzero(en_prueba)
        ent = rng.choice(bolsa_ent, size=min(n, len(bolsa_ent)),
                         replace=False)
        pru = rng.choice(bolsa_pru, size=min(N_PRUEBA, len(bolsa_pru)),
                         replace=False)
    return (ent, pru, len(np.unique(clave[ent])),
            len(np.unique(clave[pru])))


def metricas(problema: str, y: np.ndarray, pred: np.ndarray,
             n_clases: int) -> dict:
    """Calcula las métricas de BeyondArena y el error principal.

    Args:
        problema: tipo de tarea.
        y: objetivo de prueba.
        pred: predicción (valores o probabilidades por clase).
        n_clases: número de clases del conjunto completo.

    Returns:
        Diccionario con el error principal y las métricas auxiliares.
    """
    from sklearn.metrics import log_loss, roc_auc_score
    m = {"rmse_norm": "", "auc": "", "logloss": "", "acierto": ""}
    if problema == "regression":
        rmse = float(np.sqrt(np.mean((y - pred) ** 2)))
        m["rmse_norm"] = rmse / float(np.std(y))
        m["metrica"], m["error"] = "rmse_norm", m["rmse_norm"]
        return m
    p = np.clip(pred, 1e-7, 1)
    p = p / p.sum(axis=1, keepdims=True)
    m["logloss"] = float(log_loss(y, p, labels=list(range(n_clases))))
    m["acierto"] = float(np.mean(p.argmax(axis=1) == y))
    if problema == "binary_classification":
        m["auc"] = float(roc_auc_score(y, p[:, 1]))
        m["metrica"], m["error"] = "1-auc", 1 - m["auc"]
    else:
        m["metrica"], m["error"] = "logloss", m["logloss"]
    return m


def a_probas(modelo, X: np.ndarray, clases: np.ndarray,
             n_clases: int) -> np.ndarray:
    """Coloca las probabilidades en las columnas del conjunto completo.

    Args:
        modelo: clasificador ya ajustado.
        X: filas de prueba.
        clases: clases vistas en el entrenamiento.
        n_clases: clases del conjunto completo.

    Returns:
        Matriz de probabilidades de forma (filas, n_clases).
    """
    p = modelo.predict_proba(X)
    salida = np.zeros((len(X), n_clases))
    salida[:, clases] = p
    return salida


def interior(datos: dict, regimen: str, ent: np.ndarray,
             semilla: int) -> tuple[np.ndarray, np.ndarray]:
    """Separa una validación interior que respeta el régimen.

    Args:
        datos: salida de ``preparar``.
        regimen: régimen de la celda.
        ent: índices de entrenamiento.
        semilla: semilla de la repetición.

    Returns:
        Índices de ajuste y de validación, dentro de ``ent``.
    """
    rng = np.random.default_rng(semilla + 1000)
    clave = datos["clave"][ent]
    if regimen == "azar":
        idx = rng.permutation(len(ent))
        corte = int(0.8 * len(ent))
        return ent[idx[:corte]], ent[idx[corte:]]
    if regimen == "futuro":
        orden = np.argsort(clave, kind="stable")
        corte = int(0.8 * len(ent))
        return ent[orden[:corte]], ent[orden[corte:]]
    grupos = rng.permutation(np.unique(clave))
    val = np.isin(clave, grupos[: max(1, len(grupos) // 5)])
    if val.all() or not val.any():
        idx = rng.permutation(len(ent))
        corte = int(0.8 * len(ent))
        return ent[idx[:corte]], ent[idx[corte:]]
    return ent[~val], ent[val]


def espacio_lgbm(rng: random.Random) -> dict:
    """Sortea una configuración del espacio de búsqueda de LightGBM.

    Args:
        rng: generador de la búsqueda.

    Returns:
        Hiperparámetros de LightGBM.
    """
    return {
        "learning_rate": math.exp(rng.uniform(math.log(5e-3), math.log(0.1))),
        "num_leaves": rng.randint(16, 255),
        "min_child_samples": rng.randint(1, 64),
        "feature_fraction": rng.uniform(0.4, 1.0),
        "bagging_fraction": rng.uniform(0.7, 1.0),
        "bagging_freq": 1,
        "lambda_l1": rng.choice([0.0, 1e-3, 0.1, 1.0]),
        "lambda_l2": rng.choice([0.0, 1e-3, 0.1, 1.0, 10.0]),
        "min_data_per_group": rng.randint(2, 100),
        "cat_l2": rng.uniform(1, 20),
        "cat_smooth": rng.uniform(1, 50),
    }


def ajustar(nombre: str, datos: dict, regimen: str, ent: np.ndarray,
            pru: np.ndarray, semilla: int) -> tuple[np.ndarray, float,
                                                     float, str]:
    """Ajusta un modelo y predice la prueba.

    Args:
        nombre: modelo de ``MODELOS``.
        datos: salida de ``preparar``.
        regimen: régimen de la celda.
        ent: índices de entrenamiento.
        pru: índices de prueba.
        semilla: semilla de la repetición.

    Returns:
        Predicción, segundos de ajuste, de predicción y dispositivo.
    """
    problema = datos["problema"]
    reg = problema == "regression"
    X = datos["X"]
    cat = list(datos["cat"])
    if nombre.endswith("_id"):
        X = X.assign(_grupo=datos["clave"].astype("float32"))
        cat = cat + [X.shape[1] - 1]
    Xe, Xp = X.iloc[ent], X.iloc[pru]
    ye = datos["y"][ent]
    clases = np.unique(ye) if not reg else None
    if not reg:
        # se recodifican las clases vistas para los modelos que lo exigen
        mapa = {c: i for i, c in enumerate(clases)}
        ye_cod = np.array([mapa[c] for c in ye])
    dispositivo = "cpu"
    t0 = time.perf_counter()
    base = nombre.removesuffix("_id")
    if base == "lineal":
        from sklearn.compose import ColumnTransformer
        from sklearn.impute import SimpleImputer
        from sklearn.linear_model import LogisticRegression, Ridge
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import OneHotEncoder, StandardScaler
        num = [i for i in range(X.shape[1]) if i not in cat]
        pre = ColumnTransformer([
            ("num", make_pipeline(SimpleImputer(), StandardScaler()), num),
            ("cat", make_pipeline(
                SimpleImputer(strategy="most_frequent"),
                OneHotEncoder(handle_unknown="ignore", min_frequency=5)),
             cat),
        ])
        est = Ridge(alpha=1.0) if reg else LogisticRegression(max_iter=2000)
        m = make_pipeline(pre, est).fit(Xe, ye if reg else ye_cod)
    elif base in ("lgbm", "lgbm_afinado"):
        import lightgbm as lgb
        comunes = {"verbose": -1, "random_state": semilla, "n_jobs": 16}
        Est = lgb.LGBMRegressor if reg else lgb.LGBMClassifier
        if base == "lgbm":
            m = Est(**comunes).fit(Xe, ye if reg else ye_cod,
                                   categorical_feature=cat)
        else:
            a, v = interior(datos, regimen, ent, semilla)
            Xa, Xv = X.loc[a], X.loc[v]
            yv_full = datos["y"]
            if reg:
                ya, yv = yv_full[a], yv_full[v]
            else:
                ya = np.array([mapa.get(c, -1) for c in yv_full[a]])
                yv = np.array([mapa.get(c, -1) for c in yv_full[v]])
                Xv, yv = Xv[yv >= 0], yv[yv >= 0]
            rng = random.Random(semilla)
            mejor, mejor_err, mejor_it = None, np.inf, 100
            for _ in range(N_CONFIG):
                cfg = espacio_lgbm(rng)
                e = Est(n_estimators=2000, **cfg, **comunes)
                e.fit(Xa, ya, eval_set=[(Xv, yv)], categorical_feature=cat,
                      callbacks=[lgb.early_stopping(50, verbose=False)])
                err = e.best_score_["valid_0"]
                err = list(err.values())[0]
                if err < mejor_err:
                    mejor, mejor_err = cfg, err
                    mejor_it = max(e.best_iteration_ or 100, 10)
            m = Est(n_estimators=mejor_it, **mejor, **comunes).fit(
                Xe, ye if reg else ye_cod, categorical_feature=cat)
    elif base == "xgb":
        import xgboost as xgb
        Xe = Xe.copy()
        Xp = Xp.copy()
        for i in cat:
            c = X.columns[i]
            vals = sorted(X[c].dropna().astype(int).unique())
            tipos = pd.CategoricalDtype(vals)
            Xe[c] = Xe[c].astype("Int64").astype(tipos)
            Xp[c] = Xp[c].astype("Int64").astype(tipos)
        Est = xgb.XGBRegressor if reg else xgb.XGBClassifier
        m = Est(enable_categorical=True, tree_method="hist",
                random_state=semilla, n_jobs=16).fit(
                    Xe, ye if reg else ye_cod)
    elif base == "catboost":
        import catboost as cb
        Xe = Xe.copy()
        Xp = Xp.copy()
        for i in cat:
            c = X.columns[i]
            Xe[c] = Xe[c].fillna(-1).astype(int).astype(str)
            Xp[c] = Xp[c].fillna(-1).astype(int).astype(str)
        Est = cb.CatBoostRegressor if reg else cb.CatBoostClassifier
        m = Est(random_seed=semilla, verbose=0, thread_count=16,
                allow_writing_files=False,
                cat_features=cat).fit(Xe, ye if reg else ye_cod)
    elif base == "tabicl":
        from tabicl import TabICLClassifier, TabICLRegressor
        dispositivo = "cuda"
        Est = TabICLRegressor if reg else TabICLClassifier
        m = Est(random_state=semilla, device=dispositivo).fit(
            Xe.to_numpy(), ye if reg else ye_cod)
        Xp = Xp.to_numpy()
    elif base == "tabpfn":
        from tabpfn import TabPFNClassifier, TabPFNRegressor
        dispositivo = "cuda"
        Est = TabPFNRegressor if reg else TabPFNClassifier
        m = Est(random_state=semilla, device=dispositivo,
                categorical_features_indices=cat,
                ignore_pretraining_limits=True).fit(
                    Xe.to_numpy(), ye if reg else ye_cod)
        Xp = Xp.to_numpy()
    else:
        raise ValueError(nombre)
    t1 = time.perf_counter()
    if reg:
        pred = m.predict(Xp)
    else:
        pred = a_probas(m, Xp, clases, datos["n_clases"])
    t2 = time.perf_counter()
    return np.asarray(pred), t1 - t0, t2 - t1, dispositivo


def hechas() -> set:
    """Devuelve las celdas ya medidas en ``resultados.csv``.

    Returns:
        Conjunto de claves (conjunto, régimen, n, semilla, modelo).
    """
    if not RESULTADOS.exists():
        return set()
    r = pd.read_csv(RESULTADOS)
    return set(zip(r.conjunto, r.regimen, r.n, r.semilla, r.modelo))


def version(nombre: str) -> str:
    """Devuelve la versión del paquete que implementa un modelo.

    Args:
        nombre: modelo de ``MODELOS``.

    Returns:
        Paquete y versión.
    """
    import importlib.metadata as im
    paquete = {"lineal": "scikit-learn", "lgbm": "lightgbm",
               "lgbm_afinado": "lightgbm", "xgb": "xgboost",
               "catboost": "catboost", "tabicl": "tabicl",
               "tabpfn": "tabpfn"}[nombre.removesuffix("_id")]
    texto = f"{paquete} {im.version(paquete)}"
    if paquete == "tabpfn":
        # se anota también la versión de los pesos, que el paquete elige
        from tabpfn.settings import settings
        texto += f" pesos {settings.tabpfn.model_version.value}"
    return texto


def etapa_medir(modelos: list[str], conjuntos: list[str]) -> None:
    """Recorre todas las celdas y añade las que faltan a los resultados.

    Args:
        modelos: modelos a medir.
        conjuntos: conjuntos a medir.
    """
    import platform
    ya = hechas()
    nuevo = not RESULTADOS.exists()
    f = open(RESULTADOS, "a", newline="")
    w = csv.DictWriter(f, fieldnames=CAMPOS)
    if nuevo:
        w.writeheader()
    celdas = []
    for k in conjuntos:
        datos = preparar(k)
        regimenes = ["azar", "grupo_nuevo" if datos["tipo"] == "agrupado"
                     else "futuro"]
        for regimen in regimenes:
            for n in TAMANOS:
                # se omite el tamaño que no cabe junto a la prueba
                if n + N_PRUEBA > len(datos["y"]):
                    continue
                for s in SEMILLAS:
                    for mod in modelos:
                        if mod.endswith("_id") and datos["tipo"] != "agrupado":
                            continue
                        if (k, regimen, n, s, mod) not in ya:
                            celdas.append((k, regimen, n, s, mod))
    print(f"{len(celdas)} celdas por medir")
    cache = {}
    omitidas = set()
    for k, regimen, n, s, mod in tqdm(celdas, desc="celdas"):
        if k not in cache:
            cache.clear()
            cache[k] = preparar(k)
        datos = cache[k]
        ent, pru, ge, gp = particion(datos, regimen, n, s)
        if len(ent) < n or len(pru) == 0:
            # la partición no da el tamaño pedido: se deja sin medir
            omitidas.add((k, regimen, n))
            continue
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            pred, ta, tp, disp = ajustar(mod, datos, regimen, ent, pru, s)
        m = metricas(datos["problema"], datos["y"][pru], pred,
                     datos["n_clases"])
        w.writerow({
            "conjunto": k, "problema": datos["problema"],
            "regimen": regimen, "n": len(ent), "semilla": s, "modelo": mod,
            **m, "t_ajuste": round(ta, 3), "t_prediccion": round(tp, 3),
            "dispositivo": disp, "grupos_entreno": ge, "grupos_prueba": gp,
            "python": platform.python_version(), "version": version(mod),
        })
        f.flush()
    f.close()
    for o in sorted(omitidas):
        print("omitida por tamaño:", o)


FUNDACIONALES = ["tabpfn", "tabicl"]
ARBOLES = ["lgbm_afinado", "catboost", "xgb", "lgbm"]
# pareja fijada de antemano: el fundacional y el árbol que se usarían
FIJO_FM, FIJO_ARBOL = "tabpfn", "lgbm_afinado"
# conjunto sin filas para el tamaño mayor: fuera de los rangos comparables
INCOMPLETOS = ["video_game_fps_prediction"]
# ventaja consistente: al menos estas semillas de cinco con el mismo signo
CONSISTENTE = 4


def etapa_resumir() -> None:
    """Resume los resultados en cinco ficheros.

    - ``resumen.csv``: rango medio y mejora posible por modelo, régimen y
      tamaño, con todos los conjuntos, con los que llegan a los tres
      tamaños (``comparable``), y con los agrupados o los temporales que
      llegan a ellos, para comparar regímenes sobre los mismos conjuntos.
    - ``por_conjunto.csv``: mediana, mínimo y máximo del error en las
      semillas, por conjunto, régimen, tamaño y modelo.
    - ``ventaja.csv``: ventaja relativa de TabPFN-3.5 sobre LightGBM
      afinado (pareja fijada de antemano) y del mejor de cada familia
      (retrospectiva), sin y con el identificador de grupo, con su
      consistencia entre semillas.
    - ``efecto_id.csv``: cambio del error al añadir el identificador.
    - ``tiempos.csv``: segundos medianos de ajuste, de predicción y de los
      dos juntos.
    - ``solape.csv``: con la partición al azar, parte de las filas de
      prueba cuyo grupo aparece en el entrenamiento y filas de
      entrenamiento por cada una, en mediana de las semillas.
    """
    r = pd.read_csv(RESULTADOS)
    celda = ["conjunto", "regimen", "n", "semilla"]
    agrupados = [k for k in CONJUNTOS if k not in INCOMPLETOS
                 and r[r.conjunto == k].regimen.eq("grupo_nuevo").any()]
    temporales = [k for k in CONJUNTOS
                  if r[r.conjunto == k].regimen.eq("futuro").any()]
    # rango y mejora posible, sobre conjuntos fijos para comparar regímenes
    partes = []
    for nombre, filtro in (
            ("todos", r.conjunto.notna()),
            ("comparable", ~r.conjunto.isin(INCOMPLETOS)),
            ("agrupados", r.conjunto.isin(agrupados)),
            ("temporales", r.conjunto.isin(temporales))):
        base = r[filtro & ~r.modelo.str.endswith("_id")].copy()
        mejor = base.groupby(celda).error.transform("min")
        base["mejora_posible"] = (base.error - mejor) / base.error
        base["rango"] = base.groupby(celda).error.rank(method="average")
        partes.append(base.groupby(["modelo", "regimen", "n"])
                      .agg(rango=("rango", "mean"),
                           mejora_posible=("mejora_posible", "mean"),
                           celdas=("error", "size"),
                           n_conjuntos=("conjunto", "nunique"))
                      .reset_index().assign(conjuntos=nombre))
    res = pd.concat(partes, ignore_index=True)
    res.to_csv(AQUI / "resumen.csv", index=False)
    # error por conjunto, con su dispersión entre semillas
    pc = (r.groupby(["conjunto", "regimen", "n", "modelo", "metrica"])
          .error.agg(mediana="median", minimo="min", maximo="max")
          .reset_index())
    pc.to_csv(AQUI / "por_conjunto.csv", index=False)
    # ventaja = 1 - error fundacional / error árbol, por semilla; positiva si
    # el fundacional comete menos error. Dos versiones: la pareja fijada de
    # antemano (principal) y el mejor de cada familia elegido con el error de
    # prueba (retrospectiva, solo como contraste)
    p = r.pivot_table(index=celda, columns="modelo", values="error")

    def resume(v, sufijo):
        gana = int((v > 0).sum())
        pierde = int((v < 0).sum())
        return {f"ventaja{sufijo}": v.median(),
                f"ventaja{sufijo}_min": v.min(),
                f"ventaja{sufijo}_max": v.max(),
                f"semillas_gana{sufijo}": gana,
                f"consistente{sufijo}": int(max(gana, pierde) >= CONSISTENTE)}

    filas = []
    for clave, g in p.groupby(level=[0, 1, 2]):
        fila = dict(zip(["conjunto", "regimen", "n"], clave))
        fila["semillas"] = len(g)
        fila.update(resume(1 - g[FIJO_FM] / g[FIJO_ARBOL], ""))
        fila.update(resume(1 - g[FUNDACIONALES].min(axis=1)
                           / g[ARBOLES].min(axis=1), "_familia"))
        if FIJO_FM + "_id" in g and g[FIJO_FM + "_id"].notna().all():
            fila.update(resume(1 - g[FIJO_FM + "_id"] / g[FIJO_ARBOL],
                               "_id"))
            fm_id = g[FUNDACIONALES + ["tabpfn_id", "tabicl_id"]].min(axis=1)
            ar_id = g[ARBOLES + ["lgbm_id"]].min(axis=1)
            fila.update(resume(1 - fm_id / ar_id, "_familia_id"))
        filas.append(fila)
    ven = pd.DataFrame(filas)
    ven.to_csv(AQUI / "ventaja.csv", index=False)
    # efecto del identificador de grupo, emparejado por semilla
    filas = []
    for mod in ("tabpfn", "tabicl", "lgbm"):
        if mod + "_id" not in p:
            continue
        d = ((p[mod + "_id"] - p[mod]) / p[mod]).dropna()
        for clave, s in d.groupby(level=[0, 1, 2]):
            filas.append({**dict(zip(["conjunto", "regimen", "n"], clave)),
                          "modelo": mod, "cambio": s.median(),
                          "semillas_mejora": int((s < 0).sum()),
                          "semillas": len(s)})
    efe = pd.DataFrame(filas)
    efe.to_csv(AQUI / "efecto_id.csv", index=False)
    # tiempos: ajuste y predicción por separado, con el dispositivo
    tie = (r.assign(total=r.t_ajuste + r.t_prediccion)
           .groupby(["modelo", "dispositivo", "n"])
           [["t_ajuste", "t_prediccion", "total"]].median()
           .reset_index().rename(columns={"t_ajuste": "ajuste",
                                          "t_prediccion": "prediccion",
                                          "total": "segundos"}))
    tie.to_csv(AQUI / "tiempos.csv", index=False)
    # solape al azar: filas de prueba cuyo grupo está en el entrenamiento
    filas = []
    for k in CONJUNTOS:
        datos = preparar(k)
        if datos["tipo"] != "agrupado":
            continue
        for n in TAMANOS:
            if n + N_PRUEBA > len(datos["y"]):
                continue
            for s in SEMILLAS:
                ent, pru, _, _ = particion(datos, "azar", n, s)
                cuenta = pd.Series(datos["clave"][ent]).value_counts()
                por_fila = cuenta.reindex(datos["clave"][pru]).fillna(0)
                filas.append({"conjunto": k, "n": n, "semilla": s,
                              "visto": float((por_fila > 0).mean()),
                              "filas_por_grupo": float(por_fila.mean())})
    sol = (pd.DataFrame(filas).groupby(["conjunto", "n"])
           [["visto", "filas_por_grupo"]].median().reset_index())
    sol.to_csv(AQUI / "solape.csv", index=False)
    # se muestran 15 observaciones de cada fichero escrito
    for nombre, df in (("resumen", res), ("por_conjunto", pc),
                       ("ventaja", ven), ("efecto_id", efe),
                       ("tiempos", tie), ("solape", sol)):
        print(f"--- {nombre}.csv")
        print(df.sample(min(15, len(df)), random_state=0).to_string())


def main() -> None:
    """Punto de entrada."""
    global RESULTADOS, TAMANOS, SEMILLAS
    ap = argparse.ArgumentParser()
    ap.add_argument("--etapa", choices=["datos", "medir", "resumir"],
                    required=True)
    ap.add_argument("--modelos", nargs="+", default=MODELOS)
    ap.add_argument("--conjuntos", nargs="+", default=CONJUNTOS)
    ap.add_argument("--tamanos", nargs="+", type=int, default=TAMANOS)
    ap.add_argument("--semillas", nargs="+", type=int, default=SEMILLAS)
    ap.add_argument("--salida", default=str(AQUI / "resultados.csv"))
    a = ap.parse_args()
    RESULTADOS, TAMANOS, SEMILLAS = Path(a.salida), a.tamanos, a.semillas
    if a.etapa == "datos":
        etapa_datos()
    elif a.etapa == "medir":
        etapa_medir(a.modelos, a.conjuntos)
    else:
        etapa_resumir()


if __name__ == "__main__":
    main()
