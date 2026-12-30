# Revisión de Sincronizar columnas con peso exterior común

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](SINCRONIZAR_COLUMNAS_EXTERIORES.md).
SCE1 y su corolario se sostienen como candidatos a mano.

En cada rayo el número de exteriores en rayos posteriores
es constante. De ahí las alturas de las columnas. Los pares
exteriores con extremos en rayos distintos tienen una sola
transversal y los pares de un mismo rayo no tienen ninguna.
La cuenta de las listas es válida también para una transversal
sin centro, pues completar con ceros no afecta ninguna
contribución.

Las primeras alturas en una misma banda pueden ordenarse
por separado. La ecuación $mu=b+V$ da una altura constante
de esa banda y las reservas gastadas en todas ellas se
completan exactamente en el tramo superior por (1).
Cuando $W$ contiene entradas de altura $u$ se cuentan como
parte de $W$, por lo que no se duplica el uso de centros.

En un paso a la derecha la primera altura de la banda
no decrece. La lista final de copias de $W$ es un sufijo
en la banda y la lista inicial de esas copias es un prefijo
en el tramo superior. En ambos casos la referencia es la
columna siguiente. Sólo se requiere $u-1\le b$ para los
rectángulos de altura $u$ fuera de tales copias.
La suma de coordenadas asignada no decrece en ningún paso.
Eso verifica las edades incluso al omitir alturas nulas.

El argumento de Bézout vale también para un conjunto de un
solo peso y la suma vacía. Los centros no simples y $H$ se
acotan por separado mediante las parejas exteriores.

### Control independiente

Preparé y ejecuté [un programa propio](revision_sincronizar_columnas_exteriores/prueba.py)
antes de leer los controles del autor. Tomé subconjuntos de
planos afines de órdenes dos, tres y cinco, con los rayos
según la abscisa y el resto de las direcciones con o sin
centro. Agregué centros simples con las reservas más dos
pesos libres. El programa obtiene el objetivo invirtiendo
las segundas diferencias del numerador simétrico y calcula
las edades físicas por recurrencia de derecha a izquierda.
El [registro](revision_sincronizar_columnas_exteriores/prueba.log)
abarca 216 ejemplos y 335 069 celdas. Se reproduce en
Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_sincronizar_columnas_exteriores/prueba.py
~~~

## Segunda vuelta

Volví a revisar los cortes entre columnas, el cómputo de
las reservas y el caso de un único rayo exterior. Reproduje
sin diferencias el registro del autor, que abarca 162
geometrías y 1 613 183 celdas. Su programa genera grupos
de exteriores con pares disjuntos y completa las rectas
de dos puntos. Calcula los coeficientes directamente
por transversal, incluidos los pesos de centros no
reservados.

Los controles son auxiliares. No encontré objeciones pendientes.
