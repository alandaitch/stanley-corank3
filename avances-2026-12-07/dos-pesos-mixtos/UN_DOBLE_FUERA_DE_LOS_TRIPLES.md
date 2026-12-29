# Un doble fuera de la recta de los triples

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y orden de inserción

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos,
con clases paralelas de tamaño a lo sumo tres. En la simplificación los pesos
son esos tamaños. Una recta $A$ contiene los $p\ge3$ triples y deja fuera
exactamente un doble $x$. Sean $r$ el rango del dual y $h$ el vector de su
complejo de independencia. Si $h_{r-2}\ge h_{r-3}$, entonces $h$ es una
O-sucesión pura.

Sea $s$ la masa exterior a $A$. Hay $X=s-2$ unitarios y $x$ en ese exterior.
En $A$ hay también $b$ dobles y $g$ unitarios. Por el
[resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
suponemos $s-1\ge6$. Un grupo de un centro de $A$ son los puntos exteriores
sobre una de sus rectas distintas de $A$. Sus tamaños en esta sección son
**masas**.

Usamos [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md), en
adelante PC. En el lema de inserción de PC, §1, ahora uno de los dos
centros iniciales será $x$. Si los unitarios exteriores están en una
recta $L$ que contiene a $x$, partimos de la recta completa $L$. Todos los
puntos de $A$ fuera de ella ven los grupos exteriores de tamaño a lo sumo
dos. Insertamos uno a uno esos puntos como en PC. El núcleo de rango dos
da la pieza vacía y al primer punto agregado le corresponde la escalera
de las masas de $L$, con el punto de $L\cap A$ primero si existe.
Los pasos siguientes satisfacen el límite de salto de PC, incluso si el
predecesor es unitario.

Los siguientes tres casos son los únicos que necesitaremos estudiar.

1. Tres unitarios distintos de $A$ tienen cada uno algún grupo de tamaño al menos cuatro.
2. Dos centros distintos de peso al menos dos de $A$ tienen cada uno algún grupo de tamaño al menos cinco.
3. Al menos $p+1$ centros distintos de peso al menos dos de $A$ tienen
   cada uno algún grupo de tamaño al menos cuatro.

Para probarlo supóngase que no ocurre ninguno. Incluimos en el núcleo $Q$
los $X$ unitarios exteriores y los $g'\le2$ unitarios de $A$ con algún grupo
de tamaño al menos cuatro. Ordenamos los centros de pesos dos y tres de $A$.
Al primero no le ponemos restricción. A cada siguiente le exigimos
grupos de tamaño a lo sumo uno más que el peso de su predecesor.

Llamemos grandes a los centros de esta lista con algún grupo de tamaño
al menos cuatro. Hay al menos tantos triples no grandes como dobles
grandes, pues hay a lo sumo $p$ grandes. Si hay algún centro con un grupo
de tamaño al menos cinco, va primero. Si es doble, ponemos a continuación
un triple no grande. A continuación van todos los triples grandes que falten.
Después se puede poner cada doble grande restante precedido por un triple
no grande aún libre. Completamos con los demás centros, intercalando
los triples no grandes sobrantes donde no se rompan las parejas.
Cuando la lista comienza sin centro prescrito se omite ese paso inicial.
Este orden cumple las restricciones.

Si $Q$ tiene rango tres, usamos [Tres colas](TRES_COLAS.md) con $x$ y el
primer centro de la lista, de peso $a$. En las coordenadas $U,V,Z$ de
[Cubo](../h-salto/CUBO.md), con umbrales $2,a$, la sección $V=0$ tiene
$Z<s$ porque la arista común tiene largo a lo sumo $X+g'\le s$.
En $U\ge2$ la pared del primer centro trasladada dos unidades cumple
$U+Z\le X+g'=s+g'-2$.
Así para $U\ge v=g'+a$ se cumple
$$
                       U+1-v\le s-1-Z-a .
$$
Como en PC, la escalera de bloque inicial $v$ y grupos de tamaño a lo sumo
$a+1$ del centro siguiente contiene la sección. Cada nueva inserción agrega
tantos pisos como el peso del centro y traslada el ideal previo. La
clasificación por soportes de Cubo da la serie. La contención de la sección
y el grado de las esquinas dan cierre y pureza.

Si $Q$ es colineal, su recta $L$ no contiene a $x$ por la reducción inicial.
Si el primer centro de la lista evita $L$, basta la versión de rango dos
de Cubo con las mismas proyecciones. Si pertenece a $L$, entonces $g'=0$.
Incluimos ese centro en el núcleo colineal e insertamos $x$ primero.
La pared de $x$ es la escalera de los pesos de dicho núcleo. Ponemos el
centro de peso $a$ en el extremo que limita $Z$, por lo que $Z<X$.
También $U<2\le a$. La sección cabe en el bloque inicial de la inserción
siguiente. En este caso no hace falta la pared del centro sobre $L$.

Al terminar insertamos los unitarios restantes de $A$. Sus grupos tienen
tamaño a lo sumo tres. El primero de estos centros tiene predecesor de
peso al menos dos. Los ordenamos por cantidad no creciente de grupos de
tamaño tres y ponemos esos grupos al principio de cada lista exterior.
En efecto, para dos pasos sucesivos con predecesor unitario, cada corte
relativo $t$ de la composición anterior requiere un corte nuevo en
$[t-1,t]$ por la comparación de esquinas de PC. En el prefijo de treses
de la nueva composición todos esos cortes se conservan. Los demás saltos
son de a lo sumo dos. Esto termina la reducción.

## 2. Incidencias

Para una recta distinta de $A$ sean $q$ el peso del punto sobre $A$, o cero
si falta, $z$ el indicador de presencia de $x$, $l$ la masa exterior,
$m=l-z$ el número de puntos exteriores y $u=l-2z$ el de unitarios exteriores.
Escribimos
$$
 c=(l+q-4)_+,\quad C=\sum c,\quad S=\sum c^2,\quad C_i=\sum_{q=i}c,
 \qquad H=\sum z-1 .
$$
Las sumas son sobre todas las rectas distintas de $A$, incluidas las
de dos puntos. Como en PC, la hipótesis da $C\le s$. En particular
$$
                 p+\sum_{q=3}(m-1)=C_3\le s.
$$
Hay $p$ cortes positivos por las rectas entre $x$ y los triples, de modo
que la cantidad total de cortes positivos es al menos $p$.

Sean $K=\max m$ y $k=s-1-K$. Las tres alternativas del §1 implican
$$
 K\ge3,\qquad k\ge3,\qquad s\ge8,\qquad
 k\ge4\ \text{ si } b+g=0.                                      \tag{1}
$$
En efecto, en la segunda alternativa hay dos grupos de al menos cuatro
puntos cada uno. Uno de ellos da al menos tres puntos fuera de una recta
máxima. En las otras alternativas hay tres grupos de al menos tres puntos.
Dos distintos de la recta máxima dan al menos tres puntos fuera por la
cota de una intersección por pareja. Si $K=3$, los tres grupos indicados
deben contener a $x$, con al menos seis unitarios distintos en total.
Por último, si $b+g=0$ y $k=3$, uno de los dos grupos de la segunda
alternativa debe ser la recta máxima. Entonces
$C_3\ge p+(K-1)+3>s$, imposible.
Cada centro en $A$ ve al menos tres grupos, mirando un grupo de otro
centro de entre los indicados.

Usamos los parámetros $D,J,T,R,y,\Lambda,F$ de PC, §2. En particular,
$D,J,T$ cuentan las edades dos, uno y cero, respectivamente,
$R=J-D$, $y=D-R$, $\Lambda=T-D$, $F=2T-J=2\Lambda+y$.
Antes de retirar franjas se cumple
$$
\begin{aligned}
 D&=(p-1)s+D_0,& D_0&=\sum_{q\le2}(l+q-3)_+,\\
 R&=\#\{q\le2:l+q\ge3\},&
 y_0&=D_0-R=C-C_3-\#\{q\le2:l+q=3\},\\
 \Lambda&=\sum_{q=2}1+\sum_{q=1}\min(l,2)+\sum_{q=0}\min(l-1,2)-H,\\
 F&=(p-1)s+F_0,&
 F_0&=s(b+g)+\#\{q=1\}+\sum_{q=0} l-2H .
\end{aligned}                                                       \tag{2}
$$
En efecto, las primeras dos filas son las de PC por
[Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md), §2.
Para $T$ se cuentan los puntos distintos frente a las masas de PC.
La cantidad de puntos se reduce en uno y en cada recta por $x$ se
cuenta una unidad menos. El ajuste total es $-H$. Esto da $\Lambda$
y por $F_0=2\Lambda+y_0$ se sigue la última fila. En particular
$$
 F_0\ge(s-2)(b+g)-2(p-1)+3g,\qquad
 \Lambda-R\ge-(p+b-1) .                                           \tag{3}
$$
Para verlo escriba $H=p+b+g-1+j$ con $j$ la cantidad de rectas por $x$
con $q=0$. Cada una de esas rectas aporta $l\ge3$ en la última suma de
$F_0$. En $\Lambda-R$ queda una unidad por cada recta de $q=1,0$ antes
de restar $H$.

Defina
$$
 P=s(s-1+2b+2g)-S-4C+2C_2+3C_3,\qquad
 Q=s(s-1+5b+2g)-S+5C-C_2-6C_3 .
$$
Entonces
$$
                      3F_0\ge P-4H,\qquad 12D_0\le Q+2H .          \tag{4}
$$
En las cuentas locales de (3) de PC sigue valiendo cada desigualdad con
$l$ la masa exterior. La suma de $l(l-1)$ es $s(s-1)+2H$, pues las dos
copias de $x$ se cuentan juntas una vez por cada recta que las contiene.
Se descuenta además $6H$ al calcular $3F_0$ por (2).

## 3. Dos piezas de seis filas

Aplicamos la reducción de PC, §3, dejando el corte de $A$ a la derecha.
Sean $\epsilon=[b+g=0]$, $r_0=s\epsilon$ y
$$
 G=2b+g-1+3\epsilon,\qquad W=s+G,\qquad
 B=sG+\frac{s(s+1)-S-C}2 .
$$
Después de retirar $p-1-\epsilon$ franjas completas quedan $G$ filas
de ancho $s$ y encima el triángulo de lado $s$ con sus cortes.
El área es $B$ y los parámetros restantes son
$$
 D=D_0+r_0,\qquad F=F_0+r_0,\qquad y=y_0+r_0,\qquad
 8D=2B-F+3y .
$$
Se conservan $R$ y $\Lambda$. Se puede aplicar (4) de PC cuando $y\le0$,
usando la cota $F\ge W+s$ como condición explícita.

Usamos las franjas de PC y dos piezas adicionales, con las edades
escritas de arriba abajo. Se marcan los ceros.

~~~
100     00000000
210     00111110
210     11222221
210     22210210
210     21021210
210     21002210
~~~

Cada uno tiene una marca a un paso y cada dos tiene sus dos sucesoras
dentro de la pieza, sin marca y alguna de edad uno. Las cuentas
$(D,R,\Lambda)$ son $(5,1,2)$ y $(15,0,3)$.
Extendemos a la izquierda hasta ancho $w$ agregando en cada columna dos
veces la terna vertical $0,1,2$. Es posible porque las entradas tercera
y sexta de la primera columna original son positivas. Las cuentas pasan
a $(2w-1,1,2)$ y $(2w-1,0,3)$. Si se agregó alguna columna, se permite
retirar la terna superior de la primera columna, reduciendo $D$ en uno
sin cambiar $R,\Lambda$.

**Criterio uniforme.** Basta que $F\ge W+s$ y $\Lambda\ge W+s+z_*$ con
$$
 z_*=
 \begin{cases}
   3 & G\ge3,\\
   5 & G<3,\quad b+g>0,\\
   12 & b+g=0,\quad s\ge31 .
 \end{cases}                                                       \tag{5}
$$
No usamos este criterio con $b+g=0$ y $s<31$.

Si $y\le0$, se tiene $B-4D=\Lambda-y$ y sirven los cuadrados alineados
y los tres colores de PC. Si $y>0$ y $G\ge3$, basta una franja de borde
de ancho $y\le s$. Si $y>0$, $G<3$ y $b+g>0$, dejamos un corte de triple
de tamaño $e$ al final de las $s$ posiciones, con $G+e\ge3$.
Para $G=2$ basta cualquiera de los $p$ cortes por $x$ y un triple.
Si $G\le1$ hay a lo sumo un doble y a lo sumo dos unitarios sobre $A$.
Por el §1 hay un triple con un grupo de masa al menos cuatro. Sirve su
corte $e\ge3$. En ambos casos $y\le s-C_3\le s-e-2$, de modo que cabe
a la izquierda una franja interior de ancho $y+2$.
Se tiene $R\ge1$ por las rectas de $x$ con los dobles o unitarios de $A$.

Si $y>0$ y $b+g=0$, la segunda alternativa del §1 da dos cortes de triples
de tamaño al menos cuatro. Sea $e$ el menor de ellos. Dejándolo al final
de las $s$ posiciones se tienen seis filas de ancho al menos $s-e$.
Hay al menos un corte más de triple y
$$
              y\le2s-C_3\le2(s-e)-1,\qquad s-e\ge16 .
$$
Aquí $R\ge1$, pues $R=0$ implicaría $j=0$ y los grupos por $x$ tendrían
$X=C_{\text{por }x}-p\le s-p<s-2$ unitarios.
Para $y\ge16$ usamos la pieza derecha con $w=\lceil(y+1)/2\rceil$,
retirando la terna superior izquierda para $y$ par. Para $5\le y\le15$
usamos la pieza izquierda con $w=\lceil(y+2)/2\rceil$, retirando la
terna si $y$ es impar. Para $1\le y\le4$ basta una franja interior de
ancho $y+2$. Ponemos la pieza elegida abajo a la izquierda.

En cada caso el valor restante de $D$ coincide con el de $R$.
La variación de las alturas retiradas en columnas consecutivas es a lo
sumo tres con una franja y a lo sumo nueve con una pieza de seis filas.
El consumo de $\Lambda$ es cero con una franja de borde, dos con una
interior y a lo sumo tres con las nuevas piezas. Así por (5) de PC
quedan suficientes cuadrados. Se marcan todas las celdas libres.

## 4. Cotas uniformes

Usaremos $\Gamma=\Lambda-2b-g$. Para (5) basta
$\Gamma\ge2s+2$ si $G\ge3$, $\Gamma\ge2s+4$ en los demás casos
con $b+g>0$, y $\Gamma\ge2s+14$ para $b+g=0$, siempre verificando
$F\ge W+s$ aparte.

Si $(s-6)(b+g)\ge6s+4$, tenemos $G\ge3$. En (2) cada grupo con $q=2$
aporta al menos $(l-c)/2$ antes de restar $H$, y con $q=1$ aporta al
menos $2(l-c)/3$. Los $j$ términos por $x$ con $q=0$ compensan $j$
unidades de $H$. Por tanto
$$
 \Gamma\ge(s/2-3)b+(2s/3-2)g-2(C-C_3)/3-p+1
         \ge(s/2-3)(b+g)-s+1\ge2s+3 .
$$
Por (3), $F-W-s\ge(s-4)(b+g)-4s+3>0$.

En adelante supongamos $s\ge31$. Como $H\le p+b+g+s-3$ y $S\le KC$,
(4) con $2\Lambda=F_0-y_0$ da
$$
 6\Gamma\ge s(k-11)+(2s-16)b+(2s-10)g+2p+12 .
$$
Con $b+g=0$, podemos usar $S\le KC_3+(K-3)C_0$ y $C_3\ge p+6$.
Esto mejora la cota a $6\Gamma\ge s(k-9)+30$ en ese caso.
Así $k\ge23$ basta para las cotas de $\Gamma$.

Para los otros valores de $k$, fijemos una recta máxima con $K$ puntos
exteriores y contemos las $Kk$ parejas entre estos y los de fuera.
Sobre cada recta distinta de $A$ definimos $\gamma$ como el aporte
a $\Lambda$ en (2) antes de restar $H$, con las siguientes deducciones.
Restamos $z$ en todas ellas y además $2u/X$ si $q=2$ o $u/X$ si $q=1$.
Así
$$
           \sum(c+\gamma)=C+\Gamma-1\le K+k+\Gamma .
$$
La recta máxima aporta al menos $K-4$. Cada otra cubre a lo sumo $m-1$
parejas. Para $q=3$ vale $c+\gamma=m-1$. Para $q=1,2$ tenemos
$c+\gamma\ge2(m-1)/3$, pues antes del descuento proporcional a $u$
hay al menos $m-1$ y para $m\ge2$ se tiene $2u/X\le(m-1)/3$.
Para $m=1$ basta notar que si $u=1$ el aporte antes del descuento
es uno o más. Para $q=0$ y $m=2$ hay al menos una unidad.
Para $q=0$ y $m\ge3$ hay al menos $m-2$, y la cota $2(m-1)/3$
solo puede fallar con $m=3$, $z=1$, por un tercio.
Entre las rectas que cubren parejas hay a lo sumo $k-1$ excepciones
de este tipo. Si $x$ está en la máxima se usan dos puntos de fuera por
excepción. Si no, se usa otro punto de fuera además de $x$.
Así obtenemos
$$
                 \Gamma\ge 2Kk/3-4k/3-4 .                         \tag{6}
$$
Para $6\le k\le22$ la cota alcanza $2s+14$, evaluando los extremos
por concavidad para $s=31$ y usando que la pendiente en $s$ supera dos.

Para $3\le k\le5$ podemos contar prácticamente todas las parejas sin
el factor $2/3$. En cada centro de peso uno o dos que no esté en la
máxima, las rectas hacia sus $K$ puntos exteriores son distintas.
Al menos $K-k-1$ de ellas tienen solo un unitario en el exterior.
Estas compensan con holgura el descuento total del centro, a lo sumo dos,
y queda cubierto el coste de las parejas en esas rectas. Si el centro
está en la máxima, cargamos el descuento total a la máxima, que aún
contribuye al menos $K-4$. Para $q=0$ el déficit respecto de las parejas
cubiertas es a lo sumo uno por recta y solo ocurre al usar por lo menos
dos puntos de fuera. Por ello
$$
                  \Gamma\ge Kk-\binom k2-k-4 .                    \tag{7}
$$
Para $k=3$ alcanza $2s+4$, y para $k=4,5$ llega a $2s+14$.
Esto basta por (1).

Queda verificar $F\ge W+s$. Por (3),
$$
                F=\Lambda+D+\Lambda-R\ge\Lambda+r_0-p-b+1 .
$$
Esto basta con $b+g=0$. Supongamos $b+g>0$.
Si $k\ge15$, la cota (4) y $S\le KC$ dan
$3F_0\ge s(k-9)+(2s-4)(b+g)+12$, suficiente.
Para $k\le14$ vemos que $p\le k+5$ pues $C-p\ge K-4$ por la
contribución de la máxima. Si $b+g\ge4$, usamos (3) y
$$
         F-W-s\ge (s-4)(b+g)-2p+3-2s\ge2s-51>0 .
$$
Con $b+g\le3$ basta $\Gamma\ge2s+k+6$ por la cota anterior sobre $F$
en términos de $\Lambda$. En $3\le k\le5$ se obtiene de (7) y
en $6\le k\le14$ de (6), nuevamente por los extremos para $s=31$.
Esto completa los casos uniformes.

## 5. Barrido de perfiles

Restan $8\le s\le30$ y $(s-6)(b+g)<6s+4$.
El [control en C++17](control_un_doble_fuera_de_los_triples.cpp) usa
perfiles numéricos que pueden no ser realizables.

### 5.1. Intervalos de valores

Para cada $s,b,g$ se recorren las listas de cortes positivos no crecientes
$c_1,\ldots,c_n$ de suma $C\le s$, con $n\ge3$, $c_1\le s-4$ por (1),
y $c_1\le s-5$ si $b+g=0$. Se prueban $3\le p\le n$ y todas las opciones
siguientes de cantidades $r_i$ de centros de peso $i$ con un grupo de
masa al menos $L$, exigidas por el §1.

| Caso | $r_1$ | $r_2$ | $r_3$ | $L$ |
|---|---:|---:|---:|---:|
| 1 | 3 | 0 | 0 | 4 |
| 2 | 0 | $j$ | $2-j$ | 5 |
| 3 | 0 | $j$ | $p+1-j$ | 4 |

Los $r_i$ deben ser no negativos y no superar las cantidades de centros
de cada peso. Se necesitan $p+r_1+r_2\le n$, por los cortes entre los
triples y $x$ y los cortes exigidos de pesos menores. Se necesitan $r_3$
cortes de tamaño al menos $L-1$ y otros $r_2$ de tamaño al menos $L-2$.
Para acotar $C_3$ por abajo, tome los $r_3$ menores cortes de tamaño
al menos $L-1$ y, de los que quedan, los $p-r_3$ menores. Llame $c_t$ a
la suma. En efecto, entre los cortes de triples hay al menos $p$,
con la restricción indicada sobre $r_3$ de ellos, y esa elección minimiza
la suma por intercambio. Ponga $c_d=(L-2)r_2\le C_2$ y exija
$c_t+c_d+r_1\le C$. En las expresiones $P,Q$ de (4) use $c_d,c_t$
en vez de $C_2,C_3$.

Sea $E$ la suma de los $p$ menores cortes menos $p$. Por las rectas de
$x$ con los triples, que toman al menos $E$ unitarios, y por las demás
rectas de $x$ con $q=0$ se tiene
$$
 H\le h=p+b+g-1+X-E,\qquad
 2H\le h'-y_0,\qquad h'=2(p+b+g-1)+X+C-c_t .
$$
Para la última cota, cada una de las $j$ rectas por $x$ con $q=0$
tiene al menos dos unitarios, salvo las que tienen masa tres.
Su cantidad de excepciones no excede $C-C_3-y_0$ por (2).

Calcule por opción
$$
 d_{\max}=\left\lfloor(Q+2h)/12\right\rfloor,\qquad
 f_{\min}=\max\left\{\left\lceil(P-4h)/3\right\rceil,
                     (s-2)(b+g)-2(p-1)+3g\right\}.
$$
Dan cotas superior para $D_0$ e inferior para $F_0$ respectivamente.
Agrupamos todas las opciones conservando los mayores $d_{\max}$,
$Y=C-c_t$ y $U=Q+h'$, y los menores $f_{\min}$ y $V=P-2h'$.
Si no hay opción, se omite el perfil.

Con $b+g>0$ y $f_{\min}-Y\ge2(W+s+z_*)$ basta el criterio (5).
En otro caso consideramos $-B\le y\le Y+r_0$, con $y_0=y-r_0$.
Recorremos el intervalo de enteros $D\ge r_0$ que satisface
$$
\begin{aligned}
 D_0=D-r_0&\le d_{\max},& 8D&\le2B-f_{\min}-r_0+3y,\\
 12D_0&\le U-y_0,&24D_0&\le6(B-3r_0)-V+7y_0 .
\end{aligned}                                                       \tag{8}
$$
La última fila viene de (4) con la segunda cota de $H$ y de la identidad
$F_0=2(B-3r_0)-8D_0+3y_0$. Exigimos además
$$
 R=D-y\ge\max\left\{1,\,3b+g+
       \left\lceil (X-C+3-g)_+/2\right\rceil\right\},
 \qquad  y_0\le\sum_{i=1}^{\min(n,R)}c_i .
$$
En efecto, aportan a $R$ las rectas por dobles de $A$, las de $x$
con los unitarios de $A$ y las $j$ rectas por $x$ con $q=0$.
Se tiene $X\le C-p+g+2j$ al repartir los unitarios por las rectas de
$x$. Para la suma use que todo corte con $q\le2$ cuenta en $R$.

### 5.2. Certificación por piezas

Se ensaya reponer $a$ de las franjas completas retiradas, con
$0\le a\le2-\epsilon$, siempre posible por $p\ge3$. Se usan entonces
$G'=G+3a$, $W'=W+3a$, $D'=D+as$, $y'=y+as$, $F'=F+as$.
Se prueban los siguientes órdenes, seguidos por las posiciones libres
salvo donde se indica otra cosa.

- Cortes de mayor a menor o de menor a mayor.
- Pares antes de impares, y en cada clase de mayor a menor.
- Para $j=3,4,5$, primero los menores que $j$, después los demás.
  Cada clase va de mayor a menor. Para $j=4$ se ponen las posiciones
  libres al principio.

Las alturas $h_i$ en $0\le i<s$ son $W'-i$ en posiciones libres y
$W'-e$ en cada intervalo con extremo derecho excluido $e$.
Si $y'\le0$, $f_{\min}+r_0+as\ge W'+s$ y
$D'\le\sum_{i\ {\rm impar}}\lfloor h_i/2\rfloor$ se usa (4) de PC.

Para los demás valores se prueban las siguientes piezas en la base, con
todos los anchos enteros hasta $s$ y exigiendo que quepan en el tablero.

- Ninguna, o una franja de borde a la derecha si $G'\ge3$.
- Una o dos franjas interiores de PC a la izquierda, de anchos al menos
  dos y con la mayor debajo.
- Una de las piezas de seis filas del §3, a la izquierda, con o sin la
  retirada permitida.

Sean $d_i$ las alturas ocupadas y $L,M$ los consumos de $D',R$.
Se necesitan $D'-L$ cuadrados y $o=L-M-y'$ dominós verticales,
cantidades que deben ser no negativas. Se marcan el extremo superior
de cada dominó, la esquina superior derecha de cada cuadrado y las
celdas libres. Sea
$$
 N=\sum_{i\ {\rm par},\,i+1<s}
     \left\lfloor (h_{i+1}-\max(d_i,d_{i+1}))_+/2\right\rfloor,
 \quad
 A_2=\sum_{i=0}^{s-1}\left\lfloor (h_i-d_i)/2\right\rfloor
       -\sum_{i\ {\rm par},\,i+1<s}[d_i-d_{i+1}\ \text{impar}] .
$$
Basta $D'-L\le N$ y, si $o>0$, también $2(D'-L)+o\le A_2$.
En efecto, en cada par se colocan los cuadrados contiguos desde el
extremo inferior común de las columnas libres. Por cada cuadrado se
consumen dos posiciones de dominó. Partir la columna que empieza antes
puede perder a lo sumo otra posición en el par y solo si la diferencia
de alturas ocupadas es impar. El programa acorta el intervalo de (8)
desde cualquiera de sus extremos al encontrar un subintervalo certificado.
Puede dejar sin quitar valores interiores ya certificados.

### 5.3. Perfiles restantes

Después de las pruebas anteriores solo quedan perfiles con $g=0$ y
$b\le1$. Para excluirlos se recorre para cada corte positivo la
etiqueta $(q,z)$ con $q=0,2,3$ y $z=0,1$. Si $b=0$ se excluye $q=2$.
Se usan etiquetas en orden lexicográfico no decreciente entre cortes
iguales. Se recuperan $l=c+4-q$ y $u=l-2z$. Se exige que el número $p$
de etiquetas $(3,1)$ sea al menos tres, y que el número $b_x$ de
$(2,1)$ no exceda $b$. Se comprueba la condición de la segunda o tercera
fila de la tabla del §5.1 por conteo de grupos con el tamaño requerido
en cada peso, sin exigir que los grupos de triple correspondan a centros
distintos. Las sumas de $u$ sobre las rectas por $x$, por dobles y
por triples de $A$ se acotan por $X,bX,pX$, respectivamente.
Sea $x_0$ lo que falta para $X$ en la primera suma y $b_0$ lo que falta
para $bX$ en la segunda.

Los cortes cero con $q=3$ solo admiten un unitario exterior sin $x$.
Con $q=2$ hay $b-b_x$ rectas con $x$ y sin unitarios, y se distribuyen
los $b_0$ unitarios en grupos de uno o dos. Con $q=0,z=1$ se distribuyen
los $x_0$ unitarios también en grupos de uno o dos.
Recorra todas las cantidades respectivas $b_2,x_2$ de grupos de dos.
Faltan las rectas $q=z=0$ con corte cero. Sean $n_i$ sus números para
$i=2,3,4$ unitarios. Se determinan por
$$
\begin{aligned}
 D&=r_0+\sum_{c>0,\,q\le2}(c+1)+b-b_x+b_2+x_2+n_4,\\
 y&=r_0+\sum_{c>0,\,q\le2}c-(x_0-2x_2)-(b_0-2b_2)-n_3,\\
 \binom X2&=\sum_{c>0}\binom u2+b_2+x_2+n_2+3n_3+6n_4.
\end{aligned}
$$
Las tres cantidades deben ser no negativas.

Sea $M$ el número de rectas con al menos dos unitarios exteriores.
Si $U,V$ son los dos mayores números de tales unitarios en una recta,
se exige $M\ge2+(U-1)(V-1)$. En efecto, al retirar una posible intersección
las parejas entre ambas rectas dan rectas distintas de las dos y distintas
entre sí. Hay dos rectas para este argumento por los grupos grandes
exigidos. Una recta que evita $x$ no puede tener más unitarios exteriores
que rectas por $x$ que llevan alguno. Finalmente, si dos rectas por $x$
llevan $u_1,u_2$ unitarios, hay al menos $u_1u_2$ rectas contadas en $M$
que evitan $x$, por las parejas entre esos grupos disjuntos. Basta aplicar
este control a los dos grupos mayores.

### 5.4. Ejecución

Con las aserciones activas, el [registro](un_doble_fuera_de_los_triples.log)
se reproduce mediante

~~~sh
c++ -std=c++17 -O3 control_un_doble_fuera_de_los_triples.cpp -o control_un_doble_fuera_de_los_triples
./control_un_doble_fuera_de_los_triples | diff - un_doble_fuera_de_los_triples.log
~~~

Se computaron 4 776 251 perfiles con alguna opción en el §5.1 y cota
superior no negativa de $D_0$. De ellos, 4 445 281 se resuelven
uniformemente por (5). Solo 57 necesitan el §5.3. En estos se admiten
1 500 etiquetados de cortes positivos, después de exigir las restricciones
del primer párrafo de ese apartado y que no se consuman más de
$\binom X2$ parejas de unitarios. Al incorporar los cortes cero y las
últimas condiciones de incidencia no queda ningún caso pendiente.
Esto concluye la prueba candidata. $\square$
