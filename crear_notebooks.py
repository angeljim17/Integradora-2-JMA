"""
===============================================================
 Program : crear_notebooks.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
===============================================================
Description:
    Genera los notebooks Jupyter del Problema 1 y Problema 2.
===============================================================
"""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def celdaMarkdown(texto):
    """Crea una celda markdown."""
    return {"cell_type": "markdown", "metadata": {}, "source": texto.splitlines(keepends=True)}


def celdaCodigo(texto):
    """Crea una celda de codigo."""
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": texto.splitlines(keepends=True),
    }


def guardarNotebook(ruta, celdas):
    """Guarda un notebook .ipynb."""
    nb = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "pygments_lexer": "ipython3"},
        },
        "cells": celdas,
    }
    ruta.write_text(json.dumps(nb, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Creado:", ruta)


def notebookProblema1():
    """Construye el notebook del problema Huffman."""
    celdas = [
        celdaMarkdown(
            "# Problema 1 - Compresion Huffman\n\n"
            "Implementacion basada en `huffman.py` de clase, extendida en "
            "`huffman_compresion.py`.\n"
        ),
        celdaCodigo(
            "from pathlib import Path\n"
            "import pandas as pd\n"
            "from huffman_compresion import (\n"
            "    calcularFrecuencias, construirArbolHuffman, numeroPromedioBits,\n"
            "    visualizarArbolHuffman, codificarArchivo,\n"
            "    decodificarConDiccionario, decodificarConArbol,\n"
            "    medirTiemposDecodificacion,\n"
            ")\n"
            "from generar_textos import generarArchivos\n"
            "from correr_estadisticas_huffman import (\n"
            "    procesarTodosLosArchivos, tablaPorIdioma, medirTiemposEjemplo,\n"
            "    exportarVisualizacionPdf, SALIDAS,\n"
            ")\n"
            "generarArchivos()\n"
        ),
        celdaMarkdown("## Ejemplo: frecuencias, arbol y bits promedio"),
        celdaCodigo(
            "texto = Path('textos/es/es_01.txt').read_text(encoding='utf-8')[:500]\n"
            "simbolos, frecuencias, contador = calcularFrecuencias(texto)\n"
            "codesDic, root, simbolos, frecuencias = construirArbolHuffman(texto)\n"
            "L, H, df = numeroPromedioBits(simbolos, frecuencias, codesDic)\n"
            "print(root)\n"
            "display(df.head(15))\n"
            "print(f'L={L:.4f} bits/simbolo | H={H:.4f}')\n"
            "visualizarArbolHuffman(root, titulo='Arbol Huffman (muestra)', mostrar=True)\n"
        ),
        celdaMarkdown("## Codificacion / decodificacion round-trip"),
        celdaCodigo(
            "rutaHuff, L, stats, _ = codificarArchivo('textos/es/es_01.txt', 'comprimidos/demo_es_01.huff')\n"
            "t1 = decodificarConDiccionario(rutaHuff)\n"
            "t2 = decodificarConArbol(rutaHuff)\n"
            "original = Path('textos/es/es_01.txt').read_text(encoding='utf-8')\n"
            "print(stats)\n"
            "print('OK diccionario:', t1 == original)\n"
            "print('OK arbol:', t2 == original)\n"
        ),
        celdaMarkdown("## Tablas de estadisticas"),
        celdaCodigo(
            "dfArchivos = procesarTodosLosArchivos()\n"
            "dfIdioma = tablaPorIdioma(dfArchivos)\n"
            "dfTiempos = medirTiemposEjemplo(repeticiones=200)\n"
            "exportarVisualizacionPdf()\n"
            "display(dfArchivos)\n"
            "display(dfIdioma)\n"
            "display(dfTiempos)\n"
            "dfArchivos.to_csv(SALIDAS / 'tabla_por_archivo.csv', index=False)\n"
            "dfIdioma.to_csv(SALIDAS / 'tabla_por_idioma.csv', index=False)\n"
            "dfTiempos.to_csv(SALIDAS / 'tiempos_decodificacion.csv', index=False)\n"
        ),
    ]
    guardarNotebook(BASE / "problema1_huffman.ipynb", celdas)


def notebookProblema2():
    """Construye el notebook del problema Metro."""
    celdas = [
        celdaMarkdown(
            "# Problema 2 - Rutas Metro CDMX\n\n"
            "Dijkstra con +4 minutos por cambio de linea. "
            "Interfaz alternativa: `streamlit run app_metro.py`.\n"
        ),
        celdaCodigo(
            "from metro_rutas import cargarGrafoMetro, buscarRutaMinima, describirRuta\n"
            "grafo, estaciones, lineasPorEstacion, infoLinea = cargarGrafoMetro('metro_cdmx_aristas.csv')\n"
            "print('Estaciones:', len(estaciones))\n"
            "print('Lineas:', sorted(infoLinea.keys()))\n"
        ),
        celdaMarkdown("## Ejemplo 1: Pantitlan -> Observatorio"),
        celdaCodigo(
            "r = buscarRutaMinima(grafo, lineasPorEstacion, 'Pantitlán', 'Observatorio')\n"
            "textos, resumen = describirRuta(r, infoLinea)\n"
            "print(resumen)\n"
            "for t in textos:\n"
            "    print('-', t)\n"
        ),
        celdaMarkdown("## Ejemplo 2: Universidad -> La Raza"),
        celdaCodigo(
            "r = buscarRutaMinima(grafo, lineasPorEstacion, 'Universidad', 'La Raza')\n"
            "textos, resumen = describirRuta(r, infoLinea)\n"
            "print(resumen)\n"
            "for t in textos:\n"
            "    print('-', t)\n"
        ),
        celdaMarkdown("## Ejemplo 3: Tacubaya -> Pantitlan"),
        celdaCodigo(
            "r = buscarRutaMinima(grafo, lineasPorEstacion, 'Tacubaya', 'Pantitlán')\n"
            "textos, resumen = describirRuta(r, infoLinea)\n"
            "print(resumen)\n"
            "for t in textos:\n"
            "    print('-', t)\n"
        ),
        celdaMarkdown("## Consulta interactiva simple"),
        celdaCodigo(
            "origen = 'Hidalgo'\n"
            "destino = 'Chabacano'\n"
            "r = buscarRutaMinima(grafo, lineasPorEstacion, origen, destino)\n"
            "textos, resumen = describirRuta(r, infoLinea)\n"
            "print(f'{origen} -> {destino}')\n"
            "print(resumen)\n"
            "for t in textos:\n"
            "    print('-', t)\n"
        ),
    ]
    guardarNotebook(BASE / "problema2_metro.ipynb", celdas)


if __name__ == "__main__":
    notebookProblema1()
    notebookProblema2()
