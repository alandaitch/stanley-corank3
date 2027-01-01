# Perfiles de fila y circulación estrictamente positiva

31 de diciembre de 2026. Prueba candidata a mano. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

## 1. Una reducción sin hipótesis de divisibilidad

Sea $c\ge2$ y sea $p_1,\ldots,p_s$ una lista ordenada de enteros
mayores que $c$. Sean $W=\sum p_i$, $t=\max p_i$, $B=c+t-2$.
Usamos la pila ordinaria y los cambios interiores del §1 de
[Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE. Las celdas avanzan arriba o a la
derecha. Los triángulos de predecesoras a distancia menor que $c$ de
las marcas han de ser internos y disjuntos, y las edades a lo sumo $B$.
Escribimos
$$
D=\{v\in\mathbb R^{B+1}:\ \sum_jv_j=0,\quad
                    v_j=(j+1)v_0\ (0\le j<c)\}.
$$

**Proposición candidata PFAC1.** Si $W\ge2c+1$, el grupo generado por
los cambios de histograma es $D\cap\mathbb Z^{B+1}$.
En particular, esto vale para cualquier pareja de grandes.

**Proposición candidata PFAC2.** Si $W\ge2c+1$, son equivalentes

1. El cono de cambios es $D$.
2. El grafo del §3 admite una circulación estrictamente positiva con
   coste vectorial total cero.
3. Se puede realizar cada vector de $D\cap\mathbb Z^{B+1}$ por un
   único cambio interior, de altura dependiente del vector.

Para $W/c$ acotado, el grafo y el sistema de desigualdades de 2 tienen
tamaño polinomial en $c$. Para ancho menor que $2c+1$
se mantiene la equivalencia entre 1 y la conjunción de 2 con el
rango completo del §4.

Esto da una formulación exacta de un problema local. Para obtener
la conclusión de AETE1 con cualquier terna de grandes basta la
circulación de 2 en algún orden de esa terna. La existencia de dicha
circulación en general queda abierta. Su ausencia para una sublista
no refutaría la conjetura de Stanley.

## 2. Prueba de PFAC1

La inclusión en el retículo es inmediata por separación y área.
Rodeamos las construcciones con rellenos idénticos de separación $c$
y edad máxima $2c-1$ como en [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), TOCX §2.
Recordemos el relleno. Dividimos cualquier ancho desde $c$ en partes $c+k$, $0\le k<c$.
Para $k=0$ usamos alturas $c,c+1$ y marcamos la esquina superior derecha.
Para $k>0$ usamos alturas $H=2c-k$ o $2c-k+1$.
Marcamos $(c,c)$ y $(c+k,H)$.
Sus triángulos son internos y disjuntos por la distancia entre las marcas.
El cuadrado inicial usa la primera marca.
Las dos franjas restantes alcanzan la segunda en a lo sumo $2c-1$ pasos.
Cada par de alturas consecutivas permite toda altura suficientemente grande.

En cada comparación dejamos altura mayor que $2B$ entre las marcas
que varían y los extremos. Completamos hasta un múltiplo de $c$ y
agregamos tantas capas ordinarias como se quiera arriba y abajo.
Las edades solo pueden disminuir en los contactos y los triángulos
se conservan por ser internos a cada pieza. Se comparan dos cambios
respecto de la misma pila, de modo que su diferencia pertenece al grupo.

Para cada $2c\le j\le B$, en las últimas $c$ columnas comparamos
alturas todas $c$ con una de $j-c+2$ y las necesarias de $c,c+1$
hasta una altura común suficientemente grande. Marcamos en las
esquinas superiores derechas. La marca de la altura excepcional
se coloca lejos de los extremos. La altura buscada se alcanza porque
$c,c+1$ generan todos los enteros suficientemente grandes.
Cada pieza del ancho $c$ conserva sus distancias al apilar, pues
en su fila superior se llega a una marca en menos de $c$ pasos.
El relleno izquierdo sigue teniendo edad máxima $2c-1$.
La diferencia tiene un uno en $j$ y es cero por encima de $j$.
Para la cantidad de marcas comparamos en altura $c(c+1)$ los saltos
de $c$ y los de $c+1$, de nuevo con relleno izquierdo. En ambas
opciones hay idénticas marcas de relleno, y la diferencia de
cantidades es uno. Esta vez ninguna edad modificada supera $2c-1$.
Son las dos primeras comparaciones del §4 de AETE.

### Todas las transferencias con ancho desde $2c+1$

En el extremo derecho tomamos dos tiras de anchos $a=c+1$ y $c+u$.
Si $2c+1\le W\le3c$, ponemos $u=W-2c-1$ y ocupamos todo el ancho.
Si $W\ge3c+1$, ponemos $u=0$ y rellenamos el resto a la izquierda.
Así $0\le u<c$ y todo resto no vacío tiene ancho al menos $c$.
En cada tira usamos abscisas locales desde uno y las mismas ordenadas.

Sean $0\le r\le c-2$, $\delta\in\{0,1\}$ y $\epsilon\in\{-1,0\}$.
En la primera tira usamos altura $h=2c-1+\delta$ desde la fila $-r$ hasta $h-1-r$.
Marcamos
$$
                 (c,c-1-r),\qquad (a,h-1-r).
$$
Es la pieza de ancho $c+1$ en una de sus dos alturas.
Rellenamos por encima y por debajo.
En particular hay marca en $(a,-r-1)$.

En la segunda tira usamos las filas $-c$ a $c-u$, con marcas
$$
                 (c,\epsilon),\qquad (c+u,c-u).
$$
Los dos triángulos son internos.
Las marcas son comparables y su distancia es $c-\epsilon\ge c$.
Para las primeras $c$ abscisas hasta la fila $\epsilon$ se llega a la primera marca en a lo sumo $2c-1+\epsilon$ pasos.
Por encima se llega a la esquina en a lo sumo $2c-2-\epsilon$ pasos.
En las $u$ abscisas restantes la esquina cuesta a lo sumo $2c-1$ pasos.
También aquí rellenamos por encima y por debajo.

Elegimos extremos comunes para las cuatro opciones.
En la primera tira el relleno depende solo de $\delta$.
En la segunda es fijo.
Comparamos $\epsilon=-1$ menos $\epsilon=0$ para cada $\delta$.
La contribución de la segunda tira a la diferencia es independiente de $\delta$, pues las celdas no avanzan a la izquierda.
La llamamos $R(z)$.
El relleno a la izquierda de ambas tiras, si lo hay, no alcanza la marca variable en $2c-1$ pasos.
Los extremos ordinarios quedan fuera del alcance de las marcas variables.

En la primera tira nada cambia por encima de la fila cero.
Para $y\le-r-1$ la marca $(a,-r-1)$ gana a la variable.
En las filas $-r\le y\le0$ y las primeras $c$ abscisas se llega a $(c,c-1-r)$ antes que a la variable.

Queda la abscisa $a$.
Desde allí la esquina alta de la segunda tira cuesta $2c-y$.
Las marcas de su relleno superior tienen altura al menos $2c-u$ y abscisa local al menos $c$, luego cuestan más.
El relleno inferior de esa tira queda por debajo de $-r$.
En la primera tira la esquina propia cuesta $h-1-r-y\ge c-y$ y las marcas superiores no la mejoran.
Por tanto para $-r\le y<0$ la edad es $c+\epsilon-y$.
Para $y=0$ es $c$ con $\epsilon=0$ y $h-1-r$ con $\epsilon=-1$.

La diferencia de histogramas vale
$$
 R(z)+z^{h-1-r}-z^c+\sum_{i=1}^{r}(z^{c+i-1}-z^{c+i})
       =R(z)+z^{2c-2-r+\delta}-z^{c+r}.
$$
Al restar la diferencia para $\delta=0$ de la de $\delta=1$ se cancela $R(z)$.
Queda
$$
                         z^{2c-1-r}-z^{2c-2-r}.
$$
Son todas las transferencias entre vecinos desde $c$ hasta $2c-1$.
Eliminamos primero las coordenadas altas en orden descendente y luego la cantidad de marcas.
Los empates iniciales eliminan las edades menores que $c$.
Lo que queda tiene suma cero y se genera por las transferencias.
Esto prueba PFAC1. $\square$

## 3. El grafo exacto

Se lee la pila de arriba abajo. El estado es el perfil $u$ de
edades de la última fila leída, más la cantidad de filas leídas
módulo $c$. El origen tiene fase cero y perfil inferior ordinario,
formado por los tramos
$$
              c+p_i-2,\ c+p_i-3,\ldots,c-1 .
$$
Las primeras capas intactas dan ese estado. Se eligen marcas en
la fila nueva con abscisas de $c$ a $W$ separadas entre sí al
menos $c$. Una marca en $x$ es compatible con las filas ya leídas
exactamente cuando
$$
                  \min_{x-c+1\le j\le x} u_j\ge c-1.                 \tag{1}
$$
En efecto, si se infringe (1), la celda nueva de abscisa $j$
pertenece a los dos triángulos. Recíprocamente, si dos triángulos
se cortan en una fila más baja, al subir verticalmente hasta la
fila nueva el punto sigue en ambos. Esto da la infracción de (1).

El perfil nuevo $v$ se obtiene de derecha a izquierda, con
$v_{W+1}=+\infty$. En las marcas vale cero y fuera de ellas
$v_j=1+\min(u_j,v_{j+1})$. Se descartan las edades mayores que $B$.
Se incrementa la fase. El coste vectorial del arco es el histograma
de $v$ menos el de la fila ordinaria correspondiente a la fase nueva.
Se conserva únicamente la componente fuertemente conexa del origen.

Todo retorno al origen da una banda de altura múltiplo de $c$.
No hay marcas en sus últimas $c-1$ filas leídas, pues de haberlas
la edad de la última fila en su misma abscisa sería menor que $c-1$.
Todos los triángulos son internos. Las filas de abajo quedan
inalteradas por la recuperación del perfil. En sentido inverso,
cualquier cambio interior se puede prolongar con capas ordinarias
hasta que haya vuelto el perfil inicial. Basta prolongar más de
$B$ filas ordinarias debajo de la zona cambiada, pues los destinos
que cambian ya están fuera de alcance. La diferencia de histogramas
es en ambos casos la suma de los costes del retorno.

### Cota del número de estados

El perfil se codifica por los tramos constantes de $P_j=j+u_j$.
Este valor es el mínimo de $x+y$ sobre marcas alcanzables con
abscisa $x\ge j$, midiendo la ordenada $y$ desde la fila leída
hacia arriba. Por eso es no decreciente. Al final $x$ de cada
tramo hay una marca $(x,P_x-x)$. De otro modo el mismo mínimo se
mantendría en la columna siguiente.

Para dos finales consecutivos, escribamos $a=\Delta x>0$ y
$d=\Delta P>0$. Si $a<c$, no puede ocurrir $d<c$. Si $d\ge a$,
las dos marcas estarían ordenadas a distancia $d<c$, contradiciendo
la separación. Si $d<a$, la segunda está $a-d$ filas más abajo
y la esquina inferior izquierda determinada por ambas pertenece
a los dos triángulos. En consecuencia $a+d\ge c$ en todos los
casos. Como $c\le x\le W$ y $c\le P_x\le W+B$, la cantidad de tramos
está acotada por
$$
                     1+\left\lfloor\frac{2W+B-2c}{c}\right\rfloor.
$$
Cuando $W/c$ está acotado también lo está $B/c$, así que cada
estado requiere una cantidad acotada de enteros de tamaño $O(c)$.
Una fila tiene a lo sumo $\lfloor W/c\rfloor$ marcas. Enumerando
desde el origen, el grafo y la lista de costes tienen tamaño
polinomial en $c$ para cada cota fija de $W/c$. La cota se refiere
al valor numérico de $c$, no a su longitud binaria.

## 4. Prueba de PFAC2

Sea $A$ la matriz de incidencia dirigida de la componente y $L$ la
matriz de costes por columnas. La condición 2 equivale, por escala,
a la factibilidad del sistema racional
$$
                     Af=0,\qquad Lf=0,\qquad f_e\ge1\ (\forall e).
$$
Si el cono es todo $D$, tomemos un recorrido cerrado desde el origen
que use cada arco al menos una vez, posible por conexión fuerte.
El opuesto de su coste está en el cono de retornos. Sumando sus
flujos con los coeficientes correspondientes se obtiene $f$.

Para la recíproca, por PFAC1, cada vector entero de $D$ es coste de
una combinación entera, posiblemente con signos, de retornos.
Su flujo $g$ tiene $Ag=0$. Tomamos $f$ racional en el sistema
anterior y quitamos denominadores, con lo que $f$ es entero.
Para $n$ grande, $g+nf$ es entero estrictamente positivo en todos
los arcos y balanceado. El circuito euleriano dirigido desde el
origen tiene exactamente el coste prescrito. Esto prueba 2 implica 3.
Como el retículo genera $D$ como cono, 3 implica 1. $\square$

En cualquier ancho, se puede sustituir PFAC1 para la implicación
2 implica 1 por la condición de rango
$$
                         \dim L(\ker A)=t-1.
$$
En efecto, la imagen está contenida en $D$, pues toda circulación
entera con signos es diferencia de dos circuitos eulerianos con
soporte completo, añadiendo suficientes copias de un retorno que
pase por todos los arcos. El núcleo es racional. Si el rango es
completo, para cada vector de una base racional de $D$ y su opuesto
se obtiene un flujo racional con ese coste. Se suma suficiente
flujo neutro y se quitan denominadores. Un múltiplo positivo del
vector se obtiene como coste de retorno. La necesidad del rango
es inmediata porque los retornos son circulaciones.

## 5. Control auxiliar y cuestión abierta

El [control auxiliar](control_transferencias_perfiles.py) ensaya 253
transferencias hasta $c=23$ y 12 230 contactos para (1). No se usa
en la prueba. El [registro](transferencias_perfiles.log) se reproduce con

~~~sh
python3 -B control_transferencias_perfiles.py | diff - transferencias_perfiles.log
~~~

Una opción para probar 2 es construir una distribución estacionaria
de transiciones con el histograma ordinario medio, dando probabilidad
positiva a cada arco. También se puede trabajar en una subcomponente
que contenga el origen, los retornos del §2 y otros retornos
necesarios para compensar su coste. La prueba euleriana solo requiere
positividad en el subgrafo fuertemente conexo elegido y rango completo
para obtener 1. Las diferencias del §2 solas no aseguran positividad.

Véase la [revisión independiente](REVISION_PERFILES_DE_ANCHO_ACOTADO.md).
