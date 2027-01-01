# Revisión de Compensaciones cuando una masa residual es impar

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [la nota](COMPENSACION_CON_MASA_IMPAR.md), en particular los cambios
respecto de [Compensar las esquinas](COMPENSAR_LAS_ESQUINAS.md), CE.
El rayo de masa impar queda al final. En él no hay tira vertical y no puede
haber excepción. En todos los demás la capacidad vertical $Y$ es impar
y al menos tres. El número de treses pedidos cuando no hay unos es impar.
En las dos capacidades el mínimo de plazas de treses con la paridad
correcta es cero en $X$ y uno en $Y$. Si hay que perder una plaza por
paridad en ambas capacidades, solo puede fallar el reparto dentro del
máximo total cuando los treses usan todas las plazas. En ese caso ambos
restos son impares y suman dos, de donde ambos valen uno. En las otras
tres excepciones ni siquiera caben todos los treses. Esto recupera
exactamente la tabla de CE. En el intercambio desde una tira anterior de
unos hay al menos tres unos. Una excepción que haya entregado un tres a
cambio de esos unos ya no es excepción.

La pieza nueva para $Y=5$ tiene tres ceros, cinco unos, siete doses,
cuatro treses y dos cuatros. Coincide con $2[3]^2+[3]$. Su borde
derecho en las filas 0, 1 y 2 tiene edades 2, 1 y 2. La edad cero a su
derecha en la fila 1 deja intacto el uno. En las filas 0 y 2 basta que
no haya marca a la derecha. La esquina izquierda superior de la parte
vertical tiene edad dos y no tiene sucesora encima porque la tira mide
cinco. Todo el borde inferior carece de marcas. La vecina izquierda
de la tira vertical en las filas 3 y 4 encuentra edades 3 y 2, como
necesita la separación del tablero. No se pierde ninguna parte entera
de tamaño tres para usar la pieza corta. Se pagan dos dominós y a lo
sumo otra reserva, con dos treses y la petición que causó la rotación.

## 2. Segunda vuelta

Volví a comprobar la desigualdad (1) y su uso al liberar los cuadrados.
Para aplicarla se elige una inserción que necesita compensación u
opción I, así que su $g_i$ es par y positivo. Se tiene $G\ge3a+2$.
Los treses de esa inserción se pueden rastrear en la geometría inicial
porque los intercambios que la habrían modificado la resolvían por
rectángulos ordinarios. Para $n>a/2$ la cota de (2) antes del último
paso es $a^2+2n(a-n)+nd$. Basta $2n(a-n)\le a^2/2$ y $d\le2$.
El recuento ponderado de parejas y $G\ge3a+2$ dan
$B\ge a(G-2)/20$. Por $M\ge28(e+N_1)$ y $B\ge2M$ se conserva al
menos $11B/14$, que es al menos $G$ porque $a\ge28$ y $G\ge85$.

Para la ganancia requerida, antes de tomar la parte positiva,
$4x=L-J+12e+4N_1$. Por lo anterior no excede $2\beta$ y por
$J\ge2M$ tampoco excede $L$. Esto da las dos cotas requeridas para
[Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), §4. La liberación
en [Esquinas para masas pares](ESQUINAS_PARA_MASAS_PARES.md), §5,
cambia en un número par de filas el espacio libre de la pareja. Aun
cuando la altura total sea impar, las plazas ganadas por los cuadrados
que se retiran se cuentan exactamente al volver a llenar. La última
fila, si sobra, admite el dominó horizontal previsto. No vi objeciones
pendientes en la segunda lectura.

## 3. Programa independiente

Escribí el [control](revision_compensacion_con_masa_impar/prueba.py)
antes de consultar el código del autor. Desde la carpeta del control,
con Python 3 y aserciones activas, se reproduce el
[registro](revision_compensacion_con_masa_impar/prueba.log).

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Contrasté por sumas de subconjuntos 1 868 980 repartos hasta masa total
135, con 990 excepciones. Para la pieza nueva se comprobaron 32 400
entornos de borde, incluyendo casos con más vecinos que los requeridos.
Hay además 376 035 controles de las cotas, para $28\le a\le500$.
Después reproduje el registro del autor. Son controles auxiliares.
La prueba candidata es a mano.
