# Revisión independiente de Recorte por esquinas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta a mano

Revisé los §§1–4 de [Recorte por esquinas](RECORTE_ESQUINAS.md).
El §1 permite tableros ideales finitos y rectángulos enteros arbitrarios.

Un recorte admisible conserva un ideal.
Ninguna celda que quede puede dominar una celda retirada.
La etiqueta máxima tampoco aumenta al achicar el tablero.
Luego las extracciones sucesivas dan la monotonía exigida.

Para la vuelta inversa tomé las piezas de etiqueta máxima $M$.
Cada esquina de esas piezas es necesariamente maximal en el tablero.
Una celda estrictamente mayor exigiría una etiqueta mayor.
En el orden de abscisas finales crecen las abscisas y decrecen las ordenadas.

Suponga que una pieza $R$ termina en $(u,v)$ y empieza en $(x,y)$.
Un contacto derecho exige otra pieza máxima, con ordenada final mayor que $y$.
La sucesora $S$ de $R$ tiene entonces ordenada final $v'$ con $y<v'<v$.
El intervalo horizontal de $S$ en la fila $v'-1$ empieza después de $R$.
Una separación positiva dejaría la celda $(u,v'-1)$ entre ambas piezas.
El ideal contiene esa celda.
Su pieza tiene etiqueta máxima por monotonía.
Su abscisa final cae estrictamente entre las dos abscisas finales consideradas.
Esto contradice la sucesión inmediata.
El contacto superior se obtiene intercambiando los ejes.
Los contactos opuestos entre dos piezas son incompatibles por disjunción.
Así hay un sumidero en el camino parcial orientado de la nota.
Su extracción conserva el ideal, incluso cuando hay empates.
La inducción funciona también con una sola pieza.
El tablero vacío exige lista vacía.

En §3 los vecinos externos relevantes son $(x,v)$ y $(u,y)$.
Si alguno queda en el tablero, el recorte destruye el ideal.
Si ninguno pertenece al tablero, tampoco quedan otros vecinos superiores o derechos.
Esta condición equivale a las dos cotas sobre tramos contiguos.
Cada intercambio quita un área igual al producto de sus longitudes.
La suma pedida cuenta las parejas de copias de puntos distintos.

En §4 una permutación dentro de un tramo conserva cada orden horizontal frente a vertical.
Una unión de bloques cambia exactamente los órdenes de las parejas entre ambos.
La recta de cada pareja es única.
Al completar todas las uniones se intercambiaron exactamente las parejas necesarias.
La condición de máximo permite aplicar el §1.

## 2. Control independiente

Escribí el [programa](revision_recorte_esquinas/control.py) antes de consultar el código del autor.
El [registro](revision_recorte_esquinas/control.log) usa Python 3.12 con aserciones.
Son datos de control, ajenos a las pruebas.

Enumeré los ideales del cuadrado de lado cuatro con área hasta once, incluido el vacío.
Para cada ideal enumeré todas las particiones rectangulares.
La primera celda libre en orden lexicográfico inicia necesariamente su pieza.
Comparé directamente las etiquetas sobre todas las parejas comparables.
Calculé por separado todas las secuencias completas de recortes de la partición.
En cada intento contrasté la exposición por dos vecinos con la condición de ideal.
Para particiones monótonas comprobé también la extensión de toda elección admisible.

| Ideales | Particiones | Monótonas | Con varias secuencias | Secuencias |
|---:|---:|---:|---:|---:|
| 58 | 11630 | 8382 | 6214 | 44866 |

La existencia de secuencia completa coincidió siempre con la monotonía.

Probé aparte la variante indivisible sobre el plano de Fano.
Para cada letra horizontal guardé las verticales aún situadas a su derecha.
Estos conjuntos decrecen por inclusión en el orden de las horizontales.
Los conjuntos iguales identifican un tramo horizontal completo.
La diferencia entre conjuntos consecutivos distintos da el tramo vertical intermedio.
Cada bloque de recta se recupera mediante las parejas ya cruzadas.
Una unión candidata se reconoce por los puntos consecutivos de su frontera común.
Exploré todas las uniones admisibles hasta encontrar éxito o agotar las opciones.

Tomé las ternas de $1,\ldots,7$ con suma binaria exclusiva nula.
Las permutaciones dieron treinta sistemas distintos en el orden fijado.
Con pesos unitarios terminaron los treinta.
Con pesos $1,2,4,8,16,32,64$ por posición terminaron doce.
Esto no decide el problema cuando se permite reordenar libremente los puntos ponderados.

## 3. Segunda vuelta

Revisé el §5, releí la prueba y comprobé el programa del autor.
Su frente ordenado registra las esquinas maximales y dos extremos auxiliares.
El reemplazo descarta correctamente los tramos de longitud nula.
Reproduje ambos registros sin diferencias.
No quedan objeciones.
