# Revisión de Ordenar cada base y comprobar únicamente un punto adicional

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [ORDBX1](ORDEN_DE_LAS_BASES.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

Verifiqué ambos sentidos para matroides sin lazos de todo rango positivo,
incluidas clases paralelas. Uso [ICOLX3–4](INDEPENDENCIA_DE_COLORACIONES.md)
y [TTRGX1–2](TIPOS_EN_TODO_RANGO.md).

Para la necesidad, las coloraciones prescriben una sola biyección por base.
En efecto, la discrepancia en una base común daría un ciclo de cambios.
ICOLX3 sirve en cada soporte para recuperar todas las celdas inducidas.
El grafo local coincide con la restricción a los $r+1$ puntos,
pues entonces solo hay celdas de dimensiones cero y uno.
La aciclicidad de TTRGX1 implica la conexión.

Para la suficiencia revisé los pasos siguientes.

* Las relaciones de intercambio entre dos símbolos de bases generan
  el núcleo de la presentación de $I$.
  En cada multigrado, todas las bases del soporte se conectan
  mediante intercambios dentro de ese soporte.
  La conexión local descompone cada relación en diferencias
  que levantan a $J$ con el mismo color en los puntos intercambiados.
  Por ello la presentación de $J/DJ$ ya contiene todas las relaciones de $I$.
  No puede contener más porque el mapa natural a $I$ es sobreyectivo
  y lleva cada generador a su monomio.
* La nulidad de $\operatorname{Tor}_1$ obtenida de esa presentación
  basta para la regularidad.
  Separar la última forma da una multiplicación sobreyectiva en la
  primera homología de Koszul de las restantes.
  Como la forma aumenta el grado y los grados están acotados inferiormente,
  la homología es nula.
  El mismo cono da inyectividad tras dividir por las formas anteriores.
  La inducción incluye la sucesión vacía en rango uno.
  La regularidad anula los grupos superiores y conserva la resolución.
  Al identificar variables, todas las entradas permanecen en el ideal
  maximal graduado, incluyendo las que se anulan.
  De este modo se suman los Betti sin cancelaciones.
* En un multigrado de puntos sin cuadrados, los levantamientos contienen
  exactamente una copia por punto presente.
  La fórmula de Koszul del §4 corresponde al complejo reducido,
  con índice desplazado una unidad.
  Para $J$ el grupo superior de cada levantamiento tiene dimensión uno
  precisamente cuando están todas las transversales.
  En dimensión positiva se propaga un coeficiente no nulo por caras
  de codimensión uno de la esfera completa.
  En dimensión cero se necesitan los dos vértices.
  En dimensión menos uno se necesita la cara vacía.
  Para $I$ la dimensión correspondiente es $T(S)$ por el dual restringido.
  Esto justifica el recuento de celdas por soporte.
* El paso de aciclicidad del §5 usa un punto original del color alcanzado
  antes de retornar por primera vez.
  Ese punto existe porque al alcanzar por primera vez un color
  todavía conserva sus puntos originales y recibe uno más.
  En el tramo cerrado, elegir los puntos cambiados y completar
  con los colores exteriores produce dos órdenes distintos de la misma base.
  Queda excluido todo ciclo celular en dimensión máxima.
  La inducción por el nervio de los borrados y la extensión a listas
  de TTRGX1 requieren solo ese paso y la cuenta anterior.
* Para extender una celda al añadir $p$, el nervio del §5 es el complejo
  de independientes del borrado de $p$ en el dual de la restricción.
  El rango es $d+1$ porque $p$ no es lazo en la matroide original.
  Así la unión $L$ tiene homología reducida nula en grado $d-1$,
  incluso cuando $d=0$, donde basta que $L$ sea no vacío.
  El grupo relativo en grado $d$ se anula.
  Al no haber celdas relativas de grado inferior,
  el borde sobre las de soporte $S$ es sobreyectivo.
  Cada una es entonces cara de alguna del soporte aumentado.
* En la expansión paralela, $r+1$ copias que generan usan al menos $r$
  puntos originales. Si son solo $r$, exactamente uno aparece dos veces
  y las dos elecciones de esa copia coinciden en los demás colores.
  Si son $r+1$, se reutiliza el grafo original.
  Los productos replicados dan el complejo inducido por la extensión
  de las celdas originales. Se puede aplicar TTRGX2 en la expansión.

## Segunda lectura y controles

La nueva redacción de §4 mantiene el argumento del join.
Comprobé también el §6 y el funcionamiento del programa del autor
después de terminar mi [control](revision_orden_de_las_bases/revision.py).
El recorrido del autor usa códigos de Prüfer y propaga dominios de órdenes.
Los límites de soluciones indicados se distinguen de los recuentos completos.

En mi control enumeré árboles locales por subconjuntos de aristas.
Fijé el orden de la primera base y transporté sus colores por intercambios.
Para cada solución calculé todas las celdas de cada soporte por separado.
Verifiqué $T(S)$ por suma alternada y que todas las celdas se prolongan.
Comprobé la compatibilidad de las coloraciones globales
y el numerador de la unión por inclusión y exclusión
para un vector de pesos positivos por matroide.

El [registro](revision_orden_de_las_bases/revision.log) reúne 2136 órdenes,
20851 soportes contados con multiplicidad y 36270 celdas.
Incluye siete uniformes de rangos uno a cinco,
dos ejemplos de rango tres con ternas
y dos con parejas paralelas.
Hay 560 órdenes normalizados en $U_{3,5}$ y 1296 en $U_{5,6}$.
Los recuentos coinciden con los del autor en los casos comunes.
No repetí las búsquedas de Fano y sus coextensiones.
Los controles no se usan para probar la equivalencia.

Revisión favorable de ORDBX1.
