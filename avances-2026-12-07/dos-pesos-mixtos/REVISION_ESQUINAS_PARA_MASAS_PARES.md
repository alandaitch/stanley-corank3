# Revisión de Esquinas para masas pares con triples en varios rayos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](ESQUINAS_PARA_MASAS_PARES.md), incluida
la precisión final de las edades exigidas por II. No encontré brecha
en el teorema a mano. Las consideraciones siguientes se refieren al
enunciado con a lo sumo una excepción por rayo mixto.

## Orden, reparto y contactos

La condición de CT con $k=4$ da el ejemplo de la hipótesis para
las transversales. La reducción de los pesos mayores que tres usa que
tendrían que pertenecer al mismo rayo que todos los triples.
En el orden propuesto, si un rayo activo necesita repartir en dos
capacidades positivas, quedan al menos ocho unidades a la derecha.
Esto también garantiza la masa disponible en el rayo mixto anterior
para el intercambio entre rayos.

Verifiqué la lista de excepciones distinguiendo si hay unos. Si los
hay y los treses caben entre ambas capacidades, para cada resto impar
se puede reservar un uno. En el caso de dos restos impares, se
dispone de un número positivo par de unos. Sin unos se necesitan
cantidades pares de treses a ambos lados, con la excepción adicional
$(1,1)$. En las cuatro excepciones de la lista los dos o tres
treses de la esquina proceden de las partes residuales, porque los
$P$ treses por triples anteriores caben en la tira ordinaria de la
izquierda.

Al repetir a la misma abscisa, la tira horizontal anterior es ordinaria,
con marcas internas que sirven a su última columna. Al desplazarla, esa
columna solo ve a la nueva tira vertical desde la fila tres, donde la
primera columna tiene edades al menos dos. Esto también protege la
última columna de la pareja antigua de la izquierda, aun cuando en ella
se tenga edad tres. La primera columna de la antigua tira vertical
ordinaria admite una esquina simple con $a=2$. Para $a=1$ basta que
su primer rectángulo tenga altura dos o tres. El intercambio con tres
unos resuelve el caso restante.

Al pasar a otro rayo, la franja residual en la base comienza en
$3P+X_j$ para el mixto anterior $j$. Todas las posibles marcas de las
tiras verticales anteriores en esa base están en una misma clase
módulo tres. El corrimiento por una parte corta evita la clase y no
hace que ninguno de los primeros $P$ inicios necesite reserva en el
tramo residual. Alterar una antigua tira de puros unos por el
intercambio no crea marcas nuevas en la base.

## Recuento de reservas

Al liberar los cuadrados de protección en un corte que se va a
separar, los rectángulos de tres filas se pueden bajar sin perder las
vecinas a la derecha. Las alturas pares hacen innecesaria la plaza
adicional de TC. Los cuadrados perdidos por las reservas de I caben en
$Q-C$ por $2N_1\le M$. Reconté las edades de los dibujos con los
dominós modificados. En II la entrada inferior derecha de $V$ necesita
que la siguiente celda a la derecha tenga edad exactamente uno. La
redacción final lo exige expresamente y los dominós horizontales lo
cumplen. En una rotación de la pareja se cambia a III, con sitio para
tomar además el cuadrado de tres por tres de arriba, incluso en el
caso mínimo $Y_i=8$ con un uno al final.

La tercera reserva de I se paga por un tres que empieza en $3P$.
Se tiene $X_i\ge4$, no hay parte corta ni ocurrió un intercambio que
quitase la excepción. Si $X_j>0$, su inicio precede al tramo residual.
Si $X_j=0$, el primer rayo es activo y se dio prioridad a una primera
inserción con tres residual. Como su tira horizontal era vacía, ese
tres comenzó en la vertical y ya aseguró la base de la primera columna
residual. En ninguno de los dos casos se necesita una segunda reserva
por el tres que empieza en $3P$.

## Control

Escribí y ejecuté [mi programa](revision_esquinas_para_masas_pares/prueba.py)
antes de consultar el del autor. Verifica por sumas de subconjuntos
215 176 datos con capacidades pares, incluidas 288 excepciones, y
ensaya 56 092 intercambios de un tres por tres unos con reserva de
un uno en la primera capacidad.

Para las cinco esquinas recalcula las edades y el histograma de las
uniones, con 2 496 tableros locales y 1 434 208 entradas. A la izquierda
se ensayan rectángulos de altura cuatro incluso si antes de separar
no estaban protegidos en la última columna. A la derecha se dejan
solo las protecciones pertinentes de las primeras parejas, o se
intercalan hasta dos inserciones ordinarias a la misma abscisa.
Se prueban también 512 inserciones posteriores a otra abscisa.
Los ensayos son locales y no presuponen geometrías realizables.

Reproduje el registro del autor. El [registro independiente](revision_esquinas_para_masas_pares/prueba.log)
se reproduce desde el directorio de la nota con Python 3.10 o posterior
y aserciones activas.

~~~sh
python3 -B revision_esquinas_para_masas_pares/prueba.py | diff - revision_esquinas_para_masas_pares/prueba.log
~~~
