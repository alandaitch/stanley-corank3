# Intercambiar fases de columnas de peso exterior común

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos, simplificado con pesos dados por las multiplicidades.
Los puntos de una recta $A$ son los centros.
Los $e\ge1$ puntos exteriores a $A$ tienen peso común $b$.

**Teorema candidato IFC1, a mano.**
Sea $1\le c<b$ con
$$
                      b\bmod c=\gcd(b,c).
$$
Si hay suficientes centros de peso $c$, el vector $h$ de independientes de $N^*$ es una O-sucesión pura.
La cantidad suficiente solo depende de $e,b,c$.
Los pesos de los demás centros son arbitrarios y no se acota el número de caídas.

Por ejemplo, sirve $c=2$ para todo $b$ impar mayor que uno.
Con [Sincronizar columnas](SINCRONIZAR_COLUMNAS_EXTERIORES.md), SCE1, y
[Quitar descensos](QUITAR_DESCENSOS_DE_UNA_UNIDAD.md), QDU1,
quedan cubiertos los centros abundantes de peso dos con cualquier peso exterior común.
El caso $c\mid b$ ya lo da SCE1.

## 2. Etiquetas en el tablero de un punto

Un centro es simple si sus rectas distintas de $A$ tienen solo dos puntos.
Elegimos un centro simple $p$.
Reservamos $R$ centros simples de peso $c$, distintos de $p$.
En efecto, cada centro no simple usa una pareja distinta de exteriores.
Así bastan $R+\binom e2+1$ centros de peso $c$.

Usamos el tablero del §2 de SCE.
Hay $e$ columnas de ancho $b$.
Su altura final, numerando desde uno, es
$$
                          D+(e-i)b,
$$
donde $D$ es la masa de los centros distintos de $p$.
Las celdas se marcan y la edad es la mínima distancia a una marca avanzando arriba o a la derecha.
Para $[u]=1+z+\cdots+z^{u-1}$ y $[0]=0$, el objetivo de cada centro simple distinto de $p$, de peso $d$, es $e[b][d]$.
Al comienzo colocamos los de fuera de la reserva en capas horizontales de altura $d$, con una marca en la esquina superior derecha de cada rectángulo.
Usaremos la reserva como $eR$ rectángulos de ancho $b$ y alto $c$.
Llamamos ordinario a un rectángulo de esas dimensiones con solo esa marca.

Quedan las listas de SCE, §2, una por centro no simple y otra por recta libre, es decir, sin centros.
Son a lo sumo $\binom e2$ listas.
En una lista con centro, de base $d$ igual al peso del centro, el incremento $v_j$ cuenta los exteriores de índice mayor que $j$ en la recta que une al centro con el exterior $j$.
En una lista sin centro la base es cero.
El incremento se calcula igual en la recta libre y es cero fuera de ella.
Se cumple
$$
            \sum_{\rm listas}v_j=e-j,\qquad
            q_{\rm lista}=\sum_{j=1}^e[b][d+bv_j].                 \tag{1}
$$
Cada pareja de exteriores aparece una sola vez y en cada recta con $l$ exteriores los incrementos allí son $0,\ldots,l-1$.

Para las alturas ya alcanzadas $Y_i$ definamos las etiquetas
$$
                         ib+Y_i \pmod c .
$$
Inicialmente dos etiquetas difieren en un múltiplo de $g=\gcd(b,c)$.
Al añadir rectángulos ordinarios no cambia ninguna etiqueta.
Vamos a permutar las etiquetas, realizando en el proceso la contribución de un cierto número de rectángulos ordinarios.
Cada exterior viajará con una etiqueta. Al comenzar, el exterior $j$ ocupa la columna $j$.

## 3. Un intercambio y su condición a la derecha

Esta parte sirve para cualesquiera $b>c$.
Sean $\alpha,\beta$ las etiquetas de dos columnas vecinas y pongamos
$$
          s=(\alpha-\beta)\bmod c,\qquad
          n=\lceil(b-s)/c\rceil,\qquad v=nc+s-b .
$$
Suponemos $s>0$. Se tiene $0\le v<c$ y $n\ge1$.
Trasladamos las coordenadas para que las dos columnas ocupen las abscisas $1,\ldots,2b$.
La base de la columna derecha estará en la fila cero y la de la izquierda en la fila $b+s-c$.
Una base de ordenada $u$ significa que se empieza en la fila $u+1$.
Se pueden alcanzar esas bases mediante rectángulos ordinarios porque
$Y_i-Y_{i+1}\equiv b+s\bmod c$.
La traslación vertical se toma suficientemente alta.

### Marcas

La primera columna sube hasta la fila $b+c$, la segunda hasta $b+v$.
Ponemos las marcas siguientes.
$$
 \begin{aligned}
       &(b,b+c),\qquad (2b,b+v),\\
       &(b+s+jc,b) \qquad (0\le j<n).
 \end{aligned}                                                     \tag{2}
$$
La última abscisa de la segunda línea es $2b-(c-v)$.
Los aumentos de altura son $2c-s$ y $nc+s$.
Así se intercambian las etiquetas.

En la primera columna dirigimos las filas superiores, de altura $c$, a su esquina.
Las otras $c-s$ filas van a la marca de índice $j=0$.
En la segunda, para las filas hasta $b$, usamos la primera marca alcanzable de la segunda línea de (2), si la hay.
En todos los demás sitios usamos la esquina superior derecha de la segunda columna.
Estas elecciones minimizan las sumas de coordenadas de las marcas alcanzables de (2).
Por ejemplo en la parte inferior izquierda la marca de índice cero tiene suma $2b+s$ frente a $2b+c$ de la esquina de la primera columna.

Las filas de la primera columna y la primera porción de ancho $s$ y alto $b$ de la segunda aportan
$$
                  [b][c]+z^s[b][c-s]+[s][b]=2[b][c].
$$
Las otras $n-1$ marcas de la segunda línea de (2) sirven rectángulos de ancho $c$ y alto $b$.
El resto lo sirve la esquina superior derecha de la segunda columna.
De su rectángulo de ancho $b$ y alto $b+v$ se excluyó abajo a la izquierda un rectángulo de ancho $b-(c-v)$ y alto $b$.
Así aporta
$$
                [b][b+v]-z^c[b-(c-v)][b]=[b][c].
$$
En total se realizan $(n+2)[b][c]$.

### Contactos

Antes y después de cada operación dejamos suficientes rectángulos ordinarios en todas las columnas.
Precisamente, separamos verticalmente las operaciones completas y las listas por al menos $3b$ filas.
En las columnas ajenas a la pareja usamos rectángulos ordinarios durante el intercambio.

Las celdas de la pareja no encuentran una marca mejor por arriba en la misma columna. Las marcas ordinarias están en su borde derecho y las de otra operación están al menos $3b$ filas por encima de la cima.
El único destino fuera de la propia columna va de la primera a la marca de índice cero, de suma menor que la esquina de la primera.
Si hay columna a la derecha de la pareja, sea $h\in\{1,\ldots,c\}$ la fila de su primera marca ordinaria por encima de la base cero.
Esta marca tiene abscisa $3b$.
Las demás marcas alcanzables fuera de la pareja tienen suma al menos $3b+h$.
En efecto, si están más a la derecha durante el intercambio tienen abscisa al menos $4b$ y ordenada positiva.
Y las posteriores a ese tramo están más arriba que el intercambio entero.
Esto protege las sumas de (2) si
$$
             h\ge v,\qquad
             h\equiv \gamma-\beta-b\pmod c,                         \tag{3}
$$
donde $\gamma$ es la etiqueta de la tercera columna antes del intercambio.
Si la pareja es la última no se exige (3).

En sentido contrario, las celdas ordinarias usan a lo sumo $c-1$ pasos verticales en su borde derecho.
Las únicas marcas del intercambio que distan horizontalmente menos de $b$ pasos desde el borde derecho de una columna a su izquierda están en la segunda línea de (2).
Desde las celdas ordinarias de la primera columna, todas esas marcas están o bien debajo de la celda o bien a altura $b$, por encima de su propia esquina de altura a lo sumo $b+s-c$.
Esto verifica los contactos.

## 4. Permutaciones y listas

Retomemos la hipótesis de IFC1.
Los incrementos (1) conservan la propiedad de que todas las diferencias de etiquetas sean múltiplos de $g$.
En (2) se tiene ahora $v=s-g$.

### Permutaciones

Probemos por inducción desde el extremo derecho que podemos intercambiar dos etiquetas vecinas.
Si son iguales, basta permutar los exteriores asociados a esas dos columnas.
Si la segunda columna del par es la última, ya tenemos la operación del §3.
En otro caso podemos por inducción permutar a voluntad las etiquetas de todo el sufijo que empieza en la segunda columna del par.

Si (3) falla para $\alpha,\beta,\gamma$, pongamos $t=(\gamma-\beta)\bmod c$.
Se tiene $h<s-g$ y $h\equiv t-g\bmod c$.
Como las diferencias de etiquetas son múltiplos de $g$ y $1\le h\le c$, resulta
$$
                                g<t<s.
$$
Hagamos entonces lo siguiente, permutando el sufijo por inducción cuando se indique.
$$
 \begin{aligned}
    (\alpha,\beta,\gamma)&\longrightarrow(\alpha,\gamma,\beta)
                       \longrightarrow(\gamma,\alpha,\beta)\\
                       &\longrightarrow(\gamma,\beta,\alpha)
                       \longrightarrow(\beta,\gamma,\alpha)
                       \longrightarrow(\beta,\alpha,\gamma).
 \end{aligned}
$$
Los pasos uno, tres y cinco intercambian en el sufijo.
En el segundo, el valor de $v$ es $s-t-g$ y $h=c-t-g$, luego (3) vale.
En el cuarto son $t-g$ y $s-g$, respectivamente, y de nuevo vale (3).
Esta inducción solo modifica las etiquetas que queremos intercambiar y requiere un número acotado de operaciones en función de $e$.
Por tanto se pueden realizar todas las permutaciones.

### Listas

Para cada lista permutamos los exteriores con sus etiquetas de modo que los incrementos de esa lista queden en orden no decreciente.
Antes de añadirla, elevamos las bases por múltiplos de $c$ hasta que sean no crecientes de izquierda a derecha con diferencias sucesivas menores que $c$.
Es posible eligiendo primero la de la derecha y luego en cada columna la primera altura permitida que alcanza a la de su vecina.
La base de la derecha se toma suficientemente alta para la separación del §3.

En cada columna asignada al exterior $j$ ponemos el rectángulo de altura $d+bv_j$ de (1), marcado en la esquina superior derecha, y lo omitimos si su altura es cero.
Sus celdas usan esa esquina. En efecto, al cruzar a la derecha la abscisa de la esquina aumenta $b$ y la cima de la columna baja menos de $c$ o sube.
La base a la derecha es a lo sumo la base de partida, por lo que en una fila del rectángulo, si a la derecha hay un rectángulo ordinario, será posterior.
En este caso el destino de la derecha queda todavía más alto que la cima del rectángulo de la lista en esa columna.
Las sumas de coordenadas de los destinos no disminuyen al avanzar a la derecha ni al subir.
También las capas horizontales del comienzo tienen esta propiedad.
Las separaciones por $3b$ filas se aplican desde el final de esas capas.
Una celda ordinaria que llega a una de estas listas no se beneficia del cruce a la derecha, porque el borde de la columna siguiente está a $b$ pasos.

### Elección de la reserva y terminación

La mayor altura usada, al acabar el procesamiento de todas las listas y antes del relleno final, es a lo sumo $D-Rc+C$ para cierta constante $C$ que solo depende de $e,b,c$.
En efecto, antes de cada operación o lista tomamos la menor altura posible para la base de referencia que supera la cima global anterior en al menos $3b$ filas.
Se gastan menos de $3b+c$ filas por esta decisión.
En los intercambios la pieza sube a lo sumo $b+c$ desde la referencia.
En una lista las diferencias de bases cuestan a lo sumo $(e-1)(c-1)$ filas y los incrementos a lo sumo $(e-1)b$.
Las bases $d$ de todas las listas, junto con las capas simples del comienzo, ya suman $D-Rc$.
El número de intercambios y de listas está acotado en función de $e$ por el procedimiento anterior.
Esto prueba la cota sin depender de la masa de ningún centro ajeno a la reserva.

Elijamos $R$ con $Rc\ge C+3b+c$.
En el instante final la etiqueta del exterior $j$ es
$$
                  jb+(D-Rc)+(e-j)b \equiv D+eb\pmod c
$$
por (1). En consecuencia en la columna $i$ se tiene
$$
                       Y_i\equiv D+(e-i)b\pmod c.
$$
Hay altura para completar con rectángulos ordinarios hasta el borde indicado y para mantener la separación tras la última operación.
Cualquier cruce entre rectángulos ordinarios está protegido por $c-1<b$.

Los rectángulos de las listas ya dan (1), con área total
$$
                       eb\sum_{\rm listas}d+b^2\binom e2 .
$$
Descontando además las capas del comienzo queda área $eRbc$.
Como (2) realiza tantos productos $[b][c]$ como indica su área dividida por $bc$, se usan exactamente los $eR$ productos reservados.
Se llega así al histograma de SCE, §2.
Esto prueba IFC1. $\square$

## 5. Control auxiliar

El [programa](control_intercambiar_fases_de_columnas.py) genera 60 tableros con hasta seis exteriores.
Las listas se forman agrupando parejas de exteriores y asignándolas a centros o rectas libres.
La reserva se toma del tamaño necesario para cada cálculo.
El objetivo se suma por rectas y las edades se calculan mediante las dos celdas sucesoras, sin usar la asignación del §3.

El [registro](intercambiar_fases_de_columnas.log) incluye 180 listas y 742 intercambios de etiquetas distintas.
En 24 ocasiones se usó el rodeo por la tercera columna.
Se comprobaron 2 623 132 celdas.
No hubo diferencias.
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_intercambiar_fases_de_columnas.py | diff - intercambiar_fases_de_columnas.log
~~~
