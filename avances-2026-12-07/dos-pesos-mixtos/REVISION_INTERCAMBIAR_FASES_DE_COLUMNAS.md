# Revisión de Intercambiar fases de columnas de peso exterior común

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md), IFC1.
La condición sobre el resto de $b$ módulo $c$ se usa en las
permutaciones, mientras que la geometría local sirve para $b>c$.

## 1. Permuta de etiquetas

Para $s>0$ las alturas añadidas son $2c-s$ y $nc+s$.
Las variaciones módulo $c$ son por tanto $-s,s$, que realizan
exactamente la permuta. En la primera columna los dos aportes
tienen suma $[b][c]+z^s[b][c-s]$. La porción inicial de la
segunda añade $[s][b]$. Al reagrupar da $2[b][c]$.
Tras los $n-1$ productos intermedios queda un rectángulo
al que se le quita una parte inferior izquierda.
Su distancia adicional hasta el extremo superior derecho es
$(c-v)+v=c$, lo que da otro $[b][c]$.

La mayor suma de coordenadas de destino en ambas columnas es
$3b+v$. La primera marca ordinaria de la columna siguiente a
altura positiva tiene suma $3b+h$, suficiente por (3).
Al entrar desde celdas ordinarias solo podrían acortar el
camino las marcas interiores cercanas a la frontera de la pareja.
Si son superiores a la celda, la esquina ordinaria de esa columna
está a altura a lo sumo $b+s-c<b$ y gana la comparación.
Las listas y otras permutas están separadas por al menos $3b$
filas. El tamaño de la parte ordinaria intermedia puede fijarse
por columna cuando se conozca la base de la operación siguiente,
pues la posición de cada marca ordinaria ya viene dada módulo $c$.

## 2. Listas y reserva

Bajo la hipótesis de IFC1 se cumple $v=s-g$. Si falla (3),
el resto $t$ no puede ser cero ni $g$, pues el representante
positivo $h$ sería respectivamente $c-g$ o $c$. Por tanto
$g<t<s$. En los pasos dos y cuatro del rodeo se comparan
$s-t-g\le c-t-g$ y $t-g\le s-g$. Los otros tres pasos
pertenecen al sufijo y se tratan por inducción.
El número de operaciones de una permuta adyacente en un bloque
de longitud $l$ se puede acotar recursivamente con $A_2=1$,
$A_l=2+3A_{l-1}$.

En cada lista, al avanzar una columna el incremento no baja y
la base puede bajar a lo sumo $c-1$. El avance horizontal es
$b>c-1$ y cubre esa diferencia. Una altura común $d$, por
grande que sea, se cancela al comparar las cimas y se contabiliza
solo una vez al acotar el alto del tramo. El número de listas y
operaciones y el resto de sus alturas están acotados por los datos
fijos. La congruencia final se deduce sumando sobre la etiqueta que
viaja con cada exterior. Todos los remates son múltiplos de $c$.
El recuento por áreas, una vez retiradas las listas y las capas
simples iniciales, recupera los $eR$ productos de la reserva.

## 3. Control independiente

Antes de consultar el programa de la nota escribí y ejecuté el
[control](revision_intercambiar_fases_de_columnas/prueba.py).
Se ensayaron 319 448 ternas de diferencias de etiquetas, con
142 894 fallos del criterio directo y verificación de las dos
comparaciones nuevas en esos casos. También se recorrieron
30 tableros con 573 intercambios efectivos y 19 usos del rodeo.
Se incluyeron centros de peso 300 y se compararon por vecindad
1 160 688 edades con los términos de las transversales.

El [registro](revision_intercambiar_fases_de_columnas/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_intercambiar_fases_de_columnas/prueba.py | diff - revision_intercambiar_fases_de_columnas/prueba.log
~~~

En la segunda lectura consulté también el programa de la nota
y reproduje su registro.
