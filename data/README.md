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

## 4. Current status

- [x] Automated data ingestion.
- [x] Bronze layer.
- [x] Source version tracking.
- [ ] Source usage conditions and privacy.
- [ ] Exact version retrieval.
- [ ] Data audit and exploratory analysis.
- [ ] Data cleaning and Silver layer.
- [ ] Gold layer.