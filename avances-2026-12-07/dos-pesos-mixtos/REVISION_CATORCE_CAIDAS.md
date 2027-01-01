# Revisión de hasta catorce caídas con suficientes puntos

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[CATOZ1](CATORCE_CAIDAS.md). La conclusión para pesos
arbitrarios requiere $m$ suficientemente grande y las pruebas
citadas, varias asistidas por cómputo. Esta revisión controla
la síntesis y un subconjunto de los cálculos previos.

## Reducción

En una sucesión de contraejemplos con $m$ creciente hacia
infinito, EXCF1 acota $e$ porque se eligió una recta de
cardinalidad máxima. Se toma $e$ constante y se aplica el
resultado de cinco exteriores. En el rango restante el exceso
total fuera de $A$, con los pesos truncados, está acotado por
$n'-w'_A\le es$. La recta determinada por un exterior fijo y
un centro corta a $A$ solo en ese centro. Cada centro que
excede la cota con el exterior de peso máximo recortado usa
por tanto al menos una unidad distinta del presupuesto.
Para $m$ grande algún centro cumple la cota. Esto prueba
que el máximo exterior es menor que $s$ y no hubo truncación
exterior. Las listas y los valores admisibles para $c$ son
finitos. En una subsucesión con lista fija, el mayor recuento
de centros de un peso admisible tiende a infinito, así que
podemos fijar también ese peso.

Las aplicaciones para los primeros cinco pesos cubren todos
los mínimos posibles, incluso cuando el mínimo es igual al
peso de centro. En SEG1 los centros de peso $c$ están en el
intervalo pedido, y si hay dos grandes solo la lista que
contiene a su pareja podría incumplir la separación de grupos.
Con tres o más grandes queda $2c+1\le16$ para catorce caídas.
En las dos filas posibles de AETE2 las repeticiones excepcionales
se cubren con una tercera copia, o se eligen dos valores distintos.
No se requiere ninguna cota sobre el peso de los centros
excepcionales.

## Control y segunda lectura

Escribí [mi programa](revision_catorce_caidas/prueba.py) y generé
[el registro](revision_catorce_caidas/prueba.log) antes de consultar
el control de CATOZ1. Para construir la tabla leí directamente
el [certificado de AETE](piezas_ampliar_edades_en_tiras.txt).
Usé distancias directas y eliminación entera para las 129 bandas
de las 14 clases con $c\ge6$, revisando los retornos de edades,
los rangos y los signos de los determinantes.
Comprobé las 24 ternas no decrecientes para catorce caídas y
46 para quince. En este último caso las únicas parejas con alguna
terna sin resolver por la tabla fueron $(6,11)$ y $(7,10)$.

En la segunda lectura verifiqué las condiciones de las
aplicaciones y reproduje el registro de la autora sin diferencias.
El propio se reproduce desde el directorio de la nota con el
certificado de AETE disponible.

~~~sh
python3 -B revision_catorce_caidas/prueba.py | diff - revision_catorce_caidas/prueba.log
~~~
