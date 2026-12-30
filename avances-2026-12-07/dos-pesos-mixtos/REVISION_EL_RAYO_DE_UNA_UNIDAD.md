# Revisión de El rayo de una unidad residual

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Órdenes y tiras

Revisé [el texto](EL_RAYO_DE_UNA_UNIDAD.md) en dos vueltas.
Si quedan al menos dos rayos pares después de separar $R$, el
orden prescrito deja toda altura anterior a los últimos dos en
un valor impar de al menos tres. Con menos de dos rayos pares
no se cumple el umbral de 85. En el orden II, $D$ no es activo,
por lo que un paso de ese rayo tiene un uno residual para colocar
en la tira vertical de altura uno. En el orden I, la compensación
aislada en $R$ con altura menor que ocho deja a su izquierda un
mixto $j$ precedido por masa al menos $G-13$. La compensación
horizontal en la última inserción que la requiera solo puede
necesitarse cuando el mixto anterior es el penúltimo, de altura
uno o dos. En ambos casos sobran los seis treses de
[Compensar las esquinas](COMPENSAR_LAS_ESQUINAS.md), §4.

En la columna aislada del orden I las edades derechas en las
esquinas son $2,1,2,1,0$ y $2,1,2,1,2,1,0$ desde abajo.
En la primera son suficientes los dominós que comienzan en cero
y dos. En la segunda, los de cero, dos y cuatro. Las posiciones
siguientes que puedan necesitar dominó comienzan en cinco y
siete respectivamente. Los primeros encuentros a la izquierda
de la tira vertical por encima de la parte horizontal se hacen
con edades de al menos dos. No se pide nada en la parte superior
de la tira horizontal. El recuento de los dos dibujos coincide
con dos y tres copias de $[3]^2$.

## 2. Sueltas y reservas

Para el §3 verifiqué el recuento con $l$ unitarios de un solo rayo.
Una transversal ya cobrada por un encuentro con $R$ puede cubrir a
lo sumo una de las $l$ parejas desde cada otro unitario, quedando
al menos $l-1$ por cada uno de ellos. Si $l=2$, los tamaños pares
de hasta ocho se cubren con la paridad de $S$ y las cotas por
pareja del texto. La paridad se sigue también de que el área
residual es par porque solo un rayo tiene masa impar. En la
columna aislada, $m$ pedidos dejan hasta $m+1$ intervalos. El
número de longitudes impares es par, luego no supera $n$.
En el orden II una petición a las últimas seis columnas viene
después de los $P$ iniciales y de más de veinte treses residuales,
lo que garantiza $n\ge6$. Una petición ocupa dos posiciones
consecutivas y no alcanza otra petición.

En la segunda lectura comprobé que los cuadrados en ninguno de
los órdenes necesitan una pareja positiva de altura uno para
proteger rectángulos de altura cuatro. El argumento usa la cota
con índice $j+2$ de [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md),
§3. Las capacidades básicas de los rectángulos de altura tres no
exigen nada en la columna aislada o en el último tramo de altura
uno. En el único caso especial del §5 con dos unitarios juntos y
otro en $R$, sirven las primeras dos parejas impares con capacidad
positiva. Al liberar protección se libera una altura par, lo que
mantiene las plazas. Para las reservas por las inserciones de rayos
de solo triples, las partes de las parejas de triples se protegen
con las bases desplazadas y las residuales se cobran una sola vez
en el presupuesto global. No vi objeciones pendientes.

## 3. Comprobaciones auxiliares

Antes de consultar el código del autor preparé el
[control independiente](revision_el_rayo_de_una_unidad/prueba.py).
Desde su carpeta con Python 3 y aserciones activas se puede
reproducir el [registro](revision_el_rayo_de_una_unidad/prueba.log).

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Verifiqué 1512 entornos de las dos esquinas, todas las 317 810
listas de intervalos disjuntos de largo dos en longitudes pares de
2 a 26, las cotas de sueltas hasta 200 unitarios exteriores y
44 633 márgenes de compensación. Después reproduje el registro del
autor. Estos ensayos no forman parte de la demostración.
