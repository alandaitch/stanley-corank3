# Reserva parcial de pulsos en una recta larga

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos, con las multiplicidades
como pesos de su simplificación. Fijemos una recta $A$.
Sus puntos son los centros. Sea $Q$ el conjunto de los $e\ge2$
exteriores, de pesos $b_i$, con masa $K$ y peso máximo $b$.
Sea $c\ge2$.

**Teorema candidato RPP1, a mano.** Supongamos que hay un
subconjunto $S\subseteq Q$ que contiene un exterior de peso uno,
cuya masa $W$ es divisible por $c$ y que cumple
$$
            W\ge2c,\qquad W\ge c+b\quad\text{si }b\ge c+2 .
$$
Si hay suficientes centros de peso $c$, el vector $h$ de
independientes de $N^*$ es una O-sucesión pura. La cantidad
suficiente solo depende de $K$. Se permiten pesos arbitrarios
en los demás centros.

Por ejemplo, sirven $c=3$ y pesos exteriores $1,1,2,2,2,2$,
tomando $W=6$, aunque tres no divide a la masa exterior.
El caso $S=Q$ ya está en [Pulsos con un divisor](PULSOS_CON_DIVISOR.md),
PDI. Aquí se reorganizan los productos de una parte de los
exteriores y se conserva el orden de los demás dentro de dos
zonas. Para los casos con $c=1$ o con todos los exteriores de peso
uno ya sirve [Pulsos](PULSOS_EN_LA_TIRA.md), PET.

## 2. Bandas que se mantienen y productos disponibles

Tomemos $W<K$, $b\ge2$ y pongamos
$$
     P=K-W,\qquad m=W/c,\qquad V=W-c,\qquad a=\max(b,c)-1 .
$$
En particular $a\ge1$. Elegimos un centro simple $p$.
Usamos el tablero de PET, §3, con la tira de ancho $K$ bajo la
escalera de los exteriores. El objetivo $q$ es el de (2) de PET.
La edad se mide hasta una marca avanzando arriba o a la derecha.
Escribimos $[d]=1+z+\cdots+z^{d-1}$ y $[0]=0$.

Reservamos, fuera de $p$, una cantidad $R$ de centros simples
de peso $c$, múltiplo de $W$ suficientemente grande en función
de $K$. Podemos hacerlo pues hay a lo sumo $\binom K2$ centros
no simples.

Marcamos toda la escalera y bajo ella ponemos las bandas de PET,
§5, para los $E$ centros no simples y las $F$ rectas libres,
que son las que no tienen centro. Las bandas llegan a su diagonal
de marcas dentro de cada rectángulo, sin necesidad de marcas
de arriba. Recordemos de PET y PDI que $E+F\le\binom K2$.
Estas bandas agregan $K(E+F)$ filas a las alturas de los propios
centros. En edades $j\ge1$ tienen un exceso sobre el objetivo
de sus rectas dado por
$$
       \Gamma_j=\sum_L\sum_{i\in L\cap Q}(b_i-j-1)_+\le K(E+F),
              \qquad \Gamma_j=0\quad(j\ge b-1).                    \tag{1}
$$
Se suman las rectas libres y las rectas distintas de $A$ de
los centros no simples.

Llamaremos ordinaria a una banda con toda la fila superior
marcada y ninguna otra marca. Su contribución a las edades en
ancho $u$ y alto $d$ es $u[d]$, siempre que los contactos por la
derecha respeten las edades propias de la banda.

### Cantidades

Si $b\ge c+2$ tomemos $M=8WK^4$. Si $b\le c+1$ tomemos $M=0$.
Pongamos
$$
                \beta=VM,\qquad T=M\left(cb+\binom c2\right).
$$
Elegimos un múltiplo $\lambda$ de $W$ al menos $\beta$, lo
bastante grande para que
$$
                        f=\lambda c-K(E+F)-3a\ge0.
$$
Podemos por ejemplo tomar el menor que cumple ambas cotas.
En la construcción habrá $f$ filas completas de marcas y tres
bandas protectoras de altura $a$. Así, del alto $Rc$ de la
reserva, después del suplemento del §2 y de esas filas y bandas,
queda un alto
$$
                            (R-\lambda)c .                        \tag{2}
$$
En todo ese alto conservaremos, en una zona de ancho $P$,
los rectángulos de los exteriores de $Q\setminus S$ en
$R-\lambda$ capas de altura $c$. En el resto, de ancho $W$,
se usan los productos que quedan.

## 3. Presupuesto del ancho $W$

Inicialmente hay $R$ copias de $[c][b_i]$ para cada exterior $i$.
Los rectángulos conservados dejan $R$ copias por exterior de $S$
y $\lambda$ por exterior del complemento.
De estas cantidades separamos las siguientes contribuciones.

* De un exterior de peso máximo tomamos $\beta$ copias de
  $[c][b]$, incluso si está fuera de $S$. Como en PDI las cambiamos
  por $\beta$ copias de $\sum_{i=0}^{c-1}[b+i]$.
  El exceso es $\beta\sum_{i=0}^{c-1}[i]$, pues
  $[b+i]-[i]=z^i[b]$.
* De un exterior de peso uno de $S$ quitamos
  $$
                     Z=K\lambda+\frac{\beta(c-1)}2
  $$
  copias de $[c]$. La cantidad es un múltiplo entero de $W$,
  pues $M$ es múltiplo de $2W$. Esto paga exactamente las
  $\lambda c$ filas gastadas del ancho total y el exceso de la
  transformación anterior, ya que
  $cZ=K\lambda c+\beta\binom c2$.
* Del mismo exterior de peso uno de $S$ reservamos además $HW$
  copias de $[c]$ para el primer tramo de la construcción y $T$
  copias para el segundo. Elegiremos $H$ suficientemente grande
  en función de $K$ antes de fijar $R$.

Se tienen las cantidades necesarias si $R\ge\beta+\lambda+Z+HW+T$.
El producto de cada exterior que aún queda tiene multiplicidad
divisible por $W$ y por tanto por $m$. Por cada $m$ copias de
$[c][b_i]$ usamos en el tercer tramo una banda de ancho $W$ y
altura $b_i$ partida en $m$ rectángulos de ancho $c$.
Marcamos sus esquinas superiores derechas.
Llamaremos $J$ a la altura total de esas bandas. Es múltiplo
de $c$ porque la cantidad de bandas por exterior es múltiplo de
$W/m=c$.

## 4. Disposición y contactos

Bajo las bandas de los centros no simples y rectas libres se
colocan las $f$ filas de marcas. Seguimos de arriba abajo.
En las zonas conservadas de ancho $P$ se repite en cada capa
de altura $c$ una misma partición por los anchos de los exteriores
de $Q\setminus S$, marcando las esquinas superiores derechas.

### Primera protección y primer tramo

La primera protección tiene altura $a$. En las primeras $W$
columnas se marcan todas sus celdas. Las últimas $P$ columnas
forman una sola banda ordinaria.
Debajo ponemos el primer tramo, con $H$ bandas ordinarias de
altura $c$ a la izquierda en ancho $W$ y los rectángulos conservados
a la derecha en ancho $P$.

La parte derecha obtiene sus propias edades. La primera protección
tiene edad $a-1$ en su última fila en esa parte. Salir por arriba
del primer tramo cuesta entonces al menos $a\ge b-1$ desde la
fila superior, suficiente para proteger los avances horizontales
en los rectángulos conservados. En la parte izquierda las bandas
ordinarias tienen sus filas superiores de marcas a las mismas
alturas que los rectángulos de la derecha. Cruzar hacia la derecha
no acorta sus edades. Haremos pulsos de PET2 en el primer tramo
solo en las primeras $c$ columnas, dejando ordinaria la última
columna de la zona de ancho $W$ porque $W\ge2c$.

### Segunda protección y segundo tramo

La segunda protección es ordinaria en todo el ancho, de altura $a$.
Ahora las zonas conservadas se ponen a la izquierda tanto en el
segundo como en el tercer tramo. El orden allí es el mismo en ambos.
Queda protegido su borde superior como en el primer tramo.

Si $M=0$ se omite el segundo tramo. Si $M>0$, este tramo tiene
altura $T$, múltiplo de $c$. A la derecha de los $P$ sitios
conservados ponemos una franja de ancho $c$ con una marca en
el extremo derecho de cada fila. Esto usa las $T$ copias
reservadas de $[c]$.

En las últimas $V$ columnas colocamos, en orden de altura
creciente en sentido amplio, $M$ bandas ordinarias de cada altura
$b,b+1,\ldots,b+c-1$. Su altura total es precisamente $T$ y
su aporte es el de las $\beta$ copias transformadas del §3.
La franja contigua de ancho $c$ conserva sus edades horizontales,
pues antes de alcanzar otra columna más a la derecha se llega
a una marca. En particular se puede pulsar en ancho $V$
sin afectar el resto del tramo.

### Tercer tramo y salida

El tercer tramo tiene altura $J$. A la derecha de los rectángulos
conservados colocamos las bandas del §3 con las divisiones
comunes de ancho $c$. Si no hubo segundo tramo, la segunda
protección da un coste de salida superior de al menos $a\ge c-1$
desde la fila superior del tercer tramo. Si hubo segundo tramo,
en la primera franja de ancho $c$ los extremos derechos coinciden
con las marcas de la franja de encima. Allí cada celda de la fila
superior tiene ya su marca a la derecha antes de que pueda ahorrar
pasos subiendo. En las últimas $V$ columnas la banda ordinaria de
altura $b+c-1$ del segundo tramo da la protección suficiente.
No se toca esa última banda al hacer los pulsos.

En ambos tramos una celda conservada que intente cruzar hacia
la derecha tiene primero que llegar al extremo derecho de la
parte conservada. Allí su edad propia es a lo sumo $c-1$.
Cruzando se necesitan al menos $c$ pasos desde ese extremo,
pues la primera marca que puede encontrarse está al menos $c-1$
columnas después de la entrada. Si se sube antes a la segunda
protección, ya se aplica la cota vertical.
Así se mantienen las edades de los rectángulos conservados.

La altura de los tres tramos suma $Hc+T+J=(R-\lambda)c$ por
el balance de áreas del §3. Para verlo, los productos que
quedaban para el ancho $W$ antes de las modificaciones tenían
área $WRc+P\lambda c$. El cambio de área es $-K\lambda c$ y
por tanto queda $W(R-\lambda)c$.

Para terminar, colocamos la tercera protección ordinaria de
ancho $K$ y altura $a$. Debajo se ponen las bandas de los
centros simples restantes distintos de $p$, cada una de altura
igual al peso del centro y con los $e$ anchos $b_i$ en un mismo
orden. Marcamos las esquinas superiores derechas. Se aplica la
protección de $a\ge b-1$ como al principio del §4.

## 5. Ajuste entero

Sea $v$ el histograma de la construcción antes de los pulsos.
Para $j\ge1$ las únicas diferencias vienen de (1), de los cambios
del §3 y de las protecciones. Son
$$
 q_j-v_j=Z\mathbf 1_{j<c}
          -\beta(c-1-j)_+
          -\Gamma_j-(P+2K)\mathbf 1_{j<a}.                         \tag{3}
$$
En particular el lado derecho no depende de $H,R$ y está acotado
solo en función de $K$.

Si $b\ge c+2$, en los índices $c\le j\le b-2$ la diferencia es
$-\Gamma_j-P-2K$. En el segundo tramo usamos pulsos negativos
de PET2 sobre las $M$ bandas ordinarias de altura $b$ y ancho $V$.
Se admite $j\le V-2$ porque $V\ge b$.
La cantidad de pulsos es a lo sumo $b(K(E+F)+3K)$, por lo que
alcanzan las $M$ bandas incluso dejando la primera ordinaria.
En efecto $2b(K(E+F)+3K)+1\le8WK^4$ por $K\ge2$ y (1).
Se reparte un pulso por cada unidad de diferencia.
La última fila de cada pulso negativo tiene edades $b-1$ y
protege al siguiente.
Si $b\le c+1$ no hay índices de este intervalo.
En ambos casos ya coinciden las frecuencias desde $c$.

Por último usamos $H$ al menos
$2+2\sum_{j=1}^{c-1}|q_j-v_j|$. Podemos elegir una cota común
en función de $K$ por (3), antes de fijar $R$.
En el primer tramo hacemos los pulsos positivos en orden de
índices no crecientes bajo las filas de marcas, dejamos una banda
ordinaria y hacemos los negativos. La condición $j\le W-2$
se sigue de $j<c$ y $W\ge2c$. Las dos decisiones sobre $H,R$
pueden tomarse uniformemente para todos los datos con masa
exterior $K$ porque las cotas usadas solo dependen de ella.

PET2 ajusta así todas las edades positivas sin acortar las otras.
El área determina la cantidad de marcas y obtenemos el objetivo
completo. Esto prueba RPP1. $\square$

## 6. Control auxiliar

El [programa](control_reserva_parcial_de_pulsos.py) usa el módulo
[de PET](control_pulsos_en_la_tira.py).
Ensaya ocho tableros, siete con $c$ que no divide a $K$.
Usa valores de $M$ ajustados a la cantidad de pulsos necesaria
en cada caso, manteniendo la divisibilidad y las protecciones.
Se recalculan las edades de todas las celdas por vecindad y
se comparan los histogramas finales con las sumas de términos de
las transversales. Se ensayaron 8659 pulsos en los primeros tramos
y 74 en los segundos, con 2 877 529 celdas en total.

El [registro](reserva_parcial_de_pulsos.log) se reproduce con
Python 3.12 y aserciones activas.

~~~sh
python3 -B control_reserva_parcial_de_pulsos.py | diff - reserva_parcial_de_pulsos.log
~~~
