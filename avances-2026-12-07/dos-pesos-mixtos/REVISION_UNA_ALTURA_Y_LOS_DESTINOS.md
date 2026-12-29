# Revisión de una altura adicional y los destinos de los caminos

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Una altura adicional](UNA_ALTURA_Y_LOS_DESTINOS.md).
Pedí definir los puntos anclados, detallar el mínimo de $K-2$ haces en el §2 y aclarar en el §4 cuándo la recta por $x,z$ tiene destino $z$.
El autor incorporó las precisiones.

La clasificación usa el rango $d$ de $D$.
La conclusión sobre las duraciones del §6 vale también cuando ese rango baja o cuando fallan las hipótesis de separación.

## 2. Destinos y signos

La dimensión $K-1$ y la colinealidad obligan a tener al menos $K-1$ puntos de clase no nula.
En el caso de una recta de ese tamaño, sin más puntos en ella, basta la alternativa de rango del teorema de [Espesores independientes](ESPESORES_INDEPENDIENTES.md).
En el caso restante hay otra manera de ver la lista de posibilidades.
Restrinja cada fila de $D$ a las $K$ columnas de $L$.
Como el espacio de filas contiene los $m-K$ unitarios exteriores, la restricción tiene dimensión uno.
Cada fila restringida es la diferencia de dos miembros de
$$
                   \{0,e_1,\ldots,e_K,\mathbf 1\}.
$$
Para $K\ge5$ ninguna pareja no ordenada distinta da diferencias proporcionales.
En efecto los soportes posibles tienen tamaños $1,2,K-1,K$, y dentro de cada tipo el soporte determina la pareja.
Así solo puede cambiar una pareja de tipos, con las dos orientaciones.
Las multiplicidades a ambos extremos coinciden contando las duraciones como cero.
Son exactamente los casos de los §§3 a 5.

La eliminación de los exteriores descuenta como máximo una fuente adicional si $L$ no se dirige a $B$.
Para $H$ no vacío, el déficit inicial es $(K-1)|H|$, así que alcanza.
En el caso de $z$ anulado, si solo queda $z$ desconocido, el rango obliga a cambiar por lo menos una de sus rectas.

Cuando hay dos clases iguales, los dos haces dan $k|t|\le1$ y alguna columna detecta la diferencia.
Con $t$ entero queda un intercambio.
La pérdida de uno en las sumas de las rectas por el mínimo no permite un mínimo negativo.
Para el punto anulado y $t<-u$ hay una sola recta cambiada y una sola copia de $z$ que viene de una fuente distinta.
Por eso se pierden a lo sumo dos unidades en la cuenta de los demás exteriores junto con $z$.
Si $t\ge-u$, se elimina la recta por $x,z$ y las otras $K-1$ dan la cota de su tamaño.
Con columnas no negativas toda partición de un peso se resuelve por una matriz de determinante de módulo uno o dos.

Cuando $v=v_p$ el camino de $L$ fija la forma de $w_L-a_p$ y una recta por $p$ debe terminar en $B$.
Cuando $v=0$ se usa la forma de $w_L$.
En ambos casos la desigualdad que descuenta $s_U$ excluye un mínimo negativo dentro de la recta que termina en $B$.
Para un mínimo exterior a ella las rectas por el mínimo fuerzan $Q\ge(K-1)u$.
Cada haz anclado consume entonces al menos $K-1$ pasos de la columna.
La clasificación solo afirma restricciones necesarias.

## 3. Duraciones y segunda lectura

En grados menores que $n-w_2$ los monomios ausentes son los múltiplos de un mismo monomio, o no hay ausentes.
Esto se verifica dividiendo los términos iniciales del numerador del ideal por $(1-t)^3$.
Si hay un primer ausente, sus múltiplos ya tienen esas dimensiones.
El máximo común divisor de los dos monomios de huecos pertenece a la caja, contradicción si ambos grados estuvieran en ese intervalo.
Los datos reales admiten la reducción racional porque conservar todos los empates y las desigualdades estrictas conserva los mínimos y los soportes con sus multiplicidades.

Escribí [un control independiente](revision_una_altura_y_los_destinos/prueba.py) antes de consultar el del autor.
Comprueba las diferencias restringidas para $5\le K\le22$, las desigualdades de signos en rangos finitos y determinantes tras partir un peso.
Además, para masa de cinco a diez, examina ternas de sitios por inclusión y exclusión con el perfil de los uniformes de cuatro puntos.
Se verifican $19062$ duraciones en $2118$ ternas compatibles.
En $2079$ comparaciones falta una unidad para la segunda masa.
Estos últimos ejemplos solo controlan el §6.
Consulte [el registro](revision_una_altura_y_los_destinos/prueba.log).

En la segunda lectura confirmé las precisiones de los §§2 y 4.
Repetí el control del autor y obtuve su registro.
No encontré otras objeciones.
