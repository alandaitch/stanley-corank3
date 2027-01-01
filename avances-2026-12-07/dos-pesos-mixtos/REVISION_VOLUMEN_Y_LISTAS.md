# Revisión de Igualdad de volúmenes y característica de Euler en todas las listas

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [VYLSX1–3](VOLUMEN_Y_LISTAS.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

La compresión de una fila sustituye en cada fibra la unión de sus partes
por un segmento de longitud igual al máximo de sus tamaños.
El volumen solo puede disminuir.
Al incrementar un peso en la fila elegida, el aumento de $V$
se acota por el volumen de la unión de las cajas proyectadas
de los productos que usan esa letra.
La compresión en las demás filas acota este volumen por el aumento de $U$.
Para una sola fila, el incremento de $V$ es a lo sumo uno
y solo ocurre si la letra está presente.
La diferencia es pues monótona incluso en presencia de pesos nulos.
La homogeneidad extiende cualquier igualdad con pesos positivos a todos los pesos.

La primera versión deducía la condición de Euler por interpolación multiafín.
Durante la revisión propuse el argumento directo por restricciones y proyección.
El autor lo incorporó en §3.
Si la diferencia es cero, permanece nula al anular letras y al comprimir filas.
En particular un producto lleno de vértices debe contener su esquina de tamaños
y ser una celda.
Al comprimir primero una fila, su nivel cero representa exactamente
la proyección que olvida esa fila.
Cualquier pérdida en ese nivel produciría una pérdida global.
La inducción se aplica a la proyección en cada restricción no vacía.
Sobre cada producto proyectado, las primeras partes posibles
son todas las partes no vacías de un mismo conjunto,
porque el complejo es inducido por sus vértices.
Su suma de signos vale uno.
Esto prueba la característica de Euler requerida.
La recíproca por [TTRGX2](TIPOS_EN_TODO_RANGO.md) es inmediata.

## Segunda lectura

Comprobé la versión breve de §3 y la replicación de §5.
En la suma de la celda replicada cada elección de $j$ copias de una letra
cambia la dimensión en $j-1$.
Tras extraer los signos originales se obtiene el factor $1-t^{a_e}$.
La misma suma sin pesos conserva Euler en todas las listas de las réplicas.

En VYLSX2, las transversales sin órdenes contradictorios identifican
las tuplas con los subconjuntos prescritos.
Dentro de cada celda las etiquetas de las filas son disjuntas.
La fórmula de §5 sigue siendo multiafín al identificar las copias por punto.
En los vértices indica si el conjunto elegido contiene alguna transversal.
Por tanto la interpolación da la serie por soportes sin usar intercambio.

Verifiqué también las ocho coloraciones de VYLSX3.
Para las cuatro posibles etiquetas de la última fila se obtienen
4, 8, 12 y 4 parejas, respectivamente.
Las tuplas corresponden una a una a las 28 ternas indicadas.
Los cuatro niveles en las cajas a peso uno tienen 12, 8, 5 y 3 puntos.
En ambos sistemas todos los conjuntos de tamaño cuatro generan.
La diferencia de numeradores del sustituto menos Fano se factoriza como
$$
      t^{n-a_5}(1-t^{a_5})
        (t^{-a_0}-t^{-a_1})(t^{-a_6}-t^{-a_3}).
$$
Así la lista fija funciona exactamente cuando se verifica al menos
una de las dos igualdades anunciadas.
La simetría de Fano permite elegir cualquier pareja.

## Controles propios

Antes de consultar el programa y registro del autor, escribí y ejecuté
[el control general](revision_volumen_y_listas/revision.py)
y [el control de Fano](revision_volumen_y_listas/fano.py).
Se usaron aserciones activas.

* El [registro general](revision_volumen_y_listas/revision.log)
  incluye todos los complejos sobre filas de tamaños $(4),(2,2),(3,2),(2,2,2)$.
  Se recorrieron 167, 48, 1608 y 15936 complejos, incluido el vacío.
  Hay igualdad de volúmenes en 16, 14, 46 y 128 casos.
  En todos coincide con Euler en todas las listas.
  Para productos de dos filas con dos letras se verificaron además
  64512 incrementos unitarios entre 21504 elecciones de productos y pesos.
* Para tres coloraciones de cinco puntos se ensayaron todos los sistemas
  sin contradicción de órdenes.
  Pasaron el volumen 4200 sistemas, incluidos 2880 sin intercambio.
  Verifiqué la fórmula por soportes en tres vectores positivos por sistema.
* El [registro de Fano](revision_volumen_y_listas/fano.log)
  reproduce todas las parejas de la tabla y las anchuras de las cajas.
  Comparé las series con ambos sistemas para los 2187 vectores
  de entradas en $\{1,2,3\}$.
  La lista coincide siempre con el sustituto.
  Coincide con Fano en 486 casos exclusivos de cada igualdad
  y en 243 casos simultáneos.
  Falla exactamente en los 972 casos restantes.

En la última vuelta comprobé el signo de la factorización incorporada,
pues se agregan $056,135$ y se eliminan $156,035$ en la suma generadora.
Verifiqué también que el programa actualizado incluye la segunda igualdad
por separado y reproduce su registro.
La prueba añadida con $(1,2,3,5,7,11,5)$ cuenta 2644 divisores.
Los resultados comunes coinciden con los del autor.
Revisión favorable. Los controles no intervienen en las pruebas.
