# Revisión de Quitar descensos de una unidad

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Quitar descensos](QUITAR_DESCENSOS_DE_UNA_UNIDAD.md), QDU1,
incluida la reducción de la reserva del §4.

## 1. Listas y contactos

Para una transversal con $h$ exteriores y centro de peso $d$
se desarrolla su término de rango dos quitando primero los
exteriores. Da los productos $[b][d+jb]$ para $0\le j<h$.
Lo mismo vale sin centro, tomando $d=0$ y omitiendo el producto
nulo. En la lista de cada centro aparecen todos sus exteriores,
y una línea sin centro puede completarse con ceros. Cada unidad
del incremento corresponde a una de las parejas de exteriores
de la transversal. La altura inicial de esas unidades se anula
exactamente al hacer los descensos y se repone su contribución
de área con los cuadrados de la escalera.

En un paso de altura nominal $c$ la parte nueva de la columna
izquierda en cada pareja nivelada mide $c-b$ y está a la altura
de las últimas $c-b$ filas del añadido de la derecha.
Su marca queda en el extremo de la derecha y el perfil de
la pieza resulta $[b][c]+t^b[b][c-b]$. Para $c=b$ no hay
parte izquierda por considerar.
Al entrar en una nueva columna por la derecha, la celda de
llegada está en la misma capa o en una posterior. La pérdida
de altura del destino es a lo sumo $b$. Cuando se conserva
la abscisa del destino por estar ambos en una misma pieza en
L, se conserva también la altura.

Al subir, un posible retroceso horizontal de $b$ solo ocurre
al salir de una parte izquierda. Si el índice $i$ fue procesado,
ese índice no es un descenso en el paso inmediato posterior,
pues el índice $i+1$ no se pudo procesar simultáneamente.
En ese paso la columna recibe sus $c'\ge b$ filas completas,
incluso si queda como parte derecha de otra pareja.
Si termina la lista solo puede haber quedado el descenso de índice
uno. La lista siguiente empieza con un incremento positivo en
esa columna. Si no hay lista siguiente, el tablero tiene al menos
dos rayos exteriores porque ya se procesó un descenso y por ello
$U>0$. Así $E_1\ge1$ y se dispone de un cuadrado completo.

## 2. Descensos simultáneos

Los índices activos forman un conjunto ordenado. Cada índice
sin vecino izquierdo avanza a una posición antes libre, o
desaparece si estaba en uno. Los otros no se mueven.
Si un descenso estaba bloqueado, su índice antes del paso
era uno más que el del descenso previo de la enumeración
original, puesto que los que desaparecen lo hacen en orden.
Para el descenso $j$ bloqueado se obtiene tras el paso la cota
$i_{j-1}+j-1-t\le i_j+j-2-t$. Es justamente la cota de la nota
en el tiempo $t+1$. Los descensos que avanzan la satisfacen
por inducción. Se verifica así el número de pasos y la reducción
de la reserva.

## 3. Control auxiliar

Antes de consultar el programa de la nota preparé y ejecuté el
[control independiente](revision_quitar_descensos_de_una_unidad/prueba.py).
Se revisan los 16 383 conjuntos de descensos iniciales para
$1\le e\le14$, incluyendo los vacíos, comprobando la cota para
cada descenso en cada paso. También se construyen 400 tableros
completos, con las parejas transversales distribuidas en grupos y
con los dos modos de procesamiento. Las 952 994 edades se calculan
por vecindad y se comparan con los términos de las transversales
desarrollados desde grado cero. De los 4671 pasos de nivelación,
195 usaron varios descensos a la vez.

El [registro](revision_quitar_descensos_de_una_unidad/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_quitar_descensos_de_una_unidad/prueba.py | diff - revision_quitar_descensos_de_una_unidad/prueba.log
~~~

En segunda lectura consulté también el programa de la nota y
reproduje su registro.
