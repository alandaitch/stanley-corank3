# Revisión de Nivelar los exteriores grandes con alturas diferentes

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé a mano [la nota](NIVELAR_GRANDES.md).
NGR1 y NGR2 se sostienen como candidatos a mano.

En (7) la masa restante $m$ incluye la totalidad de los
pequeños de la recta al extraer cada activo. Por (9) esa
masa se suma exactamente una vez a la altura final del
activo correspondiente. Las parejas dentro del resto $F$
constituyen todas las pendientes de la recta. Si el grupo
es un único exterior de una lista de base cero la fórmula
no agrega términos ni parejas.

El tramo de TEG en cada sector empieza por un grande. Las
tapas nuevas y las marcas de los intercambios se hallan
a distancia horizontal al menos $v$ desde el borde anterior.
Para el primer rectángulo de cada activo cuenta además la
suma mínima $X+d$ de las coordenadas de las marcas siguientes.
La cota vale aun con base cero. Si falta la primera parte de
la primera columna, entonces $F$ es un grande solo y su
extremo derecho ya tiene abscisa $X$. La combinación de
estas dos comparaciones protege el costado del activo
a todas las alturas. A la salida del sector la última columna
del tramo final conserva una marca nueva en cada cambio de
altura común, como exige la comparación del §4.

### Control independiente

Escribí y ejecuté [mi programa](revision_nivelar_grandes/prueba.py)
antes de leer los controles del autor. Adapté el sector de mi
revisión de ODP2. Construí bandas completas con cambios de
orden por diagonales, listas, compensación y escalera final
en perfiles sintéticos. Ensayé reservas de pesos dos y tres,
dos y cuatro, y el caso de un peso uno desdoblando su cuenta
en dos reservas iguales. Recalculé los histogramas a partir
de las contribuciones por grupos y capas ordinarias y medí
las distancias a las marcas directamente por sucesoras.

El [registro](revision_nivelar_grandes/prueba.log) cuenta
81 tableros, 1 294 472 celdas, 328 listas, 255 activos,
163 de ellos con alguna representación con signo negativo,
y 1 461 rotaciones. Se reproduce con Python 3.10 o posterior
y aserciones activas.

~~~sh
python3 -B revision_nivelar_grandes/prueba.py
~~~

## Segunda vuelta

Revisé la reserva y el apilado. Una lista que use todos
los exteriores en un solo tramo final pide a lo sumo $P$
intercambios, así que quedan dos capas de altura $u$ para
el cierre y la última capa ordinaria de ese tramo, además
del pie reservado aparte. El activo conserva su propia
última capa de altura $u$. Cada cambio de orden omite
mover el primer grande y consume a lo sumo $R$ alturas.
La suma de (10) compensa las diferencias por columna sin
exigir que los centros simples se agrupen del mismo modo
a todas las abscisas. El último grande está siempre entre
los no activos y paga todas sus parejas con pequeños en
la escalera final. Las alturas coinciden con (5).

Reproduje el registro de la nota, con 2 840 397 celdas.
Ambos controles son auxiliares. No encontré objeciones pendientes.
