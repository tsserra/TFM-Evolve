# GameVision - Data

## 1. Data source

Los datos utilizados en GameVision proceden de StatsBomb Open Data,
un repositorio que proporciona datos de competiciones, partidos,
alineaciones y eventos de fútbol.

Repositorio de origen:
https://github.com/hudl/open-data

## 2. Data architecture

El proyecto organiza los datos en tres capas:

- **Bronze:** datos originales sin transformar.
- **Silver:** datos limpios, estructurados y validados.
- **Gold:** datos integrados y preparados para análisis y modelos.

## 3. Bronze - Data ingestion

La descarga de los datos está automatizada mediante el script
`src/ingestion/download_statsbomb.py`.

Desde la raíz del proyecto, ejecutar:

```bash
python -m src.ingestion.download_statsbomb
```

El proceso realiza las siguientes operaciones:

1. Clona el repositorio de StatsBomb en un directorio temporal.
2. Copia los datos originales a la capa Bronze.
3. Guarda el hash del commit de origen para garantizar su trazabilidad.
4. Elimina automáticamente el directorio temporal.
5. Muestra un resumen de la descarga.

### Directory structure

```text
data/
├── bronze/
│   └── statsbomb/
│       ├── competitions.json
│       ├── events/
│       ├── lineups/
│       ├── matches/
│       ├── three-sixty/
│       └── _source_commit.txt
├── silver/
└── gold/
```

### Initial ingestion results

| Metric | Result |
|---|---|
| Access date | 2026-11-28 |
| JSON files | 8,977 |
| Disk usage | 16 GB (approx.) |
| Source version | `_source_commit.txt` |

Los datos se almacenan localmente y se excluyen del repositorio
mediante `.gitignore`.

## 4. Sampling (Actividad 1)

Para iniciar la Actividad 1 se ha definido una muestra reproducible de
la Premier League 2015/2016 (competición `2`, temporada `27`).

- **Criterio:** 20 partidos correspondientes a las dos primeras jornadas
  (`match_week` 1 y 2), ordenados por `match_week`, `match_date`,
  `kick_off` y `match_id`.
- **Justificación:** proporciona una muestra inicial pequeña y completa
  para validar el flujo de EDA, limpieza y validación antes de escalar al
  resto de la temporada.
- **Limitación temporal:** la muestra cubre solo el inicio de la
  temporada (agosto de 2015) y no representa su evolución completa,
  cambios tácticos, rotaciones ni tramos decisivos.
- **Datos incluidos:** referencias a `matches`, `events` y `lineups` de
  cada partido. No se incluyen datos `three-sixty` (no disponibles para
  esta temporada en Bronze) y su incorporación queda pendiente de
  consultar con el equipo.
- **Trazabilidad:** el manifiesto incluye el commit de origen de
  StatsBomb (`_source_commit.txt`) y rutas relativas a los archivos
  Bronze. No duplica los JSON originales.

### Reproducible execution

```bash
python -m src.sampling.select_match_sample
```

Parámetros configurables (valores por defecto orientados a esta muestra).
Si se omite `--output`, el nombre del manifiesto se genera según la
competición, temporada y jornadas seleccionadas.

```bash
python -m src.sampling.select_match_sample --competition-id 2 --season-id 27 --matchweeks 1-2 --output data/samples/premier_league_2015_2016_mw1-2.csv
```

### Manifest output

- `data/samples/premier_league_2015_2016_mw1-2.csv`
- Tipo: manifiesto de muestreo (no Silver). Contiene IDs de competición,
  temporada, jornada y partido; fecha/hora; IDs y nombres de equipos;
  marcador; estado; commit de origen; rutas relativas a match/events/
  lineups; y flags de disponibilidad.

### Load sample manifest

El script `src/sampling/load_sample.py` carga la muestra a partir del
manifiesto (sin copiar datos), usando las rutas Bronze referenciadas.

```python
from src.sampling.load_sample import load_sample

matches_df, events_df, lineups_df = load_sample(
    "data/samples/premier_league_2015_2016_mw1-2.csv"
)
```

- Devuelve una tupla de 3 DataFrames relacionados por `match_id`.
- `matches_df`: partidos cargados desde los JSON originales.
- `events_df`: eventos de los partidos de la muestra.
- `lineups_df`: una fila por jugador, equipo y partido.

### Source usage note

StatsBomb Open Data indica en su repositorio público que los datos se
publican para uso público en investigación y análisis, y solicita
atribución a StatsBomb (incluyendo su logo cuando corresponda en
publicaciones). Antes de publicar resultados o redistribuciones fuera
del contexto académico del proyecto, debe revisarse la licencia/condición
vigente en el repositorio de origen.

## 5. Current status

- [x] Automated data ingestion.
- [x] Bronze layer.
- [x] Source version tracking.
- [x] Initial match sampling manifest (PL 2015/2016, MW1-2).
- [ ] Source usage conditions and privacy (review pending for publication/redistribution).
- [ ] Exact version retrieval.
- [ ] Data audit and exploratory analysis.
- [ ] Data cleaning and Silver layer.
- [ ] Gold layer.