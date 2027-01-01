# Un exterior dominante y tres anfitriones pesados

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

**Proposición.** En los patrones completos 147 y 149 supongamos que los dos exteriores fuera de la terna T son un máximo y un mínimo de R. Si cada uno de los tres anfitriones que emparejan ese máximo con un miembro de T pesa al menos el máximo de T, existe una pila de un eje. Los demás puntos de L tienen pesos arbitrarios. La pila empieza en L y admite añadir cualquier cantidad de puntos libres por [E2, P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md).

Denotá los exteriores por `d,c,b,a,e`, en orden de pesos

```
D ≥ c ≥ b ≥ a ≥ E.
```

Las letras a,b,c designan tanto los puntos de T como sus pesos. X aloja T. Para cada i en T, el anfitrión `A_i` aloja di y `B_i` aloja ei. Las seis incidencias corresponden a seis anfitriones distintos. Y aloja de. En 147 se tiene `X=Y`; en 149 son distintos. La hipótesis es `peso(A_i)≥c` para los tres i.

En las filas, cada término entre comas es una clase. La yuxtaposición reúne puntos en una clase. En los borrados de anfitriones se agrega siempre la clase de L restante al final. En particular el total `V=D+c+b+a+E` es un corte disponible hasta terminar de borrar anfitriones, pues X se conserva.

## 1. Selección de privados de e

Con cualquier presupuesto `R_0≥c−a` positivo podemos elegir una lista no vacía de índices de T tal que

* los pesos de los `B_i` fuera de la lista sumen a lo sumo `R_0`;
* en cada paso `i→j` de la lista, `peso(B_j)≥|i−j|`.

Si hay anfitriones de peso al menos `R_0`, elegí todos ellos al final y anteponé el mayor de los demás si hay alguno. Queda afuera a lo sumo uno de peso menor que `R_0`. Si todos son más livianos y los dos menores suman a lo sumo `R_0`, basta elegir al mayor. En el caso restante dos pesos superan `R_0/2`. Hay dos puntos de T con diferencia de pesos a lo sumo `(c−a)/2`. Elegí esos dos y terminá en uno de los dos anfitriones pesados. El tercero pesa menos que `R_0`.

## 2. Prefijo de anfitriones y llegada al primer A

Vamos a borrar algunos B y a veces Y. Si al final quedan B de masa total S, la meta es

```
S + y ≤ D,
```

donde y es el peso de Y si es distinto de X y sigue vivo, o cero en los demás casos.

**Construcción ordinaria.** Para la lista del paso 1, cada fila de `B_i` empieza por d, seguida por los tres puntos de T con e junto a i. El punto que acompaña a e ocupa un lugar fijo entre los tres. Para pasar de i a j intercambiá i y j. Situá el lugar de entrada de j antes del lugar fijo si `j>i` en peso y después si `j≤i`. Cada j entra una sola vez y su lugar puede elegirse de antemano. Los puntos no elegidos ocupan los lugares sobrantes. Las diferencias de prefijos son cero o `|i−j|`, dentro de la ventana.

Si se borra Y antes de la lista, su fila empieza por la clase `de` y sigue con los tres puntos de T en el mismo orden de la primera fila de B. La transición cuesta E. Desde el último B, sea j el primer punto de T en su fila. Borrá `A_j` con dj primero, los otros dos puntos de T en orden y e al final. Cada corte pedido hasta el final de T tiene un testigo con diferencia cero o E. El corte V coincide. Basta `peso(A_j)≥E`.

Usá esta construcción en los siguientes casos.

* Si X e Y coinciden o Y pesa menos que E, conservá Y. Tomá `R_0=D−y`. Es positivo y al menos `c−a`.
* En 149, si Y y los tres B pesan al menos E, borrá Y al principio y aplicá el paso 1 con `R_0=D`.

**Construcción con Y después de los B.** Falta el caso 149 en que Y pesa al menos E y el menor B pesa menos que E. Si los dos B más livianos suman a lo sumo D, borrá solo el mayor de los B. En otro caso los dos B mayores pesan más que `D−E≥c−a`. Borrá esos dos por peso decreciente de sus compañeros de T. Si se borran dos, sus filas empiezan con el par activo junto a e y luego d. Los otros dos puntos de T se disponen de modo que la transición intercambie el antiguo y el nuevo compañero de e. Cuesta la diferencia de sus pesos.

Para el último de esos anfitriones, cuyo compañero sea i, y los otros puntos j,k de T, las filas son

```
B_i     [ie, d, j, k]
Y       [i, de, j, k]
A_i     [id, e, j, k].
```

En cada paso la única diferencia positiva es E. En todas las ramas se alcanzó la meta `S+y≤D` y se borró el primer A.

## 3. Los A restantes

Las filas de `A_i` comienzan con di. Después van los demás puntos de R sueltos. Borrá los dos A que quedan en cualquier orden. Para un pedido anterior al primer corte de la fila precedente, la diferencia es a lo sumo `c−a`. Los demás pedidos se redondean hacia el siguiente corte, a distancia a lo sumo c por la cota de los saltos restantes. El corte V sigue disponible. La hipótesis sobre los A alcanza.

## 4. Cola exterior

Borrá d, luego c,b,a y finalmente e si todavía hay rango tres. En la tabla suprimí los anfitriones ya borrados, conservá cualquier otro punto de su clase y omití las clases vacías. Escribí Z para Y si Y difiere de X y sigue vivo. En los demás casos Z está vacío.

En 149 la fila de d es `[c,B_c,B_b,B_a,Ze,a,b,X]`. En 147 es `[c,B_c,B_b,B_a,a,b,Xe]`. Las filas restantes son las mismas en ambos patrones.

```
c    [B_c e, B_b,   B_a,   Z, Xab]
b    [B_c,   B_b e, B_a,   Z, Xa ]
a    [B_c,   B_b,   B_a e, Z, X  ]
e    [B_c,   B_b,   B_a,   Z, X  ].
```

En el paso a d, el primer corte pedido vale c y el último es a lo sumo `c+b+a+E+S+y≤V`. El primer corte anterior tiene masa `D+i≤D+c`. Los demás saltos son a lo sumo c y el total V está disponible. Por eso cada pedido tiene testigo con diferencia entre cero y D.

En el paso de d a c, usá los cortes de la fila d después de c y de las posiciones de los B o de Z. Las diferencias son `c−E` o c. Entre las filas de T la ficha e se mueve hacia la derecha con costo E. Al quitarla el costo también es E. Si se omiten posiciones vacías, los cortes repetidos dan el mismo valor. Todo testigo de un corte propio posterior es interior, pues para masas consecutivas M y `M−h` vale `0<b≤l≤b+h<M`.

Si solo queda X de la recta, al borrar a quedan X y e y ya termina la pila. En los demás casos termina con la fila de e. Esto prueba la proposición.

## 5. Control

[sector.py](sector.py) implementa la prueba y comprueba en las incidencias de los patrones 147 y 149 las clases, el rango y los cortes de 2.000 configuraciones de pesos, con semilla fija. Pasaron todas. Se reproduce con `python3 -B sector.py` en esta carpeta, mediante la cola en la Mac de trabajo.

[relevo.py](relevo.py) es un generador auxiliar para el buscador G1. Explora variantes de la cola según las masas concretas y valida las ventanas. El argumento de la proposición usa la construcción de sector.py y no depende de la cobertura del buscador.
