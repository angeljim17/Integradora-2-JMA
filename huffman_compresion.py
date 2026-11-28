"""
===============================================================
 Program : huffman_compresion.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
 Version : 1.0
===============================================================
Description:
    Extiende el algoritmo de Huffman visto en clase (huffman.py)
    para calcular frecuencias, longitud promedio de bits,
    visualizar el arbol, comprimir a archivos .huff y
    descomprimir con diccionario inverso o con el arbol.

Dependencies:
    - huffman.py (clase)
    - bitarray, pickle, networkx, matplotlib
===============================================================
"""

import os
import pickle
import time
from collections import Counter

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from bitarray import bitarray

from huffman import Node, huffmanCodes, tabla_huffman


def calcularFrecuencias(texto):
    """
    Calcula la frecuencia de aparicion de cada caracter del texto.

    Parametro:
        texto: cadena de texto a analizar.
    Retorna:
        simbolos: lista de caracteres unicos.
        frecuencias: lista de frecuencias alineada con simbolos.
        contador: Counter con el conteo completo.
    """
    contador = Counter(texto)
    simbolos = list(contador.keys())
    frecuencias = [contador[c] for c in simbolos]
    return simbolos, frecuencias, contador


def numeroPromedioBits(simbolos, frecuencias, codesDic):
    """
    Calcula el numero promedio de bits por simbolo (longitud L).

    Parametros:
        simbolos: lista de caracteres.
        frecuencias: lista de frecuencias.
        codesDic: diccionario {caracter: codigo_binario_str}.
    Retorna:
        L: longitud promedio en bits/simbolo.
        H: entropia de Shannon en bits/simbolo.
        df: DataFrame de analisis (tabla Huffman).
    """
    df, H, L = tabla_huffman(simbolos, frecuencias, codesDic)
    return L, H, df


def construirArbolHuffman(texto):
    """
    Construye el arbol de Huffman y los codigos a partir de un texto.

    Parametro:
        texto: cadena de entrada.
    Retorna:
        codesDic: diccionario de codigos binarios (str).
        root: raiz del arbol Huffman.
        simbolos: lista de simbolos.
        frecuencias: lista de frecuencias.
    """
    if len(texto) == 0:
        raise ValueError("El texto no puede estar vacio.")

    simbolos, frecuencias, _ = calcularFrecuencias(texto)

    if len(simbolos) == 1:
        unico = simbolos[0]
        root = Node(frecuencias[0], unico)
        codesDic = {unico: "0"}
        return codesDic, root, simbolos, frecuencias

    codesDic, root = huffmanCodes(simbolos, frecuencias)
    return codesDic, root, simbolos, frecuencias


def _agregarNodosGrafo(grafo, nodo, parentId=None, edgeLabel=None, contador=None):
    """
    Recorre el arbol e inserta nodos/aristas en un grafo NetworkX.

    Parametros:
        grafo: grafo dirigido NetworkX.
        nodo: nodo actual del arbol Huffman.
        parentId: identificador del padre.
        edgeLabel: etiqueta de arista ('0' o '1').
        contador: lista mutable [int] para ids unicos.
    Retorna:
        nodeId: identificador del nodo insertado.
    """
    if contador is None:
        contador = [0]

    nodeId = contador[0]
    contador[0] += 1

    if nodo.left is None and nodo.right is None:
        etiqueta = repr(nodo.char) if nodo.char != "" else "?"
        etiqueta = f"{etiqueta}\\n{nodo.data}"
    else:
        etiqueta = f"*\\n{nodo.data}"

    grafo.add_node(nodeId, label=etiqueta)

    if parentId is not None:
        grafo.add_edge(parentId, nodeId, label=edgeLabel)

    if nodo.left is not None:
        _agregarNodosGrafo(grafo, nodo.left, nodeId, "0", contador)
    if nodo.right is not None:
        _agregarNodosGrafo(grafo, nodo.right, nodeId, "1", contador)

    return nodeId


def visualizarArbolHuffman(root, titulo="Arbol de Huffman", archivoSalida=None, mostrar=True):
    """
    Visualiza el arbol de Huffman con NetworkX y Matplotlib.

    Parametros:
        root: raiz del arbol.
        titulo: titulo de la figura.
        archivoSalida: ruta opcional para guardar imagen (png/pdf).
        mostrar: si True, muestra la figura en pantalla.
    Retorna:
        grafo: grafo NetworkX generado.
    """
    grafo = nx.DiGraph()
    _agregarNodosGrafo(grafo, root)

    pos = _layoutJerarquico(grafo)

    etiquetas = nx.get_node_attributes(grafo, "label")
    edgeLabels = nx.get_edge_attributes(grafo, "label")

    fig, ax = plt.subplots(figsize=(14, 10))
    nx.draw(
        grafo,
        pos,
        ax=ax,
        with_labels=True,
        labels=etiquetas,
        node_size=2200,
        node_color="#DCEAF7",
        edge_color="#4A5568",
        font_size=8,
        arrows=True,
        arrowsize=12,
    )
    nx.draw_networkx_edge_labels(grafo, pos, edge_labels=edgeLabels, font_size=9, ax=ax)
    ax.set_title(titulo)
    ax.axis("off")
    fig.tight_layout()

    if archivoSalida is not None:
        fig.savefig(archivoSalida, bbox_inches="tight")

    if mostrar:
        plt.show()
    else:
        plt.close(fig)

    return grafo


def _layoutJerarquico(grafo):
    """
    Calcula posiciones jerarquicas para un arbol dirigido.

    Parametro:
        grafo: DiGraph con un unico nodo raiz (in_degree 0).
    Retorna:
        pos: diccionario {nodo: (x, y)}.
    """
    raices = [n for n in grafo.nodes if grafo.in_degree(n) == 0]
    raiz = raices[0] if len(raices) > 0 else list(grafo.nodes)[0]
    pos = {}
    niveles = {}

    cola = [(raiz, 0)]
    visitados = set()
    while len(cola) > 0:
        nodo, nivel = cola.pop(0)
        if nodo in visitados:
            continue
        visitados.add(nodo)
        if nivel not in niveles:
            niveles[nivel] = []
        niveles[nivel].append(nodo)
        for hijo in grafo.successors(nodo):
            cola.append((hijo, nivel + 1))

    for nivel, nodos in niveles.items():
        ancho = len(nodos)
        for i, nodo in enumerate(nodos):
            x = i - (ancho - 1) / 2.0
            y = -float(nivel)
            pos[nodo] = (x, y)

    return pos


def _construirBitarrayCodes(codesDic):
    """
    Convierte codigos string a bitarray segun la especificacion de la actividad.

    Parametro:
        codesDic: diccionario {caracter: '0101...'}.
    Retorna:
        codes: diccionario {caracter: bitarray}.
    """
    codes = {}
    for c in codesDic:
        codes[c] = bitarray(codesDic[c])
    return codes


def codificarArchivo(rutaEntrada, rutaSalida=None):
    """
    Comprime un archivo de texto a formato .huff.

    Encabezado (pickle): codes_dic, padding, arbol.
    Luego: flujo de bits comprimidos.

    Parametros:
        rutaEntrada: ruta del archivo .txt.
        rutaSalida: ruta del .huff (opcional).
    Retorna:
        rutaSalida: ruta del archivo generado.
        L: bits promedio por simbolo.
        stats: diccionario con metricas basicas.
    """
    with open(rutaEntrada, "r", encoding="utf-8") as f:
        texto = f.read()

    codesDic, root, simbolos, frecuencias = construirArbolHuffman(texto)
    L, H, df = numeroPromedioBits(simbolos, frecuencias, codesDic)
    codes = _construirBitarrayCodes(codesDic)

    bits = bitarray()
    for c in texto:
        bits.extend(codes[c])

    padding = (8 - (len(bits) % 8)) % 8
    if padding > 0:
        bits.extend([0] * padding)

    encabezado = {
        "codes_dic": codesDic,
        "padding": padding,
        "tree": root,
    }

    if rutaSalida is None:
        base, _ = os.path.splitext(rutaEntrada)
        rutaSalida = base + ".huff"

    with open(rutaSalida, "wb") as f:
        pickle.dump(encabezado, f)
        f.write(bits.tobytes())

    tamOriginal = os.path.getsize(rutaEntrada)
    tamComprimido = os.path.getsize(rutaSalida)
    stats = {
        "tamanoOriginal": tamOriginal,
        "tamanoComprimido": tamComprimido,
        "compressionFactor": tamComprimido / tamOriginal if tamOriginal > 0 else 0.0,
        "bitsPromedio": L,
        "entropia": H,
        "numSimbolos": len(simbolos),
        "numCaracteres": len(texto),
    }
    return rutaSalida, L, stats, df


def _leerArchivoHuff(rutaHuff):
    """
    Lee un archivo .huff y recupera encabezado y bits.

    Parametro:
        rutaHuff: ruta del archivo comprimido.
    Retorna:
        codesDic, padding, root, bits.
    """
    with open(rutaHuff, "rb") as f:
        encabezado = pickle.load(f)
        datosBits = f.read()

    codesDic = encabezado["codes_dic"]
    padding = encabezado["padding"]
    root = encabezado["tree"]

    bits = bitarray()
    bits.frombytes(datosBits)
    if padding > 0:
        bits = bits[:-padding]

    return codesDic, padding, root, bits


def decodificarConDiccionario(rutaHuff, rutaSalida=None):
    """
    Decodifica un .huff usando el diccionario inverso de codigos.

    Parametros:
        rutaHuff: archivo comprimido.
        rutaSalida: ruta opcional del .txt recuperado.
    Retorna:
        texto: texto reconstruido.
    """
    codesDic, padding, root, bits = _leerArchivoHuff(rutaHuff)
    inverso = {}
    for c, codigo in codesDic.items():
        inverso[codigo] = c

    textoLista = []
    buffer = ""
    for bit in bits:
        buffer += "1" if bit else "0"
        if buffer in inverso:
            textoLista.append(inverso[buffer])
            buffer = ""

    texto = "".join(textoLista)

    if rutaSalida is not None:
        with open(rutaSalida, "w", encoding="utf-8") as f:
            f.write(texto)

    return texto


def decodificarConArbol(rutaHuff, rutaSalida=None):
    """
    Decodifica un .huff recorriendo el arbol de Huffman bit a bit.

    Parametros:
        rutaHuff: archivo comprimido.
        rutaSalida: ruta opcional del .txt recuperado.
    Retorna:
        texto: texto reconstruido.
    """
    codesDic, padding, root, bits = _leerArchivoHuff(rutaHuff)

    textoLista = []
    nodo = root
    unicoSimbolo = root.left is None and root.right is None

    for bit in bits:
        if unicoSimbolo:
            textoLista.append(root.char)
            continue

        if bit:
            nodo = nodo.right
        else:
            nodo = nodo.left

        if nodo.left is None and nodo.right is None:
            textoLista.append(nodo.char)
            nodo = root

    texto = "".join(textoLista)

    if rutaSalida is not None:
        with open(rutaSalida, "w", encoding="utf-8") as f:
            f.write(texto)

    return texto


def medirTiemposDecodificacion(rutaHuff, repeticiones=200):
    """
    Mide tiempos de ambas versiones del decodificador.

    Parametros:
        rutaHuff: archivo comprimido.
        repeticiones: numero de corridas por metodo.
    Retorna:
        resultados: diccionario con media y desviacion estandar.
    """
    tiemposDict = []
    tiemposArbol = []

    for _ in range(repeticiones):
        t0 = time.perf_counter()
        decodificarConDiccionario(rutaHuff)
        t1 = time.perf_counter()
        tiemposDict.append(t1 - t0)

        t2 = time.perf_counter()
        decodificarConArbol(rutaHuff)
        t3 = time.perf_counter()
        tiemposArbol.append(t3 - t2)

    resultados = {
        "diccionario": {
            "promedio": float(np.mean(tiemposDict)),
            "desviacion": float(np.std(tiemposDict, ddof=1)),
            "repeticiones": repeticiones,
        },
        "arbol": {
            "promedio": float(np.mean(tiemposArbol)),
            "desviacion": float(np.std(tiemposArbol, ddof=1)),
            "repeticiones": repeticiones,
        },
    }
    return resultados


if __name__ == "__main__":
    ejemplo = "este es un texto de prueba para huffman"
    codesDic, root, simbolos, frecuencias = construirArbolHuffman(ejemplo)
    L, H, df = numeroPromedioBits(simbolos, frecuencias, codesDic)
    print(root)
    print(df.to_string(index=False))
    print(f"L = {L:.4f} bits/simbolo | H = {H:.4f}")
