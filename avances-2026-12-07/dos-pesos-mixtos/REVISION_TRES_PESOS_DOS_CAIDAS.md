# Revisión de dos caídas con pesos uno, dos y tres

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Dictamen y alcance

Revisé [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md).
Conservo su notación, incluidas las cantidades $u,b,t,\tau,v,d$.
En la primera lectura no encontré brecha en la prueba candidata.
Los §§2–3 siguientes dan una mejora de la cota, a mano.

**Refuerzo candidato.**
El mismo resultado vale con $u\ge5000$ en vez de $u\ge1000000$.
Se mantienen todas las demás hipótesis.
En particular los puntos de peso tres deben tener rango tres.
Cada recta deja por lo menos ocho puntos fuera.

## 2. Caso $d\ge640$

En el §5 del original, antes de la última relajación del producto, se obtiene
$$
       \Lambda\ge \frac{u(d-18)}6-\frac{(d-5)^2}{24}.
$$
En efecto basta usar el cuadrado $(u-(d-5)/2)^2$ sin volver a acotarlo.
Por (6), $b+t\le u+2$ y entonces $d=v+b+t\le2u+2$.
Sostengo que
$$
         \Lambda\ge 67u+230d+215\ge67W+29(d+4)+99.               \tag{R1}
$$
Para la segunda comparación use $W\le u+3d$.
Para la primera, la diferencia entre la cota cuadrática y el miembro intermedio
es cóncava en $d$.
Multiplicada por $24$ vale en $640$ y $2u+2$, respectivamente,
$$
                  880u-3941185,\qquad 4u^2-12700u-16209 .
$$
Ambas son positivas para $u\ge5000$.

En particular la rama $g\ge0$ del §6 funciona sin cambios,
pues $F_1\ge\Lambda-(W+u)/2\ge4W$.
Para $g<0$ se tiene $K\ge v\ge(d-6)/2\ge317$ por (8).
Aquí se usa una recta de masa máxima, que deja al menos $v$ unitarios fuera.
Por (5), $D-J\le\tau$.
Luego $3D\le |B|+\tau$ porque $|B|=\Lambda+2D+J$.
De $|B|\le WK$ y $\tau\le v+4\le K+4$ se deduce
$$
        L_0\le\frac{4W}{3}+\frac{4\tau}{3K}+1
              \le\frac{4W}{3}+3 .
$$
Puesto que $p\le\tau+L_0$ y $\tau\le d+4$, se obtiene por (R1)
$$
          29p+4L_0+23W\le 29(d+4)+67W+99\le\Lambda .
$$

Si $p=0$ sigue valiendo $y=2D-J+L_0>0$.
Si $p>0$, por (7) se tiene $D\ge66\tau$.
También $D\ge132$.
Esto es inmediato para $\tau\ge2$.
Si $\tau=1$ entonces $t=3$ y $m=\max_L t_L=2$.
La penúltima línea de (7) da $D\ge u-2$.
Por tanto
$$
       24p\le24\tau+24L_0
          \le\left(\frac{24}{66}+\frac{96}{317}+\frac{24}{132}\right)D<D .
$$
Se cumplen las condiciones del §3.1 del original.

## 3. Caso $d<640$

El §3.2 sigue valiendo si en (4) se reemplaza $k^2$ por $k(k+1)/2$.
En efecto, las filas sobre el rectángulo inferior están en el triángulo
$x+y\le W-1$ con $y\ge W-k$.
Quedan a lo sumo $k(k+1)/2$ celdas.

Tome la recta $A$ con el máximo de unitarios como en el §7.
Siguen valiendo $8\le s\le d$, $k\ge10$ y $k<W$, pues $k\le3d$ y $W\ge u$.
Se tiene $v\ge1$ y $d\le8v$ por (8).
Además $p\le\tau\le v+4$ y $D\ge66\tau\ge24p$.
Como hay exactamente $v$ unitarios fuera de $A$, vale la cota mejorada
$$
                         k\le3d-2v.
$$
Ponga $c=|A|-a$, de modo que $s+c=d$.
Las cotas del §7 para $F_1,T$ dan
$$
     T-J=F_1-T
        \ge v(u-v+c-1)-cs-s^2+2s
        \ge v(u-v-1)-d^2 .
$$
Por tanto para el criterio mejorado basta
$$
  v(u-v-1)-d^2\ge130(v+4)+15(3d-2v)+\frac{(3d-2v)(3d-2v+1)}2 .
$$
Escriba $z=v/d$, con $1/8\le z\le1$.
Dividiendo por $v$ se pide
$$
       u\ge d\left(3z+\frac{11}{2z}-6\right)
                   +131+\frac{520}{v}+\frac{31}{2}(3/z-2).
$$
Las dos expresiones dependientes de $z$ decrecen en ese intervalo.
Si $d<100$, el lado derecho es a lo sumo $39\cdot99+992<5000$.
Si $100\le d<640$, por (8) se tiene $v\ge47$ y $z\ge47/100$.
El lado derecho es entonces a lo sumo $(36/5)\cdot639+211<5000$.
Se cumple el criterio del §3.2.
Esto termina la prueba de la mejora. $\square$

## 4. Segunda lectura

Comprobé de nuevo las cuatro identidades de diferencias.
En grado $r-1$ aún no intervienen los puntos.
En grado $r$ solo se agrega $F_3$.
En la inversión, el coeficiente lineal es $-F_1$ pues toda recta pesa al menos dos.
Esto da los términos de (1), incluso cuando $g$ es negativo.

La pieza modular tiene $53$ marcas, $23$ celdas de edad uno y $24$ de edad dos.
Las dos sucesoras de cada celda de edad dos pertenecen a la pieza.
Como ninguna lleva marca, tampoco una marca externa altera esas edades.
Las franjas de borde requieren realmente el ancho completo hasta el extremo derecho.
Esto se cumple en el rectángulo inferior del §3.2.

En el §3.1 quedan para cuadrados y dominós al menos
$100p+4x+2L_0+23W-5K$ celdas.
Como $K\le W$, el margen sobre $100p+4x$ alcanza $2L_0+18W$.
La pérdida máxima de alineación de cuadrados es $9(W+K)\le18W$.
Esa pérdida solo cuenta para hallar las plazas de cuadrados.
Al pasar a los dominós, todas las celdas no usadas por cuadrados siguen disponibles.
Como se tomó un ideal de cuadrados, queda un intervalo en cada columna.
Basta descontar $K$ celdas por paridad, sin volver a descontar la pérdida de alineación.

En (6), cada doble ve al menos dos rectas con triples.
Si ve solo dos, una contiene dos o más triples.
Se cobra allí una segunda unidad por ese doble en la desigualdad local para $c_L$.
Al sumar se cobran al menos tres unidades por doble, como exige la segunda desigualdad.
La condición sobre el rango de los triples es esencial para esa cuenta.
En (7) se usa $\tau\ge1$, garantizada por $t\ge3$ y (5).
La cuenta de pares unitarios del §5 conserva las rectas de masa dos mediante el indicador.
Las dos últimas ramas de la nota original verifican las cotas solicitadas.

No encontré una brecha en la segunda lectura.
Otra instancia de Codex revisó los §§2–3 de esta mejora sin objeciones.

## 5. Control independiente

Escribí [prueba.py](revision_tres_pesos_dos_caidas/prueba.py)
y generé [prueba.log](revision_tres_pesos_dos_caidas/prueba.log)
antes de leer el programa del autor.
Después repetí los dos controles y comparé sus registros.
Se ejecutan con Python 3 y aserciones activas.

Mi prueba usa cinco geometrías por debajo del umbral.
Hay una recta de $a$ unitarios y todas las demás rectas son parejas.
Los parámetros impresos son $(u,b,t,a)$.
El vector $h$ se obtiene por tres sumas acumuladas del numerador.
Los dominios de las piezas se manejan como conjuntos disjuntos de celdas.
Se verifican las dos sombras y las diagonales del tablero inferior para los demás grados.

Se comprueban la rama de tres colores, las franjas interiores con ambos tamaños de cuadrados
y la rama de borde con y sin pieza modular.
También se controlan las desigualdades numéricas en $u=5000$.
El programa no interviene en la demostración para todos los parámetros.
