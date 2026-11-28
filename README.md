# TFM - EVOLVE

Proyecto transversal del Máster de Data Science e Inteligencia Artificial (2026-2027).

## Integrantes

| Nombre | Usuario de GitHub |
|---|---|
| Álvaro Álvarez Zazo | [@SirZazo](https://github.com/SirZazo) |
| Antoni Serra Serra | [@tsserra](https://github.com/tsserra) |
| Daniel Fabelo Santana | [@DannyCanario](https://github.com/DannyCanario) |
| Cynthia Pérez Gil | [@CynthiaPerezGil](https://github.com/CynthiaPerezGil) |

## Estado del proyecto

**Exploración de ideas**

Actualmente, GameVision AI se está evaluando como candidata provisional
en la Actividad 1: fuentes de datos, EDA y limpieza.

El objetivo de esta fase es comprobar la disponibilidad, calidad
y viabilidad de los datos antes de la selección definitiva del producto.

## Propuestas de producto

### 1. BusMatch

Plataforma de análisis de movilidad que identifica oportunidades de nuevas rutas de transporte colectivo y genera informes comerciales para empresas de autobuses.

### 2. ReIngreso 30

Sistema inteligente de predicción de reingresos hospitalarios mediante inteligencia artificial. Estima el riesgo de reingreso a 30 días y proporciona predicciones explicables para apoyar las decisiones de los profesionales sanitarios.

### 3. GameVision AI

Plataforma de análisis del rendimiento futbolístico y predicción de resultados mediante inteligencia artificial. Permite comparar jugadores y equipos y estimar las probabilidades de victoria, empate o derrota.

## Documentación

- [Actividad 0 - Ideas de producto](docs/entregas/00_ideas.md)
- [Documentación de datos](data/README.md)

## Inicialización del proyecto

Una vez clonado el repositorio, seguir los siguientes pasos
desde la raíz del proyecto.

### Requisitos previos

- Python 3.
- Git.
- Conexión a Internet.
- Espacio disponible en disco.

### 1. Crear y activar el entorno virtual

En Linux o WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 3. Descargar los datos de origen

```bash
python -m src.ingestion.download_statsbomb
```

Este proceso automatiza la descarga de StatsBomb Open Data
y almacena los datos originales en la capa Bronze:

`data/bronze/statsbomb/`

La descarga inicial ocupa aproximadamente 16 GB, aunque
durante la ejecución se necesita espacio adicional para
almacenar temporalmente el repositorio de origen.

El proceso registra el hash del commit de origen para
mantener la trazabilidad de los datos. Actualmente, descarga
la última versión disponible del repositorio de StatsBomb.

Los datos descargados se almacenan localmente y se excluyen
del control de versiones mediante `.gitignore`.

Para más información, consultar la
[documentación de datos](data/README.md).