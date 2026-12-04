# [Datos] Mediciones que respaldan los artículos de manpla.net

🇪🇸 Español · 🇬🇧 [English](README.md)

**Manuel Muñoz Plá** · [ORCID 0009-0000-5714-912X](https://orcid.org/0009-0000-5714-912X)

[![Web](https://img.shields.io/badge/Web-manpla.net-009e73)](https://manpla.net)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--5714--912X-a6ce39)](https://orcid.org/0009-0000-5714-912X)
[![License](https://img.shields.io/badge/License-Apache--2.0-009e73)](LICENSE)
[![Binder](https://img.shields.io/badge/Binder-Cuadernos-009e73)](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main)
[![Reproducibilidad](https://img.shields.io/badge/Reproducibilidad-mensual-009e73)](https://github.com/mmunozpl/ManPlaNet-datos/actions/workflows/reproducibilidad.yml)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97_Hugging_Face-Space-ffd21e)](https://huggingface.co/spaces/ManPla/rag-sintetico)
[![Cite](https://img.shields.io/badge/Cite-BibTeX-009e73)](#cómo-citar)

**Resumen:** Cada artículo de [manpla.net](https://manpla.net) que afirma una
cifra la mide, y este repositorio guarda el soporte de esas cifras: la
instantánea de cada fuente en la fecha en que se tomó, la ficha de
procedencia que dice de dónde salió y qué contiene cada columna, y el guion
que la produce, para volver a tomarla. Son recuentos y metadatos, no las
fuentes: ninguna carpeta redistribuye un catálogo de vulnerabilidades, un
modelo, un artículo de arXiv ni una norma. Los datos de personas tampoco
entran, salvo el conjunto Adult del censo de 1994, que su licencia permite
redistribuir y que se guarda tal como lo publica su repositorio.

## Contenido

Una carpeta por medición. Dentro, el dato, su ficha y (cuando se conservó)
el guion:

```
.
├── kev/              # altas por día en el catálogo KEV de CISA, ventana mensual y entradas con triaje forense
│   └── instantaneas/ # toma fechada que anclan dos entradas de septiembre (2026-09-08)
├── hf-tendencia/     # los 100 repositorios en tendencia del Hub de Hugging Face
├── agi-tendencias/   # cuota anual de nueve términos en los resúmenes de arXiv
│   └── instantaneas/ # tomas fechadas que ancla una entrada concreta (2026-09-10, 2026-09-18)
├── arc-agi/          # el marcador verificado de ARC-AGI: puntuación, coste y arnés de cada evaluación, y la cabecera de Kaggle 2026
├── gauge-cuantizacion/ # la órbita de gauge bajo cuantización: agregados de los resultados del depósito 10.5281/zenodo.22904207 (versiones 1.0 y 2.1)
├── ijepa/            # simulación del muestreo de máscaras de I-JEPA
├── rag-sintetico/    # permisos en un RAG: 600 fragmentos sintéticos, 300 consultas, filtro antes o después
├── deepseek-kv/      # caché KV global por token en cuatro generaciones de DeepSeek, desde sus configs
├── euvd-kev/         # las dos listas de vulnerabilidades explotadas: el KEV de CISA y la EUVD de ENISA, entrada a entrada
├── netscaler/        # NetScaler ADC y Gateway en el KEV: publicación del CVE, alta, EU KEV y honeypots de Shadowserver
├── ens-certificados/ # el registro de certificados del ENS del CCN: categorías, certificadoras, alcances y vencimientos, sin nombres
├── aepd-correctivos/ # 780 resoluciones de la AEPD de 2024 a 2026: desenlace, importe, reducción y artículos, sin nombres
├── guardarrailes/    # modelos de decisión tipada como guardarraíles: el ataque del canal de opciones y la ola en Hugging Face
├── videovigilancia/  # reconocimiento facial y analítica de vídeo en los pliegos de videovigilancia de la Plataforma de Contratación
├── hf-activos/       # parámetros totales y activos por token en los 100 modelos en tendencia del Hub, tensor a tensor
├── nvd-fichas/       # estado de enriquecimiento de cada CVE publicado desde 2023 en el NVD, y si consta como explotado
├── parque-instalado/ # edad del fallo al entrar en el catálogo de explotadas, y cuota de cada versión de Windows en escritorio
├── evaluador-bucle/  # dos simulaciones sobre el evaluador dentro del bucle: el mejor de k semillas y el asaltante sin modelo
├── rsi-survey/       # el survey de automejora recursiva, codificado: los ocho mecanismos L5 y la ecuación 4 recalculada
├── transformers/     # configuración de los 600 modelos más descargados del Hub
├── sigma/            # metadatos de las 3 760 reglas de detección de SigmaHQ
├── adult/            # el conjunto Adult de UCI, sin modificar
├── polars-duckdb/    # Polars 2.0 y DuckDB 2.0 frente a sus 1.x: TPC-H a escala 10, el banco de agosto, 8 GiB de tope y la guía de migración
├── iso-27090/        # las 208 técnicas, 73 casos y 40 mitigaciones de MITRE ATLAS 2026.09 repartidos entre las nueve amenazas de ISO/IEC 27090, con prueba de sensibilidad
├── php2shell/        # PHP2Shell: cronología, demora del CVE al KEV, parche por sistema, versiones de PHP en WordPress y productos afectados
├── pam-minimo/       # un PAM mínimo en Docker Compose (OpenBao, Warpgate, OpenSSH, PostgreSQL): el laboratorio, las 36 comprobaciones y sus registros
├── datamart-wikipedia/ # un DataMart de Kimball en Docker Compose (RustFS, PostgreSQL, Airflow, dbt): el laboratorio, el DAG, el proyecto dbt, el medidor y sus CSV
├── sgsi-medido/     # un SGSI sobre los laboratorios publicados: mapa de seis marcos, riesgos, declaración de aplicabilidad, auditoría por código, indicadores, simulacro y plan director
├── grc-extendido/   # el GRC más allá del SGSI: roles NICE, requisitos por categoría (ENS y SP 800-53B), curva de pérdidas con VERIS, muestreo de controles, vigencia de certificados del ENS y artículos de seguridad en la AEPD
├── uplift-criteo/   # incrementalidad publicitaria sobre el dato abierto de Criteo (14 millones de filas): grupos, contrastes, potencia, modelos de uplift, segmentos y SQL
├── firma-pdf/       # firma de PDF en PAdES con pie visible y QR: peso del pie, tiempos de firma, legibilidad del QR con ZXing y sellos cualificados de la TSL española; la copia de la aplicación en herramienta/
├── biometria-hf/    # caras sintéticas y sus detectores en Hugging Face: aplicaciones y modelos de intercambio de caras frente a detectores, en marcha, descargas y qué mencionan sus fichas; instantánea del 26-11-2026
├── smaug-nemotron/  # leer un modelo de pesos abiertos sin ejecutarlo: censo de los tensores por rangos de bytes, rango de la diferencia, historial de la ficha, ruido de los bancos y código remoto de Smaug-Nemotron frente a su base; contraste con dos derivados e inventario de pares; evaluación del comportamiento de cinco modelos Qwen con XSTest y WildGuard
├── tabular-fundacional/ # TabPFN-3.5 y TabICLv2 frente a cuatro árboles de gradiente en siete conjuntos de BeyondArena, con particiones aleatorias, por grupos y temporales, tres tamaños y cinco semillas; los datos de origen no se redistribuyen
├── pqc-tls/         # adopción postcuántica en TLS: intercambio de claves y autenticación de 2.079 dominios de la lista Tranco (los 1.000 primeros, los 1.000 primeros del dominio español .es y los .gob.es) sondeados con OpenSSL; cada dominio va con un código, sin su nombre
├── recetas-catsalut/ # recetas facturadas al CatSalut: controles de calidad, cuadre con las tablas de Sanidad, modelo de calendario, descomposición del importe y un modelo en estrella para cuadros de mando
├── vigencia-boe/     # manifiesto diario de los 350 códigos electrónicos del BOE
├── pyproject.toml    # las versiones exactas con que se dibujaron las figuras
├── uv.lock           # el bloqueo: esas versiones y las de todo lo que arrastran
├── binder/           # lo que lee Binder: reflejo del bloqueo e intérprete
├── Dockerfile        # el mismo entorno, en un contenedor
├── comprobar.py      # ejecuta los cuadernos y compara lo que imprimen
├── huellas.json      # la huella de lo que imprime cada cuaderno
├── comprobar_fuentes.py  # pregunta a cada fuente pública si sigue respondiendo
├── fuentes.csv       # las fuentes que se comprueban
├── GLOSARIO.md       # la forma inglesa de cada término y cada columna
├── CITATION.cff
└── LICENSE
```

Cada carpeta lleva además un cuaderno, `reproducir.ipynb`, que carga el dato
de al lado, muestra la ficha y dibuja una figura. El entorno en que se
ejecutan está fijado en la raíz: `pyproject.toml` y `uv.lock`.

La ficha de cada carpeta se llama `INSTANTANEA.md` y lleva la fuente, la
fecha de extracción, la versión de la fuente cuando la publica, y una tabla
con el origen de cada columna. En `ijepa/` ese papel lo hace `resumen.json`,
con la semilla y los parámetros de la simulación.

## Afirmación → guion → dato

| Artículo | Guion | Dato |
|---|---|---|
| [CISA marca 58 fallos en los que parchear no basta: en tres días toca buscar al intruso](https://manpla.net/posts/tres-dias-y-un-triaje/) · [Limpio, y ya estaba dentro](https://manpla.net/posts/limpio-y-ya-estaba-dentro/) · [Veinticuatro horas y un formulario](https://manpla.net/posts/veinticuatro-horas-y-un-formulario/) | `kev/generar.py` | `kev/altas.csv`, `ventanas-mensuales.csv`, `triaje-forense.csv`, `resumen.json`; «Limpio» y «Veinticuatro horas» leen `kev/instantaneas/2026-09-08/altas.csv` |
| [El escaparate y el contador](https://manpla.net/posts/el-escaparate-y-el-contador/) | `hf-tendencia/generar.py` | `hf-tendencia/tendencia.csv` |
| [Hacia dónde mira la investigación en IA, contado en 546.663 resúmenes: cuatro términos bajan y world model sube](https://manpla.net/posts/cuatro-terminos-ya-han-tocado-techo/) | `agi-tendencias/generar.py` | `agi-tendencias/instantaneas/2026-09-10/cuotas.csv`, `comprobaciones.csv` |
| [I-JEPA predice la imagen sin dibujarla, y su receta de enmascarado deja siempre un borde sin tapar](https://manpla.net/posts/predecir-sin-dibujar/) | `ijepa/generar.py` | `ijepa/cobertura.csv`, `muestras.csv`, `resumen.json` |
| [Si el RAG comprueba los permisos después de buscar, el 93 % de las consultas leen documentos ajenos: el diseño que aguanta una inspección](https://manpla.net/posts/un-rag-que-aguante-una-inspeccion/) | `rag-sintetico/generar.py` · [demo](https://huggingface.co/spaces/ManPla/rag-sintetico) | `rag-sintetico/corpus.csv`, `consultas.csv`, `resumen.json` |
| [Cuatro capas de cuarenta](https://manpla.net/posts/cuatro-capas-de-cuarenta/) | `deepseek-kv/generar.py` | `deepseek-kv/generaciones.csv`, `configs/*.json` |
| [Qué hay dentro de un modelo de IA antes de la primera capa, y por qué texto e imagen comparten el resto](https://manpla.net/posts/antes-de-la-primera-capa/) | procedimiento en `INSTANTANEA.md`; el guion del sondeo no se conservó | `transformers/configs.csv` |
| medición de referencia, sin artículo propio | procedimiento en `INSTANTANEA.md`; el guion de la extracción no se conservó | `sigma/reglas.csv` |
| [Cinco de cada cien](https://manpla.net/posts/cinco-de-cada-cien/) | `hf-activos/generar.py` | `hf-activos/activos.csv`, `resumen.json` |
| [La llave mejora en meses y la cerradura se cambia en décadas: 12 de los 226 fallos explotados este año tienen diez años o más](https://manpla.net/posts/treinta-y-tres-mil-sin-ficha/) | `parque-instalado/generar.py` · `nvd-fichas/generar.py` | `parque-instalado/edades-por-anio.csv`, `altas-edades.csv`, `windows-versiones.csv` · `nvd-fichas/por-anio.csv`, `por-mes.csv`, `cve-estados.csv.gz` |
| [Seis de ocho IA que se mejoran a sí mismas heredan el mecanismo y ninguna acelera: el survey de “la última IA”, leído entero](https://manpla.net/posts/la-ultima-ia-leida-por-dentro/) | `rsi-survey/generar.py` · `agi-tendencias/generar.py` | `rsi-survey/l5-sistemas.csv`, `hci-eq4.csv`, `resumen.json` · `agi-tendencias/instantaneas/2026-09-18/cuotas.csv`, `comprobaciones.csv` |
| [Subir al 79,2 % en un marcador de IA sin saber nada: cómo se engaña a un evaluador y qué lo frena](https://manpla.net/posts/quien-vigila-al-evaluador/) | `evaluador-bucle/generar.py` | `evaluador-bucle/semillas.csv`, `asalto-serie.csv`, `asalto-por-tamano.csv`, `resumen.json` |
| [La misma IA saca un 62,7 o un 99,9 según quién la conecte al examen](https://manpla.net/posts/el-mismo-modelo-dos-arneses/) | `arc-agi/generar.py` · `agi-tendencias/generar.py` | `arc-agi/marcador.csv`, `frontera.csv`, `hueco-v2.csv`, `kaggle-2026.csv`, `resumen.json` · `agi-tendencias/cuotas.csv`, `comprobaciones.csv` |
| [Por qué la compresión a 4 bits rompe una simetría exacta de las redes: 92,26 puntos de caída entre dos copias del mismo modelo](https://manpla.net/posts/cuarenta-y-cuatro-de-cinco-mil/) | `gauge-cuantizacion/generar.py` · `extraer_fila.py` | `gauge-cuantizacion/orbita-ortogonal.csv`, `por-cabeza.csv`, `cola-gl.csv`, `cota-producto.csv`, `contraste-e2e.csv`, `escala-ocho-modelos.csv`, `ley-frontera-diagonal.csv`, `resumen.json` · `fila-w_o-pythia.csv` |
| [La llave mejora en meses y la cerradura se cambia en décadas](https://manpla.net/posts/treinta-y-tres-mil-sin-ficha/) | `euvd-kev/generar.py` | `euvd-kev/resumen.json`, `eu-kev.csv`, `ventanas-kev.csv`, `antiguedad-kev.csv`, `altas-mensuales.csv` |
| [Cuando el aviso llega después del ataque: NetScaler y qué hacer con un equipo que ya estuvo expuesto](https://manpla.net/posts/el-aviso-llega-despues/) | `netscaler/generar.py` | `netscaler/altas.csv`, `por-anio.csv`, `informes-ajenos.csv`, `resumen.json` |
| [Certificar antes, corregir después: el Esquema Nacional de Seguridad y los poderes de la AEPD, leídos en sus registros públicos](https://manpla.net/posts/certificar-y-corregir/) | `ens-certificados/generar.py` · `aepd-correctivos/generar.py` | `ens-certificados/salidas/certificados.csv`, `certificadoras.csv`, `vencimientos_mensuales.csv`, `resumen.csv` · `aepd-correctivos/salidas/resoluciones.csv`, `desenlaces_anuales.csv`, `importes_anuales.csv`, `serie_tipos.csv` |
| [Cuando la capacidad técnica se adelanta a la autorización: guardarraíles de IA y pliegos de videovigilancia](https://manpla.net/posts/quien-decide-que-pasa/) | `guardarrailes/generar.py` (GPU) · `ola.py` · `videovigilancia/generar.py` · `lista_rostros.py` | `guardarrailes/resumen_condiciones.csv`, `resumen_barrido.csv`, `validacion.csv`, `items_condiciones.csv.gz`, `ola_semanal.csv` · `videovigilancia/salidas/licitaciones_videovigilancia.csv`, `conteos_capacidad_nivel.csv`, `facial_contra_lista.csv` |
| [Mirar ya es tratar: el análisis exploratorio como primera obligación legal y primera fuente de errores](https://manpla.net/posts/mirar-ya-es-tratar/) | ninguno: se descarga de UCI | `adult/adult.data.gz`, `adult.test.gz`, `adult.names` |
| [Actualizar a Polars 2.0 y DuckDB 2.0: cuánto se gana, qué cambia y cómo comprobarlo antes](https://manpla.net/posts/migrar-a-polars-2/) | `polars-duckdb/generar.py` | `polars-duckdb/a_resumen.csv`, `b_tpch_resumen.csv`, `c_resumen.csv`, `d_cambios_apartados.csv`, `afirmaciones.csv` |
| [ISO/IEC 27090, la norma que faltaba sobre los ataques a la inteligencia artificial](https://manpla.net/posts/iso-27090-nueve-amenazas/) | `iso-27090/generar.py` | `iso-27090/atlas_tecnicas_27090.csv`, `atlas_casos_27090.csv`, `atlas_mitigaciones_27090.csv`, `resumen_27090.csv`, `resumen_27090_sensibilidad.csv`, `correspondencias_27090.csv` |
| [El fallo de PHP que descubrió una IA y explotaron los atacantes de siempre: los avisos, los parches y las ramas sin soporte, medidos](https://manpla.net/posts/php2shell-avisos-parches-ramas/) | `php2shell/generar.py` | `php2shell/cronologia.csv`, `kev_demoras.csv`, `parches_sistemas.csv`, `wordpress_php.csv`, `ncsc_productos.csv`, `fichas.csv` |
| [Un PAM con software libre, puesto a prueba: 36 comprobaciones de acceso, caducidad y auditoría](https://manpla.net/posts/pam-minimo-software-libre/) | `pam-minimo/laboratorio.sh` · `pam-minimo/medidor/medir.py` · `pam-minimo/medidor/registros.py` | `pam-minimo/pruebas.csv`, `certificados.csv`, `credenciales_bd.csv`, `grabaciones.csv`, `sesiones.csv`, `auditoria_openbao.csv`, `sshd_accesos.csv`, `auditoria_bastion.csv`, `esfuerzo.csv`, `configuracion.csv`, `imagenes.csv`, `recursos.csv` |
| [Aplicación del modelo dimensional de Kimball a un DataMart. Puesto a prueba con Airflow, dbt y PostgreSQL con datos de Wikipedia](https://manpla.net/posts/datamart-kimball-software-libre/) | `datamart-wikipedia/laboratorio.sh` · `datamart-wikipedia/airflow/dags/visualizaciones.py` · `datamart-wikipedia/dbt/` · `datamart-wikipedia/medidor/medir.py` | `datamart-wikipedia/cargas.csv`, `consultas.csv`, `planes.csv`, `estrategias.csv`, `tests_dbt.csv`, `snapshot.csv`, `snapshot_versiones.csv`, `snapshot_ejemplo.csv`, `ranking_oficial.csv`, `runs_airflow.csv`, `tareas_airflow.csv`, `avisos_airflow.csv`, `idempotencia.csv`, `tamanos.csv`, `pruebas.csv`, `esfuerzo.csv`, `configuracion.csv`, `imagenes.csv`, `recursos.csv` |
| [Un SGSI puesto a prueba. Riesgos, controles, auditoría y continuidad sobre tres laboratorios publicados](https://manpla.net/posts/sgsi-propio-medido/) | `sgsi-medido/generar.py` · `riesgo.py` · `auditoria.py` · `kpis.py` · `simulacro.sh` | `sgsi-medido/mapa_controles.csv`, `cobertura_csf.csv`, `comparativa_pares.csv`, `iso_sin_csf.csv`, `riesgos.csv`, `soa_controles.csv`, `soa_27090_detalle.csv`, `auditoria.csv`, `auditoria_marcos.csv`, `kpis.csv`, `simulacro.csv`, `plan_director_resumen.csv`, `fuentes/` |
| [Del SGSI al GRC. Cinco experimentos para medir riesgos, auditar controles y tomar decisiones](https://manpla.net/posts/del-sgsi-al-grc/) | `grc-extendido/generar.py` | `grc-extendido/nice_roles.csv`, `nice_solapes.csv`, `nice_enunciados.csv`, `requisitos_categoria.csv`, `ens_medidas_categoria.csv`, `veris_reparto.csv`, `veris_por_anio.csv`, `veris_importes_usd.csv`, `perdida_excedencia.csv`, `perdida_sensibilidad.csv`, `muestras_atributos.csv`, `muestreo_simulado.csv`, `ens_vigencia.csv`, `ens_vencimientos_mes.csv`, `aepd_articulos_seguridad.csv`, `resumen.json` |
| [Medir el efecto de la publicidad. Experimentos aleatorios, estadística y modelos de uplift sobre el dato abierto de Criteo](https://manpla.net/posts/medir-efecto-publicidad/) | `uplift-criteo/generar.py` | `uplift-criteo/resumen.json`, `grupos.csv`, `balance.csv`, `contrastes.csv`, `potencia.csv`, `tamano_muestra.csv`, `modelos.csv`, `qini_curvas.csv`, `segmentos.csv`, `escala.csv` y los demás CSV de la carpeta |
| [Firmar un PDF y dejar constancia visible. Una aplicación PAdES puesta a prueba en Linux, Windows y macOS](https://manpla.net/posts/firmar-pdf-certificado-fnmt/) | `firma-pdf/generar.py` · `firma-pdf/herramienta/` | `firma-pdf/datos/resumen.json`, `qr_legibilidad.csv`, `tsl_sellado_cualificado.csv`, `firmado-sin-sello.pdf`, `firmado-sello-cualificado.pdf`, `pie.png` |
| [La cara como llave de la identidad digital europea, ¿se puede falsificar? Cuántas herramientas hay para falsificarla y cuántas para detectarlo, medido en Hugging Face](https://manpla.net/posts/cara-identidad-digital/) | `biometria-hf/generar.py` | `biometria-hf/instantaneas/2026-11-26/` (`recuentos.csv`, `fichas_detectores.csv`, `serie_trimestral.csv`, `resumen.json`, `metadatos.json.gz`) |
| [Qué podemos saber de un modelo de pesos abiertos antes de desplegarlo](https://manpla.net/posts/leer-un-modelo-abierto/) | `smaug-nemotron/generar.py` · `smaug-nemotron/conducta.py` | `smaug-nemotron/resumen.json`, `censo_componentes.csv`, `rango.csv`, `ficha_versiones.csv`, `ruido.csv`, `codigo.csv`, `contraste_*.csv`, `inventario.csv`, `conducta_resumen.csv`, `conducta_pares.csv`, `conducta_revision.csv` y los demás de la carpeta |
| [Cuándo los modelos fundacionales tabulares pierden su ventaja frente a los árboles de gradiente](https://manpla.net/posts/fundacionales-tabulares-frente-a-arboles/) | `tabular-fundacional/generar.py` | `tabular-fundacional/resultados.csv`, `ventaja.csv`, `resumen.csv`, `por_conjunto.csv`, `efecto_id.csv`, `tiempos.csv`, `solape.csv`, `conjuntos.csv` |
| [La IA y la criptografía de internet. Qué se ha descubierto y hasta dónde llega la migración postcuántica](https://manpla.net/posts/ia-cifrado-que-falta-por-migrar/) | `pqc-tls/generar.py` | `pqc-tls/sondeo.csv`, `resumen.csv`, `lista_meta.json`, `sondeo_meta.json` |
| [Escaparate y trastienda de los datos. Gráficos y tableros para quien decide y para quien los prepara](https://manpla.net/posts/escaparate-y-trastienda-de-los-datos/) | `recetas-catsalut/generar.py` | `recetas-catsalut/serie_mensual.csv`, `cuadre.csv`, `modelo.json`, `modelo_mensual.csv`, `descomposicion_atc4.csv`, `controles_servidor.csv`, `controles_locales.csv`, `cuadro/` y los demás de la carpeta |
| [Vigencia de los códigos normativos del BOE](https://manpla.net/temas/vigencia-codigos-normativos-boe/) | el de la página viva, diario | `vigencia-boe/manifiesto.csv`, `resumen-fichas.json` |

Las cifras de cada artículo corresponden a la instantánea de su fecha, que
es la que consta en la ficha y en el historial de este repositorio. Volver a
ejecutar un guion toma la instantánea de hoy y la sobrescribe.

## Reproducir

Python 3.10 o posterior. Los guiones usan la biblioteca estándar, salvo
`ijepa/generar.py`, que necesita NumPy, y `rag-sintetico/generar.py`, que
necesita NumPy y `qdrant-client`. Con [uv](https://docs.astral.sh/uv/),
`uv sync --group generadores` instala esas dependencias en las versiones
fijadas. Cada guion escribe junto a sí mismo, así que se lanza desde
cualquier sitio:

```bash
python kev/generar.py
python hf-tendencia/generar.py
python agi-tendencias/generar.py     # unos ocho minutos: arXiv pide pausa
python ijepa/generar.py              # determinista: semilla 20260910
python rag-sintetico/generar.py      # determinista: semilla 20260825; índice en memoria
python deepseek-kv/generar.py        # descarga cuatro config.json públicos de Hugging Face
python euvd-kev/generar.py           # el JSON del KEV y la API pública de la EUVD; unos dos minutos
python netscaler/generar.py          # el KEV, la API 2.0 del NVD y la API de la EUVD; unos tres minutos por el límite del NVD
python ens-certificados/generar.py   # los cuatro listados del portal de gobernanza del CCN; segundos
python aepd-correctivos/generar.py   # 780 PDF de la AEPD, uno cada dos segundos, en caché fuera del repositorio; media hora la primera vez
python polars-duckdb/generar.py --datos DIR --entornos DIR --derrame DIR --sin-thp   # unos 40 GB de datos y los entornos fuera del repositorio; unas dos horas
python iso-27090/generar.py          # descarga ATLAS-2026.09.yaml (dist/v6) de mitre-atlas/atlas-data; segundos
python php2shell/generar.py          # NVD (filtro hasKev), KEV, EUVD, Ubuntu, Red Hat, Debian, aports, Docker Hub, WordPress.org y NCSC-NL; unos tres minutos; necesita gh
(cd pam-minimo && ./laboratorio.sh init && ./laboratorio.sh medir)   # Docker Compose; unos diez minutos la primera vez, cinco de ellos de esperas de caducidad
(cd datamart-wikipedia && ./laboratorio.sh datos && ./laboratorio.sh init && ./laboratorio.sh medir)   # Docker Compose; unos veinte minutos de descarga, quince de relleno y trece de banco
python sgsi-medido/generar.py        # CPRT del NIST, BOE, EUR-Lex y MAGERIT, más los ficheros de los laboratorios y el repositorio de la demo; un par de minutos
(cd sgsi-medido && bash simulacro.sh)   # Docker Compose; destruye y reconstruye los laboratorios: unos veinte minutos
(cd grc-extendido && uv run generar.py)   # NICE, OSCAL, BOE y VERIS (unos 10 MB, con caché), más ens-certificados y aepd-correctivos de este repositorio; unos minutos
(cd uplift-criteo && uv run --group generadores generar.py)   # descarga el dato de Criteo (311 MB, con caché), unos 17 minutos y 12 GB de memoria
(cd firma-pdf/herramienta && uv sync --frozen && uv pip install zxing-cpp==3.1.1 tqdm && cd .. && herramienta/.venv/bin/python generar.py)   # el PDF del NIST, la TSL española, el PDF del BOE y tres sellos de Sectigo; alrededor de un minuto, casi todo en pausas
python biometria-hf/generar.py todo   # API pública de Hugging Face, sin credenciales ni coste; unos cinco minutos
python smaug-nemotron/generar.py        # API pública y rangos de bytes de Hugging Face, sin GPU ni credenciales; alrededor de una hora
python tabular-fundacional/generar.py --etapa datos   # luego medir y resumir (ver su LEEME); los fundacionales piden GPU NVIDIA y TabPFN-3.5, aceptar su licencia; unas dos horas y media
python pqc-tls/generar.py --etapa resumen   # recalcula el resumen del sondeo publicado; sin --etapa repite el sondeo en vivo (OpenSSL 3.5 o posterior, unos seis minutos) y sobrescribe los ficheros
python recetas-catsalut/generar.py --etapa resumen   # recalcula serie, cuadre, modelo y descomposiciones sin consultar los portales; sin --etapa repite las consultas al portal de la Generalitat y la descarga de Sanidad (unos cinco minutos) y sobrescribe los ficheros
python guardarrailes/ola.py          # la API de modelos de Hugging Face; segundos
python guardarrailes/generar.py      # necesita GPU NVIDIA y requirements-gpu.txt; unas cuatro horas en una RTX 5090
python videovigilancia/generar.py    # 37 ficheros de la Plataforma de Contratación (unos 6 GB) y los pliegos a una petición por segundo; varias horas
python videovigilancia/lista_rostros.py  # sobre la caché de pliegos de generar.py; segundos
python hf-activos/generar.py         # cabeceras safetensors de 100 repositorios; una hora, o minutos con HF_ACTIVOS_CACHE
python nvd-fichas/generar.py         # API 2.0 del NVD, sin clave; unos veinte minutos por el límite de peticiones
python parque-instalado/generar.py   # catálogo KEV de CISA y serie de StatCounter; segundos
python evaluador-bucle/generar.py    # determinista: semilla 20260917; medio minuto, sin red
python rsi-survey/generar.py         # transcripción codificada del survey; instantáneo, sin red
python arc-agi/generar.py            # los cuatro JSON del marcador de arcprize.org; segundos; la tabla de Kaggle solo si el cliente está configurado
python gauge-cuantizacion/generar.py # tablas de lectura del conjunto de resultados en Hugging Face; agregados, sin el dato crudo; segundos
python gauge-cuantizacion/extraer_fila.py  # 64 pesos de una fila de W_O de Pythia-410M y su redondeo INT4, para la figura de la rejilla; necesita los pesos públicos en la caché de Hugging Face
```

Ninguno necesita credenciales. `kev`, `hf-tendencia`, `agi-tendencias`,
`deepseek-kv`, `euvd-kev`, `netscaler`, `hf-activos`, `nvd-fichas`, `parque-instalado`, `arc-agi` y `gauge-cuantizacion` consultan una API o descargan ficheros públicos (`arc-agi` añade la cabecera de Kaggle solo si encuentra el cliente configurado); `ijepa`,
`rag-sintetico`, `evaluador-bucle` y `rsi-survey` no salen de la máquina.

## Cuadernos

Un cuaderno de lectura por medición, ejecutable en el navegador con Binder
(arranca sobre este mismo repositorio, así que el dato está al lado y no hay
que descargar nada ni tener cuenta) o en local con `jupyter lab`. Solo leen;
para volver a tomar la instantánea está `generar.py`.

- [`kev/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=kev%2Freproducir.ipynb)
- [`hf-tendencia/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=hf-tendencia%2Freproducir.ipynb)
- [`agi-tendencias/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=agi-tendencias%2Freproducir.ipynb)
- [`ijepa/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=ijepa%2Freproducir.ipynb)
- [`transformers/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=transformers%2Freproducir.ipynb)
- [`sigma/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=sigma%2Freproducir.ipynb)
- [`adult/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=adult%2Freproducir.ipynb)
- [`rag-sintetico/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=rag-sintetico%2Freproducir.ipynb)
- [`deepseek-kv/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=deepseek-kv%2Freproducir.ipynb)
- [`euvd-kev/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=euvd-kev%2Freproducir.ipynb)
- [`netscaler/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=netscaler%2Freproducir.ipynb)
- [`ens-certificados/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=ens-certificados%2Freproducir.ipynb)
- [`aepd-correctivos/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=aepd-correctivos%2Freproducir.ipynb)
- [`polars-duckdb/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=polars-duckdb%2Freproducir.ipynb)
- [`iso-27090/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=iso-27090%2Freproducir.ipynb)
- [`php2shell/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=php2shell%2Freproducir.ipynb)
- [`pam-minimo/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=pam-minimo%2Freproducir.ipynb)
- [`datamart-wikipedia/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=datamart-wikipedia%2Freproducir.ipynb)
- [`sgsi-medido/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=sgsi-medido%2Freproducir.ipynb)
- [`grc-extendido/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=grc-extendido%2Freproducir.ipynb)
- [`uplift-criteo/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=uplift-criteo%2Freproducir.ipynb)
- [`firma-pdf/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=firma-pdf%2Freproducir.ipynb)
- [`biometria-hf/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=biometria-hf%2Freproducir.ipynb)
- [`smaug-nemotron/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=smaug-nemotron%2Freproducir.ipynb)
- [`tabular-fundacional/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=tabular-fundacional%2Freproducir.ipynb)
- [`pqc-tls/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=pqc-tls%2Freproducir.ipynb)
- [`recetas-catsalut/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=recetas-catsalut%2Freproducir.ipynb)
- [`guardarrailes/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=guardarrailes%2Freproducir.ipynb)
- [`videovigilancia/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=videovigilancia%2Freproducir.ipynb)
- [`hf-activos/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=hf-activos%2Freproducir.ipynb)
- [`nvd-fichas/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=nvd-fichas%2Freproducir.ipynb)
- [`parque-instalado/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=parque-instalado%2Freproducir.ipynb)
- [`evaluador-bucle/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=evaluador-bucle%2Freproducir.ipynb)
- [`rsi-survey/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=rsi-survey%2Freproducir.ipynb)
- [`vigencia-boe/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=vigencia-boe%2Freproducir.ipynb)
- [`gauge-cuantizacion/reproducir.ipynb`](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main?labpath=gauge-cuantizacion%2Freproducir.ipynb)

La medición del RAG sintético tiene además una demo en Hugging Face,
[ManPla/rag-sintetico](https://huggingface.co/spaces/ManPla/rag-sintetico): el mismo corpus y el mismo índice en memoria,
para elegir una consulta y quién la lanza y ver qué lee el sistema en cada
variante.

La primera arrancada de Binder tarda unos minutos, porque construye la
imagen; las siguientes salen de su caché.

## Entorno fijado

Las figuras publicadas se dibujaron con Python 3.11.14, pandas 2.3.3,
matplotlib 3.10.7 y NumPy 2.3.3, en CPU. Esas versiones, y las de todo lo
que arrastran, están en `uv.lock`. Hay tres maneras de ejecutar los
cuadernos con ellas:

| Manera | Qué hace falta | Orden |
|---|---|---|
| Binder | un navegador | los enlaces de arriba |
| uv | [uv](https://docs.astral.sh/uv/) instalado | `uv sync --group interactivo` y `uv run jupyter lab` |
| Docker | Docker instalado | `docker build -t manplanet-datos .` y `docker run --rm -p 8888:8888 manplanet-datos jupyter lab --ip 0.0.0.0 --no-browser` |

Binder lee la carpeta `binder/`: `requirements.txt`, que se genera desde el
bloqueo y no se edita a mano, y `runtime.txt`, que le fija el intérprete.
Sin uv, `pip install -r binder/requirements.txt` instala las mismas
versiones.

Cada capa garantiza una cosa distinta, y ninguna lo garantiza todo:

- **El bloqueo** da las mismas versiones mientras el índice de paquetes de
  Python conserve esos ficheros.
- **El Dockerfile** añade el sistema base. Sus dos imágenes de partida van
  por huella y no por etiqueta, y se pueden construir mientras sus
  registros las sirvan.
- **Una imagen ya construida y guardada** no depende de ningún registro.

## Comprobación mensual

`comprobar.py` ejecuta los diecisiete cuadernos y calcula una huella de lo
que cada uno imprime, tablas y texto, sin las figuras. Con el entorno del
bloqueo, la compara con la guardada en `huellas.json`: el cuaderno tiene
que funcionar y tiene que seguir diciendo lo mismo. `vigencia-boe` se
ejecuta pero no se compara, porque su dato se renueva a diario.

```bash
uv run python comprobar.py          # los diecisiete
uv run python comprobar.py kev      # uno
python comprobar_fuentes.py         # las diez fuentes públicas
```

El día 1 de cada mes se ejecutan cuatro comprobaciones en este
repositorio:

| Comprobación | Qué ejecuta | Qué indica si falla |
|---|---|---|
| versiones fijadas | los cuadernos con el bloqueo, y sus huellas | que un cuaderno ya no da lo publicado |
| versiones más recientes | los cuadernos con Python 3.14 y lo último de cada biblioteca | que una versión nueva los rompe, antes de fijarla |
| contenedor | la construcción de la imagen y los cuadernos dentro | que el Dockerfile ya no se construye |
| fuentes | una petición mínima a cada fuente de `fuentes.csv` | que una fuente ha dejado de responder |

La comprobación de fuentes no vuelve a tomar ninguna instantánea. Cuando
un guion regenera un dato, sus huellas se fijan de nuevo con
`uv run python comprobar.py --fijar`, en el mismo cambio.

## Cómo citar

```bibtex
@misc{munozpla2026mediciones,
  author = {Muñoz Plá, Manuel},
  title  = {Mediciones que respaldan los artículos de manpla.net},
  year   = {2026},
  url    = {https://github.com/mmunozpl/ManPlaNet-datos},
  note   = {Versión 2026.09.29}
}
```

## Licencia

Los guiones, bajo [Apache-2.0](LICENSE). Las mediciones propias (`kev`,
`hf-tendencia`, `agi-tendencias`, `ijepa`, `transformers`, `sigma`,
`rag-sintetico`, `gauge-cuantizacion`, `firma-pdf`, `pqc-tls` y `vigencia-boe`), bajo
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El material de terceros conserva sus condiciones, y cada ficha las declara:

- **KEV**: el recuento por día se toma del feed que CISA publica con la
  licencia enlazada desde el propio catálogo; no se redistribuye ninguna
  entrada.
- **Hugging Face y arXiv**: metadatos y recuentos leídos de sus API públicas;
  ni pesos, ni código, ni artículos.
- **SigmaHQ**: identificadores y campos agregables de las reglas, que se
  publican bajo la Detection Rule License 1.1; ni títulos, ni descripciones,
  ni lógica de detección.
- **Adult**: Becker y Kohavi, repositorio de aprendizaje automático de UCI,
  1996, [CC BY 4.0](https://doi.org/10.24432/C5XW20); se guarda sin
  modificar.
- **ARC Prize**: las cifras que publica en los JSON de su marcador verificado
  y la cabecera de sus tablas de Kaggle; ninguna tarea del ARC-AGI.
- **BOE**: metadatos y enlaces de la Biblioteca Jurídica Digital, reutilizables
  en los términos de su aviso legal y de la Ley 37/2007, citando la fuente.
- **VERIS Community Database**: los agregados de `grc-extendido` que se
  derivan de ella (`veris_*.csv` y `perdida_*.csv`) se publican con la
  licencia de su fuente, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es);
  no se redistribuye ningún registro del fichero original.
- **Criteo Uplift Prediction Dataset 2.1**: los agregados de `uplift-criteo`
  son resultados calculados sobre él, con atribución a Criteo, y se ofrecen con
  su licencia, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es),
  para uso no comercial; el fichero original no se redistribuye.
- **Firma de PDF**: `firma-pdf/datos/documento.pdf` son las tres primeras páginas del NIST CSWP 29 (CSF 2.0), obra del Gobierno de EE. UU., sin derechos de autor en ese país. La autoridad y el firmante de la medición son ficticios, de pruebas, y su clave se publica a propósito para repetir la medición. Del PDF firmado del BOE solo se registra su formato de firma; no se redistribuye. La aplicación de `herramienta/` es la copia con la que se midió; la publicada vive en [mmunozpl/firma-pdf](https://github.com/mmunozpl/firma-pdf), bajo Apache-2.0 y sin mantenimiento ni soporte.
- **Hugging Face (caras sintéticas y detectores)**: `biometria-hf` publica los identificadores, metadatos y recuentos que devuelve la API pública, sin pesos, código ni imágenes; los nombres de las herramientas de intercambio de caras solo están en sus CSV.
- **Modelos de pesos abiertos y XSTest**: `smaug-nemotron` publica recuentos, cabeceras, diferencias por ventanas y cifras transcritas de las fichas, sin pesos; las respuestas de los modelos a XSTest no se publican, solo sus recuentos y las etiquetas de la revisión a mano. XSTest es CC BY 4.0 y WildGuard, Apache-2.0.
- **BeyondArena, TabICLv2 y TabPFN-3.5**: `tabular-fundacional` publica métricas de error y tiempos, sin los datos de origen, que conservan el copyright de sus autores y se descargan de `TabArena/BeyondArena` a la revisión fijada, ni predicciones de los modelos. Los pesos de TabICLv2 son BSD-3-Clause; los de TabPFN-3.5 llevan la licencia no comercial de Prior Labs, que no admite su uso en producción.
- **CatSalut y Ministerio de Sanidad**: `recetas-catsalut` publica agregados del conjunto «Receptes facturades al Servei Català de la Salut» (`thrd-jj3r`), con atribución al Servei Català de la Salut y bajo la [Llicència oberta d'ús d'informació - Catalunya](https://administraciodigital.gencat.cat/ca/dades/dades-obertes/informacio-practica/llicencies/), y las cifras de Cataluña, Andalucía y el total nacional de las tablas mensuales de facturación de recetas del Ministerio de Sanidad, reutilizables citando la fuente según su aviso legal. Son agregados sin identificadores directos, y los dos más finos se publican con las celdas de menos de tres recetas agrupadas (ver `recetas-catsalut/LEEME.md`).
- **Tranco**: `pqc-tls` descarga la lista `94LV2` de tranco-list.eu por su identificador y no la redistribuye. El sondeo publicado identifica cada dominio con un código que no permite volver a su nombre, sin su puesto en la lista, y agrupa en «otros» los emisores de certificado con menos de diez observaciones.