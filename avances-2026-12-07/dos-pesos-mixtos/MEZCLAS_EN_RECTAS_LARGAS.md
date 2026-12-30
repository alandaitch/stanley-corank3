# Tres caídas con pesos hasta tres y una recta larga con exteriores mixtos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema candidato.** Sea $N$ de rango tres sin lazos, con pesos
uno, dos o tres en los puntos de su simplificación, dados por las
multiplicidades de las clases paralelas. No se exige que aparezcan
los tres pesos. Sean $r$ el rango de $N^*$ y $h$ el vector de su
complejo de independencia. En las rectas $L$ de la simplificación,
incluidas las de dos puntos, sea $w_L$ la masa. Fije una recta $A_0$
de masa máxima y ponga
$$
  W=r-2,\quad c_L=(w_L-5)_+,\quad B=c_{A_0},\quad
  K=W-B,\qquad k=h_{r-3}-h_{r-2}.
$$
Suponga
$$
   h_{r-3}\ge h_{r-4},\qquad K\ge6,\qquad W\ge10^{12}K^4 .
$$
Si entre los puntos fuera de $A_0$ hay al menos dos pesos distintos,
entonces $h$ es una O-sucesión pura. También se obtiene la conclusión
sin la condición sobre los pesos exteriores cuando $k\ge10^6K^2$.

Los umbrales son holgados. El caso $k\le0$ se incluye por
[Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md), asistido por cómputo.
El argumento para $k>0$ es a mano. Trabajamos en este último caso.

Usamos [Reserva de edades](RESERVA_DE_EDADES.md), RE,
[Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md), DD, y
[Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md), DU.
La novedad respecto de RE es que se reservan filas completas en el
rectángulo inferior y alcanzan anchos desde seis. En lo que sigue
$A_0$ tiene masa $B+5$ y el peso total fuera de ella es $K$.
Como $B>K$, es el único corte máximo.

### Identidades

Conservamos las letras de RE, §§1 y 2. En particular
$$
 \begin{gathered}
 H=h_{r-3},\quad C=h_{r-2}-h_{r-1},\quad
 J=h_{r-1}-h_r,\quad T=h_r,\quad F=2T-J,\quad \eta=J-C,\\
 \delta=W-\sum c_L=h_{r-3}-h_{r-4}\ge0,\qquad
 k=\#\{L:w_L\ge5\}-1-\delta .
 \end{gathered}
$$

Sea $s$ la cantidad de rectas de masa cuatro con triple y $V$ la
de masa cuatro sin triple. Sea $L_0$ la suma de la cantidad de rectas
de masa tres y la de masa cinco sin triple. Llame $D_+$ a la cantidad
de cortes sin triple. Si hay $t$ triples y $h_L$ de ellos en cada
recta $L$, ponga $\tau=1-t+\sum(h_L-1)_+$. Tenemos
$$
 \begin{gathered}
  0\le\tau\le K,\qquad 0\le\delta\le K,\qquad 0\le D_+\le K+1,\\
  C=2k+s+V+\delta,\qquad \eta=L_0+V+D_+-\tau,\qquad
  X=F-s-L_0\ge-1 .                                                  \tag{1}
 \end{gathered}
$$
Se admiten $t=0$ y $\tau=1$ en (1) y en RE, (2). En efecto, en
ese caso $J-2C+k$ es el número de rectas de masa tres por
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
§1, y $C-k$ es la cantidad de rectas de masa al menos cuatro menos
uno. Estas identidades vienen del numerador del dual y valen también
sin hipótesis sobre la posición de los unitarios.

Recordemos por qué se tiene la última cota de (1). Sean $u$ la
cantidad de unitarios e $i_L$ la de unitarios en $L$. Por las
incidencias de los unitarios,
$$
 X=\sum_L(i_L-1)_+-u+\#\{L:i_L>0\}-s-L_0 .                          \tag{2}
$$
La suma es al menos $u-1$ por conexión y las rectas de $s,L_0$
tienen algún unitario.

En los tableros se asigna a cada celda su edad, el número mínimo de
pasos arriba o a la derecha para llegar a una marca. Cada marca
$(x,y)$ da un maximal $(x,y,r-x-y)$. Se usan las letras $T,J,C,k$
también para las frecuencias de cero, uno, dos y tres en piezas
parciales. Son aditivas cuando las edades internas se conservan.
La regla local en una celda positiva toma uno más el mínimo de las
edades sucesoras.

## 2. Tres piezas en anchos pequeños

La tabla da cada pieza por sus columnas, **de derecha a izquierda**,
cada columna **de abajo arriba**. Se presentan con doce filas.

~~~text
6 210210101010 321321212121 321032323232 102121033210 212102121021 323213232132
7 102102101010 213213212121 323210323232 210321210210 101102321321 212212102210 323323213321
6 000000000000 111100111000 222211222100 210022210210 021121021210 002221002210
~~~

Las dos primeras no tienen marcas abajo ni a la izquierda y sus
edades arriba y a la derecha no superan dos. Tienen
$F=\xi=0$, donde $\xi=4T-\text{área}+2k$, y dan respectivamente
14 y 16 treses. La tercera tiene bordes superior y derecho de edades
a lo sumo uno y
$$
                   k=0,\quad C=21,\quad J=20,\quad F=42 .
$$
La verificación se hace por la regla local y el recuento de entradas.
Se encontraron por programación dinámica sobre columnas del tablero
traspuesto. Se conservaron por columna final los mejores valores de
$6k-\text{área}+\lambda\xi$, con $\lambda=0,-3$ en las primeras
dos búsquedas. En la tercera se maximizó $C-J$ sin treses.

## 3. Si $k\ge10^6K^2$

Use el tablero A de RE, §2, cuyo ancho es $K$ pues el corte $B$
va al final. Se omiten los $G$ cortes de tamaño uno y se agrupan
los $\delta+G$ huecos en $p$ parejas y $q$ ternas, salvo un hueco
aislado si $\epsilon=[\delta+G=1]=1$. Los objetivos para el área
$A$ y las edades son
$$
      A=H+G+p+3q,\qquad (T,J,C+q,k',G),\qquad k'=k+p+2q .
$$
En particular $G\le K$. Con $\xi=4T-A+2k'$ vale por RE, (2),
$$
  A=6k'+X/2+2L_0+3s+4V+\alpha,\qquad
  \xi=3X/2+2L_0+s+\beta,\qquad |\alpha|,|\beta|\le40K .            \tag{3}
$$

### La parte superior

Sea $B_0$ múltiplo de doce con $6\le B-B_0\le17$.
Quitamos provisionalmente el rectángulo inferior de ancho $K$ y
alto $B_0$. Queda un área $E\le K(K+19)\le5K^2$ porque las alturas
no superan $W+2$. Esta parte se puede cubrir con las piezas básicas
de DD, §4. En efecto se divide en las columnas de cada índice
anterior al corte $B$ en la lista de RE, §3. Cada índice da ancho
al menos dos y altura restante uniforme al menos seis. También
vale en el caso del hueco aislado, que aumenta el ancho del primer
corte. Se dividen ambas dimensiones en doses y treses.

### Filas libres y reserva

Divida $K$ en seises y doses, quitando primero un siete si es impar,
con a lo sumo dos doses. En cada banda de doce filas cada seis o
siete permite una casilla de doce por seis o siete. Hay al menos
una casilla por banda y el área de la banda no pasa de 132 veces
su número de casillas. Desde arriba del rectángulo inferior reserve
bandas hasta tener por primera vez $M\ge10^4K^2$ casillas. Se tiene
$M\le10001 K^2$ y área reservada $U\le132M$. Hay lugar pues
$KB_0\ge K(W-K-17)>132\cdot10001K^2$.

En las bandas libres procedemos desde abajo con los cinco tipos de
RE, §4. Para los primeros cuatro usamos las áreas
$$
              \lfloor X/2\rfloor,\qquad 2L_0,\qquad 3s,\qquad 4V.
$$
Si $X=-1$ se toma la primera nula y se resta una unidad de $L_0$
o de $s$, como en RE, §5. Cabe todo porque $6k'\ge6\cdot10^6K^2$
supera $U+E+40K+4$ en (3). Se redondea cada área hacia abajo a
bandas completas, perdiendo menos de $12K$ por tipo. Se usan primero
marcas, luego dominós verticales, luego barras verticales de uno por
tres y luego cuadrados ordinarios. El resto se cubre con barras de
dos por tres. Se entiende la opción de doce por siete de DD con
$F=k=\xi=0$ en la parte impar de las bandas de cuadrados. Las barras
de dos por tres se orientan según DD, §4, para cubrir el ancho.

Dentro de la reserva llenamos los doses con barras de dos por tres.
Se conservan todas las edades como en RE, §4. Las barras verticales
de uno por tres se alinean en todo el ancho. Las sucesoras externas
de las piezas de DD o de las dos primeras piezas del §2 se hallan
siempre en otra pieza con bordes inferior e izquierdo positivos.

### Cuentas y ajuste

Llamemos $b_3,F_b,\xi_b$ al número de treses y los parámetros ya
realizados fuera de las $M$ casillas. Sus anchos se denotan $w_i$.
Por la tabla del §4 de RE se tiene
$$
 \begin{gathered}
   0\le F-F_b\le50K,\qquad |\xi-\xi_b|\le50K^2,\\
         \left|k'-b_3-\sum_i 2w_i\right|\le50K^2 .                  \tag{4}
 \end{gathered}
$$
En efecto, para $F$ se pierde a lo sumo uno antes del redondeo y
luego a lo sumo $12K(2+1+1)$. Para $\xi$ se suman $40K$ por (3),
doce por los ajustes de $X$ y de los dos tipos siguientes,
$3\cdot3\cdot12K$ por redondeos y a lo sumo $E$ de la parte superior.
Para los treses, si las casillas se cubrieran con barras aportarían
$\sum_i 2w_i$. El área de todas las barras diferiría de $6k'$ en
a lo sumo $40K+4+48K+E$. Se divide por seis y se añaden a lo sumo
$E/6$ treses de la parte superior.

En $G$ casillas usamos la opción con un cuatro y dos treses de DD.
En $F-F_b$ usamos la opción de DU, §4, con aporte uno a $F$.
Quedan por realizar $k'-b_3-2G$ treses, cantidad positiva por (4).
Cada casilla restante admite $2w_i+2$ treses con $F=\xi=0$ por
el §2. La capacidad sobrante si se usaran esas opciones es al menos
$$
              2M-50K^2-16\cdot51K>M .
$$
Se usan en orden hasta antes de pasar el objetivo. Faltan a lo sumo
quince treses y quedan más de $M/16$ casillas por la capacidad
sobrante. Añada los treses que faltan de a uno por casilla mediante
DD, §4. El error restante en $\xi$ es múltiplo de cuatro, ya que
coinciden el área y el número de treses. Se corrige en a lo sumo
$(50K^2+200K+30)/4$ casillas mediante las opciones de DD con
$\xi=\pm4$. Toda casilla sobrante se llena con la opción nula de
DD. Quedan ajustados los cuatro parámetros y esto prueba el caso.

## 4. Un criterio para el rectángulo inferior cuando $k$ es menor

Suponga ahora $0<k<10^6K^2$. Usamos el tablero B de RE, §2,
sin cambios de diagonales, con las metas $(T,J,C,k)$. La parte
superior fuera del rectángulo de ancho $K$ y alto $B$ tiene área
$E\le K(K+1)/2$. Marcamos cada una de sus celdas. Además usamos
$3k$ filas completas para los $k$ treses. En cada tres filas se pone
una barra de ancho dos en el borde derecho, con una sola marca en
su esquina superior derecha y el resto del ancho del tablero lleno
de marcas. El borde derecho del tablero no tiene sucesoras en esa
dirección y las edades en la fila superior de la barra son uno y
cero. Por tanto se mantienen las edades. La parte superior junto
con estas filas aporta
$$
         C_0=2k,\qquad \eta_0=0,\qquad
         F_*=2E+2(3K-6)k\le7\cdot10^6K^3.                           \tag{5}
$$

Se admiten dos bandas adicionales de ancho $K$, con repetición.
En ambas el borde superior tiene edades a lo sumo uno.

* En doce filas ponemos la tercera pieza del §2 al extremo derecho
  y el resto del ancho con marcas. El aporte a $(C,\eta,F)$ es
  $(21,-1,24K-102)$.
* En catorce filas usamos abajo, en doce filas, la opción de doce
  por seis de DD, §4, con $k=0$, $F=0$ y $\xi=4$ a la derecha,
  y dominós verticales en lo demás, incluidas las dos filas de arriba.
  Sobre la pieza de DD los dominós muestran edad uno abajo. Así se
  conservan las edades y el aporte es $(15,7K-13,7K-36)$.

Ninguna añade treses.

**Criterio.** Sean $p,q,Q$ enteros no negativos. Descontamos (5),
$p$ bandas del primer tipo y $q$ del segundo. Defina
$$
 \begin{aligned}
 n_3&=s+V+\delta-21p-15q-Q,\\
 n_2&=L_0+V+D_+-\tau+p-(7K-13)q-Q,\\
 2n_1&=F-F_*-(24K-102)p-(7K-36)q-n_3-n_2 .
 \end{aligned}                                                       \tag{6}
$$
Es suficiente que
$$
        n_3,n_2\ge0,\qquad \max(n_2,n_3)\ge K,\qquad n_1\ge8K^2.    \tag{7}
$$

En efecto se necesitan $n_1$ marcas, $n_2$ dominós, $n_3$ barras
de uno por tres y $Q$ cuadrados ordinarios. Los parámetros
$C,\eta,F,k$ coinciden por (6). Determinan el área, así que las
partes caben en área y $n_1$ es entero.

En la base use bandas completas de doce filas, cada una por el
equivalente de $3K$ cuadrados, hasta que falten menos de $3K$.
Para $K$ impar se usa una pieza de doce por siete de DD como en el
§3. Justo encima va al menos una banda completa de dominós o de
barras verticales de uno por tres, posible por (7). Así las celdas
de arriba de las bandas de cuadrados, de edades a lo sumo dos, no
reciben marcas vecinas como sucesoras. Se colocan todas las demás
bandas completas de dominós o de esas barras. Todas tienen marcas
en su fila superior.

Para los cuadrados restantes se usan hasta $3K$ bandas de dos filas,
con un cuadrado en cada una. Para el resto de cada uno de los otros
dos tipos se usa una sola banda, de dos o tres filas. Las barras de
uno por tres van juntas al extremo derecho, alineadas. Cubrimos el
ancho sobrante de estas bandas con marcas, gastando menos de
$6K^2+5K\le8K^2$. Las edades internas se mantienen como en (5).
Las marcas que faltan completan un número entero de filas porque
los demás usos del rectángulo son por filas completas y ya coincide
el área. Se apila todo bajo las bandas de (5) y las dos opciones
adicionales, dejando al final la parte superior de $E$ marcas.
Así se cumple el criterio.

## 5. Aplicación a todos los exteriores mixtos

Sean $v,z,e$ las cantidades de unitarios, dobles y triples fuera
de $A_0$. Al menos dos son positivas. Un punto de $A_0$ se llama
simple aquí si cada recta distinta de $A_0$ que lo contiene pasa
por un solo punto exterior. Toda pareja de exteriores contribuye
a lo sumo a un punto no simple de $A_0$. Por tanto hay a lo sumo
$\binom K2$ no simples. Sean $N_i$ las cantidades de simples de
peso $i$ en $A_0$. Se tiene
$$
           N_1+N_2+N_3\ge(B+5)/3-\binom K2\ge W/4 .
$$
Por cada simple se cuenta una recta diferente con cada exterior.
Según la masa de esas rectas se obtiene
$$
  s\ge N_1e,\qquad L_0\ge N_1z+N_2v,\qquad V\ge N_2z,\qquad
  X\ge N_1v-1 .                                                      \tag{8}
$$
En la última cuenta las $N_1v$ rectas de masa dos tienen unitarios
pero no se descuentan en (2).

Verificamos (7) usando también
$$
 2n_1=X-F_*+\tau-\delta-D_++2(Q-V)+(122-24K)p+38q .                 \tag{9}
$$

### Hay triples exteriores

Se tiene $N_2+N_3\le k+\delta$ por las rectas de masa al menos
cinco con un triple exterior fijo. Así $N_1\ge W/12$ y $s\ge W/12$.

* Si $v>0$, en (6) tome $Q=V$, $p=K$, $q=0$. Entonces
  $n_3\ge W/12-21K\ge K$ y $n_2\ge0$ porque $\tau\le K$.
  Por (8) y (9),
  $2n_1\ge W/12-1-F_*-2K-1-24K^2\ge16K^2$.
* Si $v=0$, entonces $z>0$ y $L_0\ge W/12$. Tome
  $Q=V+10^8K^3$, $p=q=0$. Ahora
  $n_3,n_2\ge W/12-K-10^8K^3\ge K$ y
  $2n_1\ge-1-F_*-2K-1+2\cdot10^8K^3\ge16K^2$.

### Solo unitarios y dobles fuera

Aquí $v,z>0$ y $N_3\le k+\delta$ por un doble exterior fijo.
Así $\max(N_1,N_2)\ge W/12$, $L_0\ge W/12$.

* Si $N_1\ge W/12$, tome $Q=V,p=q=0$. Se tiene $n_3\ge0$,
  $n_2\ge W/12-K\ge K$ y $2n_1\ge W/12-1-F_*-2K-1\ge16K^2$.
* Si $N_2\ge W/12$, tenemos $V\ge W/12$. Todos los triples
  están en la recta y cada recta contada en $s$ usa un unitario
  exterior, luego $s\le K(N_3+\binom K2)\le 2\cdot10^6K^3$.
  Use
  $$
                  p=0,\quad q=10^7 K^3,\quad Q=V+s+\delta-15q\ge0 .
  $$
  Así $n_3=0$ y
  $n_2\ge W/12-2K-2\cdot10^6K^3-7Kq\ge K$.
  Por (9), $2n_1\ge-1-F_*-(K+1)+8q\ge16K^2$.

En cada paso bastan los umbrales del §1 y (5). Queda probado el
teorema. $\square$

## 6. Control auxiliar

[Programa](control_mezclas_en_rectas_largas.py) y
[registro](mezclas_en_rectas_largas.log), Python 3 con aserciones.
Se leen también las tablas de DD y DU. Se controlaron las quince
plantillas y se armaron 1036 pilas de anchuras entre seis y 33 para
verificar las adyacencias del §4, con 1 121 232 celdas en total.
El control incluye catorce márgenes polinómicos por coeficientes en
$K-6$ y 103680 sustituciones en (9). Son comprobaciones adicionales,
sin búsqueda requerida para el teorema.
