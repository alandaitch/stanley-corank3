# Doce unitarios y tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos con $u=12$ clases de tamaño uno, $b\ge3$ de tamaño dos y sin
otros pesos. Suponga que los unitarios no son colineales y cada recta
deja al menos seis puntos de la simplificación fuera. Ponga $r=u+2b-3$.
Si el vector $h$ del complejo de independencia del dual satisface
$h_{r-3}\ge h_{r-4}$ y $h_{r-3}>h_{r-2}$, entonces es una O-sucesión
pura.

**Corolario candidato.** El mismo resultado vale para $u\ge12$ por
[Tres caídas desde trece unitarios](TRECE_UNITARIOS_Y_TRES_CAIDAS.md),
abreviado TU.

Usamos las letras y las referencias de TU, §§1–2. En particular
$W=u+2b-5$ es impar y al menos trece, $B$ es el mayor corte,
$K=W-B\ge6$, $D=W+K$,
$F=\sum i_L-u$ sobre las rectas de la simplificación.
Ponemos $Q(n)=n(n-1)/2$.

## 2. Si $F<D$

### Dos rectas con muchos unitarios

Demostraremos que hay una recta de corte máximo con once unitarios.
Sea $i$ el máximo número de unitarios por recta.

Supongamos primero $i\le8$. Por (1) de TU y $F<D$,
$$
                    \sum i_L c_L>4W+4B.
$$
Por tanto $\sum(i_L-4)_+>4$, pues los cortes suman a lo sumo $W$
y cada uno es a lo sumo $B$. Hay a lo sumo tres rectas con al menos
cinco unitarios, pues cuatro de ellas cubrirían al menos
$20-Q(4)=14$ unitarios. Si hubiese tres, la suma de sus cantidades
de unitarios no pasaría de $12+Q(3)=15$ y no darían exceso suficiente.
Tampoco basta una.

Quedan dos rectas con cantidades de unitarios $i,j$ entre cinco y ocho.
Se tiene $i+j\le13$ y $(i-4)+(j-4)>4$, luego $i+j=13$. Se cortan en
un unitario y los doce están en su unión. Sean $b_1,b_2$ sus cortes.
Cada otra recta contiene a lo sumo dos unitarios. Entonces
$$
 4W+4B<\sum i_L c_L
       \le2W+(i-2)b_1+(j-2)b_2
       \le2W+3(b_1+b_2)+3B .
$$
Esto exige $5B>2W$ y $3(b_1+b_2)>2W+B$. Cada uno de los $j-1$
unitarios exclusivos de la segunda recta ve los puntos de la primera
en rectas distintas, dando un aporte a $F$ al menos
$(b_1+i+3)/2$. Lo mismo vale intercambiando las rectas. Resulta
$$
                F\ge2(b_1+b_2)>(4W+2B)/3>2W-B=D ,
$$
imposible.

Si $i\ge9$ y quedan $v\ge2$ unitarios exteriores, escriba $l$ para
los dobles de esa recta y $K_A$ para su masa exterior. Como en TU,
§2, se tiene
$$
 F-W-K_A\ge(i-9)K_A/4+(v-1)i+(v-2)l-v+5>0 .
$$
Esto también excluye el caso porque $K_A\ge K$. Así $i=11$ y $v=1$.
Del mismo conteo se sigue $l>K_A/2+4$. La masa de la recta supera
$K_A+2$, que acota la masa de cualquier otra. Por tanto $K=K_A$.

### Ajuste de las piezas de TU

Se tiene $K\ge11$ impar, $z=(K-1)/2$, $d=z+1$ y $B=6+2l$.
Como en (3) de TU, se cumple
$$
 \begin{gathered}
  k\le Q(d),\qquad M\ge l-d+1,\qquad
  F\ge 10+l+g,\quad g=\max(11d-Q(d),\lceil10K/4\rceil),\\
  l\ge l_0=\max\big(\lfloor K/2\rfloor+5,\ 11d-Q(d)-2K+5\big).
 \end{gathered}
$$
Aquí $4F\ge2W+8K+28$. Como $W$ es impar y $B$ par, en el primer
orden de [Franjas para tres caídas](FRANJAS_PARA_TRES_CAIDAS.md),
FT, §4, la pérdida de cuadrados cumple $L\le W-1+\lfloor K/2\rfloor$.
Por tanto
$$
        8(C-q)=2L+k-F-3M\le k+3K+3d-4-g .
$$

Use estas cantidades en la construcción de TU, §2.
$$
\begin{aligned}
 p&=\max\big(1,\lceil(k-2)/9\rceil,\lceil(k+3K+3d-4-g)/24\rceil\big),\\
 f_m&=\max(9,k+10-K),\\
 J_0&=\left\lceil
 (8p-\lfloor k/3\rfloor-f_m+(k\bmod3)+K+1)_+/8\right\rceil .
\end{aligned}
$$
En efecto se admite $k\le9p+2$. Se distribuyen primero
$\lfloor k/3\rfloor$ grupos de tres entre las $p$ piezas de ocho por
ocho con a lo sumo tres grupos por pieza. Se añade el resto en una
pieza. Por la tabla de TC, §3, siguen valiendo
$F_0=k\bmod3$ y $M_0=-8p+\lfloor k/3\rfloor$. Se tiene
$3p\ge C-q$, $F-M\ge f_m$ por TC, §1, y $2a\le K+1$ porque $K$ es
impar. Se conservan $F-F_0\ge2a+8$ y
$4(F-F_0)\ge2L+6a+24$. Por la misma construcción bastan
$$
             19p+25J_0\le\max(2k,k+l_0z-K)                          \tag{1}
$$
y espacio en el rectángulo de ancho $K$ y alto $B_0=6+2l_0$ para
$p$ piezas de ocho por ocho y $J_0$ de ocho por catorce.

Para $11\le K<400$ se verifican los dos requisitos recorriendo los
impares y $1\le k\le Q(d)$. Se prueba primero la condición suficiente
de espacio de TU,
$$
         8p+14J_0\le n(B_0-13),\qquad n=\lfloor K/8\rfloor .
$$
Cuando no basta, se calcula el máximo número de piezas de ocho por
ocho que caben, distribuyendo las de ocho por catorce entre las $n$
franjas verticales. Tras cero franjas solo son posibles cero piezas
de ambos tipos. Si en una nueva franja ponemos $j$ piezas altas con
$14j\le B_0$, se agregan $\lfloor(B_0-14j)/8\rfloor$ plazas para
las cuadradas. Para cada cantidad acumulada de altas hasta $J_0$ se
conserva el máximo, que debe alcanzar $p$ al finalizar con $J_0$.

Para $K\ge400$, de $g\ge5K/2$ y $k\le(K^2-1)/8$ se obtienen
$$
 p\le\max(k/9,k/24+K/12)+1\le K^2/72+1,\qquad J_0\le K/4+2 .
$$
La última cota sale como en TU usando
$8p-\lfloor k/3\rfloor\le\max(5k/9,2K/3)+9$ y los dos términos de
$f_m$. Para (1) se usa $p\le k/9+K/12+1$.
Por $l_0\ge K/2+4$ bastan
$$
\begin{aligned}
 19p+25J_0-k&\le5K^2/36+47K/6+69\le K^2/4+3K/4-2,\\
 8p+14J_0&\le K^2/9+7K/2+36\le (K-7)(K+1)/8 .
\end{aligned}
$$
Las dos diferencias cuadráticas finales tienen coeficiente principal
positivo y valor y derivada positivos en 400. Se completó $F<D$.

## 3. Piezas de ancho ocho para $F\ge D$

Partimos de los ensayos de TU, §3. Antes de la alternativa final de
pilas de seis columnas, si $k\le400$ y $r_0\le\lceil k/4\rceil$,
se ensayan pilas de ocho columnas. Usamos el siguiente catálogo. En
cada fila se indica la altura $n$ y los valores de $k$ disponibles
en sendas piezas de ocho por $n$.

| $n$ | Valores de $k$ |
|---:|---|
| 10 | 13 |
| 12 | 14, 15, 16 |
| 14 | 18, 19, 20 |
| 16 | 21, 22 |
| 18 | 23, 24, 25, 26 |
| 20 | 27, 28, 29 |

Los certificados se incluyen en el arreglo llamado *wide* del
[control](control_doce_unitarios_y_tres_caidas.cpp). Cada palabra da
las filas desde arriba, cada fila de derecha a izquierda. Se obtuvieron
adaptando una búsqueda por columnas desarrollada por otra instancia de
Codex para [Muchos unitarios con triples](MUCHOS_UNITARIOS_CON_TRIPLES.md).
Se verifican directamente, sin usar esa búsqueda. Cada celda positiva
es uno más el mínimo de las dos sucesoras presentes, ignorando las
ausentes. En los bordes superior y derecho las edades son a lo sumo
uno. El recuento comprueba
$$
           F=0,\qquad M\le0,\qquad C\le2k,\qquad C-2n\ge k/4 .
$$
Así, por [Piezas de seis columnas](PIEZAS_DE_SEIS_COLUMNAS.md),
§2, alcanza realizar exactamente los $k$ treses en franjas de ocho
columnas de alturas $a_8,a_{16},\ldots$ disponibles. Se ordenan las
pilas por altura usada, se extiende el ideal con cuadrados ordinarios
y se completa por colores.

Se comienza con el conjunto de sumas alcanzables $\{0\}$. Al pasar
a cada franja, para cada suma hasta $k$ se guarda la altura mínima
usada en esta nueva franja. Se inicia en cero para las sumas anteriores,
infinito en las demás. En orden creciente de sumas se ensaya añadir
una pieza del catálogo, minimizando para la nueva suma. Se conservan
al final las sumas para las que se respeta la altura disponible.

## 4. Barrido para $F\ge D$

Se repiten los cuatro niveles de TU, §§4–5, con el ensayo adicional
del §3 y $u=u_0=12$. Solo se recorren $6\le K<104$ y
$\max(K,13)\le W<21K$ con $W$ impar. Se aplican las mismas reducciones
de TU, §3, para el resto. El uso de seis filas en la primera franja de
FT, §3, cuando $K\le8$, sigue válido salvo posiblemente $W=13$,
$K=8$. En ese caso se cuenta con el rectángulo de ocho por cinco. Si
la primera franja no alcanza seis filas, ambas franjas admiten dos
treses cada una. El único caso de solo franjas en que la última toma
uno tras usar la primera es $k=3$. Se resuelve por la pieza de seis por
cuatro con $k=3,C=6,M=S=0$ de TC, §3, y se completa igual que antes.
Si el límite de capacidad procede del área se usan las alturas reales,
como en FT.

Se introducen dos cambios en el último nivel.

### Filtro de parejas para cada partición

Sean $A',G',i,a,t,R$ los del nivel dos de TU. Sea $n$ el número de
partes del corte restante $e$, sin contar $B,t$. Quedan $R-n$ rectas de
masa exactamente cinco entre las rectas distintas de las dos
etiquetadas. Cada una, con $I$ unitarios y $J$ dobles, aporta al menos
diez a $Q(I)+5IJ$. Se exige entonces
$$
                P=A'+5G'-10(R-n)\ge0 .
$$
Para toda recta restante de corte positivo $c_L\le t$ se tiene
$$
      2\big(Q(I)+5IJ\big)\ge I(I-1+2J)=I(c_L+4).
$$
Por tanto la suma de $I c_L$ sobre las restantes está acotada por
$2tP/(t+4)$. Por (1) de TU usamos
$$
       f_2=\left\lceil\frac{uW-iB-at-\lfloor2tP/(t+4)\rfloor}{4}\right\rceil
$$
como cota inferior de $F$. Con el área exacta $H$ se exige
$8c'+3m+f_2-k\le2H$, además del filtro de TU. Esta mejora se usa solo
para excluir particiones.

### Un quinto orden de las posiciones libres

Si fallan los cuatro órdenes de TU se conserva el corte $B$ al final.
Los demás cortes se colocan de mayor a menor. Antes de colocar cada
uno, si se han ocupado exactamente 5, 7, 11 o 15 posiciones y aún
quedan libres por asignar, se pone una libre. Tras el último de esos
cortes se ponen todas las libres restantes justo antes de $B$. En esta
prueba se vuelven a usar las alturas y pérdida exactas. El propósito
es mejorar la altura en extremos de franjas de cuatro, seis u ocho
columnas.

## 5. Resultado

El [control C++17](control_doce_unitarios_y_tres_caidas.cpp) requiere
las aserciones activas. El [registro](doce_unitarios_y_tres_caidas.log)
se reproduce desde la carpeta de la nota con

~~~sh
c++ -O3 -std=c++17 control_doce_unitarios_y_tres_caidas.cpp -o control_doce_unitarios_y_tres_caidas
./control_doce_unitarios_y_tres_caidas | diff - doce_unitarios_y_tres_caidas.log
~~~

En el §2 se verificaron 1 333 280 pares, de los cuales 394 necesitaron
la distribución por franjas. En el §4 hubo 68 844 099 ternas del nivel
cero, 52 094 casos del nivel uno y 2 256 825 del nivel dos. En estos dos
últimos niveles se cerraron por los órdenes adicionales 16 187 y
108 869 casos respectivamente. Se llegó al último nivel en 1 936 casos
y se comprobaron las 186 737 particiones que pasaron los filtros.
Las nuevas piezas de ancho ocho terminaron 320 442 ensayos.
No quedó ningún caso pendiente. Esto prueba el resultado candidato.
$\square$
