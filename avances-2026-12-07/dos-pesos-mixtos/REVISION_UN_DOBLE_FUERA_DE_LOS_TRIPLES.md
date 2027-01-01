# Revisión independiente de Un doble fuera de la recta de los triples

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de
Alan Daitch. Dos lecturas y comprobación independiente. Ningún humano revisó
este texto. No hay prueba general.

Revisé [el texto candidato](UN_DOBLE_FUERA_DE_LOS_TRIPLES.md). No encontré
una brecha. El resultado requiere la condición sobre las dos caídas, los
pesos máximos de tres, al menos tres triples colineales y exactamente un
doble fuera de la recta de los triples.

## 1. Reducción e incidencias

Si ninguno de los tres casos de §1 se da, el orden propuesto reserva un
triple no grande para cada doble grande. Se puede gastar uno inmediatamente
después de un doble obligado en primer lugar. Los triples grandes posteriores
a ese par ya tienen un predecesor triple. Los unitarios con grupos de tres al
principio conservan los cortes que aún están en el nuevo prefijo, pues su
longitud no crece. El resto tiene saltos a lo sumo dos. En la aplicación de
Tres colas, la masa exterior al par de centros no supera $X+g'\le s$, aun si
la recta que los une tiene solo los dos centros. El traslado en dos unidades
de la pared da $U+Z\le X+g'$ en su parte. El argumento de insertar $x$
sobre el núcleo colineal que incluye al primer centro evita necesitar una
pared de un centro que está en la propia recta del núcleo.

Al tratar las parejas de unidades de masa, la pareja interna de $x$ se
repite $H$ veces más de lo esperado, dando el ajuste $2H$ para el conteo
ordenado. En $T$ se pierde una unidad por recta a través de $x$ y se
recupera una por la reducción del número de puntos. Esto da $-H$ y en
$3F_0$ resulta el ajuste $2H-6H=-4H$. Para el caso $b=g=0$ con dos grupos
de masa al menos cinco, cada grupo aporta al menos tres a $C_3-p$, lo
que justifica tanto la excepción de (1) como la mejora de §4.

## 2. Cotas uniformes y piezas

En (6), las rectas deficitarias de tres exteriores que llevan $x$ y
cruzan la recta máxima consumen dos de los $k$ puntos si $x$ está sobre
ella. Si $x$ está fuera consumen al menos uno más entre los otros $k-1$.
Ninguna de esas unidades puede reaparecer en dos rectas por $x$. En (7),
cuando el centro de peso uno o dos no está en la máxima, de los $K$
grupos hacia la máxima a lo sumo $k$ contienen a otro exterior y a lo
sumo uno más consiste solo en $x$. Los restantes dan holgura para el
descuento total. Para $s=31$ la cota (7) con $k=3$ alcanza exactamente
$2s+k+6$. En (6), el mínimo en $6\le k\le22$ se comprueba en los
extremos, y para $F$ se verifica del mismo modo en $6\le k\le14$ tras
restar $2s+k+6$. Las pendientes al aumentar $s$ son suficientes.

En las piezas de seis filas, la extensión agrega dos celdas de cada edad
por columna. Si se quita la terna, las sucesoras que se pierden salen
de una celda de edad cero o del exterior. Verifiqué las dos formas desde
el ancho mínimo hasta 64, con y sin retirada cuando se permite. Si $y$
es impar entre cinco y quince la retirada empieza con ancho cuatro y
si es par desde dieciséis empieza con ancho nueve. Los dos casos
respetan la exigencia de haber agregado al menos una columna.

En el barrido, las celdas de edad dos de cuadrados y piezas conservan
sus edades porque sus dos sucesoras están previstas o falta una en el
borde. Para la capacidad restante de dominós, el bloque de cuadrados en
dos columnas consecutivas puede partir una columna en dos intervalos.
Se pierde una plaza de dominó adicional solo si el intervalo inferior
es impar, como recoge $A_2$.

## 3. Control independiente del barrido

Escribí [el programa en C++17](revision_un_doble_fuera_de_los_triples/prueba.cpp)
y [el lanzador y controles locales](revision_un_doble_fuera_de_los_triples/prueba.py)
antes de leer el programa del autor. Se reproducen con

~~~sh
cd revision_un_doble_fuera_de_los_triples
python3 -B prueba.py | diff - prueba.log
~~~

En lugar de empezar por el corte mayor, genero las particiones de menor
a mayor, recorro los $p$ antes de las opciones y calculo $c_t$ con el
primer índice admisible y una selección disjunta del resto. Para cada
perfil recorro $y$ en orden creciente con un índice acumulado para la
condición de los $R$ mayores cortes. Omito $y$ tales que la cota de
$8D$ ya implica $D<r_0$. La capacidad de cada pieza se calcula una sola
vez para cada tablero. Para cada $y$ elimino desde el extremo superior
del intervalo de $D$ y repito las pruebas mientras quede algún valor.
Si el extremo no se cubre, lo examino con todas las etiquetas positivas
compatibles y sigo con el siguiente. Para contar las parejas finales
reconstruyo por separado las listas de grupos que contienen a $x$ y los
que lo evitan.

En el [registro](revision_un_doble_fuera_de_los_triples/prueba.log)
aparecen 4 776 251 perfiles, 4 445 281 resueltos por (5) y 330 970 para
el barrido por piezas. Estos últimos dan 47 899 002 intervalos no vacíos
con 1 351 911 341 valores de $D$ en total. Solo 146 pares $(D,y)$ contando
los perfiles por separado llegan a §5.3. Pertenecen a 57 perfiles con
1 500 etiquetados en total, contando cada etiquetado una vez por perfil.
Ninguno sobrevive. Después leí el código del autor y reproduje su registro
sin diferencias. La segunda lectura del argumento y de los controles no
cambió el dictamen.
