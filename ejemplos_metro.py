"""
===============================================================
 Program : ejemplos_metro.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
===============================================================
Description:
    Tres ejemplos de ejecucion del calculo de rutas del metro.
===============================================================
"""

from pathlib import Path

from metro_rutas import buscarRutaMinima, cargarGrafoMetro, describirRuta

RUTA_CSV = Path(__file__).resolve().parent / "metro_cdmx_aristas.csv"

EJEMPLOS = [
    ("Pantitlán", "Observatorio"),
    ("Universidad", "La Raza"),
    ("Tacubaya", "Pantitlán"),
]


def main():
    """
    Imprime tres ejemplos de rutas minimas.

    Retorna:
        None
    """
    grafo, estaciones, lineasPorEstacion, infoLinea = cargarGrafoMetro(str(RUTA_CSV))

    for i, (origen, destino) in enumerate(EJEMPLOS, 1):
        print("=" * 70)
        print(f"Ejemplo {i}: {origen} -> {destino}")
        resultado = buscarRutaMinima(grafo, lineasPorEstacion, origen, destino)
        textos, resumen = describirRuta(resultado, infoLinea)
        print(resumen)
        for linea in textos:
            print(" -", linea)
        print()


if __name__ == "__main__":
    main()
