# Un centro ponderado y rectas exteriores de hasta seis puntos

**Teorema.** Fijemos un punto $p$ en un espacio lineal finito de rango tres.
Supongamos que cada recta que evita $p$ contiene hasta seis puntos.
Las rectas por $p$ pueden tener cualquier longitud.
Asignemos un peso común positivo fuera de $p$ y cualquier peso positivo a $p$.
El vector $h$ del dual es una O-sucesión pura.

Reducimos primero a pesos unitarios fuera de $p$.
Cuando esos puntos son colineales, el caso es una suma directa.
Su escalera multiplicada por el intervalo del centro da el ideal puro.
Sin rectas exteriores de seis puntos, aplicamos [el teorema para cinco](../raiz/EXTERIORES_CINCO.md).
Fijemos entonces una recta exterior de seis puntos.
Sean $W$ los puntos exteriores y $g_1,\ldots,g_s$ los tamaños de rayos.
Así $s\ge6$ y $g_i\le W-5$.
Llamemos $B=\sum_{i<j}g_i g_j$ al número de pares entre rayos distintos.
Es también el área de la escalera apuntada $E$.
Sean $e,t,q,p_5,z$ las cantidades de rectas exteriores de tamaños dos hasta seis.

En profundidad $i$ la escalera tiene $f_i=(W-1-i)^+-\sum_g(g-1-i)^+$ sitios.
Cada recta con $l$ puntos exige $(l-1-j)^+$ sitios de distancia $j$.
Escribamos $F_j$ para esa demanda total.
Una palabra admisible empieza por cero y luego reinicia o aumenta en uno.
Basta una palabra cuyos sitios de etiqueta $j$ alcancen $F_j$, para cada $j=1,2,3,4$.
Este hecho es el [criterio de sombras](../local/DIAGONALES.md).
La identidad de [paredes marcadas](../raiz/MARCAS.md) obtiene de allí el ideal puro.
Demostraremos la existencia de esa palabra para cualquier distribución de rayos permitida.

## Dos parámetros para los tamaños grandes

Definamos $u=15z/B$ y $v=(10p_5+15z)/B$. Entonces $0\le u\le v\le1$.
La demanda normalizada está acotada coordenada a coordenada por
$$
(F_1,F_2,F_3,F_4)/B\ \le\left(\frac13-\frac{u+v}{30},\frac16+\frac v{30},\frac{3v+u}{30},\frac u{15}\right).
$$
En efecto, cada pareja pertenece a una sola recta exterior.
Las rectas de cuatro puntos aportan $(1/3,1/6,0,0)$ por pareja.
Las de dos o tres puntos quedan dominadas por ese mismo vector.
Las de cinco aportan $(3/10,1/5,1/10,0)$.
Las de seis aportan $(4/15,1/5,2/15,1/15)$.
Multiplicar esos tres vectores por $1-v,v-u,u$ da la expresión declarada.

Consideremos una palabra admisible repetida con período $P$.
Fijemos una etiqueta positiva presente $h$ veces por período.
Sea $\rho=h/P$ su frecuencia.
Definamos
$$T(g)=\sum_{i=0}^{g-1}(g-1-i)[c_i=j],\qquad V(g)=P^2T(g)-Ph\binom g2.$$
La segunda diferencia de $V$ tiene período $P$ y suma cero por período.
Por tanto $V(n+P)-V(n)$ es constante e igual a $V(P)$.
Los valores $D(n)=V(n)-nV(P)/P$ son periódicos, con $D(0)=0$.
La capacidad $C$ de esa etiqueta verifica
$$P^2(C-\rho B)=D(W)-\sum_gD(g).$$
En efecto, $C=T(W)-\sum_gT(g)$ y los términos lineales se cancelan.

La identidad anterior permite una cota que utiliza cada rayo por separado.
Como $2B=\sum_g g(W-g)$, deducimos
$$
\frac CB\ge\rho-\frac{2}{P^2W}
\max_{1\le g\le W-5}\left(\frac{D(g)}g+\frac{D(g)-D(W)}{W-g}\right).
$$
En efecto, el producto del paréntesis por $g(W-g)$ es $WD(g)-gD(W)$.
Sumar sobre todos los rayos prueba la cota.

Para $W\ge T_0=100$ usamos una misma cota en todo el tramo.
Pongamos $M=\max D$, $A=\max_{1\le r\le P}D(r)/r$ y
$$E_0=\max_{0\le r<P,\ 5\le a<5+P}(D(r)-D(r+a))/a.$$
Ambos máximos son no negativos por periodicidad.
Si $g\le W/2$, el paréntesis se acota por $A+2(M-\min D)/T_0$.
Para el primer término basta reducir el denominador módulo $P$ cuando el numerador es positivo.
Si $g>W/2$, se acota por $E_0+2M/T_0$.
Aquí $W-g\ge5$ permite reducir su denominador al menor representante permitido.
Reemplazando $W$ por $T_0$ en el factor exterior obtenemos cotas uniformes.

## Certificado para cada $W\ge43$

El archivo seis_cubiertas.cert lista palabras para $W=43,\ldots,99$ y para todo $W\ge100$.
Para cada palabra calculamos cuatro cotas inferiores $a,b,c,d$ por las fórmulas anteriores.
Esa palabra cubre el segmento de valores
$$\max(0,10-30a-v)\le u\le\min(v,30c-3v,15d),\qquad v\le30b-5.$$
Estas condiciones garantizan las cuatro capacidades exigidas.
Se obtienen despejando las cuatro demandas normalizadas.

El verificador calcula los valores de $v$ donde se cruzan dos extremos afines.
Incluye también los extremos $0,1$ y todos los umbrales $30b-5$ interiores.
Dentro de cada intervalo abierto consecutivo los extremos conservan su orden.
Basta verificar que los segmentos cubren $[0,v]$ en su punto medio.
Las regiones de cobertura son cerradas, y hay una cantidad finita.
La cobertura de los intervalos abiertos implica por continuidad la de los valores fronterizos.
verificar_seis_grande.py verifica 58 dominios mediante 10.913 franjas racionales.
El cálculo sólo usa operaciones exactas de Python estándar.

## Particiones enteras para $6\le W\le42$

Escribamos $G=\max g_i$ y ordenemos los rayos por tamaño creciente.
La unicidad de la recta que contiene cada pareja da
$$e+3t+6q+10p_5+15z=B.$$
Además $e+t+q+p_5+z\ge s$.
Para verlo, elimínese el centro y considérese la matriz de incidencia $A$.
Su matriz $AA^T$ es la matriz de unos más una diagonal estrictamente positiva.
Cada punto pertenece al menos a dos rectas, por rango tres.
Hay entonces al menos $W$ rectas en la eliminación.
A lo sumo $W-s$ de ellas son rayos de tamaño al menos dos.
Quedan al menos $s$ rectas exteriores.

Elija una séxtuple exterior $L$.
Todos sus puntos están en rayos distintos.
Fuera de $L$ quedan $\binom{W-6}2$ parejas.
De ellas, al menos $\sum_g\binom g2-\sum_{i=s-5}^{s}(g_i-1)$ pertenecen a rayos.
En efecto, quitar los seis puntos reduce esa suma en hasta seis términos $g_i-1$.
Cada recta diferente de $L$ contiene como máximo un punto de $L$.
Por tanto obtenemos
$$t+3q+6p_5+10z\le \binom{W-6}2+10-\sum_g\binom g2+\sum_{i=s-5}^s(g_i-1).$$

Por otra parte, los pares entre un rayo y su complemento suman $g(W-g)$.
Una recta exterior de tamaño $l$ participa en no más de $l-1$ de esos pares.
Eliminando $e$ concluimos
$$t+3q+6p_5+10z\le B-\max_g g(W-g).$$
Denotemos por $H$ el menor de ambos límites.

Fuera de $L$ y de un rayo máximo quedan hasta $W-6-G+1$ puntos.
Cada cuádruple secundaria consume allí una pareja como mínimo.
Cada quíntuple consume tres, cada otra séxtuple consume seis.
En consecuencia
$$q+3p_5+6(z-1)\le\binom{W-6-G+1}2.$$
Finalmente $6z\le\sum_g g\lfloor(W-g)/5\rfloor$.
En efecto, en cada punto existen como máximo $\lfloor(W-g)/5\rfloor$ séxtuples exteriores.

Enumeramos las particiones crecientes de $W$ con al menos seis rayos.
Para cada palabra calculamos sus cuatro capacidades exactas.
Los vectores dominados por otro vector de capacidades pueden descartarse.
Fijados $z,p_5$ se retienen solamente palabras con $C_4\ge z$ y $C_3\ge p_5+2z$.

Primero tratamos de cubrir simultáneamente todo $q$ mediante las cotas de área
$$F_1\le\lfloor(B-3z-p_5)/3\rfloor,\qquad F_2\le\lfloor(B+3z+2p_5)/6\rfloor.$$
Siguen inmediatamente de la identidad de pares.
Si esto no alcanza, fijamos además $q$.
El mayor $t$ permitido por todas las cotas anteriores vale
$$
\min\left(H-10z-6p_5-3q,\left\lfloor\frac{B-15z-10p_5-6q}{3}\right\rfloor,
\left\lfloor\frac{B-s-14z-9p_5-5q}{2}\right\rfloor\right).
$$
Si alguna cota es negativa, esos parámetros son imposibles.
La demanda $F_1=t+2q+3p_5+4z$ con ese máximo no crece con $q$.
Por otra parte, $F_2=q+2p_5+3z$ crece exactamente en uno en cada paso.
Basta comprobar $q=0$ y los puntos donde alguna palabra pierde su capacidad de etiqueta dos.
El programa seis_finito.cpp implementa esta enumeración con enteros.

## Cierre y reproducción

Las capacidades dependen únicamente de los tamaños de los rayos.
Por tanto sirve cualquier orden de los rayos, también con un primer rayo prescrito.
Los dos certificados anteriores obtienen las marcas para todos los tamaños $W$.
Si cada punto exterior pesa $b$, dilatamos su escalera por el factor $b$.
Cada antigua marca se reemplaza por el rincón superior derecho del cuadrado correspondiente.
Las distancias transforman el histograma en $[b]_t^2F(t^b)$.
Las contribuciones de todas las rectas se transforman con esa misma fórmula.
La identidad de paredes marcadas permite entonces cualquier peso entero positivo de $p$. $\square$

**Comandos.** Desde el directorio de estos archivos:

```sh
python3 verificar_seis_grande.py
g++ -O3 -std=c++17 seis_finito.cpp -o seis_finito
./seis_finito 6 42 seleccion_seis.words seis_muestras.words
python3 seis_muestras.py
```

seis_muestras.py construye 700 espacios genuinos sobre seis rectas afines paralelas.
Comprueba la capacidad de las palabras contra la incidencia efectiva.
El muestreo precedió a la prueba y no se necesita para validarla.

Dos revisores comprobaron independientemente los tramos finito e infinito.
El primero recorrió 291.767 particiones y 258.568.267 cargas enteras.
El segundo comprobó 58 dominios racionales y contrastó 1.190 cálculos.
[Revisión finita](../local/rev_seis_finito.cpp) · [Registro](../local/rev_seis_finito.log)
· [Revisión del tramo infinito](../hall/rev_seis_grandes.py) · [Registro](../hall/rev_seis_grandes.log)
