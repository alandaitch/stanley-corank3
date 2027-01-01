# Revisión de la errata de Parejas de altura impar

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Confirmo la [corrección](ERRATA_DE_PAREJAS_IMPARES.md).
En mi revisión de PIQ1 repetí el error de contar solo una unidad
de pérdida en el paso de una pareja con rectángulo de altura tres
a una sin él. Por ejemplo, con alturas comunes iguales a siete
y pies nulos, las alturas libres son cuatro y siete. El mínimo
de cuatro y nueve es cuatro, que queda tres por debajo de siete.

Las tres unidades bastan porque solo se resta una altura tres
y los pies son iguales. Dentro de cada tramo de parejas de altura
común impar se ocupan en orden las primeras elegibles. Las
interrupciones por las piezas no se cuentan entre las caídas,
y si una altura baja de tres, ninguna posterior llega a tres.
Se cobra el suplemento a lo sumo dos veces.

Al acotar cada sumando por la altura siguiente se puede excluir
de las pérdidas el que mira a la pareja final, pues su altura
común es cero. Si no figura ese sumando, quedan igualmente a lo
sumo $(W-3)/2$ redondeos. Los suplementos y redondeos suman a
lo sumo $6+3(W-3)/2$ antes de duplicar. La cota corregida implica
(6) con una unidad de margen. El resto de PIQ1 se conserva.

El [control propio](revision_errata_de_parejas_impares/prueba.py)
recorre perfiles sintéticos no crecientes de tres a ocho parejas,
de alturas comunes hasta doce y terminados en cero, con a lo sumo
dos tramos impares. Incluye ubicaciones de una pieza y todas las
cantidades disponibles de rectángulos de altura tres. En 260 915
casos comprobó la nueva estimación local y la total. Encontró
117 930 fallos locales de la anterior en esos perfiles sintéticos.

## Segunda vuelta

Consulté el programa de la errata después de completar el propio.
Reproduje su registro. No encontré objeciones. El control finito
de PIQ1 computa las capacidades efectivas y no usa la estimación
local incorrecta. El §6 de Prefijos impares tiene un recuento
independiente y no se ve afectado.

El [registro propio](revision_errata_de_parejas_impares/prueba.log)
se reproduce en su carpeta.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
