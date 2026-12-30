# Revisión de Reserva con muchos exteriores de pesos arbitrarios

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX1. La cota sobre la cantidad de exteriores solo usa el peso
de los centros de la reserva. La cantidad de tales centros puede
depender también de la suma de pesos exteriores.

## 1. Inserción y normalización

En la regla de inserción se toman límites con todos los pesos
exteriores fijos. Las uniones horizontales entre bloques de PLAR
no cambian las edades porque en la fila superior se necesitan a
lo sumo $s-1$ pasos hasta una marca propia y entrar al bloque
superior exige al menos $s$ pasos hasta una marca suya.
Cuando se añade por la izquierda un relleno de separación $s$,
si la parte derecha empieza con sus marcas a distancia horizontal
al menos $s$, el relleno mantiene la separación y la cota de edad.

En el §3, con suficientes pesos al menos $c$ se puede pedir
$c\mid\#I$ y un único residuo en $I$ con $\#I\ge cC(c)$.
Así $M\ge C(c)l$ y el resto de los índices de $I$ tras quitar
un máximo aporta al menos $c$, dando la segunda cota sobre $M$.
Se pueden juntar las bandas de cada índice antes de sustituirlas.
La desigualdad por altura del §3 da el mismo supremo para todos
los índices elegidos. La normalización por área deja por ello
anuladas las dos bandas requeridas por PLAR1.

En la otra rama el ancho de la derecha $b>c$ protege el borde
del marco de ICRF1 y también los pulsos de PET2. Los índices
de peso $u$ tienen todos la misma valoración por celda.
Para ambas ramas el cálculo del §4 se sigue de
$S(K-L)-L(K-S)=K(S-L)>0$. Obliga a $\mu=0$.
La suma de las evaluaciones no positivas de los productos
individuales se anula, luego cada una es cero.

## 2. Recorte y separaciones

Cuando $2u\le c$ se puede usar la identidad de tres productos
porque $c-u\ge u$. Para $u<c<2u$, sean $d=c-u$ y $p=u+2d$.
Entre las primeras marcas hasta altura $c$, las celdas con
abscisa a lo sumo $u$ que necesiten la segunda marca y no
alcancen la primera tienen ordenada al menos $u+1$.
Desde ellas la distancia a la segunda es a lo sumo $c+u-2$.
En la región alta sin el recorte ya no se alcanza tal marca.
El relleno de la izquierda tiene abscisas estrictamente menores
que las de la región. Las marcas sobre ella tienen suma al menos
la de la cuarta marca. Al apilar copias queda la misma comparación
por la altura suplementaria. La parte alta coincide así con
$[p][b]-z^{u+b}[d]^2$, de grado máximo $c+b-2$, y la diferencia
respecto de (5) es $-z^u[d]^2$. El grado del último término es
$u+2d-2\le c+u-2$.
La separación se comprueba en la pila completa y por ello se
puede usar (1) para la diferencia de histogramas completos.

En las dos aplicaciones de PLAR1 del §5 se usa que $K-b\ge e-1$
para el ancho. El umbral de la primera altura es acotado según $c$.
En los pasos de parámetros acotados la norma se toma restringida
al espacio de empates correspondiente. El relleno ocupa una
fracción de ancho que tiende a cero, así que el límite de una
subsucesión normalizada sería no positivo en la lista de ICRF1 y
nulo en un punto interior. Esto excluye tales funcionales.
El §6 recupera las coordenadas pendientes hasta $c-1$ en el
espacio de separación mínima.

## 3. Generación entera y control propio

Los cambios con marco de los cuadrados finitos generan el retículo
hasta $2a-1$. A partir de $2a$ el rectángulo derecho de altura
$j-a+2$ tiene una sola celda de edad máxima $j$. Las alturas de
completamiento aportan solo edades menores. El cambio de contacto
en los demás rellenos queda en las edades hasta $2a-2$. Para
$a=1$ basta una columna. Se dispone así de pivotes enteros para
la eliminación descendente. La lista finita de cambios de cono
completo se extrae por compacidad y la generación del monoide
se deduce como en el §7.

Antes de consultar el programa de la nota hice el
[control](revision_reserva_con_muchos_exteriores/prueba.py).
En 91 recortes apilados comprueba las edades individuales de la
región y la comparación de histogramas, con 3 578 211 celdas
en las copias inferiores. También verifica 216 identidades de
productos del otro caso y 698 índices en la generación de la cola.

El [registro](revision_reserva_con_muchos_exteriores/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_reserva_con_muchos_exteriores/prueba.py | diff - revision_reserva_con_muchos_exteriores/prueba.log
~~~

En la segunda vuelta consulté el código del autor y reproduje su
registro sin diferencias.
