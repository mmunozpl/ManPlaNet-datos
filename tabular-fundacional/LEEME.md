# Modelos fundacionales tabulares frente a árboles, por régimen de partición

Medición que acompaña a la monografía «Cuándo los modelos fundacionales
tabulares pierden su ventaja frente a los árboles de gradiente». Con el mismo número de filas de
entrenamiento, compara dos modelos fundacionales tabulares (TabPFN-3.5 y
TabICLv2) con cuatro árboles de gradiente y una regresión lineal cuando la
prueba sale al azar del mismo conjunto, cuando trae grupos que el
entrenamiento no ha visto y cuando trae fechas posteriores.

## Diseño

- **Conjuntos**: siete de BeyondArena con licencia abierta y sin datos de
  personas, cinco agrupados y dos temporales (`conjuntos.csv`, con la huella
  de cada fichero).
- **Regímenes**: `azar`; `grupo_nuevo` (se aparta alrededor del 20 % de los
  grupos y de las filas, o un grupo entero si hay cinco o menos); `futuro`
  (la prueba sale del último 20 % de las observaciones ordenadas por fecha y el entrenamiento, de las anteriores).
- **Tamaños**: 1.000, 4.000 y 16.000 filas de entrenamiento, prueba fija de
  2.000 filas y cinco semillas. Las celdas que no caben en un conjunto no se
  miden (video_game_fps no llega a 16.000).
- **Modelos**: regresión Ridge o logística, LightGBM por defecto y optimizado (25
  configuraciones al azar con validación interior que respeta el régimen),
  XGBoost y CatBoost por defecto, TabICLv2 y TabPFN-3.5. En los conjuntos
  agrupados, variantes `_id` con el identificador de grupo como columna.
- **Error**: RMSE dividido por la desviación típica de la prueba en
  regresión, 1 − AUC en binaria y log-loss en multiclase.

## Procedencia y licencia

- Los datos se descargan del repositorio `TabArena/BeyondArena` de Hugging
  Face en la revisión `2ecfe882ccfb814fc27c4de10a64ceefd5d7655c`. Ese
  repositorio conserva el copyright de los autores originales, así que los
  ficheros no se redistribuyen: quedan en `crudo/`, fuera del control de
  versiones. La licencia y la fuente original de cada conjunto están en
  `conjuntos.csv`.
- TabICLv2: pesos `jingang/TabICL` en la revisión
  `4dcd344ece2c00be9e831fdd35bed57b5ad83e19` (`tabicl-regressor-v2-20260212`
  y `tabicl-classifier-v2-20260212`), licencia BSD-3-Clause.
- TabPFN-3.5: pesos `tabpfn-v3.5-20260909` de `Prior-Labs/tabpfn_3_5`
  (revisión `06bf2ba35c80a92a3b9abb436b99cf49e7a0365e`, sha256
  `ece4d67eadfea42eb0e610df5189bea60cb7f31073d81e9c7a019b76eacf0be3`), con la
  licencia no comercial de Prior Labs, que exige aceptarla con una cuenta
  antes de descargarlos. Aquí se publican métricas de error, no predicciones
  del modelo.

## Reproducir

```bash
uv venv --python 3.14.10 .venv-tabular
uv pip install --python .venv-tabular -r tabular-fundacional/requisitos.txt \
    --extra-index-url https://download.pytorch.org/whl/cu132
.venv-tabular/bin/python tabular-fundacional/generar.py --etapa datos
.venv-tabular/bin/python tabular-fundacional/generar.py --etapa medir
TABPFN_TOKEN=... .venv-tabular/bin/python tabular-fundacional/generar.py \
    --etapa medir --modelos tabpfn tabpfn_id
.venv-tabular/bin/python tabular-fundacional/generar.py --etapa resumir
```

La etapa `medir` se reanuda donde se quedó. Los modelos fundacionales
necesitan GPU; se midieron en una NVIDIA RTX 5090 de 32 GB, y los árboles en
un AMD Ryzen 9 5950X con 16 hilos. Las 1.480 celdas sin TabPFN tardaron
2 h 27 min, casi todas en LightGBM optimizado, y las 340 de TabPFN-3.5, 10 min.

## Ficheros

| Fichero | Qué contiene |
|---|---|
| `conjuntos.csv` | los siete conjuntos: tarea, columna de grupo o de tiempo, filas, columnas, licencia, fuente y huella |
| `resultados.csv` | una fila por celda (conjunto, régimen, tamaño, semilla y modelo): error, métricas auxiliares, tiempos, dispositivo, grupos a cada lado y versión |
| `resumen.csv` | posición media y mejora posible por modelo, régimen y tamaño, con todos los conjuntos, con los que llegan a los tres tamaños y con los agrupados o temporales que llegan a ellos, para comparar regímenes sobre los mismos conjuntos |
| `por_conjunto.csv` | mediana, mínimo y máximo del error en las cinco semillas |
| `ventaja.csv` | ventaja V = 1 − E(TabPFN-3.5) / E(LightGBM optimizado), la pareja fijada de antemano, y la del mejor de cada familia elegido con el error de prueba (retrospectiva), sin y con el identificador de grupo; mediana, mínimo, máximo y consistencia (al menos 4 de 5 semillas con el mismo signo) |
| `efecto_id.csv` | cambio relativo del error al añadir el identificador de grupo, emparejado por semilla |
| `tiempos.csv` | segundos medianos de ajuste, de predicción y de los dos juntos, con el dispositivo |
| `solape.csv` | con la partición al azar, parte de las filas de prueba cuyo grupo está en el entrenamiento y filas de entrenamiento por cada una |
| `requisitos.txt` | las versiones exactas de la medición |
