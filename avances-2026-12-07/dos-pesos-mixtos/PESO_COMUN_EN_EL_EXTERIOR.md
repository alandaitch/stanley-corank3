# Dos caídas con un peso común en el exterior de una recta

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y dos centros iniciales

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos.
Los puntos de la simplificación tienen como pesos los tamaños de sus clases
paralelas. Supongamos que existe una recta $A$ fuera de la cual todos los pesos
son iguales. Sean $r$ el rango del dual y $h$ el vector de su complejo de
independencia, con ceros en índices negativos. Si
$$
                              h_{r-2}\ge h_{r-3},
$$
entonces $h$ es una O-sucesión pura.

Los pesos exteriores de dos en adelante están cubiertos por
[Centros colineales de pesos mixtos](CENTROS_COLINEALES_DE_PESOS_MIXTOS.md).
Si hay a lo sumo dos puntos de peso distinto del común, basta
[Tres colas](TRES_COLAS.md), eligiendo un punto ordinario como segundo punto
distinguido si hace falta. Para tres puntos en total se usa la caja de lados
dados por los tres pesos. Los pesos individuales de cuatro en adelante están
cubiertos por [Cuadrados por rayos](CUADRADOS_RAYOS.md). Podemos también suponer
que toda recta deja al menos seis puntos fuera por
[Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).

Quedan $s$ puntos de peso uno fuera de $A$. En $A$ hay $g$ unitarios,
$b$ dobles y $p$ triples. Llamamos centros a los dobles y triples, con
$b+p\ge3$. Cada punto de $A$ reparte los exteriores en grupos, uno por
cada recta distinta de $A$ que lo contiene. Los tamaños cuentan puntos.

**Lema de inserción.** Se pueden comenzar las inserciones por dos centros
cualesquiera, sin restricciones sobre sus grupos. Para agregar el tercero
basta que todos sus grupos tengan tamaño a lo sumo $a+1$, donde $a$ es el
peso de uno de los dos primeros, a elección. Para cada inserción posterior
basta la misma condición con $a$ el peso del último centro incorporado.

En efecto, el núcleo $Q$ de $s+g$ unitarios puede suponerse de rango tres.
Si es colineal, a lo sumo un punto de $A$ tiene un grupo de tamaño mayor
que uno y el resultado ya se sigue de [Una pared de H](PARED_H.md), §3.

Para dos centros iniciales de pesos $d,a$ usamos Tres colas, incluidas las
reducciones a las construcciones anteriores de dos paredes. Conservamos el
pegado de [Cubo](../h-salto/CUBO.md) con umbrales $X=d$, $Y=a$ y arista
común de longitud $s$ en $Z$. La sección $Y=0$ consta de la arista con
$X<d$, $Z<s$, y de la pared correspondiente al segundo centro trasladada
$d$ unidades en $X$. Esta pared antes del traslado cumple
$$
                   Z<s,\qquad X+Z\le s+g-2 .
$$
Solo usamos la proyección en la arista y el grado máximo. Se permiten
esquinas defectuosas. Los papeles de los dos centros se eligen después del
pegado, intercambiando $X,Y$ si hace falta.

La nueva escalera en $X,Z$ tiene masa $M=s+g+d+a$ y composición de bloque
inicial $v=g+d+a$ seguido por los tamaños de los grupos del tercer centro.
Sus esquinas son $(v+t-1,s-t-1)$, donde $t$ recorre los cortes relativos
en los grupos exteriores, incluido cero y excluido $s$. Para $X<v$ sirve
el corte cero. Para un punto $(X,Z)$ de la sección antigua con $X\ge v$,
$$
             X+1-v\le s-1-Z-a .
$$
Por tanto hay un corte relativo entre $X+1-v$ y $s-1-Z$, pues los saltos
son de a lo sumo $a+1$. La esquina correspondiente domina el punto.

Si el peso del nuevo centro es $d'$, insertamos $d'$ copias de la escalera
en los pisos iniciales de $Y$ y trasladamos el ideal anterior $d'$ unidades
en ese eje. La sección probada da el cierre, y los maximales de la unión
tienen grado $M+d'-3$. La serie es la del dual por la clasificación de
soportes generadores que usan o evitan el centro nuevo. El bloque inicial
es precisamente la masa de los puntos ya presentes sobre $A$. Para la
inserción siguiente la sección tiene $Z<s$ y grado máximo $M-2$, con
aumento $d'$ del bloque inicial. Se repite la misma cuenta con $d'$ en el
lugar de $a$. Esto prueba el lema. $\square$

Por el lema podemos suponer que **tres centros distintos** tienen un grupo
de tamaño al menos cuatro cada uno. Si $b=0$ podemos exigir tamaño al menos
cinco en cada uno. En caso contrario los dos primeros centros pueden
incluir a todos los que exceden el límite de la inserción.

Sea $K$ el máximo número de exteriores en una recta distinta de $A$ y
$k=s-K$. Uniendo una recta máxima y dos de los tres grupos indicados sobre
rectas distintas de ella, se descuentan a lo sumo tres intersecciones. Así
$$
  K\ge4,\quad k\ge5,\quad s\ge9,
  \qquad
  K\ge5,\quad k\ge7,\quad s\ge12\quad\text{si }b=0.                 \tag{1}
$$
Si $p=0$ ya sirven [Nueve unitarios](NUEVE_UNITARIOS.md) y
[Caída final](CAIDA_FINAL.md), según el signo de $h_{r-2}-h_{r-1}$.
En adelante $p\ge1$.

## 2. Cortes y parámetros del tablero

Usamos [Tres pesos](TRES_PESOS_DOS_CAIDAS.md), §§2–3, y
[Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md), §2.
Para cada recta distinta de $A$ sean $l$ su número de exteriores,
$q$ el peso de su punto sobre $A$, o cero si no existe, y
$c=(l+q-4)_+$. Así $l\ge1$ y si $q=0$ se tiene $l\ge2$.
Se suman los $c$ con repeticiones. Sean $C=\sum c$, $S=\sum c^2$ y
$C_j=\sum_{q=j}c$. Tras descontar la recta $A$, el supuesto sobre $h$ da
$$
                                  C\le s .
$$

Denotamos por $D,J,T$ las cantidades de celdas de edades dos, uno y cero que
pedimos en el tablero. Las marcas son las de edad cero. La edad es la
distancia a una marca moviéndose hacia arriba o a la derecha. Antes de
retirar ninguna pieza se tiene
$$
   D=h_{r-2}-h_{r-1},\qquad J=h_{r-1}-h_r,\qquad T=h_r.
$$
Para ese tablero y para los restos después de llenar franjas usaremos
$$
 R=J-D,\qquad y=D-R,\qquad \Lambda=T-D,\qquad F=2T-J=2\Lambda+y.
$$
Si el área es $B$, entonces $B=3D+R+\Lambda$ y $F=2B-8D+3y$.
Basta realizar las edades iniciales. El ideal de los divisores de
$X^x Y^z Z^{r-x-z}$ sobre las marcas $(x,z)$ da entonces el certificado,
por [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md), §2.

Antes de retirar franjas se tiene
$$
\begin{aligned}
 D&=(p-1)s+D_0,&
 D_0&=\sum_{q\le2}(l+q-3)_+,\\
 R&=\#\{q\le2:\ l+q\ge3\},&
 y_0&=D_0-R\le C-C_3,\\
 \Lambda&=\sum_{q=2}1+\sum_{q=1}\min(l,2)+\sum_{q=0}\min(l-1,2),\\
 F&=(p-1)s+F_0,&
 F_0&=s(b+g)+\sum_{q=1}1+\sum_{q=0}l .
\end{aligned}                                                        \tag{2}
$$
Las dos primeras cuentas proceden de (1) de Triples colineales. Cada otro
triple contribuye $s$ a $D$ mediante sus rayos exteriores. Restar una
unidad por cada recta que cuenta en $R$ da la cota de $y_0$.
Para $\Lambda$ usamos $T=1-|N_{\rm simp}|+\sum_L(|L|-1)$, contando todos
los puntos de la simplificación en cada recta $L$. Así
$T=(p+b+g-1)s+\sum_{q=0}(l-1)$. La expresión de $F$ también se obtiene
sumando el número de rectas menos uno por cada unitario.

**Dos restricciones cuando $g=0$.** Podemos suponer al menos cinco grupos
de tamaño $\ge3$ sobre centros. De otro modo, por los tres grupos del §1,
a lo sumo un centro tendría dos o más de tamaño $\ge3$. Ya serviría Una
pared de H, §3, pues todos los puntos de $A$ son centros de peso suficiente.
En particular hay al menos cinco cortes positivos.

Si además $b=0$, podemos suponer $R\ge2$. En efecto para $R\le1$ se cumple
$$
 \sum_{q=3,\ l\ge2}(2l-3)+2\sum_{q=0}(l-2)
                    \le 2C-5+4R\le2s.
$$
Cada grupo de un triple con $l\ge2$ ahorra uno respecto de $2c$ y cada
recta exterior con $l\ge3$ agrega a lo sumo cuatro. Es el presupuesto de
[Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), (1), con peso exterior uno.

**Cotas por las parejas de exteriores.** Valen
$$
\begin{aligned}
   3F_0 &\ge s(s-1+2b+2g)-S-4C+2C_2+3C_3,\\
  12D_0 &\le s(s-1+5b+2g)+5C-S-C_2-6C_3.                             \tag{3}
\end{aligned}
$$
Para la primera use $l(l-1)\le lc+(3-q)l$ y sume sobre todas las
rectas distintas de $A$. El lado izquierdo suma $s(s-1)$ porque cada
pareja aparece una vez. Se tiene $\sum lc=S+4C-\sum q c$.
Use también $3\sum_{q=1}1\ge gs-C_1$ en (2). Para la segunda, la tabla
indica una cota superior para la contribución local a
$12D_0-\sum l(l-1)$.

| $q$ | Cota |
|---|---:|
| 3 | $-c(c+1)$ |
| 2 | $5l+c(4-c)$ |
| 1 | $2l+c(5-c)$ |
| 0 | $c(5-c)$ |

Es igualdad para $c>0$ al sustituir $l=c+4-q$. Para $c=0$ se comprueba
con $1\le l\le4-q$. Sumar la tabla da (3).

## 3. El tablero reducido

Ponga $\epsilon=[b+g=0]$ y defina
$$
 \begin{aligned}
 G&=2b+g-1+3\epsilon,\qquad W=s+G,\\
 D&=D_0+s\epsilon,\qquad F=F_0+s\epsilon,\qquad y=y_0+s\epsilon .
 \end{aligned}
$$
Estas serán las cantidades restantes. Deje el intervalo de $A$ en el
extremo derecho. El tablero de Tres pesos tiene abajo $3p+2b+g-4$ filas
de ancho $s$. Retire de abajo $p-1-\epsilon$ franjas completas de altura
tres marcando toda la fila superior de cada una. En efecto ese número es
no negativo, y cada franja consume $s$ unidades de $T,D,J$ sin cambiar
$R$ ni $\Lambda$. Las edades dos no pueden ser alcanzadas antes por otras
marcas porque en la última columna falta la sucesora horizontal y en las
demás ambas sucesoras están dentro de la franja y sin marca.

Quedan $G$ filas completas y encima el triángulo de lado $s$ con sus cortes.
El área es
$$
                    B=sG+\frac{s(s+1)-S-C}{2}.
$$
El ancho es a lo sumo $s$ y la altura a lo sumo $W$. Distribuya en $[0,s)$
intervalos disjuntos de longitudes los $c>0$, dejando $s-C$ posiciones sin
intervalo. Las alturas $h_x$ de las columnas, con $0\le x<s$, son
$W-x$ en posiciones sin intervalo y $W-e$ en todas las posiciones de un
intervalo con extremo derecho $e$ excluido. Son no crecientes.

**Si $y\le0$.** Bastan
$$
         F\ge W+s,\qquad D\le\sum_{0\le2j+1<s}\lfloor h_{2j+1}/2\rfloor .   \tag{4}
$$
En efecto, el segundo miembro cuenta cuadrados alineados de dos por dos.
Tomamos $D$ formando un ideal en la cuadrícula de cuadrados y marcamos la
esquina superior derecha en cada uno. El resto se cubre con los tres colores
de Dos caídas con unitarios, §3. La prueba es válida para las cantidades
restantes. En detalle, la primera sombra de las marcas del resto debe cubrir
sus $B-4D$ celdas y queremos exactamente $T-D$ marcas allí. Los colores dan
una cobertura con a lo sumo $(B-4D+W+s)/3\le T-D$ marcas por la cota de $F$.
Podemos completarla porque $B-4D-(T-D)=-y\ge0$. Los cuadrados conservan
sus edades. Para cualquier orden de los cortes, los cuadrados alineados
dejan fuera a lo sumo $W+s$ celdas.

**Si $y>0$.** Usaremos las dos franjas de altura tres de Tres pesos, §3.
Una de borde ocupa las últimas $v$ columnas de tres filas completas y
lleva marcas arriba. Consume $D=v$, $R=0$, $y=v$, $\Lambda=0$.
Una interior de ancho $v$ lleva marcas arriba y en la última celda de la
fila intermedia. Consume $D=v-1$, $R=1$, $y=v-2$, $\Lambda=2$.
Solo se usan anchos con $v\ge2$ en la interior. Las edades dos tienen ambas
sucesoras sin marca en la pieza, salvo la sucesora horizontal inexistente
en el caso de borde. Un cuadrado como en (4) consume $D=R=1$.

Después de usar franjas abajo, escriba $d_x$ para la altura retirada de
cada columna. En cada par de columnas consecutivas $i,i+1$ con $i$ par,
podemos usar tantos cuadrados como entren en su intervalo común. Si las
alturas originales son $h_x$, los cuadrados así disponibles dejan fuera
a lo sumo
$$
                   W+s+\sum_{x=1}^{s-1}|d_x-d_{x-1}|                 \tag{5}
$$
celdas de la región restante. En cada par se pierden a lo sumo la
diferencia de las alturas originales, la diferencia absoluta de las
retiradas y dos celdas por paridad. Las primeras diferencias y una
eventual columna final sin pareja suman a lo sumo $W$.

**Criterio uniforme.** Defina
$$
 z=\begin{cases}
  3 &\text{si }G\ge3,\\
  5 &\text{si }G<3,\ b+g>0,\\
  10&\text{si }b+g=0 .
 \end{cases}
 \qquad
 \text{Basta}\qquad \Lambda\ge W+s+z .                                \tag{6}
$$

Para $y\le0$ se cumple $B-4D=\Lambda-y$ y
$F=2\Lambda+y\ge\Lambda$, pues $T-J\ge0$ por (2). En efecto
$\Lambda-R$ cuenta una unidad por cada rayo de un unitario de $A$
y cada recta enteramente exterior. Así se aplica (4).

Para $y>0$ queremos consumir exactamente ese valor con franjas. Si $G\ge3$
basta una de borde de ancho $y\le s$.
Si $G<3$ y $b+g>0$ hay a lo sumo un doble. Por el §1 hay dos grupos
de triples con cortes de tamaño al menos tres. Dejemos uno de esos cortes,
de tamaño $e$, en el extremo derecho de $[0,s)$. Las primeras $s-e$
columnas tienen altura al menos $G+e\ge3$. Como $y\le s-C_3\le s-e-3$,
cabe a la izquierda una franja interior de ancho $y+2$. Hay $R\ge1$,
pues en este caso $D>0$ implica por (2) que alguna recta cuenta en $R$.

Si $b+g=0$, tenemos $G=2$ y tres cortes de triples de tamaño al menos
cuatro. Ponga el menor de esos tres, de tamaño $e$, en el extremo derecho.
Las primeras $s-e$ columnas tienen altura al menos seis. Además
$$
           y\le2s-C_3\le2s-3e\le2(s-e-2).
$$
Una o dos franjas interiores de ancho a lo sumo $s-e$ permiten consumir
ese valor, pues cada una puede consumir de uno a $s-e-2$. Hay $R\ge2$
por el §2. Se ponen a la izquierda con la mayor debajo.

En todos los casos quedan $D'=R'\ge0$ y área $4D'+\Lambda-2m$, donde
$m$ es la cantidad de franjas interiores. La variación de los $d_x$ en
(5) es a lo sumo tres por franja. Por la elección de $z$ caben los $D'$
cuadrados. Se marcan todas las celdas sin pieza. Queda probado (6).

## 4. Fuera del rango finito

Escriba $\Gamma=\Lambda-2b-g$. Si $b+g=0$ basta
$\Gamma\ge2s+12$ para (6). En los demás casos basta
$\Gamma\ge2s+4$, o incluso $\Gamma\ge2s+2$ si $G\ge3$.

Para $b+g\ge11$, cada rayo de doble aporta a $\Lambda$ al menos
$(l-c)/2$ y cada rayo de unitario al menos $2(l-c)/3$. Así
$$
      \Gamma\ge(s/2-2)b+(2s/3-1)g-2s/3\ge2s+2
$$
por $s\ge9$. Aquí $G\ge3$.

Supongamos ahora $s\ge25$. Para $k\ge19$, use (3),
$2\Lambda=F_0-y_0$, $S\le(K-1)C$ y $C\le s$. Resulta
$$
          6\Gamma\ge s(k-7)+(2s-12)b+(2s-6)g+2C_2+6C_3.
$$
Con $b+g>0$ el exceso sobre $12s$ es al menos $38$.
Con $b+g=0$ se tiene $C_3\ge12$, como se requiere.

Para $k\le18$ cuente las $Kk$ parejas entre los $K$ exteriores de una
recta máxima y los de fuera de ella. En cada recta distinta de $A$ sea
$\gamma$ su aporte a $\Lambda$ en (2), restando $2l/s$ si $q=2$
y $l/s$ si $q=1$. Su suma es $\Gamma$. La recta máxima aporta
$c+\gamma\ge K-4$. Cualquier otra cubre a lo sumo $l-1$ de las parejas
indicadas y
$$
                            l-1\le\tfrac32(c+\gamma).
$$
Para $q=0$ se comprueba con $l=2,3$ y $l\ge4$. Para $q=3$ el término
$c$ ya vale $l-1$. Para $q=1,2$ y $l\ge2$ basta
$c+\gamma\ge l-1-2l/s\ge2(l-1)/3$. Con $l=1$ es inmediato.
Así
$$
                       \Gamma\ge\tfrac23(s-k)k-k-4.
$$
Para $s=25$ el lado derecho vale al menos $2s+4$ en $5\le k\le18$
y al menos $2s+12$ en $7\le k\le18$. Basta evaluar los extremos por
concavidad. La pendiente en $s$ supera dos. Por (1) esto cubre los
casos restantes de $s\ge25$.

## 5. Verificación finita con los tamaños de los cortes

Quedan $9\le s\le24$ y $b+g\le10$. El
[programa en C++17](control_peso_comun_en_el_exterior.cpp) usa solo los
tamaños positivos de los cortes, con repeticiones, sin fijar los pesos
$q$ de sus rectas. Se admiten datos que no proceden de ninguna geometría.

Por cada $s$ y cada pareja no negativa $b,g$ en el rango indicado, recorra
todas las listas no crecientes $c_1,\ldots,c_j$ de enteros positivos de
suma $C\le s$. Imponga estas restricciones.

1. $c_1\le s-6$, y $c_1\le s-8$ cuando $b=0$, por (1) y $c_i\le K-1$.
   También $c_1+c_2\le s-1$ porque dos rectas tienen a lo sumo un punto
   común y cada $c_i$ es al menos una unidad menor que su $l$.
2. Hay al menos tres cortes de tamaño al menos dos.
   Con $v=(3-b)_+$, hay al menos $v$ cortes de tamaño al menos
   $a$, donde $a=3$ si $b>0$ y $a=4$ si $b=0$.
   En efecto, al menos $v$ de los tres centros del §1 son triples.
3. Si $g=0$ hay al menos cinco cortes, por el §2.

Sea $H$ la suma de los tres menores cortes de tamaño al menos dos, más
dos si $g=0$. Sea $c_t$ la suma de los $v$ menores cortes de tamaño al
menos $a$, más cuatro si $b+g=0$. Una suma vacía es cero.
Se cumplen
$$
              C_2+C_3\ge H,\qquad C_3\ge c_t .
$$
En efecto, las tres rectas del §1 aportan al menos las sumas indicadas
antes de las adiciones. Cuando $g=0$ hay al menos dos grupos adicionales
de tamaño tres o más sobre centros. Sus cortes miden al menos uno cada
uno, y al menos dos cuando $b=0$.

Ponga $c_d=(H-c_t)_+$. En las dos cotas (3) se pueden sustituir
$C_2,C_3$ por $c_d,c_t$ respectivamente. En efecto, ambas combinaciones
$C_2+6C_3$ y $2C_2+3C_3$ son crecientes en $C_2+C_3$ y en $C_3$,
y $C_2+C_3\ge\max(H,c_t)=c_d+c_t$.

Obtenga así $D_{\max}$ y $F_{\min}$ por (3), redondeando hacia abajo la
cota de $D_0$ y hacia arriba la de $F_0$, usando también $F_0\ge s(b+g)$
y agregando $s\epsilon$ a ambas. Tome $y_{\max}=C-c_t+s\epsilon$.
Si
$$
                   F_{\min}-y_{\max}\ge2(W+s+z)
$$
sirve (6) uniformemente. En los perfiles restantes tome los cortes en orden
no creciente desde la izquierda y ponga a continuación las posiciones sin
intervalo.

Para $y\le0$ el programa verifica (4) en todos estos perfiles. Usa
$F_{\min}$ y la cota
$$
                D\le\min(D_{\max},\lfloor(2B-F_{\min})/8\rfloor)
$$
por la fórmula de $F$ del §3. Para $y>0$ recorre
$$
 \begin{aligned}
  1&\le y\le y_{\max},\\
  y+1+\epsilon&\le D\le D_{\max},\qquad
  8D\le 2B-F_{\min}+3y .
 \end{aligned}
$$
En efecto, con $y>0$ se tiene $R\ge1$ si $\epsilon=0$ por (2),
y $R\ge2$ si $\epsilon=1$ por el §2.

En cada pareja $D,y$ ensaye $t=0,1$ para la cantidad de dominós y
$m=0,1,2$ para la de franjas interiores. Un dominó vertical lleva marcada
la celda de arriba y consume $D=0,R=1,y=-1$. Las siguientes opciones
consumen $y+t$ unidades del parámetro $y$ antes de instalar el dominó.

- Para $m=0$ use una franja de borde de ancho $y+t$ si $G\ge3$.
- Para $m=1$ use abajo a la izquierda una interior de ancho $y+2+t$.
- Para $m=2$ use abajo a la izquierda dos interiores de anchos no crecientes
  de abajo arriba, de suma $y+4+t$, cada uno al menos dos.

Cada ancho debe ser a lo sumo $s$ y todas las celdas deben estar en el
tablero. Si $t=1$, ensaye el dominó en las dos celdas superiores de cada
columna restante en que quepa. Faltan exactamente $D-y-m-t$ cuadrados.
Se descarta la opción si esta cantidad es negativa. Si los intervalos
restantes de las columnas son $[d_x,h'_x)$, el número de cuadrados
disponibles es al menos
$$
 \sum_{i\ {\rm par},\ 0\le i<s-1}
 \left\lfloor
 \frac{(\min(h'_i,h'_{i+1})-\max(d_i,d_{i+1}))_+}{2}
 \right\rfloor.
$$
Basta una opción con suficientes cuadrados. Solo se usan los necesarios y
se marcan todas las celdas sin pieza. Las edades dos están protegidas y las
cantidades de edades dos y uno determinan la de marcas.

Para reproducir el [registro](peso_comun_en_el_exterior.log), con aserciones activas,
ejecute

~~~sh
c++ -std=c++17 -O3 control_peso_comun_en_el_exterior.cpp -o control_peso_comun_en_el_exterior
./control_peso_comun_en_el_exterior | diff - peso_comun_en_el_exterior.log
~~~

De los 1 262 372 perfiles, 1 234 987 satisfacen la prueba uniforme.
En los restantes 27 385 se comprobó la cota para $y\le0$ y se resolvieron
las 10 551 114 parejas con $y>0$. De estas, 14 usaron el dominó en el orden
de búsqueda indicado por el programa. No quedaron casos pendientes. $\square$
