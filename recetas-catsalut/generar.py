"""Qué hay detrás de la variación de un indicador comercial farmacéutico.

Caso: las recetas que las farmacias de Cataluña facturan al Servei Català de
la Salut (CatSalut), publicadas en abierto mes a mes por región sanitaria,
edad, sexo y grupo terapéutico ATC. Es el registro de dispensación de un
mercado entero, y sirve para practicar las cuatro tareas de cualquier
análisis comercial: validar el dato, cuadrarlo con una segunda fuente,
construir los indicadores y explicar por qué se mueven.

Etapas, reejecutables (las páginas descargadas se guardan en ``crudo/``,
fuera del control de versiones):

1. ``catsalut``: agregados calculados en el servidor del portal de datos
   abiertos de la Generalitat (API Socrata, conjunto ``thrd-jj3r``) y los
   controles de calidad que se pueden contar sobre los 7,9 millones de filas
   sin descargarlas. Los dos agregados más finos (mes por ATC4 y mes por
   región y ATC1) se guardan completos en ``crudo/completo/`` y se publican
   protegidos (etapa ``proteger``).
2. ``proteger``: agrupa las celdas con una o dos recetas de cada mes (y de
   cada región, en el segundo agregado) en un grupo ``Z``, con una celda
   complementaria cuando el grupo no llega a tres; los totales por mes y por
   región no cambian, y ``proteccion.json`` resume lo agrupado.
3. ``sanidad``: las tablas mensuales de facturación de recetas del
   Ministerio de Sanidad por comunidad autónoma, de enero de 2016 al último
   mes publicado, para Cataluña, Andalucía y el total nacional.
4. ``resumen``: la serie mensual con su calendario laborable, el cuadre
   entre las dos fuentes, el modelo de calendario y estacionalidad con sus
   desviaciones, la descomposición de la variación del importe (calendario,
   actividad por día, mezcla de grupos y valor unitario por grupo), el grupo
   de dermatológicos y la continuidad de las regiones sanitarias.

Uso, desde la raíz del repositorio de datos::

    uv run --group generadores python recetas-catsalut/generar.py
    uv run --group generadores python recetas-catsalut/generar.py \\
        --etapa resumen   # sin red

Requisitos: unos 25 MB de descarga y cinco minutos. Los datos son agregados
publicados por las administraciones, sin identificadores directos; las celdas
con menos de tres recetas se publican agrupadas.
"""

import argparse
import html
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

import holidays
import numpy as np
import pandas as pd
from tqdm import tqdm

AQUI = Path(__file__).resolve().parent
CRUDO = AQUI / "crudo"
UA = {"User-Agent": "ManPlaNet-datos/1.0"}
PORTAL = "https://analisi.transparenciacatalunya.cat"
CONJUNTO = "thrd-jj3r"
SANIDAD = ("https://www.sanidad.gob.es/areas/farmacia/consumoMedicamentos/"
           "facturacionRecetas/totales/{anio}/{mes}.htm")
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
CCAA = ["CATALUÑA", "ANDALUCÍA", "NACIONAL"]
MEDIDAS = ("sum(nombre_receptes) as receptes, "
           "sum(nombre_envasos) as envasos, "
           "sum(import_integre) as importe, "
           "sum(aportacio_catsalut) as aportacio")
NUM = ["receptes", "envasos", "importe", "aportacio"]
# ventanas de doce meses que se comparan en la descomposición
ACTUAL = ("2024-11", "2025-10")
ANTERIOR = ("2023-11", "2024-10")
# regiones que cambian de límites con el Decret 116/2023
AFECTADAS = ["62", "67", "70", "75", "76", "78", "79"]
# zonas comparables a lo largo de toda la serie, para el cuadro de mando
ZONAS = {"61": ("LLE", "Lleida"), "63": ("EBR", "Terres de l'Ebre"),
         "64": ("GIR", "Girona"), "71": ("PIR", "Alt Pirineu i Aran"),
         **{c: ("BCN", "Barcelona, Penedès, Camp de Tarragona y Catalunya "
                "Central") for c in AFECTADAS},
         "SE": ("SE", "Sin especificar"), "AL": ("SE", "Sin especificar")}
GRUPOS = {"A": "Tracto alimentario y metabolismo",
          "B": "Sangre y órganos hematopoyéticos",
          "C": "Sistema cardiovascular", "D": "Dermatológicos",
          "G": "Sistema genitourinario y hormonas sexuales",
          "H": "Preparados hormonales sistémicos",
          "J": "Antiinfecciosos para uso sistémico",
          "L": "Antineoplásicos e inmunomoduladores",
          "M": "Sistema musculoesquelético", "N": "Sistema nervioso",
          "P": "Antiparasitarios, insecticidas y repelentes",
          "R": "Sistema respiratorio", "S": "Órganos de los sentidos",
          "V": "Varios", "X": "Sin código ATC",
          "Z": "Celdas con menos de tres recetas, agrupadas"}
# umbral de la protección: celdas con menos recetas se publican agrupadas
UMBRAL = 3
COMPLETO = CRUDO / "completo"
PROTEGIDOS = {"mes_atc4": ["any", "mes"],
              "mes_regio_atc1": ["any", "mes", "codi_regio_sanitaria"]}


def _leer(url: str, intentos: int = 4) -> bytes:
    """Descarga una URL con reintentos.

    Args:
        url: dirección completa.
        intentos: número máximo de intentos.

    Returns:
        El cuerpo de la respuesta.
    """
    for i in range(intentos):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            # un 404 o un 400 no se arreglan reintentando
            if e.code < 500 or i == intentos - 1:
                raise
            time.sleep(5 * (i + 1))
        except OSError:
            if i == intentos - 1:
                raise
            time.sleep(5 * (i + 1))
    raise RuntimeError(url)


def soql(params: dict[str, str], pagina: int = 50_000) -> pd.DataFrame:
    """Consulta SoQL paginada contra el conjunto del CatSalut.

    Args:
        params: parámetros ``$select``, ``$where``, ``$group``, ``$order``.
        pagina: filas por petición.

    Returns:
        Las filas devueltas, como texto.
    """
    filas, desde = [], 0
    while True:
        p = dict(params, **{"$limit": str(pagina), "$offset": str(desde)})
        url = (f"{PORTAL}/resource/{CONJUNTO}.json?"
               + urllib.parse.urlencode(p))
        lote = json.loads(_leer(url))
        filas += lote
        if len(lote) < pagina:
            return pd.DataFrame(filas)
        desde += pagina


def _numeros(df: pd.DataFrame) -> pd.DataFrame:
    """Convierte a número las columnas de medida presentes."""
    for c in NUM + ["filas"]:
        if c in df:
            df[c] = pd.to_numeric(df[c])
    return df


def etapa_catsalut() -> None:
    """Agregados y controles calculados en el servidor del portal."""
    vista = json.loads(_leer(f"{PORTAL}/api/views/{CONJUNTO}.json"))
    meta = {
        "conjunto": CONJUNTO,
        "nombre": vista["name"],
        "atribucion": vista.get("attribution"),
        "licencia": vista.get("attributionLink"),
        "datos_actualizados": datetime.fromtimestamp(
            vista["rowsUpdatedAt"], timezone.utc).date().isoformat(),
        "fecha_consulta": date.today().isoformat(),
        "columnas": [c["fieldName"] for c in vista["columns"]],
    }
    consultas = {
        "mes_atc4": {"$select": "any, mes, codi_atc_1, codi_atc_4, "
                     + MEDIDAS,
                     "$group": "any, mes, codi_atc_1, codi_atc_4",
                     "$order": "any, mes, codi_atc_1, codi_atc_4"},
        "mes_regio_atc1": {"$select": "any, mes, codi_regio_sanitaria, "
                           "codi_atc_1, " + MEDIDAS,
                           "$group": "any, mes, codi_regio_sanitaria, "
                           "codi_atc_1",
                           "$order": "any, mes, codi_regio_sanitaria, "
                           "codi_atc_1"},
        "mes_edat_sexe": {"$select": "any, mes, grup_edat, sexe, " + MEDIDAS,
                          "$group": "any, mes, grup_edat, sexe",
                          "$order": "any, mes, grup_edat, sexe"},
        "nomenclatura": {"$select": "codi_atc_1, atc_1, codi_atc_2, "
                         "codi_atc_3, codi_atc_4, atc_4, "
                         "min(any || mes) as desde, max(any || mes) as hasta,"
                         " count(*) as filas",
                         "$group": "codi_atc_1, atc_1, codi_atc_2, "
                         "codi_atc_3, codi_atc_4, atc_4",
                         "$order": "codi_atc_4, atc_4"},
        "regions": {"$select": "codi_regio_sanitaria, regio_sanitaria, "
                    "min(any || mes) as desde, max(any || mes) as hasta, "
                    "count(*) as filas",
                    "$group": "codi_regio_sanitaria, regio_sanitaria",
                    "$order": "codi_regio_sanitaria"},
        "edats": {"$select": "grup_edat, min(any || mes) as desde, "
                  "max(any || mes) as hasta, count(*) as filas",
                  "$group": "grup_edat", "$order": "grup_edat"},
        "filas_mes": {"$select": "any, mes, count(*) as filas",
                      "$group": "any, mes", "$order": "any, mes"},
    }
    COMPLETO.mkdir(parents=True, exist_ok=True)
    for nombre, params in tqdm(consultas.items(), desc="agregados"):
        # los agregados finos se guardan completos fuera del control de
        # versiones; la etapa proteger escribe su versión publicable
        destino = COMPLETO if nombre in PROTEGIDOS else AQUI
        _numeros(soql(params)).to_csv(destino / f"{nombre}.csv", index=False)

    # controles que se cuentan sin descargar las filas
    clave = "any, mes, codi_regio_sanitaria, grup_edat, sexe, codi_atc_4"
    controles = [
        ("filas", "total de filas del conjunto", None),
        ("nulos", "alguna medida vacía",
         "nombre_receptes is null or nombre_envasos is null or "
         "import_integre is null or aportacio_catsalut is null"),
        ("negativos", "alguna medida negativa",
         "nombre_receptes < 0 or nombre_envasos < 0 or "
         "import_integre < 0 or aportacio_catsalut < 0"),
        ("envases_bajo_recetas", "menos envases que recetas",
         "nombre_envasos < nombre_receptes"),
        ("aportacion_sobre_importe",
         "aportación del CatSalut mayor que el importe a PVP",
         "aportacio_catsalut > import_integre"),
        ("importe_cero_con_aportacion",
         "importe a PVP cero con aportación positiva",
         "import_integre = 0 and aportacio_catsalut > 0"),
        ("recetas_cero", "fila con cero recetas", "nombre_receptes = 0"),
        ("sin_region", "región «Sense especificar» o «Altres»",
         "codi_regio_sanitaria in ('SE', 'AL')"),
        ("sin_atc", "código ATC de primer nivel que no es del sistema ATC",
         "codi_atc_1 in ('SES', 'F', 'O', 'ALT')"),
        ("sin_edad_sexo", "edad o sexo «Sense especificar» o «Altres»",
         "grup_edat in ('Sense especificar', 'Altres') or "
         "sexe in ('Sense especificar', 'Altres')"),
    ]
    filas = []
    for nombre, descripcion, where in tqdm(controles, desc="controles"):
        p = {"$select": "count(*) as filas, " + MEDIDAS}
        if where:
            p["$where"] = where
        r = _numeros(soql(p)).iloc[0].to_dict()
        filas.append({"control": nombre, "descripcion": descripcion, **r})
    dup = soql({"$select": clave + ", count(*) as n", "$group": clave,
                "$having": "n > 1"})
    filas.append({"control": "claves_duplicadas",
                  "descripcion": "combinaciones de mes, región, edad, sexo "
                  "y ATC4 repetidas", "filas": len(dup)})
    pd.DataFrame(filas).to_csv(AQUI / "controles_servidor.csv", index=False)
    (AQUI / "catsalut_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n")


def _agrupar(df: pd.DataFrame, claves: list[str]) -> tuple[pd.DataFrame,
                                                          dict]:
    """Agrupa las celdas con menos de ``UMBRAL`` recetas de cada grupo.

    Dentro de cada combinación de ``claves`` (el mes, o el mes y la región),
    las filas con una o dos recetas se suman en una sola fila con el código
    ``Z``. Si esa suma no llega al umbral, se le añade la fila siguiente más
    pequeña (supresión complementaria). Las filas con cero recetas no se
    tocan: no corresponden a ninguna dispensación.

    Args:
        df: agregado completo, con ``codi_atc_1`` y las medidas de ``NUM``.
        claves: columnas que definen el grupo dentro del que se agrupa.

    Returns:
        El agregado publicable y el recuento de lo agrupado.
    """
    cuenta = {"celdas_pequenas": 0, "celdas_complementarias": 0,
              "recetas": 0, "importe": 0.0, "grupos_bajo_umbral": 0}
    partes = []
    for _, g in df.groupby(claves, sort=False):
        peq = g.receptes.between(1, UMBRAL - 1)
        if not peq.any():
            partes.append(g)
            continue
        sel = peq.copy()
        if g.loc[peq, "receptes"].sum() < UMBRAL:
            resto = g[g.receptes >= UMBRAL].sort_values(["receptes", "importe"])
            if len(resto):
                sel.loc[resto.index[0]] = True
                cuenta["celdas_complementarias"] += 1
        juntas = g[sel]
        fila = juntas.iloc[[0]].copy()
        fila["codi_atc_1"] = "Z"
        if "codi_atc_4" in fila:
            fila["codi_atc_4"] = "Z"
        for c in NUM:
            fila[c] = juntas[c].sum()
        if fila.receptes.iloc[0] < UMBRAL:
            cuenta["grupos_bajo_umbral"] += 1
        cuenta["celdas_pequenas"] += int(peq.sum())
        cuenta["recetas"] += int(juntas.receptes.sum())
        cuenta["importe"] += float(juntas.importe.sum())
        partes.append(pd.concat([g[~sel], fila]))
    out = pd.concat(partes).sort_values(claves + [c for c in ("codi_atc_1",
                                                              "codi_atc_4")
                                                  if c in df])
    cuenta["importe"] = round(cuenta["importe"], 2)
    return out, cuenta


def etapa_proteger() -> None:
    """Publica los agregados finos con las celdas pequeñas agrupadas."""
    COMPLETO.mkdir(parents=True, exist_ok=True)
    informe = {"umbral_recetas": UMBRAL}
    for nombre, claves in PROTEGIDOS.items():
        completo = COMPLETO / f"{nombre}.csv"
        if not completo.exists():
            # primera vez: el fichero publicado aún es el completo
            publicado = pd.read_csv(AQUI / f"{nombre}.csv", dtype=str)
            assert "Z" not in set(publicado.codi_atc_1), "ya está protegido"
            publicado.to_csv(completo, index=False)
        tipos = {c: str for c in claves + ["codi_atc_1", "codi_atc_4"]}
        df = _numeros(pd.read_csv(completo, dtype=tipos))
        prot, cuenta = _agrupar(df, claves)
        # los totales por grupo de claves no cambian
        a = df.groupby(claves)[NUM].sum()
        b = prot.groupby(claves)[NUM].sum()
        assert np.allclose(a.to_numpy(), b.loc[a.index].to_numpy(), rtol=0,
                           atol=0.01), nombre
        assert not prot.receptes.between(1, UMBRAL - 1).any() or \
            cuenta["grupos_bajo_umbral"], nombre
        prot.to_csv(AQUI / f"{nombre}.csv", index=False)
        informe[nombre] = cuenta
    (AQUI / "proteccion.json").write_text(
        json.dumps(informe, ensure_ascii=False, indent=2) + "\n")


def _tablas_sanidad(texto: str) -> list[dict]:
    """Extrae las filas de interés de una página mensual de Sanidad.

    Args:
        texto: HTML de la página.

    Returns:
        Una fila por magnitud y territorio con el valor del mes y el del
        mismo mes del año anterior.
    """
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", texto, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", " ", t))
    s = re.sub(r"\s+", " ", s)
    cab = list(re.finditer(r"TOTAL SISTEMA NACIONAL DE SALUD[A-Z ]*"
                           r"\(([A-ZÁÉÍÓÚ ]+)\)", s))
    filas = []
    for i, m in enumerate(cab):
        magnitud = m.group(1).strip().lower()
        if "medio" in magnitud:
            continue
        fin = cab[i + 1].start() if i + 1 < len(cab) else len(s)
        trozo = s[m.end():fin]
        for ccaa in CCAA:
            r = re.search(rf"(?<![A-ZÁÉÍÓÚ]){ccaa} (\d[\d.]*) (\d[\d.]*) ",
                          trozo)
            if r:
                filas.append({"magnitud": magnitud, "territorio": ccaa,
                              "valor": int(r.group(1).replace(".", "")),
                              "valor_anio_anterior":
                                  int(r.group(2).replace(".", ""))})
    return filas


def etapa_sanidad() -> None:
    """Tablas mensuales de facturación de recetas del Ministerio de Sanidad."""
    cache = CRUDO / "sanidad"
    cache.mkdir(parents=True, exist_ok=True)
    hoy = date.today()
    pendientes = [(a, m) for a in range(2016, hoy.year + 1)
                  for m in range(1, 13) if (a, m) < (hoy.year, hoy.month)]
    filas = []
    for anio, mes in tqdm(pendientes, desc="sanidad"):
        f = cache / f"{anio}-{mes:02d}.htm"
        if not f.exists():
            try:
                f.write_bytes(_leer(SANIDAD.format(anio=anio,
                                                   mes=MESES[mes - 1])))
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    continue
                raise
        for r in _tablas_sanidad(f.read_text(encoding="utf-8",
                                             errors="replace")):
            filas.append({"anio": anio, "mes": mes, **r})
    df = pd.DataFrame(filas)
    df["magnitud"] = df.magnitud.map({"recetas facturadas": "recetas",
                                      "envases facturados": "envases",
                                      "gasto farmacéutico": "gasto"})
    assert df.magnitud.notna().all(), "magnitud de Sanidad sin reconocer"
    # una tabla que repite cifra a cifra la del mes anterior es un error de
    # publicación, no un dato: se marca y no entra en el cuadre
    df = df.sort_values(["territorio", "magnitud", "anio", "mes"])
    previo = df.groupby(["territorio", "magnitud"])[
        ["valor", "valor_anio_anterior"]].shift(1)
    df["repite_mes_anterior"] = (
        (df.valor == previo.valor)
        & (df.valor_anio_anterior == previo.valor_anio_anterior))
    df.to_csv(AQUI / "sanidad.csv", index=False)


def calendario(meses: pd.PeriodIndex) -> pd.DataFrame:
    """Días laborables y sábados no festivos de cada mes en Cataluña.

    Args:
        meses: meses a calcular.

    Returns:
        Por mes, laborables de lunes a viernes y sábados, sin los festivos
        de ámbito estatal y autonómico (los locales no se cuentan).
    """
    fest = holidays.Spain(subdiv="CT", years=range(meses.min().year,
                                                   meses.max().year + 1))
    filas = []
    for p in meses:
        dias = pd.date_range(p.start_time, p.end_time, freq="D")
        libre = [d for d in dias if d.date() not in fest]
        filas.append({"periodo": str(p),
                      "laborables": sum(d.weekday() < 5 for d in libre),
                      "sabados": sum(d.weekday() == 5 for d in libre),
                      "festivos": sum(d.date() in fest for d in dias)})
    return pd.DataFrame(filas)


def _periodo(df: pd.DataFrame) -> pd.Series:
    """Columna ``AAAA-MM`` a partir de ``any`` y ``mes``."""
    return df["any"].astype(str) + "-" + df["mes"].astype(str).str.zfill(2)


def ajustar_modelo(serie: pd.DataFrame) -> tuple[dict, pd.DataFrame]:
    """Modelo log-lineal de envases con año, mes y calendario.

    Se ajusta por mínimos cuadrados, se marcan los meses con residuo
    robusto mayor que tres y se reajusta sin ellos.

    Args:
        serie: serie mensual con ``envasos``, ``laborables`` y ``sabados``.

    Returns:
        Coeficientes y diagnóstico, y la serie con ajuste y residuo.
    """
    d = serie.copy()
    anio = pd.get_dummies(d.periodo.str[:4], prefix="a", drop_first=False)
    mes = pd.get_dummies(d.periodo.str[5:], prefix="m", drop_first=True)
    X = pd.concat([anio, mes, d[["laborables", "sabados"]]], axis=1)
    X = X.astype(float).to_numpy()
    y = np.log(d.envasos.to_numpy())
    usar = np.ones(len(d), bool)
    for _ in range(3):
        b, *_ = np.linalg.lstsq(X[usar], y[usar], rcond=None)
        res = y - X @ b
        mad = np.median(np.abs(res[usar] - np.median(res[usar])))
        escala = 1.4826 * mad
        nuevo = np.abs(res) / escala <= 3
        if (nuevo == usar).all():
            break
        usar = nuevo
    # sin calendario, para medir cuánto explica
    Xs = X[:, :-2]
    bs, *_ = np.linalg.lstsq(Xs[usar], y[usar], rcond=None)
    ss = lambda r: float(((r - r.mean()) ** 2).sum())
    r_con = (y - X @ b)[usar]
    r_sin = (y - Xs @ bs)[usar]
    d["ajuste"] = np.exp(X @ b)
    d["residuo"] = res
    d["z"] = res / escala
    d["atipico"] = ~usar
    coef = {"beta_laborable": float(b[-2]), "beta_sabado": float(b[-1]),
            "peso_sabado": float(b[-1] / b[-2]),
            "escala_residuo": float(escala),
            "meses_ajuste": int(usar.sum()),
            "meses_atipicos": [p for p, u in zip(d.periodo, usar) if not u],
            "var_residual_con_calendario": ss(r_con),
            "var_residual_sin_calendario": ss(r_sin),
            "parte_explicada_calendario": 1 - ss(r_con) / ss(r_sin)}
    return coef, d


def _lm(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Media logarítmica de dos vectores positivos."""
    return np.where(np.isclose(a, b), a, (a - b) / (np.log(a) - np.log(b)))


def lmdi(g0: pd.DataFrame, g1: pd.DataFrame, de0: float,
         de1: float) -> pd.DataFrame:
    """Descomposición LMDI-I aditiva de la variación del importe.

    El importe de cada grupo es ``días equivalentes × envases por día ×
    cuota del grupo × importe medio por envase del grupo``; cada término
    recibe la parte de la variación que le corresponde, sin residuo. Los
    grupos que solo existen en una de las dos ventanas van aparte.

    Args:
        g0: por grupo, ``envasos`` e ``importe`` de la ventana base.
        g1: lo mismo en la ventana comparada.
        de0: días equivalentes de la ventana base.
        de1: días equivalentes de la ventana comparada.

    Returns:
        Por grupo, los cuatro efectos y la variación total.
    """
    g = g0.join(g1, how="outer", lsuffix="0", rsuffix="1").fillna(0)
    ambos = (g.envasos0 > 0) & (g.envasos1 > 0) & (g.importe0 > 0) \
        & (g.importe1 > 0)
    E0, E1 = g.loc[ambos, "envasos0"].sum(), g.loc[ambos, "envasos1"].sum()
    h = g[ambos]
    w = _lm(h.importe1.to_numpy(), h.importe0.to_numpy())
    s0, s1 = h.envasos0 / E0, h.envasos1 / E1
    p0 = h.importe0 / h.envasos0
    p1 = h.importe1 / h.envasos1
    out = pd.DataFrame(index=g.index)
    out.loc[ambos, "calendario"] = w * np.log(de1 / de0)
    out.loc[ambos, "actividad"] = w * np.log((E1 / de1) / (E0 / de0))
    out.loc[ambos, "mezcla"] = w * np.log(s1 / s0)
    out.loc[ambos, "precio"] = w * np.log(p1 / p0)
    out.loc[~ambos, "altas_bajas"] = (g.importe1 - g.importe0)[
        ~ambos]
    out = out.fillna(0)
    out["total"] = g.importe1 - g.importe0
    out["importe0"], out["importe1"] = g.importe0, g.importe1
    return out


def etapa_resumen() -> None:
    """Serie, cuadre, modelo, descomposición, dermatológicos y regiones."""
    a4 = pd.read_csv(AQUI / "mes_atc4.csv", dtype={"mes": str, "any": str})
    a4["periodo"] = _periodo(a4)
    serie = a4.groupby("periodo")[NUM].sum().reset_index()
    cal = calendario(pd.PeriodIndex(serie.periodo, freq="M"))
    serie = serie.merge(cal, on="periodo")

    # cuadre con Sanidad: el mismo mes en su propia página
    san = pd.read_csv(AQUI / "sanidad.csv")
    san["periodo"] = (san.anio.astype(str) + "-"
                      + san.mes.astype(str).str.zfill(2))
    repetidas = san[san.repite_mes_anterior]
    san = san[~san.repite_mes_anterior]
    cat = san[san.territorio == "CATALUÑA"].pivot_table(
        index="periodo", columns="magnitud", values="valor")
    cat.columns = [f"sanidad_{c}" for c in cat.columns]
    serie = serie.merge(cat, left_on="periodo", right_index=True, how="left")
    serie.to_csv(AQUI / "serie_mensual.csv", index=False)

    c = serie.dropna(subset=["sanidad_gasto"]).copy()
    c["unidades_sanidad"] = c.sanidad_envases.fillna(c.sanidad_recetas)
    c["unidades_catsalut"] = np.where(c.sanidad_envases.notna(), c.envasos,
                                      c.receptes)
    c["unidad"] = np.where(c.sanidad_envases.notna(), "envases", "recetas")
    c["ratio_unidades"] = c.unidades_catsalut / c.unidades_sanidad
    c["ratio_gasto"] = c.aportacio / c.sanidad_gasto
    for col in ["unidades_catsalut", "unidades_sanidad", "aportacio",
                "sanidad_gasto"]:
        c[f"ia_{col}"] = c[col].pct_change(12, fill_method=None)
    c.to_csv(AQUI / "cuadre.csv", index=False)

    # revisiones de Sanidad: el dato del mes frente al que da un año después
    sig = san[["territorio", "magnitud", "anio", "mes",
               "valor_anio_anterior"]].copy()
    sig["anio"] -= 1
    rev = san.merge(sig, on=["territorio", "magnitud", "anio", "mes"],
                    suffixes=("", "_siguiente"))
    rev["revision"] = (rev.valor_anio_anterior_siguiente / rev.valor) - 1
    rev[["territorio", "magnitud", "periodo", "valor",
         "valor_anio_anterior_siguiente", "revision"]].to_csv(
        AQUI / "revisiones_sanidad.csv", index=False)

    # modelo de calendario y estacionalidad
    coef, mod = ajustar_modelo(serie)
    w = coef["peso_sabado"]
    mod["dias_equivalentes"] = mod.laborables + w * mod.sabados
    medio = mod.groupby(mod.periodo.str[5:]).dias_equivalentes.transform(
        "mean")
    factor = np.exp(coef["beta_laborable"] * (mod.dias_equivalentes - medio))
    mod["envasos_ajustados"] = mod.envasos / factor
    mod["ia_bruta"] = mod.envasos.pct_change(12, fill_method=None)
    mod["ia_ajustada"] = mod.envasos_ajustados.pct_change(12, fill_method=None)
    mod.to_csv(AQUI / "modelo_mensual.csv", index=False)
    (AQUI / "modelo.json").write_text(
        json.dumps(coef, ensure_ascii=False, indent=2) + "\n")

    # descomposición de doce meses contra los doce anteriores
    def ventana(df: pd.DataFrame, v: tuple[str, str]) -> pd.DataFrame:
        return df[(df.periodo >= v[0]) & (df.periodo <= v[1])]

    de = {k: ventana(mod, v).dias_equivalentes.sum()
          for k, v in (("0", ANTERIOR), ("1", ACTUAL))}
    g = {k: ventana(a4, v).groupby(["codi_atc_1", "codi_atc_4"])[
        ["envasos", "importe"]].sum()
        for k, v in (("0", ANTERIOR), ("1", ACTUAL))}
    desc = lmdi(g["0"], g["1"], de["0"], de["1"]).reset_index()
    desc.to_csv(AQUI / "descomposicion_atc4.csv", index=False)
    (AQUI / "ventanas.json").write_text(json.dumps(
        {"actual": ACTUAL, "anterior": ANTERIOR,
         "dias_equivalentes_actual": de["1"],
         "dias_equivalentes_anterior": de["0"]}, indent=2) + "\n")

    # dermatológicos: la misma descomposición dentro del grupo D
    d0, d1 = (x.loc["D"] for x in (g["0"], g["1"]))
    dd = lmdi(d0, d1, de["0"], de["1"]).reset_index()
    dd.to_csv(AQUI / "descomposicion_dermatologicos.csv", index=False)

    # regiones: continuidad del conjunto afectado por el decreto
    r = pd.read_csv(AQUI / "mes_regio_atc1.csv",
                    dtype={"mes": str, "any": str,
                           "codi_regio_sanitaria": str})
    r["periodo"] = _periodo(r)
    reg = r.groupby(["periodo", "codi_regio_sanitaria"])[NUM].sum()
    reg.reset_index().to_csv(AQUI / "regiones_mes.csv", index=False)

    # modelo en estrella para un cuadro de mando (Power BI u otro): una tabla
    # de hechos mensual por zona comparable y grupo ATC de primer nivel
    est = AQUI / "cuadro"
    est.mkdir(exist_ok=True)
    r["zona"] = r.codi_regio_sanitaria.map(lambda c: ZONAS[c][0])
    r["grupo"] = r.codi_atc_1.where(r.codi_atc_1.isin(list(GRUPOS)), "X")
    assert r.zona.notna().all(), "región sin zona"
    hechos = r.groupby(["periodo", "zona", "grupo"])[NUM].sum()
    # producto completo de meses, zonas y grupos: el agregado del servidor solo
    # devuelve combinaciones con filas, de modo que una ausente es actividad
    # nula (sobre todo en el grupo Z de la protección), y se escribe como cero
    completo = pd.MultiIndex.from_product(
        [sorted(r.periodo.unique()), sorted(set(z for z, _ in ZONAS.values())),
         list(GRUPOS)], names=["periodo", "zona", "grupo"])
    hechos = hechos.reindex(completo, fill_value=0).reset_index()
    hechos.insert(0, "fecha", hechos.pop("periodo") + "-01")
    hechos[["importe", "aportacio"]] = hechos[["importe", "aportacio"]].round(2)
    hechos.to_csv(est / "hechos.csv", index=False)
    pd.DataFrame(sorted(set(ZONAS.values())),
                 columns=["zona", "nombre"]).to_csv(est / "dim_zona.csv",
                                                    index=False)
    pd.DataFrame(list(GRUPOS.items()), columns=["grupo", "nombre"]).to_csv(
        est / "dim_grupo.csv", index=False)
    calm = serie[["periodo", "laborables", "sabados", "festivos"]].copy()
    calm.insert(0, "fecha", calm.pop("periodo") + "-01")
    calm["anio"] = calm.fecha.str[:4].astype(int)
    calm["mes"] = calm.fecha.str[5:7].astype(int)
    calm.to_csv(est / "calendario.csv", index=False)
    # la suma de los hechos ha de cuadrar con la serie mensual
    tot = hechos.groupby("fecha")[NUM].sum().reset_index(drop=True)
    assert np.allclose(tot.envasos, serie.envasos), "hechos sin cuadrar"

    # controles hechos en local sobre los agregados
    nom = pd.read_csv(AQUI / "nomenclatura.csv", dtype=str)
    edats = pd.read_csv(AQUI / "edats.csv", dtype=str)
    meses = pd.period_range(serie.periodo.min(), serie.periodo.max(),
                            freq="M").astype(str)
    jerarquia = nom[nom.codi_atc_1.isin(list("ABCDGHJLMNPRSV"))]
    # cada nivel ha de empezar por el código del nivel superior
    rotos = jerarquia[~jerarquia.apply(
        lambda f: f.codi_atc_4.startswith(f.codi_atc_3)
        and f.codi_atc_3.startswith(f.codi_atc_2)
        and f.codi_atc_2.startswith(f.codi_atc_1), axis=1)]
    varios = nom.groupby("codi_atc_4").atc_4.nunique()
    meta = json.loads((AQUI / "catsalut_meta.json").read_text())
    ultimo = serie.periodo.max()
    ult_san = san.periodo.max()
    loc = [
        {"control": "meses_ausentes",
         "descripcion": "meses sin datos entre el primero y el último",
         "filas": len(set(meses) - set(serie.periodo))},
        {"control": "jerarquia_atc_rota",
         "descripcion": "códigos ATC4 que no empiezan por su ATC3, ATC2 "
         "y ATC1", "filas": len(rotos)},
        {"control": "atc4_con_varios_nombres",
         "descripcion": "códigos ATC4 con más de una descripción",
         "filas": int((varios > 1).sum())},
        {"control": "etiquetas_edad",
         "descripcion": "etiquetas de grupo de edad distintas (tramos "
         "escritos de dos formas)", "filas": len(edats)},
        {"control": "ultimo_mes", "descripcion": "último mes publicado",
         "valor": ultimo},
        {"control": "ultimo_mes_sanidad",
         "descripcion": "último mes publicado por Sanidad", "valor": ult_san},
        {"control": "tablas_sanidad_repetidas",
         "descripcion": "tablas de Sanidad que repiten las del mes anterior",
         "filas": len(repetidas),
         "valor": " ".join(sorted(set(repetidas.periodo + " "
                                      + repetidas.magnitud)))},
        {"control": "datos_actualizados",
         "descripcion": "fecha de la última carga de filas en el portal",
         "valor": meta["datos_actualizados"]},
    ]
    pd.DataFrame(loc).to_csv(AQUI / "controles_locales.csv", index=False)


def main() -> None:
    """Ejecuta las etapas pedidas."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--etapa", choices=["catsalut", "proteger", "sanidad",
                                        "resumen"])
    etapas = {"catsalut": etapa_catsalut, "proteger": etapa_proteger,
              "sanidad": etapa_sanidad,
              "resumen": etapa_resumen}
    elegida = ap.parse_args().etapa
    for nombre, f in etapas.items():
        if elegida in (None, nombre):
            print(f"· {nombre}")
            f()


if __name__ == "__main__":
    main()
