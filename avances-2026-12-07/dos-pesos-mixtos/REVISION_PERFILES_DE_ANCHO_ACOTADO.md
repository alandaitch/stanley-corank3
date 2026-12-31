# Revisión de los perfiles de ancho acotado

**Dictamen.** Las demostraciones de PFAC1 y PFAC2 funcionan en ancho $W\ge3c+1$. Al revisar las transferencias encontré una variante que extiende ambas proposiciones a $W\ge2c+1$. En particular cubre todas las parejas de enteros mayores que $c$. La existencia general de la circulación positiva de coste cero sigue abierta.

Revisé los argumentos a mano y escribí controles independientes sin consultar el código ni los registros de la búsqueda original. El análisis del grafo y del retículo se refiere a los cambios interiores descritos en [Perfiles de fila y circulación estrictamente positiva](PERFILES_DE_ANCHO_ACOTADO.md).

## Rellenos y contactos

Un ancho de al menos $c$ se divide en tiras de ancho $c+k$ con $0\le k<c$. Basta separar copias de $c$ y sumar el resto a la última. Para $k=0$ sirven alturas $c,c+1$ con una sola esquina marcada. Para $k>0$ sirven las alturas $H=2c-k,2c-k+1$ con marcas $(c,c)$ y $(c+k,H)$ desde uno. Son comparables a distancia $k+H-c\ge c$. Los triángulos quedan dentro de la pieza.

En el cuadrado inferior izquierdo la primera marca cuesta a lo sumo $2c-2$. En las columnas restantes o por encima del cuadrado se llega a la esquina en a lo sumo $H+k-2\le2c-1$ pasos. Las dos alturas son consecutivas. Se alcanza cualquier longitud suficientemente grande en cada tira, luego también una longitud común con márgenes ordinarios arbitrarios.

Al juntar piezas se conservan los triángulos porque eran internos. Las edades no aumentan. Una marca de una pieza superior queda al menos $c$ filas por encima de la última fila de la pieza inferior. En una tira extrema de ancho $c$ la propia esquina cuesta a lo sumo $c-1$ desde esa última fila. Así la pieza excepcional de altura $j-c+2$ conserva su celda única de edad $j$. Ninguna celda modificada fuera de esa pieza llega a $j\ge2c$. La comparación de saltos $c,c+1$ sobre altura $c(c+1)$ da diferencia de una marca. Para ambas operaciones el ancho sobrante $W-c$ basta para el relleno.

## Doble resta y extensión a las parejas

En ancho $3c+1$ queda exactamente $c$ para el relleno izquierdo. La distancia horizontal a la marca variable es al menos $2c+1$ desde ese relleno. En la primera tira la marca inmediatamente inferior protege las filas hasta $-r-1$. La marca de abscisa $c$ protege las primeras $c$ columnas en las filas de $-r$ a cero. En la columna $a=c+1$ la esquina propia está a altura $h-1-r\ge c$. Solo hay que sumar los cambios en esas $r+1$ celdas.

Para $2c+1\le W\le3c$ se conserva la primera tira y se usa la segunda con ancho $c+u$, donde $u=W-2c-1$. La pieza derecha ocupa las filas $-c$ a $c-u$ con marcas locales $(c,\epsilon)$ y $(c+u,c-u)$. Los triángulos son internos y la distancia entre marcas es $c-\epsilon$. Las cotas de edad en las primeras $c$ columnas hasta la fila $\epsilon$, por encima de esa fila y en las últimas $u$ columnas son respectivamente $2c-1+\epsilon$, $2c-2-\epsilon$ y $2c-1$.

En la columna $a$ de la primera tira, la esquina derecha alta cuesta $2c-y$ desde la fila $y$. Ninguna marca de relleno superior de la segunda tira mejora ese coste, pues su abscisa local es al menos $c$ y su altura al menos $2c-u$. El relleno inferior queda por debajo de $-r$. La edad en $-r\le y<0$ es $c+\epsilon-y$. En la fila cero pasa de $c$ a $h-1-r$ al cambiar $\epsilon$ de cero a menos uno.

La diferencia en la primera tira es $z^{2c-2-r+\delta}-z^{c+r}$. La diferencia en la segunda es independiente de $\delta$ porque no se avanza a la izquierda. Los extremos son comunes y se dejan lejos de las marcas variables. La segunda resta da $z^{2c-1-r}-z^{2c-2-r}$ para todo $0\le r\le c-2$.

Los generadores altos eliminan las coordenadas desde $B$ hasta $2c$ con pivote uno. La comparación de cantidades elimina la coordenada cero. Las identidades iniciales anulan las edades menores que $c$. Las diferencias consecutivas generan con coeficientes enteros todo el resto de suma cero. Esta prueba da el retículo completo, además del rango.

## Grafo y tamaño

La fila nueva entra en un triángulo anterior en la columna $j$ exactamente cuando $u_j\le c-2$. Toda intersección más abajo se proyecta a una intersección en la fila nueva. El intervalo horizontal de la nueva marca es $[x-c+1,x]$. Esto prueba (1) con el umbral inclusivo $c-1$. La separación de marcas en la misma fila se controla aparte.

La recurrencia considera los dos primeros pasos posibles. Al regresar al origen, el mínimo de la última fila es $c-1$. Una marca entre las últimas $c-1$ filas lo rebajaría en su columna. Por tanto no se corta ningún triángulo. La igualdad de perfiles preserva las filas inferiores. En sentido inverso, más de $B$ filas ordinarias y un ajuste de fase bastan para borrar el efecto de un cambio interior.

El mínimo $P_j=j+u_j$ es no decreciente por inclusión de conjuntos. Cada tramo termina en una columna donde se realiza el mínimo con esa abscisa, incluida la última columna. Si dos finales sucesivos tienen diferencias $a$ en abscisa y $d$ en valor, no pueden darse $a<c$ y $d<c$ simultáneamente. Para $d\ge a$ las marcas serían comparables a distancia $d$. Para $d<a$ el punto con la menor abscisa y la menor altura estaría en ambos triángulos a distancias $a-d$ y $a$.

Cada salto consume al menos $c$ de la variación total de abscisa más valor. Esta variación no supera $2W+B-2c$. Resulta la cota del §3. Con $W/c$ acotado, hay una cantidad acotada de pares de enteros de magnitud $O(c)$ por perfil y $c$ fases. También se acota la cantidad de marcas por fila. La enumeración es polinomial en el valor de $c$ para cada cota fija.

## Circulación

El espacio $D$ tiene dimensión $t-1$. Las coordenadas libres enteras son $v_0,v_{c+1},\ldots,v_B$. Las menores que $c$ se deducen de $v_0$ y $v_c$ se fija por la suma.

Si el cono es $D$, un retorno por todos los arcos admite una compensación de su coste mediante una combinación cónica finita de retornos. La suma de flujos es estrictamente positiva y tiene coste cero. El núcleo de las ecuaciones es racional. Por densidad admite un punto racional positivo, que se escala a entero.

Por PFAC1, cualquier coste entero de $D$ viene de una circulación entera con signos. Se agregan suficientes copias del flujo neutro para obtener multiplicidades positivas. El multigrafo dirigido es balanceado y fuertemente conexo. Un circuito euleriano desde el origen da un solo cambio interior con el coste exacto. Los dos signos de una base entera generan $D$ como cono.

Para la versión de rango, las circulaciones enteras con signos son diferencias de retornos usando un recorrido completo sin exigir neutralidad. Si hay rango completo y flujo neutro positivo, las preimágenes racionales de una base racional y sus opuestos dan múltiplos enteros positivos realizables. Esto basta para el cono.

## Comprobación independiente

Para siete listas y valores de $c$ reconstruí el grafo desde el origen. En cada perfil conservé una historia de marcas. Contrasté (1) con intersecciones explícitas de triángulos en 1 085 081 ensayos. Comprobé las edades con mínimos sobre marcas dominantes y la cota de tramos. En la componente del origen usé los costes de caminos fijos desde el origen a cada vértice. Para un arco de $s$ a $t$ sumé su coste al camino hasta $s$ y resté el camino hasta $t$. Son diferencias de retornos al añadir un mismo camino de regreso. Generan todos los costes de retorno por telescopaje. La reducción entera dio índice uno en los siete casos.

Para $2\le c\le16$ comprobé las 120 transferencias en ancho $3c+1$ con lista $(c+1,2c)$, junto con los generadores altos y el de cantidad de marcas. Para $2\le c\le10$ comprobé además las 330 transferencias de todos los anchos entre $2c+1$ y $3c$. En los 1 320 tableros de esta segunda prueba verifiqué los triángulos, la cota de edad, el retorno ordinario y la cancelación de la segunda tira. Revisé la versión integrada del texto con el nuevo umbral.

Desde la carpeta de esta nota, con Python 3.10 o posterior y aserciones activas, ejecutar

~~~sh
for ensayo in perfiles umbral contactos parejas
do
  python3 -B revision_perfiles_de_ancho_acotado/$ensayo.py | diff - revision_perfiles_de_ancho_acotado/$ensayo.log
done
~~~
