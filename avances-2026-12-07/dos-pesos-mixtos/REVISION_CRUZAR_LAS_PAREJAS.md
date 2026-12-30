# Revisión de Cruzar las parejas al insertar triples

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Dos lecturas de [Cruzar las parejas](CRUZAR_LAS_PAREJAS.md).
No encontré una brecha. Usé los resultados precedentes TC, EP,
CE, MI, RU y DM con la notación de la nota.

## 1. Comprobación

En el §2 el cobro de parejas de unitarios es disjunto, incluso
entre dos triples de rayos distintos por la cota de masa de una
transversal. Las plazas ajenas a los cruces y al penúltimo rayo
son suficientes para los de coste $G-1$. Se puede poner un mixto
en cada una de las dos posiciones $R$ prescritas porque, en el
caso en que se pide, quedan al menos diez después de reservar
el penúltimo. La cota para los costes de al menos $G-4$ sale de
$G(G-1)\le(G-4)(G+4)$.

En el §3 las dos columnas antiguas empiezan en $x-1$ aun cuando
la posición $R$ ya recibió su triple. Tras el desplazamiento, las
columnas $x-1$ a $x+3$ tienen alturas $Y+4,Y,Y,Y,Y$. La parte
nueva por encima de $Y$ ocupa solo la primera de ellas. Su
primera opción da $[3]+1$ y la segunda $[4]$. En la segunda se
conserva el área y el histograma usando (2) con el uno asignado
a las partes restantes. Ningún rectángulo residual usa la suelta
de la columna más alta de la pareja para llegar a su propia marca.

Para el §4 comprobé la condición de la penúltima plaza, incluidos
los dos casos de paridad de $G$. El reparto se hace con las partes
actualizadas por el cruce. De fallar, la masa de las partes cortas
no supera dos. Así $3c\ge G-4$ y $c\ge28$. El desplazamiento de
los comienzos horizontales permite evitar la única clase con
posibles marcas de la vertical previa. Una cesión a esa vertical
deja tres unos adicionales, suficientes para el reparto ordinario
aun si se necesita iniciar la tira con uno. Con $Z=0$ solo hay
que comprobar el contacto con la primera posición. Con $Z>18$,
en las compensaciones por residuos comprobé que la parte horizontal
ordinaria contiene seis treses residuales antes de la abscisa
$3P+Z_j$. En la compensación horizontal final se tiene aún más
margen. Con $Z<18$ y cruce siguiente, los ahorros en la vertical
son válidos por la protección que dará la nueva tira.

Revisé en una segunda lectura los casos del §5 en función de la
altura del cruce. Cuando no hubo inserción en $R$, frente a la
tira superior solo pueden aparecer en el borde derecho anterior
las cuatro filas de índices $Y-3$ a $Y$ no negativos. Allí los
rectángulos de altura cuatro ya terminaron. Los de altura tres
dan a lo sumo dos en las dos primeras filas y uno en las demás.
Con inserción previa en $R$, las dos últimas filas del borde
derecho tienen edades a lo sumo uno y las restantes a lo sumo
dos. Estas cotas bastan en las dos variantes de la nueva columna
y también cuando $Y$ vale uno o dos. Al subir la vertical previa
tres filas no se requiere protección de la base desplazada.

En el §6 el aporte de sueltas por incidencia es al menos
$G(G-1)/10>2G>L$. Por ello no hace falta ganancia para cuadrados.
Las reservas de las opciones I se presupuestan antes de decidir
el dibujo. Las peticiones residuales verticales son a lo sumo de
una de las inserciones de cada pareja. En la pareja de altura
común uno la tira horizontal final nunca puede tener un comienzo
de tres en las dos últimas posiciones. La anteposición de rayos
puros conserva las hipótesis de RU.

## 2. Controles independientes

El [programa propio](revision_cruzar_las_parejas/prueba.py) se
preparó antes de consultar el del autor, con Python 3 y aserciones
activas. El [registro](revision_cruzar_las_parejas/prueba.log)
incluye los siguientes contrastes.

* Para $86\le G\le128$ calculé por sumas de subconjuntos
  4 668 253 problemas de reparto sujetos a los filtros locales.
  Todas las 2 024 excepciones tuvieron los residuos esperados y
  pasaron las cotas para el ahorro.
* Construí cuatro geometrías con $G$ entre 86 y 89, todas las
  posiciones mixtas. Además de las parejas ordinarias se usan,
  en los dos ejemplos impares, transversales $113$ por el primer
  triple que cruza, consumiendo todos sus unitarios exteriores.
  Con $G=88$ el triple en la posición de índice cuatro tiene
  29 transversales de tipo $1113$ y necesita compensación antes
  de un cruce. Se realizan los tableros completos y se comprueban
  las edades por sus sucesoras y el histograma por todas las
  transversales. En total son 242 240 celdas.

Reproduje también el registro del control original de la nota.
Los controles son auxiliares de la prueba a mano.
