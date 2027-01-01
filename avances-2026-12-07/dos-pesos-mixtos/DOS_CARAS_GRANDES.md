# Dos caras enteras en espacios grandes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea $P$ simple de rango tres, con $v\ge200$ puntos y $L$ rectas.
Sea $K$ el mayor tamaño de recta.
Existe un ideal puro con la serie del dual que contiene las dos caras
$$
 \{(x,y,z)\in\mathbb N^3:x+y+z\le v-3,\ yz=0\}
$$
**si y solo si** $K\le v-3$ o bien $K=v-2$ y todas las demás rectas son pares.

La prueba es a mano para $v\ge4096$. Entre 200 y 4095 usa un control entero de desigualdades.

## 1. La serie del interior

Ponemos $N=v-2$. Si $K=v-1$, por [BANDAS, §1](BANDAS.md) se tiene $h_1=2$.
Las caras exigen tres unidades en ese grado. En adelante $K\le v-2$.
La unión de las dos caras tiene $2i+1$ puntos en grado $0\le i\le v-3$.
Por [BANDAS, §1](BANDAS.md), en grados cero y uno da ya los términos pedidos, porque $K\le v-2$.
Falta un ideal de grado $N-3$ con serie
$$
 h_{i+2}-(2i+5)=\binom{i+2}2-
 \sum_{|A|\ge3}\binom{i+|A|-N+2}2,\qquad 0\le i\le N-3.
$$
Este conteo es necesario. Los puntos fuera de las caras tienen $y,z\ge1$ y todo sucesor suyo sigue fuera de las caras.
Al restar $(0,1,1)$ a esos puntos se obtiene el ideal interior, que puede ser vacío.
A la inversa, dado tal ideal, lo trasladamos por $(0,1,1)$.
Cada descenso que sale del traslado cae en una de las caras.
Los maximales de las tres piezas tienen grado $v-3$.

Sin rectas de tamaño $\ge3$ basta el símplice.
Con una sola, recortamos el símplice de grado $\le N-3$ a $x<N-K$ antes del traslado.
Si $N=K$ queda vacío.
En otro caso es puro, pues todo punto de grado menor conserva su sucesor en $y$.
La fórmula resulta al descontar el traslado por $(N-K,0,0)$.

**Borde.** Con al menos dos rectas largas, sea $J+2$ el segundo tamaño, contando empates.
Tenemos $K+J\le v-1$ porque las dos rectas comparten a lo sumo un punto.
En la igualdad se cortan y cubren todos los puntos. Las restantes son pares.
Usamos la construcción de la [revisión, §5](REVISION_DOS_CARAS.md), con [otra revisión del borde](REVISION_BORDE_DOS_CARAS.md).

Sean $D=N-3$, $a=N-K$ y $b=N-(J+2)=K-3$.
Se tiene $a+b=D$ y $b\ge2$ pues $K\ge(v+1)/2$.
Si $a=0$, el coeficiente interior pedido en grado $D$ es $-1$. Esto excluye la recta de $v-2$ con una terna.
Si $a>0$, tomamos el símplice de grado a lo sumo $D$ con $x<a$ e $y<b$.
Las dos regiones excluidas se cortan solo en $(a,b,0)$, en grado $D$.
Para descontar ese solapamiento quitamos $(0,0,D)$.
Su divisor inmediato conserva el sucesor en $y$ porque $b\ge2$.
Los demás puntos inferiores conservan su sucesor en $z$.
Así queda el interior puro con la serie pedida.

**Resto.** Ahora $J\ge1$ y $K+J\le v-2$.
Usamos las cantidades $B_i$ de [PISOS_CARA, §1](PISOS_CARA.md).
El tablero de [CARA_RESERVADA, §2](CARA_RESERVADA.md) tiene ahora $N$ en lugar de $v-1$.
El área original baja en $(v-1)+(v-2)$ y la demanda no cambia.
Así el nuevo margen es $L-2v+2$.
Con $k=N-K\ge J$ basta
$$
 L-2v+2\ge\lfloor k/2\rfloor+\binom{J+1}2. \tag{D}
$$
En efecto, en la prueba de CARA_RESERVADA la cota de diferencias solo se usa para $i\ge2$.
Allí $R_i-k\le 2+\binom B2-iB\le\binom B2$ para $B\ge1$.
El resto del argumento se conserva.

## 2. Cuando falla (D)

Como $L\ge2+(J+1)^2$, la falla da $L<5v$.
Sea $q=v-K\ge J+2\ge3$.
Por [PISOS_CARA, §1](PISOS_CARA.md) se tiene
$$
 K^2q\le(L-1)(v-1),\qquad
 1+Kq-\binom q2\le L <2v-2+(q-2)/2+\binom{q-1}2.
$$
Luego $K<q+5/2+2/(q-2)$ y $q\ge(v-4)/2$.
Así $K^2<12v$.

**Patrones.** Usamos $d$ pisos con $1\le d\le4$.
El piso $j=1,\ldots,d$ tiene espesor $2j$.
Su composición suma $W_j=v-2-j(j+1)$ y lleva $h_j$ doses y $W_j-2h_j$ unos.
Pedimos $0\le2h_j\le W_j$ y $W_j-h_j\ge2$.
Por [CARA_COMPLETA, §2](CARA_COMPLETA.md) quedan
$$
 k=W_d-K,\qquad M=L-2v+2+\sum_{j=1}^d(h_j-1),
$$
$$
 t_{2j}=B_{2j}-(W_j-h_j)-(d-j),\qquad
 t_{2j+1}=B_{2j+1}-h_j-(d-j).
$$
Para $i\ge2d+2$ vale $t_i=B_i$.
Basta que
$$
 k\ge2K,\qquad M\ge\lfloor k/2\rfloor+\binom{J+1}2,\qquad
 t_i\ge\max(1,\lfloor(k+i-1)/(i+1)\rfloor)\quad(2\le i\le2d+1).
 \tag{E}
$$
En efecto, las condiciones sobre los $t_i$ garantizan las diferencias de los primeros niveles como en CARA_COMPLETA, §2.
También fuerzan $2d+1\le J+1$.
Para $2d+2\le i\le J$, con $B=B_{i+1}\ge1$, si $B\le2$ se tiene $R_i\le2K\le k$.
Si $B\ge3$ se cumple
$$
 R_i-k\le2+d(d+1)+\binom B2-iB\le\binom B2,
$$
pues $2+d(d+1)\le3(2d+2)$ para $1\le d\le4$.
Así se aplica la misma prueba de D′, incluida la cuenta hasta grado $N-3$.

## 3. Desde 4096 puntos

Se tiene $q>0{,}94v$ por $K^2<12v$.
Así $K^2<5v/0{,}94$, luego $q>0{,}96v$.
En particular $k\ge2K$ para los cuatro patrones.
Usamos $h_j=\lfloor W_j/2\rfloor$.
Sea $\epsilon=v\bmod2$.

Si $L\ge3v$ usamos $d=2$, con $M=L-v-6-\epsilon$.
Por $J(J+1)\le L-J-3$,
$$
 2M-k-J(J+1)\ge L-3v+K+J-1-2\epsilon\ge0.
$$
La cota (1) de PISOS_CARA da $B_i\ge v-37i(i-1)$.
En efecto, $5(5/0{,}94+1)/0{,}96^2<37$.
Si $2\le i\le3$ queda $t_i\ge v/2-222-1>v/3$.
Para $4\le i\le5$ queda $t_i\ge v/2-740-1>v/5$.

Si $L<3v$ usamos $d=4$, con $M=L-26-2\epsilon$.
El conteo de pares $v(v-1)\le L K(K-1)$ da $K>36$.
Resulta
$$
 2M-k-J(J+1)\ge L-v+K+J-27-4\epsilon\ge0.
$$
Ahora $K^2<3v/0{,}96$.
Así (1) de PISOS_CARA da $B_i\ge v-14i(i-1)$ pues $3(3/0{,}96+1)/0{,}96^2<14$.
Para $2\le i\le3$ queda $t_i\ge v/2-84-3>v/3$.
Para $4\le i\le9$ queda $t_i\ge v/2-1008-3>v/5$.
En ambos casos $k+i-1\le v$ para los índices pedidos. Vale (E).

## 4. De 200 a 4095 puntos

[Programa](segmentos/umbral_dos_caras.py) y [registro](segmentos/umbral_dos_caras.log).
Se reproduce desde esta carpeta con `python3 segmentos/umbral_dos_caras.py`.

Se usa la cota superior $K-2$ en lugar de $J$.
Esto solo refuerza el margen exigido y debilita las cotas de incidencia.
Para cada $v$ se recorre $3\le K\le\lfloor\sqrt{12v}\rfloor$.
La cota inferior de $L$ toma el máximo de $v$, la cota por pares y la cota por $K^2q$.
Se usa $L\le5v-1$ y la falla de (D).
La función `minimo_L` da el mínimo $L$ para alcanzar el margen de (E) con $d$ pisos y la máxima cantidad de doses.
Para $d=0$ usa (D).
Los mínimos no crecen porque cada piso agregado baja $k$ y aporta margen.

Así se separan los intervalos por el primer $d$ suficiente.
En cada intervalo $[A,U]$ se controla (E) con $L=A$ en el margen.
Para cada $i$ se exige que la función `admite` de [CARA_COMPLETA, §3](CARA_COMPLETA.md) descarte $B_i$ menor que el valor necesario usando $L\le U$.
Si el patrón máximo falla se revisa cada valor de $L$ por separado.
Se admiten patrones más largos y cantidades menores de doses.
Las dos cantidades exigidas a $B_{2j},B_{2j+1}$ dependen solo de $h_j$ para $d$ fijo.
Se toma el mayor $h_j$ que cumple ambas.
El control final exige el margen de (E) con esas elecciones.

**Comprobado.** Con uno, dos, tres y cuatro pisos se cubrieron respectivamente 289.034, 235.837, 171.246 y 93.897 intervalos de $L$.
Los controles individuales cubrieron 10.618 valores con tres pisos y 518 con cuatro.
No quedó ningún caso. $\square$

## 5. Patrones de dos caras para la mezcla

**Corolario.** En el [Lema C2 de CONO, §4.3](CONO.md), para $v\ge200$ se puede quitar la hipótesis de pavimento si hay al menos una omisión.
Se mantienen (i), (ii) y (iii) de esa nota.

*Prueba.* Sean $d=v-3$ y $U$ las unidades distintas pedidas para omitir entre las dos caras.
Por (ii) podemos disolver $|U|$ ternas.
El espacio resultante tiene rango tres y recta mayor de tamaño a lo sumo $v-2$.
En efecto, una recta de tamaño $v-1$ impediría la existencia de la terna disuelta.
Si hay dos rectas largas después de disolver, las dos mayores no pueden cubrir todos los puntos.
La terna disuelta era distinta de ambas.
Tiene a lo sumo un punto en cada una.
En particular la unión de las mayores mide a lo sumo $v-1$, de donde $K+J\le v-2$.

El teorema da las dos caras completas.
Quitamos las unidades de $U$.
Cada terna disuelta había aumentado en uno la serie en grado $d$ y solo allí.
Así queda la serie correcta, y las presencias pedidas se conservan por (iii).
Por (i) un punto de grado $d-1$ con una sola coordenada nula conserva al menos un sucesor en su cara si está en ellas.
Lo mismo vale para los extremos sobre los ejes $y$ o $z$.
El punto $(d-1,0,0)$ solo perdería los tres sucesores si se omiten la esquina y sus dos vecinas.
Eso viola (i) en la cara en que se pide omitir la esquina.
Un punto fuera de las caras no pierde sucesores.
Esto prueba la pureza. $\square$

La implicación para diez puntos sin pavimento tiene una [obstrucción](C2_DIEZ.md).
El corolario no decide los tamaños intermedios ni la compatibilidad de dos cuadrículas en la esquina.

[Revisión independiente y controles](REVISION_DOS_CARAS.md). La segunda verificación cubrió 802.050.067 ternas de parámetros entre 200 y 4095. No se enumeraron espacios lineales.
