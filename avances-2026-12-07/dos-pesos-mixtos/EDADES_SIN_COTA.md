# Edades sin cota y diferencias del vector de independencia

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio para cualquier cantidad de caídas

Quitamos los colazos de un matroide de corrango tres. Escribimos
$n$ para el tamaño restante, $r=n-3$ para su rango y $h$ para el
vector de su complejo de independencia. Al reponer los colazos
omitimos los ceros finales. Para $1\le k\le r$ ponemos
$$
 s=k+1,\quad q_0=h_r,\quad q_j=h_{r-j}-h_{r-j+1}\ (1\le j<s),
 \qquad D_j(q)=(j+1)q_{j-1}-j q_j .
$$
Tomamos $h_{-1}=0$. Definimos enteros
$$
 A_s=10^5 s^{10},\qquad
 A_l=10s^3 A_{l+1}\quad (s>l\ge1),\qquad C_s=100s^5 A_1 .
$$
El subíndice de $A$ se refiere siempre al mismo $s$.

**Teorema candidato a mano.** Si
$$
 h_{r-k-1}\le h_{r-k}\ge h_{r-k+1},\qquad
              q_{s-1}\ge C_s n,\quad D_j(q)\ge C_s n\quad(1\le j<s), \tag{1}
$$
entonces $h$ es una O-sucesión pura. Se permiten pesos arbitrarios
en la simplificación del dual. En particular, para $k$ fijo, si
cada $D_j(q)/n$ y también $q_{s-1}/n$ tienden a infinito en una sucesión que satisface las
dos desigualdades del máximo, basta quitar un segmento inicial.

Las condiciones implican exactamente $k$ caídas. Las cantidades $D_j$ miden cuánto decrecen las frecuencias
normalizadas $q_j/(j+1)$. Las cotas son holgadas y no cubren el
caso de frecuencias normalizadas iguales o muy próximas, ni una primera caída pequeña.

## 2. El tablero y una aproximación por rectángulos

En un tablero finito cerrado hacia abajo y hacia la izquierda, la
edad de una celda es la cantidad mínima de pasos arriba o a la
derecha que llevan a una marca. Una marca tiene edad cero. Cada
celda no marcada debe tener una sucesora y su edad es uno más la
menor edad entre sus sucesoras.

Escribimos $[a]=1+t+\cdots+t^{a-1}$ e identificamos cada vector
con su polinomio a partir del índice cero. Probaremos que existe
un tablero de ancho y alto a lo sumo $n$, de área $\sum_j q_j$, en
el que basta realizar $q$ como histograma de edades. Además existe
una suma $V$ de polinomios $[a][b]$, con $1\le a\le b$ y
$a+b-1\le s$, tal que
$$
                        \|q-V\|_\infty\le 4sn .                      \tag{2}
$$

En efecto, por [Diferencias](DIFERENCIAS.md), §§2 y 3, las
diferencias positivas $\max(0,h_i-h_{i-1})$ forman las cuentas por
diagonal de un tablero de este tipo y los signos aparecen en
orden positivo, nulo, negativo, admitiendo segmentos vacíos.
Por el máximo indicado en (1), $h$ no decrece hasta $r-k$ y no
crece a partir de ahí. La parte de las diferencias positivas ocupa
solo diagonales de grado a lo sumo $r-k$, y el área es $h_{r-k}$.
Por cada marca $(x,y)$, desde cero, tomamos el maximal de exponentes
$(x,y,r-x-y)$. En grado $d\le r$ una celda $(i,l)$ aporta un divisor
si y solo si $i+l\le d$ y su edad es a lo sumo $r-d$. Para $d\le r-k$
la segunda condición es automática. Para $d\ge r-k$ lo es la primera.
Esto da todos los coeficientes al realizar $q$.

Sea $N$ el dual de rango tres sin lazos. En su simplificación hay
$m$ puntos de pesos $a_p$ positivos, sus multiplicidades. Denotemos
por $w_L$ la masa de cada recta $L$ y por $f_p$ el número de rectas
que pasan por $p$. Incluimos las de dos puntos. Para $L$ de pesos
$b_1,\ldots,b_l$ usamos [Contacto](CONTACTO_Y_TRES_CAIDAS.md), §2,
$$
 T_L=\sum_{i=1}^{l-1}[b_i]\,[b_{i+1}+\cdots+b_l],\qquad
 (T_L)_j=(w_L-j-1)_+-\sum_{p\in L}(a_p-j-1)_+ .
$$
La segunda fórmula, también para $j=0$, sigue por telescopaje.
El numerador de Diferencias y su fórmula (1) dan para $0\le j<s$
$$
 q_j=\sum_L (T_L)_j+\sum_p(a_p-j-1)_+-(n-j-1).                      \tag{3}
$$
En $j=0$ se usa $h_r=1-m+\sum_L(|L|-1)$, por el coeficiente del
numerador en grado $n$.

Si algún $a_p\ge s+1$, la fórmula (2) de Diferencias y
$h_{r-k}\ge h_{r-k-1}$ implican $w_L\le s+1$ para toda recta que
evite $p$. Truncar en $s+1$ no puede ocultar un exceso, pues hay
al menos dos puntos por recta. Si $r=k$ vale directamente por
$w_L\le n-1=s+1$. Además, en (3) los términos ajenos a esas rectas
suman cero. En efecto en cada recta por $p$ se cancela $a_p-j-1$
y cada otro punto está en una sola de ellas. Tomamos $V$ como la
suma por las rectas que evitan $p$ y se tiene igualdad.

Si todos los pesos son a lo sumo $s$, tomamos todas las rectas
de masa a lo sumo $s+1$. Vale
$\sum_L(w_L-s-1)_+\le n$ por la fórmula (1) de Diferencias en
$h_{r-k}-h_{r-k-1}$, o directamente si $r=k$. Cada recta omitida
aporta en cada coordenada a lo sumo
$w_L\le(s+2)(w_L-s-1)$. El resto de (3) tiene valor absoluto a
lo sumo $n$. Esto da (2).

## 3. Tres clases de patrones periódicos

Trabajamos primero en el plano entero sin bordes. Un vector de
un período cuenta las edades en un dominio fundamental. Podemos
usar múltiplos no negativos reales de esos vectores, pues en el
§5 pasaremos a áreas y corregiremos el redondeo. Los períodos
rectangulares que se usen podrán contener varias copias de un
dominio fundamental. El área asignada a un sumando es la suma de
sus coeficientes.

Para cada $l$ con $2\le l\le s$ usamos edades de cero a $l-1$.

* Las marcas en una retícula rectangular de lados $a,b$ dan
  $[a][b]$ si $a+b-1\le l$. Esto incluye las barras $[a]$.
* Marcar $x-y=0$ módulo $2l-1$ da $(1,2,\ldots,2)$. La edad es la
  distancia al cero en el ciclo, pues los pasos cambian el residuo
  en uno en ambos sentidos.
* El siguiente patrón tiene vector
$$
 U_0=\tfrac{l(l+1)}2+2l-1,\qquad U_j=3l+j-1\quad(1\le j<l).        \tag{4}
$$

Para construir (4) usamos el tiempo $t=-x-y$ módulo $2l$ y la
posición $x$ módulo $2l-1$. Las sucesoras de la celda de posición
$i$ están en las posiciones $i,i+1$ del tiempo anterior. La fila
cero consta de marcas. En el tiempo $1\le t<l$ usamos en orden
desde la posición cero, con exponentes de repetición,
$$
 t^{\,l-t+1},\quad t-1,\ldots,1,\quad 0^{\,l-t},
                \quad 1,\ldots,t-1 .
$$
En el tiempo $l+u$, $0\le u<l-1$, usamos
$$
 u,\quad l-1,l-2,\ldots,u+2,\quad (u+1)^{\,u+2},
     \quad u+2,\ldots,l-1,\quad u^{\,u}.
$$
En el tiempo $2l-1$ usamos $l-1$, luego $l-1$ ceros y luego
$l-1$ copias de $l-1$. Los intervalos vacíos se omiten.

En las primeras filas, tomar los mínimos cíclicos consecutivos
y sumar uno acorta en uno la parte alta y extiende las pendientes,
salvo en el bloque central que se marca. Al pasar del tiempo
$l-1$ a $l$, el par inicial de máximos obliga al cero inicial y
el cero central produce dos unos. En las filas siguientes, el
bloque de $u$ que pasa por el extremo del ciclo crece en una
posición al pasar a $u+1$, y el bloque central de $u+1$ crece en
una al pasar a $u+2$. Las dos pendientes pierden una posición cada
una. En la última transición los $l$ máximos centrales producen
$l-1$ ceros forzados. Esto comprueba la regla local, también para
$l=2$. Los ceros son las marcas. Las filas de tiempos de uno a
$l-1$ aportan $3l-3j-1$ copias de $j>0$ y las restantes $4j$.
Contando los ceros se obtiene (4). Un período rectangular tiene
ambos lados a lo sumo $2l(2l-1)$.

### Corrección de cualquier vector

Si $v$ tiene $l$ coordenadas y $\|v\|_\infty\le B$, entonces
$$
                         10 l^2 B [l]+v                              \tag{5}
$$
es una suma no negativa de vectores de los tres tipos con edades
menores que $l$. Para verlo trabajemos con las diferencias
$b_i=v_i-v_{i+1}$, $0\le i\le l-2$. El vector $U$ tiene diferencias
$M=(l-2)(l+1)/2$ en cero y $-1$ en los demás lugares. Tomemos
$2B$ copias de $U$ y luego $b_i+2B$ copias de $[i+1]$ para
$1\le i\le l-2$. Para la diferencia inicial restante $b_0-2BM$
usemos $[1]$ si es no negativa y el segundo patrón en caso
contrario, siempre con el valor absoluto como factor.

Las diferencias son las de $v$. El coeficiente de índice $l-1$
es a lo sumo $2B(4l-2)+4B(1+M)$. Restar $v_{l-1}$ deja a lo sumo
$10l^2B$. Completamos con barras $[l]$ para obtener (5).

## 4. Cómo obtener barras de toda la longitud

Para $R=[a][b]$ con $a\le b$ y $l=a+b-1$ la sucesión de
coeficientes sube de uno en uno hasta $a$, se mantiene en $a$ y
baja de uno en uno hasta uno. Así
$$
 0\le D_j(R)\le 2s^2,\qquad
 D_j(R)>0\ \Longleftrightarrow\ a\le j\le l\quad(1\le j<s).
$$
En $j=l$ el coeficiente $R_j$ ya es cero.
Añadimos el índice $j=s$ con $D_s(v)=(s+1)v_{s-1}$, tomando
$v_s=0$. Entonces las mismas cotas y equivalencias siguen valiendo.
Por (1) y (2), para todo $1\le j\le s$ vale
$$
 D_j(V)\ge C_s n-8s^2n\ge C_s n/2 .
$$
Hay a lo sumo $s^2$ tipos de rectángulos. Para cada $j$ hay por
tanto un tipo con $a\le j\le l$ del que se dispone al menos de
$C_s n/(4s^4)\ge sA_1 n$ copias. Podemos reservar $A_1 n$ de
ese tipo para cada índice, incluso si se repite el tipo.

En $j=1$ obtenemos $A_1 n$ barras de longitud $l=b$. Si $l=s$,
ya tenemos al menos $A_s n$ barras de longitud $s$. Si llegamos
a una longitud $d<s$ con $A_d n$ barras, tomemos el tipo reservado
para $j=d+1$. Ahora $a-1\le d<l$. Usamos la identidad
$$
         [a][b]+\sum_{i=1}^{a-1}[i]=\sum_{i=b}^{a+b-1}[i].          \tag{6}
$$
Para producir las barras que se suman a $A_l n$ rectángulos
de ese tipo, aplicamos (5) en longitud $d$ con
$v=-A_l n\sum_{i=1}^{a-1}[i]$ y $B=s A_l n$. En efecto,
$10d^2B\le A_d n$. Así se extraen las barras necesarias de
las anteriores, quedando una combinación no negativa de patrones.
Si $d=1$ basta tomar directamente los unos necesarios. Por (6)
obtenemos al menos $A_l n$ barras de longitud $l$.

La longitud aumenta estrictamente. En consecuencia $V$ se puede
escribir como suma de vectores de los patrones del §3, con
$A_s n$ barras $[s]$ disponibles.

## 5. Paso a un tablero finito

### Cambios de una unidad

Para cada $1\le j<s$ dividimos el plano en cuadrados de lado $s$.
En cada cuadrado medimos $x,y$ desde la esquina inferior izquierda,
con origen cero. Dejamos sin marcar solo $x+y<j$. La edad ahí es
$j-x-y$. Podemos marcar también el origen. El cambio solo afecta a
esa celda, ya que sus vecinas izquierda e inferior son marcas y
las filas superior y columna derecha del cuadrado están marcadas.

El patrón $P_j$ alterna horizontalmente cuadrados de ambos tipos,
en un período de ancho $2s$ y alto $s$. Asignamos a cada patrón
$R=1000s^5n$ períodos. Llamamos $P$ a la suma de sus histogramas
con esa multiplicidad. Por (2),
$$
            \|q-V-P\|_\infty\le 4sn+2s^2(s-1)R\le3000s^8n.
$$
Usamos (5) con longitud $s$ sobre las barras disponibles, pues
$10s^2\cdot3000s^8n\le A_s n$. Así $q-P$ queda expresado por los
patrones del §3. Con los $P_j$ recuperamos $q$ exactamente como
suma de vectores con factores no negativos.

### Franjas y bordes

Agrupamos los términos de cada tipo. Hay a lo sumo $4s^2$ tipos,
contando los rectángulos con las barras, el segundo y tercer patrón
del §3 para cada longitud, y los $P_j$. Todos tienen períodos
rectangulares con ambos lados a lo sumo $p=4s^2$. Las áreas
asignadas suman el área total del tablero.

En cualquier orden de los tipos, separamos franjas verticales
con columnas completas. Cada corte se hace en el mayor prefijo de
columnas cuya área no supera la suma de las áreas asignadas hasta
ahí. El error en el área de cada franja es a lo sumo $2n$. Se
admiten franjas vacías. En cada franja copiamos el patrón periódico.

Demos la estimación del error en una franja. Los períodos completos
cubren toda la franja salvo a lo sumo $2pn$ celdas, alineando la
retícula de períodos en el extremo inferior izquierdo. En efecto,
en cada grupo completo de columnas de un período se pierde menos
de una altura de período por columna además de la variación de
alturas en el grupo. La suma de esas variaciones es a lo sumo $n$
por monotonía y se multiplica por el ancho del período. Si se
incluye el último grupo incompleto, se prolonga con columnas de
altura cero y se aplica la misma cuenta. Las columnas originales
son a lo sumo $n$. Así el error por coordenada en las cuentas antes
de tratar los bordes es a lo sumo $2n+2pn$ respecto de lo asignado.

Marquemos además toda celda desde la que se puede salir de la
franja en a lo sumo $s$ pasos arriba o a la derecha. Las distancias
en el tablero quedan a lo sumo $s-1$. En efecto un camino periódico
mínimo se mantiene o encuentra antes una de las nuevas marcas.
Fuera de la zona desde la que se puede salir en $2s$ pasos las
edades no cambian. Esta zona contiene a lo sumo $4sn$ celdas.
Para verlo prolonguemos la lista de alturas $h_x$ de la franja por
ceros a la derecha. En cada columna de la franja basta contar
$2s+h_x-h_{x+2s}$ celdas. La suma de diferencias es a lo sumo
$2sn$. Por tanto, sumando todas las franjas, el error en cada
cuenta es menor que
$$
             4s^2(2n+2pn+4sn)+1\le 100s^4n .
$$

En cada franja de $P_j$ conservamos más de $R/2$ períodos completos
que no tocan la zona de $2s$ pasos. En efecto la pérdida, en
períodos, está acotada por
$(2n+2pn)/(2s^2)+4sn<R/2$, pues cada período que toca la zona
consume al menos una celda de ella. Cada período conservado admite
un cambio de una unidad en cualquiera de los dos sentidos para la
cuenta de edad $j$, contra la cuenta de edad cero. La fila y
columna de marcas de los cuadrados garantizan las edades internas.
Las dos vecinas que podrían usar el origen son marcas por la
periodicidad, o bien marcas añadidas en la salida, o bien faltan
en el borde. Así los cambios son independientes. Corregimos
primero todas las edades positivas. El área fija da la cuenta de
edad cero. Esto prueba el teorema.

## 6. Controles

El [programa auxiliar](control_edades_sin_cota.py) se ejecuta con
Python 3 y aserciones activas. El [registro](edades_sin_cota.log)
comprueba 2 812 542 celdas de (4) hasta $l=128$, 3810 vectores de
(5), y las identidades del §4 para 4159 rectángulos. En 75 tableros
con 754 890 celdas comprueba la protección de los bordes y cambia
1330 orígenes. También contrasta (2) por conteo de independientes
en 300 expansiones de dos geometrías de cuatro puntos. Los datos
no se usan para inferir las cotas generales.
