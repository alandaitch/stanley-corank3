# Revisión de Un orden de las parejas sin reserva de centros

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](ORDEN_DE_PAREJAS.md). ODP1 y ODP2
se sostienen como candidatos a mano.

En ODP1 los pasos de cada ronda mantienen (3), incluso
con bases cero. La identidad (5) se obtiene separando
$[d+b_j]=[d]+z^d[b_j]$. Si no hay centro simple se elige
un centro de la pareja que usa el máximo peso entre los
usados. El punto seleccionado para la segunda columna
permite sumar simultáneamente los dos productos sin base
cuando el peso siguiente es mayor. Las otras columnas a
partir de la segunda solo necesitan que desde la tercera
los pesos sean no crecientes. Al terminar se respetan tanto
la igualdad de alturas en el rayo doble como la omisión
de su pareja.

En ODP2 el último grande no recibe nunca un aumento
individual. La diferencia de niveles a su izquierda no
supera $b_r$. El ancho de ese grande protege todos los
pasos de altura ordinaria. En el incremento de altura
$d+b_j$, si llega al borde de la columna $r-1$, el desnivel
respecto de $Y+d$ no supera $b_r$. Para las celdas a la
izquierda de ese borde basta la comparación con la celda
del borde de la misma fila cuando se alcance el sector.
El caso $d=0$ también queda cubierto.

### Control independiente

Preparé y ejecuté [un programa propio](revision_orden_de_parejas/prueba.py)
antes de consultar los controles del autor. Adapté el
programa de mi revisión de SEG para probar los dos órdenes
de ODP1 y la parte de ODP2 desde las rondas de grandes
hasta el cierre. Ensayé perfiles sintéticos, incluyendo
órdenes con pesos superiores a la segunda columna de la
pareja inicial y elecciones de bases sin exigir todas las
incidencias de una matroide. Se compararon las edades con
las de los destinos asignados, así como los histogramas
calculados desde las contribuciones de los pasos.

El [registro](revision_orden_de_parejas/prueba.log)
abarca 385 tableros, 2 486 702 celdas, 284 actualizaciones
simultáneas y 644 tramos de sector derecho. Se reproduce
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_orden_de_parejas/prueba.py
~~~

## Segunda vuelta

Revisé el contacto al salir de las rotaciones y al
incorporar la escalera final. La esquina superior de
cada columna al cabo de las rondas permite verificar
la comparación con (3) antes de la llegada de nuevas
marcas. Los pasos de los pequeños, desde el último,
mantienen la cota de las diferencias. En cada lista
con pareja de grandes el paso con base deja exactamente
el producto exterior indicado en el §4. Contando los
cambios de orden de SEG y las capas dentro de cada lista,
incluidas las dos protecciones, alcanza la reserva de (1).

Reproduje el registro del autor, de 4 207 305 celdas.
Los controles son auxiliares. No encontré objeciones
pendientes.
