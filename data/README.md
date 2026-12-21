# GameVision - Data

Guía para obtener los datos originales, generar la muestra y construir la capa Silver. Todos los comandos se ejecutan desde la raíz del repositorio.

La justificación de la fuente, la muestra y las decisiones de limpieza se documenta en [`docs/entregas/01_python.md`](../docs/entregas/01_python.md).

## 1. Requisitos

| Requisito | Detalle |
|---|---|
| Python | 3.11 o superior (probado con 3.15) |
| Git | Necesario para descargar la fuente |
| Espacio en disco | Unos 16 GB para los datos originales, más espacio temporal durante la descarga |
| Conexión a internet | Solo para la descarga |
| Dependencias | [`requirements.txt`](../requirements.txt) |
| Jupyter | Opcional, solo para ejecutar los notebooks |

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

## 2. Reproducción rápida

```bash
python -m src.ingestion.download_statsbomb                                              # 1. Datos originales (Bronze)
python -m src.sampling.select_match_sample                                              # 2. Manifiesto de la muestra
python -m src.silver.build_silver --manifest data/samples/laliga_2015_2016_3825565.csv  # 3. Capa Silver
python -m unittest tests.test_silver_structural tests.test_silver_rules                 # 4. Pruebas
```

Resultado esperado:

- `data/bronze/statsbomb/` con los archivos JSON de la fuente y `_source_commit.txt`.
- `data/samples/laliga_2015_2016_3825565.csv` con una fila.
- `data/silver/laliga_2015_2016_3825565/` con ocho Parquet y `run_info.json`; la ejecución termina con `Validations passed: 57`.
- `Ran 37 tests ... OK`.

Los resultados de referencia se obtuvieron con la versión de la fuente indicada en la sección 3. Con una versión posterior pueden variar.

## 3. Datos originales (Bronze)

**Fuente:** StatsBomb Open Data, https://github.com/hudl/open-data. Se utilizan los archivos de competiciones, partidos, alineaciones y eventos de LaLiga 2015/2016 (`competition_id = 11`, `season_id = 27`).

```bash
python -m src.ingestion.download_statsbomb
```

[`src/ingestion/download_statsbomb.py`](../src/ingestion/download_statsbomb.py) clona la versión más reciente del repositorio de origen en un directorio temporal, copia su directorio `data/` en `data/bronze/statsbomb/` y registra el commit descargado en `_source_commit.txt`. Los archivos se conservan sin modificar.

La copia se añade al contenido existente. Para descargar una versión distinta, vacía antes `data/bronze/statsbomb/` y evitarás mezclar versiones.

### Versión de referencia

| Atributo | Valor |
|---|---|
| Commit | `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb` |
| Fecha de descarga | 2026-11-28 |
| Archivos JSON | 8.977 |

El script no permite elegir la versión. Para obtener exactamente la de referencia:

```bash
git init /tmp/open-data
git -C /tmp/open-data remote add origin https://github.com/hudl/open-data.git
git -C /tmp/open-data fetch --depth 1 origin 4b73468fc5b0f1950f9f66fada70ad3a4f9327cb
git -C /tmp/open-data checkout FETCH_HEAD
mkdir -p data/bronze/statsbomb
cp -r /tmp/open-data/data/. data/bronze/statsbomb/
git -C /tmp/open-data rev-parse HEAD > data/bronze/statsbomb/_source_commit.txt
```

Para comprobar qué versión hay descargada, consulta `data/bronze/statsbomb/_source_commit.txt`.

## 4. Muestra

### Selección

La muestra se define en un manifiesto CSV que referencia los archivos de Bronze, sin copiarlos.

```bash
python -m src.sampling.select_match_sample                                 # Muestra piloto: partido 3825565
python -m src.sampling.select_match_sample --match-id 3825565,3825564      # Partidos concretos
python -m src.sampling.select_match_sample --matchweeks 1-2                # Jornadas completas
```

| Parámetro | Valor por defecto | Descripción |
|---|---|---|
| `--competition-id` | `11` | Competición |
| `--season-id` | `27` | Temporada |
| `--match-id` | `3825565` si no se indica otra selección | Partidos, separados por comas |
| `--matchweeks` | — | Jornadas: `1`, `1-2` o `1,2,5-6`. Excluyente con `--match-id` |
| `--output` | `data/samples/<competición>_<temporada>_<selección>.csv` | Ruta del manifiesto |
| `--bronze-dir` | `data/bronze/statsbomb` | Directorio de Bronze |

El script se detiene si algún partido no existe, está duplicado o le faltan archivos de eventos o alineaciones.

El manifiesto de la muestra piloto, `data/samples/laliga_2015_2016_3825565.csv` (Espanyol – Getafe, 22/08/2015), se incluye en el repositorio. Su columna `source_commit` indica la versión de la fuente con la que se generó. Si se regenera, toma el commit de la copia local de Bronze.

### Carga de los datos originales

Para explorar los datos originales de una muestra sin transformarlos:

```python
from src.sampling.load_sample import load_sample

matches_df, events_df, lineups_df = load_sample("data/samples/laliga_2015_2016_3825565.csv")
```

Devuelve tres DataFrames relacionados por `match_id`: partidos, eventos y alineaciones.

## 5. Capa Silver

### Generación

```bash
python -m src.silver.build_silver --manifest data/samples/laliga_2015_2016_3825565.csv
```

| Parámetro | Valor por defecto |
|---|---|
| `--manifest` | `data/samples/laliga_2015_2016_3825565.csv` |
| `--bronze-dir` | `data/bronze/statsbomb` |
| `--output-dir` | `data/silver/<nombre del manifiesto sin extensión>` |

El pipeline ([`src/silver/`](../src/silver/)) está diseñado para funcionar con cualquier manifiesto. Ejecuta 57 validaciones y, si alguna falla, se detiene sin dar la salida por válida. La ampliación de intervalos se ha comprobado con el partido piloto.

### Tablas

| Tabla | Una fila por… | Clave | Filas (piloto) | Columnas |
|---|---|---|---:|---:|
| `competitions` | competición y temporada | `competition_id`, `season_id` | 1 | 12 |
| `matches` | partido | `match_id` | 1 | 24 |
| `teams` | equipo | `team_id` | 2 | 5 |
| `players` | futbolista | `player_id` | 36 | 5 |
| `lineups` | convocado y partido | `match_id`, `team_id`, `player_id` | 36 | 6 |
| `events` | evento | `match_id`, `event_id` | 3.296 | 165 |
| `player_minutes` | convocado y partido | `match_id`, `team_id`, `player_id` | 36 | 19 |
| `participation_intervals` | intervalo activo por jugador y partido | `match_id`, `player_id`, `interval_id` | 29 | 17 |

Las tablas se relacionan mediante `match_id`, `team_id`, `player_id` y `competition_id`/`season_id`.

La tabla `participation_intervals` materializa los intervalos activos de las secuencias definitivas reconstruidas mediante la máquina de estados de Data Audit (§4.7). Conserva los límites temporales y los identificadores, períodos, índices y motivos de entrada y salida. Se valida la integridad de claves, los campos obligatorios, los límites y duraciones, la numeración consecutiva, la ausencia de solapamientos, la cobertura de participantes válidos y la coincidencia entre la suma de las duraciones y los segundos disputados.

`run_info.json` registra el manifiesto y su huella SHA-256, el commit de origen, las filas y columnas de cada tabla, la duración de cada partido, las correcciones aplicadas, las validaciones superadas y las versiones de Python, pandas y pyarrow.

```python
import pandas as pd

events = pd.read_parquet("data/silver/laliga_2015_2016_3825565/events.parquet")
```

## 6. Variables principales

| Tabla | Variables |
|---|---|
| `competitions` | `competition_name`, `season_name`, `country_name`, `competition_gender` |
| `matches` | `match_date`, `kick_off`, `match_week`, `home_team_id`, `away_team_id`, `home_score`, `away_score`, `competition_stage_name`, `source_commit` |
| `teams` | `team_name`, `country_name` |
| `players` | `player_name`, `player_nickname`, `country_name` |
| `lineups` | `jersey_number`, `is_starter`, `position_interval_count` |
| `events` | **Comunes:** `event_id`, `event_index`, `period`, `timestamp`, `type_name`, `team_id`, `player_id`, `position_name`, `location_x`, `location_y`, `possession`, `play_pattern_name`, `under_pressure`, `duration_seconds`.<br>**Por tipo de evento:** `pass_*`, `shot_*` (incluido `shot_statsbomb_xg`), `carry_*`, `duel_*`, `dribble_*`, `goalkeeper_*`, etc.<br>**Reloj:** `local_seconds`, `elapsed_seconds`, `period_duration_seconds`, `timestamp_valid`, `clock_regression`, `is_shootout`. |
| `player_minutes` | `has_played`, `seconds_played`, `minutes_played`, `match_duration_minutes`, `sequence_valid`, `sequence_corrected`, `needs_review` e indicadores de calidad del partido |
| `participation_intervals` | `interval_id`, `start_seconds`, `end_seconds`, `duration_seconds`, `start_ms`, `end_ms`, `start_period`, `end_period`, `start_index`, `end_index`, `start_event_id`, `end_event_id`, `start_reason`, `end_reason` |

Al utilizarlas, ten en cuenta que:

- Las coordenadas usan el sistema de StatsBomb (campo de 120 × 80 yardas) y los tiempos se expresan en segundos.
- `local_seconds` se cuenta desde el inicio del periodo y `elapsed_seconds`, desde el inicio del partido, sin descanso ni tanda de penaltis.
- Las columnas por tipo de evento solo tienen valor en su tipo; filtra primero por `type_name`.
- Los indicadores booleanos solo toman el valor verdadero; un nulo no equivale necesariamente a falso.
- `minutes_played` es el tiempo de participación reconstruido, incluido el añadido. Los convocados que no jugaron tienen 0 minutos y no generan intervalos activos.
- Los límites de `participation_intervals` se expresan en el reloj acumulado del partido; `start_ms` y `end_ms` están en milisegundos. Los intervalos activos son una derivación de GameVision y no equivalen a los intervalos posicionales originales de StatsBomb.

Para la especificación de StatsBomb de cada campo, consulta el directorio [`doc/`](https://github.com/hudl/open-data/tree/master/doc) del repositorio de origen.

## 7. Estructura de almacenamiento

```text
data/
├── bronze/statsbomb/                  # Datos originales (no versionados)
│   ├── competitions.json
│   ├── matches/{competition_id}/{season_id}.json
│   ├── lineups/{match_id}.json
│   ├── events/{match_id}.json
│   ├── three-sixty/{match_id}.json    # No disponible para LaLiga 2015/2016
│   └── _source_commit.txt
├── samples/                           # Manifiestos de muestra (versionados)
│   └── laliga_2015_2016_3825565.csv
├── silver/                            # Tablas limpias (no versionadas)
│   └── laliga_2015_2016_3825565/
│       ├── competitions.parquet
│       ├── matches.parquet
│       ├── teams.parquet
│       ├── players.parquet
│       ├── lineups.parquet
│       ├── events.parquet
│       ├── player_minutes.parquet
│       ├── participation_intervals.parquet
│       └── run_info.json
└── gold/                              # Datos agregados (no versionados)
```

`bronze/`, `silver/` y `gold/` están excluidos mediante `.gitignore` y deben regenerarse en cada copia del repositorio.

## 8. Notebooks (opcional)

Se ejecutan desde el directorio `notebooks/`:

| Notebook | Requisitos |
|---|---|
| [`01_data_audit.ipynb`](../notebooks/01_data_audit.ipynb) | Bronze completo y conexión a internet para la recuperación histórica de partidos (sección 1.2). |
| [`02_silver_eda.ipynb`](../notebooks/02_silver_eda.ipynb) | Capa Silver del piloto (sección 5). |

## 9. Condiciones de acceso y almacenamiento

- **Acceso:** el repositorio de origen es público y se accede por HTTPS, sin credenciales ni claves de API.
- **Almacenamiento:** los datos originales y las tablas generadas se guardan solo en local y no se suben al repositorio.
- **Credenciales:** el procedimiento no requiere ninguna; no incorpores credenciales al repositorio.

StatsBomb Open Data indica en su repositorio público que los datos se publican para uso público en investigación y análisis, y solicita atribución a StatsBomb (incluyendo su logo cuando corresponda en publicaciones). Antes de publicar resultados o redistribuciones fuera del contexto académico del proyecto, debe revisarse la licencia/condición vigente en el repositorio de origen.

Para las condiciones de uso y la protección de datos, consulta los apartados «Condiciones de uso» y «Protección y privacidad» de [`01_python.md`](../docs/entregas/01_python.md).
