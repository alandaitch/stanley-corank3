# Ajustes con muchas incidencias y pesos hasta cuatro

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sean $N$ de rango tres sin lazos, $h$ el vector del complejo de
independencia del dual y $r$ el rango de este último. Los pesos de
la simplificación son las multiplicidades de las clases paralelas.
Para cada recta $L$, incluidas las de dos puntos, sean $w_L$ su
masa y $c_L=(w_L-5)_+$. Usamos
[Columnas de cuatro](COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md), CC,
con su notación y sus identidades (1) a (3). En particular
$$
 W=r-2,\qquad B=\max c_L,\qquad K=W-B,\qquad H=h_{r-3},
 \qquad k=H-h_{r-2}.
$$
La cantidad $F$ suma el número de rectas menos uno por cada
unitario. Son $R$ las rectas de tipo 41 y $s$ las de tipo 31,
donde los dígitos indican los pesos sin puntos adicionales.

**Teorema candidato a mano.** Suponga pesos de uno a cuatro, con
al menos un cuádruple, $h_{r-3}\ge h_{r-4}$ y $k>0$. Suponga $K\ge6$
y una de las dos cotas
$$
                K\ge10^{40}\qquad\text{o bien}\qquad
                W\ge10^{25}K^4 .                                    \tag{1}
$$
Si $F\ge H/100$ o $k\ge10^{12}K$ o $s\ge10^{12}K$, entonces $h$
es una O-sucesión pura. Las cotas se eligieron con margen.

Usamos [Tres caídas por densidad](TRES_CAIDAS_POR_DENSIDAD.md), TD,
y [Bandas](BANDAS_CON_EDADES_HASTA_DOS.md), BA.
La prueba tiene dos pasos. Si hay muchas rectas 41, muchos treses
o muchas rectas 31, basta una zona de ajuste con un tipo dominante
de pieza. Cuando faltan las tres condiciones pero hay muchas
incidencias de unitarios, usamos primero las edades dos y tres.
Los unos se pueden completar en el área que queda.

## 2. Si abundan los treses o las rectas 31

Por CC basta tratar $R<10^7K$. En el lema de TD podemos usar
$D=2\cdot10^7K$ en lugar de $K$ en todas las tolerancias y mínimos
de (1), (2) y (3) de esa nota. Precisamos el motivo para no
modificar el tablero.

Si $K\ge1000$, la división del §2 de TD da área fija a lo sumo
$50K\le50D$. La cantidad de cortes uno es a lo sumo $K+1\le D+1$.
A partir del §3 de TD solo se usan estas dos cotas, las tolerancias
e hipótesis numéricas y $D\ge1000$. Por tanto se conserva el lema
con el reemplazo indicado.

Si $6\le K<1000$, se cumple la segunda condición de (1). Dejando
el corte máximo al final queda abajo un rectángulo de ancho $K$
y alto $B$, o de alto $B+1$ si el hueco aislado aumenta el segundo
alto y este es el del máximo. En A siempre hay al menos dos cortes
de tamaño al menos dos si se necesita la regla del hueco aislado,
pues en otro caso $K$ sería uno. Las prolongaciones sobre ese
rectángulo tienen área a lo sumo $K(K+1)$. Se toman como cruces
internos. En A son rectángulos con ambos lados de al menos dos,
a dividir en doses y treses. En B se marcan por completo. Reserve
en el rectángulo de abajo de 6 a 17 filas de arriba para que quede
una altura múltiplo de doce. Esas filas se tratan como las fijas
de TD, §2, pues ambos lados miden al menos seis. Así el área fija
es a lo sumo $K(K+18)\le50D$. Queda una sola franja, con las
mismas propiedades de contacto, y se aplican los §§3 a 5 igual.

En las hipótesis de TD use como parámetros $s,V,X$ los de CC y en
lugar de $L_0$ use $L'=L_0+R$, así $F=X+s+L'$. Para el tablero B,
$$
\begin{aligned}
 C-2k-s-V&=\delta-F_4,\\
 J-2k-s-2V-L'&=\delta-F_4+D_+-\tau-R,\\
 H-6k-X/2-2L'-3s-4V&=-4R+
              \tfrac52(\delta+R-F_4)+\tfrac32(D_+-\tau).
\end{aligned}                                                        \tag{2}
$$
Por CC, (2), los tres valores absolutos son menores que $5D$.
En el tablero A, con los parámetros de TD, se pone
$A=H+G+p+3q$, $k_*=k+p+2q$, $C_*=C+q$, con
$2p+3q=\delta+G-\epsilon$, $G\le K+1$ y $q,\epsilon\in\{0,1\}$.
El error de área cambia en $G-5p-9q$, de valor absoluto menor
que $10K$. Además por $2T=F+J$,
$$
 \xi-3X/2-2L'-s=
 2(J-2k-s-2V-L')-(H-6k-X/2-2L'-3s-4V)
                  -G+p+q .
$$
Al sustituir (2), los términos en $R$ se cancelan tras escribir
$F_4=R+(F_4-R)$. El valor absoluto es menor que $20K$.
Las frecuencias son no negativas. En efecto $k>0$ implica $C,J>0$
por [Diferencias](DIFERENCIAS.md), §2. Se satisfacen así las
tolerancias de TD. Con $s\ge10^{12}K$ vale B y con $k\ge10^{12}K$
vale A, pues $25000D\le10^{12}K$. El paso del tablero al ideal
es el de TD, §6. En el conteo hasta grado $r-3$ no intervienen los
puntos de peso cuatro. En los grados mayores se usan las frecuencias
indicadas con los descuentos de las diagonales de A si corresponde.

## 3. Cuentas para el resto

Quedan
$$
             0<k<10^{12}K,\quad s<10^{12}K,\quad
             R<10^7K,\quad F\ge H/100 .                              \tag{3}
$$
Use el tablero B de CC, dejando un máximo al final. Queremos
$(T,J,C,k)$. Conviene trabajar con
$$
       a=C-k-V,\qquad b=J-C-V=L_0+D_+-\tau .
$$
Sean $\tau_4$ el análogo de $\tau$ para los cuádruples solos y
$P$ la cantidad de rectas de masa al menos cinco sin cuádruples.
Por CC,
$$
 a=k+s+\delta-F_4=s+P-\tau_4,\qquad
             -\tau_4\le a\le3\cdot10^{12}K .                         \tag{4}
$$
Con $Z=H-4V$ se tiene
$$
          Z\ge H/300,\qquad 2L_0\le Z+10^{14}K .                     \tag{5}
$$
En efecto CC, (3), da
$|Z-X/2-2L_0|\le10^{14}K$ y $X+L_0=F-s-R$.
Para las dos cotas usamos $X\ge-1$ y
$H\ge WK/2$, de donde por (1) se tiene $H\ge10^{23}K$.
Es suficiente construir los treses y doses y completar los unos,
pues el resto será la cantidad requerida de marcas.

**Regla para los unos.** En un bloque de tres columnas y cuatro
filas caben de cero a siete unos sin ninguna otra edad positiva.
Hasta seis se toman dominós verticales independientes y se marcan
las demás celdas. Para siete se usa la pieza de BA, §3, de filas
$100,011,110,101$. Estas piezas no piden protección exterior.

## 4. La recta muy larga

Si $W\ge10^{25}K^4$, todos los triples y cuádruples están en
la recta máxima. En efecto en ella hay al menos
$(B+5)/4-\binom K2\ge W/5$ puntos que con cada punto exterior
determinan rectas de solo dos puntos. Cada excepción exigiría una
pareja exterior. Un pesado exterior daría al menos $W/5$ rectas
de masa cuatro con triple o de masa al menos cinco distintas de
la máxima. Esto contradice $s+k+\delta<W/5$. Así $\tau=\tau_4=0$
y $a,b\ge0$.

En el rectángulo inferior de ancho $K$ y alto $B$ se colocan en la
base bandas de doce filas de cuadrados, como en CC, §4, a razón de
$3K$ cuadrados por banda. Use
$$
                    m=\max(0,\lfloor V/(3K)\rfloor-1)
$$
bandas, y sea $v=V-3Km$. Estas bandas cuestan $4(V-v)$ celdas.
Si $m>0$ se ponen dos filas de dominós verticales inmediatamente
encima para protegerlas. Se pagan con $K$ de los $b+v$ unos
disponibles después de reservar uno por cada dos pendiente, pues
entonces $3K\le v<6K$. Si $m=0$ no hay que reservar ninguna fila.

Use $k$ grupos de cuatro filas con una columna de cuatro al
extremo derecho, y $a+v$ grupos de tres filas con una barra de tres
en la misma posición, siempre con el resto marcado. Cada uno de
estos grupos aporta un dos y un uno, y solo los primeros dan un
tres. En los bordes superiores no hay edades mayores que uno y a la
derecha no hay celdas. Se marcan también las celdas que sobresalen
por arriba del rectángulo y se redondea hacia abajo la altura
libre a un múltiplo de doce, marcando el sobrante. Queda área
libre por lo menos
$$
             Z-2\cdot10^{13}K^2 > 0.99 Z .                           \tag{6}
$$
En efecto la parte superior tiene área a lo sumo $K(K+1)/2$ y
se usaron además de los cuadrados a lo sumo
$K(13+4k+3a+3v)$ celdas dentro del rectángulo. En la última
desigualdad se usa $Z\ge WK/600$.

Quedan por realizar $b+v-K[m>0]$ unos, cantidad entre cero y
$L_0+8K\le0.51Z$ por (5). En cada banda libre de doce filas se
pueden gastar desde cero hasta $6K+3\lfloor K/3\rfloor$ unos por
la regla del §3 y dominós verticales en las columnas sobrantes.
Como $\lfloor K/3\rfloor\ge K/4$ para $K\ge6$, basta (6). Así
se completa el tablero en esta rama.

## 5. Muchos exteriores

Queda $K\ge10^{40}$. Las dos cantidades $\tau,\tau_4$ son
menores que $10^{27}$. En efecto, para $m$ pesados, por incidencia
en las rectas
$$
 F_4+2F_3=mW+s-\sum_L e_L c_L,\qquad
 F_4+F_3\le k+\delta+s+\tau .
$$
La primera cuenta usa que en cada recta por un cuádruple hay
$1+c_L$ unidades de masa distintas de él, y por un triple hay
$2+c_L-[w_L=4]$. La segunda se obtiene contando una vez las rectas
con pesados y añadiendo $\tau-1$. Como en TD, §6, a lo sumo una
recta contiene más de $(m+1)/2$ pesados. Por tanto
$$
 F_4+2F_3\ge(m-1)K/2 .
$$
Así $m\le 10^{13}$ por (3), $\delta,\tau\le K$. Ambas cantidades
reclamadas se acotan contando parejas de pesados, pues $m\ge1$ y
$\sum(e_L-1)_+\le\binom m2$.

Si hay dos cuádruples, sus aportes a $F_4$ suman al menos
$2W-(W-\delta)-B=K+\delta$, pues solo su recta común se cobra dos
veces. Como $k=F_4+P-\tau_4-\delta$,
$$
                         k\ge K-\tau_4 .                             \tag{7}
$$
Con un cuádruple y un triple, sus aportes a $F_4+F_3$ suman al
menos $3W/2-(W-\delta)-B/2=K/2+\delta$. En este caso
$$
                         k+s\ge K/2-\tau .                           \tag{8}
$$

### Zona de trabajo

Hay un rectángulo de ancho $u=\lfloor K/4\rfloor$ y alto
$\lfloor W/3\rfloor$ en la esquina inferior izquierda. En efecto
para $x<u$ una columna sin corte alcanza esa altura. Si contiene un
corte de longitud $l$ iniciado en $z\le x$ antes del máximo, entonces
$z+2l\le W$ y la altura es al menos $(W-z)/2$. El máximo empieza en
$K$, si existe un corte positivo.

Separe en todo el tablero las $10^{16}$ filas inferiores y use en
ellas solo los primeros $u$ lugares de cada fila para colocar las
piezas que siguen. Marque el resto, incluidas las celdas no usadas.
El objetivo de esta zona es dar exactamente $k$ treses, $a$ doses
y $a$ unos **además** de los $k$ doses y $k$ unos que corresponden
a los treses. Permitiremos modificar la cantidad de unos siempre que
queden por hacer entre cero y $L_0+2K$ unos después de apartar
los $2V$ de los cuadrados. Si $a<0$ solo se exige el total $k+a$
de doses.

Para colocar una fila de $d$ columnas verticales de cuatro o de tres
usamos a lo sumo $d+2$ columnas, con $d\le u-2$. Las columnas de
cuatro tienen edades $3,2,1,0$ desde abajo y a su derecha se añade
una de $2,1,0,0$ y otra de $1,0,0,0$. Las de tres tienen edades
$2,1,0$ y solo se añade una de $1,0,0$. Estos finales garantizan
la regla local, incluso rodeando el conjunto de marcas en todas las
celdas libres. El gasto adicional en $(C,J)$ es $(1,2)$ por fila
de columnas de cuatro y $(0,1)$ por fila de columnas de tres.
Para cualquier cantidad positiva de columnas se usan filas llenas
y una última fila con el resto si sobra algo. Para cero no se
usan filas. En los casos siguientes hay a lo sumo $10^{14}$ filas
de columnas de cada tamaño pues $k<10^{12}K$ y
$\max(a,0)\le3\cdot10^{12}K$.

### Caso de $k\ge10^{35}$

En las primeras 24 filas coloque $10^{30}$ posiciones del §3 de CC,
cada una con seis columnas de fondo y una columna de fondo más a su
derecha. Son $42\cdot10^{30}$ treses y la misma cantidad de doses
y de unos. Agregue al final las dos columnas adicionales de las
filas de cuatro repetidas seis veces en vertical. Esta parte ocupa
$7\cdot10^{30}+2<u$ columnas. No cambia el efecto de los ajustes
de CC. Las dos columnas del final dan la protección a la derecha,
tienen marcas en las filas superiores de cada grupo de cuatro,
y el borde inferior del conjunto está en la base del tablero.

Complete los $k$ treses con filas de columnas de cuatro y haga
$\max(a,0)$ columnas de tres. Antes de ajustar queremos como
referencia
$$
              k+a\ \text{doses},\qquad k+a+\min(0,b)\ \text{unos}.
$$
Los errores respecto de esas dos cantidades son menores que
$4\cdot10^{27}$ por coordenada. En efecto se suman los finales de
las filas y las diferencias $\max(-a,0)\le\tau_4$,
$\max(-b,0)\le\tau$. Por CC, §3, alcanzan las $10^{30}$ posiciones
para corregirlos dejando fijos los treses. Quedan por realizar
$\max(0,b)\le L_0+K+1$ unos después de los cuadrados.

### Caso de $k<10^{35}$

Hay un único cuádruple por (7). Entonces $a=s+P$. Todas las
columnas de cuatro se ponen en una sola fila, con lo que se
llega a $k+1$ doses y $k+2$ unos.

* Si no hay triples, $k>0$ exige $P>0$. En efecto si $P=0$
  todas las rectas que evitan al cuádruple tienen masa a lo sumo
  cuatro y la diferencia de [Diferencias](DIFERENCIAS.md), (2),
  con $z=4$ vale cero. Además $b=L_0+D_+\ge P=a$. Use $a-1$
  columnas de tres, con $j\le a-1$ finales. Quedan $b-1-j\ge0$
  unos después de los cuadrados.
* Si hay algún triple, por (8) se cumple $a\ge s\ge K/3$.
  Use $q=10^{28}$ copias del primer dibujo de BA, §3, de ancho
  cinco y alto seis, una junto a otra. Agregue una columna con
  edades $1,0,0,1,0,0$ desde abajo. En efecto el borde derecho
  de ese dibujo solo tiene edad mayor que uno en las filas cero y tres
  desde abajo, donde es dos. La primera columna del dibujo siguiente
  protege ambas filas, como lo hace el final agregado. El borde superior
  tiene solo marcas. Se gastan $10q$ doses y $9q+2$ unos y cabe
  todo en el ancho $u$. Haga $a-1-10q$ columnas de tres con $j$
  finales. Tras los cuadrados quedarán $b+q-3-j$ unos, cantidad
  no negativa pues $b\ge-\tau$.

En estas dos ramas quedan a lo sumo $L_0+K+1+10^{28}$ unos. Las
piezas no pueden alterar las anteriores, cuyos bordes superiores
tienen edades a lo sumo uno.

## 6. Completar las dos primeras edades

Por encima de las filas separadas en el §5 separamos bloques de
seis columnas y doce filas. En cada grupo de doce filas se toma
la longitud común a todas y se redondea hacia abajo a múltiplo
de seis. Se marcan las celdas sobrantes, incluidas las filas
incompletas arriba. La pérdida de área además de las primeras
$10^{16}$ filas es a lo sumo $11K+5W$, pues por columna sobran
a lo sumo once celdas antes de redondear el ancho.

En cada bloque caben 18 cuadrados ordinarios sin necesidad de
protección exterior. Use $\lceil V/18\rceil$ bloques para los $V$
cuadrados y marque el resto del último. El área disponible después
es al menos
$$
             Z-10^{16}K-11K-5W-72\ge0.99Z
$$
por $Z\ge WK/600$ y $W\ge K\ge10^{40}$. Por la regla de unos de
§3, al dividir los bloques restantes en seis piezas de tres por
cuatro cada uno, se puede realizar cualquier cantidad de unos
entre cero y siete doceavos del área disponible. Como
$$
              L_0+2K\le0.51 Z
$$
por (5), hay lugar para todos los unos que faltaban. Estas piezas
no piden protección y no alteran las de la parte inferior. Así se
cumplen las cuatro frecuencias requeridas y termina la prueba.
$\square$

## 7. Controles auxiliares

En la primera lectura la instancia revisora advirtió que el dibujo
de BA en el §5 necesita proteger también la fila tres, no solo
la inferior. Se añadió allí otro uno a la última columna y se
corrigieron las dos cuentas. El
[control](control_ajustes_con_muchas_incidencias.py) contrasta los
dos finales para cien longitudes de la fila. El anterior falla
en las cien y el corregido da las edades y cuentas pedidas.
También se ensayan los finales de las columnas de tres y cuatro,
81 uniones con los ajustes de CC, 561 296 objetivos para los unos,
1280 extremos de las estimaciones del §2 y 2400 perfiles numéricos
de la zona de trabajo. Estos perfiles no requieren una geometría.
La prueba es independiente de los ensayos.

El [registro](ajustes_con_muchas_incidencias.log) se reproduce
en la carpeta de la nota con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_ajustes_con_muchas_incidencias.py | diff - ajustes_con_muchas_incidencias.log
~~~
