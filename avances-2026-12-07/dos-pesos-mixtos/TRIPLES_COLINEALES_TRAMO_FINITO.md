# El tramo finito para tres o más triples colineales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos, con clases de tamaño uno, dos o tres. Supongamos que en la
simplificación los $p\ge3$ triples están en una recta $A$. Sean $r$ el
rango del dual y $h$ el vector de su complejo de independencia. Si
$h_{r-2}\ge h_{r-3}$, entonces $h$ es una O-sucesión pura.

Cuando no hay dobles fuera de $A$ sirve
[Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md), que abreviamos PC.
Para uno se aplica [Un doble fuera](UN_DOBLE_FUERA_DE_LOS_TRIPLES.md).
Para dos o más y masa exterior desde 43 sirve
[Reparto de los triples borrados](REPARTO_DE_TRIPLES_BORRADOS.md),
abreviado RB. Aquí completamos el último caso para masa inferior a 43.

Aplicamos RB, §§1 a 4. Podemos suponer seis puntos o más fuera de cada recta.
En $A$ hay, además de los triples, $b$ dobles y $g$ unitarios.
Fuera hay $a\ge2$ dobles y $X$ unitarios. Usaremos
$$
 n=X+a\ge6,\qquad 8\le s=X+2a\le42,\qquad S=X-a=s-3a\ge0.
$$
Para cada recta distinta de $A$ escribimos $u,z$ para sus cantidades de
unitarios y dobles exteriores, $l=u+2z$, $q$ para el peso del punto
de $A$ si existe y cero en otro caso. Definimos
$c=(l+q-4)_+$, $c'=c-z[q=3]$. Por (1) de RB en la geometría original
$$
                     \sum c'\le X-(p-2)a\le S.                    \tag{1}
$$
Conservamos el triple de un grupo de **masa exterior máxima entre los
grupos de todos los triples**. Los demás se borran. En el núcleo $N_0$
ponemos $G=2b+g-1$, $W=s+G$, $W_0=\min(s,W)$ y $U=W+W_0$.

## 2. Tres listas

Repartimos los cortes positivos fuera de $A$ en $N_0$ en tres listas no
crecientes, permitiendo repeticiones.

* $T$ contiene los de las rectas por el triple conservado.
* $B$ contiene los de grupos de triples borrados de masa exterior al menos
  cinco. Sus longitudes son las masas menos cuatro.
* $L$ contiene el resto. Son los cortes positivos de las rectas con
  $q\le2$ ya en la geometría original.

Para una lista $V$ denotamos por $|V|$ la cantidad de entradas, $\sum V$
la suma y $\sum V^2$ la suma de sus cuadrados. Escribimos
$$
 \begin{gathered}
 \tau=\sum T=a+e,\quad C=\sum B+\sum L,\quad
 P=\sum T^2,\quad Q=\sum B^2+\sum L^2,\\
 d_B=\sum_{j\in B}\left(j+3-\min(a,\lfloor(j+4)/2\rfloor)\right).
 \end{gathered}
$$
En particular $C$ no incluye el triple conservado ni los cortes perdidos
al borrar triples. Las restricciones usadas son
$$
\begin{aligned}
 &0\le e\le S,\qquad \tau+|T|\le s,\qquad
            \sum_{t\in T}\lfloor(t+1)/2\rfloor\ge a,\\
 &j\le T_1-3\quad(j\in B),\qquad
 e+d_B+\sum L\le S,\qquad
 \tau+C\le s-\max(4,3|B|),\\
 &p\le p_*:=2+\left\lfloor(X-e-d_B-\sum L)/a\right\rfloor .
\end{aligned}                                                       \tag{2}
$$
En efecto, los grupos que dan $T$ tienen masas $t+1$ y contienen
todos los dobles exteriores. Su aporte a (1) es $e$. Para $j\in B$
se tenía $c'=j+3-z$ antes del borrado y la masa $j+4$ no supera
$T_1+1$. La penúltima cota sale del ahorro $E$ de RB, §2.

**Caso directo con seis exteriores.** Si $s=8$, $b=g=0$ y $T_1=1$,
tenemos $a=2$, $X=4$ y todas las masas de todos los grupos de los
triples son a lo sumo dos. Los seis exteriores tienen rango tres.
De estar en una recta, esta no podría contener un triple y aportaría
$8-4>S$ a (1). El dual de la restricción a ellos admite un ideal puro
por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Sus maximales tienen grado cinco.

Insertamos todos los triples por escaleras como en RB, §3, aquí sin
redistribuir. En el primer paso el bloque inicial de masa cero se omite.
Las esquinas son $(t-1,s-t-1)$ para los cortes interiores de la
composición de grupos. Para $i+j\le s-3$ el intervalo
$[i+1,s-1-j]$ contiene al menos dos enteros de $[1,s-1]$ y así algún
corte, de modo que se incluye la proyección. La fórmula de la serie
de RB sigue siendo válida, pues con bloque de masa cero en la primera
escalera la composición solo tiene los grupos exteriores. En los demás
pasos basta que los saltos sean a lo sumo cuatro. Esto resuelve el caso.

## 3. Cotas para el núcleo

Las variables de las rectas se refieren ahora a $N_0$ salvo indicación
contraria. Sean $D,J$ las cantidades requeridas de edades dos y uno,
$y=2D-J$, $R=J-D$ y $F$ la suma de números de rectas menos uno sobre
los unitarios de $N_0$. Sea $m_3$ el número de rectas de masa tres.
Por RB, §4, y (1) de
[Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md),
$$
\begin{aligned}
 H&=sG+\frac{s(s+1)-P-Q-\tau-C}{2},&
 8D&=2H-F+3y,\\
 D&=\sum_{q\le2}(l+q-3)_+\ge C+|B|+|L|,&
 y&=D-R=C-m_3,\\
 R&=\#\{q\le2:l+q\ge3\}\ge
             \max(1,\lceil(bs-C)/2\rceil).
\end{aligned}                                                       \tag{3}
$$
$H$ es el área del tablero. El término uno de la última cota vale porque
alguna recta por un doble evita al único triple, por rango tres.
Las rectas con $q=2$ suman $bs$ de masa exterior, cada una a lo sumo
$2+c$. Esas rectas cuentan para $R$.

Usamos además las desigualdades
$$
\begin{aligned}
 F&\ge X(b+g)+g,\qquad y\le C-(bX-n(n-1))_+,\\
 F+y&\ge Xg+C,\\
 3F&\ge X(s-1+2b+2g)-P-\tau-Q-4C+2a,\\
 3F&\ge X(s-1+2b+2g)-(X+a)S,\\
 F&\ge X(a+b+g)-aS,\\
 12D&\le s(s-1+5b+2g)+5(\tau+C)-P-Q-6\tau+2a(n-1+b+g).
\end{aligned}                                                       \tag{4}
$$

En el núcleo vale $F=X(b+g)+N_1+\sum_{q=0}u$, siendo $N_1$ el número
de grupos de todos los unitarios de $A$. En efecto cada unitario exterior
ve $1+b+g$ rectas hacia $A$ y cada unitario de $A$ tiene grupos y la
propia $A$. Esto da la primera cota pues $N_1\ge g$.
De las $bX$ parejas de dobles de $A$ y unitarios exteriores, las que
dejan de formar recta ordinaria se cargan a parejas ordenadas de
exteriores en su recta, empezando por el unitario. No se repite una pareja
ordenada, pues su recta determina el doble de $A$. Se deduce la cota
de $y$. Además $m_3\le bX+N_1+\sum_{q=0}u$ separando según $q=2,1,0$.
Así se obtiene la segunda fila.

Para la tercera, repetimos en $N_0$ la cuenta de (8) de RB. En efecto
$$
 X(s-1)=\sum u(l-1)\le \sum uc+X(b+2g)+3\sum_{q=0}u,\qquad
 3N_1\ge gX-\sum_{q=1}c .
$$
Para $q\le2$, $(u+[q=1])c\le c(c+4)$. Para $q=3$ se tiene
$uc=c(c+1)-2zc$ y la suma de $zc$ alcanza al menos $a$ pues todo grupo
con un doble tiene $c\ge1$. Sustituyendo se prueba la tercera fila.

La cuarta fila es (8) de RB con $K\le X$. Su prueba usa (1) y sigue
valiendo para cualquier triple conservado. Para la quinta usamos también
las rectas originales, en las que $X(b+g)+N_1+\sum_{q=0}u\le F$.
Contamos $Xa=\sum uz$ y usamos
$$
                      uz-[q=1]-u[q=0]\le a c'.
$$
Para $q=3$ o $2$ y $z\ge1$, o para $q=1$ o $0$ y $z\ge2$, se tiene
$c'\ge u$. Para $q=1,z=1$ queda $u-1\le a(u-1)_+$. Los casos restantes
tienen lado izquierdo no positivo.

Finalmente aplicamos en $N_0$ la tabla local de PC, §2, junto a (3)
de esa nota. La tabla usa solo $l,q,c$. Ahora $\sum l(l-1)$ cuenta
$s(s-1)$ más dos por cada vez adicional en que se cuenta la pareja
interna de un doble exterior. Hay a lo sumo $n+b+g$ rectas por ese
doble. Esto da la última fila omitiendo la deducción por $q=2$.

### Dos rectas elegidas

Si $T_1\ge4$ tomamos una recta de corte $T_1$ y $q=3$. Si $C>0$
tomamos una recta del corte máximo de $B,L$, con preferencia por $B$
en caso de empate. Para $B$ se exige $q=0$, para $L$ se admite
$q=0,1,2$.

En cada elección por separado, para su longitud $c$, recorremos
$$
  0\le z\le a,\quad 0\le u=c+4-q-2z\le X,\quad
  [q=1]\le g,\quad [q=2]\le b.
$$
Sea $h_*=u+z+[q>0]$, $w=n+b+g+1-h_*$,
$v=X-u+g-[q=1]$. Hay $h_*$ puntos sobre la recta en $N_0$,
quedan $w$ fuera y $v$ de estos son unitarios.
Exigimos $w+p_*-1-[\text{elección de }B]\ge6$ por los exteriores en
la geometría original. Las cuentas de (8) y (9) de RB aplicadas a esta
recta dan
$$
 \begin{aligned}
 F&\ge uw-\binom w2+v(h_*-1),\\
 y&\le C-(a-z+b-[q=2])(u+[q=1]-w+1)_+
              -v(z+[q=2]-w+1)_+ .
 \end{aligned}                                                      \tag{5}
$$
En la primera se aprovechan solo $u$ unitarios de la recta. En la segunda
se descuentan las parejas ordinarias de un doble y un unitario que cruzan
la recta. Ambas cuentas valen para cualquier recta y permiten $u=0$.
Tomamos el mínimo del lado derecho para $F$ y el máximo para $y$
entre las posibilidades de la elección, descartando el perfil si
no hay ninguna.

## 4. Colocaciones suficientes

Para $f\le F$ e $Y\ge y$ se aplica primero (6) de RB. Llamamos
**criterio directo** a
$$
 f\ge U-2,\qquad
 \big(Y\le0,\ f-3Y\ge2U-7\big)
 \quad\text{o, con la misma condición inicial,}\quad
 f-Y\ge2(U+z_*),\qquad z_*=\begin{cases}3&G\ge3,\\5&G<3.\end{cases}   \tag{6}
$$
En los demás casos usamos la prescripción de RB, §2. Para
$j=\lceil|B|/2\rceil$ ponemos los primeros $j$ cortes de $B$ de
derecha a izquierda como en (4) de RB. Cada uno deja cuatro posiciones
libres a su derecha, salvo que para $G=-1$ el primero deja tres.
Los restantes de $B$, junto con $T,L$, se ponen en orden no creciente
desde la izquierda. Las posiciones intermedias quedan libres y se
reserva $[s,W)$ para $A$ si $G>0$. Las alturas $h_i$ para
$0\le i<W_0$ son $W-i$ en posiciones libres y $W-e'$ si el corte
acaba en $e'$ excluido.

**Para $y\le0$.** Con $h_{W_0}=0$ sean
$$
 N_c=\sum_{i<W_0,\ i\ {\rm impar}}\lfloor h_i/2\rfloor,\qquad
 \sigma=2\sum_{\substack{i<W_0,\ i\ {\rm par}\\h_i>h_{i+1}}}
             ((h_i\bmod2)+(h_{i+1}\bmod2)).
$$
Basta $D\le N_c$ y además $F\ge U-2$ o $F+y\ge\sigma$.
La primera alternativa usa los tres colores de RB, §4. La segunda usa
[Ajustes de sombras](AJUSTES_DE_SOMBRAS.md), §3, con cero rectángulos
y $N_c-D$ cuadrados desarmados. En efecto $\sigma$ es dos veces el
número de cuadrados con cardinal impar. En cada par de alturas desiguales
la imparidad de la mayor deja un cuadrado con una celda y la de la menor
uno con tres. El criterio (6) de esa nota para este caso se reduce a
$F+y\ge\sigma$ al sustituir $8(N_c-D)=F-3y-2(H-4N_c)$.

**Para $y>0$.** Por (2) y (3) tenemos $y\le C\le n-4\le s-6$.
Usamos una franja de altura tres como en PC, §3. Con alturas retiradas
$d_i$, el número de cuadrados disponibles es al menos
$$
             N(d)=\sum_{i<W_0,\ i\ {\rm impar}}
       \left\lfloor (h_i-\max(d_{i-1},d_i))_+/2\right\rfloor .
$$
Una franja interior da $d_i=3[i<y+2]$ y basta $D\le y+1+N(d)$,
pues consume $y+1$ de $D$ y uno de $R\ge1$. Cabe en las tres primeras
filas de ancho al menos $s-4$. Si $G\ge3$ podemos usar la de borde
$d_i=3[i\ge W_0-y]$ y basta $D\le y+N(d)$.

**Interpolación.** Para los pares $(D,y)$ restantes usamos
[Tableros de dos triples](TABLEROS_DE_DOS_TRIPLES.md), §2. Para un
patrón de marcas recorremos el tablero en orden lexicográfico decreciente,
añadiendo cada celda que aún no esté en la segunda sombra. Recorremos
después en orden inverso los posibles centros de los grupos de ese lema.
Para un centro tomamos todas las ausencias de la primera sombra inicial
que el centro cubre en un paso, incluyéndolo si era ausencia. Solo
aceptamos el grupo si tiene al menos dos elementos y ninguno ya usado.
Aplicamos el intervalo (3) de esa nota. También vale para $D=0$ tomando
el prefijo vacío.

Los patrones para celdas $(i,j')$ son los siguientes, con todos los
residuos de los parámetros.

* $i+j'\equiv r\pmod3$.
* $i+r$ y $j'+q$ congruentes con un mismo residuo no nulo módulo tres.
* $i\equiv r$ o, en un ensayo separado, $j'\equiv r$ módulo tres.
* $i+j'$ congruente con $r$ o $r-1$ módulo cuatro.
* Para $0\le k\le\lfloor\min(W_0,h_0)/3\rfloor$, en los cuadrados completos
  de tres por tres de la cuadrícula con origen cero con
  $\lfloor i/3\rfloor+\lfloor j'/3\rfloor<k$ se marcan las coordenadas
  congruentes con un mismo residuo no nulo módulo tres. Fuera de esos
  cuadrados se toman las celdas maximales dentro de su propio cuadrado
  de la cuadrícula de dos por dos.

Si $B$ es vacía también probamos la interpolación desplazando los
cortes de $T,L$ a la derecha cualquier cantidad entera de posiciones
libres sin entrar en el intervalo de $A$. La inclusión de RB, §3,
sigue valiendo, pues no se necesita ningún corte (4) de RB y basta
$Z<s$, $Z+U'<W$ para las coordenadas del tablero $Z,U'$.

## 5. Barrido y reproducción

Como $n\ge6$ y $a\le X$ tenemos $X\ge3$. Si $b+g\ge41$ y $X\ge7$,
$(X-4)(b+g)\ge14X+4$, con lo que $F\ge X(b+g)$ da (10) de RB y basta.
Para $3\le X\le6$ y $b+g=41$ el control verifica (6) con
$$
             f=X(b+g)+g,\qquad Y=n-4-(bX-n(n-1))_+.
$$
Aumentar $g$ conserva las condiciones. Si $b\ge41$ se puede partir
de $b=41,g=0$ y aumentar $b$ primero. Entonces $bX>n(n-1)$ porque
$n\le2X$, así que por unidad $Y$ baja en $X$, $f$ sube en $X$ y
$U$ sube en dos.

Restan $8\le s\le42$, $2\le a\le\lfloor s/3\rfloor$,
$X=s-2a$, $n\ge6$, $b,g\ge0$ y $b+g\le40$.
El [control C++17](control_triples_colineales_tramo_finito.cpp)
procede así.

1. Se ensaya (6) con el $Y$ anterior y el máximo de las cotas de
   $X(b+g)+g$ y la cuarta fila de (4), redondeando hacia arriba.
2. Si no basta, se recorren todas las listas $T,B,L$ de (2), en ese orden,
   salvo el caso directo del §2. Al extender un prefijo de $L$ con
   presupuesto restante $m$ para su suma y tope $t$ para la nueva parte,
   $Q+4C$ crece a lo sumo $(\min(m,t)+4)m$ y $C$ a lo sumo $m$.
   Si ya sirve (6) con la primera y tercera filas de (4) para esos extremos
   se omite el prefijo y sus extensiones.
3. Se cuenta entonces un perfil. Se aplica (6) con las cotas de $F,y$
   de la primera, tercera y quinta filas de (4) y luego incorporando (5).
   Los perfiles sin opciones en alguna elección de (5) se excluyen.
4. Para cada perfil restante se usan los pares enteros $(D,y)$ compatibles
   con (3), con las cotas $F\ge f$, $y\le Y$ del paso anterior y con las
   filas segunda y última de (4). El valor exacto es $F=2H-8D+3y$.
   Las cotas superiores sobre $D$ con numerador negativo pueden redondearse
   hacia cero, lo que solo amplía el barrido. Antes de listar los pares
   se ensayan los criterios de cuadrados y franjas para conjuntos enteros
   de ellos usando una cota superior de $D$ y las cotas inferiores $f$ y
   $Xg+C$ para $F$ y $F+y$. Se aplica el §4 a todos los pares sin cubrir.

Se contaron 3 741 772 perfiles. De ellos, 1 539 083 usaron el criterio
directo y 69 se excluyeron por las elecciones de rectas. Quedaron
2 202 620 en el paso 4. Solo 8 195 precisaron interpolación, con
16 854 pares, de los que diez requirieron desplazar los cortes en
estos ensayos. No hubo pendientes. Para reproducir el
[registro](triples_colineales_tramo_finito.log) con aserciones activas

~~~sh
c++ -std=c++17 -O3 control_triples_colineales_tramo_finito.cpp -o control_triples_colineales_tramo_finito
./control_triples_colineales_tramo_finito
~~~

Las marcas obtenidas realizan el tablero del núcleo. El reparto y la
inserción de RB, §§2 y 3, dan la serie y la pureza para $N$.
Esto termina la prueba candidata. $\square$
