# Revisión independiente de Dos puntos pesados y centros de peso cuatro

29 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Dos lecturas sin objeciones** a [Formas de cuatro](FORMAS_DE_CUATRO.md).
Revisé especialmente el uso del §3 de
[Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), abreviado DC, y
las inclusiones de las dos listas. Escribí el control independiente
antes de consultar el de la nota.

## 1. Descuentos de masas

El recorte de pesos en $z$ no cambia la diferencia indicada, pues al
bajar una unidad de un punto de peso mayor que $z$ disminuyen en uno
la masa total y el exceso de cada una de sus rectas, y se pierde su
término de corrección por punto con el factor de incidencia apropiado.
Cada parte exterior por $v$ de masa truncada $t$ cuesta exactamente
$t-1+\epsilon_v$ incluso para $t=1$. La recta $pq$ tiene masa al menos
$2z-2>z$. Tras descontarla una vez, la identidad (2) resulta sumando
los dos costos de las particiones. Si no hay unitarios exteriores y
$z=5$, la derecha solo puede ser cero. Cada exterior pesa dos y ambas
particiones son discretas. Toda recta que evite los dos puntos tiene
masa a lo sumo cinco, también antes del recorte. Esto da la posición
general necesaria en el primer caso.

En el tercer caso queda un presupuesto de $s-d_p$ para las rectas que
evitan al punto pesado. Si hay dos o más partes, las parejas cruzadas
conectan los $s$ exteriores. Las rectas que reúnen al menos una pareja
cruzada toman a lo sumo un punto de cada parte. Al sumar $j-1$ se obtiene
al menos $s-1$. De existir un $j\ge3$ se gastan al menos $s+1$ unidades.
Si solo hay parejas, $d_p\le1$ y la partición pierde a lo sumo una
pareja frente al grafo completo. Queda la única parte, con el tablero
rectangular del texto.

## 2. El uso de los conos

La desigualdad (3) cuenta exactamente $s+d_p$ para las rectas exteriores
por $p$, $2D$ para los triples y $2R_1$ para los unitarios. Los demás
costos cubren $R_0$. Pasar todas las partes no triviales de los triples
a una fila es posible porque ocupan a lo sumo $2D\le s$. Se preservan
los totales por peso y tamaño. La identidad del §2 de
[Centros de pesos mixtos](CENTROS_COLINEALES_DE_PESOS_MIXTOS.md) no
necesita refinamientos para la igualdad de series.

En (4) la posible contribución de una parte larga de unitario es como
máximo $3(k-2)$ tanto si es visible como si es libre. La de un triple
no supera $2(k-1)$ y la de $p$ es estrictamente menor que $2(k-1)$.
Además la segunda desigualdad de (4) deja margen $2D+R_1$. Por tanto
el miembro inicial es estrictamente menor que $2s$ si hay alguna parte
larga visible.

No se usa el §2 de DC. En su §3 solo se necesitan las dos desigualdades
(3) de allí con $e=0$. La segunda se deduce de la primera por
$Z_i+T_i\ge2r_i+1$ en cada lado activo. Si fallaran simultáneamente
las separaciones para dos lados activos, se tendría
$f_U+f_V\le T_U+T_V-2g$ y, por el margen estricto,
$f_U+f_V>T_U+T_V+2B$. Así nunca se necesita cambiar de fila una parte.
Para el lado libre, con desborde y lado activo solo se puede tener
$g=0$ y $B+r_U+r_V=s-1$. Cada lado activo tiene una única parte larga
y se permite el traslado al vértice de $Z$ de DC. Sin lados activos
se puede llegar a $B=s$ con $g=0$. El último caso de DC cubre también
todos los anchos iguales a uno mediante dos generadores fuera de $Z=0$.

La omisión del costo de los doses es legítima. En la proyección simple
del §5 de [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md)
cada intervalo de búsqueda de un corte tiene al menos dos enteros.
Una parte de tamaño dos solo tiene un entero estrictamente interior.
No puede bloquear la ventana. Solo se necesitan conos para tamaños
de al menos tres, incluido el grupo común si corresponde.

## 3. Transiciones y controles

En las dos listas de unitarios, la resta de los mínimos de paridad de
(5) deja un número par de unos. Los doses necesarios caben y se pueden
partir para llegar a los totales originales. Las partes largas fijas
en cada lista permiten ordenar las filas por cantidad decreciente de
doses. Si una transición no es un refinamiento, al buscar el último
corte exterior hasta $j$ la pérdida máxima es dos tras $p$ y uno tras
un triple. La pérdida en masa exterior es, respectivamente, a lo sumo
cuatro y dos. Por eso el nuevo corte se encuentra en $[t,t+a]$.
Incluso si el corte exterior elegido es cero, la parte común ya tiene
masa positiva y la escalera tiene parte exterior pendiente. El cambio
de eje sigue cubriendo las capas anteriores con el corte $2g+v$.

El [control independiente](revision_formas_de_cuatro/prueba.py)
cuenta los complementos generadores por los flats propios y contrasta
5 103 instancias de (2) entre $z=3$ y $z=9$. Reconstruye el núcleo
simple por exclusión de múltiplos, su dilatación, ambas escaleras en
cada cambio de eje y las capas finales de cinco geometrías. En cada una
se verifica el cierre, la pureza y la serie. Entre las pruebas hay dos
partes no triviales de triples reunidas en una fila, dos partes largas
de unitarios repetidas, dos caras activas, el caso $B=s$ de Fano con
todos los anchos uno, 28 doses de siete emparejamientos y un desborde
con lado activo.

Reproduje ambos registros. El [registro independiente](revision_formas_de_cuatro/prueba.log)
se puede comprobar con Python 3.10 o posterior y aserciones activas.

~~~sh
cd revision_formas_de_cuatro
python3 -B prueba.py | diff - prueba.log
~~~
