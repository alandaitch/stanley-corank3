# Revisión independiente de Borde de tres por tres

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones al alcance de
[Borde de tres por tres](BORDE_DE_TRES_POR_TRES.md).
Se verificó el caso con pesos arbitrarios, cuatro caídas y exterior
suficientemente grande. La prueba es asistida por cómputo. En la
primera vuelta se precisó la incorporación de los rectángulos
grandes de la zona excepcional a la reserva.

## 1. Certificados y contactos

Antes de leer el programa y las salidas de la nota preparé y ejecuté
un [control independiente](revision_borde_de_tres_por_tres/prueba.py).
Leí los datos de las marcas como parte del enunciado del certificado.
Para obtener las edades hice uniones de las traslaciones de esas
marcas por todos los vectores $(-i,-j)$ con $i+j=d$, antes de pasar
al siguiente $d$. Los dominios son ideales de orden, por lo cual las
distancias así calculadas no requieren pasar fuera de la pieza.
Verifiqué las orillas, las dimensiones y las cuentas de las
93 piezas, de área total 67 910. La pieza T de dos cortes es un
cuadrado y, como toda T, se usa solo en el contorno.

Los cruces que forman cada T están sobre el contorno noreste.
Una celda de otra pieza que entra en la T desde la izquierda o
desde abajo necesita al menos tres pasos para llegar a una de sus
marcas. Lo mismo vale en las interfaces entre piezas rectangulares
ordinarias. La zona excepcional es un subconjunto superior del
tablero, también después de retirar rectángulos enteros por la
izquierda y por abajo. Allí bastan los contactos con orillas
entrantes de edad al menos uno si no hay índices de tamaño uno,
pues cada marca aporta sus dos predecesoras sin colisiones.
La posible disminución de edades fuera de esa zona afecta solo
a distancia acotada. Reservar diez pasos impide que cualquiera de
las sustituciones intervenga en este cambio.

## 2. Área y ajustes

En la segunda regla del bloque excepcional los dos índices grandes
pueden aportar un producto de tamaños comparable al área total.
Los rectángulos que se retiran tienen ambos lados al menos $J$,
salvo cuando están vacíos. Se incluyen en la reserva. La parte
restante queda con dimensiones acotadas en función de $J$ y de
las cotas fijas de sobrantes. Así se justifica el coste
$O_J(W)$ de los interiores fuera de la reserva. Aparte de ese
coste, los restos de la división en cuadrados de lado $L$ ocupan
a lo sumo la fracción $2(L+11)/J$. Los cuadrados inmovilizados
cerca de la zona excepcional son $O_J(1)$.

Al añadir $t$ piezas D4 y $f-4t$ piezas D1 se aportan
$(f,2f-t)$. Las D2 corrigen la segunda coordenada y quedan
aún $A/(2L^2)$ cuadrados disponibles, como mínimo, para los
ajustes finales. Para realizar $(-1,0)$ se agregan a cuatro A
y nueve B otras 109 piezas M0 y 188 M3. Para $(0,-1)$ se
agregan 110 y 187. El coste máximo por unidad en cada coordenada
es 310 y la cantidad necesaria es inferior a $A/(2L^2)$ por la
elección de $J$.

## 3. Tablero ordinario y centro

En ausencia de pesos pequeños el cobro por parejas usa
$3(m-3)+6=3m-3$ unidades. Es todo el presupuesto con los pesos
rebajados. Cualquier rebaja estricta habría liberado al menos una
unidad adicional desde un saldo no negativo. Las transversales de
un centro elegido son parejas incluso cuando existe una recta
larga. Al pasar de un rayo al siguiente la nueva lista de partes
es un prefijo de la anterior, suficiente para el contacto.
Con pesos pequeños y $F+F_2$ acotado solo puede quedar un punto
pequeño. Al menos uno de los demás pesa cuatro o más por la
reducción de Tres colas. Todas las rectas por él que evitan al
pequeño tienen corte positivo, dando la contradicción de la nota.

Para los déficits se usa la prueba de Diferencias, §2, una
potencia más allá de la congruencia allí enunciada. El término
del conjunto vacío empieza en grado $n=r+3$, por lo cual en grado
$r+1$ sigue valiendo la identidad. A la izquierda se tiene
$-3h_r+3h_{r-1}-h_{r-2}=-q_0+2q_1-q_2$, de donde resulta el signo
negativo de $m_2$ en el segundo déficit. La ampliación del tablero
no modifica $q_0,q_1,q_2$. En el grado $r-5=W-2$ hay exactamente
$g_2$ celdas añadidas en esa diagonal, compensadas por las edades
seis. A grados inferiores no llega ningún cambio.

En la rama de un centro de peso arbitrario, las transversales
de masa a lo sumo seis aportan $[3]^2$ salvo las que tienen un
peso menor que tres. Después de aplicar Centros con dobles hay
solo $O(W)$ de esas excepciones. Cada punto pequeño está en al
menos la quinta parte de tantas transversales como puntos haya
fuera de su rayo. Se cumplen por tanto las hipótesis de crecimiento
requeridas para los déficits. Para un peso al menos seis se usa
el umbral seis de Contacto y la hipótesis sobre las caídas.

## 4. Reproducción

Como comprobación auxiliar se compararon por enumeración las
diagonales del tablero antes y después de la modificación del
§5 en 4 375 configuraciones con dos cortes mayores que dos.
Cincuenta contienen un único hueco. Este ensayo no interviene en
la demostración. El [registro](revision_borde_de_tres_por_tres/prueba.log)
se reproduce desde la carpeta de la nota con

~~~sh
python3 -B revision_borde_de_tres_por_tres/prueba.py piezas_borde_de_tres_por_tres.txt | diff - revision_borde_de_tres_por_tres/prueba.log
~~~

Después del control propio leí el verificador de la nota, basado
en la recurrencia local, y reproduje también su registro.
