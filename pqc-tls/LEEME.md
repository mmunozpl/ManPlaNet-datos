# Adopción postcuántica en TLS: intercambio de claves y autenticación

Medición que acompaña a la entrada «La IA y la criptografía de internet. Qué
se ha descubierto y hasta dónde llega la migración postcuántica». Observa,
en servidores web reales, las dos partes de la migración postcuántica de TLS:
el intercambio de claves que negocia cada servidor y la clave y las firmas
con que se autentica.

## Diseño

- **Lista**: Tranco, edición del 3 de diciembre de 2026 (identificador
  `94LV2`: 30 días, cinco fuentes, un millón de dominios).
- **Conjuntos**: los 1.000 primeros dominios de la lista (`mundo` en el CSV),
  los 1.000 primeros del dominio español `.es` (de los 5.179 de la lista, sin
  los `.gob.es`) y los 80 `.gob.es` de
  la lista. Un dominio pertenece a los dos primeros: 2.080 observaciones de
  2.079 dominios.
- **Sondeo**: con OpenSSL 3.6.3, una conexión al puerto 443 con SNI que
  ofrece, por este orden, X25519MLKEM768, X25519, P-256 y P-384; si el
  dominio no completa el handshake, se repite con el prefijo `www.`. Si se
  negocia TLS 1.3, una segunda conexión ofrece solo MLKEM1024 y MLKEM768.
  Dieciséis conexiones simultáneas y diez segundos de espera máxima. No se
  envía ninguna petición HTTP.
- **Registro**: protocolo, grupo negociado, firma del servidor en el
  handshake (no existe con transporte RSA estático de TLS 1.2) y certificado
  final (tipo y tamaño de la clave pública, algoritmo de firma de la
  autoridad emisora y emisor). No se examina la cadena ni se exige que el
  certificado sea válido.
- **Resumen**: proporciones por conjunto con su intervalo de Wilson al 95 %.

## Ficheros

| Fichero | Contenido |
|---|---|
| `sondeo.csv` | una fila por dominio y conjunto: `fecha`, `id`, `muestra`, `ok`, `protocolo`, `grupo`, `hibrido`, `firma_apreton`, `verificado`, `cert_clave`, `cert_bits`, `cert_firma`, `cert_emisor`, `mlkem_puro`, `mlkem_puro_grupo`, `error` |
| `resumen.csv` | por conjunto y medida: `k`, `n`, proporción e intervalo de Wilson |
| `lista_meta.json` | recuentos de la lista y de los conjuntos |
| `sondeo_meta.json` | fecha, versión de OpenSSL, lista y grupos ofrecidos |

En `cert_clave`, «ECDSA P-256» y «ECDSA P-384» designan claves públicas de
curva elíptica sobre esas curvas.

## Dominios sin nombre

`sondeo.csv` identifica cada dominio con un código (`id`), un resumen de su
nombre con una sal aleatoria que no se publica. No lleva el nombre, el
puesto en la lista ni el nombre de servidor al que se conectó, y sus filas
van ordenadas por conjunto y código. Los emisores de certificado con menos
de diez observaciones se agrupan en «otros», porque un emisor poco frecuente
puede ser la autoridad propia de una organización. El fichero completo y la
sal quedan en `crudo/`, fuera del control de versiones. Quien repita el
sondeo obtiene su propio fichero completo.

## Procedencia y licencia

- La lista Tranco se descarga de `tranco-list.eu` por su identificador y no
  se redistribuye. Victor Le Pochat et al., «Tranco: A Research-Oriented Top
  Sites Ranking Hardened Against Manipulation», NDSS 2019.
- El resultado del sondeo es medición propia, bajo CC BY 4.0. No interviene
  ningún dato de ninguna persona.

## Reproducir

```bash
uv run python pqc-tls/generar.py --etapa resumen  # recalcula resumen.csv
uv run python pqc-tls/generar.py                  # lista, sondeo y resumen
```

La primera orden trabaja sobre el `sondeo.csv` publicado y no abre ninguna
conexión. La segunda repite la medición en vivo: necesita OpenSSL 3.5 o
posterior, tarda unos seis minutos y sobrescribe los ficheros, de modo que
se hace en otra copia del repositorio. Su resultado difiere del publicado,
porque los servidores cambian de configuración y la sal es nueva.
