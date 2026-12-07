# Cuatro puntos en una recta mixta. Dos de cada peso

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sobre [la partición en Q y T](RESULTADO.md), supongamos que cada recta mixta tiene a lo sumo dos puntos de cada color. Sean C las rectas con dos de cada color. Si
$$C\le\lfloor n/2\rfloor\lfloor m/2\rfloor,$$
vale Stanley con los dos pesos positivos arbitrarios. Esta condición adicional es automática si alguno de los dos tamaños es par. Se mantienen las dos inclusiones de caras del apartado 5 de la prueba de ternas.

## Una recta de cuatro como cuadrado

Intercambiamos los colores si hace falta para que $w\ge a$. Poné $p=\lfloor n/2\rfloor$ y $t=\lfloor m/2\rfloor$. Conservamos los símbolos H,V sólo para las rectas mixtas de tres. Por cada recta de cuatro reservamos dos columnas y dos filas contiguas, con estas rebajas de alturas, leídas con x hacia la derecha y z hacia abajo:
$$
\begin{pmatrix}w+a&a\\w&0\end{pmatrix}.
$$
Las cuatro alturas quedan iguales a la de la esquina inferior derecha. En una región de altura positiva todos sus monomios dividen la esquina máxima de esa celda intacta.

Sobre el bloque se ha retirado exactamente la región central inicial del problema de dos puntos de cada color, trasladada a la altura de la esquina inferior derecha. Si los índices iniciales son j e i, el traslado en las tres coordenadas es
$$(jw,M-(j+2)w-(i+2)a,ia).$$
Su grado suma $M-2w-2a$. Por la fórmula de soportes, la región retirada cuenta todos los soportes de al menos tres de esos cuatro puntos, pues ninguno de los dos colores alcanza tres puntos en el bloque. Son exactamente los soportes que dejan de generar al reponer la recta, incluida la elección de los cuatro. El traslado excluye todas las copias externas. Dos rectas distintas nunca descuentan el mismo soporte. Se conservan las rebajas individuales correspondientes a las ternas.

## Capacidad

Las cotas de pares ahora son
$$H+2C\le mp,\qquad V+2C\le nt,\qquad H+V+2C\le\lfloor nm/2\rfloor.$$
En la última cuenta cada terna usa dos pares mixtos y cada cuadrado usa cuatro. Las primeras dos cotas prueban la afirmación de paridad.

Distribuí C cuadrados en los p pares de columnas, con $0\le c\le t$ en cada par. Apilalos al pie de cada par. En las $l=m-2c$ filas restantes aplicá la construcción de [ternas](RESULTADO.md#3-una-distribución-que-siempre-alcanza), con h horizontales al final de la izquierda. Hay lugar total para H por la primera cota. Si m es impar, cada par tiene al menos una fila libre. Alcanzá tantos pares diferentes como sea posible con la primera horizontal de cada uno.

Cuando $h>0$ quedan $l-h$ lugares verticales en ese par. Cuando $h=0$ quedan $2\lfloor l/2\rfloor$. Una columna suelta aporta t lugares. Se obtiene la capacidad
$$\min\big\{nt-2C,\ \lfloor nm/2\rfloor-H-2C\big\}\ge V.$$
Poné las V flechas en los lugares habilitados.

## Juntas

La única rebaja mayor que w tiene su vecina derecha dentro del cuadrado, a la misma altura final. Las demás respetan el descenso horizontal por la propia cota w. Al avanzar en z, una flecha horizontal en la izquierda va seguida por otra igual o por una rebaja de $w+a$ en el primer cuadrado, salvo si termina la columna. En el cuadrado la transición interna mantiene la altura y la siguiente rebaja izquierda de w está en el borde o seguida de $w+a$. Toda otra rebaja al salir de un cuadrado es cero. Esto demuestra el cierre.

En la última fila los cuadrados sólo aportan rebajas w o cero. En la última columna sólo aportan a o cero. Las dos caras dilatadas siguen entrando. Los únicos candidatos a maximal en la zona central están en celdas intactas. Así el grado es $M-3$. La cara heredada en cada dirección se mantiene porque las alturas sólo bajaron. $\square$

## Alcance del criterio

La [prueba posterior para ambos tamaños impares](IMPARES.md) cubre el exceso y elimina la cota sobre C del teorema de este archivo.

Si los dos tamaños son impares la condición puede fallar. Tomá cinco puntos de cada color, con índices módulo cinco. Para cada índice i poné una recta con $Q_i,Q_{i+1},T_{2i},T_{2i+1}$. Los pares del mismo color son distintos. Dos rectas que comparten un punto de Q tienen pares de T disjuntos, pues los índices iniciales de esos pares difieren en dos. Completá los demás pares por rectas de dos puntos. Sale $C=5>4$ en una geometría válida. El criterio deja este patrón fuera de su alcance.

[Revisión independiente del conteo y la construcción](REVISION_CUATRO.md).

## Control completo de las dos construcciones

Se ejecutó [control.py](control.py) en la cola compartida, con un proceso, 1 GB y tope interno de 75 segundos. Enumera las celdas de las dos piezas y de la región central. [El verificador de incidencias](../h-salto/control_arco.py) comprueba el cierre, los sucesores de todos los monomios debajo del grado final y el histograma por las rectas originales. Se comprueban también las dos caras heredadas.

Pasaron **840 ideales completos**, con **1.239.203 monomios**. En 160 hay cuadrados, en 700 coexisten H y V, en 680 se agota la cuenta de pares mixtos y en 76 hay rectas monocromas de más de tres puntos. Las categorías se superponen. Incluye todas las biparticiones ordenadas no vacías del plano de Fano y del plano afín de orden tres. El resto usa otras geometrías pequeñas y sólo las particiones que cumplen las hipótesis. Se probaron además **40.937 tableros** con $1\le n,m\le13$ tomando el máximo V aritméticamente permitido por cada elección de C y H. Estos tableros comprueban las desigualdades locales, aun cuando los parámetros no provengan de una geometría.

Desde la raíz del repositorio se reproduce con

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-cuadricula -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control.py
```
