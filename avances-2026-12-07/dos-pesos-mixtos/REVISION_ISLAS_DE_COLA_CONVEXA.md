# Revisión de Islas de cola convexa con separación arbitraria

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](ISLAS_DE_COLA_CONVEXA.md).
El resultado se sostiene como candidato a mano.

La columna más próxima a la derecha tiene una marca superior en la última fila.
Hasta la primera marca de esa columna, las distancias se obtienen restando
la suma de coordenadas de la celda a la diagonal de las marcas inferiores.
Más arriba los dos avances son menores que $a$.
Así las únicas diagonales altas son las que cumplen
$x+y<na+\rho$, enteramente contenidas en el rectángulo.
La inversión por segundas diferencias usa dos valores nulos
inmediatamente después del soporte. La suma de las multiplicidades
se reduce a la primera diferencia en el extremo izquierdo.

Verifiqué también los cuatro rectángulos exteriores. Por franjas verticales
se cubren sin solapamientos los intervalos a izquierda, entre los lados
del rectángulo central y a derecha. Los destinos posibles a la derecha
satisfacen $x\ge W+a-1$ e $y\ge a-1$.
Arriba alcanza la cota $y\ge H+a-1=l+1$.
De hecho se conservan todas las edades del rectángulo central.
Si una celda tenía camino a la diagonal $l$, ninguna marca exterior
la mejora. Si usaba dos avances menores que $a$, su destino era la
primera marca alcanzable en la columna más próxima. Cualquier
marca derecha tiene abscisa al menos $a$ unidades mayor que la de ese
destino. Cualquier marca superior tiene ordenada al menos $a$ unidades
mayor. En cada caso el aumento excede al ahorro posible en la otra
coordenada. Las marcas de fuera del cuadrado quedan demasiado lejos.

### Control independiente

Antes de leer el control del autor preparé y ejecuté
[un programa](revision_islas_de_cola_convexa/prueba.py)
que identifica las marcas por congruencias y calcula todas las
distancias del rectángulo central por comparación directa.
En cada celda permite también todos los destinos compatibles
con las tres cotas de los rectángulos derecho y superior
y una cota más débil para salir del cuadrado.
El [registro](revision_islas_de_cola_convexa/prueba.log)
incluye 1 020 casos y 3 046 910 celdas para $2\le a\le18$
y $2a-1\le l\le8a-2$.
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_islas_de_cola_convexa/prueba.py
~~~

## Segunda vuelta

Releí la protección aun marcando todo el exterior y la inserción
en un patrón regular. Las particiones indicadas y el margen bastan.
Verifiqué el cálculo por desplazamientos de máscaras del programa
del autor y reproduje su registro en 595 rectángulos centrales,
36 cuadrados completos y mil sucesiones convexas. Ambos controles
son auxiliares. No encontré objeciones pendientes.
