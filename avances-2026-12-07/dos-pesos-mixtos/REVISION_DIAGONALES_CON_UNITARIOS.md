# Revisión de Dos diagonales con unitarios, dobles y triples

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Completé dos lecturas de [la nota](DIAGONALES_CON_UNITARIOS.md),
incluidas las modificaciones de la segunda versión que llevan el
umbral a $K\ge30000(t+1)$. No encontré una brecha. El argumento
de las piezas es a mano. La primera reducción usa resultados
anteriores asistidos por cómputo.

## Reducciones y objetivos

En MU, §3, las cotas de $p$ se deducen de $K\ge1000(t+1)$,
$H\ge500Y$, $D\le Y$ y las cotas de $M,k-F$. Para aplicar el caso
$C<19p$ verifiqué que la cota de $\tau$ y el tratamiento de $C<100$
usan $C\ge e(u+2b-1)$ si los triples tienen rango tres y $C\ge K$
si son colineales con $t\ge2$. Cuando $t=1$, $C>0$ garantiza la
recta necesaria. La hipótesis de muchos unitarios no interviene
en los demás pasos de MU, §3.

Con $F<W+K$, para $u\ge100$ hay como máximo siete unitarios
exteriores a una recta con la máxima cantidad de unitarios.
Al cobrar los cortes restantes una sola vez se obtiene $F\ge23K$.
Para $u\le99$ y $t\ge2$ las pérdidas frente a $(t-1)K/4$ de la
cota de $P_0$ no superan
$5t(t-1)/4+198t+1/2$. Esto deja más de $0{,}24K$ con el umbral
actual. Si $u<100$ y $P_0<500$, se tiene $t=1$ y la elección
$j=u+2$ cuando $g>u+2$ da $P_j>0$ incluso en el extremo de las
dos cotas de pérdida de paridad. La cota (4) permite
$2E_0\le5820$.

De $A=T+J+C+q+k'+G$ y $J=2T-F$ se deduce
$$
  2\xi=M-k+3F-2q+2k'-2G .
$$
Al sustituir $M,k$ y $2p+3q$ obtuve (6) con término $-\epsilon$.
Para los límites absolutos basta $s\le t(W+2)$, como figura en
la versión final. La corrección en cada una de las dos diagonales
respeta la condición de suma de coordenadas para la sombra que
corresponde.

## División y márgenes

Revisé las longitudes excepcionales en ambas versiones del argumento.
Si $\epsilon=1$ en el caso ordinario, al pasar el hueco al primer
ancho y segundo alto quedan correctas las alturas de todas las
columnas. Cuando $z\ge6$ es admisible que toda la parte ordinaria
tenga longitud menor que seis. Al juntarla al primer grupo de unos
el ancho y el alto totales allí no pasan de dieciséis y los cruces
con los grupos posteriores son un rectángulo. Si $1\le z\le5$, al
partir por $X-a$ y $Y-b$ quedan disjuntos los dos rectángulos y
el resto está contenido en un cuadrado de lado dieciséis.
Los aumentos de ancho y alto del caso ordinario no afectan a ninguno
de estos dos usos de grupos de unos.

El coste máximo de las piezas que deben fijarse por las marcas
sueltas es $2E_0$. Una celda que cambia de dos a uno no cambia
$\xi_0$. Las demás piezas se pueden sustituir por las variantes
indicadas porque sus bordes de entrada no tienen ceros. Para
$K\ge60000$, $W\ge K$, la diferencia entre $KW/264$ y $KW/300$
es $KW/2200$ y cubre $100W/132+10K+4820$, justificando la reserva.
El total de las cuatro etapas no supera
$[1+3(t+8)/2+4+15(t+1)/4+125]W\le90(t+1)W$ al usar $G\le W$.

## Control

Ejecuté [mi control](revision_diagonales_con_unitarios/prueba.py)
antes de leer el del autor. Para las piezas de doce filas obtiene
las edades directamente por distancia a todas las marcas dominantes.
Comprueba 10 080 uniones de dos piezas y 296 contactos individuales
con una marca adicional. En estos últimos solo aparecen los cambios
de dos a uno previstos. Verifica 9 000 divisiones de esquinas
para $1\le z\le5$ y 994 longitudes de franjas.

Para cuatro geometrías pequeñas, incluido el plano de Fano, suma
sobre soportes generadores $S$ las contribuciones
$z^{n-w(S)}\prod_{i\in S}(1-z^{w_i})/(1-z)^3$ a la serie. De allí
obtiene los cinco grados pertinentes y verifica los conteos de la
nota en 2 441 casos con $\delta\ge0$ y $k>0$, incluyendo 8 693 pruebas
de objetivos al variar $j$. No se pretende ensayar el umbral en esos
ejemplos.

Reproduje el registro del autor y repetí el
[registro propio](revision_diagonales_con_unitarios/prueba.log) con
la versión final. Desde el directorio de la nota, con Python 3.10 o
posterior y aserciones activas, se reproduce este último mediante

~~~sh
python3 -B revision_diagonales_con_unitarios/prueba.py | diff - revision_diagonales_con_unitarios/prueba.log
~~~
