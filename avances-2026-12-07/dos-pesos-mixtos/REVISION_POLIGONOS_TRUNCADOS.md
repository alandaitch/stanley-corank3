# Revisión independiente de Polígonos truncados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Polígonos truncados](POLIGONOS_TRUNCADOS.md) en dos vueltas, con controles propios.
No encuentro objeciones pendientes.

## 1. Primera lectura geométrica

Sea $V$ el triángulo abierto sobre un exponente $u$ como en la nota.
Solo los vértices interiores del triángulo original pueden pertenecer a $V$.
Ser entero permite pasar de desigualdades estrictas a divisibilidad por el sitio desplazado.

Hay otra manera de ver la existencia de una caja.
Si no hay vértices en $V$, las paredes interiores que lo cortan son cuerdas completas.
No pueden terminar ni cruzarse dentro de $V$.
Identifique cuerdas coincidentes.
Cada una recorta un extremo de $V$, del lado donde aumenta la coordenada correspondiente.

Dos recortes sobre un mismo eje están anidados.
Los de ejes distintos tienen interiores disjuntos, pues sus cuerdas no se cruzan.
Queda una región abierta no vacía después de quitar los recortes y sus cuerdas.
En efecto, si los tres recortes máximos tienen lados relativos $s_i$, se cumple $s_i+s_j\le1$.
Cada lado es estrictamente menor que uno.
La región central es la intersección de $V$ con cotas superiores relativas $1-s_i$.
Su suma es al menos $3/2$ y cada cota es positiva.
Los recortes ausentes se cuentan con cero.

Esa región pertenece a una sola pieza.
Ningún lado inferior de esa pieza entra en $V$.
En efecto, la región central está del lado decreciente de toda cuerda.
Si un mínimo superara la coordenada de $u$, el lado inferior cortaría $V$.
Esto último se sigue repartiendo la diferencia entre las otras dos coordenadas, como en §2.
Los máximos superan las coordenadas de $u$ porque la región central corta la pieza abiertamente.
Así aparece una caja.

La otra dirección necesita la regla de contacto.
Una celda que cumple las tres desigualdades contiene puntos de $V$ en su interior.
Considere una salida hacia un máximo en la coordenada $i$ dentro de $V$.
En el eje transversal la pieza vecina cubre todo el intervalo inmediatamente después de salir.
Las secciones de $V$ solo se estrechan al aumentar $x_i$.
No se llega a sus otros límites en coordenadas $j,k$.
Así únicamente se cruzan lados paralelos, siempre aumentando $x_i$.
El paso no genera vértices en $V$ y excluye otra caja.
Esto confirma el argumento de §3, incluso si un lado inferior admite subdivisiones.

## 2. Serie y momentos

El producto de los tres factores de la caja no recortada es suficiente.
Al recortar se pierde información solo desde grado $n-2$.
Los exponentes de productos dobles empiezan en $n+M-d_i-d_j\ge n$.
El criterio compara por tanto los coeficientes necesarios en todos los grados relevantes.

Comuniqué al autor la recuperación de los símbolos uno y dos.
La suma lineal se obtiene de las longitudes orientadas de borde.
La cuadrática se obtiene de las áreas.
Cada recta cuenta su propia masa y sus pares ordenados.
Las correcciones puntuales restauran una copia de cada contribución diagonal.
De ahí salen los mismos momentos $n,n^2$.
El §5 los usa correctamente.

## 3. Control independiente y segunda vuelta

Preparé el [programa independiente](revision_poligonos_truncados/control.py) antes de consultar el del autor.
Su [registro](revision_poligonos_truncados/control.log) permite reproducir las cifras con Python 3 y opción `-B`.
Se generaron todas las piezas de lados permitidos.
El centroide de cada triángulo unitario decide su pertenencia.
Se usan las coordenadas enteras de tres veces el centroide.
Las piezas compatibles no solapan áreas ni admiten vértices en lados superiores ajenos.

Para $n=3,4$ recorrí también cada partición completa sin agrupar.
En cada una comprobé los vecinos de los lados superiores y la descomposición de cajas.
Se controlaron los dos momentos y todas las capas por divisibilidad.
En $n=4$ hubo 19496 particiones con al menos un contacto superior estrictamente contenido.
Hubo 439 con algún hexágono.

Para $3\le n\le6$ conté las completaciones agrupando por los datos aún disponibles.
Un estado conserva los triángulos pendientes y el conjunto de piezas compatibles restantes.
Su resultado es una tabla con multiplicidades de conjuntos de sitios, cajas y perfiles simbólicos.
Se comprueba que las cajas no se cruzan al unir cada resultado parcial.
Las firmas completas se comparan con todos los exponentes por divisibilidad.
Se enumeran además todos los conjuntos arbitrarios de sitios.

| $n$ | Particiones | Conjuntos obtenidos | Series obtenidas | Series posibles |
|---:|---:|---:|---:|---:|
| 3 | 248 | 2 | 2 | 2 |
| 4 | 32 296 | 8 | 4 | 4 |
| 5 | 17 920 432 | 61 | 10 | 10 |
| 6 | 42 394 429 808 | 880 | 26 | 27 |

En $n=5$ faltan los tres permutados del par $(1,1,3),(2,2,1)$.
En $n=6$ falta exactamente la serie $(1,3,6,3)$.
Comprobé también la exclusión matroidal de §6.
Al eliminar colazos quedan seis elementos, todos no lazos y sin parejas dependientes.
La serie exigiría siete ternas dependientes.
Una recta de cinco da demasiadas.
Una de cuatro permite hasta cinco, al igual que rectas de tamaño máximo tres.

Leí la versión final del control del autor y reproduje su registro sin diferencias.
El alcance asistido de §6 queda separado del criterio geométrico a mano.
