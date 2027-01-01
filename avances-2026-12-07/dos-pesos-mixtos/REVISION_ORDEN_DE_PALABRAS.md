# Revisión independiente de Orden simultáneo de las palabras

25 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Orden simultáneo](ORDEN_DE_PALABRAS.md) sin leer el código del autor.
La prueba candidata es a mano y usa un resultado externo en dimensión dos.

**Orden de las piezas.**
Para un producto de casillas válidas, la prueba de [Sumideros](SUMIDERO_TABLERO.md) permite refinar los órdenes internos de cada pieza.
Se debe conservar un mismo orden de su primera parte en cada columna de la segunda y recíprocamente.
El sumidero dentro de la pieza reconocida no cambia de pieza por esos desempates.
Al completar la cuadrícula con las parejas inválidas, toda subcuadrícula con alguna de ellas tiene sumidero en el par de índices extremos.
El único otro posible sería una casilla válida de fila y columna enteramente válidas en la restricción.
Si fuera sumidero, las inclusiones de la pieza correspondiente obligarían a que el producto entero fuera de casillas válidas.

Comprobé el [teorema 3 de Gärtner, Morris y Rüst](https://people.inf.ethz.ch/gaertner/subdir/texts/own_work/ipco.pdf#page=6).
Es aplicable porque hay dos factores completos y se comprobó el sumidero único en todos los subproductos.
Su conclusión de aciclicidad no se transfiere automáticamente al identificar piezas.
El §3 resuelve ese paso.
En un ciclo simple de piezas se podrían fijar simultáneamente los dos últimos índices de cada una, usando los de la casilla elegida para salir de la pieza.
Así cada comparación testigo desembocaría en otra tras a lo sumo dos comparaciones internas.
El recorrido dirigido cerrado contradice la aciclicidad.

**Recortes y etiquetas.**
En un recorte con letras enteras, las parejas pendientes de cada letra seleccionada son exactamente las de la dirección opuesta que quedan del otro lado del vértice.
La palabra inversa da los conjuntos de bloques anteriores por resta.
La ejecución sin la regla de máximos vale para todos los pesos, por lo que identifica una colocación universal.
En la dirección inversa los hijos se leen antes que el padre en la extracción, por disjunción de $U,V$.
El argumento con cuatro letras del §4 es válido.
Las dos aristas pendientes sin ninguna de sus cruzadas violarían la propiedad de Ferrers después de la extracción, porque la lista restante seguiría siendo inicial en cada palabra.
Esto fuerza que los tramos de la pieza sean vecinos.
Los empates entre etiquetas se resuelven por extensión lineal de las palabras.
Si se quita la condición de máximo, sigue funcionando el argumento de tramos.
La prueba local de contactos cuenta cada desigualdad necesaria cuando se retira la pieza inferior o izquierda.

## 2. Programa independiente

Escribí mi [programa](revision_orden_de_palabras/revisar_palabras.py) y generé el [registro](revision_orden_de_palabras/revisar_palabras.log) antes de consultar el programa revisado.
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_orden_de_palabras/revisar_palabras.py
~~~

Generé las geometrías etiquetadas añadiendo rectas largas sin repetir ninguna pareja.
El programa recorre las ejecuciones con letras indivisibles **sin pedir máximos**.
Conserva para cada horizontal el conjunto de verticales pendientes.
Los conjuntos iguales identifican un tramo horizontal.
La diferencia de dos conjuntos sucesivos recupera el tramo vertical intermedio.
Las parejas ya cruzadas en la recta común de dos letras identifican los dos bloques actuales.
Se consideran todos los intercambios válidos y se eliminan las repeticiones por el conjunto de registros $(P,Q,U,V)$.

Para cada conjunto final reconstruí las palabras por tamaño de los subconjuntos de los extremos.
Verifiqué su orden común eliminando fuentes del grafo de precedencias.
Probé la monotonía geométrica por contactos directos.
Cuando los pesos dan etiquetas crecientes en las palabras, ejecuté nuevamente las extracciones, ahora sobre las letras explícitas y con máximos.
Usé el orden de los índices y los tres vectores de pesos de la nota.

| Puntos | Casos | Monótonos por contactos | Monótonos por palabras |
|---|---:|---:|---:|
| 3 | 9 | 9 | 9 |
| 4 | 321 | 274 | 211 |
| 5 | 47196 | 30187 | 11306 |

## 3. Segunda vuelta

Leí el §6 y su programa.
Verifiqué el refinamiento en la cuadrícula completada, la formación de los hijos y los contactos en cada recorte.
El programa del autor parte de los recubrimientos del control anterior.
Mi programa parte de las ejecuciones sin máximos.
Las cifras comparables coinciden.
Reproduje ambos registros.
No quedan observaciones pendientes.
