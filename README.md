# GameVision AI

Proyecto transversal (TFM) del Máster de Data Science e Inteligencia Artificial de EVOLVE (2026-2027).

GameVision AI es un producto de analítica deportiva orientado al **análisis del rendimiento individual de futbolistas para el scouting**.

- **Problema:** comparar futbolistas de forma objetiva es difícil cuando sus minutos, posiciones y contextos de juego son distintos.
- **Usuario:** analista de scouting.
- **Objetivo:** transformar datos de eventos de partidos en indicadores de rendimiento individual comparables, normalizados por tiempo de juego y contextualizados por posición y situación del encuentro.

El prototipo se desarrolla con datos históricos de [StatsBomb Open Data](https://github.com/hudl/open-data) (LaLiga 2015/2016). Su aplicación al scouting actual requeriría datos actualizados.

## Equipo

| Nombre | Usuario de GitHub |
|---|---|
| Álvaro Álvarez Zazo | [@SirZazo](https://github.com/SirZazo) |
| Antoni Serra Serra | [@tsserra](https://github.com/tsserra) |
| Daniel Fabelo Santana | [@DannyCanario](https://github.com/DannyCanario) |
| Cynthia Pérez Gil | [@CynthiaPerezGil](https://github.com/CynthiaPerezGil) |

## Estado del proyecto

**Idea seleccionada:** GameVision AI. Las otras propuestas de la Actividad 0, BusMatch y ReIngreso 30, se describen en [`00_ideas.md`](docs/entregas/00_ideas.md).

**Actividad 1 completada:**

- Adquisición automatizada de la fuente, con registro de la versión descargada.
- Auditoría de calidad de todo el catálogo de StatsBomb.
- Pipeline de limpieza que genera la capa Silver (8 tablas) de la muestra piloto, con 57 validaciones y 37 pruebas automatizadas.
- EDA descriptivo de la muestra piloto y conclusiones de viabilidad.

**Siguiente paso:** completar las mejoras pendientes de Silver y avanzar hacia el modelo de datos, SQL y capa Gold (Actividad 2).

## Entregas

| Actividad | Documento | Evidencias |
|---|---|---|
| 0. Equipos, ideas de producto y repositorio | [`00_ideas.md`](docs/entregas/00_ideas.md) | — |
| 1. Python: fuentes de datos, EDA y limpieza | [`01_python.md`](docs/entregas/01_python.md) | [Auditoría](notebooks/01_data_audit.ipynb) · [EDA](notebooks/02_silver_eda.ipynb) · [Pipeline](src/) · [Pruebas](tests/) · [Datos](data/README.md) |

## Arquitectura

```text
StatsBomb Open Data ─► Bronze ─► Manifiesto de muestra ─► Silver ─► Gold
                     JSON original   (partidos)          8 tablas    (Actividad 2)
                                                         Parquet
```

```text
.
├── data/                  # Capas de datos y guía de reproducción (data/README.md)
│   ├── bronze/            # Datos originales (no versionados)
│   ├── samples/           # Manifiestos de muestra
│   ├── silver/            # Tablas limpias y validadas (no versionadas)
│   └── gold/              # Datos integrados y agregados (pendiente)
├── docs/entregas/         # Documentos de cada actividad
├── notebooks/             # Auditoría de calidad y EDA
├── src/
│   ├── ingestion/         # Descarga de la fuente
│   ├── sampling/          # Selección y carga de la muestra
│   └── silver/            # Pipeline de limpieza y validación
├── tests/                 # Pruebas automatizadas
└── requirements.txt       # Dependencias
```

## Instalación y ejecución

**Requisitos:** Python 3.11 o superior, Git y unos 16 GB de espacio libre en disco.

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

Desde la raíz del repositorio:

```bash
python -m src.ingestion.download_statsbomb                                              # Datos originales
python -m src.sampling.select_match_sample                                              # Muestra piloto
python -m src.silver.build_silver --manifest data/samples/laliga_2015_2016_3825565.csv  # Capa Silver
python -m unittest tests.test_silver_structural tests.test_silver_rules                 # Pruebas
```

Los notebooks se ejecutan desde `notebooks/` con el kernel del entorno virtual, o desde la línea de comandos:

```bash
cd notebooks
jupyter nbconvert --to notebook --execute --inplace 02_silver_eda.ipynb
```

Para la reproducción detallada de los datos (versión exacta de la fuente, parámetros de la muestra, tablas y variables), consulta [`data/README.md`](data/README.md).