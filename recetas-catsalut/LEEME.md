# Recetas facturadas al CatSalut: validación, cuadre y descomposición

Medición que acompaña a la entrada «Escaparate y trastienda de los datos.
Gráficos y tableros para quien decide y para quien los prepara». Valida un dato
abierto de facturación de recetas, lo cuadra con una segunda fuente, mide el
efecto del calendario y descompone la variación del importe; sus ficheros
alimentan los dos tableros de la entrada: el cuadro de mando de la dirección
(`cuadro/`) y el tablero técnico de los controles.

## Fuentes

- **CatSalut**: conjunto «Receptes facturades al Servei Català de la Salut»
  (`thrd-jj3r`) del portal de datos abiertos de la Generalitat de Catalunya,
  consultado por su API Socrata. Recetas y envases dispensados en farmacias y
  facturados al CatSalut, con el importe a PVP y la aportación del CatSalut,
  por mes, región sanitaria, edad, sexo y grupo ATC hasta el nivel 4, desde
  enero de 2016. Las filas no se descargan: el portal calcula en su servidor
  los agregados y los recuentos de control. Llicència oberta d'ús
  d'informació - Catalunya.
- **Ministerio de Sanidad**: tablas mensuales «Datos globales de facturación
  de recetas médicas», de enero de 2016 al último mes publicado (recetas
  hasta 2018 y envases desde 2019, y gasto farmacéutico), para Cataluña,
  Andalucía y el total nacional. Reutilización autorizada por el aviso legal
  del Ministerio, citando la fuente.

## Diseño

- **Controles en el servidor** (`controles_servidor.csv`): filas, medidas
  vacías o negativas, menos envases que recetas, aportación mayor que el PVP,
  PVP cero con aportación, filas con cero recetas, región, edad o sexo sin
  especificar, códigos de primer nivel que no son grupos ATC y claves
  repetidas (mes, región, edad, sexo, ATC4).
- **Controles en local** (`controles_locales.csv`): meses ausentes, jerarquía
  ATC, códigos ATC4 con más de una descripción, etiquetas de edad, último mes
  de cada fuente, tablas de Sanidad que repiten la del mes anterior y fecha de
  la última carga del portal.
- **Cuadre** (`cuadre.csv`): cociente mensual de unidades (recetas hasta 2018,
  envases desde 2019) y de la aportación del CatSalut frente al gasto de
  Sanidad, con sus variaciones interanuales. Las tablas de Sanidad que repiten
  la del mes anterior quedan fuera (octubre de 2017, recetas).
- **Calendario y modelo** (`serie_mensual.csv`, `modelo_mensual.csv`,
  `modelo.json`): laborables de lunes a viernes y sábados de cada mes, sin los
  festivos estatales ni los autonómicos de Cataluña (biblioteca `holidays`
  0.109; los locales no se cuentan). Modelo log-lineal de los envases con
  efectos de año y de mes, laborables y sábados, ajustado por mínimos
  cuadrados sin los meses con residuo robusto mayor que tres.
- **Descomposición** (`descomposicion_atc4.csv`,
  `descomposicion_dermatologicos.csv`, `ventanas.json`): LMDI-I aditivo de la
  variación del importe a PVP entre noviembre de 2023-octubre de 2024 y
  noviembre de 2024-octubre de 2025, por grupo ATC de nivel 4, en calendario
  (días equivalentes, un índice de exposición con el sábado ponderado por el
  modelo), actividad (envases por día), mezcla (cuota del grupo) y valor
  unitario (importe medio por envase del grupo, columna `precio`, que no es
  un índice de precios); los grupos con envases o importe nulos en alguna
  ventana van enteros como altas y bajas.
- **Regiones** (`regiones_mes.csv`): envases e importes por mes y región
  sanitaria, para leer la ruptura de enero de 2024 (Decret 116/2023).

## Ficheros

| Fichero | Contenido |
|---|---|
| `catsalut_meta.json` | nombre, atribución, licencia, fecha de la última carga y de la consulta, columnas |
| `mes_atc4.csv` | por mes y grupo ATC4: recetas, envases, importe y aportación |
| `mes_regio_atc1.csv` | por mes, región y grupo ATC1 |
| `mes_edat_sexe.csv` | por mes, grupo de edad y sexo |
| `nomenclatura.csv` | códigos ATC con su descripción, primer y último mes y filas |
| `regions.csv`, `edats.csv` | regiones y etiquetas de edad con su primer y último mes |
| `filas_mes.csv` | filas del conjunto por mes |
| `sanidad.csv` | tablas de Sanidad: año, mes, magnitud, territorio, valor, valor del año anterior y marca de tabla repetida |
| `revisiones_sanidad.csv` | el dato de cada mes frente al que publica la página del año siguiente |
| `serie_mensual.csv` | serie de Cataluña con calendario y las cifras de Sanidad |
| `cuadre.csv`, `modelo_mensual.csv`, `modelo.json` | cuadre y modelo |
| `descomposicion_atc4.csv`, `descomposicion_dermatologicos.csv`, `ventanas.json` | descomposición |
| `regiones_mes.csv` | serie por región |
| `controles_servidor.csv`, `controles_locales.csv` | controles |
| `proteccion.json` | umbral de la protección y recuento de lo agrupado en cada agregado fino |
| `cuadro/hechos.csv` | modelo en estrella para un cuadro de mando: una fila por mes, zona y grupo ATC de primer nivel, con recetas, envases, importe y aportación |
| `cuadro/calendario.csv`, `cuadro/dim_zona.csv`, `cuadro/dim_grupo.csv` | las dimensiones: mes con laborables, sábados y festivos; zona comparable (las siete regiones redibujadas en 2024 van sumadas); grupo ATC (los códigos que no son ATC van en `X`) |

Los datos son agregados publicados por las administraciones, sin
identificadores directos y sin registros individuales identificados.

## Protección de las celdas pequeñas

`mes_atc4.csv` y `mes_regio_atc1.csv` se publican protegidos (etapa
`proteger`): en cada mes, y en cada región en el segundo, las celdas con una o
dos recetas se suman en un grupo `Z`, y si ese grupo no llega a tres recetas se
le añade la celda siguiente más pequeña (supresión complementaria). Los totales
por mes y por región no cambian, y todas las cifras se calculan sobre los
ficheros protegidos. `proteccion.json` dice cuántas celdas se agruparon y
cuántas recetas e importe reúne el grupo `Z`. Los agregados completos se
guardan en `crudo/completo/`, fuera del control de versiones. En la tabla de
hechos del cuadro de mando, `Z` es un grupo más («Celdas con menos de tres
recetas, agrupadas»). La tabla de hechos lleva todas las combinaciones de mes, zona y
grupo: una combinación sin filas en el agregado es actividad nula y figura con
ceros.

## Reproducir

```bash
uv run --group generadores python recetas-catsalut/generar.py --etapa resumen  # sin red
uv run --group generadores python recetas-catsalut/generar.py                  # todas
```

La primera orden recalcula serie, cuadre, modelo y descomposiciones a partir
de los agregados publicados. La segunda repite las consultas al portal y la
descarga de Sanidad (unos cinco minutos); si el CatSalut ha cargado meses
nuevos, las cifras cambian. Las páginas de Sanidad se guardan en `crudo/`,
fuera del control de versiones.
