# Tres excepciones iguales con una cadena

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

En la [situación de posición general exterior](../virtual-extension/APLICACION.md) tomá tres exteriores de peso A y m de peso B con `A≤B`. En cada punto de L contá las parejas AB y BB. Llamá t a la primera cantidad y p a la segunda. Hay `U,V,W` puntos de tipos `t=1,2,3`, respectivamente. Escribí `d=m−W`. Se tiene `U+2V≤3d`. Llamá `b₁,b₂` a los máximos de p entre los tipos 1 y 2, o cero en una familia vacía.

**Proposición.** Vale Stanley en cualquiera de estos supuestos.

1. Dentro del tipo 1 se pueden ordenar los puntos por p creciente, de modo que cuando un punto con pareja AA precede inmediatamente a otro sin pareja AA, el segundo pesa al menos A.
2. `V>d`, o bien `V=d` y `b₁>b₂`.

En particular basta que ninguna pareja AA comparta anfitrión con una AB. También basta que los puntos del tipo 1 sin pareja AA pesen al menos A. No se pide cota en los demás puntos de la recta. La prueba usa la [tabla de un extremo](../virtual-extension/GENERAL.md) y una sola pared. Cuando `m≤2` ya vale el teorema de dos excepciones intercambiando los grupos. Suponemos `m≥3`.

## 1. Elección del tipo que se quita

Se conservan todos los puntos de tipos 0 y 3. Se conservan a lo sumo d puntos adicionales entre los de tipos 1 y 2. Se quita una lista Z de un solo tipo. Si ya `U+V≤d` se conserva todo. Si hay que quitar puntos, elegimos también un punto mixto conservado h de carga b. Escribí P para el mayor p de la lista no vacía.

* Si `V<d`, conservá todos los de tipo 2 y como h el último de tipo 1 en el orden permitido por el supuesto 1, que tiene carga máxima. Quitá los demás del tipo 1. Así `b≥P`.
* Si `V=d` y `b₂≥b₁`, conservá todos los de tipo 2, eligiendo como h uno de carga máxima. Quitá los de tipo 1. De nuevo `b≥P`.
* Si `V=d` y `b₁>b₂`, entonces `U≤d`. Conservá todos los de tipo 1 con uno de carga máxima como h. Quitá los de tipo 2. Se tiene `b≥P+1`.
* Si `V>d`, entonces `U≤d−2`. Conservá todos los de tipo 1 y un máximo h del tipo 2. Si hay exactamente dos máximos en el tipo 2, conservá ambos. Quitá los restantes del tipo 2. Si `b>P` alcanza como antes. Si `b=P>0` quedaron en Z al menos dos puntos de carga P.

Sea g el peso de h. Si `g≥B` alcanza mantener la carga b. Para `g<B` se pide provisionalmente en h la carga siguiente.

```
q = max(b,2P)      si se quita el tipo 1,
q = max(b,2P+1)    si se quita el tipo 2.
```

En ambos casos `q≤m−1` porque `2p+t≤m`. Se financian los `q−b` usos adicionales con parejas BB que quedaron sin anfitrión. Para el tipo 1 basta P. Para el tipo 2 con `b>P` también basta P. Si `b=P>0` en el último caso, se liberaron al menos `2P≥P+1`. El único caso pendiente es `b=P=0` para el tipo 2 cuando no hay ninguna pareja BB sin anfitrión. Si algún otro punto mixto conservado tiene carga positiva se lo elige como h y ya está. La sección 3 cubre la alternativa restante.

## 2. Base virtual

Borrá primero los tres puntos A y después los B. Usá las columnas de los puntos de L conservados y columnas nulas adicionales. Marcá cada punto mixto conservado y completá las m marcas con columnas nulas. En las filas de los B usá las cargas BB de la geometría que queda, con el ajuste provisional de h y una columna nula individual por cada pareja BB suelta que sobra. La [tabla de GENERAL, §2](../virtual-extension/GENERAL.md) entrega el orden y las filas desde el tercer A, con h primero si Z no es vacía. En la fila del tercer A hay una ficha B en cada marca. Si Z es vacía basta la [tabla original](../virtual-extension/RESULTADO.md).

Para las tres filas de los A, numeradas de arriba abajo, operá así en una marca de base c.

* En las últimas t filas conservá la clase de masa `c+B`.
* En las anteriores abrila en `B,c`. En las marcas nulas dejá B en las tres filas.

Toda pareja AA alojada en la base tiene un anfitrión de tipo 0 o 1. Dos parejas AA no pueden compartir anfitrión. Agregá lugares nulos distintos para las que faltan. En el orden de las tres columnas de AA, asigná sus fichas A a las filas **1, 2, 1**, respectivamente, unidas a la base c. Siempre está disponible, también cuando la marca de tipo 1 se abrió. De una fila A a la siguiente, cada corte inferior se puede seguir arriba porque las aperturas de B solo agregan cortes al subir. En un corte entre B y c se compara antes de contar la ficha A asignada a c. La diferencia acumulada de fichas A vale cero o una por la asignación elegida. Valen las ventanas A. Cada una de las primeras tres filas empieza con masa al menos B si se eligió h.

La marca h está ocupada en las primeras q filas ordinarias cuando hubo inflación. Abrí `q−b` de esas clases en `B,g`. Los cortes originales se mantienen y el nuevo corte B tiene testigo B o `B+g` en la fila anterior, con `g<B`. Las correcciones por pareja de [APLICACION, §1](../virtual-extension/APLICACION.md) cuentan exactamente las parejas AA, AB y BB requeridas por peso de base. La convención para una sola columna positiva está en [PELADO, §2](../virtual-extension/PELADO.md).

### Corolario sin orden entre A y B

Si a lo sumo m puntos de L reciben parejas mixtas, la lista Z es vacía y esta sección demuestra Stanley para tres excepciones iguales con cualquier relación entre A y B. En la comparación de aperturas por sufijos nunca se usó esa relación.

Más generalmente, con la notación de [MARCAS](MARCAS.md), basta que `Σ_(g>0) ⌈M_g/3⌉ ≤ m`. En cada peso g reservá `r=⌈M_g/3⌉` columnas y llenalas con tres parejas mixtas salvo la posible última incompleta. Sean `u=n_g−r` y `s=3r−M_g∈{0,1,2}`. Para AA usá capacidad dos en cada una de las u columnas sin mixtas y capacidad uno en la incompleta solo si `s=2`, es decir, si tiene una sola mixta. Alcanza, pues

```
P_g ≤ ⌊(3u+s)/2⌋ ≤ 2u + [s=2].
```

Dejá las cargas BB originales y aplicá la misma prueba. Para la tabla AA, si las tres parejas ocupan tres columnas distintas se conserva la regla 1, 2, 1. Si una columna lleva dos, poné en ella una ficha en la primera fila y otra en la segunda, y en la otra columna una ficha en la primera fila. Hay entrelazado en ambos órdenes. Las únicas marcas que pueden recibir AA son de tipo 1 y solo se fusionan con B en la tercera fila. Esto permite las mismas aperturas. Para más excepciones y `A≥B`, ver [MARCAS](MARCAS.md).

## 3. El caso de carga cero

Queda la lista de tipo 2 con `P=0`, todas las marcas de carga cero y ninguna pareja BB sin anfitrión. Basta conseguir un primer bloque de masa inicial al menos B en la primera fila ordinaria. Elegí una columna de tipo cero, peso c y carga `r>0`. En la tabla absorbela dentro de la primera marca h, que pasa a tener carga r. En las tres filas A usá la receta anterior con la columna elegida inmediatamente a continuación de h. Así el tercer A empieza por `g+B,c`.

En las primeras r filas ordinarias desplegá el bloque como `c+B,g`. El corte `c+B` tiene testigo en el final del bloque anterior del tercer A con exceso `g<B`. Después de esas r filas desplegalo como `max(c,g),min(c,g)`. El cambio es válido porque `c+B` cubre `max(c,g)` con exceso entre cero y B. Para los cortes en los bordes del bloque o posteriores se aplica la tabla, pues se restituyó la misma masa de base c en todas las filas. Las r parejas BB quedaron exactamente en la columna elegida. Si hubiese `g≥B` no hacía falta este caso.

## 4. Adición de la lista

Ordená Z por p creciente de afuera hacia adentro. Para el tipo 1 usá el orden del supuesto 1. El supuesto 2 solo necesita quitar puntos del tipo 2. Los rayos se ordenan así, con la clase de L al final.

* Tipo 1. Empezá por `A,A,A+B`, reuniendo las dos primeras clases en `2A` si hay pareja AA. Siguen las p parejas BB y los B sueltos.
* Tipo 2. Empezá por `A,A+B,A+B`. Siguen las p parejas BB y los B sueltos.

Al avanzar en la lista, el aumento de p solo quita cortes. Si una pareja AA pasa a dos sueltos, el nuevo corte A tiene testigo `2A` con exceso A, permitido por el supuesto 1. Esto da (C1) de [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md).

Para las alturas `A,2A,3A` de la base, el tipo 1 usa los dos primeros cortes disponibles hasta `2A` y después `3A+B`, con excesos a lo sumo B. El tipo 2 usa `A,2A+B,2A+B`, lo que requiere `A≤B`. En las alturas `3A+jB`, con `1≤j≤m`, los únicos índices ausentes son

```
2,4,…,2P       para el tipo 1,
1,3,…,2P+1     para el tipo 2.
```

Cada uno tiene disponible el índice siguiente con exceso B. La primera clase de la fila correspondiente pesa al menos B por la elección de h, la inflación o la sección 3. Los índices restantes son exactos. Esto es (C2) de CW″. Al agregar cada punto queda rango tres por los exteriores y queda al menos h sobre L, así que el total exterior siempre es un corte propio de la pared. W1 concluye. ∎
