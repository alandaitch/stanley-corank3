# HI es falsa

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Hay una partición de los pares de 54 puntos en a lo sumo 186 emparejamientos para la que ningún orden de puntos y ningún orden de bloques satisfacen el entrelazado de [HI](../../avances-2026-12-05/homogeneo/RESULTADO.md). La prueba es de existencia. Quedan por encontrar una lista explícita y el tamaño mínimo.

Damos primero un argumento elemental para tamaños grandes. Una [segunda cuenta](revision/INFORME.md) reduce la cota a 54. El resultado limita el método de fichas con pesos iguales en `R`. La Conjetura A permite otros órdenes de clases y otros órdenes de borrado.

## 1. Dos filas por vez

Sean `n` par y `q=10n`. Coloreamos las aristas de `K_n` con una paleta de `q` colores etiquetados. En un coloreo propio, dos aristas que se tocan tienen colores distintos. Los colores usados dan exactamente una partición en emparejamientos. Un orden de sus bloques se extiende a la paleta entera insertando los colores vacíos en cualquier lugar.

Escribamos `E=n(n−1)/2`. Hay al menos `(q−2n)^E` coloreos propios. Al elegir los colores uno por uno, en cada arista se prohíben a lo sumo `2(n−2)` colores ya usados en sus extremos.

Fijemos un orden de puntos y un orden de colores. En la fila de cada punto van los colores de las aristas que lo unen a puntos posteriores, ordenados de menor a mayor. Las longitudes son `n−1,n−2,…,1,0`. Cada arista aparece exactamente una vez.

Tomemos dos filas seguidas de longitudes `m` y `m−1`. El entrelazado pide

```
p₁ ≤ p'₁ ≤ p₂ ≤ p'₂ ≤ … ≤ p'_{m−1} ≤ p_m.
```

En efecto, si un término de la segunda fila cae antes del correspondiente de la primera, algún prefijo tiene diferencia negativa. Si cae después del siguiente de la primera, algún prefijo tiene diferencia al menos dos.

La lista combinada es débilmente creciente y sus posiciones impares y pares recuperan las dos filas aun con empates. Hay a lo sumo `binom(q+2m−2,2m−1)` listas por combinaciones con repetición. Cada lista permite a lo sumo `m! (m−1)!` asignaciones de colores a las aristas de esas filas.

Usamos las parejas de longitudes `(n−1,n−2),(n−3,n−4),…,(1,0)`. Sus aristas son disjuntas. Para una cota superior podemos ignorar las colisiones en vértices y las comparaciones entre parejas. Sumando sobre todos los órdenes, el número de coloreos propios que admiten HI es a lo sumo

```
U = n! q! ∏_{m=n−1,n−3,…,1} binom(q+2m−2,2m−1) m! (m−1)!.
```

Dividiendo cada factor del producto por `q^(2m−1)`, queda

```
∏_{j=0}^{2m−2} (1+j/q) / binom(2m−1,m)
≤ 2m exp(2m²/q) / 2^(2m−1).
```

El término central es al menos el promedio de los coeficientes binomiales. Como `Σm²=n(n²−1)/6` y `Σ(2m−1)=E`, obtenemos

```
log(U/q^E) ≤ (1/30 − log(2)/2)n² + O(n log n).
```

La fracción de coloreos propios es al menos `(4/5)^E`. El coeficiente cuadrático del logaritmo de esta cota es `log(4/5)/2`, estrictamente mayor. Para todo `n` par suficientemente grande, hay coloreos propios sin testigos. ∎

La comparación entera directa da `U < (q−2n)^E` ya para `n=400`, `q=4000`. La comparación asintótica es independiente de esa ejecución.

## 2. Cota de 54 y verificación

El [segundo argumento, §2](revision/INFORME.md) cuenta el triángulo completo. Permite igualdades dentro de una fila y suma los menores de una matriz de coeficientes binomiales. La cota inferior se obtiene coloreando por rondas de emparejamientos perfectos. Releí las dos cotas. La transformación `z_i=p_i+i−1` usa intervalos semiabiertos en la fila inferior. Esto permite conservar ambos empates del entrelazado original. El determinante se obtiene por suma telescópica de cada fila, con el mismo signo al desarrollar la primera columna.

Los dos controles con enteros obtienen un determinante de 6.531 bits y `⌊L/U⌋ = 381153` para las cotas de esa sección. El [primer programa](revision/control.py) usa eliminación sin fracciones en la matriz de Gram. [El segundo](comprobar.py) construye los vectores por sumas acumuladas, los ortogonaliza con aritmética racional exacta y multiplica las normas cuadradas. También reconstruye todas las rondas y verifica que cubran cada arista una vez. Ambos controles conservan el factor completo `n! q!`.

Desde la raíz, con `COLA` apuntando a la cola de la Mac, se reproducen así.

```sh
python3 "$COLA" --gb 1 --nombre hi -- python3 -B avances-2026-12-07/hi/comprobar.py
python3 "$COLA" --gb 1 --nombre hi2 -- python3 -B avances-2026-12-07/hi/revision/control.py
```

Los bloques de cualquier coloreo propio definen un matroide de rango tres como en el marco de HI. El [Lema N](../../avances-2026-12-04/w2-fichas/RESULTADO.md) implica que para el patrón sin entrelazado, con todas las posiciones presentes y pesos de la recta suficientemente separados en el sentido de ese lema, tampoco existe pila que borre sólo `R`. Para pesos de la recta muy grandes se puede empezar por `L` según el Teorema RP del mismo texto.
