# Nueve unitarios en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ el número de unitarios, $n$ el peso
total, $\rho=n-3$ y $\mathbf h$ el vector del complejo de
independencia de $N^*$. Supongamos
$$
           \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
           \mathbf h_{\rho-3}.
$$

**Teorema NOVU1, candidato asistido por cómputo.**
Si $u\ge9$, entonces $\mathbf h$ es una O-sucesión pura.

Por [Sufijos impares](SUFIJOS_IMPARES.md), SFIM1, y
[Prefijos impares](PREFIJOS_IMPARES.md), PIMC1, queda
$u=9$. Usaremos las notaciones de SFIM y
[Cortes de masa seis](CORTES_DE_MASA_SEIS.md), CMSX.
Como en [Coeficientes](COEFICIENTES_DE_CORTES.md), CFCT,
§1, podemos suponer que las rectas de corte positivo son
al menos dos y no comparten todas un punto. Así $s\ge8$.

Para recordar las cantidades principales, el corte $c_F$
es el exceso de la masa de la recta $F$ sobre seis, o cero.
Hay $p$ cortes positivos, $k$ impares.
Escribimos $W=n-6$, $\delta=W-\sum c_F=2\lambda+\Delta\ge0$
con $\Delta\in\{0,1\}$ y $s=W-\max c_F$.
El tablero de CMSX, §2, tiene $W$ columnas de alturas
$W-x-P_x$ desde el índice cero. Su área es $A$.
En la lista de CMSX para $W$ impar las parejas sucesivas
de columnas tienen alturas $a_i\ge b_i$ con desnivel
$\delta_i=a_i-b_i\in\{0,1\}$, completando la última con
una columna vacía. Como en SFIM ponemos
$$
 \begin{gathered}
 h=\sum\delta_i,\quad N_o=2\#\{i:b_i\text{ impar}\},\quad
 J=S+2M,\quad B=J+2\beta,\quad D=h+N_o-B,\\
 A=12\alpha+8\beta+4\gamma+J,\qquad
 D\equiv2\beta\bmod4.
 \end{gathered}                                                     \tag{1}
$$
Los parámetros son los de CMSX, (3), (4). En particular
$\alpha\ge\max(\lambda+1,p-1-\lambda-\Delta)$,
$\beta\ge\Delta$ y $\gamma\ge\lambda$.

Sea $t$ el máximo número de unitarios en una recta.
SFIM, (2), da $U=\Lambda-4\ge8$ si $2\le t\le8$,
con $U\ge10$ si $t=4$. Si $t=9$ se tiene $k>0$, $U=0$.
Para $k>0$ se cumple $S-h=U$, para $k=0$ es $U-2$.
En particular $S\ge h$.

### Caso de $D\le0$

Se aplica CFCT, §5, para $W\ge25$. Para $W\le24$ repetimos
el barrido de PIMC, §1, ahora en anchos impares y con $J_*=h$.
Los tres cortes mayores, si hay al menos tres positivos, deben
sumar a lo sumo $W-6$. En efecto las masas de las tres rectas
suman al menos esa suma de cortes más 18, y al contar la unión
se restan a lo sumo seis por las tres intersecciones. Usamos
esta restricción adicional en el barrido.

A cada corte par positivo le corresponde un bloque con su camino
hasta uno, a cada impar el camino hasta dos omitiéndolo si es
vacío. Agregamos un bloque por paquete $0,-1$. Si $k>0$
agregamos $\lfloor k/2\rfloor-\Delta$ bloques $1,1$ y
$\Delta$ bloques $1,0$. Se toma como entrada suelta final
un uno si $k>0$ y un cero en otro caso.
Todos los bloques tienen longitud par, con lo que sus
permutaciones conservan $h$ y $N_o$. Descartamos los órdenes
con algún descenso mayor que uno. La primera entrada puede
ser distinta del máximo corte, como en PIMC, §1.
Para cada $\alpha$ se prueba hasta obtener un orden que
cumpla el criterio de capacidad de CMSX, (12). Todos los
valores requeridos lo alcanzan.

## 2. Cotas de incidencia para $D>0$

Usamos el método de [Parejas de altura impar](PAREJAS_IMPARES.md),
PIQ, §2. La [tabla](racionales_nueve_unitarios_en_cuatro.txt) tiene el
formato de aquella nota. Se comprueban los signos y PIQ, (3),
hasta ocho dobles exteriores, incluida la pendiente de siete a
ocho, y se obtienen por PIQ, (4), las cotas siguientes.

| $t$ | $K$ | cota |
|---|---|---|
| 8 | 0 | $E>-14$ |
| 9 | 0 | $E>0$ |
| 8 | 10 | $E>-2$ |
| 2 a 7 salvo 4 | 1 | $E>-2$ |
| 4 | 1 | $E>-6$ |
| 2 a 7 salvo 4 | 2 | $E>-6$ |
| 4 | 2 | $E>-10$ |

En las filas marcadas $K=0$ no se limita $k$.
Si $t=4$ y $k=0$, la fila de $K=1$ da además $E>-4$
usando $k=0$ en la penalidad en lugar de su cota uno.
Recordemos que $D=-E-4\Delta$ si $k>0$, y $D=-E$ si
$k=0$. Como $D$ es positivo y par, vale lo siguiente.

* Se tiene $t\le8$. Si $t=8$, entonces $k\ge11$ y $D\le12$.
* Si $k\le2$, entonces $t=4$ y $D\le4$, con $D\le2$ si $k=0$.
* Siempre $S-h\ge8$. Ponemos $b_0'=10$ si $k=1,2$ y
  $b_0'=8$ en otro caso. Se cumple $J-h\ge b_0'$.

Sea $c$ el mayor corte positivo par o cero si no hay ninguno.
Si $t\le7$ tomemos como cota inferior $B_0$ de $B-h$
el máximo de $b_0'$ y de los términos aplicables.

| Condición | Término |
|---|---|
| $c>0$, $k\le8$ | $c+6$ |
| $c\ge10$ | $3c+2-2k$ |

En efecto repetimos la cuenta de SFIM, §2, para una recta
de corte $c$ con $t'$ unitarios, $z=9-t'$ exteriores unitarios
y $t'=0,2,4,6$. Cuando $z\ge5$ se tiene
$$
 z(B-h-c-10)\ge(z-4)U+t'(z+2)-6z+2-2k .
$$
Con $U\ge8$ y $k\le8$ basta sustituir los tres valores de
$t'$ para obtener al menos $-4z$ a la derecha.
Si $z=3$ resulta $B-h-c-10\ge2t'-12-2k/3$ como en SFIM
y alcanza por paridad. Se conserva la cuenta si $k=0$,
pues con $\Delta=1$ se cumple también $B-h\ge U+2(M+N_5)$.
Para la segunda fila usamos
$$
 B-h\ge zc+C+z(6-t')-2k-3\binom z2,\qquad
 C=t'/2+\max\{t'\lceil z/2\rceil,t'z-\binom z2\}-4 .
$$
Se comprueba para $c=10$ y la pendiente es al menos tres.

## 3. El sufijo y las piezas

Si $k>0$ usamos la lista de SFIM, §3, con todos los caminos
impares hasta dos y la eventual pareja $1,0$ en el prefijo.
También sirve para $k=1,2$. Cuando $k=1$ hay algún corte par
positivo pues $p\ge2$. Si $k=0$ tomamos el prefijo vacío y
en el sufijo los caminos pares, los paquetes y el cero final.
Así, con $v=k-\Delta$ para $k>0$ y $v=1$ si $k=0$,
$$
           w=N_o+1=v+2\lambda+\sum_{c_F>0\text{ par}}c_F\ge11
$$
es el ancho del sufijo. Sus alturas comunes son impares,
salvo la última que es cero. El prefijo tiene parejas de
alturas iguales y pares. La lista conserva $h,N_o$ y se
mantiene el criterio del histograma de CMSX. En adelante
numeramos las parejas del sufijo desde cero.

Escribamos
$$
       Y=\max(0,D-2\beta)=8g-4\mu,\qquad
       g=\lceil Y/8\rceil,\qquad\mu\in\{0,1\}.
$$
Si $g>0$ usaremos piezas al pie de las primeras parejas
del sufijo. El valor de $Y$ determina la elección.

* Si $Y=8$ ponemos una pieza de ancho diez y altura cinco.
* En los demás casos ponemos $g-\mu$ piezas de ancho ocho
  y altura nueve seguidas de $\mu$ piezas de ancho ocho y
  altura cinco.

Llamemos $q$ a la cantidad de parejas ocupadas. Las piezas
consumen un total de $F=2q-Y$ copias de $S$, con $F=0,2,4$.
Esto incluye $q=0$ cuando $g=0$. El área ocupada es $C_p+F$,
con $C_p=72g-36\mu-24{\bf1}_{Y=8}$. Cada pieza de altura
cinco admite toda distribución en $\alpha,\gamma$ de la parte
de su área que no corresponde a $S$. Las piezas de altura
nueve admiten cero, tres o seis copias de $\alpha$, completando
el resto con $\gamma$.

La [tabla de marcas](marcas_nueve_unitarios_en_cuatro.txt) da el número
de copias de $S$, el de $\alpha$ y un dígito por celda, por
columnas de izquierda a derecha y dentro de ellas de abajo
arriba. Uno denota marca. Las cuatro primeras filas son las
opciones de ancho ocho y altura cinco. Siguen las cinco de
ancho diez, la opción con tres copias de $\alpha$ en altura
nueve y las tres piezas adicionales del §5. Las opciones
extremas de altura nueve son las de PIQ, §4.

Se comprueba por sucesoras que las piezas dan el histograma
pedido. Cada copia de $\alpha$ significa $[2][4]+[2]^2$,
cada una de $\gamma$ significa $[2]^2$ y cada una de $S$
una unidad. La primera columna queda sin marcas. Las edades
en los bordes superior y derecho son a lo sumo uno, salvo
la posible edad dos en la fila dos del borde derecho de
las piezas de altura nueve. Las filas se numeran desde cero.
Así basta dejar sin marca la vecina derecha de esa celda,
como en PIQ.

### Alturas y colocación

Para $g>0$ quedan después de las piezas
$$
               w-1-2q=J-h+4\beta-F=B-h+2\beta-F                 \tag{2}
$$
columnas de altura común impar.
Se cumplen las siguientes cotas.

* Las parejas bajo las piezas tienen al menos la altura de
  su pieza.
* Si la última pieza tiene altura nueve,
  $b_q\ge7$ y $b_{q+1}\ge5$.

Para verlo, si desde una pareja quedan $l$ columnas de altura
común impar, su altura es al menos $l+1-c$ en un camino par,
$l+1$ en un paquete y $l-1$ en dos unos. Si $k\le8$, usamos
$B-h\ge\max(8,c+6)$ en (2), pues $t=8$ exigiría $k\ge11$.
Para una última pieza de altura cinco quedan al menos cuatro
columnas y al menos $c+2$ desde $q$. Para una de altura nueve
quedan al menos ocho y al menos $c+6$. Las piezas anteriores
tienen holgura adicional por sus ocho columnas de distancia.
Si $k\ge9$ se tiene $v\ge9$. En ese caso toda pareja anterior
a los unos finales tiene altura al menos nueve, como en SFIM,
§4. Para los unos finales se usa $l-1$ con (2).

### Cantidad de copias

Pongamos $a_*=\max(\lambda+1,p-1-\lambda-\Delta)$.
Diremos que hay cierre libre si hay una pieza de altura cinco.
Para $g>0$ los §§6–7 prueban
$$
 12\alpha+4\gamma\ge C_p+
 \begin{cases}
   0 & \text{con cierre libre},\\
   8 & \text{sin cierre libre y }a_*\ge C_p/12,\\
   24 & \text{en el resto}.
 \end{cases}                                                       \tag{3}
$$
Usamos en las piezas el máximo posible de copias de
$\alpha$ hasta $C_p/12$. Con cierre libre se pueden usar todas
las cantidades enteras hasta ese límite por la última pieza.
Sin cierre libre se usan múltiplos de tres. Si $\alpha<C_p/12$
quedan entonces a lo sumo dos copias, que representan a lo
sumo 24 unidades de área. Así por (3) siempre basta $\gamma$
para completar las piezas. Denotemos las cantidades restantes
por $\alpha',\gamma'$. Si $\alpha'=0$ y la última pieza es de
altura nueve, hay $\gamma'\ge2$.

## 4. Rectángulos

En cada desnivel ponemos una suelta marcada. Sean disponibles
para altura tres las parejas de altura común impar al menos
tres, libres de piezas. Ponemos en orden los $\beta$ rectángulos
de altura tres y ancho dos, uno por pareja, arriba del todo en
la altura común. Si faltan $\eta$ ubicaciones ponemos un segundo
rectángulo en las primeras $\eta$ parejas, inmediatamente debajo
del primero. Escribamos $r_i$ para el número de estos rectángulos
en la pareja $i$.

Si $k\ge3$ hay a lo sumo una pareja de altura común uno.
Alcanza sin repetir pareja por (2) y por
$w-1=J-h+2\beta+D$ cuando $g=0$. Si $k\le2$ y $g>0$,
tenemos $D=4$, $\beta=0$ por el §2. En los demás casos con
$k\le2$ podemos necesitar repetir. Mostremos que
$$
                         4\eta\le 2\beta-D                           \tag{4}
$$
si $g=0$, y que los rectángulos caben.

En efecto si $\eta>0$ son de altura común uno más de
$w-1-2\beta\ge10$ columnas. Solo es posible con $\lambda=0$
y un último camino par de esa longitud $l$, pues las parejas
de paquetes tienen altura al menos tres y solo queda una
entrada suelta al final. Hay un camino par anterior ya que
$c\le B-h-6\le w-9$. Por el orden de los cortes,
$2l\le w-1$. Hay entonces $(w-1-l)/2$ parejas disponibles,
todas de altura común al menos $l+1$.
Con $\eta=\beta-(w-1-l)/2$ se tiene $\eta\le(w-1-l)/2$
y (4) porque $2\beta+D\le w-1$. No hay desniveles positivos
en estas parejas o en las que siguen, salvo el posible de la
pareja final vacía a la derecha si $k=0$.

Las bases de los rectángulos superiores son pares. Si $k>0$
los desniveles positivos siempre están en altura común impar.
Si $k=0$ el único está al final y queda alejado, pues para
$g=0$ hay al menos diez columnas de altura común impar después
de la última pareja elegida. La colocación de dos rectángulos
solo se usa en el caso recién estudiado, con la misma separación.
Así no hay un desnivel marcado a la derecha de ninguna base.

### Posiciones de altura cuatro

Sean $e_i$ las alturas ocupadas al pie por las piezas, cero
en las demás parejas. Sea $d_i=b_i-3r_i$ el tope disponible.
En el prefijo usamos $e_i=r_i=0$. Las bases candidatas de
altura cuatro están espaciadas de cuatro en cuatro, desde
$f_i=e_i$ en el sufijo y desde $f_i=(e_0+1)\bmod4$ en el
prefijo si hay piezas, cero en el prefijo si no las hay.
Se requiere $y+4\le d_i$ para la base $y$.
Si hay piezas y no reciben $C_p/12$ copias de $\alpha$,
bastará usar posiciones en el sufijo.

Como en SFIM, §4, se revisa de derecha a izquierda.
Una posición se admite en cualquiera de los casos siguientes.

1. Falta la pareja a la derecha o $y\ge a_{i+1}$.
2. Se cumple $y\ge f_{i+1}$, $y\equiv f_{i+1}\bmod4$
   y $y+2\le d_{i+1}$.
3. En la última pareja del prefijo se cumple $y<e_0$ y
   la primera pieza usa su máximo de copias de $\alpha$.
4. A la derecha hay posición admitida de base $y-1$ o $y-2$.

Para la regla 3 se comprueba en las piezas la edad al menos
dos de la primera columna en esas filas. Su fila siguiente,
si pertenece a la pieza, tiene edad al menos uno.
En el caso de las piezas usadas aquí $y\le e_0-3$.
La regla 4 se aplica como en PIMC, §5. Las dos primeras filas
del rectángulo de altura cuatro tienen a la derecha edades
al menos dos y uno. Para la regla 2 se usa un cuadrado a la
derecha en la misma base si no hay otro rectángulo de altura
cuatro allí. La congruencia impide interferencias.

Sea $T$ el número de posiciones admitidas en el sufijo.
Cuando la capacidad alcanza, tomamos $\alpha'$ posiciones de
derecha a izquierda y de abajo arriba en cada pareja, dando
prioridad como en SFIM a la base cero de $q$ si la última
pieza es de altura nueve y $\alpha'>0$. Si $\alpha'=0$
se usan ahí dos cuadrados en las cuatro primeras filas.
Así queda protegida la fila dos al salir de las piezas de
altura nueve. Una pieza seguida de otra ya queda protegida
por la primera columna sin marcas.

La capacidad de cuadrados, incluidos los de protección, es
$$
      \frac{A-C_p-F-h-N_o+2q}4-2\alpha'-\beta-\eta .
$$
La razón del término adicional es que dos rectángulos de
altura tres colocados en una sola pareja de altura común
impar consumen tres plazas. La capacidad menos
$\alpha'+\gamma'$ es $(2\beta-D+Y)/4-\eta$, no negativa por
(4) cuando $g=0$, y cero para $g>0$. Se termina como en PIQ,
§5, con los cuadrados, los dominós y las sueltas. De los
dominós mantenemos enteros $M+\beta$, incluidos los que
protejan las bases de los rectángulos de altura tres. Hay
$(S-h-F)/2\ge0$ dominós para partir. Esto da el histograma
de CMSX, (4).

## 5. Capacidad y tres piezas adicionales

Sean $A_s$ el área del sufijo y $A_p=A-A_s$.
Para $k>0$ usamos una pareja de prueba de altura
$b_*=w-1+2\Delta$ delante del sufijo, como en SFIM, §5.
Para $k=0$ ponemos $b_*=0$. Calculamos $T_*$, las posiciones
en la pareja de prueba con la misma regla de bases del prefijo
y con las piezas usando el máximo de copias de $\alpha$.
Sea $L=\max(0,2b_*-12T_*)$. Las posiciones admitidas en el
prefijo, en ese caso, son al menos $(A_p-L)/12$. En efecto,
como en SFIM, todas las parejas anteriores a la última del
prefijo admiten todas sus bases, y cada una de altura $b$
cumple $12\lfloor(b-f_i)/4\rfloor\ge2b$. Aquí $b\ge10$,
y si $f_i=2$ entonces $g>0$, $w\ge13$ y $b\ge12$.

Cuando $g>0$ sin cierre libre y $a_*<C_p/12$ se verificará
$T\ge2$, suficiente si no se usan las máximas cantidades
de $\alpha$ en las piezas. Cuando todas las piezas reciben
sus máximos, incluyendo el caso sin piezas, basta verificar
$$
          12T+C_p+11\ge A_s+L-J-8\beta-4\lambda                    \tag{5}
$$
por (1), $\gamma\ge\lambda$ y la integralidad del número
de posiciones.

### Alternativa

Si (5) no alcanza pero $\alpha\le C_p/12+T$ se usa únicamente
el sufijo para las posiciones de altura cuatro. Si hace falta
una capacidad mayor, el control finito del §7 permitirá
reemplazar todas las piezas por una sola de esta tabla.
Los números de la segunda columna son las alturas de la
pieza por parejas, desde la izquierda.

| $Y$ | alturas | copias de $\alpha$ |
|---|---|---|
| 4 | 7, 7, 3, 3 | 3 |
| 8 | 11, 11, 11, 11, 11, 7 | 10 |
| 12 | 11, 11, 11, 11, 11, 5, 1, 1 | 10 |

Cada pieza usa cuatro copias de $S$, ninguna de $\gamma$.
Toda celda con un borde superior o derecho expuesto tiene
edad a lo sumo uno. La primera columna está sin marcas y
cumple la condición de la regla 3 del §4.
Así el argumento de contacto sigue siendo válido, también
para las alturas distintas dentro de la pieza. Se tiene
$F=4=2q-Y$ con el nuevo $q$ y vuelve a valer la cuenta
de cuadrados. En los casos que requieren comprobar esta
segunda opción no hay repetición de parejas para altura
tres. Se vuelven a colocar los rectángulos de altura tres
desde la primera pareja libre y se recalculan $T,L$.
Usamos (5) con $C_p$ igual a doce veces la última columna
de la tabla.

## 6. Sufijos de área grande

Con $l=w-c$ definimos
$$
 L_0=\min\{2(w+1),\max(0,3l-w+24)\},\qquad
 P=7w-4c+4 .
$$
Se tiene $L\le L_0$. En efecto la primera altura del
sufijo es a lo sumo $l$. Por la regla 1 todas las bases
de la pareja de prueba a partir de $l$ están disponibles.
Para $k>0$ esto da $4T_*\ge b_*-l-6$ y basta $b_*\ge w-1$.
Para $k=0$ se usa $L=0$.

Basta la desigualdad
$$
             A_s\ge h+21w-12c+2L_0-4+72g+2\beta .                  \tag{6}
$$
Primero, ésta implica (3) porque $J-h\le w$, $2\beta\le w$,
$c\le w$, $C_p\le72g$ y $w\ge11$.
Para probar (5) usaremos
$$
         8T\ge A_s-C_p-F-h-6\beta-P .                            \tag{7}
$$

En efecto en el sufijo consideramos dos intervalos, el de
parejas ocupadas al pie y el de las demás, o uno solo cuando
no hay piezas. Ponemos $n_i=d_i-e_i$. En cada intervalo,
salvo el índice final, se admiten por la regla 2 al menos
$$
             \left\lfloor
               \frac{\min(n_i,n_{i+1}+2)}4
             \right\rfloor
$$
posiciones. Esto incluye el paso de nueve a cinco porque las
bases tienen igual residuo y el pie baja. Acotamos el mínimo
por abajo por $n_{i+1}-(e_i-e_{i+1})-3(r_i-r_{i+1})_+$.
Se pierde una primera altura a lo sumo $l$ por intervalo.
Usamos el recuento de la [errata de PIQ](ERRATA_DE_PAREJAS_IMPARES.md).
Sin piezas hay a lo sumo dos unidades de descenso total de
$r_i$. Al omitir la comparación con la última altura cero,
el doble del costo de descensos y redondeos queda acotado
por $2(6+3(w-3)/2)=3w+3$. Con piezas hay un descenso de
$r_i$ a lo sumo y una posible baja de cuatro en $e_i$
dentro del primer intervalo. Quedan a lo sumo $(w-5)/2$
comparaciones porque hay dos intervalos y la pareja de
altura cero es la última del segundo, que tiene al menos
dos parejas por (2). El doble del costo es a lo sumo
$2(7+3(w-5)/2)=3w-1$. Esto prueba (7).

De (6), (7) resulta $8T\ge14w-8c-8-4\beta\ge16$,
usando $C_p+F\le72g$. También $C_p+3F\le72g$.
Con (7), para (5) basta
$$
       A_s\ge h+3P+C_p+3F+2\beta+2L-2(J-h).
$$
Se sigue de (6) por $J-h\ge8$.

### Anchos grandes

Con $V=w-v$ tenemos
$$
 A_s\ge(w^2-cV-v)/2,\qquad A_s\ge cl+\binom v2\quad(c>0).
$$
La primera es SFIM, (9), válida también si la última entrada
es cero. Para la segunda, al quitar el primer camino par de
anchura $c$ y altura $l$, las $v$ entradas finales de unos
aportan al menos $\binom v2$ de área en total, incluso si se
adelantaron dos unos. Para $v=1$ basta el propio camino.

Si $t\le7$ usamos $72g+2\beta\le\max(w,9(w+3-B_0))$ y
$B_0\le w-3$, como en SFIM. Para $w\ge111$, si $c\ge10$,
tenemos $V\le3(w-c)/2$ por $3c+2-2k\le w-3$.
Resulta $cV\le3w^2/8$, cierto también si $c\le8$.
Así $A_s\ge5w^2/16-w/2$, y el lado derecho de (6)
es a lo sumo $69w/2-45$. Esto basta desde 111.

Si $t=8$, entonces $k\ge11$, $l\ge v\ge11$ y
$72g+2\beta\le\max(w,144)$ porque $D\le12$.
Para $w\ge201$ y $3l\ge w-24$ se tiene
$A_s\ge w(l-1)/2\ge w(w-27)/6$, suficiente para (6)
pues su lado derecho es a lo sumo $53w/2$.
Si $3l<w-24$ entonces $L_0=0$. Basta
$$
                (w-l)l+55\ge10w+25l/2-4
$$
por $h\le l/2$. Vale para $l=11$ desde $w=201$, y la
diferencia crece hasta $l=(w-24)/3$.

El control sustituye las cotas de área en (6) para los anchos
impares de 77 a 109 si $t\le7$ y de 77 a 199 con $l>15$ si
$t=8$. Se recorren $0\le k\le w+1$ y $0\le c\le V$ par,
usando $B_0\le w-3$ en el primer caso y $k\ge11$ en el segundo.

## 7. Sufijos restantes

Se recorren los siguientes perfiles.

* $11\le w\le75$ impar y $0\le k\le w+1$.
* $77\le w\le199$ impar y $11\le k\le16$, con $w-c\le15$.
  Esto incluye el resto del caso $t=8$ porque $k\le l+1$.

Se toma $\Delta$ opuesto en paridad a $k$ y se recorren
$0\le2\lambda\le V$ y las particiones de $V-2\lambda$ en
partes positivas pares. Cuando $k<2$ se requiere al menos
una parte. Se reconstruye el sufijo y se calculan $A_s$ y
$B_0$ de la tabla, aun si $t=8$ pudiera ser posible. Si
(6) vale usando la cota $\max(w,9(w+3-B_0))$ para $72g+2\beta$,
agregando también 144 al máximo si $k\ge11$, se omite el perfil.

Ponemos $B_1=8$ si $k\ge11$ y $B_1=B_0$ en otro caso.
Se recorre
$$
 0\le8g\le w+3-B_1,\qquad
 0\le\mu\le\min(g,1),\qquad
 \max(\Delta,{\bf1}_{g=0})\le\beta\le(w-3-b_0')/2 .
$$
Para $g>0$ sea $D_-=D_+=8g-4\mu+2\beta$. Para $g=0$
tomamos $D_-=2$ y $D_+=2\beta$. Limitamos $D_+$ por
cuatro para $k\le2$ y por dos para $k=0$.
Sea $B_2=B_0$ salvo si $k\ge11$ y $D_-\le12$,
cuando se usa $B_2=8$ por la posibilidad de $t=8$.
Exigimos
$$
           D_-\le D_+,\qquad
           D_-\le w-1-\max(B_2,b_0'+2\beta).
$$
Todo esto es necesario por (1), el §2 y la definición de $Y$.

Se comprueban las alturas para las piezas, el contacto al
salir de ellas y la disponibilidad para los rectángulos
de altura tres, incluyendo (4) si se apilan.
Si (6) no alcanza se procede así, usando
$$
 \begin{gathered}
 J_0=\max(b_0',w-1-D_+-2\beta,B_2-2\beta),\qquad
 J_1=w-1-D_--2\beta,\\
                         J_0\le J-h\le J_1 .
 \end{gathered}
$$
Se verifica (3) con $A_s+2\Delta b_*-h-J_1-8\beta$ en
el lado izquierdo, pues con $k>0$ y $\Delta=1$ hay
prefijo no vacío. Se calcula $p$ sumando $k$ al número de
partes. Se cuentan $T,L$ y se verifica $T\ge2$ donde se
pidió en el §5. Para (5) se usa $J=h+J_0$ como cota inferior.
En todo fallo de esta última comprobación se verifica que
hay una pieza de la tabla del §5 y que consume a lo sumo
$C_p/12+T+1$ copias de $\alpha$. Por tanto estará disponible
en caso de necesitarla. Se repite la comprobación de cabida,
de posiciones y de (5) con la segunda elección. Se obtiene
la capacidad requerida en todos los casos, lo que completa
la prueba de NOVU1. $\square$

## 8. Reproducción

El [programa](control_nueve_unitarios_en_cuatro.cpp) verifica el caso
de $D\le0$ en 103 369 valores de $\alpha$, con 103 451 órdenes.
Revisa los 15 certificados con 1 303 comparaciones de PIQ, (3),
las 770 celdas de las 13 piezas y 28 470 y 281 046 comparaciones
para los dos casos de anchos grandes del §6.
El §7 dio 7 044 545 sufijos, 79 931 721 ensayos de
$g,\mu,\beta$ y 18 106 955 controles de posiciones.
Se usaron las segundas opciones en 63, 3 y 6 de ellos,
respectivamente. El [registro](nueve_unitarios_en_cuatro.log)
se reproduce con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_nueve_unitarios_en_cuatro.cpp -o control_nueve_unitarios_en_cuatro
./control_nueve_unitarios_en_cuatro | diff - nueve_unitarios_en_cuatro.log
~~~
