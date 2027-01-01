# Un umbral absoluto más bajo para tres caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y reducción

**Teorema candidato con antecedentes asistidos por cómputo.**
Sea $M$ un matroide de corrango tres. Quite sus colazos y tome $n$
y $r=n-3$ iguales al tamaño y rango después de quitarlos. Sea $h$ el
vector de su complejo de independencia, sin los ceros finales que
se agregarían al reponer los colazos. Si
$$
          h_{r-3}\ge h_{r-4},\qquad n\ge10^{23}+5 ,
$$
entonces $h$ es una O-sucesión pura.

Es un avance sobre [Acotar tres caídas](ACOTAR_TRES_CAIDAS.md), AT.
Sigue pendiente un intervalo finito en la condición de tres caídas.
No se exige representabilidad. La prueba reutiliza las familias de
AT, sus programas y la notación de
[Ajustes con muchas incidencias](AJUSTES_CON_MUCHAS_INCIDENCIAS.md),
AM, y [Columnas de cuatro](COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md), CC.

Por AT, §2, podemos suponer que en la simplificación del dual todos
los pesos son a lo sumo cuatro y que $k>0$, donde
$$
 \begin{gathered}
 W=n-5\ge10^{23},\qquad c_L=(w_L-5)_+,\quad B=\max_L c_L,\quad K=W-B,\\
 H=h_{r-3},\quad k=H-h_{r-2},\quad
 C=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad T=h_r,\qquad F=2T-J .
 \end{gathered}
$$
Aquí $w_L$ es la masa de cada recta $L$, incluidas las de dos puntos.
Sea $A_0$ una de masa máxima. Por AT, §2, podemos suponer $K\ge6$,
pues si $B>0$ la masa exterior a $A_0$ es $K$. Tenemos
$$
  \delta=H-h_{r-4}=W-\sum_L c_L,\quad 0\le\delta\le K,\quad
  H\ge WK/2,\quad k+\delta=\#\{L:w_L\ge5\}-1.
$$
Llamamos pesados a los puntos de peso tres o cuatro. Usamos $s,R$
para las cantidades de rectas de dos puntos con pesos $31,41$,
respectivamente. Por CC podemos suponer $R<10^7K$.

**Se puede suponer**
$$
                     k,s<10^{12}K .                                  \tag{1}
$$
En efecto el argumento de AM, §2, vale con el presente umbral.
Para $K\ge1000$ no necesita la cota de tamaño de AM. Para
$6\le K<1000$ solo necesita que el máximo sea el último y que
$B=W-K$ permita reservar de 6 a 17 filas. Esto se cumple aquí.
El argumento también vale sin cuádruples, pues usa las identidades
de CC y las cotas de AM, (2), ahora con $F_4=R=0$. Los parámetros
de [Densidad](TRES_CAIDAS_POR_DENSIDAD.md) se toman con
$D=2\cdot10^7 K$ en las tolerancias como en AM. Basta por tanto
$k\ge10^{12}K$ o $s\ge10^{12}K$ para terminar.

## 2. Pocas incidencias de unitarios

Suponga $F\le H/100$. Si $K<460$ y los pesos no superan tres,
aplica AT, §3, pues $W\ge10^{12}K^4$. Para peso máximo cuatro y
$K<460$ aplicamos la prueba de
[Cuatro y exteriores mixtos](CUATRO_Y_EXTERIORES_MIXTOS.md) con
$W\ge10^{15}K^3$, que se cumple. En efecto en su §2 sigue valiendo
$(B+5)/4-\binom K2\ge W/5$ y $3W/25>k+\delta$. Se conserva (2)
de allí, ya que $3W/25-k-\delta\ge W/12$. El §3 no requiere más.
En el §4, con $q=10^{13}K^2$, se tiene
$$
 W/12\ge\max\{K^2+K+15q,\ K(10^{12}K+K)+2K+7Kq\} .
$$
Esto da $Q\ge0$ y $n_2\ge K$. La cota de $n_1$ es independiente
de $W$, por lo que se aplica la colocación de esa nota.

Para $K\ge460$ usamos la prueba de
[Pocas incidencias](POCAS_INCIDENCIAS_Y_CUADRUPLES.md), PI.
Justificamos la sustitución de $K\ge100000$ en esa prueba.

* La parte combinatoria de
  [Dos diagonales sin triples](DOS_DIAGONALES_SIN_TRIPLES.md)
  usa $K\ge256$. El coste final de PI, §3, queda cubierto porque
  $109W+2030+27F+17k\le H$, por (1) y $H\ge WK/2$.
* En PI, §4, cuando hay al menos dos unitarios vale $F\ge K/4\ge115$.
  Tanto $j\le4F/9+8/3$ para nueve o más unitarios como
  $j\le(2F+16)/3$ para dos a ocho y a lo sumo un triple dan
  $F\ge j+31$. Aquí $j$ cuenta los cortes uno conservados.
  Con un triple y un unitario la rama que requiere el modo I
  usa $4F\ge K-36$ y $j\le2$.
* Para $t\ge2$ triples y a lo sumo ocho unitarios la cota de
  $P_0$ de PI, §4, aún da $P_0\ge16$. Entre dos y cuatro triples
  se tiene $P_0\ge K/4-6-3\cdot38/2-16-1/2$. De cinco a trece
  se tiene $P_0\ge K-78-3\cdot182/2-52-1/2$. Desde catorce se
  tiene $P_0\ge(t-1)K/4-K-3(K+1)/2-4t-1/2$.
* En PI, §5, la masa exterior $K_0$ a la recta de los dos
  cuádruples es al menos 460 y hay al menos 230 puntos exteriores
  por $K_0\le2n$ en la notación local. La última aplicación del
  modo I usa $F\ge115$, $j\le 2F/3+4$.

Por tanto la prueba de PI da el resultado en esta rama.

## 3. Muchas incidencias y una recta larga

Queda $F\ge H/100$. Conservamos el tablero B y los parámetros de
AM, §3. Escriba $m$ para el número de pesados,
$\tau=1-m+\sum_L(e_L-1)_+$ con $e_L$ el de pesados en $L$, y
$\tau_4$ para la misma cantidad sobre los cuádruples solos.
Sean $V$ la cantidad de rectas de masa cuatro sin pesados,
$L_0$ la de masa tres más la de masa cinco sin pesados, $D_+$
la de cortes positivos sin pesados y $F_4$ la suma del número de
rectas menos uno por cuádruple. Por CC y AM,
$$
 \begin{aligned}
 a&=C-k-V=k+s+\delta-F_4,\qquad a\ge-\tau_4,\\
 b&=J-C-V=L_0+D_+-\tau,\qquad -\tau\le b\le L_0+K+1 .
 \end{aligned}                                                       \tag{2}
$$
Valen también
$$
        Z=H-4V\ge H/300,\qquad 2L_0\le Z+10^{14}K .                  \tag{3}
$$
En efecto como en AM, (5), se tiene
$|Z-X/2-2L_0|\le10^{14}K$ con $X=F-s-L_0-R\ge-1$.
Aquí $H\ge5\cdot10^{22}K$ y $X+L_0\ge H/100-2\cdot10^{12}K$,
que bastan. Las identidades incluyen $m=0$ con $\tau=\tau_4=1$.

Primero sea $K\le10^{10}$. Se tiene $B>0$. Todos los pesados
están en $A_0$, pues cada pesado exterior daría con **cada**
punto de $A_0$ una recta distinta, de tipo $31$ o masa al menos
cinco. Hay al menos $(B+5)/4>2\cdot10^{12}K+K$ puntos en $A_0$
y a lo sumo $s+k+\delta$ de las rectas indicadas fuera de $A_0$.
Luego $a,b\ge0$ por (2) si hay cuádruples. Sin ellos
$a=k+s+\delta\ge0$, y $b\ge0$ incluso si $m=0$, pues entonces
$D_+\ge1$ por $A_0$.

En el rectángulo inferior de ancho $K$ y alto $B$ usamos AM,
§4, con una modificación. Las bandas de cuadrados y sus dos
filas de protección se conservan, dejando $v<6K$ cuadrados sin
hacer. En cada grupo de cuatro filas caben hasta $K$ columnas
de cuatro, juntas al extremo derecho. Análogamente se colocan
hasta $K$ columnas de tres por grupo de tres filas. Se marcan
las celdas sobrantes. Cada columna tiene solo la marca superior,
el borde derecho del grupo es el del tablero y las vecinas
horizontales interiores tienen edades iguales. Las edades se
conservan al apilar los grupos. Para las $k$ columnas de cuatro
y $a+v$ de tres se gastan así a lo sumo $4k+3(a+v)+7K$ celdas.
Contando protección, parte superior, redondeo de filas y ese gasto,
la pérdida además de los cuadrados hechos no pasa de
$$
          K(K+1)/2+20K+4k+3(a+v)<2\cdot10^{13}K<0.01Z.
$$
Por (3) se conservan las dos cotas finales de AM, §4,
área libre de al menos $0.99Z$ y entre cero y $0.51 Z$ unos
pendientes. Se termina por la regla de unos de AM, §3.

## 4. Muchas incidencias y muchos exteriores

Sea $K>10^{10}$. Si no hay cuádruples se aplica AT, §3,
pues $K\ge2\,200\,000\,000$. Suponga que hay al menos uno.
Ajustamos el tamaño de la zona de trabajo de AM, §5, a las
incidencias. Ponga
$$
 d=\lceil(k+s)/K\rceil,\qquad q=\min(K,85d^2),\qquad p=32q+1024d.
$$
Se tiene $1\le d\le2\cdot10^{12}$ por (1). Las dos desigualdades
de AM, §5,
$$
 (m-1)K/2\le F_4+2F_3,\qquad F_4+F_3\le k+s+\delta+\tau
$$
usan $F_3$ análogo a $F_4$ para los triples. Como $\delta,\tau\le K$
dan $m\le1+4(d+2)\le13d$. Por parejas de pesados,
$$
 0\le\tau,\tau_4\le q\le10d\sqrt K,\qquad
 42p\le0.14dK .                                                     \tag{4}
$$

Usamos como en AM las $10^{16}$ filas de abajo y sus primeras
$u=\lfloor K/4\rfloor$ columnas, marcando las celdas sobrantes.
Queda pendiente hacer $V$ cuadrados y completar los unos según
AM, §6. Antes de esos cuadrados necesitamos $k$ treses, $k+a$
doses y a lo sumo $k+a+b$ unos. Estas metas salen de (2).

Recordamos dos reglas de AM. Una fila de hasta $u-2$ columnas de
cuatro, más su final de dos columnas, gasta por cada columna
original un tres, un dos y un uno. El final añade un dos y dos
unos. Una fila de columnas de tres gasta por columna un dos y un
uno y su final añade un uno. Los finales protegen los grupos a la
derecha. En todos los usos se completan filas hasta que solo quede
la última, posiblemente incompleta. Para hasta $k$ columnas de
cuatro se necesitan $j_4\le6d$ filas y para hasta $\max(0,a)$
columnas de tres, $j_3\le16d$, pues $a\le(d+1)K$.

### Si $k\ge42p$

Use $p$ posiciones de CC, §3, con siete columnas por posición,
incluida la separadora. Se ponen en filas de 24 de altura, cada
una con capacidad $\lfloor(u-2)/7\rfloor\ge K/30$. Su número
$j_p$ satisface
$$
              j_p\le 1+30p/K\le2d
$$
por (4). Cada fila termina como en AM, §5, en dos columnas
adicionales por las seis repeticiones del fondo, que en total
aportan seis doses y doce unos por fila. Cada posición antes
de ajustar aporta 42 de cada edad. Se permite apilar las filas,
pues el borde superior tiene edades a lo sumo uno y las piezas
realizan sus edades positivas internamente.

Use además $k-42p$ columnas de cuatro y $\max(0,a)$ de tres.
Antes de ajustar se han realizado los $k$ treses. El error para
$k+a$ doses es a lo sumo $q+j_4+6j_p\le q+18d$. El error para
$k+a+\min(0,b)$ unos es a lo sumo
$2q+2j_4+12j_p+j_3\le2q+52d$ por (2) y (4).
Bastan $8(3q+70d)\le p$ posiciones de CC para corregir ambos,
sin cambio en los treses. Tras los cuadrados faltarán
$\max(0,b)\le L_0+K+1$ unos.

### Si $k<42p$

Con un solo pesado, $s=0$ y (4) obliga a $d=1$, pues con $d\ge2$
sería $k>(d-1)K\ge dK/2$.
Así $k<u-2$. El caso sin triples de AM, §5, se aplica literalmente.
Allí se usa $b\ge a\ge1$, se ponen $k$ columnas de cuatro en una
fila y $a-1$ de tres con sus finales. Tras los cuadrados faltan
$b-1-j_3\ge0$ unos.

Si $m\ge2$ se tiene $k+s\ge0.49dK$. En efecto para $d\ge2$ basta
$k+s>(d-1)K$. Para $d=1$ use AM, (7) u (8), según haya dos
cuádruples o un cuádruple y un triple. Dan $k+s\ge K/2-q$ y
$q\le85$. Por tanto $s\ge0.35dK$ y $a\ge s-q\ge0.34dK$.
La última cota usa $a=s+P-\tau_4$ de AM, (4), donde $P$ cuenta
las rectas de masa al menos cinco sin cuádruple.

Use $k$ columnas de cuatro y $z=q+100d$ copias del primer dibujo
de [Bandas](BANDAS_CON_EDADES_HASTA_DOS.md), §3, de ancho cinco
y alto seis. Como en AM se agrega al final de cada fila una columna
$1,0,0,1,0,0$ desde abajo, que protege el borde derecho. También
aquí se permiten filas apiladas, pues el borde superior consta
de marcas. Caben al menos $K/30$ copias por fila, así que se usan
$j_z\le2d$ filas por $z\le p$. Los dibujos con sus finales dan
$10z$ doses y $9z+2j_z$ unos. Coloque
$$
                  a-j_4-10z\ge0
$$
columnas de tres con sus finales. La desigualdad sale de (4)
y $a\ge0.34dK$. Con esto se alcanzan los doses y los treses.
Tras los cuadrados quedarán
$$
              b+z-j_4-2j_z-j_3
$$
unos. Esta cantidad es no negativa por $b\ge-q$ y las cotas del
número de filas.

### Completar los unos

En todos los casos las alturas suman a lo sumo
$4\cdot6d+3\cdot16d+24\cdot2d\le120d<10^{16}$.
Quedan por realizar, además de los cuadrados, a lo sumo
$$
       L_0+2K+1+100d\le0.51Z
$$
unos por (3). La pérdida de AM, §6, es a lo sumo
$10^{16}K+11K+5W+72\le0.01Z$ por $Z\ge WK/600$, $W\ge10^{23}$
y $K>10^{10}$. Al realizar los cuadrados queda por tanto área
libre de al menos $0.99 Z$ en bloques de seis por doce. En esa
área se puede obtener cualquier número de unos desde cero hasta
siete doceavos del área, que es suficiente. Las frecuencias
realizadas dan el ideal puro por CC, §2. $\square$

## 5. Control auxiliar

El [programa](control_umbral_para_tres_caidas.py) se ejecuta
con Python 3 desde la carpeta de CC y lee sus nueve dibujos.
Comprueba la regla de edades al apilar 15 129 pares de filas
de la construcción del §4 y 81 940 pares de filas al borde
derecho del §3. También ensaya los márgenes del §2 para
$6\le K\le1000$ y 735 pares $(K,d)$ del §4. El
[registro](umbral_para_tres_caidas.log) permite repetir estos
contrastes. Las cotas de esta nota se demuestran a mano y los
ensayos no sustituyen los programas de las familias anteriores.
