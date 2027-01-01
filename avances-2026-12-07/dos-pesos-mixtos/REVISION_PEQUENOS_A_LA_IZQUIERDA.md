# Revisión de Los pequeños a la izquierda y un grupo inicial de grandes

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [PAI1 y PAI2](PEQUENOS_A_LA_IZQUIERDA.md).
Se sostienen como candidatos a mano. En PAI1 se puede dar
prioridad a la pareja del único grupo mixto y ordenar todos
los demás grandes por peso. El reparto inicial de ambos
grandes de la pareja, completado al final de cada ronda con
el grande que se inserta, da igualdad en la cota superior
de (2). En PAI2 las parejas internas al grupo inicial de
$r$ grandes se pagan al primer paso. Las demás siguen el orden
de (1) y al terminar cada ronda los excesos son los del perfil
de sumas de pesos posteriores hasta $B$ inclusive.

Los cortes en los pequeños admiten la comparación por tapas
al agregar y luego borrar las columnas ficticias de $G_t$.
La masa de $R_t$ entra en la base inicial de su escalera
y se conserva como exceso tras los intercambios. Al terminar
se usó cada grande una sola vez junto con cada pequeño, en
una tapa ordinaria o en la combinación de grupo mixto.
El primer grupo de grandes se incluye en esta misma cuenta.

### Control independiente

Preparé y ejecuté [mi programa](revision_pequenos_a_la_izquierda/prueba.py)
antes de leer los controles del autor. Adapté el sector de mi
revisión de NGR1 para los pequeños y las tapas de los grandes.
Generé listas especiales en perfiles sintéticos con las parejas
restantes libres de dos puntos. Varié la asignación de $A_1$,
el número de grandes de la primera lista y el orden de las
columnas pequeñas. Recalculé alturas finales, distancias a
marcas y el histograma a partir de los grupos.

El [registro](revision_pequenos_a_la_izquierda/prueba.log)
abarca 189 tableros, 3 049 933 celdas, 630 rotaciones y
116 grupos mixtos, de los cuales 49 tienen un único grande.
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_pequenos_a_la_izquierda/prueba.py
~~~

## Segunda vuelta

Comprobé la protección en cada inserción. Durante las rotaciones
del sufijo, sus marcas distan al menos $c$ desde la derecha de
$A_{k-1}$. La protección previa de altura al menos $B+c$
pone el comienzo del cambio por encima de la última esquina
del paso anterior en esa columna. Tras la inserción, la
diferencia de alturas todavía puede superar el ancho de $A_k$.
La protección posterior se sostiene por la misma distancia
horizontal y por las capas ordinarias. En $(A_k,B)$ se
restablece la desigualdad de perfiles, incluso con base cero.

En el contacto entre pequeños y grandes el exceso anterior
de los pequeños cubre el de $A_1$. Para las esquinas nuevas
vale el otro extremo de (2), que pone el destino del borde
de los pequeños a altura no mayor que la suma de coordenadas
de la primera esquina a la derecha, con abscisa cero en el
borde. Al terminar, las capas finales de pequeños quedan por
encima de todas las marcas grandes.

Reproduje el registro del autor de 2 782 712 celdas.
Ambos controles son auxiliares. No encontré objeciones pendientes.
