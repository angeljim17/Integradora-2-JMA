# Reflexión - Actividad Integradora 2

**Autores:** Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
**Fecha:** 2026-11-23  
**Unidad:** Algoritmos y estructuras de datos / sistemas computacionales

## 1\. Contexto de la evidencia

Esta actividad integra dos situaciones problema:

1. Compresión y descompresión de texto con el algoritmo de Huffman.
2. Búsqueda de rutas de tiempo mínimo en la red del Metro CDMX.

Ambas demuestran modelado de sistemas (componentes + interacciones), aplicación de estándares de codificación y construcción/optimización de algoritmos.

\---

## 2\. Problema 1 - Huffman

### 2.1 Modelo conceptual

Componentes principales:

* **Fuente de texto:** secuencia de símbolos (caracteres) con frecuencias empíricas.
* **Contador de frecuencias:** estima la probabilidad de cada símbolo.
* **Cola de prioridad (min-heap):** selecciona iterativamente los dos nodos de menor frecuencia.
* **Arbol de Huffman:** estructura binaria de prefijos donde hojas = símbolos.
* **Diccionario de códigos:** asigna a cada carácter una cadena de bits.
* **Codificador / decodificador:** transforma texto <-> flujo binario.
* **Encabezado `.huff`:** conserva `codes\_dic`, `padding` y el arbol para reconstruir el mensaje.

Relación con el entorno: el alfabeto y las frecuencias dependen del idioma y del documento. Por ello se midieron textos en español, francés e ingles.

### 2.2 Algoritmos aplicados y complejidad

|Algoritmo / proceso|Que hace|Complejidad típica|
|-|-|-|
|Conteo de frecuencias|Un barrido del texto|O(n) en longitud n|
|Construcción del arbol (heap)|Fusiona nodos hasta obtener la raíz|O(k log k) con k símbolos distintos|
|Generación de códigos (preorden)|Recorre el arbol|O(k)|
|Codificación|Sustituye cada carácter por su bitarray|O(n) amortizado|
|Decodificación por diccionario inverso|Acumula bits hasta matchear un código|O(N) en bits totales (con búsqueda por prefijo)|
|Decodificación por arbol|Camina 0/1 hasta hoja|O(N) en bits, con menor overhead de estructuras|
|Serialización pickle + bits|Persiste encabezado y payload|O(tamaño del archivo)|

Huffman es optimo entre los códigos prefijo para una distribución conocida de símbolos independientes. La longitud promedio L cumple H <= L < H + 1, donde H es la entropía de Shannon.

### 2.3 Resultados observados

Sobre 10 archivos por idioma:

* Compression factor promedio \~0.60 (español/francés) y \~0.62 (ingles).
* Bits promedio por símbolo \~4.15 a 4.31 (frente a 8 bits UTF-8/ASCII extendido por byte).
* En tiempos de decode (200 repeticiones), el recorrido por arbol fue ligeramente mas rápido que el diccionario inverso en las pruebas locales.

Interpretación: idiomas con distribuciones de caracteres mas sesgadas comprimen mejor. El overhead del encabezado (arbol + diccionario) es relevante en archivos muy pequeños; por eso se usaron textos suficientemente largos.

## 3\. Problema 2 - Metro CDMX

### 3.1 Modelo conceptual

* **Nodo:** par (estacion, linea). Así se distingue estar en Tacubaya-L1 vs Tacubaya-L9.
* **Arista de viaje:** conexión contigua del CSV con `mean\_travel\_time\_min`.
* **Arista de transbordo:** misma estación, distinta línea, costo fijo de **4 minutos**.
* **Objetivo:** minimizar tiempo total origen -> destino.

Este modelado captura la dependencia entre topología, tiempos de viaje y penalización operativa por cambio de línea.

### 3.2 Algoritmo y complejidad

Se uso **Dijkstra** con cola de prioridad (min-heap):

* Complejidad: O((V + E) log V) con heap binario.
* V = estaciones x líneas (instancias), E = tramos + transbordos.
* Es adecuado porque todos los pesos son no negativos.

Alternativas:

* Bellman-Ford: O(V E), innecesario aquí (no hay pesos negativos).
* BFS: solo correcto si todos los pesos fueran iguales.
* A\*: posible optimización con heurística geográfica; no se uso porque no formaba parte del material base requerido.

### 3.3 Descripción de ruta

Además del tiempo mínimo, el sistema explica la trayectoria en lenguaje natural: tramos por línea y avisos del tipo *“Baja de la línea X y continua por la línea Y”*, alineado con la especificación de la evidencia.

### 3.4 Ejemplos

1. Pantitlán -> Observatorio: línea 9 + transbordo en Tacubaya a línea 1 (\~28.6 min).
2. Universidad -> La Raza: solo línea 3 (\~32.2 min).
3. Tacubaya -> Pantitlán: solo línea 9 (\~21.8 min).

\---

## 4\. Optimización (STC0102)

Decisiones que mejoran eficiencia/robustez:

* Reutilizar el heap de clase para construir Huffman (optimo y ya validado).
* Guardar arbol y diccionario en el `.huff` para no recalcular en decode.
* Comparar empíricamente dos decoders (diccionario vs arbol).
* Modelar transbordos como aristas explicitas (evita heurísticas ad hoc).
* Filtrar del CSV rutas ajenas al Metro (Suburbano / Toluca) que compartían `route\_short\_name`.

\---

## 5\. Conclusion

La evidencia muestra que:

1. Un sistema de compresión se explica por la interacción frecuencia -> arbol -> código -> bits.
2. Un sistema de movilidad se explica por la interacción estaciones/líneas/tiempos/transbordos.
3. Los algoritmos (Huffman + Dijkstra) son correctos, medibles y coherentes con estándares de ingeniería de software aplicados al código entregado.

\---

