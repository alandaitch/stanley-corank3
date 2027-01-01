# Pulsos de ancho arbitrario en una tira

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En un tablero rectangular la edad es el menor número de pasos
arriba o a la derecha hasta una marca. El histograma $q$ cuenta
las edades por coeficientes. Sean $[t]=1+z+\dots+z^{t-1}$,
$R_t=[a][t]$ y
$$
 E_{a,D}=\{q\in\mathbb R^{D+1}:q_j=(j+1)q_0\quad (0\le j<a)\}.
$$
Usamos bloques de ancho $Ma$. Requerimos edad máxima a lo sumo
$D$, histograma en $E_{a,D}$ y edad en la fila superior a lo sumo
$a-1$. Los empates equivalen a que los triángulos de predecesoras
de las marcas a distancia menor que $a$ sean internos y disjuntos,
por [Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB. Se pueden apilar
bloques sumando los histogramas. Desde una fila superior se
requieren al menos $a$ pasos para usar una marca de arriba.
La banda ordinaria de altura $t\ge a$ marca en la fila superior
el extremo derecho de cada intervalo de ancho $a$.
Su histograma es $MR_t$.

**Lema candidato PLAR1.** Para cada entero $a\ge2$ hay una constante
$C(a)$ con la siguiente propiedad. Sean
$$
 a\le l\le b,\qquad D=a+b-2,\qquad
             M\ge\max\{C(a)l,\ \lfloor b/a\rfloor+1\}.
$$
Todo funcional real $w$ no positivo sobre los histogramas de los
bloques y nulo en $R_l+R_b$ se anula en $E_{a,D}$.
Si se sabe de entrada que $w(R_a)=w(R_b)=0$ basta
$M\ge\max\{C(a)a,\lfloor b/a\rfloor+1\}$.

Lo importante es que $b$ solo exige ancho estrictamente mayor
que $b$. No hay condiciones de congruencia sobre $l,b$.
Se adapta [Pulsos de ternas](PULSOS_DE_TERNAS.md), PTNA.
La novedad para anular $w(R_a)$ es comparar dos recortes
distintos en los §§4 y 5. No usamos los certificados de PTNA.

Escribimos $W_i=w(R_i)$ para $a\le i\le b$.
Por las bandas ordinarias $W_i\le0$ y $W_l=W_b=0$.

## 2. Las alturas múltiplos

Se tiene
$$
                    W_{ia}=iW_a\qquad (1\le ia\le b).               \tag{1}
$$
Usamos solo extremos derechos de intervalos de ancho $a$.
Si ese extremo tiene edad $v$, las otras edades del intervalo
son $v+1,\dots,v+a-1$ contando hacia la izquierda.
Leyendo las filas $t$ hacia abajo, el extremo sin marca cumple
$$
            v(t)=\min\{v(t-1)+1,\ v'(t)+a\},                        \tag{2}
$$
donde $v'$ corresponde al intervalo de la derecha.
Se omite ese término cuando no existe.

Todo período vertical de esta clase con por lo menos una marca
por intervalo, saltos entre sus marcas de al menos $a$ y $v<b$
tiene histograma de valor no positivo si $b>a$.
En efecto, se entra desde una fila de marcas ordinarias de
derecha a izquierda, eligiendo para cada intervalo una primera
marca del período suficientemente tardía. Se llega a ella por
saltos de $a,a+1$, lo que permite toda distancia suficientemente
grande. Hasta entonces la vía vertical da $v\le a$. Desde la marca
elegida vale (2) con la derecha ya periódica. Se sale en orden
inverso, desde una última marca de cada intervalo hasta una fila
común de marcas por los mismos saltos, y se termina con $a-1$
filas vacías. La entrada y la salida tienen costo acotado al
aumentar la cantidad de períodos centrales. Basta dividir por
esa cantidad y pasar al límite.

Para $1\le j\le\lfloor b/a\rfloor-1$ usamos períodos de alto
$2b$. En los $j+1$ intervalos de la izquierda damos índices
$h=0,\dots,j$ de derecha a izquierda. En los restantes, al menos
uno, marcamos $t=0,b$. En el cero marcamos $b-a,b$. Sus listas de
edades de borde en las dos mitades son
$$
               (a,\dots,b-1,0,\dots,a-1),\quad (0,\dots,b-1).
$$
Para $1\le h\le j$ hay dos elecciones, la misma en todos ellos.

* En el signo positivo se marcan $2b-ah,2b-a$, sin duplicación.
  Las listas son
  $$
    (a,\dots,b-1,ah,\dots,ah+a-1),\quad
    (ah,\dots,b-1,0,\dots,ah-a-1,0,\dots,a-1).
  $$
* En el negativo se marcan $b-ah-a,b$ y, si $h=1$, también
  $b-a$. Las listas son
  $$
    (ah+a,\dots,b-1,0,\dots,ah-1,ah-a,\dots,ah-1),\quad
    (0,\dots,b-1).
  $$

Los intervalos invertidos son vacíos. Las listas se verifican
en (2) de derecha a izquierda. En el signo positivo se comienza
en $a$ por la última edad anterior. En $b-a,b$ se toma la derecha.
En el negativo el inicio usa la derecha o una marca y en $b-a$
se usa la derecha o la marca adicional. En los tramos crecientes
se permite el incremento unitario, pues en cada reinicio de la
derecha el valor listado es a lo sumo el nuevo valor derecho
más $a$. Los saltos propios son al menos $a$.
El cambio del intervalo $h$ respecto de dos bandas de altura $b$
es $\pm(z^{ah}-z^{ah-a})R_a$. Se obtienen así
$2MR_b\pm(z^{aj}-1)R_a$. Esto prueba (1) por diferencias.

## 3. Cotas en un número fijo de edades

Para todo $t\ge a$ fijo con $t\le b$, escribamos $D_t=t+a-2$.
Por [Interior de rectángulos](INTERIOR_DE_RECTANGULOS_FINITOS.md),
ICRF1, hay una lista finita de cuadrados de lado común $P$
múltiplo de $a$, con marco regular tan grueso como se quiera,
en edad máxima $D_t$, cuyos histogramas $Q$ tienen $R_t$ en el
interior de su cono en $E_{a,D_t}$. Tomamos marco mayor que
$2D_t$. En una fila horizontal ponemos $\lfloor Ma/P\rfloor$
copias de cualquiera de ellos. El sobrante se llena con cuadrados
ordinarios de lado $a$. No cambian las edades por el marco regular
con la misma fase. Se tiene un bloque, cuya última fila por
arriba es ordinaria. Si $Ma\ge P$ resulta
$$
                  w(Q)\le \frac{O_{a,t}(1)}{M}(-W_a).              \tag{3}
$$
En efecto el número de cuadrados de relleno es acotado.

Cuando $W_t=0$, para $M$ suficientemente grande en función
de $a,t$ se sigue que $w$ se anula en $E_{a,D_t}$.
Si no, normalizando a norma uno en ese espacio, una subsucesión
para $M$ creciente daría un funcional no nulo, nulo en $R_t$
y no positivo en los $Q$, imposible por interioridad.
Si $W_a=0$ esto ya se sigue para $Ma\ge P$.

Fijemos un múltiplo $t_0$ de $a$ suficientemente grande, por
ejemplo $t_0=10a^2$. Si $b\ge t_0$ y $W_a=-1$, la restricción
de $w$ a $E_{a,D_{t_0}}$ tiene norma acotada en función de $a$
para $Ma\ge P$. Si las normas crecieran sin cota, la misma
normalización y (3) darían la misma contradicción, pues
$W_{t_0}=-t_0/a$ por (1). Podemos escoger los coeficientes de
$w$ con $w_j=0$ para $1\le j<a$, sumando a $w_0$ los términos
correspondientes según los empates. Así quedan acotados todos
los coeficientes hasta $D_{t_0}$ con esa normalización.

## 4. Dos rectángulos recortados

Supongamos $l\ge t_0$, $W_a=-1$ y $l=qa+r$ con $0<r<a$.
Si $r=0$, (1) ya contradice $W_l=0$.
Para $0\le x\le a+b$ pongamos
$$
               F(x)=\sum_{j=0}^{x-2}(x-1-j)w_j .
$$
Entonces $W_t=F(a+t)-F(a)-F(t)$ y
$$
           F(ia)=iF(a)-\binom i2\quad(1\le i\le q+1).             \tag{4}
$$

Consideremos un rectángulo de ancho $p$ y alto $h$ con una marca
en la esquina superior derecha. Descontamos las $u$ columnas
iniciales en las $v$ filas inferiores. Las celdas restantes
conservan sus distancias a la esquina. Su valor en $w$ es
$$
 F(p+h-u)+F(p+h-v)-F(p+h-u-v)-F(p)-F(h).                           \tag{5}
$$
En efecto su histograma es $[p][h]-z^{p+h-u-v}[u][v]$.
Se desarrolla con denominador $(1-z)^2$ desde las edades altas.
No se necesita $F(p+h)$ para aplicar la fórmula.

Usaremos los siguientes parámetros.
$$
\begin{array}{c|cccc}
 &p&h&u&v\\ \hline
 1&2a&qa-r&a-r&a-r\\
 2&a&(q-1)a&r&a-r
\end{array}
$$
En los dos casos el mayor argumento en (5) es a lo sumo
$(q+1)a\le a+b$. Afirmamos que (5) es a lo sumo $O_a(l)$.

### Colocación

Usamos las primeras $a+p$ columnas a la izquierda.
A su derecha quedan intervalos de ancho $a$ ordinarios.
En el ancho izquierdo ponemos copias de altura $2l$, una sobre
otra. Coordenadas locales desde uno, con $y$ hacia arriba.
El rectángulo es
$$
                   [a+1,a+p]\times[a+1,H],\qquad H=a+h .
$$
Se marca $(a+p,H)$ y también $(a+u,a+v)$.
La segunda marca quita exactamente la esquina de (5).
En el ancho $a$ de la izquierda, por encima de $a+v$ hasta $H$,
se ponen alturas $a,a+1$ con una marca en cada extremo superior
derecho. Encima de $H$ en todo el ancho izquierdo se usan las
mismas alturas con intervalos de ancho $a$.
Se puede terminar en una altura $a$. Hay espacio pues $h-v$
y $2l-H-a$ son al menos $a(a-1)$ y todo entero desde ese valor
es suma de $a,a+1$.

En los intervalos a la derecha del ancho izquierdo las marcas
son cada $l$ filas, en las ordenadas locales $a,a+l$.
Las primeras marcas del intervalo inmediato a la derecha están
en $x=2a+p$. La de ordenada $a$ cubre la parte de abajo que
queda a la derecha de $a+u$ hasta $a+p$. La de ordenada $a+l$
no acorta las edades del rectángulo, pues $h\le l$.
Por arriba las marcas nuevas tienen suma de coordenadas al menos
$2a+H+a\ge a+p+H$ si son alcanzables desde el rectángulo.
Por la izquierda no se puede salir. Por tanto se obtiene (5).

Las demás celdas en el ancho izquierdo tienen edad menor que
$4a$ por las marcas indicadas. En particular a la izquierda y
debajo de la marca de recorte sirve esa misma marca.
Los triángulos iniciales son internos y disjuntos. En la parte
inferior la marca de recorte dista horizontalmente más de $a$
de la primera de la derecha, y verticalmente al menos $a$ de
las que la siguen en la parte izquierda. Las marcas del relleno
a su izquierda distan horizontalmente al menos $a$ de la marca
alta. El resto usa rectángulos separados. Las últimas filas
del ancho izquierdo tienen edades superiores a lo sumo $a-1$.

Para obtener un bloque finito repetimos $N$ veces y agregamos
$a$ filas arriba. En los intervalos de la derecha se cierra
así el último salto de $l$, con una sola banda inicial de
altura $a$ abajo. A la izquierda se agrega una altura $a$
ordinaria. No se acortan las edades del ancho izquierdo al
apilar, por el costo de cruzar por arriba y porque las marcas
de la derecha ya se contaron. Al dividir por $N$ la contribución
de la derecha tiende a cero por $W_l=0$. Las celdas auxiliares
del ancho izquierdo son $O_a(l)$ y sus edades tienen coeficientes
acotados por el §3. Esto prueba la afirmación sobre (5).

### Cancelación

De la primera fila de la tabla se deduce
$$
          2F((q+1)a)-F(l)-F(2a)-F(qa-r)\le O_a(l).
$$
De la segunda,
$$
         F(qa-r)+F(l-a)-F(a)-2F((q-1)a)\le O_a(l).
$$
Sumando se cancela $F(qa-r)$. Por (4) la diferencia
$F((q+1)a)-F((q-1)a)$ es $O_a(l)$. Resulta
$$
                     W_{l-a}\ge -O_a(l).                            \tag{6}
$$

## 5. Una pérdida por intervalo

Si $l<t_0$, el §3 aplicado a $t=l$ da $W_a=0$ tomando $M$
suficientemente grande según $a$, pues hay finitos $l$.
En los demás casos en que $W_a<0$ lo normalizamos a $-1$
y vale (6). En el intervalo extremo derecho usamos un período
$2l-a$ con saltos $l-a,l$ y marca inicial en cero.
En el siguiente a la izquierda las edades de borde son
$$
                    (a,\dots,l-1,\ 0,\dots,l-1).
$$
Se marca solo el cero. El comienzo de la lista usa la marca de
la derecha y al llegar al cero propio coincide con la otra marca
de la derecha. En cada intervalo siguiente retrasamos la lista
anterior $l-a$ posiciones cíclicas. El comienzo de la nueva
lista cae en el cero anterior. Cuando la lista anterior reinicia
en $a$ la nueva tiene edad $a$. Así se cumple (2), pues entre
reinicios la derecha aumenta en uno.
Se tienen saltos propios de al menos $a$.
Por el §2 el valor del período satisface
$$
              0\ge W_{l-a}+W_l+(M-1)(2W_l-W_a)
                        =W_{l-a}+M-1 .
$$
Esto contradice (6) para $M\ge C(a)l$ con $C(a)$ suficientemente
grande. Queda probado $W_a=0$.

## 6. El resto de las edades

Ahora $W_{ia}=0$ para $ia\le b$. Si $b\le t_0$ basta el §3 para
$t=b$. Si $b>t_0$ aplicamos el §3 para $t=t_0$.
En ambos casos se aumenta $C(a)$ para los finitos lados necesarios.
Seguimos con el segundo caso. En la representación del §3 los
coeficientes de $w$ hasta $a+t_0-2$ se anulan.

Procedemos en grupos de $a$ alturas desde $t_0+1$, truncando
el último grupo al llegar a $b$. Supongamos que ya se anulan
los coeficientes hasta $J_0=a+t-2$ con $t$ múltiplo de $a$.
Sea $J=a+\min(t+a,b)-2$. Para $J_0<s\le J$ tenemos
$$
           F(s+2)=W_{s+2-a}\le0,\qquad F(J+2)=0,                   \tag{7}
$$
pues $s+2-a\le J_0+2$ y el último índice de altura es múltiplo
de $a$ o bien $b$. Deduciremos en orden descendente que todos
los valores de (7) son cero.

Para $J_0+2\le s\le J$ se puede usar un bloque que, salvo edades
hasta $J_0$, consiste en el rectángulo recortado de (5) con
$$
                  p=a+1,\quad h=s-a+2,\quad u=v=1 .
$$
En efecto, en el ancho $3a$ del extremo derecho ponemos con
$H=s+2$ las marcas
$$
               (a,a+1),\quad(2a,a+1),\quad(3a,a),\quad(3a,H).
$$
El rectángulo va de $2a$ a $3a$ y de $a+1$ a $H$.
La primera celda inferior izquierda queda marcada.
En el ancho $2a-1$ de la izquierda de ese rectángulo rellenamos
desde la fila $a+2$ hasta $H$ con alturas $a+1,a+2$, marcando
en coordenadas locales $(a,a)$ y la esquina superior derecha,
por [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), §2.
Hay suficiente alto porque $H-a-1\ge a(a+1)$.
Sobre el ancho $3a$ ponemos una banda ordinaria de altura $a+1$.
El ancho restante a la izquierda se completa con intervalos
de ancho $a$ y alturas $a,a+1$ hasta la misma altura total.

Los triángulos de las cuatro marcas son internos y disjuntos
por diferencias de al menos $a$ en alguna coordenada.
Los demás se mantienen en sus propios rectángulos.
Fuera del rectángulo alto las edades son a lo sumo $2a$
por las marcas indicadas. Dentro, salvo en la celda recortada,
se usa $(3a,H)$, pues la primera marca alcanzable de la banda
superior tiene suma al menos $2a+H+a+1$.
La edad máxima es $s$. El valor de este bloque por (5) es
$$
              2F(s+2)-F(s+1)-F(p)-F(h)\le0 .
$$
Como $p,h\le J_0+2$, los dos últimos términos son cero.
Si $F(s+2)=0$ resulta $F(s+1)\ge0$, que con (7) da la igualdad.
Se termina así el descenso. Por diferencias sucesivas se anulan
los coeficientes hasta $J$, como se quería.
Esto completa PLAR1. $\square$

## 7. Control auxiliar

El [programa](control_pulsos_de_ancho_arbitrario.py) verifica
las edades en períodos y bloques de los §§2, 4, 5 y 6,
y comprueba la cancelación con coeficientes enteros.
Los intervalos exactos se dan en el programa y los recuentos
en el [registro](pulsos_de_ancho_arbitrario.log).
El programa no interviene en la demostración. Se reproduce con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_pulsos_de_ancho_arbitrario.py | diff - pulsos_de_ancho_arbitrario.log
~~~
