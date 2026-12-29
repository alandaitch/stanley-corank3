# Revisión de Redondeo con dos etiquetas negativas posteriores

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Leí dos veces [la demostración](DOS_ETIQUETAS_NEGATIVAS.md). Antes de consultar
el programa del autor preparé un [control propio](revision_dos_etiquetas_negativas/prueba.py).
No encontré brecha.

## Conteo y supervivencia

En los tramos de la fila $j$ se pueden comparar coeficientes con la misma
cota de Redondeo con dos alturas iguales. La comparación usa las cotas de
huecos y de edades por fila, independientes de cuántos sitios hayan nacido en
$j$. Al sustituir $I=J+R-P$ aparece una sola copia de $J$ por tramo. Un
hueco que aporta $I$ consume ya todo el coeficiente posterior, de modo que
excluye cualquier hueco adicional. El neutro nacido en $j$ tendría destino
posterior y el positivo también. En un tramo con $J$ la partición de dos
etiquetas permite a lo sumo un nacimiento. La doble cota sobre $N$ obliga a
saturar cada tramo. Ambos pasos de $j$ de un positivo tienen el mismo destino
y sus huecos solo difieren en $J$, así que son consecutivos. Los dos tipos de
destino contribuyen de a dos copias en sus respectivas columnas de $U$.

Para la supervivencia, todos los positivos contienen $j$ por haber usado dos
pasos de $j$. Toda duración que termina en $x$ sigue siendo neutra y debe nacer
en $i$, pues un paso anterior dejaría $i$ en su hueco. Por Partes consecutivas
sobreviven por ello los nacidos en $i$. Un paso de $i$ sin paso de $j$ en
un camino neutro recupera una edad perdida. Las correspondencias restantes
reproducen las del argumento de suma de cuadrados, con $M$ copias de $P$
en ambos lados. Una eliminación aumentaría la suma de cuadrados en
$2(g-e)(h-e)>0$. No se usa $M=2$.

## Signos y recomposición

Los negativos contienen $R$ en su fuente y no usan sus pasos. En las demás
fuentes los pasos no enteros aparecen emparejados y consecutivos. Por tanto
los signos alternan en la primera fila de $R$. Fuera de $R$ las transiciones
de paridad en huecos y esquinas tienen la misma cantidad y sus variaciones
con el convenio de la nota tienen igual suma. Como solo valen $\pm t$, esto
da las mismas multiplicidades. Los huecos originales intercambiables son de
igual masa por el orden de las etiquetas posteriores en los negativos.

Las dos marginales uniformes de tipo y signo obligan en una tabla de dos por
dos a la igualdad de las dos entradas de cada diagonal. Por ello se pueden
tratar tramos en parejas, sin que la posición de una pareja interfiera con
otra. La recomposición utiliza todas las masas, también las de los negativos
después de cambiar sus duraciones. La continuidad en el límite permite que
haya espesores que se anulen, y el coeficiente en $n$ impide perder sitios.
Para el corolario, $K\ge5$ y $r\le4$ aseguran el rayo necesario por cada
exterior. La excepción a la integridad ya requería cinco filas con las dos
últimas etiquetas negativas.

## Pruebas locales

Desde revision_dos_etiquetas_negativas se reproduce el
[registro](revision_dos_etiquetas_negativas/prueba.log) con
~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
Comparé los huecos reconstruidos directamente a partir de las coordenadas
desplazadas con las sumas finales de los pasos de los caminos para 1720
parejas. El cálculo usa cuartos de unidad. Probé además 132392 órdenes
de los dos tipos y 17577 lecturas de paridades, incluida la vacía. Repetí
el control del autor y obtuve su registro. Los ensayos no sustituyen la
demostración para todo tamaño.
