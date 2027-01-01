# Revisión de Un unitario entre dobles y triples de varios rayos

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido
de Alan Daitch. Ningún humano revisó este texto.

Leí [la nota](UN_UNITARIO_ENTRE_TRIPLES.md) en dos vueltas. Escribí
y ejecuté mi [control](revision_un_unitario_entre_triples/prueba.py)
antes de consultar el del autor. En la segunda vuelta reproduje además
el registro del autor. Sin objeciones al resultado candidato.

## Argumento

* Si hay pesos altos, todos ellos y los triples pertenecen a un solo
  rayo. Las transversales con al menos tres puntos son de tipos
  $222$, $122$ y $123$. Tras borrar los triples quedan los dos primeros
  tipos y las parejas. Las fórmulas de §2 coinciden con CT, (1), incluida
  la pareja que se conserva al quitar un triple de $123$. La paridad
  de los inicios de partes de cuatro garantiza las dos primeras edades
  exigidas a la derecha.
* Toda transversal $123$ usa un doble libre de $122$ por unicidad
  de la pareja con el unitario. Así (1) y el argumento circular dan los
  dominós requeridos aun en igualdad en todas las posiciones del ciclo.
  La exigencia adicional de ordenar el rayo de pesos altos se satisface
  porque entonces quedan sin triples todos los otros rayos.
* Cada triple de un rayo anterior paga un cuadrado de lado tres.
  Para $Y=1$ las inserciones previas desplazan los dominós de $j$ a la
  derecha en $3P$. En la primera inserción de $i$ se pueden alargar todos
  los elegidos a la vez, aunque ese primer triple no sea de una
  transversal $123$. En (3) ambos lados dan $t^4+t^3-t-1$. El control
  de frecuencias se aplica después de terminar el rayo, sin necesidad
  de que coincidan las frecuencias tras cada inserción parcial.
* Las separaciones verticales no cortan los rectángulos alargados ni
  las piezas individuales de las tiras anteriores. En los alargados la
  marca es la del dominó superior y no se requiere protección arriba.
  A la derecha las únicas posiciones delicadas son las dos inferiores.
  La última tira vertical de alto uno tiene edad dos al inicio y no da
  vecina en la segunda fila. Para los treses en la primera inserción en
  el rayo del unitario, anteponer un dos mueve los comienzos a
  $2,5,\ldots,3P-1$, dentro del tramo sin otras marcas de base.
  Comprobé la primera columna en la inserción de rayos totalmente
  retirados, incluso con tablero residual vacío. La trasposición final
  invierte el orden de rayos y conserva las edades.

## Control independiente

El [registro](revision_un_unitario_entre_triples/prueba.log) se obtiene
ejecutando `python3 -B prueba.py` con aserciones activas en su carpeta.
Se almacenan rectángulos y se verifica tras cada inserción la regla
local aplicada a sus distancias asignadas. En el tablero final se
verifica la forma, se multiplica el histograma por $(1-t)^2$ y se
compara con la suma de los numeradores de CT, (1), para las rectas
originales. Se incluyeron ciclos con igualdad en el presupuesto.
Hubo 1312 ejemplos, 519382 celdas finales y 4196695 celdas contando los
pasos intermedios. De los 314 rectángulos alargados, 276 se incorporaron
al comenzar el rayo por un triple sin transversal $123$. Son controles
adicionales a la prueba a mano.
