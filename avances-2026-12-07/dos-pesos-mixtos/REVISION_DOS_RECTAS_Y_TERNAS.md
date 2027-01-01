# Revisión independiente de Dos rectas grandes y ternas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera lectura

Revisé [Dos rectas grandes y ternas de ambos colores](DOS_RECTAS_Y_TERNAS.md) y preparé tres controles propios antes de consultar el programa del autor.

**Bloque compartido del §2.**
Sus dos capacidades cubren una carga de dos hasta la fila $u+v+1$.
El paso intermedio y el paso al segundo color conservan la masa del bloque.
El prefijo interno pierde una unidad en cada transición y el total del bloque pierde cero.
En la salida queda un uno del último color, además de los dos unos de la transición interna.
La columna auxiliar necesaria para depositar una unidad en una salida simultánea queda compensada por una posición sin usar de un bloque ordinario.
En efecto, en cualquier paso con alguna pérdida ordinaria, el último de los bloques que pierden es ordinario.
Esa unidad se elimina y una de sus posiciones de depósito ya no se necesitará.
La presencia de alguna cadena ordinaria asegura al menos un paso de ese tipo, pues su primera etiqueta necesita dos capacidades.
El orden para separar dos colores en el último intervalo de unos del bloque especial sirve también cuando el tramo inicial debe quedar a la derecha del tramo final.
La nueva columna se mantiene vacía durante el paso intermedio.
La cota en el número de columnas usadas se conserva por cada color.

**Cobertura del §3.**
Las dos cotas inferiores para $b$ son necesarias por rango de la matriz de incidencia y por los pares entre las dos rectas mayores.
Las rectas distintas de la primera dejan fuera de ella al menos su tamaño menos uno y no repiten ningún par.
Así el tercer filtro tampoco pierde geometrías.
No hace falta decidir si una lista admitida se realiza.
Las parejas añaden solo unos disponibles y no pueden empeorar la cota por color.

**Dos colores en el hueco del §4.**
Al terminar los doses de un color, se han usado a lo sumo $n-1$ unos de ese color.
Los unos que faltan quedan como saldo hasta el recorrido final por capas.
El otro color conserva toda su masa.
El máximo del hueco desciende al menos uno con cada columna de la etapa de doses y con cada capa final completa.
La división de una capa final en dos columnas de distintos colores no suma más de una columna de cada color.

**Caso a mano del §5.**
Para $n\ge19$ y $k=n-K$ entre tres y $n/2$, la diferencia entre la cota $1+k(n-k)-\binom k2$ y $2n-1$ en los extremos es $n-10$ y $(n^2-14n+16)/8$, respectivamente.
En el tercer caso, la cota $1+(K(n-K)-(K-3))/2$ también excede $2n-1$ en $K=7,n/2$.
El caso de $K\le6$ usa que las dos rectas apartadas cubren como máximo 30 pares.
Así hay un color con al menos $n-1$ unos entre las rectas restantes.
Con $u=1$, una terna restante pasa por el único punto posible fuera de la unión y determina una pareja con algún punto de la segunda recta.
No hay entonces $n-2$ ternas restantes.

Para la columna adicional, cuando $x<n-2$ se tiene $2\le f\le k\le f+x-1\le n-2$.
En el caso excepcional el último valor dos se coloca donde hay hueco por $u\ge2$.
En el caso $p=x=1$, sugerí aclarar el saldo de unidades al ampliar una de las columnas ya colocadas.
La modificación de $(0,1)$ a $(1,2)$ conserva el número de unos y añade el dos.
En cambio, si se agrupan las dos apartadas, la columna opuesta ya consume tanto el uno como el dos del color escaso.
Las dos variantes admiten el cierre del §4 y las cotas de número de columnas del §5.

## Control independiente

Los archivos están en la carpeta de la revisión.
Se compilan con aserciones activas.

~~~sh
clang++ -O3 -std=c++17 saldos.cpp -o saldos
./saldos
python3 compartidos.py
clang++ -O3 -std=c++17 exteriores.cpp -o exteriores
./exteriores
~~~

[Programa de saldos](revision_dos_rectas_y_ternas/saldos.cpp) y [registro](revision_dos_rectas_y_ternas/saldos.log).
Recorro los tamaños posibles de mayor a menor por multiplicidad.
Descuento durante la generación tanto los pares totales como el consumo de pares fuera de la recta máxima.
Cuando dos rectas máximas coinciden en tamaño, el saldo exterior exige ya que sus tamaños sumen a lo sumo $n+1$.
Al repartir colores pido que la primera clase de color reciba al menos una recta máxima y la otra clase al menos una recta de tamaño tres o más.
Represento las capacidades disponibles por un conjunto de bits.
Verifico las sumas por color y nivel y compruebo que, para cada $j$, la cantidad de capacidades solicitadas de valor al menos $j$ no exceda $n-j$.
Se obtuvieron exactamente 6 026 177 perfiles con las orientaciones indicadas, 660 compartidos y un segundo orden en 17 exteriores.

[Reconstrucción de las tablas compartidas](revision_dos_rectas_y_ternas/compartidos.py) y [registro](revision_dos_rectas_y_ternas/compartidos.log).
A partir de las cadenas emitidas por el programa anterior ensayé los dos órdenes permitidos del bloque de colores y todas las cantidades de parejas marcadas.
La posición auxiliar especial precede a los bloques ordinarios.
Compruebo la existencia de una posición ordinaria siempre vacía, los saldos de unos, los demás valores por color, las sumas por fila y por prefijo y el número de columnas usadas.
Los 1320 órdenes produjeron 15 074 tablas.

[Programa del §5](revision_dos_rectas_y_ternas/exteriores.cpp) y [registro](revision_dos_rectas_y_ternas/exteriores.log).
Para $n=19,20$ recorro $K\ge4$, $3\le M\le K$, $K+M\le n+1$, todos los números de ternas restantes admitidos por los dos saldos de pares y las cotas de $u=0,1$, y todas las multiplicidades de colores de las parejas y las ternas restantes.
Las rectas apartadas toman sus colores de manera independiente incluso si $K=M$.
Construyo cada columna y verifico los valores por color y los estados de todos los prefijos hasta alcanzar la suma final, además del límite de $n-1$ columnas por color.
No se presupone realizabilidad.
Las cuentas son acumuladas para los dos tamaños.
Resultaron 17 528 868 controles, de ellos 15 520 con $x=n-2$, 7224 con las dos apartadas agrupadas y 21 672 con una columna ampliada en el caso $p=x=1$.
Estos datos son controles del argumento a mano.

## Segunda vuelta

La aclaración de §5 sobre el uno residual quedó incorporada.
Leí el programa del autor después de completar los tres controles propios.
Su enumeración cubre todos los tamaños y saldos indicados y la verificación final comprueba las cadenas independientemente del criterio de elección de pagos.
Reproduje sus cifras por tamaño y los tres registros propios.
Sin objeciones pendientes.
