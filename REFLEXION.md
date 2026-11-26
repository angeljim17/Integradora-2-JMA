# Reflexion - Actividad Integradora 2

**Autores:** Equipo JMA  
**Fecha:** 2026-11-23  
**Unidad:** Algoritmos y estructuras de datos / sistemas computacionales

## 1. Contexto de la evidencia

Esta actividad integra dos situaciones problema:

1. Compresion y descompresion de texto con el algoritmo de Huffman.
2. Busqueda de rutas de tiempo minimo en la red del Metro CDMX.

Ambas demuestran modelado de sistemas (componentes + interacciones), aplicacion de estandares de codificacion y construccion/optimizacion de algoritmos.

---

## 2. Problema 1 - Huffman

### 2.1 Modelo conceptual

Componentes principales:

- **Fuente de texto:** secuencia de simbolos (caracteres) con frecuencias empiricas.
- **Contador de frecuencias:** estima la probabilidad de cada simbolo.
- **Cola de prioridad (min-heap):** selecciona iterativamente los dos nodos de menor frecuencia.
- **Arbol de Huffman:** estructura binaria de prefijos donde hojas = simbolos.
- **Diccionario de codigos:** asigna a cada caracter una cadena de bits.
- **Codificador / decodificador:** transforma texto <-> flujo binario.
- **Encabezado `.huff`:** conserva `codes_dic`, `padding` y el arbol para reconstruir el mensaje.

Relacion con el entorno: el alfabeto y las frecuencias dependen del idioma y del documento. Por ello se midieron textos en espanol, frances e ingles.

### 2.2 Algoritmos aplicados y complejidad

| Algoritmo / proceso | Que hace | Complejidad tipica |
|---|---|---|
| Conteo de frecuencias | Un barrido del texto | O(n) en longitud n |
| Construccion del arbol (heap) | Fusiona nodos hasta obtener la raiz | O(k log k) con k simbolos distintos |
| Generacion de codigos (preorden) | Recorre el arbol | O(k) |
| Codificacion | Sustituye cada caracter por su bitarray | O(n) amortizado |
| Decodificacion por diccionario inverso | Acumula bits hasta matchear un codigo | O(N) en bits totales (con busqueda por prefijo) |
| Decodificacion por arbol | Camina 0/1 hasta hoja | O(N) en bits, con menor overhead de estructuras |
| Serializacion pickle + bits | Persiste encabezado y payload | O(tamano del archivo) |

Huffman es optimo entre los codigos prefijo para una distribucion conocida de simbolos independientes. La longitud promedio L cumple H <= L < H + 1, donde H es la entropia de Shannon.

### 2.3 Resultados observados

Sobre 10 archivos por idioma:

- Compression factor promedio ~0.60 (espanol/frances) y ~0.62 (ingles).
- Bits promedio por simbolo ~4.15 a 4.31 (frente a 8 bits UTF-8/ASCII extendido por byte).
- En tiempos de decode (200 repeticiones), el recorrido por arbol fue ligeramente mas rapido que el diccionario inverso en las pruebas locales.

Interpretacion: idiomas con distribuciones de caracteres mas sesgadas comprimen mejor. El overhead del encabezado (arbol + diccionario) es relevante en archivos muy pequenos; por eso se usaron textos suficientemente largos.

### 2.4 Estandares aplicados (SICT0401)

Se siguio el *Estandar de Codificacion* del Tecnologico de Monterrey:

- Identificadores en camelCase / PascalCase sin acentos.
- Encabezado de archivo con autor, fecha y descripcion.
- Comentarios de valor en funciones (proposito, parametros, retorno).
- Una responsabilidad por funcion.
- Separacion entre el codigo de clase (`huffman.py`) y las extensiones pedidas (`huffman_compresion.py`).

---

## 3. Problema 2 - Metro CDMX

### 3.1 Modelo conceptual

- **Nodo:** par (estacion, linea). Asi se distingue estar en Tacubaya-L1 vs Tacubaya-L9.
- **Arista de viaje:** conexion contigua del CSV con `mean_travel_time_min`.
- **Arista de transbordo:** misma estacion, distinta linea, costo fijo de **4 minutos**.
- **Objetivo:** minimizar tiempo total origen -> destino.

Este modelado captura la dependencia entre topologia, tiempos de viaje y penalizacion operativa por cambio de linea.

### 3.2 Algoritmo y complejidad

Se uso **Dijkstra** con cola de prioridad (min-heap):

- Complejidad: O((V + E) log V) con heap binario.
- V = estaciones x lineas (instancias), E = tramos + transbordos.
- Es adecuado porque todos los pesos son no negativos.

Alternativas:

- Bellman-Ford: O(V E), innecesario aqui (no hay pesos negativos).
- BFS: solo correcto si todos los pesos fueran iguales.
- A*: posible optimizacion con heuristica geografica; no se uso porque no formaba parte del material base requerido.

### 3.3 Descripcion de ruta

Ademas del tiempo minimo, el sistema explica la trayectoria en lenguaje natural: tramos por linea y avisos del tipo *“Baja de la linea X y continua por la linea Y”*, alineado con la especificacion de la evidencia.

### 3.4 Ejemplos

1. Pantitlan -> Observatorio: linea 9 + transbordo en Tacubaya a linea 1 (~28.6 min).
2. Universidad -> La Raza: solo linea 3 (~32.2 min).
3. Tacubaya -> Pantitlan: solo linea 9 (~21.8 min).

---

## 4. Optimizacion (STC0102)

Decisiones que mejoran eficiencia/robustez:

- Reutilizar el heap de clase para construir Huffman (optimo y ya validado).
- Guardar arbol y diccionario en el `.huff` para no recalcular en decode.
- Comparar empiricamente dos decoders (diccionario vs arbol).
- Modelar transbordos como aristas explicitas (evita heuristicas ad hoc).
- Filtrar del CSV rutas ajenas al Metro (Suburbano / Toluca) que compartian `route_short_name`.

---

## 5. Conclusion

La evidencia muestra que:

1. Un sistema de compresion se explica por la interaccion frecuencia -> arbol -> codigo -> bits.
2. Un sistema de movilidad se explica por la interaccion estaciones/lineas/tiempos/transbordos.
3. Los algoritmos (Huffman + Dijkstra) son correctos, medibles y coherentes con estandares de ingenieria de software aplicados al codigo entregado.

---

## 6. Entregables asociados

- `huffman.py`, `huffman_compresion.py`, `problema1_huffman.ipynb`
- `salidas/tabla_por_archivo.csv`, `salidas/tabla_por_idioma.csv`, `salidas/tiempos_decodificacion.csv`
- `salidas/arbol_huffman_ejemplo.pdf`
- `metro_rutas.py`, `app_metro.py`, `problema2_metro.ipynb`, `ejemplos_metro.py`
- Este documento de reflexion
