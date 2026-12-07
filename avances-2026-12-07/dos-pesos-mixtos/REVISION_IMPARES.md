# Revisión del exceso de cuadrados con ambos tamaños impares

7 de diciembre de 2026. Codex, instancia distinta de la autora de la propuesta. Ningún humano revisó este texto.

**Dictamen.** La modificación de la cuadrícula funciona si el ideal unitario del color menor T contiene las esquinas indicadas abajo. Esto incluye T uniforme de rango tres. La cota global de desperdicio propuesta por la instancia autora garantiza el segundo criterio de D′ en todos los casos requeridos.

Usamos la notación de [CUATRO](CUATRO.md). Sean $n=2p+1$, $m=2t+1$ y $C=pt+r$ con $r>0$. Las cotas de pares dan $H+2r\le p$, $V+2r\le t$. Cada cuadrado determina una recta de dos puntos en T, distinta de las demás. En particular T tiene rango tres porque $m\ge5$ y hay al menos dos rectas distintas de tamaño dos.

## Disposición y serie

En la columna cero se ponen V rebajas verticales alternadas, cada una con su sucesora intacta. En las otras columnas se hacen p parejas consecutivas. La fila cero lleva $H+2r$ rebajas horizontales en izquierdas distintas. En las filas 1 a $2t$ se apilan t cuadrados por pareja. Sólo en la última pareja reemplazamos $(w,0)$ por $(w+a,a)$ en las filas $2,4,\dots,2r$.

Una rebaja de tamaño d descuenta la serie $Y^{M-w-a-d}[w][a][d]$ con M la masa total. Cada reemplazo agrega una rebaja $w+a$ y una a, y quita una w. Junto con dos horizontales adicionales en la fila cero, la variación neta es una rebaja de cada tamaño $w+a,a,w$. Así se obtienen exactamente r cuadrados adicionales sin cambiar las cuentas H y V requeridas.

## Juntas y pureza

En la última pareja las dos alturas finales de cada fila son iguales. En las filas 1 a $2r+1$ ambas alturas bajan a cada paso en a, y de $2r+1$ a $2r+2$ se mantienen. Esta última fila existe porque $2r\le t$. El salto desde la fila cero también es decreciente, incluso si hay horizontal. Las demás juntas conservan el argumento de CUATRO. La fila final sigue intacta o con rebaja w y la columna final sólo admite rebajas cero o a. Siguen entrando los dos ideales dilatados.

En las filas 1 a $2r$ de la última pareja las celdas izquierdas avanzan una columna. Las derechas pueden requerir un sucesor fuera de la cuadrícula. Para cada i de ese intervalo la esquina que se debe cubrir en $x=W$ tiene coordenadas
$$y=(m-2-i)a-1,\qquad z=(i+1)a-1.$$
Por dilatación basta que el ideal unitario de T contenga
$$(0,m-3-i,i),\qquad 1\le i\le2r.$$
Esto cubre toda la pared derecha por divisibilidad. Las demás celdas rebajadas tienen el testigo interior habitual. El ideal uniforme contiene todas estas esquinas porque su grado es $m-3$ y comprende todos los monomios hasta ese grado.

## Dos orientaciones de D′

En [D′, apartado 4](../../continuacion-2026-11-27/informe.md), tomando x como eje de pisos, basta que la composición del primer piso admita los cortes $2,3,\dots,2r+1$ leídos desde z. Se logra con $2r+1$ unidades sueltas, o con un ladrillo de tamaño dos seguido por $2r-1$ unidades. Se completa en cualquier orden, pues $m-1>2r+1$.

También se puede poner z como eje de pisos. Sea K el máximo de una recta de T y $k=m-K$. Si $k\ge2r+1$ y en todos los pisos $1\le s\le2r+1$ queda al menos una unidad suelta, se coloca una al extremo que da $x=0$ y $y=m-s-2$. Se conserva al pasar de piso. Si hay pérdidas se conserva por la regla de cortes de D′. Si no las hay y se debe quitar una unidad, hay otra disponible porque el piso siguiente aún tiene una. De este modo los pisos $s=i+1$ tienen las esquinas pedidas. Para comprobar la condición basta restar de $m-s$ el número de etiquetas de valor al menos s, contando doble el nivel uno.

## Por qué siempre funciona la segunda orientación

Si la recta máxima tiene dos puntos, $k=2t-1\ge 2r+1$ y todos los pisos tienen sólo unidades. Para una recta máxima de al menos tres puntos, cada pareja de T que participa en un cuadrado tiene algún punto fuera de la recta máxima de T. Cada punto de T participa en a lo sumo p cuadrados por disjunción de las parejas de Q. Por ello $kp\ge C=pt+r$, de donde $k\ge t+1\ge2r+1$. Si $J=0$ en D′ todos los pisos sólo tienen unidades. Supongamos $J>0$ y pongamos $q=J+1$. Se tiene $q\le\min(K-1,k)\le t$ y $k\le2t-q$. El número b de rectas secundarias de T es al menos $q^2+1$ por el lema 1 de D′. También es al menos $pt+r+1$ porque las C rectas de dos puntos son secundarias y hay otra secundaria de al menos tres puntos.

Denotemos por U el desperdicio total de D′. En el [lema 2](../../continuacion-2026-11-27/informe.md) la suma de las diferencias de ofertas de los dos primeros lugares cuesta hasta $\lfloor k/2\rfloor$. Los demás cargos recaen en reservas anteriores. Numeremos las reservas desde uno, contando ambos retiros de la salida doble. Son a lo sumo $J+1$. Cada cargo a la reserva l usa una fila distinta estrictamente mayor. Antes de la primera ronda posterior en la que quedan a lo sumo tantos largos mayores como niveles activos, sólo hay cargos de salidas posteriores. Si esa ronda empieza con $z'$ reservas y $p'$ niveles, hubo hasta $z'-l$ de esos cargos y quedan hasta $p'$ filas mayores. Se tiene $z'+p'\le J$ porque la salida doble termina el proceso. Si nunca llega esa ronda, sólo cargan reservas posteriores, a lo sumo $J+1-l$, incluidas las de la misma ronda. Por consiguiente
$$U\le\lfloor k/2\rfloor+\binom{J+1}{2}\le t-q+q^2/2.$$

Al terminar, el área libre vale $b-U$. Para $t=2r$, usando $p\ge2r=t$ y que $q-q^2/2$ decrece desde uno, obtenemos $b-U\ge t^2/2+r+1>2r^2+r$. Para $t\ge2r+1$, el mínimo de $\max(pt+r,q^2)-q^2/2+q$ sobre los reales $q\ge1$ está en $q=\sqrt{pt+r}$. Por tanto
$$b-U\ge(r-1)t+1+r/2+\sqrt{2rt+r}>2r^2+r.$$
La última desigualdad sigue poniendo $t=2r+1$ y usando $\sqrt{4r^2+3r}>2r$.

Si no quedase una fila libre de longitud al menos $2r+1$, el área libre sería a lo sumo $1+\cdots+2r=2r^2+r$, pues las longitudes inferiores al tope aparecen una sola vez. La fila libre garantizada aporta una unidad suelta en cada piso hasta $2r+1$. Esto da todas las esquinas requeridas. $\square$
