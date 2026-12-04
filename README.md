# [Data] Measurements behind the articles at manpla.net

🇬🇧 English · 🇪🇸 [Español](LEEME.md)

**Manuel Muñoz Plá** · [ORCID 0009-0000-5714-912X](https://orcid.org/0009-0000-5714-912X)

[![Web](https://img.shields.io/badge/Web-manpla.net-009e73)](https://manpla.net)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--5714--912X-a6ce39)](https://orcid.org/0009-0000-5714-912X)
[![License](https://img.shields.io/badge/License-Apache--2.0-009e73)](LICENSE)
[![Binder](https://img.shields.io/badge/Binder-Notebooks-009e73)](https://mybinder.org/v2/gh/mmunozpl/ManPlaNet-datos/main)
[![Reproducibility](https://img.shields.io/badge/Reproducibility-monthly-009e73)](https://github.com/mmunozpl/ManPlaNet-datos/actions/workflows/reproducibilidad.yml)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97_Hugging_Face-Space-ffd21e)](https://huggingface.co/spaces/ManPla/rag-sintetico)
[![Cite](https://img.shields.io/badge/Cite-BibTeX-009e73)](#how-to-cite)

**Abstract:** Every article at [manpla.net](https://manpla.net) that states
a figure measures it, and this repository keeps the support for those figures:
the snapshot of each source on the date it was taken, the provenance record
that says where it came from and what each column contains, and the script
that produces it, so that it can be taken again. These are counts and
metadata, not the sources: no folder redistributes a vulnerability catalogue,
a model, an arXiv paper or a legal text. Nor do personal data come in, except
the Adult set from the 1994 census, which its licence allows to be
redistributed and which is kept exactly as its repository publishes it.

## Contents

One folder per measurement. Inside, the data, its record and (where it was
kept) the script:

```
.
├── kev/              # daily additions to CISA's KEV catalogue, monthly window and entries flagged for forensic triage
│   └── instantaneas/ # dated snapshot anchored by two September entries (2026-09-08)
├── hf-tendencia/     # the Hub's 100 trending repositories
├── agi-tendencias/   # yearly share of nine terms in arXiv abstracts
│   └── instantaneas/ # dated snapshots anchored by a specific entry (2026-09-10, 2026-09-18)
├── arc-agi/          # the verified ARC-AGI leaderboard: score, cost and harness of every evaluation, and the head of the 2026 Kaggle tables
├── gauge-cuantizacion/ # the gauge orbit under quantisation: aggregates of the results of deposit 10.5281/zenodo.22904207 (versions 1.0 and 2.1)
├── ijepa/            # simulation of I-JEPA's mask sampling
├── rag-sintetico/    # permissions in a RAG: 600 synthetic chunks, 300 queries, filter before or after
├── deepseek-kv/      # global KV cache per token across four DeepSeek generations, from their configs
├── euvd-kev/         # the two lists of exploited vulnerabilities, CISA's KEV and ENISA's EUVD, entry by entry
├── netscaler/        # NetScaler ADC and Gateway in the KEV: CVE publication, addition, EU KEV and Shadowserver honeypots
├── ens-certificados/ # the CCN's register of ENS certificates: categories, certification bodies, scopes and expiries, no names
├── aepd-correctivos/ # 780 AEPD decisions from 2024 to 2026: outcome, amount, reduction and articles, no names
├── guardarrailes/    # typed decision models as guardrails: the option-channel attack and the wave on Hugging Face
├── videovigilancia/  # facial recognition and video analytics in the video-surveillance specifications of the Public Sector Procurement Platform
├── hf-activos/       # total and per-token active parameters of the Hub's 100 trending models, tensor by tensor
├── nvd-fichas/       # enrichment status of every CVE published since 2023 in the NVD, and whether it is listed as exploited
├── parque-instalado/ # age of the flaw when it enters the exploited catalogue, and share of each Windows version on the desktop
├── evaluador-bucle/  # two simulations of the evaluator inside the loop: best-of-k seeds and the attacker with no model
├── rsi-survey/       # the recursive self-improvement survey, coded: the eight L5 mechanisms and equation 4 recomputed
├── transformers/     # configs of the Hub's 600 most downloaded models
├── sigma/            # metadata of SigmaHQ's 3,760 detection rules
├── adult/            # UCI's Adult data set, unmodified
├── polars-duckdb/    # Polars 2.0 and DuckDB 2.0 against their 1.x releases: TPC-H at scale 10, the August benchmark, an 8 GiB cap and the migration guide
├── iso-27090/        # the 208 techniques, 73 cases and 40 mitigations of MITRE ATLAS 2026.09 allocated among the nine threats of ISO/IEC 27090, with a sensitivity test
├── php2shell/        # PHP2Shell: timeline, CVE-to-KEV delay, patch per system, PHP versions in WordPress and affected products
├── pam-minimo/       # a minimal PAM on Docker Compose (OpenBao, Warpgate, OpenSSH, PostgreSQL): the lab, the 36 checks and their logs
├── datamart-wikipedia/ # a Kimball data mart on Docker Compose (RustFS, PostgreSQL, Airflow, dbt): the lab, the DAG, the dbt project, the measurer and its CSVs
├── sgsi-medido/     # an ISMS over the published labs: map of six frameworks, risks, statement of applicability, audit by code, indicators, drill and master plan
├── grc-extendido/   # GRC beyond the ISMS: NICE roles, requirements by category (ENS and SP 800-53B), loss curve with VERIS, control sampling, ENS certificate validity and security articles at the AEPD
├── uplift-criteo/   # advertising incrementality on Criteo's open data (14 million rows): groups, tests, power, uplift models, segments and SQL
├── firma-pdf/       # PAdES signing of PDFs with a visible footer and QR: footer weight, signing times, QR legibility with ZXing and the qualified stamps on the Spanish trusted list; the copy of the application in herramienta/
├── biometria-hf/    # synthetic faces and their detectors on Hugging Face: face-swapping applications and models against detectors, running, downloads and what their model cards mention; snapshot of 26-11-2026
├── smaug-nemotron/  # reading an open-weight model without running it: tensor census by byte ranges, rank of the difference, model card history, benchmark noise and remote code of Smaug-Nemotron against its base; contrast with two derivatives and an inventory of pairs; behaviour evaluation of five Qwen models with XSTest and WildGuard
├── tabular-fundacional/ # TabPFN-3.5 and TabICLv2 against four gradient-boosted tree models on seven BeyondArena datasets, with random, grouped and temporal splits, three sizes and five seeds; the source data are not redistributed
├── pqc-tls/         # post-quantum adoption in TLS: key exchange and authentication of 2,079 domains from the Tranco list (the first 1,000, the first 1,000 under the Spanish domain .es and the .gob.es) probed with OpenSSL; each domain carries a code, not its name
├── recetas-catsalut/ # prescriptions billed to CatSalut: quality checks, reconciliation with the Ministry of Health tables, calendar model, decomposition of the amount and a star schema for dashboards
├── vigencia-boe/     # daily manifest of the BOE's 350 electronic codes
├── pyproject.toml    # the exact versions the figures were drawn with
├── uv.lock           # the lock: those versions and those of everything they pull in
├── binder/           # what Binder reads: mirror of the lock and interpreter
├── Dockerfile        # the same environment, in a container
├── comprobar.py      # runs the notebooks and compares what they print
├── huellas.json      # the fingerprint of what each notebook prints
├── comprobar_fuentes.py  # asks each public source whether it still answers
├── fuentes.csv       # the sources that are checked
├── GLOSARIO.md       # the English form of every term and every column
├── CITATION.cff
└── LICENSE
```

Each folder also carries a notebook, `reproducir.ipynb`, which loads the data
next to it, prints the record and draws one figure. The environment they
run in is fixed at the root: `pyproject.toml` and `uv.lock`.

Each folder's record is called `INSTANTANEA.md` and carries the source, the
extraction date, the source's version when it publishes one, and a table
with the origin of each column. In `ijepa/` that role is played by
`resumen.json`, with the seed and the parameters of the simulation.

## Claim → script → data

| Article | Script | Data |
|---|---|---|
| [CISA marks 58 flaws where patching is not enough: within three days, look for the intruder](https://manpla.net/en/posts/three-days-and-a-forensic-triage/) · [Clean, and already inside](https://manpla.net/en/posts/clean-and-already-inside/) · [Twenty-four hours and a web form](https://manpla.net/en/posts/twenty-four-hours-and-a-web-form/) | `kev/generar.py` | `kev/altas.csv`, `ventanas-mensuales.csv`, `triaje-forense.csv`, `resumen.json`; «Clean» and «Twenty-four hours» read `kev/instantaneas/2026-09-08/altas.csv` |
| [The shop window and the counter](https://manpla.net/en/posts/the-shop-window-and-the-counter/) | `hf-tendencia/generar.py` | `hf-tendencia/tendencia.csv` |
| [Where AI research is looking, counted across 546,663 abstracts: four terms fall and world model rises](https://manpla.net/en/posts/four-terms-have-already-peaked/) | `agi-tendencias/generar.py` | `agi-tendencias/instantaneas/2026-09-10/cuotas.csv`, `comprobaciones.csv` |
| [I-JEPA predicts the image without drawing it, and its masking recipe always leaves an edge uncovered](https://manpla.net/en/posts/predicting-without-drawing/) | `ijepa/generar.py` | `ijepa/cobertura.csv`, `muestras.csv`, `resumen.json` |
| [If the RAG checks permissions after retrieving, 93 per cent of queries read someone else's documents: the design that survives an audit](https://manpla.net/en/posts/a-rag-that-survives-an-audit/) | `rag-sintetico/generar.py` · [demo](https://huggingface.co/spaces/ManPla/rag-sintetico) | `rag-sintetico/corpus.csv`, `consultas.csv`, `resumen.json` |
| [Four layers out of forty](https://manpla.net/en/posts/four-layers-out-of-forty/) | `deepseek-kv/generar.py` | `deepseek-kv/generaciones.csv`, `configs/*.json` |
| [What is inside an AI model before the first layer, and why text and image share the rest](https://manpla.net/en/posts/before-the-first-layer/) | procedure in `INSTANTANEA.md`; the survey script was not kept | `transformers/configs.csv` |
| reference measurement, with no article of its own | procedure in `INSTANTANEA.md`; the extraction script was not kept | `sigma/reglas.csv` |
| [Five in every hundred](https://manpla.net/en/posts/five-in-every-hundred/) | `hf-activos/generar.py` | `hf-activos/activos.csv`, `resumen.json` |
| [The key improves in months and the lock is replaced in decades: 12 of the 226 flaws exploited this year are ten years old or more](https://manpla.net/en/posts/thirty-three-thousand-without-a-record/) | `parque-instalado/generar.py` · `nvd-fichas/generar.py` | `parque-instalado/edades-por-anio.csv`, `altas-edades.csv`, `windows-versiones.csv` · `nvd-fichas/por-anio.csv`, `por-mes.csv`, `cve-estados.csv.gz` |
| [Six of eight self-improving AIs inherit the mechanism and none accelerates: the “last AI” survey, read in full](https://manpla.net/en/posts/the-last-ai-read-from-the-inside/) | `rsi-survey/generar.py` · `agi-tendencias/generar.py` | `rsi-survey/l5-sistemas.csv`, `hci-eq4.csv`, `resumen.json` · `agi-tendencias/instantaneas/2026-09-18/cuotas.csv`, `comprobaciones.csv` |
| [Climbing to 79.2 per cent on an AI leaderboard knowing nothing: how an evaluator is fooled and what stops it](https://manpla.net/en/posts/who-watches-the-evaluator/) | `evaluador-bucle/generar.py` | `evaluador-bucle/semillas.csv`, `asalto-serie.csv`, `asalto-por-tamano.csv`, `resumen.json` |
| [The same AI scores 62.7 or 99.9 depending on who wires it to the exam](https://manpla.net/en/posts/same-model-two-harnesses/) | `arc-agi/generar.py` · `agi-tendencias/generar.py` | `arc-agi/marcador.csv`, `frontera.csv`, `hueco-v2.csv`, `kaggle-2026.csv`, `resumen.json` · `agi-tendencias/cuotas.csv`, `comprobaciones.csv` |
| [Why 4-bit compression breaks an exact symmetry of networks: a 92.26-point drop between two copies of the same model](https://manpla.net/en/posts/quantisation-breaks-gauge-equivalence/) | `gauge-cuantizacion/generar.py` · `extraer_fila.py` | `gauge-cuantizacion/orbita-ortogonal.csv`, `por-cabeza.csv`, `cola-gl.csv`, `cota-producto.csv`, `contraste-e2e.csv`, `escala-ocho-modelos.csv`, `ley-frontera-diagonal.csv`, `resumen.json` · `fila-w_o-pythia.csv` |
| [The key improves in months and the lock is replaced in decades](https://manpla.net/en/posts/thirty-three-thousand-without-a-record/) | `euvd-kev/generar.py` | `euvd-kev/resumen.json`, `eu-kev.csv`, `ventanas-kev.csv`, `antiguedad-kev.csv`, `altas-mensuales.csv` |
| [When the notice comes after the attack: NetScaler, and what to do with an appliance that was already exposed](https://manpla.net/en/posts/the-notice-comes-after/) | `netscaler/generar.py` | `netscaler/altas.csv`, `por-anio.csv`, `informes-ajenos.csv`, `resumen.json` |
| [Certify first, correct later: the National Security Framework and the AEPD's powers, read in their public registers](https://manpla.net/en/posts/certify-first-correct-later/) | `ens-certificados/generar.py` · `aepd-correctivos/generar.py` | `ens-certificados/salidas/certificados.csv`, `certificadoras.csv`, `vencimientos_mensuales.csv`, `resumen.csv` · `aepd-correctivos/salidas/resoluciones.csv`, `desenlaces_anuales.csv`, `importes_anuales.csv`, `serie_tipos.csv` |
| [When technical capability gets ahead of authorisation: AI guardrails and video-surveillance tender specifications](https://manpla.net/en/posts/who-decides-what-gets-through/) | `guardarrailes/generar.py` (GPU) · `ola.py` · `videovigilancia/generar.py` · `lista_rostros.py` | `guardarrailes/resumen_condiciones.csv`, `resumen_barrido.csv`, `validacion.csv`, `items_condiciones.csv.gz`, `ola_semanal.csv` · `videovigilancia/salidas/licitaciones_videovigilancia.csv`, `conteos_capacidad_nivel.csv`, `facial_contra_lista.csv` |
| [Looking is already processing: exploratory analysis as the first legal obligation and the first source of errors](https://manpla.net/en/posts/looking-is-already-processing/) | none: downloaded from UCI | `adult/adult.data.gz`, `adult.test.gz`, `adult.names` |
| [Upgrading to Polars 2.0 and DuckDB 2.0: how much you gain, what changes and how to check it first](https://manpla.net/en/posts/migrating-to-polars-2/) | `polars-duckdb/generar.py` | `polars-duckdb/a_resumen.csv`, `b_tpch_resumen.csv`, `c_resumen.csv`, `d_cambios_apartados.csv`, `afirmaciones.csv` |
| [ISO/IEC 27090, the missing standard on attacks on artificial intelligence](https://manpla.net/en/posts/iso-27090-nine-threats/) | `iso-27090/generar.py` | `iso-27090/atlas_tecnicas_27090.csv`, `atlas_casos_27090.csv`, `atlas_mitigaciones_27090.csv`, `resumen_27090.csv`, `resumen_27090_sensibilidad.csv`, `correspondencias_27090.csv` |
| [The PHP flaw an AI discovered and the usual attackers exploited: the advisories, the patches and the unsupported branches, measured](https://manpla.net/en/posts/php2shell-advisories-patches-branches/) | `php2shell/generar.py` | `php2shell/cronologia.csv`, `kev_demoras.csv`, `parches_sistemas.csv`, `wordpress_php.csv`, `ncsc_productos.csv`, `fichas.csv` |
| [A PAM with free software, put to the test: 36 checks of access, expiry and audit](https://manpla.net/en/posts/minimal-pam-free-software/) | `pam-minimo/laboratorio.sh` · `pam-minimo/medidor/medir.py` · `pam-minimo/medidor/registros.py` | `pam-minimo/pruebas.csv`, `certificados.csv`, `credenciales_bd.csv`, `grabaciones.csv`, `sesiones.csv`, `auditoria_openbao.csv`, `sshd_accesos.csv`, `auditoria_bastion.csv`, `esfuerzo.csv`, `configuracion.csv`, `imagenes.csv`, `recursos.csv` |
| [Applying Kimball's dimensional model to a data mart. Put to the test with Airflow, dbt and PostgreSQL on Wikipedia data](https://manpla.net/en/posts/kimball-datamart-free-software/) | `datamart-wikipedia/laboratorio.sh` · `datamart-wikipedia/airflow/dags/visualizaciones.py` · `datamart-wikipedia/dbt/` · `datamart-wikipedia/medidor/medir.py` | `datamart-wikipedia/cargas.csv`, `consultas.csv`, `planes.csv`, `estrategias.csv`, `tests_dbt.csv`, `snapshot.csv`, `snapshot_versiones.csv`, `snapshot_ejemplo.csv`, `ranking_oficial.csv`, `runs_airflow.csv`, `tareas_airflow.csv`, `avisos_airflow.csv`, `idempotencia.csv`, `tamanos.csv`, `pruebas.csv`, `esfuerzo.csv`, `configuracion.csv`, `imagenes.csv`, `recursos.csv` |
| [An ISMS put to the test. Risks, controls, audit and continuity over three published labs](https://manpla.net/en/posts/own-isms-measured-end-to-end/) | `sgsi-medido/generar.py` · `riesgo.py` · `auditoria.py` · `kpis.py` · `simulacro.sh` | `sgsi-medido/mapa_controles.csv`, `cobertura_csf.csv`, `comparativa_pares.csv`, `iso_sin_csf.csv`, `riesgos.csv`, `soa_controles.csv`, `soa_27090_detalle.csv`, `auditoria.csv`, `auditoria_marcos.csv`, `kpis.csv`, `simulacro.csv`, `plan_director_resumen.csv`, `fuentes/` |
| [From the ISMS to GRC. Five experiments to measure risks, audit controls and make decisions](https://manpla.net/en/posts/from-isms-to-grc/) | `grc-extendido/generar.py` | `grc-extendido/nice_roles.csv`, `nice_solapes.csv`, `nice_enunciados.csv`, `requisitos_categoria.csv`, `ens_medidas_categoria.csv`, `veris_reparto.csv`, `veris_por_anio.csv`, `veris_importes_usd.csv`, `perdida_excedencia.csv`, `perdida_sensibilidad.csv`, `muestras_atributos.csv`, `muestreo_simulado.csv`, `ens_vigencia.csv`, `ens_vencimientos_mes.csv`, `aepd_articulos_seguridad.csv`, `resumen.json` |
| [Measuring the effect of advertising. Randomised experiments, statistics and uplift models on Criteo's open data](https://manpla.net/en/posts/measuring-advertising-effects/) | `uplift-criteo/generar.py` | `uplift-criteo/resumen.json`, `grupos.csv`, `balance.csv`, `contrastes.csv`, `potencia.csv`, `tamano_muestra.csv`, `modelos.csv`, `qini_curvas.csv`, `segmentos.csv`, `escala.csv` and the other CSVs in the folder |
| [Signing a PDF and leaving a visible record. A PAdES application put to the test on Linux, Windows and macOS](https://manpla.net/en/posts/signing-pdf-fnmt-certificate/) | `firma-pdf/generar.py` · `firma-pdf/herramienta/` | `firma-pdf/datos/resumen.json`, `qr_legibilidad.csv`, `tsl_sellado_cualificado.csv`, `firmado-sin-sello.pdf`, `firmado-sello-cualificado.pdf`, `pie.png` |
| [The face as a key to European digital identity: can it be forged? How many tools there are to forge it and how many to detect the forgery, measured on Hugging Face](https://manpla.net/en/posts/the-face-as-a-key-to-european-digital-identity/) | `biometria-hf/generar.py` | `biometria-hf/instantaneas/2026-11-26/` (`recuentos.csv`, `fichas_detectores.csv`, `serie_trimestral.csv`, `resumen.json`, `metadatos.json.gz`) |
| [What we can know about an open-weight model before deploying it](https://manpla.net/en/posts/reading-open-models/) | `smaug-nemotron/generar.py` · `smaug-nemotron/conducta.py` | `smaug-nemotron/resumen.json`, `censo_componentes.csv`, `rango.csv`, `ficha_versiones.csv`, `ruido.csv`, `codigo.csv`, `contraste_*.csv`, `inventario.csv`, `conducta_resumen.csv`, `conducta_pares.csv`, `conducta_revision.csv` and the rest of the folder |
| [When tabular foundation models lose their advantage over gradient-boosted trees](https://manpla.net/en/posts/tabular-foundation-models-versus-trees/) | `tabular-fundacional/generar.py` | `tabular-fundacional/resultados.csv`, `ventaja.csv`, `resumen.csv`, `por_conjunto.csv`, `efecto_id.csv`, `tiempos.csv`, `solape.csv`, `conjuntos.csv` |
| [AI and the cryptography of the internet. What has been discovered and how far the post-quantum migration has got](https://manpla.net/en/posts/ai-internet-encryption-what-is-left-to-migrate/) | `pqc-tls/generar.py` | `pqc-tls/sondeo.csv`, `resumen.csv`, `lista_meta.json`, `sondeo_meta.json` |
| [The shop window and the back room of data. Charts and dashboards for those who decide and for those who prepare it](https://manpla.net/en/posts/shop-window-and-back-room-of-data/) | `recetas-catsalut/generar.py` | `recetas-catsalut/serie_mensual.csv`, `cuadre.csv`, `modelo.json`, `modelo_mensual.csv`, `descomposicion_atc4.csv`, `controles_servidor.csv`, `controles_locales.csv`, `cuadro/` and the rest of the folder |
| [Currency of the BOE legal codes](https://manpla.net/en/temas/boe-legal-codes-currency/) | the live page's own, daily | `vigencia-boe/manifiesto.csv`, `resumen-fichas.json` |

The figures in each article correspond to the snapshot of its date, which is
the one recorded in the provenance record and in this repository's history.
Running a script again takes today's snapshot and overwrites it.

## Reproducing

Python 3.10 or later. The scripts use the standard library, except
`ijepa/generar.py`, which needs NumPy, and `rag-sintetico/generar.py`, which
needs NumPy and `qdrant-client`. With [uv](https://docs.astral.sh/uv/),
`uv sync --group generadores` installs those dependencies at the fixed
versions. Each script writes next to itself, so it can be launched from
anywhere:

```bash
python kev/generar.py
python hf-tendencia/generar.py
python agi-tendencias/generar.py     # ~8 min: arXiv asks for a pause
python ijepa/generar.py              # deterministic: seed 20260910
python rag-sintetico/generar.py      # deterministic: seed 20260825; in-memory index
python deepseek-kv/generar.py        # downloads four public config.json files from Hugging Face
python euvd-kev/generar.py           # the KEV JSON and the EUVD's public API; about two minutes
python netscaler/generar.py          # the KEV, NVD API 2.0 and the EUVD API; about three minutes because of the NVD rate limit
python ens-certificados/generar.py   # the four listings of the CCN's governance portal; seconds
python aepd-correctivos/generar.py   # 780 AEPD PDFs, one every two seconds, cached outside the repository; half an hour the first time
python polars-duckdb/generar.py --datos DIR --entornos DIR --derrame DIR --sin-thp   # about 40 GB of data and the environments outside the repository; about two hours
python iso-27090/generar.py          # downloads ATLAS-2026.09.yaml (dist/v6) from mitre-atlas/atlas-data; seconds
python php2shell/generar.py          # NVD (hasKev filter), KEV, EUVD, Ubuntu, Red Hat, Debian, aports, Docker Hub, WordPress.org and NCSC-NL; about three minutes; needs gh
(cd pam-minimo && ./laboratorio.sh init && ./laboratorio.sh medir)   # Docker Compose; about ten minutes the first time, five of them waiting for expiries
(cd datamart-wikipedia && ./laboratorio.sh datos && ./laboratorio.sh init && ./laboratorio.sh medir)   # Docker Compose; about twenty minutes of download, fifteen of backfill and thirteen of bench
python sgsi-medido/generar.py        # NIST CPRT, BOE, EUR-Lex and MAGERIT, plus the labs' files and the demo's repository; a couple of minutes
(cd sgsi-medido && bash simulacro.sh)   # Docker Compose; destroys and rebuilds the labs: about twenty minutes
(cd grc-extendido && uv run generar.py)   # NICE, OSCAL, BOE and VERIS (about 10 MB, cached), plus ens-certificados and aepd-correctivos from this repository; a few minutes
(cd uplift-criteo && uv run --group generadores generar.py)   # downloads Criteo's data (311 MB, cached), about 17 minutes and 12 GB of memory
(cd firma-pdf/herramienta && uv sync --frozen && uv pip install zxing-cpp==3.1.1 tqdm && cd .. && herramienta/.venv/bin/python generar.py)   # the NIST PDF, the Spanish trusted list, the BOE PDF and three Sectigo stamps; about a minute, mostly pauses
python biometria-hf/generar.py todo   # Hugging Face's public API, no credentials or cost; about five minutes
python smaug-nemotron/generar.py        # Hugging Face's public API and byte ranges, no GPU or credentials; about an hour
python tabular-fundacional/generar.py --etapa datos   # then medir and resumir (see its LEEME); the foundation models need an NVIDIA GPU and TabPFN-3.5 needs its licence accepted; about two and a half hours
python pqc-tls/generar.py --etapa resumen   # recomputes the summary of the published probe; without --etapa it repeats the probe live (OpenSSL 3.5 or later, about six minutes) and overwrites the files
python recetas-catsalut/generar.py --etapa resumen   # recomputes series, reconciliation, model and decompositions without querying the portals; without --etapa it repeats the Generalitat portal queries and the Ministry download (about five minutes) and overwrites the files
python guardarrailes/ola.py          # the Hugging Face models API; seconds
python guardarrailes/generar.py      # needs an NVIDIA GPU and requirements-gpu.txt; about four hours on an RTX 5090
python videovigilancia/generar.py    # 37 files from the Procurement Platform (about 6 GB) and the specifications at one request per second; several hours
python videovigilancia/lista_rostros.py  # on the specification cache of generar.py; seconds
python hf-activos/generar.py         # safetensors headers of 100 repositories; an hour, or minutes with HF_ACTIVOS_CACHE
python nvd-fichas/generar.py         # NVD API 2.0, no key; about twenty minutes because of the request limit
python parque-instalado/generar.py   # CISA's KEV catalogue and the StatCounter series; seconds
python evaluador-bucle/generar.py    # deterministic: seed 20260917; half a minute, no network
python rsi-survey/generar.py         # coded transcription of the survey; instant, no network
python arc-agi/generar.py            # the four JSON files behind arcprize.org's leaderboard; seconds; the Kaggle table only if the client is configured
python gauge-cuantizacion/generar.py # reading tables of the results data set on Hugging Face; aggregates, no raw data; seconds
python gauge-cuantizacion/extraer_fila.py  # 64 weights of one row of Pythia-410M's W_O and their INT4 rounding, for the grid figure; needs the public weights in the Hugging Face cache
```

None needs credentials. `kev`, `hf-tendencia`, `agi-tendencias`,
`deepseek-kv`, `euvd-kev`, `netscaler`, `hf-activos`, `nvd-fichas`, `parque-instalado`, `arc-agi` and `gauge-cuantizacion` query an API or download public files (`arc-agi` adds the head of the Kaggle tables only if it finds the client configured); `ijepa`,
`rag-sintetico`, `evaluador-bucle` and `rsi-survey` never leave the machine.

## Notebooks

One reading notebook per measurement, runnable in the browser with Binder
(it launches on this very repository, so the data sit next to the notebook and
nothing has to be downloaded and no account is needed) or locally with
`jupyter lab`. They only read; to take the snapshot again there is
`generar.py`.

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

The synthetic-RAG measurement also has a demo on Hugging Face,
[ManPla/rag-sintetico](https://huggingface.co/spaces/ManPla/rag-sintetico): the same corpus and the same in-memory index,
to pick a query and who launches it and see what the system reads under each
variant.

Binder's first launch takes a few minutes, because it builds the image; the
following ones come from its cache.

## Fixed environment

The published figures were drawn with Python 3.11.14, pandas 2.3.3,
matplotlib 3.10.7 and NumPy 2.3.3, on CPU. Those versions, and those of
everything they pull in, are in `uv.lock`. There are three ways to run the
notebooks with them:

| Way | What is needed | Command |
|---|---|---|
| Binder | a browser | the links above |
| uv | [uv](https://docs.astral.sh/uv/) installed | `uv sync --group interactivo` and `uv run jupyter lab` |
| Docker | Docker installed | `docker build -t manplanet-datos .` and `docker run --rm -p 8888:8888 manplanet-datos jupyter lab --ip 0.0.0.0 --no-browser` |

Binder reads the `binder/` folder: `requirements.txt`, which is generated
from the lock and is not edited by hand, and `runtime.txt`, which fixes its
interpreter. Without uv, `pip install -r binder/requirements.txt` installs
the same versions.

Each layer guarantees a different thing, and none guarantees everything:

- **The lock** gives the same versions for as long as the Python package
  index keeps those files.
- **The Dockerfile** adds the base system. Its two starting images are
  referenced by digest and not by tag, and they can be built for as long as
  their registries serve them.
- **An image already built and stored** depends on no registry.

## Monthly check

`comprobar.py` runs the seventeen notebooks and computes a fingerprint of
what each one prints, tables and text, without the figures. With the
environment of the lock, it compares it with the one stored in
`huellas.json`: the notebook has to work and has to keep saying the same.
`vigencia-boe` is run but not compared, because its data are renewed daily.

```bash
uv run python comprobar.py          # all seventeen
uv run python comprobar.py kev      # one
python comprobar_fuentes.py         # the ten public sources
```

On the 1st of each month four checks run in this repository:

| Check | What it runs | What a failure indicates |
|---|---|---|
| fixed versions | the notebooks with the lock, and their fingerprints | that a notebook no longer gives what was published |
| latest versions | the notebooks with Python 3.14 and the latest of each library | that a new version breaks them, before it is fixed in the lock |
| container | the image build and the notebooks inside it | that the Dockerfile no longer builds |
| sources | a minimal request to each source in `fuentes.csv` | that a source has stopped answering |

The sources check does not take any snapshot again. When a script
regenerates its data, its fingerprints are fixed again with
`uv run python comprobar.py --fijar`, in the same change.

## How to cite

```bibtex
@misc{munozpla2026mediciones,
  author = {Muñoz Plá, Manuel},
  title  = {Mediciones que respaldan los artículos de manpla.net},
  year   = {2026},
  url    = {https://github.com/mmunozpl/ManPlaNet-datos},
  note   = {Versión 2026.09.29}
}
```

## Licence

The scripts, under [Apache-2.0](LICENSE). The own measurements (`kev`,
`hf-tendencia`, `agi-tendencias`, `ijepa`, `transformers`, `sigma`,
`rag-sintetico`, `gauge-cuantizacion`, `firma-pdf`, `pqc-tls` and `vigencia-boe`) under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party material keeps its terms, and each record declares them:

- **KEV**: the daily count is taken from the feed CISA publishes under the
  licence linked from the catalogue itself; no entry is redistributed.
- **Hugging Face and arXiv**: metadata and counts read from their public
  APIs; no weights, no code, no papers.
- **SigmaHQ**: identifiers and aggregable fields of the rules, which are
  published under the Detection Rule License 1.1; no titles, no descriptions,
  no detection logic.
- **Adult**: Becker and Kohavi, UCI Machine Learning Repository, 1996,
  [CC BY 4.0](https://doi.org/10.24432/C5XW20); kept unmodified.
- **ARC Prize**: the figures it publishes in the JSON files behind its
  verified leaderboard and the head of its Kaggle tables; no ARC-AGI task.
- **BOE**: metadata and links from the Biblioteca Jurídica Digital, reusable
  under the terms of its legal notice and of Law 37/2007, citing the source.
- **VERIS Community Database**: the `grc-extendido` aggregates derived from
  it (`veris_*.csv` and `perdida_*.csv`) are published under the licence of
  their source, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/);
  no record of the original file is redistributed.
- **Criteo Uplift Prediction Dataset 2.1**: the `uplift-criteo` aggregates
  are results computed on it, attributed to Criteo, and offered under its
  licence, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/),
  for non-commercial use; the original file is not redistributed.
- **PDF signing**: `firma-pdf/datos/documento.pdf` is the first three pages of NIST CSWP 29 (CSF 2.0), a work of the US Government, not subject to copyright in that country. The authority and the signer of the measurement are fictitious test ones, and their key is published on purpose so the measurement can be repeated. Of the signed BOE PDF only its signature format is recorded; it is not redistributed. The application in `herramienta/` is the copy the measurement was made with; the published one lives at [mmunozpl/firma-pdf](https://github.com/mmunozpl/firma-pdf), under Apache-2.0 and without maintenance or support.
- **Hugging Face (synthetic faces and detectors)**: `biometria-hf` publishes the identifiers, metadata and counts returned by the public API, without weights, code or images; the names of the face-swapping tools are only in its CSV files.
- **Open-weight models and XSTest**: `smaug-nemotron` publishes counts, headers, windowed differences and figures transcribed from model cards, without weights; the models' responses to XSTest are not published, only their counts and the labels of the manual review. XSTest is CC BY 4.0 and WildGuard, Apache-2.0.
- **BeyondArena, TabICLv2 and TabPFN-3.5**: `tabular-fundacional` publishes error metrics and timings, without the source data, which keep their authors' copyright and are downloaded from `TabArena/BeyondArena` at the pinned revision, and without model predictions. The TabICLv2 weights are BSD-3-Clause; the TabPFN-3.5 weights carry Prior Labs' non-commercial licence, which does not allow use in production.
- **CatSalut and Ministry of Health**: `recetas-catsalut` publishes aggregates of the dataset «Receptes facturades al Servei Català de la Salut» (`thrd-jj3r`), attributed to the Servei Català de la Salut under the [Llicència oberta d'ús d'informació - Catalunya](https://administraciodigital.gencat.cat/ca/dades/dades-obertes/informacio-practica/llicencies/), and the figures for Catalonia, Andalusia and the national total from the Ministry of Health's monthly prescription billing tables, reusable with attribution under its legal notice. They are aggregates without direct identifiers, and the two finest are published with cells of fewer than three prescriptions grouped (see `recetas-catsalut/LEEME.md`).
- **Tranco**: `pqc-tls` downloads list `94LV2` from tranco-list.eu by its identifier and does not redistribute it. The published probe identifies each domain with a code that cannot be traced back to its name, without its rank in the list, and groups certificate issuers with fewer than ten observations under «otros».