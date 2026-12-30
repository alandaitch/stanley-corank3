# Revisión de Tiras de cuatro filas y transversales de masa seis

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Revisé dos veces [la nota](TIRAS_DE_CUATRO_FILAS.md), incluida la
corrección de los §§4–5 propuesta durante esta revisión. Tras ese cambio
no encuentro brecha en la prueba a mano. Mi evaluación de la corrección
tiene la salvedad de que contribuí a formularla.

## Primera vuelta

Contraste con CT y TD. La retirada de pesos cuatro y cinco deja partes de
altura a lo sumo dos y conserva el primer rayo cuando hace falta. Se
puede prescribir ese rayo en los órdenes de CT y, si contiene la única
masa impar, trasponer el resultado. Por el numerador de CT, (1), cada
fusión de dos unitarios descuenta exactamente un cero. Los trece tipos
dan (3) y (7). Los desniveles impares exigen precisamente $h$ sueltas
por el argumento de TD.

En (4) se descuentan a lo sumo $5G$ para pasar del área a dos veces
las alturas comunes empezando en la tercera y luego $6G$ por la
reserva de tres filas y el redondeo. Si solo una capacidad sufre al
truncar, la pérdida adicional es a lo sumo $2G$. La protección a la
derecha por cuadrados basta para las dos filas inferiores. Para
$\alpha=1$ basta el único cuadrado previsto. Verifiqué (5) y la
distribución de las ganancias de (6). Una primera copia en una pareja
impar con plaza aporta uno y después se gana por pares. El coste es
a lo sumo $x$ si hay suficientes primeras copias y $2x-O$ si faltan.

**Problema detectado.** El texto inicial afirmaba $O\ge L/2-2$ con
una sola masa impar. Para masas $(86,1000,1)$ las 500 parejas del
penúltimo rayo tienen altura uno. Si hay 43 dobles en el primer rayo,
500 en el segundo y un unitario en el tercero, se puede colocar ese
unitario en 43 transversales $122$ con emparejamiento entre dobles
de los dos primeros rayos, completando las demás parejas por rectas
ordinarias. Entonces $x=\beta=43$ y la fórmula inicial solo daba
$O=42$ en ese orden. La hipótesis de masa se cumple con $s=87$.

## Segunda vuelta

El §4 revisado aumenta una capacidad cuando $b_j\ge3$ y $b_{j+1}=1$.
En esa posición $\ell_j=0$. En efecto, (4) impide que haya una capa de
altura cuatro en la pareja anterior y también en la actual. La nueva
copia necesita protección solo en la fila inferior, donde la garantiza
la primera columna sin marca de la pareja siguiente. Si esa celda es
de un dominó se lo reserva antes de partir los demás. En las otras
filas sin vecina a la derecha la edad es a lo sumo uno.

Si la única masa impar es uno, las primeras $L/2-D_*$ parejas tienen
altura común impar de al menos tres y la última de ellas usa precisamente
la plaza añadida. Por tanto $O\ge L/2-D_*\ge42$. Si la masa impar vale
al menos tres, solo podría faltar la última de las $L/2$ parejas y
$O\ge L/2-1\ge42$. Esto alcanza en el §5 para $z=1,m=2$. Para
$z=0,m=1,g_*=1$ cada $122$ usa un doble fuera del penúltimo rayo, sin
repeticiones, dando $\beta\le y-D_*$. Así (6) vale también en esa rama.
Revisé el descuento de dos parejas mixtas exteriores por $1122$ en
(8), los extremos de (9) y las cuentas para $z=2,1,0$. En particular
si $z=2,m=1$ y $e+2d_1<12$ se tiene $d_2\ge42-e-d_1\ge31$, de donde
$d_3\ge e+12$.

## Comprobaciones

Preparé el [control independiente](revision_tiras_de_cuatro_filas/prueba.py)
antes de leer el del autor. La versión final aplica la plaza adicional
a todos los órdenes en que aparece el salto indicado. Calcula los
objetivos por la suma de productos de CT, (1), y las edades desde las
marcas efectivas por recurrencia sobre columnas. Comprueba además la
cota de uno en los bordes. Usé 142 tableros y 2 539 453 celdas, con
ocho casos de $B<L$, incluido el ejemplo anterior y otros de
$x=\beta=42,48,100$. También probé familias de triples de dobles con
emparejamientos cíclicos, tanto truncados como completos, y particiones
mixtas de las parejas entre rayos. Reproduje asimismo las 123 pruebas
del control del autor. Los controles son auxiliares.

Desde la carpeta de la nota se reproduce mi [registro](revision_tiras_de_cuatro_filas/prueba.log)
con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B revision_tiras_de_cuatro_filas/prueba.py | diff - revision_tiras_de_cuatro_filas/prueba.log
~~~
