# Revisión de Diagramas en L dentro de cuadrados finitos

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](DIAGRAMAS_EN_L_FINITOS.md).
El lema TDRL1 se sostiene como candidato a mano.

Para el ancho $a+u$ con $u>0$, al quitar el cuadrado de
lado $a$ las dos franjas completas tienen suma de lados $2a$
o $2a+1$. La distancia a la segunda marca está por tanto
acotada por $2a-1$. La altura requerida para los anchos
individuales se puede uniformar porque son finitos.
Al agrupar $b$ columnas el cambio de altura es acotado
uniformemente. Una sola columna de extremo puede ir aparte,
lo mismo que las del grupo incompleto. El número total
de celdas excepcionales es entonces lineal en el lado,
y esto se conserva al tomar su entorno de radio fijo.

En la notación del §3 se tiene $\alpha=s-q$ y $\beta=t-q$,
positivos. Verifiqué la cancelación de los segmentos de base.
La tapa baja de $(i-1,j-1)$ tiene ordenada
$jr-i\beta$ y empieza en $ip-j\alpha$.
La tapa alta de $(i,j-1)$ empieza en $ip-j\alpha+\alpha$
a la misma altura. Las dos completan el ancho $p$.
Si la primera falta por $i=0$, se deja un tramo de ancho
$\alpha$ a la izquierda. Con $j=0$ se deja la base entera.
Al terminar por arriba las tapas contiguas cubren entre
$x_*+u$ y $nu$. Las últimas tapas bajas tienen abscisas entre
$np-(j+1)\alpha$ y $np-j\alpha$, a alturas
$y_*+v+jr$. Esto corresponde a los escalones derechos.
Las fórmulas incluyen el caso $n=1$.
El perímetro de la unión de diagramas en contacto con el
relleno es lineal en $P$. Toda mejora debida al relleno
se inicia en su entorno de radio $D$.
Como $n/P$ tiene límite positivo, dividir por el área da
la consecuencia para funcionales.

### Control independiente

Antes de leer el programa del autor preparé y ejecuté
[el mío](revision_diagramas_en_l_finitos/prueba.py).
En lugar de contar aristas, recorre las filas del cuadrado.
En cada fila compara la unión de intervalos de los diagramas
con los intervalos restantes de las seis regiones.
Recalcula el numerador por segundas diferencias y descarta
atajos entre diagramas comparando los desplazamientos
de las marcas con las dos esquinas máximas de la L.
Se usan todas las desigualdades sobre los parámetros,
en particular $p<t$ y $r<s$.

El [registro](revision_diagramas_en_l_finitos/prueba.log)
incluye 598 bloques de alturas consecutivas para $2\le a\le24$
y 5 460 cuadrados para $2\le p,r\le10$,
$1\le u<p$, $1\le v<r$ y $n=1,2,3,6$, sujetos a las
hipótesis del lema. Se reproduce en Python 3.10 o posterior
con aserciones activas.

~~~sh
python3 -B revision_diagramas_en_l_finitos/prueba.py
~~~

## Segunda vuelta

Revisé nuevamente el contorno y las cotas de área.
El control del autor usa una cuenta directa de multiplicidades
por celda y distancias por recurrencia. Reproduje el registro
en 990 bloques y 1 596 contornos. Los controles son auxiliares.
No encontré objeciones pendientes.
