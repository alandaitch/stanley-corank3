# Revisión del argumento de conteo para HI

7 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** La comparación por pares de filas es válida. Una cuenta distinta, que usa todas las filas a la vez, prueba que ya con **54 puntos y a lo sumo 186 bloques** existe una partición de los pares en emparejamientos sin los órdenes de [HI, §6](../../../avances-2026-12-05/homogeneo/RESULTADO.md). Es una prueba de existencia. No identifica una partición particular ni el mínimo número de puntos. La cuenta con 54 puntos requiere el control entero de abajo.

## 1. Revisión adversarial del argumento de filas disjuntas

Un coloreo asigna un color de una paleta de tamaño `q` a cada arista de `K_n`. Es propio si no se repite un color en aristas incidentes. Sus clases no vacías son exactamente bloques de una partición en emparejamientos. Un orden de esas clases se extiende a la paleta completa insertando los colores ausentes. Por lo tanto la unión sobre `n! q!` órdenes cubre todos los posibles testigos.

Fijados los dos órdenes, cada arista se registra en la fila de su extremo anterior. Dos filas pueden usar los mismos vértices, pero sus conjuntos de **aristas** son disjuntos. En la distribución uniforme de todos los coloreos, la independencia entre parejas disjuntas de filas es válida. Tras condicionar a que el coloreo sea propio ya no se justifica ese producto. El argumento correcto acota por arriba el número de coloreos simultáneamente propios y admisibles, olvidando parte de las restricciones de propiedad. Lo compara con una cota inferior separada del número de propios.

Para filas de longitudes `m` y `m−1`, el entrelazado débil y la ausencia de repeticiones dentro de cada fila permiten formar una lista no decreciente de longitud `2m−1`, intercalando las filas ordenadas. La separación por paridad recupera ambas filas aun cuando hay empates entre filas. Al permitir listas con cualquier multiplicidad se obtiene la cota superior

```
C(q+2m−2, 2m−1) m! (m−1)!
```

para las asignaciones a esas aristas. Las parejas no comparadas se dejan libres. En cada paso de la construcción voraz de un coloreo propio hay a lo sumo `2(n−2)` colores prohibidos. La cota inferior propuesta con `q−2n` opciones por arista también es válida si `q>2n`.

Para justificar el argumento asintótico basta tomar `q=10n`. Al dividir la cota por `q^(2m−1)` se obtiene

```
∏_{j=0}^{2m−2} (1+j/q) / C(2m−1,m)
≤ (2m) exp(2m²/q) / 2^(2m−1).
```

El coeficiente binomial del medio es al menos el promedio. Usando `m=n−1,n−3,…>0` se tiene `Σ(2m−1)=n(n−1)/2` y `Σm²=n³/6+O(n²)`. El logaritmo natural de la cota superior para la fracción de coloreos propios admisibles, respecto de **todos** los coloreos y tras la unión por órdenes, es a lo sumo

```
(1/30 − log(2)/2) n² + O(n log n).
```

En cambio la fracción de propios es al menos `(4/5)^(n(n−1)/2)`. El coeficiente cuadrático de su logaritmo es `log(4/5)/2`, estrictamente mayor. No encuentro una laguna en este argumento de existencia para tamaños grandes.

## 2. Otra cuenta con 54 puntos

La cuenta siguiente prescinde de la independencia entre parejas. Solo usa enteros y dos desigualdades de conteo.

### Cota inferior para coloreos propios

Sea `n` par. Se puede descomponer `K_n` en `n−1` emparejamientos perfectos. Etiquetá los vértices con un símbolo especial y los residuos módulo `n−1`. En la ronda `r`, emparejá el símbolo especial con `r` y los residuos `r+j` con `r−j` para `j=1,…,n/2−1`. Cada pareja de residuos distintos tiene una única ronda, porque 2 es invertible módulo `n−1`.

Al comenzar la ronda `r`, numerada desde cero, cada extremo ha visto `r` colores. Cada arista de la ronda tiene al menos `q−2r` opciones. Dentro de la ronda no hay extremos compartidos. Para `q>2(n−2)` hay al menos

```
L = ∏_{r=0}^{n−2} (q−2r)^(n/2)
```

coloreos propios etiquetados. Cada camino de elección produce un coloreo distinto.

### Cota superior para los que satisfacen HI

Fijá los órdenes de puntos y colores. Poné `k=n−1`. En cada fila de longitud `m` ordená los colores de las aristas hacia puntos posteriores. La propia condición de coloreo hace que los colores de la fila sean estrictamente crecientes. La condición de prefijos de HI obliga a que dos filas consecutivas, de longitudes `m` y `m−1`, satisfagan `p_i ≤ p'_i ≤ p_{i+1}`. En efecto, si `p'_i < p_i` la diferencia al llegar a `p'_i` sería negativa. Si `p'_i > p_{i+1}` la diferencia al llegar a `p_{i+1}` sería al menos dos.

Relajá la condición de crecimiento de cada fila a crecimiento débil y conservá el entrelazado. Transformá cada entrada por `z_i=p_i+i−1`, con índices desde uno. La fila transformada es estrictamente creciente y su sucesora satisface

```
z_i ≤ w_i < z_{i+1}.
```

Esto incluye correctamente la igualdad en la cota superior original. El mayor índice de la fila de longitud `k` es a lo sumo `Q=q+k−1`. Las filas inferiores quedan automáticamente dentro de sus límites por el entrelazado.

Para una fila superior fija `z_1<…<z_m`, el número de triángulos relajados que empiezan por ella es

```
D_m(z) = det [ C(z_i−1, j−1) ]_{i,j=1,…,m}.
```

Para `m=1` vale 1. Para el paso inductivo sumá el determinante de orden `m−1` en cada `w_i` entre `z_i` y `z_{i+1}−1`. Esos intervalos son disjuntos, ordenados e independientes. La multilinealidad por filas y la suma telescópica de coeficientes binomiales dan la matriz de entradas `C(z_{i+1}−1,j)−C(z_i−1,j)`. Su determinante coincide con `D_m` al restar, de abajo hacia arriba, cada fila anterior a la siguiente y desarrollar por la primera columna.

Sea `B` la matriz de `Q` filas y `k` columnas con `B_{ij}=C(i−1,j−1)`. Sumando los determinantes de sus submatrices de `k` filas, Cauchy-Schwarz y Cauchy-Binet dan

```
(Σ_z D_k(z))² ≤ C(Q,k) Σ_z D_k(z)² = C(Q,k) det(BᵀB).
```

Por cada triángulo real se recuperan las asignaciones a las aristas ordenando la fila de longitud `m` de a lo sumo `m!` maneras. Se pueden ignorar las colisiones de color en extremos de filas diferentes para una cota superior. Tras unir todos los órdenes, el número de coloreos propios que admiten los dos órdenes de HI está acotado por `U`, donde

```
U² = (n! q! ∏_{m=1}^k m!)² C(Q,k) det(BᵀB).
```

### Control exacto

[control.py](control.py) usa `n=54`, `q=186`, `k=53`, `Q=238`. Calcula el determinante de Gram por eliminación sin fracciones, con control de divisibilidad. Los menores principales son positivos porque las primeras `k` filas de `B` forman una matriz triangular con diagonal de unos.

La ejecución de `python3 -B control.py` dio un determinante de 6.531 bits, `L² > U²` y `⌊L/U⌋ = 381153`. No hay redondeo en la decisión. Una cota inferior para todos los propios supera a una cota superior para los propios con órdenes admisibles. Por lo tanto hay un coloreo propio sin esos órdenes. Al borrar sus colores vacíos queda el contraejemplo de existencia anunciado.

Como los bloques son emparejamientos, se puede tomar una recta con un punto por bloque y una terna formada por cada arista y el punto de su bloque. Dos de estas rectas comparten a lo sumo un punto, lo que da un matroide simple de rango tres al completar los pares faltantes con rectas de dos puntos. No hace falta realizabilidad sobre un cuerpo. El fallo de HI excluye esos órdenes de fichas. Para sacar conclusiones sobre otras clases de pilas se requieren argumentos adicionales.
