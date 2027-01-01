# Revisión independiente del cruce de franjas

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [CRUCE_HUECOS](CRUCE_HUECOS.md) junto con los estados, el relleno y las reservas de [VIAJE_HUECOS](VIAJE_HUECOS.md). La prueba es a mano.

## 1. Recursos iniciales

Cuando hay tres perfiles incomparables, $L\ge4$. El umbral en $n$ da
$$
 F/n\ge28\sqrt{L+2}>64+(15/56)\sqrt{L+2}\ge64+15L^2/n.
$$
Si se supone directamente (1), de $\binom n2\ge15L^2$ se sigue $n>5L$. Hay lugar para el inicio y las dos primeras longitudes nuevas. Para $L\ge4$, $\binom n2/(L+2)>6L$ ya con $n\ge5L+1$. Por eso una clase ganadora de centros con $t\ge1$ tiene al menos tres centros. Alcanzan sus doses para la primera columna. Los demás casos de reservas no usaban el umbral anterior de $n$, salvo por la disponibilidad de columnas libres y la longitud inicial.

## 2. Verificación de los cruces

La operación ordinaria sobre huecos $a<b$ con $t$ doses y $s$ unos requiere $s>b-a$ y que el menor destino quede por encima de la reserva. En efecto los nuevos huecos $c=b-t-s$, $d=a-t$ cumplen $c<d\le a<b$. La diferencia de los dos estados da intervalos de unos, doses y unos de longitudes $s-(b-a),t,b-a$. Esta cuenta no exige $t\le s$. Por eso sigue valiendo si parte de los unos del centro se emplea en un tramo bajo.

- En §3.1, cerrado $a$, el destino $p$ del otro hueco está disponible si $0<p<b$, incluso si era $a$. Antes del redondeo el coste es a lo sumo $2a+1$. Se pierden a lo sumo cuatro unidades al redondear. En la columna siguiente los primeros $p$ unos y el movimiento ordinario sobre $e,f$ quedan separados porque $f-x+p>p$.
- En §3.2 el primer destino es al menos seis. El segundo supera al primero aun con la corrección adicional. Si $u=1$ antes de corregir, $g=s-1$ y necesariamente $s\ge3$ por $a>14$ y $a-t\le9$. La distancia corregida es positiva. Con los nombres nuevos es válido $t\ge a$. Al cerrar los dos huecos se usan $a$ doses y $b-a$ unos. Quedan al menos dos unos y los destinos altos son $f-x+b$ y $e-t+a$, ambos mayores que $b$.
- En §3.3, después del desplazamiento $D\ge6$ y $C=D-u\le0$. Sustituir dos huecos por $D$ añade un uno en $i\le D$, un dos en $D<i\le a$ y un uno en $a<i\le b$. Son $t$ doses y $D+g$ unos. Los $-C$ unos restantes van en $e+C<i\le e$, con $e+C>b$. Si no queda centro, cerrar $D$ cuesta a lo sumo $L$. Si queda otro, al pasar a $D'$ el nuevo salto alto tiene diferencia $s'-u-1+D-D'$. Es al menos uno por $s'\ge s$ y la corrección cuando $g=1$. El destino inferior de ese salto sigue por encima de $D'$ porque $f>t'+s'$.

En cada columna de centro se suman contribuciones con soportes disjuntos. Solo se exige el estado al final de esa columna. Los movimientos auxiliares con unos sí terminan individualmente en estados válidos. Nunca se consume una posición de $E$.

## 3. Cierre

Hay menos de $n/2$ cruces, incluso si uno consume dos centros. Su coste total en unos es a lo sumo $33n/2+L\le17n$. La reserva inicial y este coste caben en $U\ge F/3$. Si $m=n-1$ sin terminar de colocar los centros, la suma de longitudes ausentes es a lo sumo $2n+7$. Solo el coste libre pendiente ya la supera, lo que contradice la identidad de costes. Esto justifica la existencia de $e,f$ en cada cruce.

Al acabar, únicamente el primer par de huecos puede tener distancia superior a uno. Resulta $2\sum a\ge F-5L^2-18n\ge2F/3$. Cada capacidad es al menos cinco. Si $E=\{1,2\}$ y se necesitan al menos tres doses, las sumas de los intervalos permitidos cubren desde tres hasta la capacidad total, pues la suma de dos intervalos empieza en seis y el mayor de los dos extremos superiores es al menos cinco. Las otras reservas dejan todos los valores disponibles o ya recibieron todos los doses. Los unos se ajustan por el coste total. Se obtiene (P) con los extremos necesarios para las reinserciones de VIAJE_HUECOS.
