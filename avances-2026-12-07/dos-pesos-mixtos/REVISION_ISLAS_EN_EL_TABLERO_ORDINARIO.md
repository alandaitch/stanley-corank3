# Revisión de Islas en el tablero ordinario con cualquier cantidad fija de caídas

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](ISLAS_EN_EL_TABLERO_ORDINARIO.md).
El teorema ITO1 se sostiene como candidato a mano.

Al invocar TACT, fuera de cada rayo hay al menos $e$ puntos
de trabajo. Por tanto se eliminan tanto un peso grande como
un punto con pocas rectas incidentes. En (2) la cota salvo
un punto se obtiene aplicando el argumento de dos haces a
la pareja de grados más bajos.

En §2, si hubiera pocas rectas buenas mixtas, cada clase
tendría una cantidad superlineal de pares internos en buenas.
En la clase mayor se encuentran dos puntos con ambos recuentos
acotados por la cota total de incidencias en no buenas y en
buenas mixtas. La única no buena que podrían compartir se
llevaría todos salvo una cantidad acotada de puntos de la otra
clase. Así sus pares internos en buenas serían sólo $O(m)$.
La cobertura de índices por intervalos queda entonces
garantizada para los tipos de multiplicidad superlineal.

En (4) el término del tablero con exponente $G-g_i$ se cancela
por el correspondiente de exponente $a+g_i$ al invertir y
multiplicar por $t^n$. La igualdad en uno tras dividir da
el área. La contribución adicional en (5) respecto de las
buenas tiene tamaño $O(m)$ en cada índice fijo. La cota
de longitud disponible (6) usa la suma de los excesos de las
$t$ grandes.

Las bases de las islas descienden y la última termina en la
última columna no vacía. Las únicas marcas alcanzables desde
una isla tienen todas la misma suma de coordenadas. En (7)
la última columna local de cada grupo tiene altura $R_i$.
El paso a (8) usa $j\ge2a-1$, de modo que $J_{2a}(j)=0$.

En §5 cada punto de $X$ pierde sólo $O(1)$ rectas y los
emparejamientos usan rectas diferentes. En los índices
positivos de cada resta especial hay una cantidad divergente
de términos positivos de las rectas del punto elegido.
Incluso después de emparejar, cada diferencia conserva el
soporte inicial del término positivo. La división de $w-h$
usa sumandos a lo sumo $2a-1\le A$ y deja masa al menos $a$.
El telescopaje da los rectángulos requeridos por FPI1.
Si un índice queda acotado, la divergencia de los grados
impide toda resta emparejada activa a partir de él.
Queda la cola convexa.

En el complemento las alturas de los restos de arriba cambian
en menos de $a$ unidades y las bases de las islas descienden
en al menos $N$. Por eso el núcleo reservado a la derecha
del prefijo es escalonado y se controla por el perímetro.
En la parte acotada del prefijo los intervalos extremos de
longitud $C$ mantienen todos los triángulos dentro de la
escalera. Al restar sus déficits de (9), toda resta adicional
de peso menor que $a$ está respaldada por un peso presente.
Para las restas de las rectas se aplica la recursión de DPM.
El área restante es superlineal y alcanza para los ajustes
y las reservas.

La aplicación de TDFR1 con las islas fijas preserva los déficits
por contención de sus triángulos y protege los cambios por la
capa de cuadrados vecinos. El espesor común puede fijarse
después de $M$ y antes de elegir el lado $P$.

### Control independiente

Preparé y ejecuté [un programa propio](revision_islas_en_el_tablero_ordinario/prueba.py)
antes de leer los controles del autor. Construye configuraciones
de dos a cinco rectas largas disjuntas y rectas de dos puntos
para los pares restantes. Calcula (4) por recurrencia desde
los grados bajos. Obtiene las islas por columnas y comprueba
el cierre superior, las distancias por caminos internos, (7),
la sustracción (8), el área y los déficits de (9).
Se usan tamaños reducidos para aislar estas identidades.
Aparte, el control de los prefijos compara distancias directas
y déficits con dos extremos de longitud $2a$ y hasta tres
especiales intermedios.

El [registro](revision_islas_en_el_tablero_ordinario/prueba.log)
incluye 40 configuraciones para $2\le a\le6$ con 79 302 celdas
de islas y 323 prefijos para $2\le a\le8$.
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_islas_en_el_tablero_ordinario/prueba.py
~~~

## Segunda vuelta

Releí la aplicación con marcas exteriores y comprobé el §8.
El programa del autor obtiene $h$ por sumas acumuladas y
compara la fórmula de $v$ con un recuento de diagonales.
Reproduje el registro para 120 geometrías, incluidas rectas
concurrentes, con área de tableros 5 238 184.
Los controles son auxiliares. No encontré objeciones pendientes.
