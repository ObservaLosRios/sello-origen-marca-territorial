# Sello de Origen – Pipeline y Exploración

Este repositorio organiza el flujo completo para limpiar y explorar el dataset de sellos de origen de Chile.

## Estructura

```
.
├── data/
│   ├── raw/                # Archivos originales
│   ├── processed/          # Salidas limpias para análisis
│   └── warehouse/          # Persistencia (SQLite u otros)
├── docs/                   # Documentos de referencia
├── notebooks/              # Análisis exploratorios y reportes
├── scripts/
│   └── run_etl.py          # Script CLI que ejecuta el pipeline
├── src/etl/                # Código fuente del pipeline (config, loaders, transformers, writers)
├── main.py                 # Punto de entrada principal (llama a run_etl)
├── README.md               # Este archivo
└── requirements.txt        # Dependencias mínimas
```

## Uso

1. **Crear entorno** (recomendado `python -m venv .venv`).
2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Ejecutar el ETL**:
   ```bash
   python main.py
   ```
   Esto toma `data/raw/dataset_sello_origen.csv`, genera un CSV limpio en `data/processed/` y sincroniza la tabla `sellos` en `data/warehouse/sellos.db`.
4. **Explorar resultados**: abrir los cuadernos en `notebooks/` (`analisis_sello_origen`, `resumen_sellos`, `detalle_sello_origen`).

## Dependencias clave
- `pandas`: manipulación del dataset.
- `plotly`: visualizaciones interactivas.
- `sqlite-utils`: utilidades para trabajar con SQLite (opcional pero útil).

## Próximos pasos sugeridos
- Completar la carpeta `docs/` con decisiones de diseño.
- Añadir pruebas unitarias para cada componente en `src/etl/`.
- Automatizar la ejecución con tareas o CI.
