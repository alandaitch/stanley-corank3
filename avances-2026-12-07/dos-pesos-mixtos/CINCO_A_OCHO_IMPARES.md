# Cinco a ocho impares, con triples en cualquier posición

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos maneras de contar un triple

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos, con tamaños de clase en $\{1,2,3\}$. Si de cinco a ocho clases
tienen tamaño impar y $h_{r-2}\ge h_{r-3}$, entonces el vector $h$ del
complejo de independencia del dual, de rango $r$, es una O-sucesión pura.

Sea $u$ la cantidad de clases de peso impar y $d$ la de peso al menos
dos. Una clase de peso tres se cuenta en ambos lugares. Los puntos son
las clases de la simplificación. Para una recta $L$ sean $i_L,j_L$ los
recuentos respectivos y $w_L=i_L+2j_L$ la masa. El número de triples es
$p$ y el de triples en $L$ es $p_L$. No se separa un triple en dos puntos.
Las parejas de puntos impares se cuentan de la manera habitual.
Sin embargo, para las incidencias de los dos conjuntos hay una corrección
cuando los dos puntos son el mismo.

Usamos [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), §2. Con $f_x$
rectas por $x$, denotamos por $F,F_3$ las sumas de $f_x-1$ en los unitarios
y los triples, respectivamente. Escribimos
$$
 W=u+2d-4=r-1,\quad c_L=(w_L-4)_+,\quad l=W-\sum c_L\ge0.
$$
Sea $o$ la cantidad de cortes impares, $O$ su suma y $m_3$ la cantidad de
rectas de masa tres. Con $H=h_{r-2}$, $D=H-h_{r-1}$, $J=h_{r-1}-h_r$,
$g=J-2D$ y $A=F-g$ se tiene
$$
 g=l+m_3-F_3,\quad F=3h_r-h_{r-1},\quad
 H=\binom{W+1}2-\sum\binom{c_L+1}2,\quad 8D=2H-A-4g .
$$

**Lema de incidencias.** Para pesos hasta tres se tiene
$$
 \sum i_Lj_L=ud+F_3,\qquad
 F=u(d-1)-\sum i_L(j_L-1),\qquad
 A=o-l+2R-u,\quad R=\sum\lfloor i_L/2\rfloor .                       \tag{1}
$$
En la primera igualdad cada pareja de puntos distintos se cuenta una
vez y cada coincidencia en un triple $x$ se cuenta $f_x$ veces. Para la
segunda, $\sum i_L=u+F+F_3$. Para la última use que las rectas de masa
impar son las de corte impar y las de masa tres. Esto demuestra (1).

## 2. Reducciones y una cota para $g$

Suponemos que hay triples por [Perfiles de cinco a ocho unitarios](PERFILES_DE_CINCO_A_OCHO.md),
abreviado PU. Usamos las siguientes reducciones.

- Por [Caída final](CAIDA_FINAL.md) suponemos $D>0$.
- Por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
  y el [Corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md)
  hay al menos seis puntos exteriores a cada recta y $u+d-p\ge11$.
- Por [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md) los
  impares, los de peso al menos dos y los de peso a lo sumo dos tienen
  rango tres por separado. En particular $d\ge12-u$, $i_L\le u-1$ y
  $j_L\le d-1$. Se tiene $B=\max c_L\ge1$ por una pareja de un triple
  y otro punto de peso al menos dos.
- Hay por lo menos un unitario, así que $F\ge1$. En efecto, de otro modo
  los triples tendrían rango tres, $p=u$, y en
  [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md), §2,
  la desigualdad (2) daría $2(p-2)\le p-2$ al usar $\tau\ge p-2$.

**Cota para muchos puntos de peso al menos dos.** Para $5\le u\le8$ y
$d\ge22$ se cumple $g\ge l$.

Ponga $v=d-2$ y suprima el subíndice $L$ en sumas. Para $c>0$ vale
$i(j-1)-c=(i-2)(j-2)$ y si $c=0$ vale $i(j-1)\le0$. Con
$\mathcal S=\{L:i,j\ge3\}$ la segunda de (1) da
$$
           F\ge(u-2)v+l-\sum_{\mathcal S}(i-2)(j-2).
$$
Por la cuenta de parejas de impares
$$
 2R-u=u(u-2)-\sum_{i\ge3}\left(i(i-1)-2\lfloor i/2\rfloor\right).
$$
Asimismo $o\le W-l-\sum_{\mathcal S}(2(j-2)+2\lfloor i/2\rfloor)$.
Sustituya en $g-l=F-o-(2R-u)$ para obtener
$$
  g-l\ge (u-4)v-u(u-1)+
     \sum_{\mathcal S}\big(i(i-1)-(i-4)(j-2)\big).                    \tag{2}
$$
El primer tramo alcanza cero para $v\ge20$ y $5\le u\le8$. Si hay
algún $i\ge5$ en la suma, sea $a$ el máximo de ellos. Allí
$\sum_{\mathcal S}(j-2)\le(W-a)/2$. El lado derecho de (2) es al menos
$$
                (u-a)\big(v-u-a+1-(a-4)/2\big)\ge0.
$$
Esto prueba la cota.

## 3. Transferencia cuando $g\ge l$

Para $d\le31$ probaremos que los datos satisfacen las condiciones de PU
con los parámetros $u,d$ de esta nota. El mínimo de seis exteriores da
$W-c\ge\max(6,12-u+i)$ para $c>0$. En efecto en el exterior se cuentan
$u-i$ impares y $d-j$ puntos de peso al menos dos, cuya suma es al menos
seis. La lista de incidencias $i\ge2$ de PU, §2, es literalmente la de
los puntos impares y (1) da su ecuación (3).

En PU, (4), el extremo superior sigue valiendo. Una recta de masa tres
usa una pareja de un unitario y un doble o una terna de impares y $F_3$
se resta. En el extremo inferior, además de $g\ge l$, se requiere
$$
          g\ge l+ud-(O+3o)/2+\binom u2-3R-M ,                       \tag{3}
$$
con la misma puntuación máxima $M$ de PU. En efecto la cuenta por rectas
de PU ahora parte de $\sum ij=ud+F_3$ y resta $m_3=g-l+F_3$.
Las dos correcciones se cancelan. Todo el argumento para las asignaciones
usa únicamente $c,i,j$ con $c=(i+2j-4)_+$. La desigualdad (3) no necesita
$g\ge l$. Se verifica así la pertenencia a los perfiles ya certificados
en PU cuando $g\ge l$, incluyendo los casos de tabla. No hace falta
realizar los perfiles por otra matroide.

### Transferencia para $d\ge32$

Seguimos [Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md), abreviado AS,
y [Cinco unitarios](CINCO_UNITARIOS_DOS_CAIDAS.md), abreviado CU.
Con $g\ge l$ las cotas de $g$ que se usan en la colocación siguen valiendo
por (1) y por el rango de los impares. Precisamos las demás incidencias.

Para una recta con $a$ impares y $b$ puntos de peso al menos dos,
ponga $v=u-a$, $z=d-b$. La cota básica AS, (9), parte de
$$
                F=v(b-1)+uz-\sum_{L\ne A_0}i_L(j_L-1)
$$
para $A_0$ la recta elegida. Es la segunda identidad de (1).
Los demás descuentos de AS, §4 y CU, §3, dependen de $c,i,j$, la cantidad
de parejas de impares o los seis exteriores. En particular en otra
recta $i\le\min(a,v+1)$ si se maximiza $a$. Para $u=6,7,8$ se prueban
así AS, (8) y (10). En el §5 de AS, si $T=W-B\le7$, fuera de la recta
de masa máxima no hay triples, pues los seis exteriores tendrían masa
al menos ocho. Quedan al menos cinco unitarios fuera y al menos $d-1$
puntos de peso al menos dos dentro. Se obtiene $F\ge5(d-2)$ como allí.
Para $T\ge8$ solo se usan los márgenes calculados y el tablero.

Con $u=5$ y a lo sumo tres impares en cada recta, se aplican CU, §§2, 3 y 5.
El número de ternas y los índices de allí son de la restricción a los
impares. Con cuatro impares en $A_0$ se tiene $z\ge5$. Hasta CU, (7),
las cuentas siguen valiendo, incluida la paridad que suma $j-2$ sobre
rectas con $i=1$, $j\ge2$. En la última excepción reemplazamos el
argumento que exige que los dobles sean distintos de los unitarios.
Ya se tiene
$$
             l=0,\quad o=2z+1\ge11,\quad F-F_0=-2 ,
$$
y los cortes fuera de $A_0$ miden uno cuando son positivos. La cuenta
de CU, (8), usa solo $2R-u=7$ y da $D=q+4$. Aquí $q$ cuenta los cuadrados
completos de la retícula de dos por dos de origen par, $L=H-4q$,
$\sigma=|o-l-(W\bmod2)|$, $F_0=(2L+3\sigma)/4$, en el orden de AS, §2.

Ponga primero el corte par de $A_0$ si es positivo. Use el triángulo
$i,j\ge0$, $i+j<10$ en coordenadas locales trasladadas por
$(2(d-z),o-11)$. Son diez cuadrados completos y cinco parciales de tres
celdas. En lugar del triángulo de CU, §4, use estas 18 marcas
$$
\begin{gathered}
(0,1),(0,9),(1,4),(1,6),(1,8),(2,2),(2,7),(3,0),(3,4),\\
(3,6),(4,2),(4,5),(5,4),(6,1),(6,3),(7,2),(8,1),(9,0).
\end{gathered}
$$
La primera sombra local tiene 41 celdas y la segunda 55. En efecto se
toman en cada columna los niveles marcados, esos niveles menos uno si
son positivos y los de la columna siguiente. Se repite para la segunda.
Quedan 14 ausencias, cuatro más que las ordinarias, y el coste en $F$
es $3\cdot18-41=13$ en lugar de 15. Las once posiciones consecutivas
con corte uno impiden toda sucesora externa, como en CU, §4.
Se obtiene el ajuste exacto y se termina la transferencia.

## 4. El tramo que requiere nuevos perfiles

Queda $12-u\le d\le21$ y $g<l$. El [programa](control_cinco_a_ocho_impares.cpp)
usa las listas y las asignaciones de PU, §2, con las cotas (1) y (3)
en lugar de exigir $g\ge l$. Se recorren los cortes no vacíos en orden
no creciente, con suma hasta $W$, $c\le W-6$ y $c\le W-(12-u+(c\bmod2))$.
Para cada lista de $i\ge2$ se cumple $\sum\binom i2=\binom u2$, $i\le u-1$,
$i+i'\le u+1$ en dos entradas y hay al menos $u$ entradas por rango de
la matriz de incidencias. Para cada $R$ se usa la puntuación máxima de PU
con las mismas reglas de omisión y asignación. Se recorren los $g$ desde
(3) hasta $l-1$, exigiendo $D$ entero positivo y $F=A+g\ge1$.

Aplicamos [Tableros de dos triples o de uno](TABLEROS_DE_DOS_TRIPLES.md),
abreviado TD. Los criterios de colocación de su §3 solo necesitan el
tablero y los datos numéricos. En este caso $D+g$ puede ser negativo.
Se procede como sigue.

- Para $g\ge0$, $D\le q$, basta $A\ge\sigma$ o $F\ge W+T-2$.
- Para cualquier $g$ se prueba el criterio 3 de TD, §3, con $y=-g$.
- Para $g<0$ y $D+g\ge1$ se prueban ambas clases de franjas de TD, §3,
  con $D+g$ en el papel de $R$ de esa nota.
- Se ensayan también las piezas triangulares que se describen a continuación.

Se intenta después la interpolación de TD, §2, con sus dos series de
órdenes y marcas. Se permiten desde el principio los grupos reducidos
de TD, incluso en la primera serie. Las reglas que seleccionan conjuntos
iniciales de marcas son solo un modo de producir certificados de (3) de TD.

### Piezas sobre una corrida de unos

Se aplican cuando $W$ es impar y $o>l+1$. Escriba $k$ para el número de
cortes de longitud uno y $N=2k-o-l$. Si $N>0$, se pueden poner $N$
unos consecutivos al inicio de la lista impar como en CU, §5. Se dejan
al final $l$ parejas de libre y uno, y $o-k$ parejas de uno y corte impar
mayor. La longitud $N$ es impar. Se conserva el valor de $q$ de AS y
hay $C=(o-l-1)/2$ cuadrados parciales de tres celdas.

Un triángulo de lado $2m$ en esa corrida usa $2m+1$ unos y deja que
el siguiente use su último uno. Se ubica como en CU, §5, comenzando
en abscisa par y desplazando la abscisa en $2m$ al pasar al siguiente.
Reemplaza $\binom m2$ cuadrados completos y $m$ parciales de tres.
Usamos la siguiente tabla de posibilidades, verificadas en el control.
En ella $b$ es el aumento de $D$ y $v-b$ el cambio de cantidad de marcas.

| $m$ | $v$ | $b$ |
|---|---|---|
| 4 | 1 | 3 |
| 5 | 2 | 4 |
| 5 | 3 | 5 |
| 5 | 4 | 6 |
| 6 | 1 | 4 |

Los pares de cada pieza están codificados por $100i+j$ en la función
«triangulos». Se exigen $\binom m2+2m+v-b$ marcas, $\binom m2+b$
ausencias en la primera sombra y ninguna en la segunda. Por la protección
del borde de cada triángulo, las piezas se pueden usar juntas con la
disposición ordinaria de AS. Los cuadrados exteriores de edad dos están
protegidos por sus propias sucesoras.

Para una elección de piezas se exige $2\sum m\le N-1$. Desarme
$z=q+\sum b-D$ cuadrados completos exteriores, exigiendo que estén
disponibles y $z\ge0$. Desarmar agrega la marca inferior izquierda.
Se pueden añadir todavía entre cero y $C-\sum m+2z$ marcas en los
parciales de tres sobrantes y en los cuadrados desarmados sin cambiar
$D$. A partir de la disposición ordinaria que da $D=q$ y $F=F_0$,
cada pieza altera $F$ en $3v-2b$ y cada desarme en dos. Por la identidad
$4(F-F_0)=3(A-\sigma)+8(q-D)$ de CU, (6), se necesitan exactamente
$(A-\sigma)/4-\sum v$ marcas adicionales. Se acepta solo si ese entero
está dentro del intervalo. El control no prosigue una rama de piezas cuando el incremento pendiente
de $D$ es mayor que nueve. No se necesita agotar las elecciones de piezas.

## 5. Parejas de los pesos originales

Para los perfiles que siguen abiertos, se usa el filtro final de TD, §5,
con una cantidad de triples variable. Escriba $a=u-p$, $b=d-p$,
$m=u+d-p$. Se recorren los $p\ge1$ con $a,b\ge1$, $m\ge11$.
Aquí $a\ge1$ por el §2 y $b=m-u\ge3$. En el resto del apartado una
terna da las cantidades disjuntas de unitarios, dobles y triples.

Se inicia el saldo de parejas con
$\binom a2,\binom b2,ab,ap,bp,\binom p2$. Para cada corte $c$ se elige
una terna $(i,j,h)$ de masa $c+4$ y se restan sus parejas, sin permitir
saldos negativos. Se exigen $2\le i+j+h\le m-6$, $i+h<u$, $j+h<d$,
$i+j<a+b$ por las reducciones del §2. Las cantidades de cada peso y la
cantidad total entre dos rectas suman a lo sumo el total respectivo más
uno, además de los límites individuales. Entre cortes iguales ordenamos
por $(h,j)$ en sentido no decreciente.

Sean $X,Y,Z,G,V,A'$ los saldos tras los cortes. Se pide $V=A'=0$ y se usa
$$
                  y_0=p(m-2)-l-\sum h(i+j+h-2).
$$
En efecto no hay rectas de tres o más puntos que contengan un triple y
no den corte. Cada triple parte de $m-2$ como contribución a $F_3$ y se
descuentan las parejas agrupadas. Como en TD, §5, se completan las rectas
restantes con las cantidades $P,r,s$ de los tipos $(2,1,0)$, $(3,0,0)$
y $(4,0,0)$, con $2P\le Z$ y $P+3r+6s\le X$. Las demás son parejas
sin agrupación. Si $m_c$ es el número de cortes queda
$$
               -g=y_0-r-Z+2P,\qquad D=m_c-l-1+Y+G+P+s.
$$
Se contrasta con todos los pares pendientes de la lista. Las aserciones
verifican que al pasar a la interpolación se tiene $1\le D<500$ y
$-90\le g\le80$. Por ello las completaciones fuera de esos rangos se
pueden omitir.

## 6. Comprobación

Se recorrieron 6 340 283 listas. Tras los criterios y antes de interpolar
quedaron 69 367 casos y al interpolar quedaron 12 945. Al contar las
parejas y reunir los vectores iguales de las distintas opciones, se
requieren 143 vectores. Se admiten parámetros que podrían no provenir
de ninguna matroide.

La [tabla](maximales_cinco_a_ocho_impares.txt) tiene el formato de TD.
Se halló por intercambios de maximales y recocido simulado. Para cada
vector se enumeran los divisores de las ternas de exponentes, con la
última coordenada dada por el grado menos las otras dos. Coinciden los
2519 coeficientes y se exige exactamente el conjunto de vectores requerido.
Esto completa el argumento. $\square$

Para reproducir el [registro](cinco_a_ocho_impares.log) desde el directorio
de la nota se usa C++17 con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_cinco_a_ocho_impares.cpp -o control_impares
./control_impares | diff - cinco_a_ocho_impares.log
~~~
