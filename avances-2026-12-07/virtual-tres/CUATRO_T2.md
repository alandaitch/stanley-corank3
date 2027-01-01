# Cuatro excepciones y una lista de tipo 2

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** En la situación de [CUATRO](CUATRO.md), sean `a=4` y `A≥B`. Supongamos que se puede elegir una lista de puntos con una o dos parejas AB cada uno, terminada en un punto con dos, de modo que

* los números de parejas AB, de parejas AA y de parejas BB crecen débilmente a lo largo de la lista, en el mismo orden,
* fuera de la lista quedan a lo sumo `m−1` puntos mixtos.

Entonces vale Stanley. No se prescribe el peso de ningún punto de L. En particular sirve una lista de tipo 2 íntegramente sin AA o íntegramente con AA si cumple la condición de cantidad.

## 1. Pared y anchos

Para `m≤2` basta [GENERAL](../virtual-extension/GENERAL.md). Para un total de hasta m mixtos basta [MARCAS](MARCAS.md). En adelante quedan al menos dos puntos en la lista y podemos suponer que se conserva al menos un punto mixto. Si no quedaba ninguno, conservá el primero de la lista. Se mantiene la hipótesis.

La lista se quita de afuera hacia adentro. En un punto de tipo 2 y carga p, usá los rayos

```
A+B, A, A, A+B, p parejas BB, sueltos B, clase residual de L.
```

Reuní los dos A centrales cuando hay pareja AA. Sea P la máxima carga de la lista y S la cantidad de parejas BB sin anfitrión tras quitarla. Así `S≥P` y `2P+2≤m` porque el último punto tiene tipo 2.

En los puntos de tipo 1 abrí además el último rayo `A+B` en dos clases sucesivas A, B. Disponemos de ese B suelto porque `2p+2≤2P+2≤m`. El resto de los ordinarios se agrupa exactamente como en el tipo 2. Al pasar al tipo 2 se pierde el corte de la apertura. Los otros dos aumentos permitidos, de parejas AA o BB, también solo quitan cortes. Esta misma regla para el último rayo mixto se aplica en el orden alternativo del párrafo siguiente.

**Si queda un mixto de peso g al menos B**, no hace falta adelantar ningún ordinario. Cambiá los rayos de la lista al orden `A,A,A+B,A+B`, reuniendo los dos primeros si corresponde, con el mismo final que antes. Siguen perdiéndose cortes al ir hacia adentro. En la base usá las cuatro filas A antes de los m ordinarios. El [argumento de MARCAS](MARCAS.md) permite poner primero al mixto pesado. Si el punto interno de la lista lleva AA, intercalá delante una columna nula propia para esa pareja libre, activa en la primera fila por el entrelazado de las AA. Así se cubre A con exceso A, o exactamente si no había AA. En `2A` hay corte exacto. En `3A` sirve `3A+B`, pues el mixto pesado da ancho al menos B con cualquiera de sus aperturas. En `4A` sirve `4A+2B`, pues la última fila fusiona la marca y empieza por `g+B≥2B`. En todas las filas ordinarias el ancho es al menos B y basta el índice exacto o el siguiente. Esto concluye ese caso por CW″.

En adelante todos los mixtos de la base pesan menos que B. En la base usá los pivotes B, A, A, A, A y los `m−1` ordinarios restantes. Llamaremos Y a la primera fila B, y `A₁,…,A₄` a las cuatro siguientes. Comparando las alturas acumuladas con los rayos, se necesitan los siguientes anchos izquierdos.

* En Y se pide A para llegar de B a `A+B`.
* En `A₁,A₃` hay cortes exactos. En `A₂` se pide A solo si el punto más interno lleva AA, porque al faltar `2A+B` se usa `3A+B`.
* En `A₄` se pide B para llegar de `4A+B` a `4A+2B`. En `4A+jB`, con `2≤j≤m`, faltan los índices `3,5,…,2P+1`, que usan el índice siguiente. Bastará ancho B en las primeras `2P` filas ordinarias posteriores a las A.

## 2. Elección del primer bloque

Usá una marca por cada mixto conservado y completá hasta `n=m−1` marcas con columnas nulas. Elegiremos una marca real h de peso g como primera marca. Podrá ir con una columna auxiliar de tipo 0 de peso c. La auxiliar, si existe, comparte el bloque de h en la tabla de B. Las cargas de ambos se suman.

Para las seis fichas AA respetá las cargas de los puntos conservados y usá columnas nulas para las parejas libres. Construí la tabla AA en el orden definitivo, una vez asignadas las demás columnas. Como en MARCAS, el flujo y el suavizado en cualquier orden dan tamaños `3,2,1,0` para cargas de columna a lo sumo dos. En la primera posición de esa tabla, una carga dos obliga a dos usos en `A₁,A₂`.

* Si la lista no lleva AA, elegí h arbitraria y no uses auxiliar. Tampoco hace falta reservar la primera posición AA.
* Si la lista lleva AA y hay al menos dos parejas AA libres, reuní dos de ellas en una columna nula propia anterior a h. En `A₁,A₂` comenzá por esa ficha A suelta. No hace falta auxiliar.
* Si la lista lleva AA y hay exactamente una pareja AA libre, buscá un mixto real conservado con AA. Si existe elegilo como h. Tiene una AA y `t≤2`. Reuní esa AA y la libre como carga dos en la primera posición de la tabla AA, en h.
* Si la lista lleva AA y hay exactamente una libre pero ningún mixto conservado aloja AA, las cinco parejas alojadas pertenecen a puntos de tipo 0. Elegí h arbitraria. Como auxiliar preferí un punto de tipo 0 con AA y peso `c≥B`. Si no existe, elegí uno con exactamente una AA, posible porque cinco es impar. En la primera posición de la tabla AA poné la carga dos formada por las AA de c, completando con la libre si c tiene una sola. Cuando c tiene dos, la libre ocupa otra columna nula.

Las posiciones AA de carga cero se omiten para numerarlas y se reinsertan en su lugar después. Las elecciones para el primer bloque se despliegan en la sección 4.

## 3. Tabla de fichas B

Sean `K=⌊m/2⌋`, `T=m(m−1)/2` y b la carga BB total de h y su eventual auxiliar. Se cumple `b≤⌊(m−1)/2⌋+K=n`. Queremos la tabla de [TABLA_B](TABLA_B.md) con h primero. Las cargas cuentan las fichas B de Y y las de las filas ordinarias posteriores a las A. Las cuatro filas A llevan siempre una ficha B por marca, fusionada o suelta.

Si el bloque contiene una base de peso al menos B o `P=0`, alcanza `q=b`. Si no, intentá `q=max(b,2P+1)`. Tomá prestadas `q−b` parejas sueltas cuando alcanzan. Como la actividad de la primera marca tras las A empieza con al menos `q−1` usos, esto da la cantidad requerida.

**Cuando faltan parejas.** En la rama con todas las bases del bloque menores que B y `P>0`, si `D=2P+1−b−S>0`, se tiene `b≤P`. Hay carga disponible en tipo 0, excluida la posible auxiliar. Su suma es al menos

```
T − (2P+1) − (m−2)⌊(m−1)/2⌋ + D.
```

En efecto, hay a lo sumo `m−2` marcas más, de carga a lo sumo `⌊(m−1)/2⌋`. La expresión anterior es al menos `D+K−1` para m par y `D+1` para m impar, por `2P≤m−2`.

Si hay un punto de tipo 0 de peso `j≥B` y carga positiva r disponible, agregalo solo al bloque y tomá `q=b+r`. Cuando `b=0`, agregá además un uso prestado, es decir `q=r+1`. Hay crédito pues `S≥P≥1`. La cota `q≤n` resulta de `b≤P`, `r≤K` y `K+1≤n`. Si hay auxiliar, esta es liviana y el donante pesado j no tiene AA por la prioridad de la sección 2.

Si solo hay donantes disponibles de peso menor que B, agregá columnas de carga positiva al bloque hasta alcanzar carga adicional C de al menos D. Usá `q=max(2P+1,b+C)`. Como `C≤D+K−1`, se tiene `b+C≤P+K≤n`. Alcanzan las parejas sueltas para los `q−b−C` préstamos.

**Última marca.** Las parejas sueltas que sobran usan columnas nulas individuales. Si otra marca tiene carga positiva, usala como última marca e, con final compartido. En otro caso, transferí a e la carga de una columna no marcada positiva, eliminada provisionalmente. Existe porque `T>q`. Desplegala exactamente como en [ORDINARIO, §4](ORDINARIO.md), a continuación de e. La ficha final de Y se da a esa columna. En las filas posteriores a las A se usa allí su carga restante. Se puede usar directamente el final independiente si hay una columna nula de carga uno libre. Así se aplica TABLA_B. Los donantes, la auxiliar y las demás columnas se restituyen antes de calcular la tabla AA.

## 4. Las filas A

En cada marca real de tipo t asigná las t fusiones AB en filas sin ficha A del mismo lugar, incluyendo la última. Es posible por `2u+t≤4` si u es la carga AA real. Fuera del bloque inicial elegí las aperturas de `A₁` por [CUATRO](CUATRO.md) y propagalas por MARCAS. Cuando la ficha de Y se desplaza a la derecha de e, antes de e el exceso sigue siendo A. Las bases de tipo 0 del bloque inicial que no desempeñan un papel especial siguen la regla ordinaria de la tabla AA.

Escribí H para las clases de h en una fila A cuando no interviene allí una AA. En el bloque inicial, si h no lleva AA usá en H las fusiones por sufijos. En las filas sin fusión escribí H como `B,g`; en las demás, como `g+B`. Si h lleva AA y no tiene posición especial, usá MARCAS. En las filas que abren la marca, empezá en `A₁` por B. La única ubicación adicional es un donante pesado j cuando se lo requirió. Va inmediatamente después de H. Los otros donantes se colocan hacia el interior después de la auxiliar. Leemos las listas en el sentido de los prefijos.

Si la primera posición AA se reservó, se despliega así.

* **Dos AA libres.** Añadí la ficha A antes de h en las dos primeras filas. Al comparar estas dos filas las fichas iniciales coinciden. En la transición a `A₃` la diferencia inicial es A, como indica la tabla AA.
* **Una AA en h y una libre.** Usá `A,g,B` en `A₁` y `g+A,B` en `A₂`. El corte `g+A` ya aparece arriba. Las fusiones de h ocupan las últimas t filas. Si `A₃` abre la marca, usá `g,B`, cuyo corte g tiene exceso A en `A₂`.
* **Auxiliar con `c≥B`.** Va antes de H. Si c lleva dos AA, las dos primeras filas comienzan por `c+A,H`. Si lleva una, usá `A,c,H` y luego `c+A,H`. Las siguientes comienzan por `c,H`. El corte c en `A₃` se alcanza con exceso A.
* **Auxiliar con `c<B`.** Lleva una AA. En `A₁` usá `c+A,H` y en `A₂` usá `A,H,c`. Desde `A₃` dejá `H,c`. Si hay un donante pesado adicional j, incluilo al final de H en estas expresiones. No tiene AA. La ficha A inicial de `A₂` tiene testigo `c+A` con exceso c. Los cortes a través de H se cubren siguiendo el mismo prefijo superior con exceso c, ya que H solo puede perder cortes al bajar por las fusiones. El final del tramo tiene la misma masa en ambas filas. La transición a `A₃` parte de una diferencia de A tras la ficha suelta. Todas las clases a través de H conservan sus testigos.

En las cuatro variantes con AA reservada, `A₂` empieza por una clase de masa al menos A. La cuarta fila A empieza por `g+B` o por `c≥B`.

## 5. De la primera B a la primera A

La primera B dispone de cuatro fichas A libres porque a lo sumo `m−1` mixtos conservados alojan a lo sumo `4(m−1)` de las `4m` parejas mixtas. Una va primera. Las otras tres imitan las tres fichas A de `A₁`, en el orden de las columnas. Fuera del primer bloque aplica la comparación de CUATRO, pues al salir de este bloque la diferencia de prefijos es `A` o `A−B` según la primera marca se use o no en Y.

En el primer bloque, si Y tiene ficha B asignala de preferencia a h cuando tenga carga verdadera, o a la auxiliar si es la única con carga verdadera entre ambas. Cuando ninguna tenga carga verdadera usá una ficha prestada si se dispone de ella. Si el bloque solo tiene carga positiva en donantes livianos, sin préstamos, usá uno de ellos, colocándolo inmediatamente después de h y la eventual auxiliar. La posición de esa ficha siempre queda antes de la segunda marca. En ningún caso hace falta gastar en Y la única ficha de un donante pesado adicional.

Cuando h no tiene delante una auxiliar y se usa una apertura común en `A₁`, esta empieza por B. El exceso A al llegar a h cubre ese pedido. Si la B de Y se desplaza a un donante posterior, la diferencia intermedia pasa a `A−B` hasta esa columna. Si se usa la ficha en h, se conserva A al salir de la marca. En cada columna de tipo 0 ubicá su ficha A de imitación, si corresponde, después de su base y de la posible B unida.

Para las aperturas especiales conviene verificar explícitamente el comienzo. En todos los casos se escribe primero la A inicial de Y.

* Abajo `A,g,B` o `A,c,H` empieza por una A libre seguida de una base v. Si la ficha B de Y va a v, usá arriba `A,v+B,A`. Si no va a v, usá `A,v,A` antes de continuar. El corte `A+v` tiene exceso B o cero. En la primera alternativa, si H se abre, su corte adicional de tamaño B se alcanza en `A+v+B`. En la segunda, el exceso A antes de la ficha B inferior basta. Si v es h y la ficha de Y es prestada se puede abrir `v+B` manteniendo su final.
* Abajo `c+A,H` se usa la misma receta `A,c+B,A` o `A,c,A`. El corte `c+A` tiene exceso B o cero y el argumento para H es idéntico.

Queda así probada la ventana A en todos los prefijos. La comparación del último bloque, inclusive el caso en que Y se mueve a un donante a la derecha de e, es la de ORDINARIO.

## 6. Filas ordinarias posteriores

Descontá la ficha de Y si usó el primer bloque. Los usos restantes constituyen un segmento inicial de filas por TABLA_B. Con todas las bases del bloque menores que B, usá el despliegue de [TRES, §3](TRES.md). En cada fila activa va primero la base que recibe la ficha fusionada, o B sola en un préstamo. Al desactivar ordená las bases de mayor a menor. La cuarta A inicia la comparación del mismo modo, con h fusionada.

Si la auxiliar tiene peso al menos B, no hubo más donantes. Usá primero sus fusiones `c+B,g`, después `c,g+B` y finalmente `c,g`. La cuarta A comenzaba por `c,g+B`, de modo que el primer pedido `c+B` se alcanza en el final del bloque con exceso `g<B`. En el cambio a c alcanza el corte `c+B` con exceso B. Si no hay usos de c tras Y, el corte c se conserva desde el comienzo.

Si hubo un donante pesado adicional j de carga r, la cuarta A empieza por `g+B,j` y luego la posible auxiliar liviana c. Las primeras r filas ordinarias usan `j+B,g` seguidas de c si existe. El primer corte se cubre con exceso `g<B`. Después dejá j primero y tratá el grupo de bases livianas restantes como en TRES, con sus cargas verdaderas y préstamos. El primer corte j tiene exceso B. Si al entrar a esta etapa hay una ficha pendiente en el grupo liviano, leé desde la derecha de j. El corte tras j y la primera base fusionada v tiene exceso `g−v` cuando `g≥v`, o se cubre con el final de las dos bases con exceso g cuando `v>g`. Una ficha prestada sola tiene testigo en `j+B`. Si el grupo ya se desactiva, comenzá por la mayor base. El corte tras j y esa base tiene exceso entre cero y B usando `j+B`. Esto incluye `b=0`, cuando se prestó una ficha para evitar agotar j en Y.

En las cuatro filas A hay `4(m−1)` fichas B y en Y se usaron cuatro fichas A libres. Se contabilizan las `4m` parejas mixtas. En la tabla AA cada carga dos artificial recupera sus dos usos previstos en las formas de la sección 4. Las cuotas de las parejas se restituyen por la [corrección de Tutte](../virtual-extension/APLICACION.md). Con los anchos de la sección 1 se pega la lista por [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md). ∎
