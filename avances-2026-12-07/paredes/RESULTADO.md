# Cómo pegar una pared no pura a una cola fija

7 de diciembre de 2026. Ningún humano revisó este texto.

Obtenemos un criterio exacto para una pared y una separación infinita. Hay configuraciones GP con una recta tan larga como se quiera, todos sus puntos de peso uno y todos los exteriores entre `w` y `w+2`, donde **ninguna pila de escaleras puras puede empezar borrando toda la recta**. Una sola pared no pura permite ese orden. El ideal tridimensional completo es puro. La separación se refiere a esta estrategia y deja abierta la existencia de pilas puras con otros órdenes de borrado.

## 1. La pared encima de la cual ya hay un ideal

Usamos las [definiciones y el lema de borrado](../../RESULTADO.md) de las secciones 2 y 3. Al borrar un centro de peso `h`, sean `λ` las `d` masas de sus clases y `M` su suma. Escribimos `H_A(z)` para la serie por grados de un ideal de orden finito A. Para una composición de M con partes λ rige

```
(1−z)² H_E(λ)(z) = 1 − Σ_i z^(M−λ_i) + (d−1) z^M.
```

Una pared **pura** con esa serie necesariamente es una escalera de esas clases en algún orden. Tiene exactamente `d−1` puntos de grado `M−2`. Sus segundas coordenadas más uno, leídas en orden creciente, son los cortes de una composición D de M. Por pureza la pared es E(D). El numerador determina el multiconjunto de partes.

Fijá ahora un ideal puro de la cola de grado máximo `M−3` con la serie correcta. Sea P su proyección horizontal, equivalente a su capa de altura cero. Trasladá la cola verticalmente en h y colocá debajo de ella una pared B repetida h veces. Las paredes que dan el ideal puro buscado son exactamente

```
B = E(D) ∪ P,       D composición de M en d partes,
H_B = H_E(λ).
```

En efecto, hace falta incluir P para el cierre por divisores. Las esquinas de grado menor que `M−2` deben pertenecer a P. Si alguna queda afuera, su copia a altura `h−1` es maximal de grado insuficiente. Los puntos del grado pleno determinan D como antes. Recíprocamente, cada punto de B queda debajo de un vértice pleno o debajo de la cola. La serie de la losa es `[h]_z H_B`, de modo que se aplica el mismo lema de borrado.

## 2. Regla de intercambio cuando P es una escalera

Supongamos `P = E(μ)` de masa `M−δ`, con `δ>0`. Esto ocurre cuando la siguiente pared es pura y su centro pesa δ. Para cada intervalo entre cortes consecutivos de D, incluidos los extremos 0 y M, sean `l,r` sus extremos y `g=r−l` su longitud.

1. Marcá los cortes de μ estrictamente entre `l` y `r−δ`. Si no hay ninguno, conservá g.
2. Si hay k marcas, partí `[l,r−δ]` por esas marcas. Sean `β_1,…,β_(k+1)` las longitudes. Reemplazá g por las partes `β_i+δ`.
3. Al final quitá del multiconjunto resultante una parte δ por cada marca usada en total. Si faltan copias, el intercambio falla.

La pared sirve **si y solo si** el resultado es λ como multiconjunto.

Para probarlo, los puntos fuera de E(D) de grado a lo sumo `M−2` están repartidos entre los cuadrantes de origen `(M−r,l)`. En efecto, si la segunda coordenada está en `[l,r)`, la primera debe ser al menos `M−r`. Dos cuadrantes no se tocan por debajo del grado M. Dentro de cada cuadrante la porción de P, trasladada al origen, es exactamente E(β), porque el rectángulo de un corte t de μ deja allí ancho `r−δ−t` y alto `t−l` cuando ambos son positivos. Sin marcas no agrega nada. Con k marcas la contribución al numerador es

```
z^(M−g) − Σ_i z^(M−β_i−δ) + k z^(M−δ).
```

Esto cancela el término de g e implementa la regla. La igualdad de coeficientes da también la necesidad. Si P es arbitraria, la descomposición en cuadrantes sigue valiendo, con la serie de la intersección trasladada en lugar de la de E(β).

**Ejemplo chico.** Usá pesos `p,q,r,a,b,c,d = 1,1,2,1,2,1,2`, rectas largas `pqr,pab,pcd,qac` y el resto de los pares ordinarios. Al borrar p y luego q se piden `λ=(3,3,3)` y `μ=(2,2,2,2)`. El corte 4 no tiene testigo en `[4,5]` entre 3 y 6. En cambio `D=(3,1,5)` tiene una sola marca, 6 en el último hueco. Cambiá 5 por 3 y 3 y consumí el 1. La cola se completa borrando r,a,b. Si agregás la recta rad, la misma reparación permite terminar borrando b,c.

## 3. Rectas arbitrariamente largas

Sean `a,b,c,d,e` cinco exteriores. Usamos mayúsculas para los pesos. Tomá

```
A,B,δ positivos,    C=A+δ,    D'=B+δ,    E=C+u,    0≤u≤δ.
```

Aquí D' pesa en d. Sean p,q dos puntos de la recta L, de pesos `y≥δ` y δ. Pueden precederlos en L tantos puntos auxiliares como se quiera, de pesos positivos. Las parejas especiales son ab en p y de en q. Cada auxiliar deja sueltos los cinco exteriores especiales.

Podemos añadir un conjunto de 2m exteriores ordinarios. Cada punto de L aloja un emparejamiento perfecto sobre ellos. Los emparejamientos son disjuntos en aristas y todos dan el mismo multiconjunto F de pesos de parejas. Con pesos iguales basta `|L|≤2m−1`. Numerá los exteriores por infinito y los residuos módulo `2m−1`. En la ronda i emparejá infinito con i y cada `i+j` con `i−j` para `1≤j<m`. Una arista finita determina i por su punto medio modular. También se admite `m=0` con F vacío.

Las rectas son L, los triples de cada pareja con su anfitrión y los pares restantes. Cada par está exactamente en una recta. El exterior está en posición general.

### Construcción

Borrá los auxiliares, luego p y q. En todas las filas precedé la lista por F en un mismo orden. En la tabla se omite ese prefijo.

| Centro | Partes de la pared, en orden |
|---|---|
| Auxiliar | E, masa restante de L, C, B, A, D' |
| p, composición propuesta D | E, δ, δ, A+B, A+B+δ |
| q, composición real μ | C, D'+E, A, B |

En p se usa `E(D) ∪ E(μ)`. Escribí `K=C+D'+E=E+2δ+A+B`. Los cortes de q tras el prefijo son C, K y K+A. Los dos primeros están cubiertos por E y K con ventana δ. La única marca, K+A, está en el último hueco de D. La regla reemplaza `A+B+δ` por C y D' y consume un δ. Quedan exactamente las clases de p, de masas `E,δ,A+B,C,D'`, además de F. La reparación agrega un rectángulo de ancho B y alto A.

En el último auxiliar la masa residual es `y+δ`. Los cortes de D tras el prefijo son `E,E+δ,E+2δ,K`. Los cubren, con ventana y, los cortes

```
E,   E+y+δ,   E+y+δ,   E+y+δ+C+B = K+y.
```

Para cubrir además la proyección de q, con ventana `y+δ`, sirven E, K+y y K+y+A. Los demás auxiliares repiten la lista variando solo la masa de L. El prefijo F siempre coincide. Después de q se borra un exterior de peso máximo y se abren las parejas de q en orden, como en [la transición a la cola uniforme](../gp5/RESULTADO.md). Esto completa la prueba de Stanley en esta familia.

### Por qué ninguna permutación de clases alcanza al empezar por L

Sean W el mínimo peso exterior y T la suma de los excesos de los pesos exteriores sobre W. Supongamos además

```
W > T + masa(L),     cada parte de F ≤ A+B,
u > 0,               δ ≤ y < 2δ+u.
```

En una fila de L cada frontera de clases tiene peso `jW+v`, donde j cuenta los exteriores ya recorridos y v está entre cero y T más la masa residual de L. Si en la fila siguiente se borra un punto de peso h, todo corte suyo debe encontrar un corte anterior con diferencia entre cero y h. Así lo exige la inclusión de rectángulos. **Los dos valores de j deben coincidir.** Con j anterior menor, la diferencia sería negativa. Con j anterior mayor, sería al menos `W−T−(masa residual posterior)>h`.

Contá también los extremos. Si una fila aloja k parejas sobre N exteriores, tiene `N−k+1` fronteras distintas en j. La clase de L solo repite una frontera. Las fronteras posteriores están incluidas en las anteriores, así que k nunca baja. Los auxiliares tienen m parejas. Los dos últimos centros deben ser p y q, con `m+1` parejas cada uno. Sus conjuntos de fronteras en j coinciden.

En particular, los dos extremos de la pareja de q de peso `D'+E=A+B+2δ+u` corresponden a los dos extremos de **una sola pareja** de p de peso a lo sumo `A+B`. En los extremos globales se permite usar 0 y el total, con diferencias 0 y h. Restá las diferencias de prefijos en esas dos fronteras.

- Si p va primero, la diferencia cae al menos `2δ+u−δ=δ+u`, aun contando toda la clase residual de L. No cabe en la ventana δ.
- Si q va primero, sube al menos `2δ+u`. No cabe en la ventana y.

Mover otros exteriores antes o después de esas fronteras no altera la resta. Esto prueba la obstrucción para todos los órdenes de L.

En particular, tomá `A=B=W=w`, todos los ordinarios de peso w, `y=δ=u=1`, los auxiliares de peso uno y `w>|L|+4`. El cociente entre el mayor y el menor peso exterior tiende a uno. Cada anfitrión aloja al menos una pareja si `m>0`.

La pared exhibida tampoco proviene del [modelo previo de pisos no puros por orden de puntos](../../avances-2026-11-29/general/nps.py) en esta especialización. En ese modelo, una esquina no plena de p tiene déficit igual al peso anterior de su misma clase, necesariamente w. La esquina aportada por el rectángulo nuevo tiene déficit 1. Esto distingue la pared concreta. No excluye que otra construcción de ese modelo funcione.

## 4. Control

[control.py](control.py) arma las incidencias y verifica las clases de cada fila. Compara la serie de la pared modificada con la de las clases verdaderas. Arma el ideal en tres dimensiones y usa [la biblioteca anterior](../../avances-2026-12-02/insercion/gp5_4_ag_lib.py) para verificar cierre, pureza y conteo por grado contra el vector h. Se ejecuta en esta carpeta con `python3 -B control.py` mediante la cola en la Mac de trabajo.

Pasaron los dos ejemplos chicos, de 89 y 85 monomios, y 33 ideales de la familia, con 6.135.987 monomios en total entre esos 33 ideales. También se probaron todas las permutaciones de las dos filas para `m=0`, sin auxiliares, con `7≤w≤18`, `δ=u=1` e `y=1,2`. Fallaron ambos órdenes puros en todos esos casos. El control numérico no interviene en la prueba.
