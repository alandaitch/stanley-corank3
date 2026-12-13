# Continuar una columna en la franja siguiente

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Conservamos todas las hipótesis geométricas y la notación de [VIAJE_HUECOS](VIAJE_HUECOS.md). En particular, cada recta distinta de $T$ contiene a lo sumo tres exteriores, incluso si no toca $T$. Los $n$ exteriores tienen peso común y en $T$ se admiten pesos propios.

**Teorema.** También basta
$$
 n\ge56(L+2)^{3/2}+1.
$$
Más precisamente, si hay tres perfiles incomparables dos a dos, basta que el coste libre $F$ obtenido en §2 de VIAJE_HUECOS cumpla
$$
 F\ge64n+15L^2. \tag{1}
$$
Se obtiene (P) en el núcleo de esa nota. La prueba es a mano.

En efecto, con dos cadenas ya hay solución. En otro caso $L\ge4$. Bajo la hipótesis sobre $n$ se cumple
$$
 F\ge\binom n2/(L+2)\ge28n\sqrt{L+2},\qquad
 15L^2/n\le(15/56)\sqrt{L+2}.
$$
Esto da (1). En lo que sigue usamos solo (1). La mejora consiste en pasar de dos huecos a los siguientes sin llenar siempre los anteriores con entradas libres. En el cruce gastaremos a lo sumo 33 unos libres, más una posible corrección en el último paso.

## 2. Preparación

Usamos las cadenas y las columnas de los extremos de VIAJE_HUECOS, §§2 y 3. También usamos su estado inicial $[1,K]\setminus E$, con $K=3L-1$ o $3L$ de la paridad de $n-1$. El coste de ese comienzo y de la columna final reservada es $D_0=\binom{K+1}2\le5L^2$. Por $F\le\binom n2$ y (1) se tiene $n>5L$, y sobran al menos dos longitudes tras $K$. La provisión de unos y doses sigue bastando. En efecto $U\ge F/3\ge D_0$. Si la clase ganadora tiene $t\ge1$, su coste es al menos $\binom n2/(L+2)$. Como $n>5L$ y $L\ge4$, esto supera $6L$. Hay al menos tres centros en la clase. En los demás casos se usan los mismos argumentos de §6 de esa nota.

Un estado de trabajo tiene la forma
$$
 [1,m]\setminus(E\cup\{a,b\}),\qquad
 5\le a<b\le m,\qquad m\equiv n-1\pmod2 .
$$
Empezamos con $m=K+2$ y $(a,b)=(m-1,m)$. La reserva $E$ solo puede ocupar posiciones de uno a cuatro. Las columnas de centros están ordenadas por $s$ no decreciente. Para el centro que sigue, de perfil $(t,s)$, exigimos que $g=b-a<s$. Es válido al inicio. Escribimos
$$
 x=t+s,\qquad u=s-g,\qquad d=a-t,\qquad c=d-u=b-x .
$$

En las operaciones siguientes usamos la identidad del estado de [VIAJE_HUECOS, §4](VIAJE_HUECOS.md#4-estados). Mover un hueco de $b$ a $p<b$ aporta un uno en $p<i\le b$. El destino debe estar ocupado o ser cero. Cero significa cerrar el hueco. Si se hace como columna aparte se pagan $b-p$ unos libres. A veces usamos esa contribución como parte de la columna de un centro.

Si $c\ge5$, movemos los dos huecos a $c,d$ según §5 de esa nota. No gastamos entradas libres. La distancia resultante es $u<s$.

## 3. Cruzar el extremo

Supongamos $c<5$. Incorporamos las dos longitudes siguientes como huecos nuevos
$$
 e=m+1,\qquad f=m+2.
$$
No cambia el conjunto ocupado. En §4 verificamos que las longitudes existen. Al terminar el cruce quedarán dos huecos y sustituiremos $m$ por $m+2$.

En algunas columnas usaremos una contribución baja y otra alta en intervalos disjuntos de filas. Sus entradas se suman porque los indicadores del cambio de estado se suman. Solo se toma un prefijo al terminar la columna entera. En particular, la columna puede usar simultáneamente los huecos viejos y los nuevos.

### 3.1. El primer hueco es pequeño

Si $a\le14$, cerramos $a$ con unos libres. Movemos $b$ a
$$
 p=\min(b,s-2),
$$
reemplazando $p$ por cero si vale menos de cinco. El coste es $a+b-p\le33$. En efecto, $b\le a+s-1$ y el redondeo pierde a lo sumo cuatro. Si $p=b$ no hay que moverlo.

En la columna del centro cerramos $p$ con $p$ unos en las primeras filas, si $p>0$. En los huecos $e,f$ hacemos el paso ordinario con $t$ doses y $s-p\ge2$ unos. Los dos nuevos huecos son
$$
 f-x+p,\qquad e-t.
$$
Su distancia es $s-p-1$, positiva y menor que $s$. El menor supera a $p$ y es al menos cinco, pues $f-x\ge K+4-2L\ge7$. Así las dos contribuciones son disjuntas.

### 3.2. El salto de los doses llega cerca del extremo

Si $a>14$ y $d\le9$, bajamos ambos huecos nueve unidades con unos libres. Movemos primero el menor. Si $u=1$, bajamos el mayor una unidad más. En ese caso $g=s-1\ge2$, pues $s=2$ implicaría $t\le2$ y $d>9$. El coste es a lo sumo 19.

Volvemos a llamar $a,b$ a los huecos ajustados. Siguen cumpliendo $5\le a<b$. Ahora $t\ge a$ y $s-(b-a)\ge2$. En la columna del centro cerramos ambos huecos con $a$ doses y $b-a$ unos. En $e,f$ hacemos el paso ordinario con los $t-a$ doses y los $s-(b-a)$ unos restantes. Los nuevos huecos son
$$
 f-x+b,\qquad e-t+a .
$$
Su distancia es $s-(b-a)-1$, positiva y menor que $s$. El menor supera a $b$. Así se respetan tanto la separación de las contribuciones como la reserva $E$.

### 3.3. Solo una de las longitudes cruza el extremo

Quedan $a>14$, $d\ge10$ y $c<5$. Bajamos los dos huecos cuatro unidades con unos libres. De nuevo designamos los ajustados por $a,b$ y conservamos $g=b-a$, $u=s-g$. Ponemos
$$
 D=a-t\ge6,\qquad C=b-x=D-u\le0 .
$$

En la columna actual sustituimos los huecos $a,b$ por el único hueco $D$. Aportan unos hasta $D$, doses en $D<i\le a$ y unos en $a<i\le b$. Los $s-D-g=-C$ unos que faltan se obtienen moviendo $e$ a $p=e+C$. Si $C=0$ el hueco no cambia. Tenemos $p>b$ porque $e>x$. Quedan los tres huecos $D,p,f$.

Si no queda otro centro, cerramos $D$ con $D\le u\le L$ unos libres y termina el cruce. La distancia $f-p=1-C=1+u-D$ es a lo sumo $L-1$.

Si queda un centro $(t',s')$, lo colocamos ahora. Antes, si $g=1$, movemos $D$ a $D'=D-1$ con un uno libre. En otro caso ponemos $D'=D$. Siempre $D'\ge5$. El nuevo centro cerrará $D'$ con $D'$ unos y usará los huecos $p,f$ con $t'$ doses y $s'-D'$ unos. En efecto,
$$
 (s'-D')-(f-p)=s'-u-1+(D-D')>0 .
$$
Si $g=1$, tenemos $u=s-1$ y se agregó una unidad. Si $g\ge2$, tenemos $u\le s-2$. En ambos casos usamos $s'\ge s$. El paso ordinario sobre $p,f$ deja los huecos
$$
 f-(t'+s')+D',\qquad p-t' .
$$
El menor supera a $D'$ porque $f>t'+s'$. La distancia es positiva y menor que $s'$. Se terminó el cruce con dos centros. El coste libre de este caso fue a lo sumo nueve, salvo el cierre de hasta $L$ unidades si no quedaba otro centro.

## 4. Presupuesto y cierre de la tabla

Durante los pasos ordinarios y los cruces usamos entradas libres solo en las correcciones descritas. Cada cruce aumenta $m$ en dos, por lo que se hacen menos de $n/2$ cruces. Aun con la corrección terminal gastamos como máximo
$$
 B\le33n/2+L\le17n
$$
unos libres, donde $B$ denota el gasto efectivo. Hay suficientes desde el principio, pues
$$
 U\ge F/3\ge 5L^2+64n/3>D_0+17n .
$$

Si no quedara sitio para el siguiente cruce, tendríamos $m=n-1$. El coste que aún cabe hasta el estado completo sería $a+b+\sum_{j\in E}j\le 2n+7$. Pero todavía quedaría un coste libre de al menos $F-D_0-17n>2n+7$. La suma de longitudes del estado es exactamente el coste pagado. Esta contradicción garantiza el espacio.

Una vez consumidos todos los centros, cerramos los huecos activos y los pares de longitudes consecutivas que falten hasta $n-1$. Dejamos $E$ para la columna final. Para cada uno de estos pares $a<b$ usamos el relleno de [VIAJE_HUECOS, §5](VIAJE_HUECOS.md#5-hacer-viajar-dos-huecos). Hay una diferencia con esa nota. Solo el primer par puede tener una distancia mayor que uno. Los demás son consecutivos. El primer par tiene distancia a lo sumo $L-1$ por las tres reglas de cruce y por el paso ordinario. Todos cumplen $a\ge5$. Por tanto
$$
 \sum(a+b)=F-D_0-B,\qquad
 \sum(b-a)\le n/2+L\le n.
$$
La capacidad para doses cumple
$$
 2\sum a\ge F-5L^2-18n\ge 2F/3 .
$$
Usamos $V\le F/3$. El ajuste a valores permitidos de $q$ es exactamente el de §6 de VIAJE_HUECOS. Si $E=\varnothing$, se puede tomar cualquier cantidad desde cero hasta la capacidad de cada par. Si $V\le3$ y $E\ne\varnothing$, se reservaron todos los doses para la última columna. Si $V\ge4$ y $E\ne\varnothing$, se necesitan $V-1\ge3$ y cada par admite cero y los enteros de tres hasta su capacidad. Esos conjuntos sumados cubren todos los enteros de tres a la capacidad total porque cada capacidad es al menos cinco. Los unos coinciden por el coste.

Llegamos así a todos los prefijos de (P) y a las columnas de los extremos reservadas en §2. El pegado de VIAJE_HUECOS completa la prueba. $\square$

## 5. Obstáculos

En la primera versión del cruce de §3.2 no se corregía $u=1$. Al continuar con los huecos $e,f$ la nueva distancia era $u-1=0$. El par de longitudes coincidía y el estado dejaba de ser un conjunto. En §3.3 aparece el mismo problema si $s'=s$, $g=1$ y se mantiene $D'=D$. Las correcciones de una unidad evitan ambas colisiones.

El coste cuadrático en $L$ sigue en la preparación de $[1,K]\setminus E$. El cruce presupone $e>x$ y $f>t'+s'$ para separar los tramos altos de los bajos. Empezar en una longitud pequeña sin comprobar esas desigualdades puede hacer que se superpongan. La prueba no da una cota lineal en $L$ para $n$.

[Revisión independiente](REVISION_CRUCE_HUECOS.md).
