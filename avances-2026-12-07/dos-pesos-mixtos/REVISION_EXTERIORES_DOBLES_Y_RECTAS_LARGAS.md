# Revisión de Tres caídas, una recta larga y exteriores de peso dos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura independiente

Revisé [el argumento](EXTERIORES_DOBLES_Y_RECTAS_LARGAS.md). Fuera de
$A_0$ no hay rectas de masa cuatro con un triple. Una recta de masa
impar distinta de $A_0$ encuentra la recta en un punto de peso impar,
así que los cortes impares no proceden ni de triples ni de unitarios.
Cada aporte a $X$ viene de una recta con un unitario y al menos tres
dobles, de ahí $2X\le K$. Al pasar de la fórmula de $\xi$ de
[Reserva](RESERVA_DE_EDADES.md), §2, a la de $\psi$ hay que quitar
$2F$, lo que da el término $-X$ en $2\psi$. La misma deducción sirve
con $j$ cortes de tamaño uno sin omitir. En efecto las identidades
de los coeficientes no cambian y la extensión del tablero añade el
área $G+p+3q$.

Si hay triples, las rectas distintas de $A_0$ por ellos cuentan una
vez los cortes correspondientes. Así $2F_3=tK-(K-\delta-g-R_*)$
y la fórmula de $P$ del §3 resulta por sustitución. Con un corte
impar de tamaño al menos tres, además de las $g$ rectas de corte
uno se cuenta al menos otra en $D_0$. Esto garantiza los dos treses.
Si no hay triples, con $k\ge1$, la única obstrucción a la elección
de $G$ sería que $2k+\delta<3$ con $g$ impar. Esto obliga a que
$K=1$ como en el texto. La cota sobre $F$ usa $u\ge3$ después
de aplicar Tres colas a las otras cantidades.

## 2. Segunda lectura y recuento

La suma de anchos impares de la tercera lista es par porque también
lo son $K$ y $j$. Con $a=3<b$ se toman $2b\bmod3$ barras,
quedando un múltiplo de tres no negativo. Si el último rectángulo
es de cuatro por siete, caben dos barras verticales de dos por tres
sobre el rectángulo de cuatro por cuatro. Este caso excluye la
transición de tres a otro impar mayor. Las marcas individuales solo
aparecen en la versión sin triples. Cualquier dos convertido a uno
no puede acortar la edad de otra celda de edad a lo sumo dos. Así
$F_*$ no aumenta. Además es no negativo porque los unos tienen
que estar a la izquierda o debajo de marcas de la propia parte
superior.

En el borde superior de los bloques inferiores hay edades a lo sumo
dos protegidas por las edades positivas de la fila inferior de la
parte superior. Esa fila está en el primer rectángulo de alto al
menos seis. Los dominós de la base nunca necesitan protección.
Verifiqué las seis opciones inferiores incluida la de
[Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md) con
$\xi=4$, $F=1$ y $\psi=2$. Al fijar el área, los treses y $F$,
el cambio pendiente en $\psi$ es múltiplo de cuatro. Las cotas de
bloques dan más de los necesarios. No encontré objeciones pendientes.

## 3. Control

Escribí el [programa independiente](revision_exteriores_dobles_y_rectas_largas/prueba.py)
antes de abrir el código del autor. Desde su carpeta se reproduce
el [registro](revision_exteriores_dobles_y_rectas_largas/prueba.log)
con Python 3 y las aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Para anchos pares de 12 a 20 se probaron particiones con huecos y
todas las opciones que conservan un número par de cortes uno en la
versión sin triples. Son 19 316 tableros con 8 827 625 celdas y
3 482 barras especiales. En estos ensayos las marcas individuales
no causaron cambios de edad. Se contrastó además la elección sin
triples en 691 790 casos con el menor $k$ permitido por las
desigualdades utilizadas, hasta ancho 200. Son datos de control sin
papel en la prueba. Luego reproduje el registro del autor, que
incluye el cálculo de los parámetros a partir de geometrías.
