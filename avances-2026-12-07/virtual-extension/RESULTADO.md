# Entrelazado virtual con la primera fila prescrita

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

**Teorema.** Sean m un entero positivo, J un conjunto finito de columnas y X un subconjunto de J de tamaño m. A cada columna j se le prescribe una carga entera `p_j` con

```
0 ≤ p_j ≤ ⌊m/2⌋,       Σ_j p_j = m(m−1)/2.
```

Hay un orden de J y una tabla binaria de filas `0,1,…,m−1` en ese orden de columnas, tales que

1. la fila 0 tiene unos exactamente en X;
2. la fila i tiene `m−i` unos;
3. la columna j tiene `p_j` unos entre las filas 1 a `m−1`;
4. en todo prefijo de columnas, el número de unos de una fila menos el de la fila siguiente vale cero o uno.

Se admiten cargas cero, incluso dentro de X. La demostración solo usa la cota uniforme indicada. En particular admite la condición más fuerte `2p_j+[j∈X]≤m` del problema de los anfitriones. El resultado es virtual. No prescribe qué pareja concreta se asigna a cada uno.

Para `m=1` todas las cargas son cero y basta la primera fila. En adelante sea `n=m−1≥1`.

## 1. Repartir columnas en los n huecos

Ordená las columnas de X como `X_1,…,X_m` por cargas no decrecientes `x_1,…,x_m`. El hueco i comprende las posiciones entre `X_i` y `X_(i+1)`, con ambos extremos incluidos. Cada columna pertenecerá a un solo hueco, aunque esté en el extremo común de dos.

Asigná `X_1,X_2` al hueco 1 y `X_j` al hueco `j−1` para `3≤j≤m`. Las cargas iniciales de los huecos son

```
x_1+x_2, x_3, …, x_m.
```

La diferencia entre la mayor y la menor es a lo sumo `⌊m/2⌋`. Si el máximo es una carga individual, basta su propia cota. Si es la suma inicial, toda otra carga es al menos `x_2` y la diferencia es a lo sumo `x_1`. Con un único hueco la diferencia es cero.

Tomá las columnas de fuera de X en cualquier orden. Asigná cada una a un hueco de carga mínima, sumándole toda su carga. La diferencia entre los extremos sigue acotada por `⌊m/2⌋`, porque el nuevo valor supera al antiguo mínimo en a lo sumo esa cantidad. Colocá cada columna asignada así en el interior de su hueco, en cualquier orden.

## 2. Una fila usa cada hueco a lo sumo una vez

Sean `q_1≥…≥q_n` las cargas finales de los huecos reordenadas solo para el cálculo. Su promedio es `μ=m/2`. Para `1≤t≤n` se cumple

```
q_1+…+q_t ≤ n+(n−1)+…+(n−t+1) = tμ + t(n−t)/2.
```

Para probarlo, sean `a=μ−q_n` y `b=q_1−μ`. El exceso sobre `tμ` está acotado por `bt` y también por `a(n−t)`, mirando el déficit de los restantes. Para `t=n` hay igualdad. Si fallara la cota con `t<n`, se tendría

```
2b > n−t,       2a > t.
```

Como `2μ=m` es entero, ambas desigualdades estrictas ganan al menos una unidad. Así `2(a+b)≥n+2=m+1`, contradicción con la diferencia de los extremos. Este argumento cubre las dos paridades.

Existe entonces una matriz binaria con una columna por hueco, sumas de esas columnas dadas por sus cargas y sumas de filas `n,n−1,…,1`. En efecto, enviá desde la fuente a cada hueco su carga, del hueco a cada fila a lo sumo una unidad, y de cada fila al destino su suma prescrita. Para un conjunto de t huecos del lado de la fuente, el mínimo que se paga en el corte por las filas es

```
Σ_(r=1)^n min(t,r) = n+(n−1)+…+(n−t+1).
```

Los otros huecos pagan su carga completa. La cota anterior garantiza capacidad total suficiente en todo corte. El flujo máximo entero da la matriz.

Devolvé cada hueco a su posición. Repartí las filas que lo usan entre sus columnas originales, asignando `p_j` filas a j. Esto da una tabla binaria de las filas 1 a n, de sumas correctas, con a lo sumo un uno por fila en cada hueco. Agregá la fila 0 prescrita.

## 3. Intervalos de prefijos y suavizado

En un prefijo cualquiera, sea h el número de columnas de X ya vistas y `l_i` el número de unos de la fila i. Para toda fila inferior

```
h−i ≤ l_i ≤ h.                                           (1)
```

En efecto, se han completado al menos los primeros `h−1` huecos y solo se han tocado huecos de índice a lo sumo h. La fila i usa `m−i` de los `m−1` huecos, así que deja vacíos exactamente `i−1`. En particular la fila 1 ya se entrelaza con la fila 0.

Entre todas las tablas binarias de sumas correctas, con la fila 0 fija y sujetas a (1), minimizá la suma de `l_i²` sobre todas las filas inferiores y todos los prefijos. Desempatá maximizando la suma de `(m−i)l_i` en los mismos índices. Ya hay al menos una tabla admisible. En esta optimización se puede olvidar la restricción de un uso por hueco.

Para dos filas inferiores consecutivas i e `i+1` la diferencia `d=l_i−l_(i+1)` empieza en cero, termina en uno y cambia a lo sumo una unidad por columna.

* Si d llega a 2, elegí un tramo maximal de prefijos con `d≥2`. En la columna de entrada hay un uno solo arriba entre las dos filas, y en la primera columna tras el tramo hay un uno solo abajo. Intercambiá esas dos entradas verticales en cada una de las dos columnas. En el tramo se resta uno a `l_i` y se suma uno a `l_(i+1)`. Se conserva (1), pues antes `l_i≥l_(i+1)+2≥h−i+1` y `l_(i+1)≤h−2`. La suma de cuadrados baja estrictamente.
* Si d llega a −1, elegí un tramo maximal con `d≤−1` y hacé el intercambio inverso. En el tramo se suma uno a la fila larga y se resta uno a la corta. Antes `l_i≤l_(i+1)−1≤h−1` y `l_(i+1)≥l_i+1≥h−i+1`, así que se conserva (1). La suma de cuadrados no aumenta. Si queda igual, mejora estrictamente el desempate.

Los intercambios preservan las sumas de filas y columnas y no tocan la fila 0. Ambos casos contradicen la elección de la tabla. Por consiguiente todas las diferencias están en `{0,1}`. ∎

## 4. Control constructivo

[tabla.py](tabla.py) construye la tabla y verifica por separado las cuatro condiciones. Tras probar la existencia de la matriz de huecos por el flujo, el programa la arma eligiendo en cada hueco las filas de mayor demanda residual. Esta elección es válida por intercambio. Si una realización usa en el hueco una fila de menor demanda en vez de una de mayor o igual demanda, hay otro hueco en el que aparece la segunda sin la primera. Intercambiar las dos filas en ambos huecos preserva las sumas. Después se aplican los intercambios de la sección 3 hasta que todas las diferencias son admisibles.

El control recorrió las 2.771 parejas de multiconjuntos de cargas dentro y fuera de X para `1≤m≤7`, omitiendo columnas nulas fuera de X. Agregó 69 casos seudoaleatorios de `8≤m≤30`, con semilla fija. En las 2.840 tablas se hicieron 39.522 intercambios de suavizado, con un máximo de 518 en una tabla. Pasaron todas las verificaciones. Se reproduce desde esta carpeta con `python3 -B tabla.py` mediante la cola en la Mac de trabajo.
