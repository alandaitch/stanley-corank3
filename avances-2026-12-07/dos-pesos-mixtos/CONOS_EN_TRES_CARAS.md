# Conos en tres caras

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Tres puntos independientes

Sea $N$ una matroide simple de rango tres con tres puntos independientes $p_1,p_2,p_3$.
Los llamamos centros. Los otros $n$ puntos forman $Q$ de rango tres.
Para cada recta $L$ de $N$, sean $k_L=|L\cap Q|$ y $a_L$ el número de centros que contiene.
Escribimos $x_+=\max(x,0)$.

**Teorema candidato a mano.** Supongamos que
$$
\sum_L(2k_L+a_L-4)_+\le 2n-1. \tag{1}
$$
Demos a todos los puntos de $Q$ un mismo peso entero positivo.
Demos a los tres centros pesos enteros positivos arbitrarios e independientes entre sí.
Entonces el vector $h$ del dual de la matroide con esas multiplicidades es una O-sucesión pura.

Para tres unitarios independientes y todos los demás puntos de peso dos, (1) equivale
a $h_{r-2}\ge h_{r-3}$, con $r=2n$. En efecto, en la primera diferencia de la serie
el término inicial aporta $2n-1$ en grado $r-2$, cada recta resta el sumando de (1)
y los términos de puntos aún no intervienen. Para los demás pesos usamos (1) tal como está.

## 2. Datos de las rectas

Trabajamos primero con peso uno en $Q$. Cada recta de $Q$ con $k\ge3$ puntos
se prolonga de modo único a una recta de $N$. Clasificamos estas rectas por sus centros.

- La recta por $p_i,p_j$ tiene $t_v$ puntos de $Q$, donde $v$ es el tercer índice.
  Usamos $t_v$ incluso si es menor que tres. Estos tres grupos son disjuntos.
- Una recta con el solo centro $p_i$ es privada de $i$. En las privadas con $k\ge3$
  sean $Z_i=\sum k$, $T_i=\sum(k-3)$ y $r_i=\max(k-2)$. Llamamos activo al lado
  $i$ si $Z_i>0$. Sea $P_i$ el número de privadas con $k=2$.
- Una recta sin centros es libre. Sobre las libres con $k\ge3$ ponemos
  $R=\sum(k-2)$ y $M=\max(k-2)$.

Los máximos vacíos son cero. Las rectas por $p_i$ particionan $Q$ según sus
intersecciones no vacías. Fuera de los grupos de tamaños $t_j,t_v$ y de los privados
de tamaño al menos tres queda una longitud
$F_i=n-t_j-t_v-Z_i\ge2P_i$, en bloques de uno o dos.
La condición (1) dice
$$
\sum_i(Z_i+T_i+P_i)+2\sum_v(t_v-1)_++2R\le 2n-1. \tag{2}
$$
También se tiene $\sum_v t_v\le n$.
En un lado activo valen $r_i\ge1$, $Z_i\ge r_i+2$, $T_i\ge r_i-1$ y $Z_i\ge T_i+3$.

## 3. El diagrama central y las escaleras

Buscamos un ideal de orden $G$ en tres variables, de grado $n-3$.
Para cada recta de $Q$ con $k\ge3$ elegimos una terna $b$ de enteros no negativos
de suma $n-k$. Quitamos del símplex de grado a lo sumo $n-3$ el cono $u\ge b$
de cada terna, con las desigualdades coordenada a coordenada. Exigimos
$$
 |b\vee c|\ge n-2\quad\text{para cada par distinto}, \tag{3}
$$
donde $\vee$ toma el máximo coordenada a coordenada y $|\cdot|$ suma las entradas.
Así los conos son disjuntos en los grados considerados. El numerador de rectas para
$Q$ simple, hasta grado $n-3$, es $1-\sum_{k\ge3}y^{n-k}$, con un sumando por
recta. Al dividir por $(1-y)^3$ da la serie de $G$ en esos grados. El dual de $Q$
tiene rango $n-3$, de modo que no hay más coeficientes que realizar.

El lado $i$ es el de coordenada $i$ nula. La escalera de la contracción por $p_i$
vive en las otras dos coordenadas. Ordenamos los bloques del haz por $p_i$.
Si el orden empieza en el vértice $v$ y $j$ es el otro extremo del lado,
un bloque de tamaño $k$ que empieza en la posición $s$ excluye el cuadrante
$$u_j\ge s,\qquad u_v\ge n-s-k.$$
En efecto, los maximales de la escalera son $(c-1,n-c-1)$ en el orden $j,v$,
para los cortes internos $c$ entre bloques. Así es pura de grado $n-2$
y realiza la serie del dual de la contracción de rango dos. En grado hasta $n-3$
solo importan los bloques de tamaño al menos tres. Para cada uno fijamos
$b_i=0,b_j=s,b_v=n-s-k$. Con esto la proyección de $G$ cabe en la escalera.

En cada vértice $v$ ponemos el bloque $t_v$, si es positivo, en ese extremo de
ambas escaleras incidentes. Si $t_v\ge3$ se prescribe una única terna
$(n-t_v)e_v$ por las dos caras. La llamamos compartida.
En dos casos moveremos un bloque de tamaño uno en una de las dos escaleras.
La otra lo conserva. En cada extremo incidente la longitud de la proyección sobre
el eje $v$ es $n$ menos el tamaño del bloque extremo. Por eso se conserva la
inclusión en el intervalo de longitud $n-t_v$ y, si $t_v>0$, al menos una igualdad.

Los bloques privados de tamaño al menos tres van juntos entre los bloques extremos.
El relleno de longitud $F_i$ puede repartirse antes y después de ellos.
Si hay un bloque de tamaño uno en el relleno, se logra cualquier longitud entera
entre cero y $F_i$ antes del grupo privado. Si solo hay bloques de dos se logra
cualquier longitud par de ese intervalo.

## 4. Separación

Llamamos distancia de una terna del lado $i$ al vértice $v$ a su coordenada $j$.
Sus distancias a los dos extremos suman $n-k$. Le asignamos el intervalo de
longitud $k-2$ que empieza a distancia $s$ en una regla de longitud $n-2$.
Visto desde el otro extremo empieza a distancia $n-s-k$.

En un mismo lado basta que los intervalos tengan interiores disjuntos para (3).
En efecto, para dos comienzos $s<s'$ se tiene $|b\vee c|\ge n-k+s'-s$.
La separación es estricta si $s'-s>k-2$. En particular es estricta entre dos
ternas prescritas por bloques de una misma escalera.

Dos lados distintos $i,j$ se encuentran en $v$. Si la distancia de la terna de $i$
a $v$ es al menos $k'-2$, para una terna de $j$ de tamaño $k'$, tenemos (3).
Basta sumar esa distancia a $n-k'$ porque la coordenada $j$ de la segunda terna
es cero. Si la distancia supera $k'-2$, la separación es estricta.
Entre una compartida en $v$ y una terna del lado opuesto $v$ siempre hay separación
estricta, pues $2n-t_v-k\ge n-1$ por la intersección de las dos rectas en a lo sumo
un punto de $Q$.

Todas las ternas libres, salvo un caso tratado aparte, irán en un solo lado $A$.
En cada vértice $v$ elegimos uno de los lados incidentes $i$ para asumir la
separación frente al otro $j$. Pedimos que todas las ternas privadas y libres de $i$
estén a distancia al menos $g_j$ del vértice, donde
$$
g_j=\begin{cases}
\max(r_j,M,2)&\text{si } R>0\text{ y }j=A,\\
r_j&\text{en otro caso}.
\end{cases}
$$
La reserva de dos se usará para la pureza. Si un lado no contiene ternas privadas
ni libres puede asumir la separación sin condición alguna.

## 5. Orientación de los márgenes

Para cada lado activo $i$ sumamos las demandas $(g_j-t_v)_+$ de los vértices
donde asume la separación. Sumamos también $R$ si $i=A$. Sea $D_i$ el resultado.
Exigimos
$$
 F_i\ge D_i+\mathbf1_{F_i=2P_i,\ P_i>0,\ D_i>0}.\tag{4}
$$
Si $A$ es activo, asignamos la longitud adicional $R$ al relleno de uno de sus
dos extremos. Por (4) se puede repartir el relleno con los mínimos pedidos.
La unidad adicional permite redondear a un par si hace falta.
Colocamos los intervalos libres seguidos en el extremo elegido, después del
bloque extremo y de su demanda, antes de los privados largos.
Como $Z_A\ge3$, la distancia desde el otro extremo, aun al descontar las dos
unidades de la regla, alcanza el margen de ese extremo. Los intervalos de las
compartidas no se invaden. Las libres no alteran el orden de la escalera.

Si $A$ es inactivo y $R>0$, en cada extremo $v$ de $A$ ponemos
$d_v=\max(0,t_v-2,r_j)$ si $A$ asume la separación frente a $j$ y
$d_v=(t_v-2)_+$ si la asume $j$. Basta
$$
 R+2+\sum_{v\ne A}d_v\le n. \tag{5}
$$
Los intervalos libres se colocan seguidos entre esos márgenes. No hay privados largos.
La escalera conserva los dos extremos prescritos.

**Lema de orientación de los márgenes.**
Si hay tres lados activos, o si hay dos activos y $R>0$, existe una elección que
cumple (4) y, cuando corresponde, (5).

**Demostración a mano, aportada en la segunda revisión independiente.**
Sea $a$ el número de lados activos. Pongamos
$$
 S=\sum_v(t_v-1)_+,\qquad L=n-S-R-\sum_i r_i,\qquad
 Y_i=Z_i-r_i+P_i
$$
y $\varepsilon_i=\mathbf1_{F_i=2P_i,\ P_i>0}\le P_i$.
Por (2) y $T_i\ge r_i-1$ en los activos se sigue
$$
 2L\ge\sum_{i\text{ activo}}Y_i-a+1.
$$
Numeremos los activos primero, con $2\le Y_1\le\cdots\le Y_a$.

Si $a=3$, se tiene $2L\ge Y_1+Y_2+Y_3-2\ge2Y_2$.
El lado 1 asume la separación frente al 2 y al 3. El 2 la asume frente al 3.
Si $R>0$ elegimos $A=1$. En las demandas asumidas aparece solo $g_j=r_j$.
Para $i=1,2$, con $j,v$ los otros dos índices, tenemos
$$
\begin{aligned}
 F_i-\varepsilon_i-(r_j-t_v)_+-(r_v-t_j)_+
 &=n-Z_i-\varepsilon_i-\max(r_j,t_v)-\max(r_v,t_j)\\
 &\ge L-Y_i+R\ge R.
\end{aligned}
$$
Usamos $r_j,r_v\ge1$. Para $i=2$ basta una de las dos demandas
y se puede omitir el sumando referido al lado 1. Se cumple (4).

Si $a=2$ y $R>0$, la integridad da $L\ge Y_1$ pues $2L\ge2Y_1-1$.
Elegimos $A=3$ y hacemos que asuma la separación frente a ambos activos.
Entonces
$$
 R+2+\sum_{v\ne3}d_v\le R+2+S+r_1+r_2=n+2-L\le n.
$$
El lado 1 asume la separación frente al 2. Se cumple
$$
 F_1-\varepsilon_1-(r_2-t_3)_+
 =n-Z_1-\varepsilon_1-t_2-\max(r_2,t_3)
 \ge L-Y_1+R-1\ge0,
$$
porque $t_2\le(t_2-1)_++1$. Se obtienen (4) y (5). $\square$

El programa [control_conos_en_tres_caras.py](control_conos_en_tres_caras.py)
comprueba el lema por aritmética lineal entera sin cuantificadores. Para cada
uno de los tres casos del [registro](conos_en_tres_caras.log) toma los lados activos
primero por simetría. Impone solamente las restricciones numéricas del §2,
$n\ge3$, $R\ge M\ge0$ y $R=0\Leftrightarrow M=0$.
Para cada una de las ocho elecciones de lados en los vértices y cada posible $A$
si $R>0$, impone el fallo de al menos una desigualdad exigida. Las tres consultas
dan insatisfacible. No hay cota superior para $n$ ni enumeración de matroides.
Este control es auxiliar.

## 6. Los casos restantes, a mano

**Sin libres largas.** Con cero o un lado activo basta el orden del §3.
Si hay dos lados activos $i,j$, ponemos todo su relleno hacia el vértice común $v$.
Si $t_v+F_i\ge r_j$ o $t_v+F_j\ge r_i$, ya hay separación.
En otro caso ambos defectos
$$
 \delta_i=r_j-n+t_j+Z_i,\qquad \delta_j=r_i-n+t_i+Z_j
$$
son enteros positivos. Por (2) y $T_i+T_j\ge r_i+r_j-2$,
$$
\delta_i+\delta_j\le1+t_i-2(t_i-1)_++t_j-2(t_j-1)_+.
$$
Cada término $t-2(t-1)_+$ es a lo sumo uno, con igualdad solo para $t=1$.
Si solo un término vale uno ambos defectos valen uno. Si ambos términos valen uno
al menos un defecto vale uno. Podemos por tanto tomar $\delta_i=t_j=1$,
intercambiando los índices si hace falta. En el lado $i$ trasladamos el bloque
unitario de $j$ al relleno junto a $v$. El tercer lado mantiene ese bloque en $j$.
Así $i$ asume la separación en $v$.

**Libres largas y un solo lado activo $i$.** Escribamos $S=\sum_v(t_v-1)_+$.
Por (2) y $Z_i+T_i\ge2r_i+1$ se tiene $R\le n-r_i-1-S$.
Tomemos un lado inactivo $A$ y hagamos que asuma la separación frente a $i$.
El otro inactivo asume la separación en los otros dos vértices.
Para (5) basta $R+2+r_i+\sum_v(t_v-2)_+\le n$.
Esto se cumple si $S>0$, o si $R\le n-r_i-2$.

Queda $S=0$ y $R=n-r_i-1$. Por igualdad en (2), hay una sola privada larga,
de tamaño $r_i+2$, y $\sum P_j=0$. Los otros bloques de su lado son unitarios.
Pongamos esa privada en un extremo, trasladando el bloque de ese extremo si lo hay.
El lado inactivo incidente conserva el bloque unitario. Desde el extremo opuesto
la distancia a la privada es $n-r_i-2=R-1$. Por intersección de dos rectas distintas
$(r_i+2)+(M+2)\le n+1$, luego $1\le M\le R-2$. Así $R-1\ge\max(M,2)$.
Elegimos como $A$ el lado inactivo que toca este último extremo.
El lado $i$ asume allí la separación y todas las libres caben en $A$ por $R\le n-2$.

**Libres largas y ningún lado activo.** Por (2), $R\le n-1-S$.
Si $S>0$ o $R\le n-2$, se tiene $R+2+\sum_v(t_v-2)_+\le n$.
Sirve cualquier $A$, con los otros lados a cargo de la separación.
Si $R=n-1$ y $S=0$, no hay compartidas largas. Ponemos una libre larga de tamaño $k$
en un vértice $v$, con terna $(n-k)e_v$. Las demás caben seguidas en el lado opuesto,
pues $R-(k-2)\le n-2$. La separación entre la primera y las demás es estricta
por intersección de las rectas.

## 7. Pureza

Supongamos que $u\in G$ es maximal y $|u|\le n-4$. Cada $u+e_i$ debe pertenecer
a un cono con terna $b^{(i)}$. Esta tiene entrada $u_i+1$ en $i$ y entradas a lo sumo
$u_j$ en $j\ne i$. Las tres ternas son distintas. Por (3) y
$b^{(i)}\vee b^{(j)}\le u+e_i+e_j$ se tiene $|u|=n-4$ e igualdad de vectores
para cada par. En particular, los tres pares tienen separación con igualdad.
Las tres ternas no pueden estar en un mismo lado porque en cada coordenada
alguna entrada debe ser positiva.

Una compartida tiene separación estricta con toda terna prescrita por los bloques
de cualquier escalera, y con las libres del lado opuesto. Si participara en la terna
de conos, las otras dos serían libres en un mismo lado incidente. Las tres quedarían
en ese lado, imposible. El último caso del §6 con una libre aislada en un vértice
se descarta de igual modo por separación estricta frente a todas las demás.

Si hay una terna en cada lado, el tamaño $k$ de la del lado $j$ cumple
$n-k\le|u|+1-u_j$, es decir $k\ge3+u_j$. Los tres tamaños suman al menos $n+5$.
Como a lo sumo una terna es libre, las tres rectas aportan al menos
$2(n+5)-10=2n$ en (2), imposible.

Si dos están en el mismo lado, al menos una es libre, pues dos privadas de un
mismo lado tienen separación estricta. El lado común es $A$. Por la igualdad
de vectores del primer párrafo, $u_A=0$ y la tercera terna tiene entrada uno en $A$.
Esa terna es privada de un lado $j\ne A$. En el vértice común, el lado $j$ no pudo
asumir la separación, pues exigiría entrada al menos dos en $A$.
Si la asumió $A$, ambas ternas de $A$ están a distancia al menos $r_j$.
Para tener igualdad con la tercera, ambas distancias deben ser exactamente $r_j$.
Esto contradice que los intervalos, vistos desde ese extremo, tienen longitudes
positivas e interiores disjuntos. Queda probada la pureza.

## 8. Pesos

Para peso común $b$ en $Q$ sustituimos cada celda $u$ de cada diagrama de
dimensión $d$ por las $b^d$ celdas $bu+v$, con $0\le v_i<b$.
Las series se transforman en $[b]_y^d H(y^b)$, con $[b]_y=1+y+\cdots+y^{b-1}$.
Esto da las series ponderadas por el numerador de rectas y por la fórmula de rango dos.
Los maximales de $G$ pasan a grado $bn-3$, los de las escaleras a $bn-2$.
Las inclusiones de proyecciones y las igualdades en los ejes se conservan.
Los intervalos tienen longitudes $b(n-t_v)>0$ porque $Q$ tiene rango tres.
El [pegado por tres vértices independientes](../h-salto/CUBO.md) da entonces
el ideal de orden puro para cualesquiera pesos de los centros. Véase también
[la dilatación en el cubo](../../continuacion-ponderada/raiz/CUBO.md). $\square$

## 9. Consecuencia para tres unitarios

**Corolario candidato a mano.** Quitados los colazos, sea $N$ el dual de rango tres.
Supongamos que tiene exactamente tres clases unitarias y las demás son dobles.
Si $r$ es el rango de la matroide original tras la retirada y $h$ su vector de
independencia, basta $h_{r-2}\ge h_{r-3}$ para que $h$ sea una O-sucesión pura.
Aquí ponemos $h_i=0$ para $i<0$.

Si los unitarios son colineales, se aplica [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md).
Si son independientes y los dobles tienen rango tres, se aplica el §1.
Si los dobles tienen rango dos, su recta deja entre uno y tres unitarios fuera,
independientes. Sirve el caso de núcleo de rango dos del [pegado por vértices](../h-salto/CUBO.md).
Si hay un solo doble tomamos la recta que forma con un unitario y usamos la misma
prueba. Si no hay dobles basta el monomio constante. $\square$
