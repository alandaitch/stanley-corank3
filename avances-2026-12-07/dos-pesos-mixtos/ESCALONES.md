# Tres pesos con el color mayor cerrado por rectas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sean $a<b<A$ los pesos, con $m,n,d$ puntos respectivamente. Llamamos Q a los puntos de peso A y T a los restantes. En cada recta mixta de al menos tres puntos que toca Q pedimos un solo punto de Q y dos de T. En T admitimos las [rectas mixtas de hasta tres puntos](RESULTADO.md) y también [dos más dos bajo su cota](CUATRO.md). Las rectas de un único peso admiten cualquier tamaño.

**Teorema.** Si $a\mid b$, vale Stanley. En particular, sirve para los pesos $1,b,A$ sin restricción aritmética adicional. Se permiten las ternas con los tres pesos, incluso muchas a través del mismo punto de Q.

Para pesos arbitrarios se tienen los criterios siguientes. Escribí $r_i$ para la cantidad de ternas de tres colores por el punto i de Q, $R=\sum_i r_i$ y $D=1+\lfloor b/a\rfloor$. Basta cualquiera de estas condiciones:

* Al ordenar los $r_i$ de mayor a menor y terminar en cero, ninguna caída supera D.
* $R<d(D+1)$. Por ejemplo, el promedio menor que tres siempre sirve.
* Si $A\ge a+b-\gcd(a,b)$, basta $\min r_i\le D$.
* Hay además un criterio por capacidad en el apartado 3. Puede aplicarse cuando fallan los anteriores.

**Actualización de la base.** El [cierre del caso impar](IMPARES.md) permite también todas las rectas mixtas de dos puntos de cada peso en los dos colores inferiores. Conserva las cotas de altura de la cuadrícula. Se puede quitar la restricción en la cantidad de cuadrados de la base.

## 1. Los extremos que hay que comparar

Usamos la región central del [paso de inducción](COLORES.md#2-agregar-el-color-de-peso-a). La masa de T es $U=ma+nb$ y $L=ma$. Cada punto de Q da una columna de espesor A. De sus rayos en T, ponemos primero los de pesos a y $2a$, después los r de peso $a+b$ y finalmente los de pesos b y $2b$. Para z entero entre cero y $U-1$ llamamos $P_r(z)$ al extremo derecho de su tramo. Distintas columnas con el mismo r pueden diferir en las parejas de un solo color. Ponemos las columnas por r decreciente. Después de la última, sólo para comparar, agregamos la lista individual creciente con extremo $P_*(z)$ y sin parejas.

La altura en la columna j, desde cero, es $(d-1-j)A+U-P_r(z)$. Para cada paso de r a s basta
$$P_r(z)-P_s(z)\le A.$$
Para el paso final a la lista individual pedimos la cota b. En efecto, la cara de T producida por la cuadrícula inicial tiene altura a lo sumo
$$\max(0,U-P_*(z)-b).$$
En el sector de a lo da la primera columna del centro, de altura a lo sumo $(n-1)b+(m-1-i)a$ sobre la letra i. La pieza monocroma de a cabe por grado. En el sector de b se usa el grado de la pieza dilatada de b. Esto da la inclusión requerida en la última columna, y el pegado del apartado citado da cierre, pureza y serie. Aquí basta construir el ideal hasta el tercer color.

## 2. Caídas y divisibilidad

Escribí $c=a+b$ y $I_r=[L-ra,L+rb)$. Para $r\ge s$ tenemos $I_s\subseteq I_r$. Fuera de $I_r$ los dos perfiles tienen la misma grilla de a o de b. Cada uno omite a lo sumo un extremo seguido, así que la diferencia está acotada por b.

En $I_r$, $P_r$ dista a lo sumo c de z. Los extremos son múltiplos de $\gcd(a,b)$ y $P_s>z$. Por tanto $P_r-P_s\le c-\gcd(a,b)$. Si $a\mid b$ alcanza para todos los pasos, incluido el final. En otro caso sirve para los interiores cuando $A\ge c-\gcd(a,b)$.

Para toda caída $e=r-s\le D$ se obtiene directamente $P_r-P_s\le b$ en los tres tramos restantes.

1. A izquierda de $I_s$ hay ancho $ea\le c$ dentro de $I_r$. El primer extremo de r está a c del inicio. La otra lista alcanza por lo menos a desde ese mismo inicio.
2. En $I_s$ ambos pasos son c y las grillas difieren en $ea$. Si $e=0$ coinciden. En otro caso el exceso es a lo sumo $c-ea\le b$.
3. A derecha de $I_s$, sea $E=L+rb$. Para $E-kb\le z<E-(k-1)b$ con $1\le k\le e$ vale $P_s(z)\ge E-(k-1)b$. Para $k=1$ basta $P_r\le E$. Para $k\ge2$,
$$P_r(z)\le E-c\left\lfloor\frac{(k-1)b}{c}\right\rfloor\le E-(k-2)b,$$
pues $(k-2)a\le b$. Así el exceso tampoco supera b.

Este análisis incluye $s=0$ y en particular la comparación con $P_*$. Es la justificación de los criterios que sólo miran los saltos de las cantidades reales. [Revisión independiente de los extremos](REVISION_ESCALONES.md).

## 3. Cambiar el reparto de las ternas

Cada pareja de pesos x,y fusionada en una columna descuenta de la serie global, en variable v, el término
$$v^{dA+U-A-x-y}[A]_v[x]_v[y]_v.$$
Se comprueba fusionando dos partes consecutivas en la escalera. Por tanto basta conservar los totales de las parejas aa, ab y bb, sin preservar el conjunto de parejas concretas de cada columna.

Sea $k=\min(m,n)$. Podemos cambiar los $r_i$ conservando su suma, su paridad individual y los límites $0\le r_i\le k$. En efecto, la suma de capacidades para aa es $\sum_i\lfloor(m-r_i)/2\rfloor$ y la de bb usa n en vez de m. Ambas se conservan. Se asignan las parejas de cada uno de estos dos tipos dentro de sus respectivas capacidades, de manera independiente.

Si dos cantidades difieren en al menos tres, trasladamos dos unidades de la mayor a la menor. Baja la suma de cuadrados, así que el proceso termina con amplitud a lo sumo dos. Para $R<d(D+1)$ el mínimo final es a lo sumo D. Como $D\ge2$, ya se cumple la condición de las caídas.

**Criterio de capacidad.** Sea $K_i$ el mayor entero de la paridad de $r_i$ que no supera k. Elegí un orden de las columnas. Desde $u_0=0$ tomá sucesivamente el mayor entero $u_i$ de esa paridad que no supere $\min(K_i,u_{i-1}+D)$. Si $\sum_i u_i\ge R$, vale Stanley.

En efecto, al ordenar las cantidades así obtenidas, todos los huecos desde cero son de a lo sumo D. El recorrido que las produjo tuvo que cruzarlos subiendo en pasos de a lo sumo D. Ahora bajá de a dos un máximo hasta alcanzar la suma R. La paridad de la suma permite llegar exactamente. Mientras sobre masa hay una entrada de al menos dos. Al quitar un máximo el resto sigue conectado a cero por pasos de tamaño a lo sumo D. Su nuevo valor entra en ese intervalo o queda a distancia menor que el máximo anterior por encima del resto. Si el máximo se repetía también puede usarse la distancia dos a otra copia. Ordenando al final se obtiene la condición de caídas.

En particular, basta
$$\sum_i(K_i-r_i)\ \ge\ \sum_{i=1}^d \max(0,K_i-i(D-1)).$$
En efecto, $u_i\ge\min(K_i,i(D-1))$ por inducción, pues $K_i$ cambia a lo sumo en uno. La [segunda revisión](REVISION_REPARTO.md) comprueba los dos procedimientos de redistribución. $\square$

## 4. Control completo

El [programa](control_escalones.py) genera las ternas de tres pesos con diagonales distintas de un cuadrado latino. Completa parejas libres de un color en los centros disponibles y verifica los pares de la geometría. En el caso de divisibilidad incluye cuadrados latinos completos con todos los centros saturados. Construye la cuadrícula de T, las columnas nuevas y la pieza de Q. El control por incidencias cuenta los generadores por las rectas originales, incluso al cambiar la distribución de las parejas.

Pasaron **26 ideales finales**, con **459.860 monomios**. Diez prueban divisibilidad, cinco el criterio del máximo común divisor para las transiciones interiores, cinco el equilibrio y seis el reparto por capacidad. En nueve casos cambió el multiconjunto de cantidades de ternas por centro. Se verificaron también las 26 bases de dos pesos. Es un control finito de la implementación. Las dos revisiones citadas arriba tratan la demostración para parámetros arbitrarios.

Desde la raíz, con un proceso y tope interno de 65 segundos, se reproduce con

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-tres-colores -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_escalones.py
```
