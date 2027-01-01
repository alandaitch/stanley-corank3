# Revisión de Diagonales de tercera columna para ciclos de etiquetas

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Diagonales de tercera columna](DIAGONALES_DE_TERCERA_COLUMNA.md),
DTC1 y DTC2.

## 1. Geometría

La primera base es $kc$ y las variaciones de altura son
$2c-a,(k+2)c,2c+a$. Módulo $c$ dan $-a,0,a$ y efectúan el ciclo
de etiquetas. Todas las $Q_i$ tienen la suma de coordenadas de la
tabla y la última queda a altura $2c$. El contacto a la derecha
es válido aun sin hipótesis sobre la siguiente etiqueta. En las
filas de la tercera columna se sube hasta $U$ o la esquina según
la altura, a coste vertical a lo sumo $c+a-1<b$. En filas por
encima de esa columna una marca ordinaria que sirva a una celda
de las dos primeras ya tiene suma mayor que la máxima de la pieza.

Desde el exterior solo $P$ puede dar un paso horizontal de
menos de $c$ desde un borde derecho adyacente. En la primera
columna la base está en $kc<b$ y la cima en $b+c>b$.
Así desde una celda ordinaria de esa columna $P$ está por encima
del destino ordinario o por debajo de la celda.
En la segunda supera la suma de la esquina ordinaria de base.
La separación de las operaciones se usa como en IFC.

## 2. Cuentas y aplicación

En el intervalo $i$ la altura propia de $Q_i$ es
$b+c+a-ic$. En la parte servida por la esquina de la segunda
columna la distancia horizontal adicional es $b-ic$.
Al sumar los intervalos se obtiene (1), pues el rectángulo
con destino $P$ ahorra $c$ pasos frente a $Q_1$.
Los desplazamientos extra para las últimas $r$ abscisas son $b$
y $kc$ hacia $U,V$ respectivamente. En la tercera columna,
$V$ ahorra $c$ pasos en un rectángulo de ancho $kc$ y alto $c$.
En la suma final, $[kc]+z^{kc}[r]=[b]$ y
$z^r[kc][a]+z^b[r][a]=z^r[b][a]$, que junto a $[r][b]$ da
un producto $[b][c]$.

Para $c=3a$ y $r=2a$ solo falla el criterio directo de IFC
cuando $s=a$ y la tercera etiqueta iguala a la segunda.
El ciclo de DTC2 deja la primera posición resuelta y la permuta
que falta pertenece al sufijo más corto. El coste en altura de
la pieza desde la base de la tercera es a lo sumo $b+2c$.
El resto del argumento de IFC conserva su cota cualitativa.

## 3. Control independiente

Antes de consultar el programa de la nota escribí y ejecuté el
[control](revision_diagonales_de_tercera_columna/prueba.py).
Verifica el histograma y la acción sobre las etiquetas de 240
piezas con $k=1,2,3,6$, incluidos casos de DTC2 exteriores
a la hipótesis de DTC1. Se ensayaron 753 180 celdas interiores y
3 628 300 contando el entorno de cinco columnas. También se
clasificaron los fallos de la regla de IFC con 5 220 pruebas
de residuos.

El [registro](revision_diagonales_de_tercera_columna/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_diagonales_de_tercera_columna/prueba.py | diff - revision_diagonales_de_tercera_columna/prueba.log
~~~

En la segunda lectura consulté también el programa de la nota y
reproduje su registro.
