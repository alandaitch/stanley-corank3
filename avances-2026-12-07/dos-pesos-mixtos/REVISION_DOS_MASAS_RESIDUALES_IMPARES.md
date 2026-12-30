# Revisión de Dos masas residuales impares

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

[Nota revisada](DOS_MASAS_RESIDUALES_IMPARES.md),
[programa independiente](revision_dos_masas_residuales_impares/prueba.py)
y [registro](revision_dos_masas_residuales_impares/prueba.log).

## 1. Comprobación de la prueba

Seguí los §§1–6 y comprobé las hipótesis de los usos de RU, MI,
CE, EP y TC en la notación de la nota. La masa del grupo final
en el orden interior puede elegirse acumulando términos pequeños
si el grupo de un solo rayo no existe. Al retirar un posible
término mayor que la mitad aún queda masa suficiente por la
hipótesis exterior. Así la cota $X_R\ge40$ se mantiene incluso
con $b=3$. Un solo rayo del grupo final tiene masa al menos ocho
si se eligió ese orden con un grupo unitario. Cuando el grupo se
forma por acumulación hay masa al menos catorce y los términos
no superan seis. En particular un activo de altura menor que
ocho en ese grupo va después del primer activo del grupo.

Los casos de capacidad impar usan MI si la capacidad llega a tres.
La capacidad libre uno en la última columna se cubre por elección
del orden. Los intercambios y desplazamientos de CE no requieren
tomar esa unidad. Cuando una vertical anterior tiene menos de tres
filas y se necesita apartar un comienzo horizontal, se dispone de
una parte corta por $u=2$ en la situación nueva. Las compensaciones
aisladas en el grupo par final pueden reservar seis treses de la
horizontal antes del tramo residual. De tener que proteger una
altura $Y-4$ en el caso del fragmento superior de altura uno, la
cota $4f_j\le Y-3$ impide que empiece allí un rectángulo de altura
cuatro. La reserva de la segunda columna de I es prescindible si
no hay petición de una horizontal, pues no se cambia la edad uno
de la primera columna al partir su dominó vecino.

En el §3, con una sola columna con pedidos, el conteo de parejas
para $n=3,5,7,9$ da los mínimos $3,5,7,9$ de sueltas, usando la
paridad y la unicidad de una transversal de cinco unitarios en el
caso $n=7$. Con dos columnas de rayos de masa uno el intercambio
de seis unidades cabe si hay dos treses en la vertical y menos
de diez en la horizontal. Incluso tras reservar un uno quedan al
menos doce unidades cortas en la horizontal. Esto da las cotas
de pedidos usadas en el texto. Para $u\le12$ cada columna usa
a lo sumo una suelta y las alturas tienen paridad opuesta.
Para $u\ge14$ verifiqué las dos cotas según el máximo de
unitarios fuera de los rayos impares. En una transversal con
$h$ unitarios hay a lo sumo $h-1$ parejas del rayo elegido con
los restantes y $\lfloor h/2\rfloor\ge(h-1)/2$.

En el orden interior con $u=2$ los rayos impares son ambos de
masa uno. La inserción sin unidad en cada uno produce una
transversal $123$ que da una $12$ residual en el otro. De ahí
$a_i\ge1$. Si $v=2$ y $d$ es impar, $Y$ es par y $Y\le d-1$,
que compensa las dos unidades de diferencia en la cota para $B$.
Las demás ramas de incidencia encajan en TC y RU.

En la segunda lectura pedí contar las posibles opciones I antes
de distribuir los rectángulos de altura tres, como ya hacía el
programa del autor. La opción efectiva puede depender de si se
ocupa la primera pareja del rayo. Usar todas las candidatas da
una cota previa, y por cada candidata se pueden contar las 28
partes residuales de tamaño tres de la correspondiente excepción.
Las que se resuelvan por la opción simple liberan espacio.
Comprobé esta precisión en los §§4–5 corregidos por el autor.
Después del cambio no encontré brechas.

En el §5 la pérdida de $3G$ por omitir tramos y la de $10G$ para
los rectángulos de altura cuatro dejan capacidad por $A\ge85G/2$.
Al redondear para la ganancia en altura tres se pierden a lo sumo
$4G$ adicionales en el orden interior y $5G$ en el final porque
los extremos admisibles del primero son pares. Al descontar las
protecciones se mantienen $6\sum w_j\ge6\beta$ y
$12\sum\lfloor w_j/2\rfloor\ge3G$. Así se realiza la ganancia por
parejas de rectángulos de altura tres sin pedir protección a las
columnas aisladas.

## 2. Contrastes auxiliares

Preparé el programa propio antes de consultar el del autor. Usa
Python 3 sin bibliotecas externas.

* Comparé las excepciones de la tabla de CE con las sumas de
  subconjuntos para 2 563 149 repartos de masas de 85 a 120
  entre dos capacidades al menos dos, excluyendo dos impares.
  Se hallaron 1 206 excepciones y se verificaron los tamaños y
  residuos de sus compensaciones.
* En 4 170 ensayos de ambos órdenes se comprobaron las pérdidas y
  las capacidades para alturas tres y cuatro. Son perfiles de
  dimensiones, sin exigir que se realicen por incidencias.
* Construí 68 geometrías con dos rayos pares de $a,b$ dobles y
  dos rayos con un unitario y un triple cada uno. Usé
  $42\le b\le75$ y $a\in\{b,b+1\}$. Una transversal $1122$ usa
  ambos unitarios. Las $122$ se crean emparejando dobles con dos
  desplazamientos distintos, y se agrega una $123$ para cada triple.
  Los pares restantes se completan por separado. Se comprueba que no
  se repitan pares entre rayos. Se tiene $B=L$, y hace falta toda
  la ganancia $\beta/2$ en cuadrados. Coloqué las piezas residuales,
  inserté los dos triples y comprobé las edades y sus histogramas
  contra las transversales, con 1 093 916 celdas finales.

El programa original reprodujo también su registro. Las dos series
de controles son auxiliares y la prueba utiliza las desigualdades
generales.
