"""
===============================================================
 Program : metro_rutas.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
 Version : 1.0
===============================================================
Description:
    Calcula la ruta de tiempo minimo entre estaciones del Metro
    CDMX a partir de metro_cdmx_aristas.csv. Usa Dijkstra sobre
    un grafo donde cada nodo es (estacion, linea). Se agregan
    4 minutos por cada cambio de linea en estaciones de
    transbordo.

Dependencies:
    - pandas, heapq
===============================================================
"""

import heapq
from collections import defaultdict

import pandas as pd

PENALIZACION_CAMBIO_LINEA = 4.0


def cargarGrafoMetro(rutaCsv):
    """
    Construye el grafo del metro a partir del CSV de aristas.

    Parametro:
        rutaCsv: ruta a metro_cdmx_aristas.csv.
    Retorna:
        grafo: dict adyacencia {(nombre, linea): [(vecino, tiempo, tipo)]}.
        estaciones: lista ordenada de nombres de estacion.
        lineasPorEstacion: dict {nombre: set(lineas)}.
        infoLinea: dict {linea: nombre_largo}.
    """
    df = pd.read_csv(rutaCsv)
    # Solo red del Metro CDMX (excluye Suburbano y tren Mexico-Toluca del CSV).
    df = df[df["route_id"].astype(str).str.startswith("CMX020")].copy()

    grafo = defaultdict(list)
    lineasPorEstacion = defaultdict(set)
    infoLinea = {}

    for _, fila in df.iterrows():
        origenNombre = str(fila["from_stop_name"]).strip()
        destinoNombre = str(fila["to_stop_name"]).strip()
        linea = str(fila["route_short_name"]).strip()
        tiempo = float(fila["mean_travel_time_min"])
        nombreLargo = str(fila["route_long_name"]).strip()

        infoLinea[linea] = nombreLargo
        lineasPorEstacion[origenNombre].add(linea)
        lineasPorEstacion[destinoNombre].add(linea)

        u = (origenNombre, linea)
        v = (destinoNombre, linea)
        grafo[u].append((v, tiempo, "viaje"))
        grafo[v].append((u, tiempo, "viaje"))

    for estacion, lineas in lineasPorEstacion.items():
        listaLineas = sorted(lineas)
        for i in range(len(listaLineas)):
            for j in range(i + 1, len(listaLineas)):
                a = (estacion, listaLineas[i])
                b = (estacion, listaLineas[j])
                grafo[a].append((b, PENALIZACION_CAMBIO_LINEA, "cambio"))
                grafo[b].append((a, PENALIZACION_CAMBIO_LINEA, "cambio"))

    estaciones = sorted(lineasPorEstacion.keys())
    return grafo, estaciones, lineasPorEstacion, infoLinea


def dijkstraMetro(grafo, origenNodo, destinoNombre):
    """
    Dijkstra desde un nodo (estacion, linea) hasta cualquier linea
    de la estacion destino.

    Parametros:
        grafo: adyacencia del metro.
        origenNodo: tupla (nombre, linea).
        destinoNombre: nombre de la estacion destino.
    Retorna:
        distancia: tiempo minimo.
        padre: dict de predecesores para reconstruir ruta.
        nodoFinal: nodo destino alcanzado.
    """
    dist = {origenNodo: 0.0}
    padre = {origenNodo: None}
    cola = [(0.0, origenNodo)]
    visitado = set()
    nodoFinal = None

    while len(cola) > 0:
        dActual, u = heapq.heappop(cola)
        if u in visitado:
            continue
        visitado.add(u)

        if u[0] == destinoNombre:
            nodoFinal = u
            break

        for v, peso, _tipo in grafo.get(u, []):
            nuevo = dActual + peso
            if v not in dist or nuevo < dist[v]:
                dist[v] = nuevo
                padre[v] = u
                heapq.heappush(cola, (nuevo, v))

    if nodoFinal is None:
        return None, {}, None

    return dist[nodoFinal], padre, nodoFinal


def buscarRutaMinima(grafo, lineasPorEstacion, origenNombre, destinoNombre):
    """
    Busca el tiempo minimo entre dos estaciones (cualquier linea).

    Prueba Dijkstra desde cada linea disponible en el origen y
    conserva la mejor solucion.

    Parametros:
        grafo: adyacencia.
        lineasPorEstacion: lineas por estacion.
        origenNombre: estacion A.
        destinoNombre: estacion B.
    Retorna:
        resultado: dict con tiempo, nodos de la ruta y aristas tipadas.
    """
    if origenNombre not in lineasPorEstacion:
        raise ValueError(f"Estacion de origen desconocida: {origenNombre}")
    if destinoNombre not in lineasPorEstacion:
        raise ValueError(f"Estacion de destino desconocida: {destinoNombre}")

    if origenNombre == destinoNombre:
        linea = sorted(lineasPorEstacion[origenNombre])[0]
        nodo = (origenNombre, linea)
        return {
            "tiempoTotal": 0.0,
            "rutaNodos": [nodo],
            "pasos": [],
            "cambiosLinea": 0,
        }

    mejorTiempo = None
    mejorPadre = None
    mejorFinal = None

    for lineaOrigen in sorted(lineasPorEstacion[origenNombre]):
        origenNodo = (origenNombre, lineaOrigen)
        tiempo, padre, nodoFinal = dijkstraMetro(grafo, origenNodo, destinoNombre)
        if tiempo is None:
            continue
        if mejorTiempo is None or tiempo < mejorTiempo:
            mejorTiempo = tiempo
            mejorPadre = padre
            mejorFinal = nodoFinal

    if mejorTiempo is None:
        raise ValueError("No existe ruta entre las estaciones indicadas.")

    rutaNodos = []
    actual = mejorFinal
    while actual is not None:
        rutaNodos.append(actual)
        actual = mejorPadre[actual]
    rutaNodos.reverse()

    pasos = []
    cambios = 0
    for i in range(len(rutaNodos) - 1):
        u = rutaNodos[i]
        v = rutaNodos[i + 1]
        tipo = "cambio" if u[0] == v[0] and u[1] != v[1] else "viaje"
        peso = PENALIZACION_CAMBIO_LINEA if tipo == "cambio" else _buscarPeso(grafo, u, v)
        if tipo == "cambio":
            cambios += 1
        pasos.append({"desde": u, "hasta": v, "tipo": tipo, "tiempo": peso})

    return {
        "tiempoTotal": mejorTiempo,
        "rutaNodos": rutaNodos,
        "pasos": pasos,
        "cambiosLinea": cambios,
    }


def _buscarPeso(grafo, u, v):
    """
    Obtiene el peso de la arista entre u y v.

    Parametros:
        grafo: adyacencia.
        u, v: nodos (estacion, linea).
    Retorna:
        peso: tiempo de la arista.
    """
    for vecino, peso, _tipo in grafo.get(u, []):
        if vecino == v:
            return peso
    return 0.0


def describirRuta(resultado, infoLinea):
    """
    Genera una descripcion textual de la ruta con cambios de linea.

    Parametros:
        resultado: salida de buscarRutaMinima.
        infoLinea: diccionario linea -> nombre largo.
    Retorna:
        lineasTexto: lista de cadenas descriptivas.
        resumen: texto resumen.
    """
    nodos = resultado["rutaNodos"]
    pasos = resultado["pasos"]
    lineasTexto = []

    if len(nodos) == 1:
        lineasTexto.append(f"Ya te encuentras en {nodos[0][0]}.")
        return lineasTexto, "Sin desplazamiento."

    lineaActual = nodos[0][1]
    segmento = [nodos[0][0]]
    direccion = _inferirDireccion(nodos, 0, infoLinea)

    for paso in pasos:
        if paso["tipo"] == "viaje":
            if paso["hasta"][0] not in segmento:
                segmento.append(paso["hasta"][0])
        else:
            destinoSeg = segmento[-1]
            nombreLargo = infoLinea.get(lineaActual, f"linea {lineaActual}")
            lineasTexto.append(
                f"Toma la linea {lineaActual} ({nombreLargo}) "
                f"en direccion {direccion}: {' -> '.join(segmento)}."
            )
            nuevaLinea = paso["hasta"][1]
            nuevoNombre = infoLinea.get(nuevaLinea, f"linea {nuevaLinea}")
            lineasTexto.append(
                f"Baja de la linea {lineaActual} en {destinoSeg} y continua "
                f"por la linea {nuevaLinea} ({nuevoNombre}). "
                f"Transbordo: +{PENALIZACION_CAMBIO_LINEA:.0f} min."
            )
            lineaActual = nuevaLinea
            segmento = [destinoSeg]
            idx = nodos.index(paso["hasta"])
            direccion = _inferirDireccion(nodos, idx, infoLinea)

    if len(segmento) > 1 or (len(segmento) == 1 and len(lineasTexto) == 0):
        if len(segmento) == 1 and len(pasos) > 0:
            ultimo = nodos[-1][0]
            if ultimo not in segmento:
                segmento.append(ultimo)
        nombreLargo = infoLinea.get(lineaActual, f"linea {lineaActual}")
        lineasTexto.append(
            f"Toma la linea {lineaActual} ({nombreLargo}) "
            f"en direccion {direccion}: {' -> '.join(segmento)}."
        )

    resumen = (
        f"Tiempo minimo: {resultado['tiempoTotal']:.2f} min | "
        f"Cambios de linea: {resultado['cambiosLinea']}"
    )
    return lineasTexto, resumen


def _inferirDireccion(nodos, indiceInicio, infoLinea):
    """
    Infiere una direccion legible a partir del siguiente tramo.

    Parametros:
        nodos: lista de nodos de la ruta.
        indiceInicio: indice desde el cual mirar adelante.
        infoLinea: nombres largos de linea (extremos separados por ' - ').
    Retorna:
        direccion: cadena con terminal probable o 'continuar'.
    """
    if indiceInicio >= len(nodos) - 1:
        return "continuar"

    linea = nodos[indiceInicio][1]
    nombreLargo = infoLinea.get(linea, "")
    terminales = [t.strip() for t in nombreLargo.split(" - ")] if " - " in nombreLargo else []

    siguienteEstacion = None
    for i in range(indiceInicio + 1, len(nodos)):
        if nodos[i][1] != linea:
            break
        if nodos[i][0] != nodos[indiceInicio][0]:
            siguienteEstacion = nodos[i][0]
            break

    if siguienteEstacion is not None and len(terminales) == 2:
        return f"{siguienteEstacion} (hacia {terminales[0]} / {terminales[1]})"
    if siguienteEstacion is not None:
        return siguienteEstacion
    return "continuar"


def listarEstaciones(estaciones):
    """
    Devuelve la lista de estaciones disponibles.

    Parametro:
        estaciones: lista ordenada.
    Retorna:
        estaciones: la misma lista.
    """
    return estaciones


if __name__ == "__main__":
    rutaCsv = "metro_cdmx_aristas.csv"
    grafo, estaciones, lineasPorEstacion, infoLinea = cargarGrafoMetro(rutaCsv)
    origen = "Pantitlán"
    destino = "Observatorio"
    resultado = buscarRutaMinima(grafo, lineasPorEstacion, origen, destino)
    textos, resumen = describirRuta(resultado, infoLinea)
    print(f"{origen} -> {destino}")
    print(resumen)
    for linea in textos:
        print("-", linea)
