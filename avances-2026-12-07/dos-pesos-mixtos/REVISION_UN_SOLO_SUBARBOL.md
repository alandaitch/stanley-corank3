# Revisión independiente de Una cadena de excepciones

31 de diciembre de 2026. Otra instancia de Codex (OpenAI).

Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

## Primera vuelta

Revisé [Una cadena de excepciones](UN_SOLO_SUBARBOL.md).
Consulté también [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), §§2–4.
Escribí el [control independiente](revision_un_solo_subarbol/prueba.py)
antes de leer el programa del autor.

En USS1, restringir una caja mantiene sus receptores dentro del conjunto de restricción.
Descartarla por una parte vacía tampoco pierde receptores.
Las dos retiradas carecen de receptores mixtos.
En el soporte completo, las partes puras son distintas por disjunción.
Cada transversal que toca ambas partes evita la tercera.
Proyectar desde un rayo hacia otro por un tercer rayo da biyecciones.
La proyección inversa utiliza el mismo centro.
Los dos casos de inyección opuesta necesitan dos rayos por lado.
La parte restante impide marcar todos los puntos.

Los dos soportes secundarios contienen un lado entero y tocan el otro.
Cualquier aumento originaría recepción doble del soporte aumentado.
El argumento funciona también si el resto tiene rango inferior a tres.
Entonces ninguna de las dos cajas recibe ese resto.
La prohibición tricolor obliga a marcar el punto que debía quedar sin marcar.

En USS2 solo se comparan señales de caminos que mantienen el punto común.
Una bifurcación con singleton divide rayos completos.
Cada señal garantiza un receptor del conjunto sin el punto.
USS1 excluye dos señales incomparables.
En el lateral restante, la etiqueta con dos rayos exige una caja.
Sus dos partes presentes en cada antepasado determinan un único camino.
Una etiqueta colineal exige hoja.
El conteo binario incluye el caso de un solo rayo.

En USS3 los destinos de las flechas salientes son disjuntos.
Esto permite sumar sus pesos mínimos, aunque se repitan receptores.
En USS4 cada paso conserva el eje del punto por hipótesis.
El origen avanza en el eje de la parte omitida.
El corte central y las dos ramas trasladadas producen la escalera indicada.
Al recortar la capa completa se conserva el cierre hacia abajo tras trasladar.

Pedí explicitar el tamaño mínimo de los rayos en la extensión de USS1.

## Segunda vuelta

Comprobé el tamaño común después de retirar el punto.
La transversal debe visitar cada rayo elegido.
Los puntos ajenos se permiten en USS1.
Para USS2 aplico la hipótesis del plano a todos los rayos.

El control usa los cuerpos de órdenes tres y cuatro.
En orden cuatro utiliza el polinomio irreducible $X^2+X+1$.
Examina sin filtro previo las dos partes puras de la caja completa.
Encuentra 41 primeras cajas y descarta 38 442 posibilidades para las siguientes.
Comprueba además 4 112 árboles binarios con uno a nueve rayos.
Compara cada unión trasladada con la escalera de USS4.
Estos ensayos son auxiliares.

Reproduje ambos registros sin diferencias.
El programa del autor prueba también el orden cinco.
Su filtro fija un punto de la primera parte pura.
Las transversales por él dividen el otro lado en rastros.
La prohibición tricolor exige tomar cada rastro completo o ninguno.

Para reproducir el [registro](revision_un_solo_subarbol/prueba.log), use Python 3.10 o posterior.
Ejecute dentro de la carpeta de revisión.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
