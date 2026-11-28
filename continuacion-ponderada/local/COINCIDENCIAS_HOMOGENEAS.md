# Anclas compartidas con exteriores de peso común

Los $n$ exteriores a la recta $L$ están en posición general y comparten un peso positivo.
Las clases de $L$ tienen pesos positivos arbitrarios e independientes.
Cada ancla compartida agrupa varias aristas disjuntas del grafo exterior completo.
Los demás bloques contienen una arista privada, real o virtual.

Sea $G$ el grafo formado por todas las aristas de bloques compartidos.
Escribamos $R=|E(G)|$. Un conjunto de vértices es independiente si no contiene ninguna arista de $G$.

**Teorema.** Si $G$ tiene un conjunto independiente de tamaño al menos $R$, existe un certificado puro.
En particular una sola ancla puede reunir arbitrariamente muchas secantes, con todas las demás privadas.

## Perfiles y pasos unitarios

Numeremos los centros $0,\ldots,n-1$ dejando el conjunto independiente al final.
Cada arista $ij$, con $i<j$, cuenta en la fila $i$.
Un prefijo de bloques da un perfil $a_i$, contando las aristas procesadas en esa fila.
Los exteriores tienen pesos iguales, por lo que las ventanas equivalen a
$$0\le a_i-a_{i+1}\le1.$$
Llamemos admisibles a estos perfiles.
El perfil final es $c_i=n-1-i$.

Podemos pasar entre cualesquiera perfiles admisibles $a\le b$ aumentando coordenadas individualmente.
Agregamos los niveles requeridos en orden creciente de nivel y después de índice.
Para agregar el nivel $d$ en la fila $i$, su vecina anterior debe alcanzar $d$.
Eso está asegurado por el orden de índices y la admisibilidad de $b$.
Su vecina posterior debe alcanzar $d-1$, ya disponible por el orden de niveles.
Se omite cada condición cuando falta la vecina.
Así todos los pasos intermedios son admisibles.

## Programar las anclas compartidas

Si $R=0$, alcanza el orden por columnas de CUATRO_EXTERIORES.md.
En otro caso sea $r$ el último índice inicial de una arista de $G$.
Ninguna arista de $G$ tiene ambos extremos en la cola independiente.
Por tanto $n-r-1\ge R$.
Elijamos cualquier orden para los bloques compartidos.

Para un bloque compartido, $u_i$ indica que activa alguna arista de la fila $i$.
Por disyunción dentro del bloque, $u_i$ vale cero o uno.
Además $u_i=0$ para $i>r$.
Su coste $s$ será la cantidad de rachas de unos en $(u_0,\ldots,u_r)$.
El coste total $H$ sobre todos los bloques satisface $H\le R$.

Al empezar este bloque, sea $h$ el coste acumulado anterior.
El perfil base vale $h$ para $i\le r$ y $(h-(i-r))^+$ para $i>r$.
Comenzamos con el perfil nulo.
Primero aumentamos hasta el perfil preparatorio
$$
p_i=\begin{cases}
h+\sum_{j=i}^{r-1}\max(0,u_{j+1}-u_j),&i\le r,\\
(h-(i-r-1))^+,&i>r.
\end{cases}
$$
Es admisible y domina el perfil base.
En particular $p_r=p_{r+1}=h$.
El bloque compartido lleva simultáneamente el perfil de $p$ a $p+u$.
Para $i<r$, la diferencia entre vecinos del resultado es
$\max(0,u_{i+1}-u_i)+u_i-u_{i+1}$, igual a cero o uno.
En la frontera del prefijo queda $u_r$ y la cola mantiene su pendiente.
Así también resulta admisible el perfil posterior.

Dentro del prefijo, sus alturas no superan $h+s$.
En efecto, el número de ascensos restantes más $u_i$ cuenta rachas de unos restantes.
La cola preparatoria queda por debajo de $(h+s-(i-r))^+$ porque $s\ge1$.
Podemos completar entonces con aumentos individuales hasta el nuevo perfil base de altura $h+s$.
Esto construye todas las etapas por inducción.

Tras procesar los bloques compartidos, el perfil base de altura $H$ no supera $c$.
En el prefijo esto sigue de $H\le n-r-1$.
En la cola, descontar $i-r$ preserva la misma cota.
Completamos hasta $c$ por pasos individuales.

Cada fila recibió tantos pasos compartidos como aristas no privadas tenía.
Sus aumentos totales suman $c_i$, exactamente el número de aristas de esa fila.
Por consiguiente hay una arista privada distinta para cada paso individual.
Podemos asignarlas en cualquier orden dentro de su fila.
Ya tenemos una ordenación de todos los bloques que cumple todas las ventanas.
El criterio de apilamiento demuestra el teorema.

Si sólo hay una ancla compartida con $k$ secantes, forman un emparejamiento.
Cada par aporta un vértice a un conjunto independiente de $k=R$ vértices. ∎

**Forma más precisa.** Para cualquier orden de centros, basta $H\le n-r-1$.
Esta cota puede ser menor que la cantidad de aristas compartidas.
El coste contabiliza las rachas y permite probar directamente la suficiencia.

## Comprobar órdenes prescritos sin enumerar las aristas privadas

Fijemos tanto el orden de los centros como el de los bloques compartidos.
Sea $u_i^j$ el indicador de activación de la fila $i$ por el bloque $j$.
Pongamos $e_i^j=\sum_{d<j}u_i^d$ y $r_i=c_i-\sum_j u_i^j$.
Escribamos $p_i^j$ para el número de aristas privadas anteriores al bloque $j$.

Estos enteros deben quedar entre cero y $r_i$, y ser no decrecientes con $j$.
Antes y después de cada bloque, deben ser admisibles los dos perfiles
$$p_i^j+e_i^j,\qquad p_i^j+e_i^j+u_i^j.$$
Estas condiciones también son suficientes.
Entre bloques consecutivos interpolamos por pasos individuales entre los perfiles correspondientes.
Después completamos hasta $c$.
Los números de pasos privados por fila vuelven a ser exactamente los disponibles.

Todas las relaciones tienen la forma $p_v-p_u\le d$ con $d$ entero.
Las cotas unarias se representan usando una variable común de referencia.
El sistema tiene solución si y sólo si su grafo de diferencias carece de ciclo negativo.
Las longitudes de caminos mínimos desde un origen auxiliar dan una solución entera cuando existe.
El origen se conecta a todas las variables con aristas de longitud cero.
Esto proporciona un test polinómico para los dos órdenes prescritos.
Un fracaso limita esta construcción particular de apilamiento.

**Control.** coincidencias_homogeneas.py verificó 25 emparejamientos y otros 100 espacios.
Incluyó 952 aristas en anclas compartidas entre estos últimos.
En cada caso verificó todos los prefijos y la cobertura exacta de las secantes.
