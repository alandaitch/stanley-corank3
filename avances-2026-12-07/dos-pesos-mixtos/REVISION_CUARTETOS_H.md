# Revisión de la pared con rayos de cuatro

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [CUARTETOS_H](CUARTETOS_H.md) con los tableros de [TERNAS_H](TERNAS_H.md). Se heredan los cálculos de H. Esta lectura controla la deducción de las paredes y los cambios de los algoritmos. No repite esos cálculos.

## 1. Valores tres y dos en la torre

La recta final de la pila es un rayo de $p$ o una exterior de tamaño al menos cinco. Ninguna coincide con uno de los rayos de $q$ de tres o cuatro puntos fuera de la común. Por disjunción de estos últimos, $k\ge3l+2m$. Con $d=0$ vale la convención de columna final vacía de DOS_BORDES. En particular no hace falta quitar una de las ternas o de los cuartetos.

Cuando $L=k$ los descensos completos sirven por grado de las partes extremas. Si $L<k$, los primeros $t$ descensos dejan $l-t$ valores tres y $m+l-t$ valores dos. Si queda algún tres, la meseta empieza en $4t+1>T$. Termina en $l+3t\le L$. Para $T\ge2$ la cota $3\lceil T/4\rceil\le T+1$ se comprueba por residuos módulo cuatro. Para $T=1$ basta $a\ge3$ salvo el caso especial. Un tres seguido de dos no es esquina deficiente.

Cuando $P<k$, los $r$ descensos desde dos aseguran que las repeticiones de dos, si quedan, empiecen después de $L$. El último dos cae a más tardar en $m+2l+2(t+r)$. Para $a>0$ se usa $2(t+r)\le2\lceil a/3\rceil\le a+1$. Si $a=0$ tenemos $t=r=0$. El número de pares disponibles permite bajar a cero y terminar con descensos de longitud dos y ceros sueltos.

Con $T=1,a=2,l\ge2$, los treses empiezan tras el par inicial y terminan en $L$. El par inicial consume a lo sumo un par necesario para los doses. Cuando $P=k$, agrupar los dos primeros doses ahorra exactamente ese par. Se tienen $m+l\ge2$ y $k\ge L+2$ aun con $l=2,m=0$. Para $P<k$ basta agrupar todos los doses. Cuando $l=1$ se usa el descenso completo desde tres. Los doses posteriores empiezan en cinco, por encima de $L=3$.

Toda esquina deficiente de valor tres tiene una repetición posterior en la zona hasta $L$, por lo que aparece antes del último piso y su parte extrema de tamaño tres no agota el piso. Para el dos basta la masa mínima de tres. Esto da las dos condiciones de proyección. El final de tamaño $d$ de $q$ garantiza el extremo de la arista si $d>0$. El final primero o cuarto de $p$ no la excede por $d\le g_4$.

## 2. Tablero con una cadena forzada y prefijo dos

En el ordinario con final de al menos tres, las primeras ofertas regulares en niveles uno y dos son $k$ por $f_j\ge k-(j+1-g_f)^+$. En el transformado todos los niveles iniciales tienen oferta $k$. Cada salida paga su pedido exacto en la etiqueta. Esto justifica las primeras etiquetas de §3. Las rectas ordinarias distintas de los $l+m$ rayos dan demandas estrictamente decrecientes mientras son positivas. Así se satisfacen los márgenes del lema de la torre.

Si $D_2\ge k$ y $R_2-k<l$, entonces $D_3<k$. Para el coste se aplica el argumento de [CUATRO_BORDES, §3](CUATRO_BORDES.md), con segundo y tercer rayo $B,C$. El coste regular por huecos es a lo sumo $\max(C-1,2C-6)$. Descontar $(C-2)^++(C-3)^+$ de las salidas y filas finales deja como máximo una unidad adicional sobre $J(B-1)$. Para $A=1$ no hay huecos y esa unidad cubre el margen perdido. Las reservas cuestan $2(J-2)+1$. Se obtiene el presupuesto $c+JB+J-2$.

Los $J-2$ pedidos que salen en la primera ronda son distintos y menores que $k$. Los $\min(J-2,A-2)$ mayores se pueden cubrir con otras tantas filas consecutivas bajo $k$ si $B\ge2$. La asignación por menor fila suficiente no utiliza más filas máximas. Cuando $f_0>f_1$ queda a lo sumo una copia de $k$. Antes de la primera de esas rondas quedan entonces a lo sumo $k-B+3-\min(J,B)$ filas. Para $B=1$ la cota $2c\le k$ es aún más fuerte. Esto da (2).

Si $A\ge M$, en el transformado los pares perdidos hacia la final cuestan a lo sumo $k$ y $K\ge J+3$. Así se tiene $k(J+1)<3e$ también allí. Al sustituir el mínimo admisible de $e$ en la comparación con (2), las dos cotas para ese mínimo se cruzan en $B=J+1$. Hasta ahí la diferencia del lado derecho de (2) menos $3e/(J+1)$ no aumenta. Después tiene pendiente $5-3(J+2)/(J+1)>0$. En el cruce se compara $4J+6$ con $3(J+2)$.

Si $A<M$, de la cuenta de pares se resta el aporte del rayo $A$ a $D_2$ y se usa $D_2\le k+l-z_3-1$. Como $l\le k/3$ y $K\ge J+2$, se obtiene la cota de §4 con denominador $J-1/3$. Es estricta para $J=2$ porque $K\ge5$. En $e=J(J+1)+B$ el caso peor es $B=J+1$. La diferencia $7(J-2)/3$ y la estricta para $J=2$ dan $k<2J+5$. La cota entera es la necesaria.

## 3. Modificación de la primera cadena

En (3) las únicas etiquetas reducidas frente al tope usual pueden estar en los niveles $K-3,K-2$. Se usan $k-1,k-2$ si esos niveles sobreviven. Entonces se retiraron como pagos máximos las primeras $K-4$ etiquetas con duplicación de la primera. Quedan exactamente tres copias de $k$. Una fila especial de largo $k-2$ implica que también es especial la de largo $k-1$.

Las etiquetas regulares que siguen activas han pagado al menos $k-i$ y la diferencia de pagos adyacentes es a lo sumo uno. Son las condiciones de la [prueba de vida](REVISION_CREDITO_VIDA.md) para empezar la segunda ronda con sus créditos. Hay al menos $a+1$ filas de largo al menos $k-a$ porque se retiraron $I+1\le K-1$. De ahí se obtiene $u_3\ge k-3$ si procede. Con las tres filas máximas disponibles y el crédito cuatro resulta $u_2=u_1=k$ en un prefijo de al menos dos. Si el prefijo es de uno, ese pago también es $k$. Esto prueba (4).

Para la cuenta de cargos, si hay fallo, la segunda ronda tuvo un prefijo regular positivo. Las dos primeras filas de largo $k$ se pagan entonces sin desperdicio. Se puede usar su coste real cero en lugar de la cota por ofertas auxiliares. Si la tercera se paga regularmente tampoco desperdicia nada. Queda a lo sumo una copia que pueda cargar las filas especiales. Ninguna longitud inferior a $k$ disponible tras la primera ronda supera una fila especial. Los cargos adicionales son a lo sumo dos incluyendo los pendientes. La primera ronda fue exacta y cada reserva ordinaria representa un nivel terminado. El resto de la cuenta del Lema 2 de D′ conserva su validez. El promedio de $(I+1)^2+1$ y $k+K-1$ supera $\lfloor k/2\rfloor+\binom I2+I+2$ porque $K\ge5$.

## 4. Control de los dos extremos

En la torre original de $p$ todo valor de al menos $K-2$ exige $A\ge K-1$. En la parte alta su última posición es a lo sumo $n-A-(K-2)\le k-2$. En la baja quedan al menos $K-2$ pasos de descenso tras ese valor y rige la misma cota. Los dos posibles acortamientos de la cadena no perjudican ni la inclusión ni la coincidencia en esquinas deficientes.

Para $q$ se tiene $L\ge l$. Si $L<k$ y $T>0$, la activación del tercer nivel exige $R_3-k\ge-1$, luego $\beta_3\ge7$ por incidencia. Los $l$ rayos aportan aparte a $\beta_2$. Como $c_2-c_3\le1$, se obtiene $L-T\ge l+6$. Para el primer nivel, una única secundaria larga adicional a los rayos dejaría al menos dos puntos de cada cuarteto fuera de ella y de la final. Se tendría $R_2<k$. Por tanto $\beta_1\ge m+l+2$. Si $P<k$, la diferencia $c_1-c_2\le1$ da $P-L\ge m+l+1$. Son suficientes para la torre de §2. Así quedan las dos paredes y la arista exigidas, bajo las hipótesis del enunciado.
