# Dos cambios consecutivos en orugas con exceso de la clase pesada

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Conservamos el marco de [Cambios de orientación](ORUGAS_LIBRES_B_CAMBIO.md), en adelante CO. Se tiene $b>c=2n+1$, ambos tamaños impares, y en la parte activa quedan $2n+3,2n+1$ letras de $B,C$. Llamemos especial a un progenitor $x$ que cumpla las tres primeras condiciones de CO, §1. Es decir, tiene una o más hojas, todas de entrada $B$, y tiene un hijo interior $y$ de entrada $C$ que emite al menos una arista $C$.

**Teorema.** Se puede reemplazar la condición de CO sobre cada progenitor especial por una condición solo sobre los pares de progenitores especiales consecutivos $x,y$ del camino. En cada uno de esos pares basta que alguna hoja $v$ de $x$ cumpla (1) abajo. En particular no se requiere condición alguna cuando nunca hay dos especiales consecutivos. No se prohíben saturaciones.

Sean $j$ el índice de $v$, $k$ el de $y$, y $u$ el número de ternas de $v$ con dos $B$. Escribimos
$$
 t=\max(0,u-(b-c-2)/2),\quad
 d=n+1-\lceil j/2\rceil-t,\quad
 a=\lfloor j/2\rfloor+d-\mathbf1_{\{j\text{ par y }d>0\}} .
$$
La condición es
$$
 a\ge\lfloor k/2\rfloor .                                      \tag{1}
$$
Aquí $t$ es el número de parejas $L$ que deben dejarse en la parte activa tras ocupar la cola en lo posible. De las restantes parejas potenciales se abren $d$. En efecto, tras las mixtas y la reserva $B$ de la hoja admitiríamos $n+1-\lceil j/2\rceil$ parejas. Así $d\ge0$. El criterio sirve siempre que $j\ge k$. También sirve bajo la condición de CO, porque $k\le2n-1$ por las dos aristas de marca $C$ en $y$ y si $t\le1$ se tiene $a\ge n-1$.

## 2. La última hoja

Solo hay que cambiar el paso del patrón $f$ por una hoja para invertir la orientación en CO, §3. De nuevo ponemos a $v$ como última hoja antes de $y$, tomándola arbitrariamente si no se exige (1). Usamos estas palabras $D$ con reserva $B$ derecha.

| Caso | Palabra $D$ |
|---|---|
| $j$ par, $d=0$ | $CL X^j (SL)^{t-1} B$ |
| $j$ par, $d>0$, $t=0$ | $B X^j (BSB)^{d-1} BCB$ |
| $j$ par, $d>0$, $t>0$ | $B X^j (BSB)^{d-1} BSCL (SL)^{t-1} B$ |
| $j$ impar | $B X^{j-1} (BSB)^d X (SL)^t B$ |

Se cuentan $2n+3,2n+1$ letras, con $j$ mixtas y exactamente $t$ parejas $L$ cerradas. En la primera fila $t\ge1$. Queda una $C$ individual para $j$ par y ninguna para $j$ impar. Se abren las $S$ sobrantes.

Verificamos el signo $+$ desde $f$. En $CL X^j$ se conserva la longitud 1, se avanza una desde la 2 y se recorren las mixtas por cortes impares de valor 1. El valor en el último de estos cortes se da en residuo 3. Cada $SL$ que sigue desde ese residuo recorre $0,-1,0,1$, tal como en $f$. Desde $BX^{2l}$ se continúa en residuo 1 de valor 1. Los tramos $BSB$ subsiguientes recorren $2,1,0,1$, como en CO. En $BSCL$ se recorren $2,1,0,-1,0,1$. Cuando se omite un corte de una pura se toma el siguiente, con diferencia de una unidad de exceso. El último $X$ de la fila impar llega al residuo 3 con valor 1. En los finales $BCB$ y $B$ se llega al valor 2 como en CO.

Resumimos las propiedades de los cortes de $D$ que usaremos. Son válidas manteniendo cerradas las $t$ parejas $L$ reales y aun abriendo todas las $S$.

- En residuo 1 los valores son $-1$ o $1$. En las longitudes $4i+1$ con $1\le i\le a$, si hay corte vale $1$. En la primera fila esto sigue de $X^j$. En las dos siguientes se suma el recorrido de las $d-1$ copias de $BSB$, y en la última el de las $d$ copias.
- En residuo 2 los cortes presentes valen 2, pues las $L$ de las partes con valor intermedio 0 siguen cerradas.
- En residuo 3 todos los cortes valen 1. En residuo 0 los interiores valen 0 y el final vale 2.

## 3. Dos especiales consecutivos

Supongamos que $y$ es especial. Por tanto también emite aristas $B$. Si $k$ es impar hay al menos dos $B$ libres, por la paridad. Escribimos $h=n-\lceil k/2\rceil$. En la fila del hijo $y$, con reserva $C$ derecha, ponemos
$$
 Y=\begin{cases}
 BLC X^k C(LS)^{h-1}LC & k\text{ par},\\
 BB X^k C(LS)^h LC & k\text{ impar}.
 \end{cases}
$$
Para $k$ par se tiene $h\ge1$. Hay las tres $C$ individuales exigidas por las incidencias y la paridad en el primer caso y dos en el segundo. Las $B$ individuales son una y dos respectivamente. Se dejaron las máximas puras compatibles con esas disponibilidades. Se abren las sobrantes.

El patrón de $Y$ es exactamente el reflejado $r$ de CO. En efecto el prefijo $BLC$ o $BB$ termina en longitud par con valor 2 y sigue la racha $X^k$. Esta termina en un múltiplo de cuatro y la letra $C$ lleva al valor 1. Desde allí se siguen $LS$ y el final $LC$. Los valores internos por residuos $0,1,2,3$ son $2,1,2,3$.

Desde $D$ se llega con $+$. Los cortes de residuo 2 valen 2 y alcanzan 2 a igual longitud o el 3 siguiente. Los de residuo 3 valen 1 y alcanzan 3 a igual longitud o el 2 siguiente. Desde cada múltiplo interno de cuatro se pasa de 0 a 2 o al 1 siguiente. En residuo 1 se conserva la longitud si está disponible. Las únicas longitudes de residuo 1 que faltan en $Y$ son $4i+1$ con $1\le i\le\lfloor k/2\rfloor$, dentro del tramo de mixtas. Por (1), si allí había corte en $D$ valía $1$ y puede avanzar a $2$.

Al invertir la orientación tras $Y$, el progenitor está en el patrón $f$. Se puede repetir el procedimiento si vuelve a hacer falta.

## 4. Cuando el siguiente progenitor no es especial

Ahora no se exige (1), y $y$ podría carecer de $B$ libre. Se usan las palabras siguientes.
$$
 Y=\begin{cases}
 B X^k(LS)^h LC & k\text{ par},\\
 XLC X^{k-1}(LS)^h LC & k\text{ impar y }D\text{ comienza con }C,\\
 LC X^k(LS)^h LC & k\text{ impar y }D\text{ comienza con }B.
 \end{cases}
$$
Para $k$ par se deja una $B$ individual. Hay $h\ge1$ parejas $S$ posibles, de las que se abre al menos una porque son necesarias tres $C$ libres. Para $k$ impar hay dos $C$ individuales y todas las $B$ fuera de las mixtas están en parejas antes de abrir las sobrantes.

Las palabras, con las puras abiertas, tienen los mismos valores que $r$ salvo que algunos cortes de residuo 3 valen 1 y el corte de longitud 2 puede valer 0 en la segunda palabra. Se comprueba recorriendo las mixtas, que dan valor 1 en longitudes impares salvo el primer $X$ de la segunda palabra. En las dos últimas palabras el bloque $LC$ previo a las mixtas restantes termina con valor 1.

Para entrar con $+$ desde $D$ se usa la regla del §3. Los cambios en residuo 3 admiten tanto la llegada desde 1 en esa longitud como la llegada desde 2 en la anterior. El valor 0 en longitud 2 de la segunda palabra no perjudica, pues $D$ empieza por $CL$ y no tiene corte en longitud 2. La longitud 1 de $D$ llega a ese valor 0. En la primera palabra están todas las longitudes de residuo 1. En la segunda falta solo la primera y en la tercera también falta solo la primera, que en ese caso recibe desde $1$ hacia $2$.

No siempre se obtiene el patrón $f$ tras invertir la orientación. Sin embargo $y$ tiene un hijo de marca $C$ y, como no es especial, el recorrido de ML desde patrón $f$ empieza por un hijo de marca $C$, incluido el caso del adelanto de ML, §5. Antes de invertir, eso equivale a salir de $Y$ a derecha con signo $+$ hacia la inversa de una palabra de reserva $C$ inicial de CO, §2. Esa inversa sigue $r$ y tiene el corte de longitud 2 porque empieza por $L$. Todo corte que siga $r$ en $Y$ usa la regla del mismo patrón. Desde un valor 1 en residuo 3 se llega al 3 en la misma longitud o al 2 siguiente. Desde el valor 0 en longitud 2 se llega a 2 en la misma longitud. El bloque final de $Y$ tiene la masa $\gamma$ que se necesita para el cierre. Tras esta primera salida ya se recupera la construcción ordinaria.

En ambos casos la transición desde $D$ conserva al progenitor $x$ a derecha y cambia su reserva $B$ por $C$ con signo $+$. En las salidas se libera el cierre anterior. Los aislados, las raíces, los demás pasos y la cola se mantienen como en CO. Por las mismas ventanas y la realización de las filas se obtiene la serie y la pureza. $\square$

El [control de marcas libres](control_orugas_libres.py) realiza 3416 comparaciones locales en $n=0,1,2$, incluidas las tablas de ML, el caso con exceso de $C$, las palabras de CO y las dos ramas para $Y$. Es un control auxiliar de los signos y los patrones. Las pruebas no dependen de ese cálculo.

[Revisión independiente](REVISION_ORUGAS_LIBRES_B_DOS.md) y [registro](control_orugas_libres.log).
