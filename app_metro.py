"""
===============================================================
 Program : app_metro.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
===============================================================
Description:
    Interfaz Streamlit para calcular la ruta de tiempo minimo
    entre estaciones del Metro CDMX, con penalizacion de
    4 minutos por cambio de linea.
===============================================================
Usage:
    streamlit run app_metro.py
===============================================================
"""

from pathlib import Path

import streamlit as st

from metro_rutas import buscarRutaMinima, cargarGrafoMetro, describirRuta

RUTA_CSV = Path(__file__).resolve().parent / "metro_cdmx_aristas.csv"


@st.cache_resource
def cargarDatos():
    """
    Carga y cachea el grafo del metro.

    Retorna:
        grafo, estaciones, lineasPorEstacion, infoLinea
    """
    return cargarGrafoMetro(str(RUTA_CSV))


def main():
    """
    Ejecuta la interfaz de seleccion de origen/destino.

    Retorna:
        None
    """
    st.set_page_config(page_title="Metro CDMX - Ruta minima", layout="centered")
    st.title("Metro CDMX")
    st.caption("Tiempo minimo con +4 min por cambio de linea (Dijkstra)")

    grafo, estaciones, lineasPorEstacion, infoLinea = cargarDatos()

    col1, col2 = st.columns(2)
    with col1:
        origen = st.selectbox("Estacion de origen A", estaciones, index=estaciones.index("Pantitlán") if "Pantitlán" in estaciones else 0)
    with col2:
        destino = st.selectbox("Estacion de destino B", estaciones, index=estaciones.index("Observatorio") if "Observatorio" in estaciones else 1)

    if st.button("Calcular ruta", type="primary"):
        try:
            resultado = buscarRutaMinima(grafo, lineasPorEstacion, origen, destino)
            textos, resumen = describirRuta(resultado, infoLinea)
            st.success(resumen)
            st.subheader("Ruta completa")
            for linea in textos:
                st.write(f"- {linea}")

            with st.expander("Detalle de nodos (estacion, linea)"):
                for nodo in resultado["rutaNodos"]:
                    st.write(f"{nodo[0]} | linea {nodo[1]}")
        except ValueError as error:
            st.error(str(error))


if __name__ == "__main__":
    main()
