# Dos exteriores livianos en los extremos de la pila virtual

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sean R en posición general, con m exteriores ordinarios de peso A y dos excepciones x,y. Sean X,Y los soportes de sus parejas con ordinarios, y U la columna de su pareja entre sí. Cada soporte tiene tamaño m. Las parejas sin anfitrión pueden usar columnas nulas separadas. Escribo `p_j` para la cantidad de parejas de ordinarios asignada a la columna j. Las hipótesis sobre X,Y,U se pueden verificar por cualquier reasignación que mantenga las cuentas de parejas de cada peso de base. Usamos la [identidad de Tutte](../virtual-extension/APLICACION.md) y el [lema de la fila inicial prescrita](../virtual-extension/RESULTADO.md).

## Una excepción al principio y otra al final

**Proposición.** Si `y≤A`, `p_j=0` sobre `Y∪{U}` y `|X∩Y|≤1`, hay pila virtual de un eje para todo peso de L. Se borra primero x, luego los ordinarios y finalmente y. No se requiere una cota para x.

La parte delantera de la tabla contiene la sucesión de fichas A. Su primera fila (pivote x) tiene soporte X. Las inferiores tienen `m−1,…,0` fichas y las cargas inferiores prescritas son `p_j`. Si `X∩Y` es vacío, ordená todas sus columnas por el lema de fila inicial, excluyendo Y y U.

Si hay una columna común, usala como última marca de la primera fila de la tabla A. Se puede prescribir esa posición porque tiene carga inferior cero. En la demostración por huecos, cada marca salvo la última se asigna al hueco de su derecha. Cada hueco recibe una marca y la diferencia de cargas queda acotada por `⌊m/2⌋`. Se prosigue con el reparto codicioso de las otras columnas, el flujo y el suavizado. Con m=1 la tabla inferior es vacía y esta convención es inmediata. La marca común queda al principio de la parte trasera y no recibe fichas A en ninguna fila posterior.

Detrás de las columnas delanteras poné todas las de Y, con la común primero si existe. Poné U al final. En la fila de x la ficha y está en U. En cada fila de ordinario, esa ficha visita de derecha a izquierda una columna de Y que todavía no usó. Así el aporte de y a la diferencia de prefijos es 0 o `−y`. Cuando cambia, ya se han recorrido todas las fichas A de ambas filas, incluida la marca común en la primera transición. La diferencia en ese tramo es `A−y∈[0,A]`. En los otros prefijos basta el entrelazado de la tabla A. La última transición, que borra y, pierde su única ficha y usa una ventana y. Se conservaron las cuotas de las parejas AA, x–ordinario, y–ordinario y xy. ∎

## Ambas excepciones al final

**Proposición.** Si `x,y≤A` y `p_j=0` sobre `X∪Y∪{U}`, hay pila virtual de un eje para todo peso de L. Cuando `X≠Y`, la construcción borra los ordinarios y luego la excepción más pesada, seguida de la otra. Si `X=Y`, sirve el caso de soportes iguales de [DOS](../virtual-extension/DOS.md), que borra las excepciones primero y no pide una cota de sus pesos respecto de A.

Supongamos `X≠Y`. Numerá las excepciones de forma que `x≥y`. En el bloque delantero distribuí las fichas A en filas de longitud `m−1,…,0`, con cargas `p_j` y entrelazado unicolor. El argumento de flujo de la tabla prescrita, sin primera fila fija, da una realización, y el suavizado la entrelaza. No se usan columnas del bloque trasero.

En el bloque trasero poné en este orden `Y∖X`, `X∩Y` y `X∖Y`, con orden interno arbitrario. Las fichas x e y visitan en cada fila una columna de su soporte, de derecha a izquierda. Si `r=|X∖Y|>0`, la visita de x a las columnas comunes se retrasa r filas respecto de la visita de y. En particular, durante cualquier transición, el nuevo lugar de x queda a la derecha o en el mismo límite que el lugar anterior de y. Los intervalos de movimiento no se solapan. Las dos fichas no coinciden en una fila.

Después del bloque delantero, la diferencia de las fichas A ya es A. Mover las fichas livianas resta a ese valor como máximo una de sus masas en cada prefijo, porque los intervalos son disjuntos. Esto da `[0,A]` en todas las transiciones entre ordinarios. Poné U entre las posiciones de las dos excepciones en la última fila ordinaria. Al borrar x, la ficha y se muda a U. Si y se mueve a la derecha el tramo intermedio da diferencia y. Si se mueve a la izquierda da `x−y`. En ambos casos, fuera de ese tramo da cero o x. La última transición quita y con ventana y. Las cuentas de parejas se conservan. ∎

## Restricciones al fijar los extremos

Si se borran primero dos excepciones livianas consecutivas, la diferencia de un prefijo es `A·s+y[U∈P]`, donde `s=|X∩P|−|Y∩P|`. Con `y<A`, pertenecer a `[0,y]` fuerza `s=0`. Por tanto X e Y deben ser iguales, aun dejando libre el orden de columnas. Con pesos livianos iguales y masas distintas en L, esto exige cuota mixta par en cada anfitrión.

Con dos livianos iguales B, cualquier transición con pivote siguiente B conserva el soporte A si `A>2B`: antes del primer B hay a lo sumo dos fichas B y después una, así que una diferencia A no cabe en la ventana B cerca de un extremo. En una transición entre los dos B, la sola ficha B que desaparece hace suficiente la condición `A>B`. Si ambos B son los últimos, la columna U debe quedar entre las dos columnas livianas de la última fila A. El prefijo antes de la primera no puede perder la ficha de U y el prefijo que ya contó ambas no puede conservar diferencia `2B`.

Estos enunciados son condiciones sobre la tabla virtual con un orden común de columnas. Para pesos de L con sumas de subconjuntos separadas se trasladan al modelo con testigos libres por el argumento del Lema N.

## Órdenes libres para 4+2

`pivotes_libres.py` asigna las palabras de pivotes, las celdas y las cuotas por columna. Comprueba cada modelo `sat` mediante sus conteos y sus diferencias de prefijo. Para pesos A=10 y B=1 se tomaron los 286 perfiles distintos de `rl6/general.ok.xz`. Con todos los A primero resultaron 285 `sat` y un `unsat`, representado por `abcdedebffcggah`. Con B en ambos extremos resultaron 256 `sat` y 30 `unsat`. Con orden libre resultaron 279 `sat` y siete `unknown`. El control libre usó 600 ms por consulta. Estos estados describen la tabla virtual planteada, cuyo uso es suficiente para el vector h. Los casos `unknown` quedan abiertos para esta tabla.

`control_livianos.py --casos 32 --tope 55` verificó el ideal completo para 16 casos con una excepción en cada extremo y 16 con ambas al final. Hubo 321.752 monomios, con 15 casos por enumeración de soportes y 17 por resta exacta de rectas. La tabla unicolor se resolvió por factibilidad SMT. El registro está en [dos_livianos.log](dos_livianos.log).
