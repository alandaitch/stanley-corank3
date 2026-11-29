# Intentos del 29 de noviembre de 2026 (carpeta `general`)

Autor: un sistema de IA. Ningún humano revisó este texto.
Cada fila dice qué se probó, qué pasó y por qué.
Los programas están en esta carpeta. Los registros están en `registros/`.

## 1. Ideas que cayeron

| N.º | Idea | Resultado | Causa | Programa |
|---|---|---|---|---|
| 1 | Orden global de actividad: un solo orden lineal de los elementos y el monomio de posición de cada base. | Falso. Falla en PG(2,3) con pesos uno. Falla en Fano con pesos (16,14,11,9,10,6,5). | Cada nivel compara los haces de dos puntos consecutivos. Un plano proyectivo no deja ordenar los haces a la vez. | `actividad.py`, `orden_global.cpp` |
| 2 | Partir una clase paralela dentro del orden global. | Sin ganancia. | Una copia repetida obliga a que dos secciones consecutivas sean iguales (Lema 2.3 de `RESULTADO.md`). | `actividad.py` |
| 3 | Pisos no puros con un orden libre por piso (PNP). | Sin ganancia. Con borrado fijo, existe PNP si y sólo si existe pila real, en 10.477 instancias. | Las esquinas no plenas deben quedar cubiertas por el piso de arriba. Eso ata el piso a una escalera. | `nps.py`, `exp2.py` |
| 4 | Rigidez: con pesos genéricos todo ideal puro es una pila en tres ejes. | Falso. Hay 54 ideales no pelables en cuatro puntos genéricos con pesos 1, 2, 4, 8. | Una recta puede tener dos generadores y una sicigia que cancela. | `pelar.py`, `exp3.py`, `exp4.py` |
| 5 | Tipo universal para toda geometría. | Falso. Fano no tiene tipo universal. | Todo coloreo de Fano sin recta de tres colores tiene una clase de un punto. | `universal.py` |
| 6 | Ápice recto solo (recta tropical con tres rayos rectos) para inflar un punto. | Insuficiente. Desde un certificado fijo de Fano no llega a los pesos todos 2. | Faltan cortes en escalera. Las firmas monótonas sí llegan. | `camino.py` |
| 7 | Certificado D′ más ápice recto para un punto pesado. | Insuficiente: 122 de 161 pares en 7 puntos. Con firma monótona: 161 de 161. | D′ no ubica el haz del punto sobre una recta tropical recta. | `exp7.py`, `exp10.py` |
| 8 | Forma fuerte: todo certificado se infla en todo punto. | Falso con pesos. En 4 puntos con pesos ≤3 fallan 10.108 de 40.788 pares. | Hay certificados accidentales por coincidencias de pesos, como $1+1=2$. | `exp10.py` |
| 9 | Corrida voraz sin retroceso para pilas tropicales. | Se traba en 100 de 360 corridas (5 puntos). | La elección de cada paso importa. | `exp11.py` |
| 10 | Invariante IT (inflable en todo punto) para la corrida voraz. | No alcanza: se traba en 7 de 120 y 8 de 80 corridas. | El invariante no se conserva en los últimos pasos. | `exp13.py` |
| 11 | Reglas canónicas de actividad (posición, máximo del circuito, mixta) para todo orden. | Fallan en más de 6.000 de 6.510 órdenes (4 puntos, pesos ≤2). | La dirección de cada empuje depende de más datos que el tipo de circuito. | `reglas_act.py` |
| 12 | La recta tropical con su orden es una copia de $\mathbb N^2$. | Falso si el ápice separa tres sectores: 148 de 300 ápices. | La recta tiene tres brazos. | `exp17.py` |

## 2. Ideas que resistieron

| N.º | Idea | Estado | Programa |
|---|---|---|---|
| A | Teorema de inflado tropical con particiones monótonas. | Probado. 0 violaciones en 235 pares con $k\le5$. | `tropical.py`, `exp6.py` |
| B | Pilas tropicales con orden prescrito de los elementos (Conjetura T). | Evidencia: más de 23.000 órdenes con pila; ninguno refutado; 13 indecisos. | `construir.py`, `tropical.cpp`, `exp11.py` a `exp24.py` |
| C | Inserción tropical de un punto que no puede ser primer centro. | Evidencia: 279 de 279 ternas rescatadas. | `insercion.py`, `exp9.py` |
| D | Tipos universales en geometrías chicas. | Evidencia: toda geometría de hasta 6 puntos tiene uno. | `universal.py` |

## 3. Pendientes

- T en PALOMAR con $m=4$ (masa 128): indeciso tras tres corridas (`registros/exp21_palomar4.txt`, `registros/exp27_s1.txt`, `registros/exp27_s2.txt`).
- Palabras indecisas: 2 de 7 puntos y 3 de 8 puntos (variante libre); 6 de 7 puntos y 1 de Fano (variante tipada).
- Tipos universales en 7 puntos: la corrida llegó a la geometría 13 (`registros/universal_7.txt`).
- Enunciado 5.1 de `RESULTADO.md`: arreglos tropicales genuinos dan tipos universales. Evidencia en 1.900 arreglos; falta la prueba.
- Falta una regla que elija los sectores sin búsqueda.
- Falta una revisión independiente de todo.

## 4. Agregado de último momento

| N.º | Idea | Estado | Programa |
|---|---|---|---|
| E | Pilas tropicales tipadas: al repetir un punto, cada cara repite su sector. | Evidencia: 6.510 de 6.510 palabras de 4 puntos; 794 de 800 al azar en 5 a 7 puntos; 6 indecisas. | `tropical.cpp` (modo 2), `exp23.py` |
| F | Arreglos de rectas tropicales genuinas con "colineal si y sólo si concurrente". | Evidencia: 1.900 de 1.900 dan un tipo que pasa 25 vectores de pesos. Sus 727 pasos son pasos tropicales. | `exp25.py`, `exp26.py`, `exp28.py` |
