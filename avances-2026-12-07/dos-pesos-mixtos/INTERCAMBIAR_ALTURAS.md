# Intercambiar alturas cuando el peso exterior es común

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. En su simplificación
los pesos son las multiplicidades. Fijemos una recta $A$. Llamemos
centros a sus puntos y exteriores a los demás.

**Teorema candidato IAL1, a mano.** Para cualesquiera enteros
$e,b,c\ge1$, si los $e$ exteriores tienen peso común $b$ y hay
suficientes centros de peso $c$, el vector $h$ de independientes
de $N^*$ es una O-sucesión pura. La cantidad suficiente depende
solo de $e,b,c$. No se restringen los pesos de los demás centros
ni el número de caídas.

Para $c\ge b$ sirve [Quitar descensos](QUITAR_DESCENSOS_DE_UNA_UNIDAD.md),
QDU1. Para $c\mid b$ sirve
[Sincronizar columnas](SINCRONIZAR_COLUMNAS_EXTERIORES.md), SCE1.
Probamos el resto sin restricciones aritméticas adicionales.

## 2. Una diagonal en las dos últimas columnas

Usamos el tablero y las listas de
[Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md), IFC, §2.
Supongamos $1<c<b$. Hay $e$ columnas de ancho $b$. Escribimos
$Y_i$ para la altura actual y $\lambda_i=ib+Y_i\bmod c$ para su
etiqueta, con índices desde uno. La edad de una celda es la menor
distancia a una marca avanzando arriba o a la derecha.
Un rectángulo ordinario tiene ancho $b$, altura $c$ y solo lleva
marcada la esquina superior derecha. Aporta $R=[b][c]$, con
$[p]=1+\cdots+z^{p-1}$ para $p\ge1$ y $[0]=0$.

En las dos últimas columnas IFC, §3 permite siempre intercambiar
las etiquetas. Vamos a intercambiar también los residuos de las
alturas. Esta segunda operación manda
$$
                     (\alpha,\beta)\longmapsto(\beta-b,\alpha+b) .    \tag{1}
$$
Como en IFC mantenemos al menos $3b$ filas ordinarias entre
operaciones o listas sucesivas y usamos rectángulos ordinarios
en las demás columnas durante la operación.

Pongamos
$$
 s=(\alpha-\beta)\bmod c,\qquad V=b+s=kc+u,\qquad 0\le u<c ,
$$
con el residuo $s$ también entre cero y $c-1$. Si $u=0$, (1)
es la identidad y no hacemos nada. En otro caso sean $U=kc$
y $w=c-s$. Se tiene $k\ge1$ y $1\le w\le c$.

La primera de las dos columnas ocupa las abscisas $1-b,\ldots,0$
y la segunda $1,\ldots,b$. Las filas van desde la siguiente a la base
hasta la cima. Usemos estas alturas, hasta una traslación común.

| Columna | Base | Cima |
|---|---:|---:|
| Izquierda | $V-c$ | $U$ |
| Derecha | $0$ | $V$ |

Se puede llegar a esas bases con rectángulos ordinarios, pues la
diferencia de alturas es $b+s$ módulo $c$. Las cimas dan (1)
porque son congruentes con las bases en orden inverso.
Las marcas son
$$
       (b,V),\qquad (p_j,V-p_j),\quad
           p_j=u+jc,\quad 0\le j<k.                                 \tag{2}
$$
La última abscisa de la diagonal es $V-c=b-w$.

### Contactos

La diagonal tiene suma de coordenadas $V$. Toda celda de la
izquierda alcanza su primera marca y la usa. La esquina ordinaria
siguiente en esa columna tiene suma $U+c>V$.
A la derecha toda celda alcanza la esquina propia $(b,V)$ y usa
la diagonal cuando la alcanza. La esquina ordinaria siguiente está
más arriba. Las dos bases son decrecientes de izquierda a derecha,
así que las marcas ordinarias previas son inalcanzables.
Las operaciones siguientes distan al menos $3b$ filas y las edades
dentro de la pieza son menores que $3b$, pues ambas alturas son
menores que $2b$ y la izquierda llega a la diagonal en menos
de $b+c$ pasos.

Las celdas ordinarias de las columnas anteriores a la pareja usan
en su borde derecho a lo sumo $c-1$ pasos verticales. Las marcas
de (2) están a más de $b$ pasos horizontales desde ese borde.
Para las celdas ordinarias previas de la pareja basta observar que
las dos esquinas de base tienen sumas $V-c$ y $b$, ambas a lo sumo
$V$. Las ordinarias posteriores no alcanzan las marcas propias en
su columna. Tampoco las colocadas sobre la parte izquierda pueden
usar la diagonal, que acaba a altura $U$ como máximo. Cruzar hasta
$(b,V)$ cuesta al menos $b$ pasos desde su borde. Quedan así
verificados los contactos en ambos sentidos.

### Histograma

La columna izquierda aporta $z^u[b][c-u]$.
En la derecha separamos los intervalos que acaban en $p_j$, de
anchos $w_0=u$ y $w_j=c$ para $1\le j<k$, y el intervalo final de
ancho $w$. En un intervalo que acaba en $p_j$ se usa su marca
hasta la altura $V-p_j$ y por encima se usa $(b,V)$. Esto da
$$
         [w_j]\big([V-p_j]+z^{b-p_j}[p_j]\big)
                    =[w_j]\big([b]+z^{b-p_j}[s]\big).
$$
El último intervalo da $[w][V]=[w]([b]+z^b[s])$.
Como los intervalos anteriores ocupan las primeras $b-w$ abscisas,
$$
             \sum_{j=0}^{k-1} z^{b-p_j}[w_j]+z^b[w]
                       =z^w[b-w]+z^b[w]=z^w[b].
$$
La columna derecha aporta por tanto
$$
         [b]\big([u]+(k-1)[c]+[w]+z^w[s]\big)=[b]\big([u]+k[c]\big).
$$
Con la izquierda se obtiene exactamente $(k+1)R$.
La pareja subió en total $(c-u)+V=(k+1)c$ filas sumando las dos
columnas, de acuerdo con esta cuenta.

## 3. Redistribución de residuos

Sea $g=\gcd(b,c)$. En un sufijo de al menos dos columnas, todas
con etiquetas en una misma clase módulo $g$, podemos alcanzar
cualquier lista de etiquetas en esa clase con la misma suma
módulo $c$. El número de operaciones se acota en función de
$e,b,c$.

En el último par, intercambiamos primero las etiquetas por
IFC, §3 y aplicamos luego (1). Resulta
$$
                         (\alpha-b,\beta+b).
$$
Esto permite fijar la primera etiqueta, pues restar $b$ recorre
toda su clase módulo $g$. La segunda queda determinada por la suma.

En un sufijo más largo supongamos probado el resultado en el sufijo
que empieza una columna después. Para restar $b$ a la primera
etiqueta $\alpha$, ponemos la segunda en $\alpha-b$ por la hipótesis
inductiva. Podemos compensar el cambio en la tercera para preservar
la suma. Ahora intercambiamos las dos primeras etiquetas por IFC, §3.
En efecto, su diferencia tiene residuo $s=b\bmod c$ y el valor $v$
de ese intercambio es cero. No hay condición sobre la tercera.
Si $c\mid b$ ya estaban todos los residuos fijados.

Repetimos a lo sumo $c/g-1$ veces para fijar la primera etiqueta y
aplicamos la hipótesis inductiva una última vez al resto.
Esto prueba la afirmación y la cota por inducción.

## 4. Aplicación al tablero

Elegimos como pivote un centro simple y reservamos $M$ centros
simples de peso $c$ distintos de él, como en IFC, §2. Bastan
$M+1+\binom e2$ centros de ese peso.
Sea $D$ la masa de todos los centros salvo el pivote.
Las alturas finales deben ser
$$
                          H_i=D+(e-i)b.
$$
Usamos la contribución de los centros simples de fuera de la
reserva y distintos del pivote en las capas iniciales de IFC.
Para cada lista de base $d$ ordenamos libremente sus incrementos
en orden no decreciente de izquierda a derecha. Colocamos los
rectángulos de altura $d+bv$ para cada incremento $v$ siguiendo
IFC, §4. En particular, las bases se eligen no crecientes con
diferencias sucesivas menores que $c$. La verificación de
contactos solo usa este orden y esas diferencias.

Una vez colocadas todas las listas, cada $Y_i$ es congruente con
$D$ módulo $g$, pues la suma de alturas iniciales y de las bases
$d$ es $D-Mc$. Las etiquetas están entonces en la clase de $D$
módulo $g$. Además la suma de alturas es congruente módulo $c$
con $eD+\binom e2 b$, ya que los incrementos totales cuentan
una vez cada pareja de exteriores. Es la suma de los $H_i$.
Por tanto la lista constante de etiquetas $D+eb$ tiene la misma
suma módulo $c$ que la lista actual. La alcanzamos por el §3.
Si $e=1$ la igualdad de sumas ya basta. Queda $Y_i\equiv H_i\bmod c$
en cada columna.

El argumento de reserva del §4 de IFC se aplica sin cambio de
fondo. En cada operación de (1) la base derecha se puede elegir
a menos de $3b+c$ filas sobre la cima máxima anterior, respetando
la separación. La nueva cima máxima sube a lo sumo $b+c$ desde
esa base. Las demás columnas solo necesitan llenarse durante
la separación y se pueden dejar a la espera del próximo ajuste.
Las listas y los intercambios de IFC tienen las cotas allí dadas.
Por la cota del §3, las cimas quedan por debajo de
$D-Mc+C(e,b,c)$ para una constante independiente de las masas de
los centros ajenos a la reserva. Elegimos $M$ con
$Mc\ge C(e,b,c)+3b+c$ y completamos hasta los $H_i$ con
rectángulos ordinarios.

Tras descontar las capas iniciales y las listas, el área que
resta equivale exactamente a $eM$ rectángulos ordinarios por
la cuenta de IFC. Los dos tipos de intercambio emplean el
número de productos $[b][c]$ dado por su área dividida por $bc$.
Se alcanza el histograma de SCE, §2 y con ello IAL1. $\square$

## 5. Control auxiliar

El [programa](control_intercambiar_alturas.py) adapta el de IFC.
Se construyeron 76 tableros con hasta seis exteriores y 180
listas. La redistribución final usó 667 intercambios directos
de IFC y 327 diagonales del §2. En 3 691 914 celdas se calcularon
las edades por sucesoras y el histograma se comparó con la suma
por rectas, sin diferencias.

Se reproduce el [registro](intercambiar_alturas.log) con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_intercambiar_alturas.py | diff - intercambiar_alturas.log
~~~
