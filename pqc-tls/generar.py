"""Cuánto TLS negocia ya un intercambio de claves postcuántico.

Caso: entre el 30 de noviembre y el 3 de diciembre de 2026, Anthropic publicó
resultados sobre retículos y la ONCD, la NSA, la CISA, el NCSC y varias
tecnológicas pidieron acelerar la migración a la criptografía postcuántica.
Esta medición observa, en servidores web reales, las dos partes de esa
migración en TLS: el intercambio de claves (que protege el tráfico frente a
quien lo guarde hoy para descifrarlo mañana) y la autenticación (la clave y
las firmas con que el servidor prueba su identidad).

Etapas, reejecutables (lo descargado y lo que nombra dominios se guarda en
``crudo/``, fuera del control de versiones):

1. ``lista``: la lista Tranco fijada por su identificador y tres conjuntos:
   los 1.000 primeros dominios de la lista, los 1.000 primeros con dominio de
   primer nivel ``.es`` (sin ``.gob.es``) y todos los ``.gob.es``.
2. ``sondeo``: por dominio, un handshake TLS al puerto 443 que ofrece primero
   el grupo híbrido X25519MLKEM768 y después los clásicos (X25519, P-256 y
   P-384), y, si el servidor habla TLS 1.3, un segundo que ofrece solo
   ML-KEM puro (MLKEM1024 y MLKEM768). Del primero se guardan el protocolo,
   el grupo negociado, la firma del servidor en el handshake y el certificado
   final (tipo y tamaño de la clave pública, algoritmo de firma de la
   autoridad emisora y emisor). El fichero que se publica, ``sondeo.csv``,
   identifica cada dominio con un código y no lleva su nombre ni su puesto;
   el completo queda en ``crudo/``.
3. ``resumen``: proporciones por conjunto con su intervalo de Wilson al 95 %.

Uso, desde la raíz del repositorio de datos::

    uv run python pqc-tls/generar.py                  # todas
    uv run python pqc-tls/generar.py --etapa resumen  # una sola, sin red

Requisitos: OpenSSL 3.5 o posterior en el PATH (el primero con ML-KEM en
TLS), unos 15 MB de descarga y pocos minutos. Una conexión por dominio y
prueba; no se envía ninguna petición HTTP.
"""

import argparse
import hashlib
import io
import json
import math
import re
import secrets
import subprocess
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import pandas as pd
from tqdm import tqdm

AQUI = Path(__file__).resolve().parent
CRUDO = AQUI / "crudo"
UA = {"User-Agent": "Mozilla/5.0"}
TRANCO_ID = "94LV2"  # lista del 03-12-2026 (30 días, cinco proveedores)
TRANCO = f"https://tranco-list.eu/download/{TRANCO_ID}/1000000"
N_MUESTRA = 1000
HILOS = 16
ESPERA = 10  # segundos por conexión
MIN_EMISOR = 10  # observaciones mínimas para publicar el nombre de un emisor

GRUPOS_HIBRIDO = "X25519MLKEM768:X25519:secp256r1:secp384r1"
GRUPOS_PURO = "MLKEM1024:MLKEM768"
HIBRIDOS = {"X25519MLKEM768", "SecP256r1MLKEM768", "SecP384r1MLKEM1024",
            "X448MLKEM1024"}


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """Intervalo de Wilson para una proporción.

    Args:
        k: éxitos.
        n: ensayos.
        z: cuantil normal (95 % por defecto).

    Returns:
        Límites inferior y superior, en tanto por uno.
    """
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    c = z * z / n
    centro = (p + c / 2) / (1 + c)
    radio = z * math.sqrt(p * (1 - p) / n + c / (4 * n)) / (1 + c)
    return (max(0.0, centro - radio), min(1.0, centro + radio))


def etapa_lista() -> None:
    """Descarga la lista Tranco fijada y escribe las tres muestras."""
    CRUDO.mkdir(exist_ok=True)
    zipf = CRUDO / f"tranco-{TRANCO_ID}.csv.zip"
    if not zipf.exists():
        req = urllib.request.Request(TRANCO, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            datos = r.read()
        # se guarda tal cual; si el servidor no da zip, se empaqueta aquí
        if datos[:2] != b"PK":
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                z.writestr("top-1m.csv", datos)
            datos = buf.getvalue()
        zipf.write_bytes(datos)
    with zipfile.ZipFile(zipf) as z:
        nombre = z.namelist()[0]
        tr = pd.read_csv(z.open(nombre), header=None,
                         names=["puesto", "dominio"])
    tr["dominio"] = tr.dominio.str.lower().str.strip()
    gob = tr[tr.dominio.str.endswith(".gob.es")]
    es = tr[tr.dominio.str.endswith(".es")
            & ~tr.dominio.str.endswith(".gob.es")]
    muestras = pd.concat([
        tr.head(N_MUESTRA).assign(muestra="mundo"),
        es.head(N_MUESTRA).assign(muestra="es"),
        gob.assign(muestra="gob.es"),
    ], ignore_index=True)
    muestras.to_csv(CRUDO / "muestras.csv", index=False)
    (AQUI / "lista_meta.json").write_text(json.dumps(
        {"tranco": TRANCO_ID, "dominios_lista": len(tr),
         "es_en_lista": len(es), "gob_es_en_lista": len(gob),
         "filas_muestras": len(muestras),
         "dominios_distintos": int(muestras.dominio.nunique())},
        ensure_ascii=False, indent=2) + "\n")
    print(f"lista {TRANCO_ID}: {len(tr):,} dominios; "
          f"{(muestras.muestra == 'mundo').sum()} primeros, "
          f"{(muestras.muestra == 'es').sum()} .es (de {len(es):,}), "
          f"{len(gob)} .gob.es")
    # se muestran 15 observaciones aleatorias
    print(muestras.sample(15, random_state=2026).to_string(index=False))


def _s_client(host: str, grupos: str) -> tuple[int, str]:
    """Abre un handshake TLS con OpenSSL y devuelve su salida.

    Args:
        host: nombre al que se conecta y que se envía como SNI.
        grupos: lista de grupos de intercambio de claves, en orden.

    Returns:
        Código de salida y texto combinado de la salida.
    """
    orden = ["openssl", "s_client", "-connect", f"{host}:443",
             "-servername", host, "-groups", grupos]
    try:
        r = subprocess.run(orden, input=b"", capture_output=True,
                           timeout=ESPERA)
    except subprocess.TimeoutExpired:
        return (124, "timeout")
    return (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace"))


def _certificado(salida: str) -> dict:
    """Extrae del certificado del servidor la clave, la firma y el emisor.

    Args:
        salida: texto de ``openssl s_client``, con el certificado en PEM.

    Returns:
        Tipo y tamaño de la clave pública, algoritmo de firma y emisor.
    """
    m = re.search(r"-----BEGIN CERTIFICATE-----.+?-----END CERTIFICATE-----",
                  salida, re.S)
    if not m:
        return {}
    r = subprocess.run(["openssl", "x509", "-noout", "-text",
                        "-nameopt", "multiline,utf8"],
                       input=m.group(0).encode(), capture_output=True)
    t = r.stdout.decode("utf-8", "replace")
    if r.returncode:
        return {"cert_error": "no legible"}
    alg = _campo(r"Public Key Algorithm: (\S+)", t)
    bits = _campo(r"Public-Key: \((\d+) bit\)", t)
    curva = _campo(r"NIST CURVE: (\S+)", t) or _campo(r"ASN1 OID: (\S+)", t)
    if alg == "rsaEncryption":
        clave = "RSA"
    elif alg == "id-ecPublicKey":
        clave = f"ECDSA {curva}"
    else:
        clave = alg
    emisor = re.search(r"Issuer:\n(?:.*\n)*?\s+organizationName\s+=\s+(.+)",
                       t)
    return {"cert_clave": clave,
            "cert_bits": int(bits) if bits else None,
            "cert_firma": _campo(r"Signature Algorithm: (\S+)", t),
            "cert_emisor": emisor.group(1).strip() if emisor else None}


def _campo(patron: str, salida: str) -> str | None:
    m = re.search(patron, salida)
    return m.group(1).strip() if m else None


def sondear(dominio: str) -> dict:
    """Sondea un dominio, y su ``www.`` si el dominio desnudo no responde.

    Args:
        dominio: dominio registrable de la lista.

    Returns:
        Fila con el resultado de las dos pruebas.
    """
    fila = {"dominio": dominio}
    for host in (dominio, f"www.{dominio}"):
        rc, sal = _s_client(host, GRUPOS_HIBRIDO)
        # la línea «New,» da la versión de la suite, no la negociada
        if _campo(r"New, (TLSv[\d.]+|SSLv\d)", sal):
            proto = _campo(r"Protocol\s*: (TLSv[\d.]+|SSLv\d)", sal)
            break
    else:
        fila["ok"] = False
        fila["error"] = ("timeout" if sal == "timeout" else
                         _campo(r"(Name or service not known|Connection "
                                r"refused|No route to host|alert [a-z ]+|"
                                r"Connection reset by peer|wrong version "
                                r"number|unexpected eof)", sal) or "otro")
        return fila
    grupo = (_campo(r"Negotiated TLS1\.3 group: (\S+)", sal)
             or _campo(r"(?:Peer|Server) Temp Key: ([^,\n]+)", sal)
             # sin clave efímera, la suite usa transporte de clave RSA
             or "RSA estático")
    fila.update({"ok": True, "host": host, "protocolo": proto,
                 "grupo": grupo,
                 "hibrido": grupo in HIBRIDOS,
                 "firma_apreton": _campo(r"Peer signature type: (\S+)", sal),
                 "verificado": "Verification: OK" in sal})
    fila.update(_certificado(sal))
    if proto == "TLSv1.3":
        rc2, sal2 = _s_client(host, GRUPOS_PURO)
        g2 = _campo(r"Negotiated TLS1\.3 group: (\S+)", sal2)
        fila["mlkem_puro"] = bool(g2) and g2.startswith("MLKEM")
        fila["mlkem_puro_grupo"] = g2 if fila["mlkem_puro"] else None
    return fila


def publicable(s: pd.DataFrame) -> pd.DataFrame:
    """Sustituye el nombre de cada dominio por un código y quita su puesto.

    El código es un resumen del nombre con una sal aleatoria que no se
    publica (``crudo/sal.txt``): el mismo dominio recibe el mismo código en
    los conjuntos en que aparezca, y el código no permite volver al nombre.
    Las filas se ordenan por conjunto y código, para que su orden tampoco
    reproduzca el de la lista. Los emisores de certificado con menos de
    ``MIN_EMISOR`` observaciones se agrupan en «otros».

    Args:
        s: resultado completo del sondeo, con ``dominio``, ``host`` y
            ``puesto``.

    Returns:
        La tabla sin esas tres columnas y con la columna ``id``.
    """
    f = CRUDO / "sal.txt"
    if not f.exists():
        f.write_text(secrets.token_hex(16))
    sal = f.read_text().strip()
    p = s.copy()
    p.insert(2, "id", [hashlib.sha256(f"{sal}:{d}".encode()).hexdigest()[:12]
                       for d in p.dominio])
    # un emisor poco frecuente puede ser la autoridad propia de una empresa
    n = p.cert_emisor.map(p.cert_emisor.value_counts())
    p.loc[p.cert_emisor.notna() & (n < MIN_EMISOR), "cert_emisor"] = "otros"
    orden = {"mundo": 0, "es": 1, "gob.es": 2}
    p = p.assign(_o=p.muestra.map(orden)).sort_values(["_o", "id"])
    return p.drop(columns=["dominio", "host", "puesto", "_o"]).reset_index(
        drop=True)


def etapa_sondeo() -> None:
    """Sondea las tres muestras y guarda una fila por dominio."""
    m = pd.read_csv(CRUDO / "muestras.csv")
    version = subprocess.run(["openssl", "version"], capture_output=True,
                             text=True).stdout.strip()
    unicos = list(dict.fromkeys(m.dominio))
    with ThreadPoolExecutor(HILOS) as ex:
        filas = list(tqdm(ex.map(sondear, unicos), total=len(unicos),
                          desc="sondeo"))
    s = pd.DataFrame(filas)
    s = m.merge(s, on="dominio", how="left")
    s.insert(0, "fecha", date.today().isoformat())
    s.to_csv(CRUDO / "sondeo_completo.csv", index=False)
    s = publicable(s)
    s.to_csv(AQUI / "sondeo.csv", index=False)
    (AQUI / "sondeo_meta.json").write_text(json.dumps(
        {"fecha": date.today().isoformat(), "openssl": version,
         "tranco": TRANCO_ID, "grupos_hibrido": GRUPOS_HIBRIDO,
         "grupos_puro": GRUPOS_PURO, "espera_s": ESPERA},
        ensure_ascii=False, indent=2) + "\n")
    print(f"{version}; {s.ok.sum()} de {len(s)} respondieron")
    print(s.sample(15, random_state=2026)[
        ["muestra", "id", "protocolo", "grupo", "cert_clave",
         "cert_bits", "mlkem_puro"]].to_string(index=False))


def etapa_resumen() -> None:
    """Proporciones por muestra, con intervalo de Wilson."""
    s = pd.read_csv(AQUI / "sondeo.csv")
    filas = []
    for mu, g in s.groupby("muestra", sort=False):
        ok = g[g.ok == True]  # noqa: E712
        t13 = ok[ok.protocolo == "TLSv1.3"]
        rsa_ = ok[ok.cert_clave == "RSA"]
        medidas = {
            "responden": (len(ok), len(g)),
            "tls13": (len(t13), len(ok)),
            "hibrido": (int(ok.hibrido.sum()), len(ok)),
            "hibrido_sobre_tls13": (int(t13.hibrido.sum()), len(t13)),
            "mlkem_puro_sobre_tls13": (int(t13.mlkem_puro.eq(True).sum()),
                                       len(t13)),
            "cert_rsa": (len(rsa_), int(ok.cert_clave.notna().sum())),
            "cert_ecdsa": (int(ok.cert_clave.fillna("").str.startswith(
                "ECDSA").sum()), int(ok.cert_clave.notna().sum())),
            "cert_rsa_menor_3072": (int((rsa_.cert_bits < 3072).sum()),
                                    len(rsa_)),
            "cert_postcuantico": (int(ok.cert_clave.fillna("").str.contains(
                "ML-DSA|SLH-DSA|MLDSA").sum()),
                int(ok.cert_clave.notna().sum())),
        }
        for k, (a, n) in medidas.items():
            lo, hi = wilson(a, n)
            filas.append({"muestra": mu, "medida": k, "k": a, "n": n,
                          "proporcion": a / n if n else math.nan,
                          "ic95_inf": lo, "ic95_sup": hi})
    r = pd.DataFrame(filas)
    r.to_csv(AQUI / "resumen.csv", index=False)
    print(r.to_string(index=False))


ETAPAS = {"lista": etapa_lista, "sondeo": etapa_sondeo,
          "resumen": etapa_resumen}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--etapa", choices=list(ETAPAS))
    a = ap.parse_args()
    for nombre, f in ETAPAS.items():
        if a.etapa in (None, nombre):
            f()
