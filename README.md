# Actividad Integradora 2 - JMA

Fecha limite Canvas: **vie 27 nov 2026 23:59**

## Estructura

| Archivo / carpeta | Descripcion |
|---|---|
| `huffman.py` | Codigo base de clase (no reemplazar) |
| `huffman_compresion.py` | Frecuencias, L, visualizacion, encode/decode |
| `correr_estadisticas_huffman.py` | Pipeline de tablas y tiempos |
| `problema1_huffman.ipynb` | Notebook Problema 1 |
| `textos/{es,fr,en}` | 10 documentos por idioma |
| `comprimidos/` | Archivos `.huff` generados |
| `salidas/` | CSV + PDF del arbol |
| `metro_cdmx_aristas.csv` | Datos de conexiones |
| `metro_rutas.py` | Grafo + Dijkstra + descripcion de ruta |
| `app_metro.py` | Interfaz Streamlit |
| `problema2_metro.ipynb` | Notebook Problema 2 |
| `ejemplos_metro.py` | Tres ejemplos de ejecucion |
| `REFLEXION.md` | Documento de reflexion (15%) |
| `Estandar Programacion-2.pdf` | Estandar de codificacion (5%) |

## Instalacion

```bash
py -3 -m pip install -r requirements.txt
```

## Problema 1

```bash
py -3 correr_estadisticas_huffman.py
```

O abrir `problema1_huffman.ipynb`.

Entregables clave en `salidas/`:

- `tabla_por_archivo.csv`
- `tabla_por_idioma.csv`
- `tiempos_decodificacion.csv`
- `arbol_huffman_ejemplo.pdf`

## Problema 2

Interfaz:

```bash
py -3 -m streamlit run app_metro.py
```

Ejemplos por consola:

```bash
py -3 ejemplos_metro.py
```

## Notas para entrega en Canvas

1. Sustituyan en los encabezados de codigo los nombres y matriculas reales del equipo.
2. Exporten `REFLEXION.md` a PDF si el profesor lo pide como documento.
3. Adjunten capturas de la demo Streamlit / notebook del metro.
4. Incluyan el PDF del arbol Huffman (`salidas/arbol_huffman_ejemplo.pdf`).
