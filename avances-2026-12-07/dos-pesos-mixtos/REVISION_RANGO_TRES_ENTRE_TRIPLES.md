# Revisión de Rango tres entre los triples con ciento cuarenta unitarios

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Leí dos veces la [nota](RANGO_TRES_ENTRE_TRIPLES.md), preparé un
[programa propio](revision_rango_tres_entre_triples/prueba.py) antes
de leer el del autor y después reproduje el registro original.
En las dos lecturas iniciales pasé por alto el error del promedio
en el §3.4. El autor detectó ese error. Propuse la reparación por
reparto desigual y verifiqué la nueva versión del apartado.
No encontré una brecha pendiente.

## 1. Incidencias

Usé las identidades de Tres pesos y dos caídas. En una recta con
$t_L\ge2$ se pueden cobrar por separado $2b_L$ y $t_L-2$ además de
$2(t_L-1)+(u_L-1)_+$, ya que la diferencia restante es
$\min(1,u_L)$. Por eso la mejora de $m-2$ se suma a la cota que cobra
tres por doble. La primera cota inferior de $\tau$ en (3) usa que una
recta distinta de la elegida de $m$ triples toca a lo sumo un triple
de ella. La segunda multiplica por $2/m$ el recuento de parejas en cada
recta. Las diferencias que dan (4) son $(t-3)^2$ para $m=2$ y al menos
$(2m-5)(t-m-1)$ en el resto. En (5) al pasar a
$(t-m)u+(m-2)\tau-2$ se rebaja la cota en
$(m+1)(\tau-t+2)\ge0$. Para $m\le10$ y $e\le5$ sirve
$(10{,}5-m)(m+1)\le34$ y para $e\ge6$ el menor valor de la última
expresión se da en $u=140,e=6$.

## 2. Margen y piezas

En las franjas de altura tres, con cantidades no crecientes retiradas
desde la izquierda, el largo común es la diferencia positiva entre
el menor extremo derecho y el mayor izquierdo. La pérdida respecto
del área se acota sumando dos veces la variación de cada extremo y tres
celdas por terna. En la terna final incompleta basta la variación del
extremo derecho al agregar ceros. Una franja por terna deja como máximo
dos intervalos en cada fila. Esto justifica el descuento de $2W$ para
los dominós. En el §3.2 los cuadrados se retiran en un ideal de índices,
por lo que estas condiciones sobre las filas quedan satisfechas.

Verifiqué los tres bloques de edades del §3.3. La fila previa al inicio
de cualquiera de las repeticiones coincide con la del primer empalme.
Todas las celdas de edad dos tienen sucesoras internas distintas de cero.
La contribución inicial es $(24,22)$ y cada repetición agrega $(17,15)$.
En el §3.4, si se toma el segundo término del mínimo, (5) implica
$s\ge\lfloor\tau/2+2\rfloor$, luego $m'\ge3$. En la primera versión se
sobreestimaba la altura de las primeras 24 columnas con un promedio
que no se deduce de las dos cotas disponibles.

La cota $B_1+B_2\le W-2\tau$ sí se obtiene excluyendo las dos rectas,
que aportan a lo sumo $t-1$ en total a la suma de $(t_L-1)_+$.
De ahí $B_2\le W/2-\tau$. Con $X=\lceil W/2\rceil+\tau$ las columnas
8, 16 y 24, contando desde uno, tienen alturas al menos
$X-7,X-15,X-23$. Al descontar cinco y dividir por seis, los restos son
tres valores distintos de una misma paridad y suman a lo sumo nueve.
Así la suma de capacidades enteras alcanza al menos
$$
 (3X-60-9)/6\ge W/4+\tau/2-11{,}5
 \ge W/6+\tau/2+1/2
 \ge\left\lceil (M+\tau)/2\right\rceil
$$
para $W\ge145$. También se obtiene la igualdad corregida
$\lfloor X/2\rfloor-11$, pues los restos suman seis si $X$ es par y
nueve si es impar. El reparto de la nota usa exactamente $a'$ bandas,
con parámetros no crecientes como requiere el cálculo de los intervalos.
La capacidad después de retirar las bandas basta por la cuenta de la
nota. En particular si $m'<M$ los tres primeros grupos conservan al menos
$9+6+3=18$ contra un resto de a lo sumo 16. La pérdida de $2W$ para
dominós está incluida porque
$\Lambda-\sigma+3s-19a'-3j-2W-2(m'-j)$ es al menos
$2{,}5W-57-3(M+1)>0$.

En el §4 la mejora del factor $a+3$ a $a-3$ emplea
$b-2\tau-I\ge S-u-p$. Para $v\ge36$ verifiqué ambos extremos de la
cuadrática con $a\ge3$ y el caso separado $a\le3$. Para $14\le v\le35$
la cota de parejas transversales en una recta sin triples y masa al menos
cuatro da $u_L-1+b_L/2$, suficiente incluso si $u_L=0$. La desigualdad
final en $v$ tiene su menor margen en $v=14,u=140$.

En el §5, en la primera columna de las tres de protección no aparece
ninguna marca. El extremo inferior de cada columna vertical contigua
conserva la edad dos aun si varían los anchos entre ternas.
Los intervalos de valores de $D$ para $h'$ y $h'+1$ se solapan o son consecutivos
ya que $k-3\ge5$. Si queda $d'>0$, la condición de área equivale a
$3d'+2k\le k(B-6P)$. Al escribir $B-6P=3c+r$ con $0\le r\le2$
se deduce $d'\le ck$, como se necesita.

## 3. Control de pocos exteriores

En (8) la recta de $m$ triples distinta de $A$ ahorra al menos $m-2$
por cada uno de esos triples, incluso si uno está en $A$, pues reúne
en ese caso al menos $m-1$ exteriores. Las rectas de dos puntos contadas
por los dobles exteriores tienen masa tres y son distintas entre sí.
Cuando no hay dobles exteriores, una recta sin triples diferente de $A$
y de masa al menos tres contiene una pareja de unitarios exteriores o
un unitario exterior con un doble interior. Son precisamente las cotas
usadas para restringir las filas tercera a quinta.

Mi verificador comienza por $s$, el número de exteriores. Si $v<14$
entonces $s\le2v+6\le32$ por (4). En otro caso $s\le k<36$.
Se eligen después $v,h',j,e=t-m,m,b$ y se controla cada expresión en
$u=140$ junto a su coeficiente lineal. Los tamaños de las cinco familias
y los mínimos por separado coinciden exactamente con la tabla del §6.

Para las piezas calculé las distancias a las marcas por desplazamientos
de uno y dos pasos. El [registro](revision_rango_tres_entre_triples/prueba.log)
incluye 129 parámetros de banda y 28 341 pilas de borde de varios anchos.
Estos ensayos complementan las comprobaciones locales de la prueba.
Desde la carpeta del programa se reproduce con

~~~sh
python3 prueba.py | diff - prueba.log
~~~
