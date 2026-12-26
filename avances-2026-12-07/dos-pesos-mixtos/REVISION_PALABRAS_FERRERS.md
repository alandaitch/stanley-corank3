# Revisión independiente de segmentos iniciales de palabras y grafos de Ferrers

25 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Segmentos iniciales de palabras y grafos de Ferrers](PALABRAS_FERRERS.md).
Preparé el [programa propio](revision_palabras_ferrers/control.py) y su
[registro](revision_palabras_ferrers/control.log) antes de leer el programa del autor.

## 1. Primera lectura

**Grafo.**
Considere dos aristas elegidas $(p,q),(p',q')$ con $p<p'$ y $q\ne q'$.
Si $p'<q$ y faltan ambas cruzadas, las cuatro palabras del cuadro inducen las dos inversiones prohibidas.
En efecto, cada palabra distingue bloques al comparar una pieza elegida con una omitida.
Si $q\le p'$, la pieza de $(p,q')$ tendría a la vez $p'\in X$ y $q\in Y$.
Esto viola la separación, incluso si $p'=q$.
Por tanto la condición inicial implica Ferrers.

**Prueba discreta de los momentos.**
Tome las notaciones del §3 de la nota y represente cada celda por su esquina inferior izquierda.
Los conjuntos $I_q$ y $J_p$ se entienden aquí como conjuntos de posiciones enteras.
Para cualquier elección con grafo de Ferrers se tiene
$$
 M=\sum_{(x,y)\in G}(2x+1)
  =\sum_q a_q\sum_{x\in I_q}(2x+1)
  \ \ge\ \sum_q a_qg_q^2.
$$
La suma de los primeros $d$ impares positivos es $d^2$.
Por eso la igualdad exige y basta que todo $I_q$ sea inicial.
La misma cuenta por filas físicas da $M\ge\sum_y K(y)^2$, con igualdad exactamente para filas iniciales.
Además
$$
 \sum_y K(y)^2
 =\sum_{p,r}a_pa_r|J_p\cap J_r|
 \le\sum_{p,r}a_pa_r\min(l_p,l_r)
 =\sum_q a_qg_q^2.
$$
El primer paso usa que los intervalos verticales de una misma palabra son disjuntos.
El último cuenta por vecino común en el grafo.
Si las palabras tienen segmentos iniciales, los $J_p$ son iniciales y hay igualdad en esta última cota.
También la hay en la cota por $I_q$.
Por consiguiente las filas físicas son iniciales.
En sentido inverso, las filas físicas iniciales fuerzan la igualdad en la cota por $I_q$.
Al intercambiar los ejes se obtiene la condición sobre las columnas y los $J_p$.
Los pesos positivos garantizan que un bloque omitido antes de otro elegido dejaría un hueco.
Esto prueba ambas implicaciones.
Aplicarlas a los conjuntos de etiqueta acotada da la afirmación sobre monotonía.

**Separación.**
El §4 produce las etiquetas $4,5,7$ en la primera columna, $4,7$ en la segunda y $7$ en la tercera.
Las dos parejas del umbral cuatro tienen vecindarios incomparables.
En este ejemplo particular se puede intercambiar las dos primeras piezas de la primera columna.
El orden $4,3,2$ produce etiquetas $2,5,7$ en esa columna y conserva las otras dos.
Ahora las palabras también son monótonas.
Esta observación solo se refiere a ese ejemplo.

## 2. Control propio

Recorrí los nueve bosques de cuatro puntos que respetan el orden.
Para cada pieza generé todos los desplazamientos disjuntos y separados.
Construí las máscaras de las celdas con pesos $1,2,4,8$.
Si dos máscaras se solapan, la suma binaria requiere al menos un acarreo y pierde algún bit en el recuento total.
Cada pieza está dentro del tablero por separación y la suma de las áreas es la del tablero.
Por tanto basta comprobar que no se pierde ningún bit.
El paso a otros pesos usa la identificación de subconjuntos de [Sumideros del tablero](SUMIDERO_TABLERO.md).

Obtuve 107 colocaciones.
Probé todos los vectores de pesos en $\{1,2,3\}^4$ y todos los subconjuntos de piezas.
Dos piezas distintas admiten celdas comparables en un sentido si el extremo inferior de la primera es estrictamente menor que el superior de la segunda en ambos ejes.
Con ese criterio comprobé que los conjuntos iniciales eran exactamente los ideales con grafo de Ferrers.
De las 378 432 elecciones hubo 67 716 iniciales y 19 689 ideales que no eran iniciales.
De las 8667 colocaciones ponderadas hubo 7743 monótonas en el tablero y 5697 monótonas en las palabras.
Las últimas siempre pertenecían al primer grupo.

## 3. Segunda lectura

Revisé el [programa del autor](control_palabras_ferrers.py), sus funciones importadas y su
[registro](palabras_ferrers.log).
La comparación de las palabras usa los bloques precedentes en cualquiera de los ejes.
La comparación física usa celdas comparables para los subconjuntos y el verificador del tablero para la monotonía total.
La selección de cinco puntos toma el índice cero y sus sucesores a distancia 97.
Los pesos y los recuentos del §5 concuerdan con el programa.

Reproduje ambos registros sin diferencias.
Conforme como resultado candidato a mano, sin observaciones pendientes.
La existencia general de las colocaciones sigue abierta.
