# Reparto de los triples borrados y cortes prescritos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado e idea

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos. Las clases paralelas tienen tamaños uno, dos o tres. En la
simplificación una recta $A$ contiene los $p\ge3$ triples. Supongamos que
fuera de $A$ hay al menos dos dobles y que la masa exterior es al menos
43. Sean $r$ el rango del dual y $h$ el vector de su complejo de
independencia. Si $h_{r-2}\ge h_{r-3}$, entonces $h$ es una O-sucesión pura.

Borramos todos los triples salvo uno. Para reconstruir el vector pedido
bastará resolver un tablero de un triple con ciertos cortes prescritos.
Cada uno de esos cortes permite insertar un grupo largo en la escalera
siguiente. La selección del triple que se conserva puede depender de las
incidencias. Los §§2 a 4 valen también para masa exterior menor que 43.

Podemos suponer que toda recta deja fuera al menos seis puntos de la
simplificación por el [resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
En $A$ hay además $b$ dobles y $g$ unitarios. Fuera de $A$ hay $a\ge2$
dobles y $X$ unitarios, con
$$
                         s=X+2a,\qquad X+a\ge6 .
$$
Para una recta distinta de $A$, sea $q$ el peso de su punto sobre $A$,
o cero si no tiene ninguno. Sean $u,z$ sus cantidades de unitarios y
dobles exteriores y $l=u+2z$ la masa exterior. Defina
$$
 c=(l+q-4)_+,\quad C=\sum c,\quad c'=c-z[q=3].
$$
Las sumas incluyen las rectas de dos puntos. El corte de $A$ consume
$3p+2b+g-4$ del presupuesto de
[Tres pesos](TRES_PESOS_DOS_CAIDAS.md), §2. Por tanto
$$
 C\le s,\qquad \sum c'=C-pa\le X-(p-2)a=:S.                       \tag{1}
$$
Los $c'$ son no negativos, pues $c'=u+z-1$ para $q=3$. En particular
$X\ge(p-2)a\ge a$. Para cada centro de $A$, sus grupos son los
exteriores en cada una de sus rectas distintas de $A$. Forman una
partición de masa $s$.

## 2. Un triple conservado

Elija un triple de $A$ y borre los otros $d=p-1$, incluidas todas sus
copias. El núcleo $N_0$ que queda tiene rango tres. Si todos los
exteriores estuvieran alineados con el triple conservado, la recta
correspondiente aportaría $X+a-1>S$ en (1). Ponemos
$$
 v=3+2b+g,\qquad G=v-4,\qquad W=s+G,\qquad W_0=\min(s,W).
$$
El tablero de $N_0$ tiene triángulo inicial de lado $W$ en coordenadas
enteras $Z,U\ge0$, con $Z+U<W$. Cada corte de longitud $c_0>0$ puesto
en $[j,j+c_0)$ quita las celdas $Z\ge j,\ U\ge W-j-c_0$.
Reservamos a la derecha $[s,W)$ para el corte de $A$ si $G>0$.

Un grupo de masa $m$ de un triple borrado tenía corte $m-1$ y deja
$(m-4)_+$ en el núcleo, incluso si el grupo tenía un solo punto y la
recta desaparece. No hay coincidencias entre rectas de dos triples
borrados fuera de $A$. Sea
$$
                       E=\sum_{\text{grupos borrados}}\min(m-1,3).
$$
Los cortes del núcleo fuera de $A$ suman $C-E$.
Cada triple borrado aporta por lo menos dos a $E$, porque la suma de
$m-1$ en él es al menos $a\ge2$. Hay al menos
$$
                  \delta=W_0-C+E\ge4-[G=-1]                       \tag{2}
$$
posiciones libres. En particular el tablero está definido.

### Reparto en $d$ listas

Las masas de todos los grupos de los triples borrados se pueden
redistribuir en $d$ listas de suma $s$. Llamamos largas a las masas
de cinco en adelante. Sean $h$ su cantidad y
$m_1\ge\cdots\ge m_h$ la lista de ellas. Colocamos al principio de la
primera lista las primeras $j=\lceil h/2\rceil$. Reservamos para la
segunda las demás. Se cumple
$$
              A_1=\sum_{i\le j}m_i\le s,\qquad E\ge4j+1
              \quad\text{si }h>0.                                 \tag{3}
$$
En efecto $\sum_{i\le h}(m_i-1)\le C\le s$. Para $h\ge2$ se tiene
$5\lfloor h/2\rfloor\ge h$ y $3h\ge4j+1$. Para $h=1$ la única masa
larga cabe en $s$ y otro triple borrado aporta al menos dos a $E$.

Se pueden asignar todas las partes cortas a los espacios restantes.
Para $h=0$ sirven las particiones originales. En otro caso hay al menos
$(d-2)s+\sum_{i\le h}(m_i-2)$ partes de tamaño uno. En efecto se
obtiene esa cota restando de la masa $ds$ dos veces la suma de $m-1$
de todos los grupos borrados y reponiendo $m-2$ por cada masa mayor
que dos. Esto da al menos $3(d-1)$ unos.
Complete cada lista salvo la segunda, empezando por las partes de dos
a cuatro que quepan y terminando con unos. Mientras queden partes de dos
a cuatro, cada lista necesita a lo sumo tres unos. Si aquellas se agotan
solo queda repartir los unos, que alcanzan por la masa total.
Todo lo restante cabe en la segunda lista.

La segunda lista se ordena así. Denote $t_0=0$ y $t_i=m_1+\cdots+m_i$
para $i\le j$. Para $i=1,\ldots,h-j$, se aproxima el inicio de
$m_{j+i}$ a $t_{i-1}$ por la izquierda, tomando partes cortas que no
rebasen ese valor hasta quedar a distancia a lo sumo tres. Hay masa
corta suficiente porque
$$
           t_{i-1}-\sum_{e<i} m_{j+e}
                    \le s-\sum_{e=1}^{h-j} m_{j+e}
$$
por el orden de los tamaños y (3). Al colocar la parte se termina a
lo sumo en $t_i$. Así se puede continuar. Al final agregamos las
partes cortas restantes.

### Prescripción

Por cada una de las primeras $j$ masas largas exigimos el intervalo
$$
              [s-t_i,s-t_{i-1}-4) \quad (1\le i\le j) .             \tag{4}
$$
Se trata de cortes auténticos del núcleo de longitud $m_i-4$.
Los demás cortes fuera de $A$ caben consecutivamente en $[0,s-A_1)$,
pues por (3) se tiene $C-E-(A_1-4j)\le s-A_1$.
Si $h=0$ exigimos solo que acaben a más tardar en $s-4$, posible por
$E\ge4$. Así en todos los casos se dejan sin cortes las últimas
$W_0-(s-4)$ posiciones anteriores a la región reservada a $A$.
El tablero tiene ancho a lo sumo $W_0$, altura a lo sumo $W$ y al menos
tres filas de ancho $s-4$ en su base. Cuando $G>0$ las $G$ primeras filas
tienen ancho $s$.

## 3. Por qué basta el tablero prescrito

Suponga obtenidas las marcas del tablero de $N_0$ conforme a Tres pesos.
El ideal generado por ellas usa exponentes
$(Z,U,r_0-Z-U)$ con $r_0=s+v-3$. Su proyección sobre los dos primeros
ejes está contenida en el tablero, que es cerrado hacia abajo.

Agregamos por cada lista tres pisos de una escalera en los ejes $U,Z$,
trasladando tres unidades el ideal anterior en el tercer eje. Se usa
la escalera de [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md),
§1, en adelante PC. En el paso $i$ el bloque inicial tiene masa
$v_i=v+3(i-1)$, seguido por la lista $i$. Sus esquinas son
$$
                          (v_i+t-1,s-t-1),
$$
con $t$ las sumas parciales de esa lista incluyendo cero y excluyendo $s$.

En el primer paso, para cada parte de masa $m$ de la lista, con inicio
relativo $t$, se debe evitar la región
$$
                           U\ge v+t,\qquad Z\ge s-t-m .
$$
En efecto, la escalera exige $U<v+t$ en la columna de alturas
$s-t-m\le Z<s-t$. Para $m\le4$ lo impone $U+Z<W$.
Para $m>4$ lo impone exactamente el corte (4). Además $Z<s$.
Así la escalera contiene la proyección.

En pasos sucesivos cada corte relativo $t$ de la lista anterior requiere
un corte nuevo en $[t-3,t]$, por comparación de las esquinas.
Solo podría fallar dentro de una parte larga de la lista nueva con
inicio $r$ y fin $e$, para $r+4\le t<e$. Esas partes solo aparecen en
la segunda lista y, por su colocación, el intervalo conflictivo queda
estrictamente entre $t_{i-1}$ y $t_i$. No contiene un corte de la primera
lista. Estas inclusiones garantizan el cierre. El grado de los maximales
aumenta en tres en cada paso tanto en la porción trasladada como en
los nuevos pisos, dando pureza.

Para justificar la serie usamos la identidad de
[Centros colineales de pesos mixtos](CENTROS_COLINEALES_DE_PESOS_MIXTOS.md),
§2. La fórmula de una escalera solo usa las masas. Escriba $[3]_x=1+x+x^2$.
La contribución de la lista $i$ al polinomio final multiplicado por
$(1-x)^2$ es
$$
 [3]_x x^{3(d-i)}\left(1-x^s+
        \sum_{m\text{ en la lista }i}(x^{s+v_i}-x^{s+v_i-m})\right).
$$
El término de cada $m$ es independiente de $i$. Con las listas
originales se obtiene la serie requerida por la clasificación de
soportes generadores de [Cubo](../h-salto/CUBO.md).
Por tanto el reparto general conserva la serie.

## 4. Criterio para el núcleo

Todos los parámetros de este apartado son del núcleo. Como en
[Uno o dos triples](UNO_O_DOS_TRIPLES.md), §2, sean $D,J$ las
cantidades pedidas de edades dos y uno, $y=2D-J$,
$F=3h_{r_0}-h_{r_0-1}$ para su vector, $H$ el área y
$\Lambda=h_{r_0}-D$. Se cumple
$$
  R=J-D\ge0,\quad 8D=2H-F+3y,\quad 2\Lambda=F-y,\quad
  y=F_3-\delta-\#\{\text{rectas de masa tres}\}.
$$
$F$ y $F_3$ suman los números de rectas menos uno por los unitarios
y por el triple, respectivamente. Hay $D\ge0$ y si $y>0$ también
$R\ge1$ por (1) de [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md).
Por (2), $F_3\le X+a-[G=-1]$ da
$$
                          y\le X+a-4\le s-6 .                     \tag{5}
$$

**Criterio.** Sean $f\le F$ e $Y\ge y$. Basta
$$
  f\ge W+W_0-2,\quad
  \left\{\begin{aligned}
  &Y\le0,\quad f-3Y\ge2(W+W_0)-7\\
  &\text{o bien}\quad f-Y\ge2(W+W_0+z_*),\qquad
     z_*=\begin{cases}3&G\ge3,\\5&G<3.\end{cases}
  \end{aligned}\right.                                             \tag{6}
$$
En efecto, cuando $y\le0$, los cuadrados alineados de dos por dos
dejan fuera a lo sumo $W+W_0$ celdas por PC, §3. Si hay $q$ cuadrados
completos, entonces $8(q-D)\ge F-3y-2(W+W_0)\ge-7$ en cualquiera
de las opciones aplicables. Se tiene $D\le q$ y bastan los tres colores
de [Nueve unitarios](NUEVE_UNITARIOS.md), §2, con estas dimensiones.

Cuando $y>0$, por la segunda opción $\Lambda\ge W+W_0+z_*$.
Para $G\ge3$ use una franja de borde de ancho $y$ a la derecha.
Para $G<3$ tome una interior de ancho $y+2$ a la izquierda, posible
por (5) y la prescripción. La primera consume cero de $\Lambda$
y la segunda dos. La variación de las alturas retiradas es a lo sumo tres.
Como en (5) de PC, quedan suficientes cuadrados para igualar $D$ y $R$
en lo que falta. Se marcan todas las celdas libres fuera de las piezas.

## 5. Márgenes por las incidencias

Elija en la geometría original una recta $B\ne A$ con la mayor cantidad
$K$ de unitarios exteriores. Denote por $k=X-K$ y por $q,z$ los datos
de esta recta como en el §1. Si $q=3$, este es el triple que conservamos.
Así $B$ tiene en el núcleo $K+z+[q>0]$ puntos y deja fuera
$$
              w=k+a-z+b+g+1-[q>0].
$$
Usamos las restricciones
$$
 \begin{aligned}
 &2\le K\le X,\qquad 0\le z\le a,\qquad q\in\{0,1,2,3\},\\
 &[q=1]\le g,\qquad [q=2]\le b,\qquad
 w+p-1\ge6,\qquad (K+2z+q-4)_+-z[q=3]\le S .                      \tag{7}
 \end{aligned}
$$
En efecto $K\ge2$ por $X\ge a\ge2$, y la última restricción viene de (1).

**Cotas de $F$.** Se tiene
$$
\begin{aligned}
 F&\ge X(b+g),\\
 3F&\ge X(s-1+2b+2g)-(K+a)S,\\
 F&\ge F_*:=Kw-\binom w2+(k+g-[q=1])(K+z+[q>0]-1).
\end{aligned}                                                       \tag{8}
$$
Para las dos primeras, en las sumas de esta prueba $q,u,z,l,c,c'$ se
refieren otra vez a cada recta de la geometría original distinta de $A$.
Cada unitario exterior ve los $1+b+g$ puntos del núcleo de $A$.
Las rectas con $q=0$ se conservan y pueden aparecer más tras borrar
los triples. El número de rectas menos uno en cada unitario de $A$
cuenta sus grupos. Por tanto, con $N_1=\#\{q=1\}$,
$$
                 F\ge X(b+g)+N_1+\sum_{q=0}u .
$$
Contando parejas ordenadas de un unitario exterior y otra copia exterior,
$$
 X(s-1)=\sum u(l-1)\le \sum u c +X(b+2g)+3\sum_{q=0}u .
$$
Además $3N_1\ge gX-\sum_{q=1}c$. Si $q=3$ se cumple $uc\le(K+a)c'$,
pues para $z>0$ se tiene $c'=u+z-1\ge u$, luego $uz\le ac'$.
En los demás casos $(u+[q=1])c\le(K+a)c'$. Sumando y usando (1)
se obtiene la segunda cota.

Para la tercera, los $K$ unitarios exteriores de $B$ ven los $w$
puntos de fuera. El ahorro en el número de grupos no excede $\binom w2$
en total por unicidad de la recta de cada pareja de fuera. Los unitarios
que no están en $B$ ven a todos los puntos de $B$ en rectas distintas.

**Cota superior de $y$.** Se tiene
$$
\begin{aligned}
 Y_*={}&X+a-4-[q=3](K+z-1)\\
       &-(a-z+b-[q=2])(K+[q=1]-w+1)_+\\
       &-(k+g-[q=1])(z+[q=2]-w+1)_+,\qquad y\le Y_* .
\end{aligned}                                                       \tag{9}
$$
Si $q=3$ el grupo de $B$ reduce en $K+z-1$ la cota para $F_3$ usada
en (5). Para cada doble fuera de $B$, sus parejas con unitarios de $B$
son rectas ordinarias de masa tres, salvo a lo sumo $w-1$ parejas por
los demás puntos de fuera. Lo mismo con cada unitario de fuera y los
dobles de $B$. Las dos familias son disjuntas y dan las dos últimas
deducciones de (9).

## 6. Comprobación de los márgenes para $s\ge43$

Por (5) y (6) basta en particular
$$
                      F\ge 5X+9a+4b+2g+4.                        \tag{10}
$$
De $s\ge43$ se sigue $X\ge15$. Si $b+g\ge20$, la primera cota de (8)
da (10), ya que $(X-4)(b+g)\ge14X+4$.

Para $15\le X<50$ basta recorrer entonces
$$
 2\le a\le X,\quad s\ge43,\quad 3\le p\le 2+\lfloor X/a\rfloor,\quad
 b,g\ge0,\quad b+g<20 ,
$$
y para cada tupla las posibilidades de (7). El
[control en C++17](control_reparto_de_triples_borrados.cpp) prueba (6)
con $f$ la mayor cota de (8) redondeando hacia arriba, e $Y=Y_*$.

Supongamos $X\ge50$. La segunda cota de (8), con $S\le X-a$, da
$$
 3(F-5X-9a-4b-2g-4)\ \ge\
 (X-a)k+(2a-16)X+a^2-27a-12+(2X-12)b+(2X-6)g .
$$
Si $a\ge12$ basta evaluar en $a=12$, $X=50$, pues el término en
$k$ es no negativo y la parte restante es creciente. Para $2\le a\le11$,
si $k\ge17$ basta $(2a+1)X+a^2-44a-12\ge0$. Si $b+g\ge8$ basta
$2aX+a^2-27a-108\ge0$. Ambas se verifican desde $a=2$, $X=50$.

Quedan $2\le a\le11$, $0\le k\le16$, $0\le b+g\le7$.
En particular $K=X-k\ge34$ y por (7)
$(p-2)a\le k+4$. Para cada elección de $a,k,b,g,p,z,q$ con estas
restricciones y las de (7), verificamos (6) con $f=F_*$ e $Y=Y_*$.
Las restricciones de (7) ya no dependen de $X$ tras sustituir $K$.
Los márgenes son afines en $X$, pues $w\le35$ y $K+[q=1]-w+1\ge0$.
El control comprueba que la primera desigualdad de (6) y todas las de
alguna de las dos opciones valen en $X=50$ y que sus márgenes no disminuyen
en $X=51$. Esto basta para todos los enteros de ese rango.

Para reproducir el [registro](reparto_de_triples_borrados.log), con
aserciones activas, ejecute

~~~sh
c++ -std=c++17 -O3 control_reparto_de_triples_borrados.cpp -o control_reparto_de_triples_borrados
./control_reparto_de_triples_borrados
~~~

Se verificaron 156 525 008 perfiles en el tramo finito y 114 876
en el tramo afín, sin exigir realizabilidad. No quedaron pendientes.
Esto completa la prueba candidata. $\square$
