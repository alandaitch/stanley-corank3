# Ciclos de parejas con pesos arbitrarios

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con rectas de hasta tres puntos. Los pesos son enteros positivos arbitrarios. Borramos primero un punto de libre elección y después siempre un punto de peso máximo entre los restantes. Paramos al quedar una recta. Para cada piso $i$ de pivote $p_i$ anotamos una arista $xy$ por cada terna $p_i xy$ que aún estaba completa. Sea $F_i$ el emparejamiento que se obtiene. Los emparejamientos no repiten aristas.

**Teorema.** Si el grafo de todas las aristas anotadas tiene grado máximo dos, hay una pila real anidada en ese orden. En particular el vector $h$ del dual de la expansión es una O-sucesión pura.

No se acota la cantidad de parejas en un piso ni el número de pisos. Basta que cada punto figure en hasta dos ternas cuyo primer punto borrado sea otro. El punto mismo puede ser el primero en muchas más ternas. La prueba es a mano.

En §4 damos una condición más amplia. El grafo puede tener componentes de grado arbitrario si se separan en el tiempo.

### La pila

En el piso $i$ ordenamos los puntos posteriores como una palabra y reunimos cada pareja de $F_i$ en una sola parte. Sus dos letras deben ser consecutivas. Las otras partes son individuales. Para pasar al piso siguiente se borra una letra $q=p_{i+1}$ de peso $b$. Cada corte nuevo $l$ necesita un corte anterior en $[l,l+b]$. El máximo de los pesos de las letras anteriores es $b$. El test de ventana y la conclusión para el vector $h$ son los de [DOS_RAYOS, §§2 y 3](DOS_RAYOS.md). Solo debemos dar los órdenes.

Si repetimos la palabra sin $q$, todo corte nuevo sirve, incluso si se abren todas las parejas anteriores. En efecto, antes de la posición de $q$ se avanza hasta el corte anterior de la misma posición o hasta una letra más allá. Después de quitar $q$ se usa el corte anterior que dista $b$ hacia delante, o el de una letra antes. Véase el [lema del orden maestro](../../avances-2026-11-29/t3/RESULTADO.md). Haremos además cambios de orden.

## 2. Girar un intervalo

Sea $I$ un intervalo de la palabra anterior formado por partes completas, situado estrictamente antes de la parte de $q$. Su masa no cambia. Sea $z$ el peso de su primera letra. Pasamos esa letra al final de $I$, sin otro cambio en el intervalo. Suponemos que en cada pareja anterior de $I$ la primera letra pesa a lo sumo $z$. Basta tomar al principio de $I$ una letra de peso máximo del intervalo.

**Lema.** Cualquier corte entre letras de la palabra girada dentro de $I$ tiene un testigo. Se permite hacer estos giros simultáneamente en intervalos disjuntos. Después de la parte de $q$ se permite la regla reflejada, pasando la última letra al principio.

**Prueba.** Restamos el comienzo de $I$ de todas las coordenadas. Para un corte nuevo $l$ situado antes o al inicio de la letra trasladada, $l+z$ es un corte entre letras de la palabra anterior, quizá el final del intervalo. Si es un extremo de parte ya sirve por $0<z\le b$. Si parte una pareja tras su primera letra de peso $u$, el inicio de esa pareja es $l+z-u\in[l,l+b]$. Los extremos exteriores del intervalo no cambian. Para la regla reflejada medimos desde la derecha. El test es idéntico porque las masas totales difieren en $b$. Los intervalos no se afectan porque mantienen su masa. Los demás cortes siguen la regla del orden maestro. Los testigos de cortes propios son propios ya que $0<l\le l+b$ y $l+b$ es menor que la masa anterior, en coordenadas globales. $\square$

## 3. Romper cada ciclo al activarse

Fijamos un orden de las componentes del grafo de §1. Cada una ocupa un intervalo. En un camino usamos la palabra de sus vértices en orden de recorrido. Quitamos cada punto cuando se borra. Sus aristas siguen siendo contiguas cuando se requieren. Los vértices aislados no necesitan elección.

Para un ciclo $C$ sea $i$ el primer piso en que aparece alguna de sus aristas. En ese piso están presentes todos sus vértices. En efecto cada uno aparece en dos aristas anotadas y ninguna pudo anotarse tras su borrado. Además, si hay otro piso, el pivote siguiente $q$ no pertenece a $C$. De lo contrario, ambas aristas de $q$ habrían tenido que aparecer a más tardar en $i$, imposible por ser $F_i$ un emparejamiento.

Trabajamos desde el extremo por el que $C$ aparece antes que $q$. Entre los extremos de las aristas de $F_i$ en ese ciclo tomamos uno de peso máximo, digamos $x$. Llamamos $y$ a su vecino en la arista del emparejamiento. Recorremos el ciclo desde $x$ hacia $y$ hasta escribir una vez cada vértice. Usamos este mismo orden desde el principio, leído desde el extremo elegido. Todas las aristas requeridas en $i$ son contiguas, pues la única cortada es la otra incidente a $x$. No importa si alguna letra aislada en ese piso pesa más que $x$.

Al pasar al piso siguiente movemos $x$ al final del intervalo leído en ese sentido. Se cumple el lema de §2 porque $x$ domina las primeras letras de todas las parejas anteriores de ese ciclo. Ahora la única arista del ciclo separada es $xy$, que nunca volverá a pedirse. No hacemos más giros en ese ciclo. Al borrar letras se conservan contiguas todas las parejas que se necesitarán. Si no hubiera transición al activarse el ciclo, todas sus aristas deberían estar en un solo emparejamiento, imposible.

Las decisiones de sentido son simultáneas. Las posiciones relativas de las componentes estaban fijadas antes de ordenar sus interiores. Una componente que gira no contiene a $q$ y el giro de otra no cambia de qué lado está. Al reunir las parejas nuevas solo se suprimen cortes entre letras. El lema prueba todas las ventanas y con ello el teorema. $\square$

## 4. Separar también en el tiempo

Consideremos el siguiente criterio recursivo para un conjunto de letras $U$ en un intervalo de pisos $[s,t]$. Empezamos con todas las letras del primer piso y todo el intervalo. En el problema actual solo se cuentan las aristas internas a $U$ en esos pisos. Se acepta un problema si se puede terminar con las reglas siguientes.

- Si el grafo conjunto tiene grado máximo dos, aceptar por §3.
- Si está desconectado, tratar sus componentes por separado en el mismo intervalo de pisos.
- Si hay un piso $d$ sin aristas internas, tratar las dos partes $[s,d-1]$ y $[d+1,t]$ por separado. Una parte vacía no requiere prueba.

**Corolario.** Si el problema inicial se acepta, vale la misma conclusión.

En efecto, mantenemos un intervalo de palabra por cada componente durante toda la llamada que la trata. Sus letras solo se quitan al borrarse. Ningún emparejamiento de esos pisos atraviesa los límites entre componentes. Podemos hacer las construcciones de cada una libremente, con el sentido del giro determinado por los intervalos que contienen al pivote siguiente o por el sentido ya fijado si está fuera. En cada transición se mide desde el extremo que deja el intervalo antes de $q$, salvo en el intervalo que contiene a $q$, donde se usa la regla del orden maestro en torno a esa letra.

Al separar en $d$, copiamos en ese piso el orden de la parte anterior sin la letra que se borra, abriendo todas sus parejas. Si no hay parte anterior, elegimos cualquier orden. Desde $d$ se puede reordenar el intervalo completo para entrar en la parte siguiente. En efecto en $d$ solo había individuales de peso a lo sumo $b$, el peso del pivote que se borra al entrar en esa parte. Para un corte nuevo interior, el primer extremo anterior del intervalo que lo alcance está a distancia a lo sumo $b$, pues el intervalo empieza a la misma distancia del extremo elegido y conserva su masa o pierde precisamente $b$. Si el pivote está dentro del intervalo, se usa la lectura desde la izquierda. La misma verificación cubre las fronteras de los intervalos. Las ventanas locales se reúnen porque ningún orden cambia la masa del intervalo. La recursión es finita y prueba el corolario. $\square$

## 5. Límites

Un camino no necesita giros. Un ciclo completo de al menos tres puntos no cabe como aristas contiguas de una sola lista que contenga todos sus vértices. Por ejemplo, con tres puntos $x,y,z$ y tres pivotes iniciales distintos podemos pedir sucesivamente las parejas $xy,yz,zx$. La construcción evita exigir las tres adyacencias en una misma lista.

No se puede girar cualquier letra al principio sin comparación de pesos. Con $b=10$ consideremos el segmento $1,9,8$ con la última pareja fusionada. Al pasar el uno al final se obtiene $9,8,1$. El corte 9 tiene ventana $[9,19]$. El final anterior del segmento es 18 y sí sirve. Para ver el fallo tomemos en cambio el segmento $5,9,8$. Tras el giro, el corte 9 pide $[9,19]$ y los extremos anteriores 5 y 22 quedan fuera. Se realiza con el pivote de peso diez después del segmento y con la única terna que da la pareja. El fallo es del giro sin condición, no de la conjetura.

[Revisión independiente](REVISION_GIRO_CICLOS.md).
