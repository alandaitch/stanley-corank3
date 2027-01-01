# Sufijos impares en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ el número de unitarios, $n$ el peso
total, $\rho=n-3$ y $\mathbf h$ el vector del complejo de
independencia de $N^*$. Suponemos que
$$
              \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
              \mathbf h_{\rho-3}.
$$

**Teorema SFIM1, candidato asistido por cómputo.**
Si $u\ge11$, entonces $\mathbf h$ es una O-sucesión pura.

Por [Parejas de altura impar](PAREJAS_IMPARES.md), PIQ1,
con su [corrección](ERRATA_DE_PAREJAS_IMPARES.md), y
[Prefijos impares](PREFIJOS_IMPARES.md), PIMC1,
quedan $u=11,13$. Ponemos todos los caminos impares hasta
dos al principio y resumimos la capacidad de esa parte
con una sola pareja. El control finito se limita al sufijo
de caminos pares, paquetes y unos, con prefijo arbitrario.

Usamos la notación de PIQ, §1, y de
[Cortes](CORTES_DE_MASA_SEIS.md), CMSX, §§1–3.
Como en [Coeficientes](COEFICIENTES_DE_CORTES.md), CFCT, §1,
podemos suponer que las rectas de masa mayor que seis son
al menos dos y no comparten todas un punto, y que $s\ge8$.
Sus cortes $c_F$ son los excesos de masa sobre seis.
Hay $p$ cortes positivos, $k$ de ellos impares. Se cumple
$$
 W=n-6,\qquad W-\sum c_F=2\lambda+\Delta,\qquad
 \Delta\in\{0,1\}.
$$
Por tanto $W$ es impar y $k+\Delta$ también.

En la lista de CMSX para $W$ impar hay parejas de columnas
de alturas $a_i\ge b_i$ con $\delta_i=a_i-b_i=0,1$.
Se completa la última pareja con una columna vacía.
Escribimos $h=\sum\delta_i$ y $N_o=2\#\{i:b_i\text{ impar}\}$.
Recordemos las cantidades de CMSX, (3), (4), y PIQ, (1),
$$
 \begin{gathered}
 J=S+2M,\qquad B=J+2\beta,\qquad D=h+N_o-B,
 \qquad U=\Lambda-\lfloor u/2\rfloor,\\
 A=12\alpha+8\beta+4\gamma+J,\qquad
 D\equiv 2\beta\bmod4.
 \end{gathered}                                                     \tag{1}
$$
Aquí $A$ es el área, $M=N_3$, $\beta=N_5+\Delta$ y $N_i$
cuenta las rectas de masa $i$. Se tiene $S-h=U$ si $k>0$,
y $S-h=U-2$ si $k=0$.

## 2. Incidencias

Sea $t$ el máximo número de unitarios en una recta,
$z=u-t$. Se tiene
$$
 \Lambda\ge\max\left\{
 \binom u2/t,\ \lfloor t/2\rfloor+t\lceil z/2\rceil,\
 \lfloor t/2\rfloor+tz-\binom z2\right\}.                           \tag{2}
$$
En efecto $\binom i2\le t\lfloor i/2\rfloor$ para $i\le t$.
En cada uno de los $t$ unitarios de una recta de máximo
se agrupan los $z$ restantes en sus otras rectas. Cada grupo
de $l$ exteriores contribuye $\lceil l/2\rceil$ a $\Lambda$,
y la pérdida respecto de $l$ no supera $\binom l2$.
Los pares de exteriores se usan a lo sumo una vez.

Si $2\le t\le u-2$ resulta $U\ge12$, con $U\ge16$ si
$u=13$ o $t\ge6$. Para $t=u-1$ se tiene $U\ge t$.
Si $t=u$ se cumple $k>0$ y $U=0$.
Así $S\ge h$. Para $W\le24$ se tiene incluso $J\ge h+8$,
usando en el caso colineal CFCT, §4, pues los dobles
exteriores son a lo sumo $(W+6-u)/2\le u$.
Por tanto para $D\le0$ se aplica CFCT, §5, con la
ampliación a $W=9,11$ de PIQ, §7.

En adelante $D>0$. Usamos los certificados de PIQ, §2,
con su misma notación $E,K$ y su formato de nueve coeficientes.
La [tabla de esta nota](racionales_sufijos_impares.txt)
da por PIQ, (3) y (4), las cotas siguientes. $K=0$
omite la restricción sobre $k$.

| $u$ | $t$ | $K$ | cota |
|---|---|---|---|
| 11, 13 | $u-1,u$ | 0 | $E>0$ |
| 11 | 2 a 9 | 1 | $E>-2$ |
| 11 | 2 a 9 | 2 | $E>-6$ |
| 13 | 2 a 11 | 2 | $E>-2$ |

Se verifica PIQ, (3), para los índices allí indicados y
que el margen no disminuya de siete a ocho en el índice
de dobles exteriores. Desde siete el margen es afín.
Por PIQ, (1), $D=-E$ si $k=0$ y $D=-E-4\Delta$ si $k>0$.
Como $D$ es par, y $k=2$ implica $\Delta=1$, resulta
$$
                t\le u-2,\qquad k\ge3,\qquad J-h\ge12.             \tag{3}
$$

### El mayor corte par

Sea $c$ el mayor corte positivo par, cero si falta.
Usaremos como cota inferior de $B-h$ el número $B_0$
obtenido tomando el máximo de 12 y los términos aplicables.

| Condición | Término |
|---|---|
| $c>0,\ k\le8$ | $c+10$ |
| $c>0,\ 9\le k\le11$ | $c+8$ |
| $c\ge18$ | $3c+2-2k$ |

Para probar las cotas si $c>0$, tomemos una recta de ese
corte con $t'$ unitarios y $d$ dobles. Ahora $z=u-t'$
es impar y al menos tres. Sean $m_0=M+N_5$ y $R$ la suma
de las contribuciones a $\Lambda$ de las otras rectas por
los $d$ dobles. En ellas los unitarios son exteriores.
Por las $zd$ incidencias y al contar los pares exteriores,
$$
   zd\le 2R+k+m_0,\qquad R\le\binom z2,\qquad
   U\ge C+R,
$$
donde
$$
 C=t'/2+\max\{t'\lceil z/2\rceil,\ t'z-\binom z2\}-\lfloor u/2\rfloor.
$$
En efecto la parte $C$ se cuenta como en (2), en rectas
distintas de las que aportan a $R$. La diferencia entre
el número de unitarios de una recta y el doble de su
contribución a $R$ es uno solo en masa impar.

Como $c=t'+2d-6$ y $B-h\ge U+2m_0$, para $z\ge5$ resulta
$$
 z(B-h-c-10)\ge (z-4)U+t'(z+2)-6z+2-2k .
$$
Con $U\ge12$ y $k\le11$ la derecha es mayor que $-2z$
para los valores posibles de $t'$. Al ser $B-h-c$ par
esto da las dos primeras cotas. Para $z=3$ tenemos
$3d\le6+k+m_0$ y $U\ge3t'-4$ por la cuenta en $C$.
Así $B-h-c-10\ge2t'-12-2k/3$, con $t'\ge8$.
Por paridad vuelven a salir ambas cotas.

Finalmente
$$
 B-h\ge C+2zd-2k-3\binom z2
     = zc+C+z(6-t')-2k-3\binom z2 .
$$
Para $c=18$ la derecha es al menos $3c+2-2k$
al sustituir $t'=0,2,\dots,u-3$, y su pendiente es
al menos tres. Esto completa la tabla.

## 3. La lista y sus dos partes

En la lista $P$ de CMSX, §2, ponemos primero los caminos
de cada corte impar hasta dos, seguidos, si $\Delta=1$,
por $1,0$. Esto constituye el prefijo, de longitud par.
En el sufijo ponemos los caminos de los cortes pares
positivos en orden no creciente de los cortes, cada uno
hasta uno. Siguen los $\lambda$ paquetes $0,-1$ y al
final $v=k-\Delta$ unos. Si falta todo corte positivo par
y $\Delta=0$, movemos dos de esos unos delante de los paquetes.

Como $k\ge3$ todos los pasos son posibles, con descensos
de a lo sumo uno y última entrada uno. Se aplica el criterio
de CMSX, (5), pues utiliza el multiconjunto de entradas
y la cota de la suma de coordenadas, sin necesitar que
el primer valor sea el mayor corte.
Se mantienen $h=\lfloor k/2\rfloor-\Delta$ y $N_o$.
Todas las parejas del prefijo tienen alturas iguales y pares.
Si el prefijo es no vacío su última altura común es
$w-1+2\Delta$, donde $w$ es la longitud del sufijo.
En el sufijo todas las alturas comunes son impares menos
la última, que es cero. Luego
$$
 w=N_o+1=v+2\lambda+\sum_{c_F>0\text{ par}}c_F\ge15
$$
por (1) y (3). Las alturas del sufijo se calculan con
$w-x-P_x$ usando índices locales desde cero.

Ponemos
$$
 g=\max(0,\lceil (D-2\beta)/8\rceil).
$$
Usaremos las dos piezas de $8\times9$ de PIQ, §4, en el
pie de las primeras $4g$ parejas del sufijo. Si $g>0$
tenemos, por (1),
$$
 8g-4+2\beta\le D\le8g+2\beta,\qquad
 w-1-8g\ge B-h+2\beta-4\ge 8+4\beta.                              \tag{4}
$$

### Los dos sufijos más cortos con piezas

Mostremos que si $g>0$, entonces
$$
       w=17\Longrightarrow k\ge16,\qquad
       w=19\Longrightarrow k\ge6.                                  \tag{5}
$$
En ambos casos $U+2M+4\beta\le w-5\le14$.
Así $\beta=0$, $u=11$, $t\le5$ por (2) y $\Lambda\le19$.
Si $t\le4$, la cuenta de parejas da $55\le3\Lambda$,
luego $\Lambda=19$, $M=0$ y $w=19$.
El exceso $3\Lambda-55=2$ implica que hay exactamente una
recta con dos unitarios, siendo tres o cuatro la cantidad en
las demás rectas con al menos dos. Cada unitario ve otros
diez. Si está fuera de la pareja excepcional, el diez se
descompone en doses y treses y usa a lo sumo dos treses.
Los dos de la pareja pueden usar a lo sumo tres treses
cada uno. Hay así a lo sumo $(9\cdot2+2\cdot3)/4=6$
rectas con cuatro unitarios, y al menos
$(55-1-6\cdot6)/3=6$ con tres. Éstas dan cortes impares
por $M=\beta=0$.

Si $t=5$, fijemos una recta con cinco unitarios. Por
cada uno de ellos agrupamos los otros seis como en (2).
Los tamaños $l$ de los grupos suman 30 y
$\sum\lceil l/2\rceil\le\Lambda-2$, luego a lo sumo
cuatro grupos son impares. También
$\sum\binom l2\le15$, mientras que
$\sum\lfloor l/2\rfloor\ge13$. Por la diferencia no
hay tamaño cuatro y a lo sumo uno tiene tamaño tres.
Quedan al menos doce grupos de dos. Dan rectas con
tres unitarios, con a lo sumo una excepción de masa tres.
Si $w=17$ tenemos $\Lambda=17$ y $M=0$, luego los grupos
son quince de dos. Con la recta fijada son al menos dieciséis
cortes impares. Esto prueba (5).

## 4. Piezas y posiciones

La pieza I consume seis copias de $\alpha$, y la II dieciocho
de $\gamma$. Ponemos tantas de la I como sea posible, hasta
$g$. Usaremos
$$
       a_*=\max(\lambda+1,p-1-\lambda-\Delta)\le\alpha
$$
por CMSX, (1), (3). Para $g>0$ los §§5–6 darán
$$
 12\alpha+4\gamma\ge72g+
       \begin{cases}8 & a_*\ge6g,\\60 & a_*<6g.\end{cases}         \tag{6}
$$
Así alcanzan las piezas. Si hacen falta algunas de la II
quedan a lo sumo cinco copias de $\alpha$, que representan
a lo sumo 60 de área. Sean $\alpha',\gamma'$ las cantidades
restantes. Si $\alpha'=0$ tenemos $\gamma'\ge2$.

### Alturas en el sufijo

Numeramos sus parejas desde cero. Si $g>0$ y $q=4g$, entonces
$$
                  b_{q-1}\ge9,\qquad b_q\ge7,\qquad b_{q+1}\ge5.
$$
En efecto para $k\le8$ quedan desde $q$ al menos $c+6$
columnas de altura común impar por (4) y la tabla de $B_0$,
también cuando $c=0$. Si en una pareja y las que siguen
quedan $l$ columnas de esa clase, su altura común es al
menos $l+1-c$ en un camino par, $l+1$ en un paquete y
$l-1$ en dos unos. Como quedan al menos ocho columnas desde
$q$, esto da las cotas. Para $k\ge9$, $v\ge9$ y toda pareja
anterior a los unos finales tiene altura común al menos nueve.
Si se adelantaron dos unos, la pareja adelantada tiene altura
$w-2$ y el último paquete tiene altura $v$ cuando existe.
Entre los unos finales basta usar $l-1$ con (4).

Ponemos $\beta$ rectángulos de ancho dos y altura tres,
arriba del todo en la altura común de las primeras $\beta$
parejas de altura impar libres de piezas. Hay suficientes,
pues queda a lo sumo una pareja de altura uno por $v\ge3$,
y si $g=0$ tenemos $w-1\ge12+2\beta+D$.
En todas las parejas sea $r_i$ el indicador del rectángulo
de altura tres, $e_i=9$ bajo las piezas y cero fuera de
ellas, y $n_i=b_i-e_i-3r_i$. Los desniveles reciben sueltas
marcadas. Todos los desniveles positivos están en $b_i$ impar,
mientras las bases de los rectángulos de altura tres son
pares.

### Posiciones para los rectángulos de altura cuatro

Usamos PIMC, §5, con un cambio de bases en el prefijo.
Las bases posibles en la pareja $i$ son
$$
 y=f_i,f_i+4,\dots,\qquad y+4\le b_i-3r_i,
$$
donde $f_i=e_i$ en el sufijo. Si $g=0$ usamos $f_i=0$ en
el prefijo. Si $g>0$ y todas las piezas son de tipo I,
usamos en el prefijo $f_i=2$. Cuando hay alguna pieza
de tipo II no necesitaremos ninguna posición del prefijo.

De derecha a izquierda una posición queda disponible si
cumple alguna condición de la lista siguiente.

1. No hay pareja a la derecha o $y\ge a_{i+1}$.
2. Se tiene $f_i=f_{i+1}$ y $y+2\le b_{i+1}-3r_{i+1}$.
3. Es la última pareja del prefijo, seguida de una pieza I,
   con $y=2$ o $6$.
4. Los $f$ son distintos y en la pareja siguiente hay
   posición disponible con base $y-1$.

La tercera regla usa las edades de la primera columna de
la pieza I de PIQ, que son al menos dos en las filas dos
y seis, y al menos uno en las filas tres y siete. La
cuarta regla permite pasar de bases dos a nueve, y de
nueve a cero, con un rectángulo vecino que empieza una
fila más abajo. Con el orden de PIMC, §5, cada posición
elegida que use esta regla tiene su vecina ya elegida.

Sea $T$ la cantidad disponible solo en el sufijo. Los
§§5–6 prueban que el total alcanza para $\alpha'$,
incluso usando solo $T$ si hay piezas de tipo II.
Como en PIMC elegimos las posiciones de derecha a izquierda,
de abajo arriba en cada pareja, dando prioridad a la base
cero de $q$ si $g>0$ y $\alpha'>0$. Esta base cumple la
segunda regla por $n_q\ge4$ y $n_{q+1}\ge2$.
Si $g>0$ y $\alpha'=0$ se usan dos cuadrados al pie de
$q$. Así se protege la fila dos al salir de las piezas.
La segunda regla pide a la derecha un cuadrado en la
misma base cuando no se ha elegido allí otro rectángulo
de altura cuatro. Al ser bases espaciadas de cuatro en
cuatro no hay interferencia. Para el prefijo con bases
desde dos quedan además dos filas al pie que admiten
un cuadrado.

Se concluye como en PIQ, §5. El número de plazas de
cuadrados, incluidas las de protección ya usadas, sigue siendo
$$
            (A-72g-h-N_o+8g)/4-2\alpha'-\beta .
$$
El cambio de bases del prefijo conserva la paridad.
La cuenta alcanza para $\alpha'+\gamma'$ por
$D-8g\le2\beta$. Se mantienen enteros los dominós que
protegen las bases de los rectángulos de altura tres.
Al terminar con dominós y sueltas queda el histograma
de CMSX, (4).

## 5. Comprimir el prefijo y estimar la capacidad

Sea $A_s$ el área del sufijo, $A_p=A-A_s$.
Pongamos $b_*=w-1+2\Delta$. Probamos las reglas del §4
en una pareja de altura $b_*$ inmediatamente antes del
sufijo, aun si no hay prefijo, suponiendo que todas las
piezas son de tipo I. Sean $T_*$ el número disponible
en esa pareja y
$$
                   L=\max(0,2b_*-12T_*).
$$
Si todas las piezas son I o no hay piezas, la cantidad
disponible en el prefijo multiplicada por doce es al menos
$A_p-L$. En efecto, salvo en su última pareja todas las
bases son disponibles. La pareja siguiente tiene altura
común par y sin desnivel, de modo que se usa la primera
o la segunda regla por paridad. Para cada altura $b$
del prefijo anterior a la última,
$12\lfloor (b-f_i)/4\rfloor\ge2b$, pues $b\ge14$ y
si $f_i=2$ tenemos $b\ge16$. Basta por tanto probar
$$
             12T+72g+11\ge A_s+L-J-8\beta .                         \tag{7}
$$
Por (1) y la integralidad de las posiciones esto da al
menos $\alpha-6g$ en total. Si $g>0$ y $a_*<6g$
pedimos además $T\ge5$, suficiente para el caso con
piezas de tipo II.

### Cota por área del sufijo

Para obtener (6), (7) y $T\ge5$ basta
$$
          A_s\ge h+25w-12c-14+72g+2\beta.                           \tag{8}
$$
En efecto $J-h\le w$, $2\beta\le w$, $c\le w$ y $w\ge15$
dan directamente (6). Para (7) estimamos $T$ por la capacidad
de PIQ, (5), en el sufijo. Son posiciones de la regla 2.
Se tienen a lo sumo dos intervalos de $e_i$ constante,
con alturas a lo sumo $w-c$. Cada uno pierde su primera
altura al estimar por la altura siguiente. Se aplica la
[corrección de PIQ](ERRATA_DE_PAREJAS_IMPARES.md), con
a lo sumo un descenso de $r_i$ y última altura cero.
El doble de la pérdida por descensos y redondeos es así
a lo sumo $2(3+3(w-3)/2)=3w-3$. En particular
$$
            8T\ge A_s-72g-h-6\beta-(7w-4c+2).
$$
Con (8) esto da $8T\ge18w-8c-16-4\beta\ge40$.
Usando $L\le2(w+1)$ y $J-h\ge12$ resulta también (7).

### Anchos grandes

Como $B_0\le B-h=w-1-D\le w-3$, si $c\ge18$ tenemos
$$
 3c+2-2k\le w-3,\qquad k\le w-c+1,\qquad 5c\le3(w-1).
$$
Sea $V=w-v$. Por los caminos pares, los paquetes y los unos,
$$
 A_s\ge\frac{w^2-cV-v}{2},\qquad
 72g+2\beta\le\max(w,9(w+3-B_0)).                                   \tag{9}
$$
Para la primera cota se resta de $\binom{w+1}2$ a lo sumo
$(c+1)V/2+v$. Para la segunda se usa (4) cuando $g>0$.

Si $w\ge111$ se tiene $cV\le3w^2/8$. Vale directamente
para $c\le16$, y para $c\ge18$ usamos
$V\le3(w-c)/2$ por las cotas de $k$.
Así $A_s\ge5w^2/16-w/2$, mientras que el lado derecho
de (8) no supera $69w/2-95$. Esto da (8).
Para $77\le w\le109$ impar se comprueba (8) con las cotas
de (9) recorriendo $3\le k\le w+1$, $0\le c\le w-v$ par
y $B_0\le w-3$.

## 6. Control finito

Para $15\le w\le75$ impar y $3\le k\le w+1$
se recorren $0\le2\lambda\le V$ y las particiones de
$V-2\lambda$ en partes positivas pares de tamaño
a lo sumo $\max(16,3(w-1)/5)$. Son los cortes positivos
pares. Con ellos se reconstruye el sufijo y se calculan
$A_s$ y $B_0$. Si (9) asegura (8) con el valor exacto
de $A_s$, se pasa al sufijo siguiente.

Se ensayan las parejas de $g,\beta$ con
$$
 \begin{gathered}
 0\le8g\le w+3-B_0,\qquad
 \max(\Delta,{\bf1}_{g=0})\le\beta\le(w-15)/2,\\
 w-1\ge\max(B_0,12+2\beta)+
   \begin{cases}2 & g=0,\\ 8g-4+2\beta & g>0.\end{cases}
 \end{gathered}
$$
Estas restricciones salen de (1), (3), (4) y de la definición
de $g$. Se aplica (5). Se comprueban las alturas exigidas
en el §4 y se omiten de ahí en adelante los casos con (8).

En los demás usamos
$$
 J_0=\max(12,w-1-8g-4\beta,B_0-2\beta)\le J-h .
$$
Si $g>0$, además $J-h\le J_1=w-1-8g+4-4\beta$ y
$A_p\ge2\Delta b_*$ pues con $\Delta=1$ el prefijo
contiene la pareja $1,0$. Se verifica (6) con
$A_s+2\Delta b_*-h-J_1-8\beta$ como cota inferior para
su lado izquierdo. El valor de $p$ se calcula sumando
$k$ al número de partes de la partición.

Se cuentan las posiciones del sufijo y de la pareja de
altura $b_*$ por las cuatro reglas del §4. Se comprueba
(7) usando $h+J_0$ en lugar de $J$, y $T\ge5$ donde se
pidió. Todas las verificaciones dan las cotas requeridas.
Esto concluye SFIM1. $\square$

## 7. Reproducción

El [programa](control_sufijos_impares.cpp) verifica los
30 certificados racionales con 3 191 comparaciones de PIQ, (3).
Controla también las sustituciones en las cotas del §2
y 27 671 comparaciones de áreas para anchos de 77 a 109.
En el §6 se ensayaron 5 072 408 sufijos y 51 182 952
parejas de $g,\beta$. Se llegó al control de posiciones
en 11 161 610 casos. El [registro](sufijos_impares.log)
se reproduce con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_sufijos_impares.cpp -o control_sufijos_impares
./control_sufijos_impares | diff - sufijos_impares.log
~~~
