# Tres caídas desde trece unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos con $13\le u\le15$ clases de tamaño uno, $b\ge3$ de tamaño dos y
sin otros pesos. Suponga que los unitarios no son colineales y que cada
recta deja al menos seis puntos de la simplificación fuera. Ponga
$r=u+2b-3$ y sea $h$ el vector del complejo de independencia de $N^*$.
Si $h_{r-3}\ge h_{r-4}$ y $h_{r-3}>h_{r-2}$, entonces $h$ es una
O-sucesión pura.

**Corolario candidato.** Por [Piezas de seis columnas](PIEZAS_DE_SEIS_COLUMNAS.md),
abreviado PS, se puede sustituir $13\le u\le15$ por $u\ge13$.

Seguimos PS y sus referencias
[Franjas para tres caídas](FRANJAS_PARA_TRES_CAIDAS.md), FT, y
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
TC. Usamos toda la notación de FT, §1. En particular, con $w_L$ la masa
de cada recta, $c_L=(w_L-5)_+$ su corte e $i_L$ su número de unitarios,
$$
 \begin{gathered}
  W=u+2b-5\ge14,\quad B=\max c_L,\quad K=W-B\ge6,\quad D=W+K,\\
  \delta=W-\sum c_L\ge0,\quad H=h_{r-3},\quad k=H-h_{r-2}>0,\\
  C=h_{r-2}-h_{r-1},\quad F=\sum i_L-u,\qquad
  C=k+m_{\ge4}-1,\quad 4F\ge uW-\sum i_L c_L .
 \end{gathered}                                                     \tag{1}
$$
Las últimas dos relaciones salen de (1) y §6 de TC.

Si $B>0$, fijamos una recta de corte $B$ y ponemos $i,l$ para sus
unitarios y dobles, $v,z$ para los exteriores y $d=v+z$. Una cota útil es
$$
                    C\ge k+lz-K+\delta.                            \tag{2}
$$
En efecto, contamos las $lz$ parejas de dobles de ambos lados. Si se
agrupan $j\ge1$ dobles exteriores en una recta con un doble interior,
se pierde $j-1$ frente al conteo por parejas. El corte de esa recta es al
menos $(2j-3)_+\ge j-1$. Las pérdidas se pagan con los cortes restantes
de suma $K-\delta$. Las rectas contadas tienen masa al menos cuatro,
al igual que la recta fijada. Se aplica (1).

## 2. Si $F<D$

### Identificar la recta de corte máximo

Si $B\le W/2$, tome las tres mayores cantidades de unitarios por
recta $a_1\ge a_2\ge a_3$. Hay tres rectas por la independencia de
tres unitarios. Por intersección de dos o tres rectas,
$$
       a_1+a_2\le u+1,\qquad
       a_3\le\lfloor(u+3)/3\rfloor\le u-8 .
$$
Se tiene entonces
$$
 \sum i_L c_L\le (a_1+a_2)B+a_3(W-2B)
 \le (u-8)W+(17-u)B\le(u-8)W+4B .
$$
Para la primera desigualdad se acotan por $a_3$ todas las cantidades
salvo las dos primeras y se pagan los excesos a lo sumo $B$ veces.
Por (1) se seguiría $F\ge D$. Luego $B>W/2$.

Ahora $v\ge1$. Cualquier otra recta contiene a lo sumo $v+1$
unitarios, así que $4F\ge v B+(i-1)K$. Si $v\ge4$ esto da
$4F\ge4B+8K$ porque $B\ge K$ y $u\ge13$. Si $2\le v\le3$, entonces
$i\ge10$ y vale por TC, (8),
$$
 F-D\ge (i-9)K/4+(v-1)i+(v-2)l-v+5>0.
$$
Solo resta $v=1$. Así $i\ge12$, $K$ es impar,
$z=(K-1)/2$, $d=z+1\ge6$ y $K\ge11$.

### Recuento y construcción

Por (8) de TC y $F<D$,
$$
 \begin{aligned}
 k&\le Q(d),\qquad M\ge l-d+1,\\
 F&\ge i+l-1+\max(id-Q(d),(i-1)K/4),\\
 l&\ge l_0=\max\big(\lfloor3K/4\rfloor+5,\ 12d-Q(d)-2K+5\big).
 \end{aligned}                                                     \tag{3}
$$
En particular $4F\ge2W+9K+30$. En el orden de AS de FT, §4, se tiene
$L=H-4q\le W+(K+2)/2$ y hay $a$ cuadrados incompletos de cardinal
impar con $2a\le K+2$. Se sigue que
$$
 \begin{aligned}
   8(C-q)&=2L+k-F-3M\\
     &\le k+i+3K+3d-10-(i-1)K/4
       \le k+7K/4+7/2 .
 \end{aligned}
$$
La última cota decrece en $i$ antes de poner $i=12$.

Aplicamos la construcción de FT, §2, con
$$
 p=\max\big(\lceil k/9\rceil,\lceil (4k+7K+14)/96\rceil\big),\qquad
 f_m=\max(10,k+11-K).
$$
Las $p$ piezas de ocho por ocho que realizan los $k$ treses aportan
$F_0=k\bmod3$ y $M_0=-8p+\lfloor k/3\rfloor$. Se gana $3p$ frente a
los cuadrados ocupados y por tanto $q'-C'\ge0$ al descontarlas.
Como $F'=F-F_0\ge2a+8$ y $4F'\ge2L+6a+24$ por (3), se pueden usar
las $j$ piezas de ocho por catorce de FT para terminar por dominós,
si hay recursos para colocarlas. Se cumple $F-M\ge f_m$ por TC, §1,
pues la recta máxima tiene unitarios. Por tanto
$$
 j=\left\lceil(M'-F'+2a)_+/8\right\rceil\le
 J_0=\left\lceil
 \big(8p-\lfloor k/3\rfloor-f_m+2+2\lfloor(K+2)/2\rfloor\big)_+/8
 \right\rceil .
$$
Por (2), (3) y $B\ge7+2l_0$, las condiciones suficientes de espacio y
consumo de FT, §2, son aquí
$$
 \begin{aligned}
   19p+25J_0&\le\max(2k,k+l_0z-K),\\
    8p+14J_0&\le \lfloor K/8\rfloor (2l_0-6).
 \end{aligned}                                                     \tag{4}
$$

Para $K<104$ se verifican (4) en los 23 406 pares de $K$ impar desde
once y $1\le k\le Q(d)$. Para $K\ge104$ se tiene $k\le(K^2-1)/8$,
$$
 p\le K^2/72+1,\quad
 8p-\lfloor k/3\rfloor\le\max(5k/9,(7K+14)/12)+9,\quad
 J_0\le K/4+2.
$$
Para la última desigualdad se usa $f_m\ge k+11-K$ en el primer
término del máximo y $f_m\ge10$ en el segundo. Basta entonces
$$
 \begin{aligned}
 19K^2/72+25K/4+69&\le3K^2/8+5K/8-2,\\
 K^2/9+7K/2+36&\le(K-7)(3K/2+2)/8 ,
 \end{aligned}
$$
usando $l_0\ge3K/4+4$. Ambas diferencias de derecha menos izquierda
son cuadráticas de coeficiente principal positivo y tienen valor y
derivada positivos en 104. Esto termina la rama $F<D$.

## 3. Si $F\ge D$. Los ensayos

Podemos suponer $K<104$ por TC, §4, y $W<21K$ por FT, §4. Esta última
reducción usa $u<2K+16$, que vale aquí. Los criterios de FT, §3,
se aplican desde $W\ge14$ porque, si $K\le8$, se tiene $B\ge6$ y
la primera franja todavía alcanza seis filas.

En cada ensayo se usan los mismos pasos y redondeos de PS, §3, con
este cambio al final. Si $k\le400$ y $r_0\le\lceil k/4\rceil$, se
prueba una versión ampliada del criterio de las pilas de seis columnas
de PS, §2. A las ocho piezas de aquella tabla se añaden las siguientes,
en el mismo formato.

| Altura | $k$ | $C$ | $M$ | $F$ | Palabra |
|---:|---:|---:|---:|---:|---|
|4|3|7|−2|1|010101121212012323120123|
|8|8|15|−6|2|010101121212012323123012012123123012012123123230|

La comprobación local de edades da piezas protegidas. Se conservan
$M\le0$ y $C-6n/4\ge k/4$ en las diez piezas de alturas $n$, pero la
primera nueva cuesta una unidad más de $C$ que $2k$. Usamos la
recurrencia de PS minimizando ahora lexicográficamente las sumas
$(F_0,C_0)$, primero $F_0$. Para aceptar se exige
$$
                     F_0\le f-D+2,\qquad C_0\le c
$$
con las cotas inferiores $f,c$ suministradas al ensayo. Esto es
suficiente por la misma prueba de PS. El control codifica el par como
$1000F_0+C_0$ usando $C_0\le7k/3<1000$ y $F_0\le k$, y toma 900 000
como infinito. Solo se usan alturas pares. Se pueden reutilizar los
mínimos dentro de cada tablero de cotas de alturas, pues la recurrencia
es independiente de los objetivos de los demás parámetros.

## 4. Los primeros tres niveles

Se recorren $6\le K\le103$ y $\max(14,K)\le W<21K$.

**Nivel cero.** Se aplica PS, §4, paso 1, con $u_0=13$ en lugar de 16,
incluido el intervalo de $k$ definido en FT, §5. Por tanto $s=u_0-3-K$
para la cota inicial de $2S$. El argumento de FT, §5, para $f_*$
sigue valiendo con este $u_0$ pues solo usa, para $i>u_0-1$, que
$i\ge5$ y que queda algún unitario exterior. Se conserva el descarte
de PS para $B=0$.

**Nivel uno.** Si falta, se aplica PS, §4, paso 2, con
$13\le u\le15$, el mismo $u_0=13$ y la mejora de (2) tomando
$$
                  c=\max(2k,k+lz-Q(d),k+lz-K).
$$
Se incluye esta mejora en los filtros de área de FT, §5. Se prueban
los dos órdenes de FT.

**Nivel dos.** Si falta, se aplica PS, §4, paso 3, con los filtros de
la segunda recta y $\delta$. Conservamos sus letras. En particular
$t$ es el segundo corte, $a,h$ las cantidades de unitarios y dobles de
la segunda recta, $e=K-t-\delta$ la longitud restante y
$R=k+\delta-[t>0]$ el número de rectas de masa al menos cinco entre
las restantes. Para $t=0$ se usan $a=h=0$ y $\delta=K$. Las cantidades de
parejas de unitarios y de parejas mixtas restantes son
$$
            A'=Q(u)-Q(i)-Q(a),\qquad G'=ub-il-ah .
$$
A continuación se dan los únicos cambios al paso 3 de PS.

### Una mejora en el conteo de unitarios

Sea $E$ la suma de $i_L c_L$ entre las rectas restantes. Buscamos una
cota superior $\Lambda$ de $E$. Exigimos
$$
 \sigma=A'+5G'+10(e-R)\ge0,\qquad
                    e_1=\min(e,\lfloor\sigma/10\rfloor).
$$
Entonces $e_1$ acota la suma de los cortes restantes que contienen
algún unitario. En efecto una recta con $I\ge1$ unitarios y $J$ dobles
de masa al menos cinco cumple $Q(I)+5IJ\ge10$, separando
$J=0,1,\ge2$. Si no tiene unitarios y su masa es al menos cinco, su
corte es por lo menos uno. Así $Q(I)+5IJ+10(c_L-[w_L\ge5])$ siempre es
no negativo y cubre $10c_L$ si $I\ge1$.

Cada recta restante contiene a lo sumo
$$
                 j=\min(u-i+1,u-a+1,u-i-a+3,t+5)
$$
unitarios por intersección y por masa. Se inicia $\Lambda=je_1$.
Para $t>0$ sea $P(0)=0$ y para $n>0$ se toma el mínimo de $jn$ y las
cuatro cantidades siguientes para todos los enteros
$1\le q\le\max(n+2,u)$.
$$
 \begin{aligned}
 &\left\lfloor\frac{2A'+nq(q+1)}{2q}\right\rfloor,
 &&\left\lfloor\frac{2Q(n)+uq(q+1)}{2q}\right\rfloor,\\
 &\left\lfloor\frac{2Q(n+1)+uq(q+1)}{2q}\right\rfloor-\max(i,a),
 &&\left\lfloor\frac{2Q(n+2)+uq(q+1)}{2q}\right\rfloor-i-a .
 \end{aligned}
$$
Se llama $P(n)$ a este mínimo. Acota las incidencias de unitarios
en cualesquiera $n$ rectas restantes, permitiendo rellenar con
conjuntos vacíos si hiciera falta. Para la primera cota se usa
$$
                  2qx\le 2Q(x)+q(q+1)
$$
por $(x-q)(x-q-1)\ge0$, sumada sobre las $n$ rectas para sus números
de unitarios. Para las otras tres cotas se suma en cambio sobre los
$u$ unitarios para sus números de incidencias. La suma de las parejas
en esos números no supera el número de parejas de rectas, pues una
pareja puede concurrir en un solo unitario. Se usan las $n$ rectas
solas, agregando la etiquetada con más unitarios, o agregando ambas.
En los dos últimos casos se descuentan las incidencias añadidas.

Para $t>0$ escribimos $e_1=nt+z_1$, $0\le z_1<t$, y reducimos
$\Lambda$ al mínimo con
$$
                        (t-z_1)P(n)+z_1P(n+1).
$$
En efecto, ordenando las rectas restantes por número de unitarios
decreciente, para maximizar $E$ con ese presupuesto basta dar
longitud $t$ a las primeras $n$ y $z_1$ a la siguiente. Se pueden
completar con conjuntos vacíos. Esto justifica la mejora.

Con $f',c'$ de PS, §4, paso 3, se toman como nuevos valores los
máximos respectivos con
$$
        \left\lceil(uW-iB-at-\Lambda)/4\right\rceil,\qquad
                         k+lz-K+\delta
$$
por (1) y (2). Se usan en el filtro de área del final de ese paso
y en los ensayos.

### Tres órdenes

Se prueban ambos órdenes de PS, §3. Para el primero, si $W$ es impar
se toma además el mínimo de la cota de pérdida con
$$
 W-\beta+\max(1,\lfloor k/2\rfloor-2\delta),\qquad
                   \beta=\begin{cases}B&B\text{ impar},\\1&B\text{ par}.\end{cases}
$$
En efecto, con las letras de [Ajustes de sombras](AJUSTES_DE_SOMBRAS.md),
§2, escriba $o$ para el número de cortes impares y $e_0=(o+\delta-1)/2$.
Se tiene $o\le k+1+\delta$ por TC, (1). Si $\delta\le e_0$, usamos
$L=U+2V+e_0-3\delta$, con $U+2V\le W-\beta$ por la elección de los
menores impares. Si $\delta>e_0$, entonces $V=e_0$ y
$L=U+\delta-e_0$. Esto no pasa de $W-\beta+1$ porque $U$ solo cuenta
longitudes pares y, para $B$ impar, queda fuera de $U+\delta$ al
menos ese corte.

Se prueba un tercer orden con la recta de corte $t$ a la izquierda
si $t>0$, conservando $B$ a la derecha. Se usa $L\le D$ y las alturas
del primer orden de PS, salvo que para $1\le x\le t$ se toma $W-t$.
Para $t=0$ se deja el tablero sin cambios.

## 5. El último nivel

Solo llegan casos con $t>0$. Se recorren las particiones de $e$ en a lo
sumo $R$ partes positivas, todas a lo sumo $t$. Esas partes representan
todos los cortes positivos restantes. Se recalcula
$$
             H=T(W)-T(B)-T(t)-\sum_{\rm partes} T(x)
$$
y se exige $8c'+3m+f'-k\le2H$ con los valores ya mejorados. El filtro
puede aplicarse a una partición parcial descontando al menos la longitud
pendiente en lugar de su área.

A las partes se les añade $t$. El corte $B$ continúa a la derecha.
Se prueban las siguientes disposiciones para las primeras $K$ posiciones.

1. Libres y luego cortes de menor a mayor.
2. Libres y luego cortes de mayor a menor.
3. Libres, cortes pares de mayor a menor y cortes impares de mayor a menor.
4. Cortes de mayor a menor y luego libres.

En cada una se usan $H$, las alturas reales y la pérdida real
$L=H-4\sum_{2\mid x}\lfloor h_x/2\rfloor$, con la notación de alturas
de columna de FT, §3. Para una columna libre se tiene $h_x=W-x+1$
y dentro de un corte que termina en $y$ se tiene $h_x=W-y$. Se hacen
los ensayos del §3 con los demás parámetros del nivel dos.

## 6. Resultado y reproducción

Se usa el [control C++17](control_trece_unitarios_y_tres_caidas.cpp)
con aserciones activas. Se reproduce el
[registro](trece_unitarios_y_tres_caidas.log) desde la carpeta de la nota.

~~~sh
c++ -O3 -std=c++17 control_trece_unitarios_y_tres_caidas.cpp -o control_trece_unitarios_y_tres_caidas
./control_trece_unitarios_y_tres_caidas | diff - trece_unitarios_y_tres_caidas.log
~~~

Además de (4) se verificó el barrido de $F\ge D$. Hubo 137 687 855
ternas $K,W,k$ en el nivel cero, 369 714 casos en el nivel uno y
48 726 409 en el dos. De los dos últimos niveles se resolvieron
respectivamente 34 065 y 87 493 casos por los órdenes adicionales.
Llegaron 314 casos al último nivel, con 4 304 particiones tras los
filtros. No quedó ninguna pendiente. Esto completa la prueba candidata.
$\square$
