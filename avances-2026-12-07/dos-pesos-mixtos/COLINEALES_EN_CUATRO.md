# Unitarios colineales en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con $u=3$ o $5$ unitarios
en su simplificación, todos sobre una recta $A_0$. Los otros
puntos pesan dos. Sean $n$ el peso total, $\rho=n-3$ y
$\mathbf h$ el vector del complejo de independencia de $N^*$.
Supongamos
$$
           \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
           \mathbf h_{\rho-3}.
$$
Sean $y$ los dobles exteriores a $A_0$, $M,N_5$ las cantidades
de rectas de masa tres y cinco, $k$ la cantidad de rectas de
masa impar mayor que seis y $\Delta\in\{0,1\}$ de paridad
opuesta a $k$.

**Teorema CL35, candidato asistido por cómputo.**
Basta cualquiera de las dos condiciones siguientes para que
$\mathbf h$ sea una O-sucesión pura.
$$
               M+2N_5+2\Delta\ge4,\qquad
               3(k-1-\Delta)\le(u-1)y .
$$
Por [No colineales](NO_COLINEALES_EN_CUATRO.md), NC35,
[Siete unitarios](SIETE_UNITARIOS_EN_CUATRO.md), SIETU1,
[Prefijos impares](PREFIJOS_IMPARES.md), PIMC1, y para $u=1$
[Tres colas](TRES_COLAS.md), solo queda
para cuatro caídas con pesos uno y dos el caso colineal de
este enunciado con ambas condiciones fallidas.

## 2. Incidencias

Usamos las reducciones de SIETU, §1, y suponemos al menos
seis exteriores a cada recta por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Si $k=0$, los rayos de cada unitario fuera de $A_0$ contienen
a lo sumo dos dobles. Los dobles tienen rango tres pues de lo
contrario habría una recta con hasta cinco exteriores.
Sirve la primera condición de [Clases excepcionales](../../continuacion-ponderada/geometry/COLINEALES.md).
En adelante $k>0$.

Con la notación de NC35, (1), tenemos $U=0$, $S=h$, $j=2M$,
$\beta=N_5+\Delta$, $B-h=j+2\beta$, $D=w-1-j-2\beta$.
Para $D\le0$ sirve como allí [Nueve unitarios](NUEVE_UNITARIOS_EN_CUATRO.md),
NOVU, §1. Consideramos $D>0$.

Se cumplen
$$
 \begin{gathered}
 w-1-j-4\beta=6(k-1-\Delta)-2(u-1)y,\\
 j+4\beta\ge3(w-1)-6(k-1)+10\Delta .                              \tag{1}
 \end{gathered}
$$
En efecto, sea $I=(7-\mathrm{masa}(A_0))_+/2$ y sea $P$
la suma de $c_F-1$ sobre los cortes impares excluyendo
el de $A_0$. Entonces $w=1+2y-2I-P-2\Delta$.
Cada uno de los $u$ unitarios divide los $y$ dobles en grupos.
En una recta de corte impar $c_F$ distinta de $A_0$ hay
$3+(c_F-1)/2$ dobles. Las masas tres y cinco dan uno y dos
dobles respectivamente, salvo en $A_0$. De ahí
$$
               uy=M+2N_5+3(k-1)+I+P/2 ,
$$
pues cuando $A_0$ tiene masa tres o cinco el valor de $I$
es dos o uno. Esto da (1) usando $2y\ge w-1+2\Delta$.

Ponemos $Y=\max(0,D-2\beta)$, múltiplo de cuatro.
Si $Y>0$, por (1) y la hipótesis tenemos
$k\ge7$, $j+4\beta\ge8$, $w\ge13$.
Si además $k\le8$, se tiene $y\le8$ y $w\le17$.

Los grupos son $R=k+M+N_5-1$ en total. Dos grupos por
unitarios distintos comparten a lo sumo un punto.
Por tanto, para $r=\lfloor R/u\rfloor$,
$$
                    y\le r\lfloor(R-r)/(u-1)\rfloor .              \tag{2}
$$
En efecto el producto de las dos menores cantidades de grupos
está acotado por el lado derecho. Si la menor es $p\le r$
se usa $p\lfloor(R-p)/(u-1)\rfloor$, no decreciente hasta
$r$ pues $R\ge ur$. Esto implica $w\ge7$, pues si $w\le5$
entonces $R\le5$ por $k-\Delta\le w$ y $j+2\beta\le w-3$.

Si $c>0$ es el mayor corte par, su recta no contiene unitarios.
Tiene al menos $(c+4)/2$ dobles exteriores a $A_0$, al
descontar a lo sumo una intersección. Cada unitario los ve
por grupos distintos. En consecuencia
$$
                 R\ge u(c+4)/2,\qquad B-h\ge3c+14-2k.             \tag{3}
$$
Tomamos $B_0=\max(0,3c+14-2k)$, salvo $B_0=0$ si no hay
corte par positivo, cuando $c=0$.

## 3. Piezas sin sueltas

Usamos el sufijo de SIETU, §3, y la colocación de NOVU,
§§3–5, con estas variantes. No queda ninguna unidad
de $S$ después de los desniveles. Ponemos $\lfloor Y/8\rfloor$
piezas de ocho columnas y altura nueve de NOVU, con sus tres
opciones. Si $Y$ tiene resto cuatro módulo ocho, añadimos una
pieza de esta tabla usando la primera fila si $M\ge2$ y la
segunda en otro caso.

| Alturas por parejas | $m_0$ | $b_0$ | copias de $\alpha$ |
|---|---|---|---|
| 7, 7, 3, 3 | 2 | 0 | de cero a tres |
| 9, 7, 5, 3, 1, 1 | 0 | 2 | de cero a tres |

La pieza usa $m_0$ copias de $[2]$ de la reserva $M$ y
$b_0$ de $[2][3]+[2]$ de $\beta$. Basta por $M+2\beta\ge4$.
Se completa el área con copias de $\gamma$.
Sin pieza de la tabla ponemos $m_0=b_0=0$.
Así las piezas ocupan $q$ parejas y consumen área $C_p+F$ con
$$
           q=Y/2+m_0+2b_0,\qquad C_p=9Y,\qquad F=2m_0+8b_0 .
$$
El [certificado](marcas_colineales_en_cuatro.txt) da $m_0,b_0$
y copias de $\alpha$ antes de la cadena de marcas en el formato
de SIETU. Las ocho primeras filas corresponden a la tabla en
orden de copias crecientes. Se verifican la primera columna
sin marcas y las edades a lo sumo uno en los bordes expuestos
superior y derecho, además de la condición de la regla 3 de
NOVU para las opciones máximas.

Pedimos $12\alpha+4\gamma\ge C_p$, con 24 unidades adicionales
si $Y>0$ es divisible por ocho. En este último caso pedimos
también $b_q\ge7$, $b_{q+1}\ge5$ y $T\ge2$ en la notación
de NOVU. Esto permite la asignación del §3 de NOVU,
incluyendo la protección al salir de las piezas de altura
nueve por una posición de altura cuatro o dos cuadrados
cuando sea necesario. Se elige la mayor cantidad de $\alpha$
admitida que no supere la disponible, que es un múltiplo de
tres cuando solo hay piezas de altura nueve. En ese caso
pueden quedar dos copias para el sufijo aunque no se cubra
el máximo en las piezas.

### Cabida y cierre

Si $k\ge9$ se dispone de altura al menos nueve antes de los
unos finales. Con piezas quedan después de ellas
$2(M-m_0)+4(\beta-b_0)$ columnas de altura común impar.
Con solo piezas de altura nueve quedan al menos ocho.
Con la primera fila de la tabla quedan al menos cuatro.
Con la segunda pueden no quedar columnas, pero los pies en
orden inverso son $1,1,3,5,7,9$ y alcanzan las alturas de
los unos finales. En todos estos casos hay lugar para los
$\beta-b_0$ rectángulos de altura tres sin repetir.
Con piezas y $k\le8$ se comprueba la cabida en el control
finito, pues $w\le17$.

Sin piezas se conserva la cuenta de NC35, §3, para altura
tres, pues $j\ge0$ y para $k\le2$ y $c>0$ se cumple
$B-h\ge c+6$. Si falta $c$ y $k\le2$, solo tienen altura
común positiva los paquetes, de altura al menos tres.

Las posiciones de altura cuatro se admiten como en NOVU.
La cuenta de cuadrados sigue siendo exacta con piezas,
pues el cambio en la capacidad menos la demanda por los
parámetros $m_0,b_0$ es
$$
             \frac{-F+2m_0+4b_0}{4}+b_0=0 .
$$
Quedan $M-m_0+\beta-b_0$ dominós para el cierre.
Para la capacidad de posiciones basta como en NC35
$$
                  12T+C_p+11\ge A_s+L-h-j-8\beta-4\lambda .        \tag{4}
$$
Usamos las mismas reglas para la pareja de prueba. Con
residuo dos en el prefijo se tiene $w\ge13$.

### Segundas opciones

Si (4) falla y $\alpha>C_p/12+T$, reemplazamos todas las
piezas por una de esta tabla, precedida en el caso $Y=12$
por una pieza de NOVU de altura nueve con seis copias de
$\alpha$. Las cinco filas son las cinco finales del
certificado. Cumplen las mismas reglas de borde y gastan
cero copias de $\gamma$.

| $Y$ | alturas | $m_0$ | $b_0$ | copias de $\alpha$ |
|---|---|---|---|---|
| 4, 12 | 9, 7, 5, 5 | 2 | 0 | 4 |
| 4 | 11, 9, 7, 3, 1, 1 | 0 | 2 | 4 |
| 4 | 9, 9, 7, 5, 3 | 3 | 0 | 5 |
| 8 | 11, 11, 11, 7, 5, 5 | 2 | 0 | 8 |
| 12 | 9, 9, 7, 5, 1, 1 | 0 | 2 | 4 |

Se conserva $q=Y/2+m_0+2b_0$ y se recalcula (4) con
$C_p$ igual a doce veces el total de $\alpha$ en las piezas.

## 4. Capacidad y barrido

Con $l=w-c$, $L_0$ de SIETU, §5, ponemos
$$
                    G=h+2L_0+\max(15w-6c+576,21w-12c+168) .
$$
Para la primera elección basta
$$
                      A_s\ge G+9Y+2\beta .                         \tag{5}
$$
Esto da el gasto de área pedido, incluso con las 24 unidades
adicionales, por $j\le w$, $8\beta\le4w$.
Repetimos SIETU, (7), ahora con
$$
          8T\ge A_s-C_p-F-h-6\beta-P,\qquad P=3w+2l+168 .
$$
Para la segunda fila del §3 el paso de uno a cero pierde a
lo sumo cuatro candidatas. Entre los pies consecutivos uno
y uno se pierde a lo sumo una candidata por la regla 2 de
NOVU. En los pasos de diferencia dos hacia atrás se pierden
por tanto a lo sumo dos, tres, cuatro y cinco candidatas por
el argumento de SIETU. Se cuentan como máximo 18 pérdidas en
los pasos de distinto residuo. Para el paso de tres a cero de la primera fila no usamos
la regla 4, pues la diferencia de residuos es tres.

La cuenta para la primera fila se hace separando allí los
intervalos, como en NOVU, §6. Hay una segunda primera altura
a lo sumo $l$ y se evita por completo la comparación entre
tres y cero. En el paso de nueve a siete se pierden a lo sumo
dos candidatas, pues el siguiente paso es de siete a siete
con a lo sumo una pérdida. Por tanto en esta fila se toma en
su lugar $P=3w+4l+40$. Con solo piezas de altura nueve o sin
piezas basta igualmente esta segunda cota por NOVU, §6.

En todos los casos $8T\ge16$ cuando se pide y para (4)
alcanza $A_s\ge h+3P+C_p+3F+2\beta+2L-2j$.
En el caso de la segunda fila el costo adicional es
$2(9+3+4\cdot18)=168$, cubierto por el término constante
en (5), pues $3\cdot168+3\cdot16\le576$.

Para la primera fila $3\cdot40+3\cdot16=168$.
Sin piezas y con solo piezas de altura nueve también
sirve este último margen. Para $w\ge153$ vale (5) por
$A_s\ge5w^2/16-w/2$ como en SIETU, §5, usando (3)
y $B_0\le w-3$. En efecto el lado derecho de (5) está
acotado por $35w+581$, pues
$9Y+2\beta\le\max(w,9(w-1-B_0))$.

Para $7\le w\le151$ impar usamos el barrido de NC35, §5,
con $1\le k\le w+1$. Usamos el filtro $c+c'\le w-7$
para dos cortes pares y $k=1$. Se omite un perfil por (5)
con la cota anterior de $9Y+2\beta$, primero con la cota de
área SIETU, (8), y luego con el área efectiva. Cuando
$Y>0$ exigimos $k\ge7$ y $j+4\beta\ge8$.
Con los mismos intervalos de $D$ y $j$ de SIETU, §6, y
$B_1=B_0$, usamos en lugar de sus filtros de incidencia
las dos condiciones de (1) y las de (2), (3).
Se busca el mínimo $j$ par del intervalo con esas condiciones
para algún $u=3,5$ y $y$ entero al menos seis.

Si (5) no alcanza se comprueban el gasto de área por la
cota $A_s+2\Delta b_*-h-j-8\beta$ para $12\alpha+4\gamma$
cuando $Y>0$, la cabida, las posiciones, las condiciones
adicionales para altura nueve y (4). Si esta última falla
se comprueba otra opción con $m_0\le M$, $b_0\le\beta$ y a
lo sumo $C_p/12+T+1$ copias de $\alpha$ según la primera
opción. Se verifica su cabida y (4) con los nuevos datos.
El control siempre obtiene la capacidad, lo cual prueba CL35.
$\square$

## 5. Un caso adicional por refinamiento

También basta que en toda recta por un unitario, distinta de
$A_0$, haya a lo sumo tres dobles. En efecto, si la primera
condición de CL35 falla, la cantidad total de dobles contados
en los grupos de tamaño uno y dos en las $u$ particiones es
a lo sumo $M+2N_5\le3$. En cada partición su cantidad es
congruente con $y$ módulo tres.

Si $y\equiv2\bmod3$ esto es imposible. Si $y\equiv1\bmod3$,
necesariamente $u=3$ y cada partición tiene un grupo de uno
y todos los demás de tres. Si $3\mid y$, salvo a lo sumo una
partición todas son de ternas, y la excepción subdivide una
terna. Por tanto hay una cadena por refinamientos. Como al
principio del §2 podemos suponer que los dobles tienen rango
tres, y la tercera condición de Clases excepcionales da el
resultado. Así en la parte pendiente debe haber algún grupo
de tamaño al menos cuatro.

## 6. Reproducción

El [programa](control_colineales_en_cuatro.cpp) revisa 13
piezas con 714 celdas. Recorre 2 896 636 sufijos,
36 350 920 ensayos y 10 145 617 controles de posiciones.
Se usaron segundas opciones en 45 ocasiones.
El [registro](colineales_en_cuatro.log) se reproduce con
aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_colineales_en_cuatro.cpp -o control_colineales_en_cuatro
./control_colineales_en_cuatro | diff - colineales_en_cuatro.log
~~~
