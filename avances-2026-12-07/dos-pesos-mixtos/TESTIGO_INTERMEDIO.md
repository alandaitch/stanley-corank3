# Un testigo intermedio para las ternas con dos pesos menores cercanos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Sea $N$ simple de rango tres con pesos enteros positivos. No limitamos el tamaño de sus rectas. Sean $C$ la constante de [Umbral absoluto](UMBRAL_ABSOLUTO.md), en adelante UA, y $L=100C$.

Para cada terna colineal sean $x\le y\le z$ sus tres pesos. Suponemos que al menos una de las dos condiciones siguientes se cumple para esa terna.

1. $Lx\le y$.
2. Existe un punto del matroide de peso $b$ tal que
$$
 Lx\le b\le z/L.                                               \tag{1}
$$

**No importa en qué recta está ese punto.** Puede usarse el mismo para todas las ternas que lo admitan.

**Teorema.** Bajo esta disyunción el vector $h$ del dual de la expansión de $N$ es una O-sucesión pura. Existe una pila de rayos reales con cualquier punto de peso máximo elegido al final y con un bloque máximo expuesto en la última palabra.

En particular se admiten ternas de pesos $(x,x,z)$ con un testigo adecuado. Por ejemplo, para $L$ entero se puede tomar una familia de ternas de pesos $(1,1,L^2)$ con un único punto adicional de peso $L$ en ninguna de ellas y sin otras ternas. La primera condición por sí sola no cubre esas ternas.

**Corolario.** Si cada par de valores sucesivos en el conjunto ordenado de pesos distintos tiene razón a lo sumo $H\ge1$, basta
$$
 H L^2 x\le z
$$
en cada terna colineal. En efecto el primer peso que alcanza $Lx$ existe, tiene predecesor menor que $Lx$ y por tanto pesa a lo sumo $HLx\le z/L$. Aquí no hay restricción adicional sobre el peso intermedio de la terna.

## 2. Cotas en la escala actual

Aplicamos la inducción de [Separación por terna](SEPARACION_POR_TERNA.md), en adelante ST, con la disyunción en lugar de la primera condición sola. Fijamos un punto máximo $f$ y denotamos por $W$ el mayor peso de los demás. Se usa la misma escala $\delta=1/(10C)$ de ST. En rango menor que tres se mantienen la palabra de un bloque cuando hay otros puntos y el ideal vacío.

Toda terna satisface $Lx\le z$. Además, en la instancia actual, $Lx\le W$. En el primer caso de la disyunción esto se sigue de $y\le W$. En el segundo, el testigo pesa menos que $z$ y por lo tanto no puede ser el máximo elegido $f$.

Sea $w_1\ge w_2\ge\cdots$ la lista de pesos de cualquier parte de una recta. La condición $Lx\le z$ implica $Lw_{i+2}\le w_i$ siempre que existan los tres términos. Luego
$$
 \sum_{i\ge3}w_i\le\frac{2w_3}{1-1/L}
 \le\frac{2W}{L-1}\le\delta W .
$$
La suma es cero si no hay tercer término. Aunque el testigo pueda estar fuera de la recta, todas sus ternas pertenecen al sistema actual y la comparación con $W$ sigue disponible. Para una lista sobre una recta en la que todos los pesos sean a lo sumo $A$ tenemos también
$$
 \sum_{i\ge1}w_i\le\frac{2A}{1-1/L}<3A.
$$

## 3. Conservación de los testigos en la inducción

La disyunción no se hereda en general por restricciones arbitrarias. En **ambos** llamados de la prueba de ST se retira al $f$ actual. Luego el máximo $z$ de toda terna que sobrevive pesa a lo sumo $W$. Todo testigo de (1) para esa terna tiene peso a lo sumo $W/L$.

- En la rama de un intervalo vacío de UA, la inducción conserva todos los pesos menores que $a_iW$ y un único superior. Se tiene $1/L<a_i$ para cada $i$ por la definición de $C$.
- En la otra rama se conservan todos los pesos menores que $W/2$ y el centro adelantado.

Por tanto se conservan los testigos necesarios en cada una de las restricciones a las que se aplica la hipótesis inductiva. Nunca hay que demostrar la disyunción para la base ampliada considerada por los lemas de salida ni para una restricción elegida de otra manera.

## 4. Las dos ramas

Si el intervalo $[a_iW,d_iW]$ está vacío, no hay tres superiores colineales por la cota de la cola en §2. Por las rectas de cada superior la masa de los grupos de inferiores es menor que $3a_iW$. La cota de [Cociente acotado](COCIENTE_ACOTADO.md) alcanza, pues $d_i=10C_{1/d_i}a_i$. La inducción para los inferiores con cualquier primer superior solicitado ofrece la misma entrada por un extremo máximo que en ST. Así se aplica literalmente ST, §3.

Si los cuatro intervalos están ocupados, normalizamos por $\delta W$. Los centros tienen peso normalizado al menos cuatro. Las rectas por dos centros tienen aporte de base de masa a lo sumo uno, por §2. Los grupos de base ordinarios pesan menos de doce, aplicando la última cota de §2 a las letras de base de la recta. Ningún bloque ordinario puede ser el bloque máximo de la palabra de $f$ porque $M=1/\delta>12$. El bloque máximo se sigue obteniendo con un centro $g$ de masa individual al menos $M-1$. La inducción adelanta ese $g$.

Solo cambia en ST, §4, la cota de los ordinarios, de cinco a doce. Su masa sigue siendo menor que $M/2$. En el caso P se toma $q=12$ y en M se mantiene $q=\kappa M+1>12$. El error de ventanas en P sube en catorce y queda todavía por debajo de $\varepsilon M/4$ porque $\varepsilon M\ge10^5l$. No cambian los aportes máximos por interior, las guardias ni la elección del auxiliar móvil. La propia cota de zona del centro fijo usa la masa de base por dos centros y sigue siendo la de ST.

Así se conserva la salida por un extremo máximo en las dos ramas. La pila da la serie y la pureza como en ST. $\square$

[Revisión independiente](REVISION_TESTIGO_INTERMEDIO.md).
