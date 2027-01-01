# Tres cortes para los triples de rango tres y masa desde 48

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y tablero

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres
sin lazos, con clases paralelas de tamaños uno, dos o tres en cantidades
$u,b,t$. Supongamos que los triples tienen rango tres, toda recta deja al
menos seis puntos de la simplificación fuera,
$u\le34$ y $W=u+2b+3t-4\ge44$. Sean $r=W+1$ el rango del dual y $h$ el
vector de su complejo de independencia. Si $h_{r-2}\ge h_{r-3}$, entonces
$h$ es una O-sucesión pura.

Usamos [Tres pesos](TRES_PESOS_DOS_CAIDAS.md), abreviado TP,
[Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md), RT,
[Bandas de triples](BANDAS_DE_TRIPLES.md), BT, y
[Filas con dos cortes](FILAS_CON_DOS_CORTES.md), FC.
Los argumentos numéricos previos a los umbrales en esas notas valen en
el presente rango. Tenemos $u\ge1$ por $W\le4u+2$ de TP, §4.
El siguiente cálculo distingue las cantidades de puntos de cada peso en
las dos rectas de mayor masa. La tercera recta solo se usa por la longitud
del corte cuando todavía hace falta.

Escriba $n=u+b+t$ para el número de puntos. Para una recta sean
$i,l,p$ sus cantidades de unitarios, dobles y triples,
$w=i+2l+3p$ y $c=(w-4)_+$. La suma de las longitudes de los cortes $c$
no excede $W$ por la hipótesis sobre $h$. Ponemos
$$
 \begin{gathered}
 H=h_{r-2}=\binom{W+1}2-\sum\binom{c+1}2,\quad
 D=H-h_{r-1},\quad J=h_{r-1}-h_r,\\
 \sigma=D-J,\qquad y=2D-J=D+\sigma,\qquad
 \Lambda=h_r-D,\qquad F=3h_r-h_{r-1}.
 \end{gathered}
$$
El tablero se construye como en TP, §2. Del triángulo de celdas enteras
no negativas $x+z<W$ se quitan los subtriángulos
$x\ge a,\ z\ge W-a-c$ para los cortes positivos colocados en intervalos
$[a,a+c)$ disjuntos. Su área es $H$. La edad es la distancia hasta una
marca moviéndose hacia la derecha o hacia arriba. Basta realizar $D$
edades dos, $J$ edades uno y el resto marcas, pues cada marca en $(x,z)$
da el maximal de exponentes $(x,z,r-x-z)$. Por TP
$$
 H=3D-\sigma+\Lambda=3y-4\sigma+\Lambda,\quad
 F=2\Lambda+y,\quad 5\Lambda=3F-H-4\sigma,\quad
 5y=2H-F+8\sigma.                                                   \tag{1}
$$

Usamos $P(k)=k(k-1)/2$ para $k\ge0$ y corchetes para indicadores.
Sean $B=\max c$, $K=W-B$, $m=\max p$. Hay al menos tres cortes de
longitud dos o más, tomando las parejas de tres triples independientes.
Definimos
$$
 \tau=1-t+\sum(p-1)_+,\quad S=u+t-m-b-2\tau,\quad
 R=\#\{p=0,\ w\ge3\},\quad m_3=\#\{w=3\}.
$$
Con $f_x$ rectas por el punto $x$, $F$ suma $f_x-1$ sobre los unitarios.
Si $F_3$ es la suma análoga sobre los triples,
$$
       \sigma=\tau-R,\qquad y=F_3-m_3-\left(W-\sum c\right).          \tag{2}
$$
Usamos los límites de RT, §2, BT, §2, y FC, §2,
$$
\begin{aligned}
 &2\le m<t,\qquad 2t+b\le u+7,\qquad i\le u-(2t+b-9)_+,\\
 &\max((m-1)(t-m),\lceil(t-1)(t-m)/m\rceil)
                       \le\tau\le P(t-1)-P(m-1),\qquad S\ge0,\\
 &b_*=\begin{cases}
 0&m=2,\\
 (b-\lfloor S/(m-2)\rfloor)_+&m>2,
 \end{cases}
 \quad B\ge3m+2b_*-4,\\
 &K\ge\max(8,2(\tau+t-m),(2t+b-9)_++3(t-m)),\\
 &D\ge D_0=\max((m-1)K,(t-m)u+m(2\tau-t+2)-t-\tau).
\end{aligned}                                                       \tag{3}
$$
En concreto, si $a$ es el máximo de unitarios por recta, RT da
$2t+b\le u-a+9$ y $a\ge2$. Cada recta con $m$ triples contiene al
menos $b_*$ dobles, usando solo $G\ge0$ en FC. Para la primera cota de
$D$ elegimos uno de esos triples. Las rectas que lo evitan y que pasan
por los otros $m-1$ triples de la misma recta contribuyen por lo menos
$K$ por cada uno, como en BT.

## 2. Una o dos rectas con datos de pesos

Etiquetamos con $(i,l,p)$ una recta de corte $B$ o las dos de los mayores
cortes $B,x$, $B\ge x$. Los empates se resuelven arbitrariamente.
En una recta etiquetada se exige la masa $c+4$, cantidades entre cero y
los totales respectivos, $p\le m$, la primera línea de (3) y
$v=n-i-l-p\ge6$. Si $p=m$ se exige $l\ge b_*$. Si $p<m$ se exige
$b_*\le b-l+1$. En el segundo caso una recta de $m$ triples encuentra
a esta en a lo sumo un punto. Con dos etiquetas la suma de las partes
positivas de los excesos de los tres recuentos sobre los totales al
reunir las dos listas no puede pasar de uno.

En lo que sigue $\sum_*$ suma sobre las rectas etiquetadas. Defina
$$
 s_L=\begin{cases}c&p=0,\\i+l-1&p=1,\\i&p\ge2,\end{cases}
 \qquad \mu_L=[p=0](2-l-[w=2]).
$$
Por FC, §2, $0\le\sum s_L\le S$. Ponemos para las rectas restantes
$$
 \begin{aligned}
 s&=S-\sum_*s_L,& e&=W-\sum_*c,& r_0&=\sum_*[p=0],\\
 T&=\tau+t-1-\sum_*(p-1)_+,&
 Q&=P(t)-\sum_*P(p),& Z&=bt-\sum_*lp,\\
 P_1&=P(u)-\sum_*P(i),&
 P_2&=ub-\sum_*il,& P_3&=P(b)-\sum_*P(l).
 \end{aligned}
$$
Todos son no negativos. Los cinco últimos recuentos de parejas usan la
unicidad de la recta por dos puntos. Para cada peso con total $d$, la
cantidad en cualquier recta restante se acota por $d$, por $d-d_j+1$
con cada cantidad etiquetada $d_j$, y si hay dos, también por
$d-d_1-d_2+3$. Se usa que las tres rectas tienen a lo sumo tres
intersecciones por parejas. Para los triples incluimos además $m$ en
el mínimo y para los unitarios incluimos la cota de (3). Llame $i',l',p'$ a los tres mínimos.
Exigimos $T\le Q$ y $2Q\le p'T$ por suma sobre las restantes.

Si $c_*$ es el menor de los cortes etiquetados, cualquier otro corte se
acota por
$$
 C=\min\big(c_*,\,e-2(T-(p'-1)_+)_+,\,s+(3p'+2l'-4)_+\big).
$$
La segunda expresión usa $c\ge2(p-1)_+$ en las demás rectas.
La tercera usa $c\le s_L+(3p+2l-4)_+$, que para $p=1$ y $l>0$
se sigue de $l\le2l-1$. Exigimos $C\ge2$ y, si ninguna etiqueta
alcanza $m$ triples, $C\ge3m+2b_*-4$. Reducimos entonces
$$
 i'\gets\min(i',s+4,C+4),\qquad
 l'\gets\min(l',\lfloor(C+4)/2\rfloor).
$$
En particular al etiquetar la segunda recta se pueden exigir estas
últimas cotas de la primera etapa. Escribimos
$$
        \alpha=\max(i'+3,\min(C,i'+2l'-1)),\qquad
        M_*=\sum_*(\mu_L+s_L).
$$

## 3. Márgenes y valores de las dos edades

Las cotas superiores e inferiores se conservan al pasar de una a dos
etiquetas, usando siempre el extremo más fuerte. El programa usa cotas
enteras, con redondeo hacia arriba en las inferiores.

### Área y suma de incidencias

Usamos $H\le H_*$ y $F\ge f$ con
$$
\begin{aligned}
 H_*&=P(W+1)-\sum_*P(c+1)-\max(3T,9Q-6T+Z),\\
 3F&\ge uW-\sum_*ic-\min(i'e,(C+4)s),\\
 F&\ge iv-P(v)+(u-i)(n-v-1)\quad\text{por cada etiqueta.}
\end{aligned}                                                       \tag{4}
$$
Para el área cada $P(c+1)$ alcanza $3(p-1)_+$. También
$$
                 P(c+1)\ge9P(p)-6(p-1)_++lp .
$$
Para $p\ge2$ hay igualdad en la parte de los triples al tomar
$c=3p-4$. Cada doble añade dos al corte y al menos $p$ al término de
área. Para $p=1$ los $l$ dobles exigen $c\ge2l-1$ si $l>0$.
Para $p=0$ el lado derecho es cero.

En cada unitario se reparte la masa restante en sus rectas. Esto da
$3F\ge uW-\sum ic$ como en BT. Fuera de las etiquetas se tiene
$ic\le(C+4)s_L$. En efecto para $p=0$ usamos $i\le C+4$,
para $p=1$ sin dobles se tiene $c=s_L$ y en el resto con triples
$i\le s_L$. La última cota de (4) es la cuenta de BT con $v$ exteriores.

### Rectas sin triples y descuento en los triples

Ponemos $R'=R-r_0$. En las rectas sin triples que cuentan en $R'$
hay una pareja de dobles o una mixta de unitario y doble, o bien
al menos tres parejas de unitarios. Además
$il\le2[p=0,\ w\ge3]+l's_L$ en cada recta restante.
Para $p=0$ con $l\ge1$ se usa $i\le c+4-2l$ y $l(4-2l)\le2$.
Para $p>0$ con $l\ge1$ se usa $s_L\ge i$. Así
$$
       (P_2-l's)_+/2\le R'=\tau-\sigma-r_0
                    \le \lfloor P_1/3\rfloor+P_2+P_3.               \tag{5}
$$
Usamos $m_3\ge m_0$, tomando como $m_0$ el máximo de cero y
$$
 \begin{aligned}
 &(b-l)(i-v+1)_++(u-i)(l-v+1)_+\quad\text{por cada etiqueta},\\
 &P_2-l's-2P_1.
 \end{aligned}
$$
La primera es la cuenta de parejas ordinarias de BT a ambos lados de la
recta. Cada punto exterior tiene solo $v-1$ compañeros exteriores que
puedan impedir una recta ordinaria con un punto de la recta.
La segunda usa $il\le[w=3]+l's_L+2P(i)$ en las restantes.
Para $p=0$ con $l\ge2$ ya basta $l'c$ y para $l=1$ y $i\ge2$
basta $2P(i)$. Cuando se fija $\sigma$ elevamos $m_0$ si hace falta hasta
$$
                  m_1=\max\left(m_0,
         \left\lceil(12R'-2P_1-5P_2-12P_3)/7\right\rceil\right).     \tag{6}
$$
En efecto $2P(i)+5il+12P(l)$ alcanza doce para una recta sin triples
de masa al menos cuatro y alcanza cinco en masa tres.

Para $F_3$ ponemos
$$
 \begin{aligned}
 d&=\left\lceil 2p'(Q-T)/(p'-1)\right\rceil\quad(Q>T),\qquad
 d=0\quad(Q=T),\\
 F_3^*&=t(n-2)-\sum_*p(i+l+p-2)
      -\max(d,[\text{ninguna etiqueta con }m\text{ triples}]m(m-2+b_*)).
 \end{aligned}
$$
Se tiene $F_3\le F_3^*$ porque de $t(n-2)$ hay que restar
$p(i+l+p-2)$ por cada recta. En las restantes con $p\ge3$ la parte
$p(p-2)$ es $2p/(p-1)$ veces $P(p-1)$. La suma de estos $P(p-1)$ es
$Q-T$, y si es positiva entonces $p'\ge3$. También puede cobrarse por
separado una recta con $m$ triples cuando no figura en las etiquetas.
De (2) resulta
$$
                              y\le Y=F_3^*-m_0 .
$$

### El margen de las marcas

Conservamos como $L$ el máximo de las cotas inferiores de $\Lambda$
$$
\begin{aligned}
 &(f-Y)/2,\qquad(3f-H_*-4\sigma_{\max})/5,\\
 &M_*+\left\lceil\frac{2(P_1+P_2)-(\alpha-6)_+s}{6}\right\rceil-n+2,\\
 &M_*-S+s+\left\lceil\frac{2(P_1+P_2)-\alpha s}{6}\right\rceil
                         +b-2\tau-bt ,
\end{aligned}                                                       \tag{7}
$$
donde $\sigma_{\max}$ es la cota superior de (5).
La primera fila sale de (1). Las otras usan en las rectas restantes
$$
 P(i)+il\le3\mu_L+\alpha s_L/2-2[w=3].                              \tag{8}
$$
Para $p=0$ y $w\ge4$ usamos la identidad
$P(i)+il=3(2-l)+(i+3)c/2$. Para masas dos y tres se comprueba
directamente. Si $p>0$ y $l=0$ tenemos $P(i)\le i's_L/2$.
Si $p>0$ y $l>0$ usamos $i\le s_L$ e
$i+2l-1\le\min(C,i'+2l'-1)$ por $w\le C+4$.

En efecto, por FC, §2, con $I=\sum_{p>0}l$ se cumple
$$
 \Lambda=\sum\mu_L+b-2\tau-I,\qquad
 I\le bt,\qquad 2\tau+I+\sum s_L\le u+2b+t-2.
$$
Sumando (8) con estas dos cotas sobre $I$ y de momento omitiendo el
descuento de las masas tres se obtienen las dos últimas filas de (7).

### Pares que se deben verificar

Para $y\le0$ se usa la prueba por colores y cuadrados de
[Reparto de los triples borrados](REPARTO_DE_TRIPLES_BORRADOS.md), §4.
Se verifica en cada perfil
$$
 f\ge W+K-2,\qquad f\ge2(W+K)-7\ \text{o bien}\ L\ge W+K-3.            \tag{9}
$$
En efecto $F-3y\ge2(W+K)-7$ en ambos casos ya que
$F-3y=2\Lambda-2y$. Así hay suficientes cuadrados alineados al colocar
a la derecha el corte $B$ y basta la primera condición de (9) para los
colores.

Queda $y>0$. Por (1) y (5) se recorren las diferencias de (5) con
$8\sigma\ge f+5-2H_*$. Si
$$
       L\ge\max\big(W+2M,\ 2K+W+2-M\big),\qquad M=\lfloor W/3\rfloor,
$$
se omiten $\sigma\le-M$ por BT, §3, (4), con ancho exacto $K$.
Si $Y<1$ ya no queda nada.

Para una diferencia fija se usa como cota inferior $\lambda$ de $\Lambda$
el máximo de $L$ y
$$
\begin{aligned}
 &(3f-H_*-4\sigma)/5,\\
 &M_*+\left\lceil\frac{2(P_1+P_2)+4m_1-(\alpha-6)_+s}{6}\right\rceil-n+2,\\
 &M_*+P_1+P_2-4R'-\lfloor(\alpha-2)s/2\rfloor-n+2.
\end{aligned}                                                       \tag{10}
$$
La segunda línea usa (8) con el descuento de (6), pues las rectas de masa
tres no están etiquetadas. En la tercera, en lugar de (8), se usa
$P(i)+il\le\mu_L+4[p=0,\ w\ge3]+\alpha s_L/2$, por la misma identidad y
$3(2-l)\le2-l+4$ en masa al menos cuatro sin triples.
Queda por comprobar el intervalo entero
$$
 \max(D_0,1-\sigma)\le D\le
 \min\left(Y,F_3^*-m_1,
       \frac{2H_*-f+8\sigma}{5},\frac{H_*-\lambda+4\sigma}{3}\right)
       -\sigma .                                                     \tag{11}
$$
Los últimos dos términos son cotas sobre $y$ por (1). Si hay dos
etiquetas se conservan de la primera $f,L,Y$ y los límites para
$\sigma$. En (6), (8), (10) y $F_3^*-m_1$ de (11) se usan los
recuentos actualizados.

## 4. Una disposición para diferencias negativas

Sea $h_0=\lfloor W/6\rfloor$. Usamos una disposición de los cortes con
$B$ a la derecha y con a lo sumo $L_p$ celdas fuera de cuadrados completos
de la cuadrícula de dos por dos, donde
$$
 L_p=\min\left(W+K,
 W+\begin{cases}
 \lfloor S/2\rfloor&W\text{ par},\\
 \lfloor W/2\rfloor-\tau-t+2&W\text{ impar}.
 \end{cases}\right).
$$
La primera cota vale en cualquier orden con $B$ a la derecha por el
conteo por parejas de filas. Para la segunda usamos
[Ajustes de sombras](AJUSTES_DE_SOMBRAS.md), §2. Sean $o$ la cantidad
de cortes impares y $\delta=W-\sum c$. En el caso par la fórmula de
esa nota da pérdida a lo sumo $W+\delta/2$, con $\delta\le S$ por
(1) de FC. En el impar la pérdida no excede
$W+|o-\delta-1|/2$. Como $c-(c\bmod2)\ge2(p-1)_+$, se tiene
$o+\delta\le W-2(\tau+t-1)$ y se obtiene la cota.

Ponga
$$
 d=\left\lceil (L_p+9-\lambda)_+/4\right\rceil,\qquad
 w_8=\begin{cases} K&B\ge8,\\ W-7-B&B<8.\end{cases}
$$
Basta el criterio
$$
 \begin{aligned}
 &d=0\quad\text{o bien}\quad
          (f\ge2L_p+25,\quad 6d+4\le w_8),\\
 &7d+3h_0\le-\sigma,\qquad
 \lambda-4\sigma\ge L_p+4K+12h_0+12d+9 .
 \end{aligned}                                                      \tag{12}
$$

**Prueba.** Escoja $p=\lceil(L_p+9-\Lambda)_+/4\rceil\le d$.
Tenemos $8p\le y$. Si $d>0$ esto se sigue de
$\Lambda+4\lfloor y/8\rfloor\ge(F-7)/2\ge L_p+9$.
Agrupe en cada par de columnas los cuadrados completos de tres en tres
desde abajo, formando rectángulos de dos columnas y seis filas.
En cada banda de seis filas retire provisionalmente de la disponibilidad
el rectángulo más a la derecha, si existe. El número $Q_0$ de rectángulos
disponibles cumple
$$
         12Q_0\ge H-L_p-4K-12h_0 .
$$
En efecto, en cada par de columnas quedan a lo sumo dos cuadrados
completos sin agrupar. Por (1) y (12) se deduce
$$
                     Q_0\ge3p+\lceil(y-8p)/4\rceil .
$$

Ocuparemos prefijos de rectángulos en cada banda. Si $y-8p$ no es
múltiplo de cuatro, el primer rectángulo de la banda inferior se usa
para el resto. En esa banda se ponen a continuación $p$ piezas de
seis por seis, tres rectángulos cada una, desde la primera posición si
no hay resto. Cuando $p>0$ hay lugar para estas piezas, el posible resto,
dos columnas a la derecha y dos filas encima, pues las ocho filas
inferiores tienen al menos $w_8$ celdas por la cota del corte máximo.
Si solo hay resto el primer rectángulo existe por el recuento anterior.
Se completan los prefijos con $\lfloor(y-8p)/4\rfloor$ rectángulos más,
ocupándolos en cualquier reparto dentro de lo disponible.

En cada seis por seis se emplean los cuatro cuadrados de tres por tres
de [Nueve unitarios](NUEVE_UNITARIOS.md), §2, con marcas locales
$(1,1),(2,2)$ en cada uno. Cada seis por seis da $D=12$, $J=16$,
$y=8$, $\sigma=-4$. Cada otro rectángulo se usa como dos franjas de
altura tres, con toda la fila superior marcada en cada franja. Para
el resto se toman solo las columnas necesarias de las dos franjas,
alineadas a la derecha, marcando las celdas sobrantes. Así se obtiene
$D=J=y$ local igual a cuatro o al resto.

Tome también $-\sigma-4p$ cuadrados completos ordinarios disjuntos de
lo ya ocupado, con solo la esquina superior derecha marcada en cada uno.
Exija los tres cuadrados del rectángulo inmediato a la derecha de cada
prefijo no vacío y, encima de cada seis por seis, los tres cuadrados de
la banda de dos filas contiguas si no están ya ocupados por franjas.
En total se exigen a lo sumo $3h_0+3p$ cuadrados, admisibles por (12).
La ocupación encima, de haberla, es por columnas pares completas de
franjas pues el resto solo se usa abajo. El área requerida dentro de
cuadrados completos es a lo sumo
$$
  36p+3(y-8p)+9+4(-\sigma-4p)
                =3y-4\sigma+9-4p\le H-L_p .
$$
Por tanto se completan los cuadrados pedidos.

Se marcan las demás celdas. Las sucesoras externas de las edades dos
en las piezas de tres por tres solo pueden estar en la primera fila o
columna de otra de estas piezas, en los cuadrados ordinarios de guarda
o en las filas inferiores de las franjas. Ninguna de esas sucesoras
tiene marca. También las últimas columnas de las franjas quedan protegidas
por la primera columna de la pieza contigua de tres por tres, otra franja
o los cuadrados ordinarios. El resto se puso al principio para que no
interfiera en estas protecciones. Así se han realizado $y,\sigma$, y por
tanto las dos edades requeridas. $\square$

## 5. Intervalos por bloques de filas

Usamos una tabla de rectángulos desarrollada en el mismo proyecto por
otra instancia de Codex, también empleada en forma de franjas en
[Triples hasta 43](TRIPLES_DE_RANGO_TRES_HASTA_43.md).
Incluimos el algoritmo completo para este caso. No depende de los
recuentos finitos de esa nota.

### Rectángulos

Para $2\le h\le8$, $3\le w\le60$ se calcula una tabla de pares
$(D,J)$ realizables dentro de un rectángulo de altura $h$ y anchura $w$.
Se admiten tres situaciones.

0. Pieza interior.
1. Pieza con borde derecho libre, sin celdas a la derecha en el tablero.
2. Como la anterior y además sin celdas encima de la fila superior.

Se recorre de derecha a izquierda por columnas, cada columna de arriba
abajo. Para cada celda se puede elegir una marca o asignar la edad
$1+\min(y,z)$ si no excede dos, donde $y,z$ son las edades de la vecina
derecha y de la superior. Un vecino exterior al rectángulo cuenta como
dos. Se prohíbe una edad dos en el extremo derecho de una fila salvo
en los modos 1 y 2. Se prohíbe en la fila superior salvo en el modo 2.
Así, las celdas de edad uno ya tienen una marca vecina y las de edad dos
tienen todas sus sucesoras reales dentro de la pieza y de edad positiva,
alguna de edad uno. Las marcas exteriores no alteran las edades.

Se guarda por fila la última edad escrita, inicialmente dos. Al escribir
una celda, la entrada de su fila antes de reemplazarla da $y$ y la de la
fila superior da $z$ si existe. Para cada estado de esas edades y valor
de $D$ se conserva un intervalo entero de $J$, sumando uno al recuento
que corresponde a la edad nueva si es positiva. Se parte de
$D=J=0$. Se unen intervalos solapados o adyacentes. Entre dos disjuntos
solo se conserva el de menor extremo inferior. Terminada cada columna se
agregan de la misma forma las opciones finales de todos los estados para
cada $D$. Se listan los intervalos enteros de $D$ en que $J=D-\sigma$
pertenece al intervalo final respectivo, para cada $\sigma\ge-28$ posible.
Por inducción todos esos pares son realizables. Cualquier descarte limita
la búsqueda sin introducir pares indebidos.

### Anchuras garantizadas

Prescribimos de uno a tres cortes, de longitudes $B_1,B_2,B_3$ en ese
orden desde la derecha. Los omitidos se escriben como ceros al final.
Sea $c_0$ una cota de los demás cortes y $k_i=W-\sum_{j\le i}B_j$.
Tomamos $B_1$ filas de anchura $k_1$, luego $B_2$ de anchura $k_2$ y
$B_3$ de anchura $k_3$. Les sigue la cola de anchuras
$$
                          k_3-c_0,\ k_3-c_0-1,\ldots,1
$$
si el primer término es positivo. Las partes constantes son exactas
y la cola es una cota inferior por el mismo cálculo de FC, §3.
Si arriba de una parte constante viene otra con $B_i>0$, el ancho
desciende exactamente en $B_i$.

### Concatenación

Para cada prefijo de estas filas desde abajo y cada $\sigma$ entre
$-185$ y $32$ se conserva un intervalo de $D$ realizable. Se parte del
prefijo vacío con $D=\sigma=0$. Para agregar un bloque de filas se suman
las diferencias y los intervalos. Se unen los intervalos solapados o
adyacentes. De dos disjuntos se conserva el de mayor extremo superior.
Se ignoran las diferencias fuera del rango indicado en esta búsqueda.
Una diferencia requerida fuera de ese rango no se da por cubierta por
este procedimiento.

Para el bloque de altura $h$ se usa el último ancho garantizado $w$.
Se permite el borde si el bloque está dentro de una misma parte constante
exacta. Se prueban las opciones básicas de FC, §4, sin las bandas de esa
nota.

* En una fila se pueden usar $j$ dominós y en dos filas $j$ cuadrados,
  para $0\le2j\le w$. Se obtiene $\sigma=-j$ con $D=0$ o $D=j$,
  respectivamente.
* En tres filas se tiene $\sigma=-1$ con $1\le D\le w-1$ y, si se
  permite el borde, $\sigma=0$ con $1\le D\le w$.
* Si $h\ge5$ y $w\ge3$ se permite $\sigma=-1$ con
  $2\le D\le h\lfloor w/3\rfloor-1$. Si $3$ divide a $h$ y
  $w\ge5$ se permite también $\sigma=-1$ con $2\le D\le wh/3-1$.

Además para $2\le h\le8$, $w\ge3$ se usa la tabla anterior con anchura
$\min(60,w)$, en modo 1 si se permite borde y en modo 0 en otro caso.
Cuando el bloque admite borde y termina justo antes de una caída exacta
de ancho $b'\ge3$ se usa además el modo 2 con ancho $\min(60,w,b')$.
En los modos 1 y 2 se alinea la pieza a la derecha. Las celdas que sobran
se marcan. Por la protección de las edades y la suma de intervalos,
todo valor conservado es realizable. Se acepta una disposición si
para cada diferencia requerida que no se resuelva por (12) el intervalo
final cubre todo (11), siempre que (11) sea no vacío.

## 6. Barrido y resultado

Se recorren $1\le u\le34$, $b,t,m,\tau,B$ de (3) con $W\ge44$, y todas
las etiquetas posibles de la primera recta según el §2.
Se comprueba (9) para todos esos perfiles. Los intervalos vacíos de
$\sigma$ y los casos $Y<1$ no exigen más. En cada ensayo de cobertura
se usan los §§3 a 5.

1. Se intenta primero disponer solo $B$ con $c_0=C$.
2. Cuando no basta, recorremos $2\le x\le C$ para el segundo corte.
   Ponemos
   $$
          z_*=\min\big(x,K-x-2(T-\min(t-1,2p'-2))_+\big).
   $$
   Esta es una cota del tercero. En efecto, en las dos rectas siguientes
   a las etiquetas se puede cobrar a lo sumo $\min(t-1,2p'-2)$ en
   $(p-1)_+$ por la intersección de a lo sumo un punto. Los cortes fuera
   de esas dos y las etiquetas pagan al menos dos veces lo que resta.
   Se descarta $z_*<2$ y se prueban los dos órdenes de $B,x$ con
   $c_0=z_*$.
3. Para cada $x$ que lo requiere se recorren las etiquetas de la segunda
   recta con las restricciones del §2. Se actualizan las cotas y se
   prueban los dos órdenes con $c_0=C$ actualizado.
4. Si todavía hace falta, se recorren los terceros cortes $2\le z\le C$.
   Si ninguna etiqueta tiene $m$ triples se exige $z\ge3m+2b_*-4$.
   Usando ahora los parámetros de las dos etiquetas ponemos
   $$
        c_0=\min\big(z,K-x-z-2(T-\min(t-1,2p'-2))_+\big)
   $$
   por el mismo argumento del paso 2. Se descarta $c_0<0$. Al usar el
   tercer corte se reduce $H_*$ para (10) y (11) al mínimo con
   $P(W+1)-P(B+1)-P(x+1)-P(z+1)$. Se prueban los órdenes
   $(B,x,z),(x,B,z),(z,B,x),(B,z,x)$.

En cada ramificación se exige que todas las opciones pasen o se
descarten justificadamente. Basta un solo orden que funcione en cada
opción.

El [control C++17](control_tres_cortes_entre_triples.cpp) incluye el
cálculo de rectángulos. Para reproducir el
[registro](tres_cortes_entre_triples.log) con aserciones activas

~~~sh
c++ -O3 -std=c++17 control_tres_cortes_entre_triples.cpp -o control_tres_cortes_entre_triples
./control_tres_cortes_entre_triples | diff - tres_cortes_entre_triples.log
~~~

Se obtuvieron 894 767 perfiles con la primera etiqueta. En 733 853 no
quedó intervalo inicial de diferencias $\sigma$ para $y>0$ o se tenía $Y<1$. Otros 143 268
se cubrieron en el paso 1. Los 17 646 restantes se desglosaron por
segundo corte. Se requirieron 8 170 casos con dos etiquetas, de los
que 251 llegaron al tercer corte con 2 001 longitudes ensayadas.
Se calcularon 17 027 tablas distintas de filas. No quedó ningún caso
pendiente. Esto completa la prueba candidata. $\square$
