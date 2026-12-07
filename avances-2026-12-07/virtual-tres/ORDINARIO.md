# Tres excepciones de peso mayor. Un ordinario antes de las tres

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea N simple de rango tres, L una recta, R su complemento en posición general. Tres puntos de R pesan A, los demás m pesan B. Usamos los [tipos y cargas de TRES](TRES.md). El tipo t de un anfitrión es su cantidad de parejas AB. Su carga p es la cantidad de parejas BB. Denotamos por U,V,W los números de anfitriones de tipos 1,2,3 y por `d=m−W`.

**Proposición.** Para `A>B` y `V>d` vale Stanley con todos los pesos de L.

El [caso de un anfitrión mixto de peso al menos B](PESADOS.md) ya está resuelto. En lo que sigue todos los puntos de tipos 1,2,3 pesan menos que B. Los puntos de tipo 0 pueden pesar cualquier cosa. Con `m≤2` ya vale [GENERAL](../virtual-extension/GENERAL.md) intercambiando los grupos. Tomamos `m≥3`.

## 1. La elección de orden

Se tiene `U+2V≤3d`, de modo que `U≤d−2` y `V≥3`. Conservá un punto h de tipo 2 con carga máxima entre los de su tipo, y quitá la lista Z de todos los demás puntos de tipo 2. Se conservan todos los otros tipos. Escribí g para el peso de h, b para su carga y P para la máxima carga en Z. Hay al menos dos puntos en Z, con lo cual se liberan al menos cuatro parejas AB. Sea S la cantidad de parejas BB que quedan sin anfitrión, incluidas las que ya lo estaban. Entonces

```
b≥P,       S≥P,       2b≤m−2.
```

En la base virtual borrá **B, A, A, A** y después los otros `m−1` ordinarios. Esta elección intercala las alturas con los cortes de la pared. En Z, de afuera hacia adentro, se ordena por p creciente. Los rayos de cada pared son

```
A+B, A, A+B, p parejas BB, los ordinarios sueltos y la clase residual de L.
```

Al aumentar p solo se pierden cortes. En la pared interna se requieren estos anchos de la primera clase de cada fila de la base.

| Altura | Corte elegido | Ancho suficiente |
|---|---|---:|
| B | A+B | A |
| A+B | A+B | 0 |
| 2A+B | 2A+B | 0 |
| 3A+B | 3A+2B | B |

Para las filas ordinarias posteriores, de alturas `3A+jB` con `2≤j≤m`, faltan exactamente los índices `3,5,…,2P+1`. Usaremos el índice siguiente con exceso B. Basta entonces ancho B en las primeras `2P` filas ordinarias posteriores a los tres A. El total exterior siempre es corte propio porque h queda en L.

## 2. La tabla que se necesita

Escribí `n=m−1` y `K=⌊m/2⌋`. Se conservaron `U+W+1≤n` puntos mixtos. Usá una marca por cada uno y completá hasta n con marcas nuevas de peso cero. La primera es h. Las etiquetas X e Y se refieren a lugares en un orden de columnas, no a sus masas. Necesitamos lo siguiente.

* Las tres filas A tendrán una ficha B en cada una de las n marcas X. Una ficha puede estar junto a su base sin fusionarse.
* La primera fila, de pivote B, tendrá n fichas B en posiciones distintas Y, con
  `X₁≤Y₁≤X₂≤Y₂≤…≤X_n=Y_n`. Se usa el final compartido antes de restituir los donantes. La fila M del lema es aquí X y la fila adicional del lema es aquí Y.
* Las siguientes filas de pivotes B tendrán `n−1,…,0` fichas B y se entrelazarán hacia abajo a partir de X.
* Las cargas BB se cuentan sumando Y y las filas posteriores a X. Suman `m(m−1)/2`. En h se permite una carga q de 1 a n y, en las demás, a lo sumo K. La primera marca estará activa en al menos las primeras `q−1` filas posteriores a X, pues Y usa h a lo sumo una vez y el entrelazado concentra sus otros usos al principio.

El [lema de la fila adicional](TABLA_B.md) suministra esta tabla. Los apartados 3 y 4 especifican las columnas, incluidas las cargas auxiliares de los dos bordes. Los lugares nulos de las parejas AA no afectan la tabla, pues tienen carga BB cero.

## 3. Pagar el borde izquierdo

Queremos al menos `2P` usos iniciales ordinarios, salvo si otra base se encarga del ancho. Intentá primero

```
q=max(b,2P+1) ≤ n.
```

Si `b+S≥q`, asigná `q−b` parejas libres a h. Las demás quedan en columnas nulas separadas. Después de obtener la tabla, devolvé todos los usos prestados a fichas sueltas. Si Y usa h y b es positivo, hacé corresponder a Y un uso real. Si b es cero y Y usa h, abrí la clase de Y como B y g, conservando su borde final. Toda apertura de este tipo en las filas ordinarias posteriores a los A se hace también en el orden B,g. La fila A final empieza por `g+B`. Hasta agotar la actividad se empieza por B o por `g+B`. El nuevo corte B tiene exceso cero o `g<B` en la fila precedente. Los demás cortes siguen presentes.

**Falta una unidad.** El único fallo de ese reparto es `b=S=P`, pues `b,S≥P`. Existe entonces un punto de tipo 0 con carga positiva. En efecto, las demás marcas tienen carga a lo sumo `⌊(m−1)/2⌋`, y hay a lo sumo `m−2` de ellas. Por tanto la carga de tipo 0 alcanza al menos

```
m(m−1)/2 − 2P − (m−2)⌊(m−1)/2⌋ > 0.
```

Para m par la cota es al menos K. Para m impar es al menos 2. Elegí una columna de tipo 0 de masa c y carga `r≥1`. Agrupala en h. Se tiene `b+r≤⌊(m−2)/2⌋+K≤n`. En las filas A la columna de c se restituye inmediatamente después de h. En particular la última A empieza por `g+B,c`.

* Si `c<B`, fijá `q=max(b+r,2P+1)` y tomá las `q−b−r≤S` parejas sueltas necesarias. Si Y ocupa el bloque, asignale un uso verdadero, de h si `b>0` y de c si `b=0`. Para las restantes filas activas repartí las fichas en los usos verdaderos que falten de h y de c, y en los préstamos. Cada fila empieza por la base que recibe la ficha fusionada con ella y luego la otra base. Para los préstamos empieza por B y luego las dos bases. Al desactivar poné las dos bases de mayor a menor. La comparación de [TRES, §3](TRES.md) vale literalmente. En efecto, durante la actividad la primera clase mide de B a `2B`, los demás saltos del bloque son menores que B y al desactivar el mayor peso de base se cubre con exceso a lo sumo B. Hay al menos `q−1≥2P` filas activas tras los A.
* Si `c≥B`, fijá `q=b+r` sin préstamos. Si Y ocupa el bloque y `b>0`, usá h en Y. Las primeras r filas ordinarias posteriores a los A usan `c+B,g`. Las siguientes usan `c,g+B` mientras queden usos de h, y finalmente `c,g`. El primer corte `c+B` tiene testigo en el final del bloque de la tercera A, con exceso g. Después el paso a c tiene exceso B y luego cero. Esto da ancho B aun cuando se agote la actividad. La única variante es `b=0` y Y ocupa el bloque. En ese caso cuenta un uso de c en Y y quedan `r−1` al principio de las filas siguientes. Como `P=b=0`, no se necesita ancho en esas filas. Usá `g,c+B` durante esos usos y `g,c` después. El corte g es cubierto por `g+B` y luego por g.

Todos los bloques preservan su masa por fila. Esto mantiene las comparaciones exteriores al bloque. El caso en que Y usa c en vez de h se verifica en el apartado 5.

## 4. El último lugar de Y

Las columnas nulas individuales de BB no se marcan. Las marcas tienen peso menor que B, incluso las de masa cero. Se puede disponer de una última marca de carga positiva para el lema de la tabla.

Si hay una marca de carga positiva distinta de h, tomala como última, según la elección admitida en el lema. Si todas esas marcas tienen carga cero, tomá cualquiera de ellas como última, de peso v. Elegí una columna no marcada de carga positiva r y peso c, posiblemente nulo. Existe porque la carga total `m(m−1)/2` excede q. En esta cuenta ya se sacó de las columnas disponibles el eventual donante del primer extremo. Trasladá toda su carga a la última marca y suprimí provisionalmente la columna donante. Dicha carga sigue siendo a lo sumo K.

En las filas A restituí la columna donante a continuación de la última marca. En la tercera A el bloque derecho es `v+B,c`. En Y la última ficha B se asigna a la columna de c. Así el uso de la última marca en Y se realiza justo después de ella. Las siguientes filas de pivote B usan `v,c+B` cuando esa marca está activa y `v,c` una vez agotada. Son exactamente `r−1` usos de c en esas filas. La actividad de la última marca es inicial por el entrelazado de sufijos. Leído desde la derecha, el primer pedido `c+B` se cubre con el final anterior `c+v+B` y exceso `v<B`. Al desactivar, c se cubre con `c+B`. Si `r=1` ya se pasa de c a c. Complementar cambia un exceso δ en `B−δ`. Con esto se comprueban los cortes interiores aun si c o v es cero.

## 5. Acoplar la primera B a las tres A

En la parte A se aplica [UNA, §2](UNA.md). Tras desplegar ambos extremos, completá las posiciones de AA con lugares nulos distintos para las parejas sin anfitrión. En su orden asignales las filas 1,2,1. En cada marca de tipo t, las últimas t filas A fusionan la ficha B y las demás la abren como `B,v+εA`, donde ε es la entrada de esa fila en el lugar de AA. Una marca nula da B solo. Cuando hay AA en una marca real, su tipo es uno. Al subir, las aperturas se conservan o se agregan. Las diferencias de aportes A en los prefijos son cero o A. Los dos extremos que acabamos de desplegar solo agregan columnas de tipo 0, siempre restituidas antes de numerar las AA.

En la primera B hay tres fichas A libres, pues al quitar Z quedaron al menos cuatro parejas AB libres. Una ficha A va primera. Las otras dos se ponen como fichas sueltas inmediatamente después de la clase de base en las posiciones que recibieron A en la primera fila A. En una posición nula se usa solo la ficha correspondiente. Las n fichas B de Y se unen con sus bases, salvo los préstamos y lugares nulos ya descritos. Si Y se realiza en un donante del apartado 3 o 4, su posición se mueve de la marca extrema a la columna inmediatamente siguiente, donde se conserva el mismo entrelazado débil con X. La primera va a lo sumo hasta la segunda marca y la última no tiene cota superior. Ninguna de las otras fichas Y usa esas columnas, que se habían agrupado.

En los bordes entre columnas, la diferencia de prefijos de la primera B menos la primera A es

```
A+B·(#Y vistas − #X vistas) ∈ {A, A−B}.
```

El entrelazado da el intervalo deseado. Si se pide un corte interior B en una apertura de la primera A, mirá la diferencia al entrar. Si vale A sirve el borde previo superior, con exceso `A−B`. En la primera posición ese borde es la ficha A inicial. Si vale `A−B`, ya se lleva una ficha de retraso y Y debe ocupar la misma marca al verla en X. La clase de base v con su ficha B cubre el corte, con exceso `A−B+v≤A` porque `v<B`. Toda ficha A asociada va después. Si se abrió la clase de Y se conserva su final. Cada testigo de un corte propio positivo también es interior porque la diferencia total entre las dos filas es A.

## 6. Cuenta y pared

Se usaron tres parejas AB libres en la primera B y todas las fusiones AB de la base en las filas A. El número de parejas mixtas es `3+3(m−1)=3m`. La primera B y las otras filas ordinarias restituyeron todas las cargas BB, incluidas las de los dos extremos. Se conservan las tres parejas AA por la regla 1,2,1. La [corrección por pareja](../virtual-extension/APLICACION.md) da la serie de Tutte por peso de base. Las losas de las escaleras se anidan y son puras en el grado requerido. Puede quedar un único punto de L, caso tratado en [PELADO, §2](../virtual-extension/PELADO.md).

La primera clase de la primera B pesa A. La de la tercera A pesa `g+B`. El apartado 3 garantiza las ventanas de las filas restantes. Los cortes del apartado 1 permiten pegar la lista por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). Esto prueba la proposición. ∎
