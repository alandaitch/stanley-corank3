# Obstrucción a una tabla virtual con las fichas mayores primero

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

La construcción considerada borra R en orden de pesos A primero y B después, con `A>B>0`. En cada fila reparte las fichas exteriores todavía vivas entre columnas fijas, a lo sumo una ficha por columna. Se puede cambiar la incidencia. En cada anfitrión solo se preservan los totales de pares AA, AB y BB. La condición de prefijos pide, para cada corte entre columnas y cada transición, una diferencia de masas de fichas en el intervalo dado por el peso del pivote siguiente. La versión de entrelazado simultáneo del número de fichas A y del número total implica esa condición.

**Contraejemplo.** Con tres exteriores A y tres B, tomá el patrón `abcdecdebeadbfg` en el orden lexicográfico `01,02,…,45` de los pares. Sus columnas son:

| Anfitrión | Pares | AA | AB | BB |
|---|---|---:|---:|---:|
| a | 01, 24 | 1 | 1 | 0 |
| b | 02, 15, 34 | 1 | 1 | 1 |
| c | 03, 12 | 1 | 1 | 0 |
| d | 04, 13, 25 | 0 | 3 | 0 |
| e | 05, 14, 23 | 0 | 3 | 0 |
| f | 35 | 0 | 0 | 1 |
| g | 45 | 0 | 0 | 1 |

Los exteriores `0,1,2` pesan A. Cada color es un emparejamiento y las secantes están todas alojadas. Los anfitriones `d,e` tienen una ficha B en las tres filas de pivote A. En las columnas `a,b,c`, cada una tiene una ficha A y una B a lo largo de esas tres filas. En cada fila queda una ficha B por asignar entre esas tres columnas.

Llamá `u` a la columna de la única ficha A en la segunda fila y `v` a la columna de su tercera B. La tercera fila lleva su tercera B en la restante `w`. La primera fila tiene fichas A en `v,w` y lleva su tercera B en `u`. Así, canceladas las dos columnas B constantes, las filas son

| Fila | u | v | w |
|---|---|---|---|
| 1 | B | A | A |
| 2 | A | B | vacía |
| 3 | vacía | vacía | B |

El entrelazado de las fichas A entre 1 y 2 pide que `u` esté estrictamente entre `v` y `w`. El entrelazado del total entre 2 y 3 pide que `w` esté entre `u` y `v`. Son incompatibles.

La misma contradicción vale para la condición **ponderada** de prefijos, sin pedir entrelazar los dos conteos por separado. Sea `Δ=A−B>0`. En la transición 1→2, las contribuciones al recorrer `u,v,w` son `−Δ,+Δ,+A`. Los prefijos deben quedar en `[0,A]`. Si aparece primero `u`, la diferencia es negativa. Si `u` aparece último, las otras dos masas suman más que A. Así `u` está entre las otras dos. En la transición 2→3, las contribuciones son `+A,+B,−B`, de modo que `w` debe quedar en medio por el mismo argumento. Las otras columnas aportan diferencia cero en las dos transiciones. El orden de columnas era libre.

**Alcance.** La obstrucción vale para la estrategia virtual de una pila entrelazada que agrupa el borrado de todas las fichas A al principio. Se mantiene permitiendo reorganizar por completo la incidencia dentro de las cuotas. Si las masas de L tienen todas sus sumas de subconjuntos separadas por más de la masa de R, la demostración del Lema N obliga a usar orden común y el mismo prefijo incluso para testigos libres. Su argumento usa solo que cada fila tiene una clase por anfitrión y que las contribuciones de las fichas acotan la masa exterior. Para pesos generales de L, la obstrucción no elimina un testigo que cambie de columna. Tampoco elimina pilas que intercalen los dos tipos de pivote o utilicen más ejes.

## Modificación de las cuotas

La contribución al numerador por unir dos clases inicialmente separadas, una ficha de peso `y` y un anfitrión de peso `h`, en la etapa de pivote `x`, cambia en

```
−t^(masa total−x−y−h) (1−t^x)(1−t^y)
```

respecto de la columna sin ficha. Para obtenerlo, en la fórmula de la escalera de rango dos se resta la contribución de la clase sola a la de la clase con ficha. Después se multiplica por la losa del pivote y su traslado. El factor común del cociente es `(1−t)^3`. El polinomio es simétrico en el pivote y la ficha. Por eso, si los pivotes A y B se intercalan, cabe repartir las cuotas AB entre ambos tipos de pivote. Solo importa su suma. Las cuotas AA y BB no cambian.

## Control

[control.py](control.py) encontró este patrón en una muestra de 120 firmas de columnas extraídas del catálogo GP6. La formulación Z3 asigna las firmas como multiconjunto a posiciones libres. Dio 119 respuestas `sat` y una `unsat`, la que se prueba arriba. El resultado de la muestra no decide la variante con pivotes intercalados.

Con cuotas mixtas simétricas y pivotes intercalados, en este mismo patrón el modelo tiene tabla para `ABAABB`, `BAAABB` y `BAABAB`. En cada paso a un pivote B se exigió que el número de fichas A por prefijo no cambie. En pasos al tipo A se permitió que baje en uno, además de intercalar el conteo total. [Registro](pivotes.log).
