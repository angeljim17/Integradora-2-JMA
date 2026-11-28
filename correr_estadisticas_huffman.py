"""
===============================================================
 Program : correr_estadisticas_huffman.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
===============================================================
Description:
    Comprime los textos de muestra, genera tablas de estadisticas
    por archivo y por idioma, mide tiempos de decodificacion y
    exporta una visualizacion PDF del arbol de Huffman.
===============================================================
"""

import os
from pathlib import Path

import pandas as pd

from huffman_compresion import (
    codificarArchivo,
    construirArbolHuffman,
    decodificarConArbol,
    decodificarConDiccionario,
    medirTiemposDecodificacion,
    visualizarArbolHuffman,
)

BASE = Path(__file__).resolve().parent
TEXTOS = BASE / "textos"
COMPRIMIDOS = BASE / "comprimidos"
SALIDAS = BASE / "salidas"
IDIOMAS = {"es": "espanol", "fr": "frances", "en": "ingles"}


def procesarTodosLosArchivos():
    """
    Comprime los 30 archivos y construye la tabla por archivo.

    Retorna:
        dfArchivos: DataFrame con metricas por archivo.
    """
    COMPRIMIDOS.mkdir(exist_ok=True)
    SALIDAS.mkdir(exist_ok=True)
    filas = []

    for codigo, nombreIdioma in IDIOMAS.items():
        carpeta = TEXTOS / codigo
        for rutaTxt in sorted(carpeta.glob("*.txt")):
            rutaHuff = COMPRIMIDOS / (rutaTxt.stem + ".huff")
            _, L, stats, _ = codificarArchivo(str(rutaTxt), str(rutaHuff))

            textoOriginal = rutaTxt.read_text(encoding="utf-8")
            textoDict = decodificarConDiccionario(str(rutaHuff))
            textoArbol = decodificarConArbol(str(rutaHuff))
            if textoDict != textoOriginal or textoArbol != textoOriginal:
                raise RuntimeError(f"Fallo de round-trip en {rutaTxt.name}")

            filas.append({
                "Nombre del archivo": rutaTxt.name,
                "Idioma": nombreIdioma,
                "Tamano original (bytes)": stats["tamanoOriginal"],
                "Tamano comprimido (bytes)": stats["tamanoComprimido"],
                "Compression factor": stats["compressionFactor"],
                "Numero promedio de bits por simbolo": stats["bitsPromedio"],
            })
            print(f"OK {rutaTxt.name} CF={stats['compressionFactor']:.4f} L={L:.4f}")

    dfArchivos = pd.DataFrame(filas)
    return dfArchivos


def tablaPorIdioma(dfArchivos):
    """
    Agrega promedio de compression factor y bits por idioma.

    Parametro:
        dfArchivos: tabla por archivo.
    Retorna:
        dfIdioma: tabla agregada.
    """
    dfIdioma = (
        dfArchivos.groupby("Idioma", as_index=False)
        .agg({
            "Compression factor": "mean",
            "Numero promedio de bits por simbolo": "mean",
        })
        .rename(columns={
            "Compression factor": "Promedio compression factor",
            "Numero promedio de bits por simbolo": "Promedio bits por simbolo",
        })
    )
    return dfIdioma


def medirTiemposEjemplo(repeticiones=200):
    """
    Mide tiempos de decode para un archivo por idioma.

    Parametro:
        repeticiones: numero de corridas.
    Retorna:
        dfTiempos: DataFrame con promedios y desviaciones.
    """
    filas = []
    ejemplos = {
        "espanol": COMPRIMIDOS / "es_01.huff",
        "frances": COMPRIMIDOS / "fr_01.huff",
        "ingles": COMPRIMIDOS / "en_01.huff",
    }
    for idioma, ruta in ejemplos.items():
        res = medirTiemposDecodificacion(str(ruta), repeticiones=repeticiones)
        filas.append({
            "Idioma": idioma,
            "Archivo": ruta.name,
            "Dict promedio (s)": res["diccionario"]["promedio"],
            "Dict desviacion (s)": res["diccionario"]["desviacion"],
            "Arbol promedio (s)": res["arbol"]["promedio"],
            "Arbol desviacion (s)": res["arbol"]["desviacion"],
            "Repeticiones": repeticiones,
        })
        print(f"Tiempos {idioma}: dict={res['diccionario']['promedio']:.6f}s arbol={res['arbol']['promedio']:.6f}s")
    return pd.DataFrame(filas)


def exportarVisualizacionPdf():
    """
    Genera un PDF de ejemplo del arbol de Huffman.

    Retorna:
        rutaPdf: ruta del archivo generado.
    """
    texto = (TEXTOS / "es" / "es_01.txt").read_text(encoding="utf-8")[:400]
    codesDic, root, simbolos, frecuencias = construirArbolHuffman(texto)
    rutaPdf = SALIDAS / "arbol_huffman_ejemplo.pdf"
    visualizarArbolHuffman(
        root,
        titulo="Arbol de Huffman (ejemplo espanol)",
        archivoSalida=str(rutaPdf),
        mostrar=False,
    )
    print("PDF:", rutaPdf)
    return rutaPdf


def main():
    """
    Ejecuta el pipeline completo de estadisticas del Problema 1.

    Retorna:
        None
    """
    from generar_textos import generarArchivos

    generarArchivos()
    dfArchivos = procesarTodosLosArchivos()
    dfIdioma = tablaPorIdioma(dfArchivos)
    dfTiempos = medirTiemposEjemplo(repeticiones=200)
    exportarVisualizacionPdf()

    dfArchivos.to_csv(SALIDAS / "tabla_por_archivo.csv", index=False)
    dfIdioma.to_csv(SALIDAS / "tabla_por_idioma.csv", index=False)
    dfTiempos.to_csv(SALIDAS / "tiempos_decodificacion.csv", index=False)

    print("\n=== Tabla por archivo ===")
    print(dfArchivos.to_string(index=False))
    print("\n=== Tabla por idioma ===")
    print(dfIdioma.to_string(index=False))
    print("\n=== Tiempos de decodificacion ===")
    print(dfTiempos.to_string(index=False))


if __name__ == "__main__":
    main()
