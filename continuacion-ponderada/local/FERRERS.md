# Triples con vecindarios anidados y pesos exteriores libres

Cada recta larga contiene exactamente un punto de un conjunto distinguido $H$ y dos puntos exteriores.
Todos los puntos de $H$ tienen peso común $b$.
Los demás pesos son enteros positivos arbitrarios.
Cada triple determina una arista entre sus dos exteriores. El grafo exterior $G$ es simple.
Escribamos $h=|H|$.

**Teorema.** Elijamos una cobertura de vértices $A$ de $G$. Pongamos $B=V(G)\setminus A$.
Partamos los vértices de $B$ con peso menor que $b$ en $r$ listas.
En cada lista, los vecindarios en $A$ deben decrecer por inclusión.
Basta la desigualdad
$$
h\ \ge\ |A|+\max(0,r-1)
$$
para realizar el vector $h$ del dual mediante un ideal puro.

**Demostración.** Ordenemos primero los puntos de $A$, cada uno seguido por su testigo distinto en $H$.
Reservemos después un punto de $H$ entre cada par de listas consecutivas.
Coloquemos los testigos restantes al final del prefijo inicial.
Siguen los vértices de $B$ con peso al menos $b$, en cualquier orden.
Por último vienen las listas ligeras, con los separadores reservados.

Usemos el [ideal uniforme por intervalos](../hall/PRIVADAS.md).
Para cada arista borremos el sitio cuyos extremos son sus dos vértices.
Su extremo izquierdo está siempre en $A$.
Su intervalo interior contiene al testigo inmediatamente posterior.
Al remover ese testigo queda un sitio retenido, pues empieza en $H$.
Si se vacía el intervalo, su altura inicial era $b$.
La pérdida de altura resulta a lo sumo $b$.

Toda reducción del intervalo interior que quite su primera clase cuesta al menos $b$.
Queda considerar las reducciones exclusivamente por el extremo derecho.
Para una arista dentro de $A$, el predecesor del extremo derecho es otro testigo.
Para una arista terminada en $B$, un predecesor pesado también cuesta al menos $b$.
Si el predecesor es ligero, pertenece a la misma lista.
Su vecindario contiene el del vértice que acaba de salir.
Por tanto, el intervalo acortado todavía corresponde a una arista borrada.
El argumento continúa hasta cruzar un separador, un testigo o un vértice pesado.
En todos los casos el primer sitio retenido cuesta al menos $b$.
La altura perdida es exactamente $b$ para cada arista.

Esas columnas eliminan del polinomio reverso el producto $[w_u][b][w_v]$ por arista $uv$.
Es precisamente la [pérdida por cada recta triple](../geometry/RELAJACION.md).
Las pérdidas de las columnas disjuntas se suman.
Los ápices retenidos tienen el grado común requerido. $\square$

**Rectas dentro de un tramo de columnas.** Admitimos también rectas adicionales disjuntas dentro de $B$.
Cada una debe ocupar un intervalo consecutivo de la palabra completa.
Podemos borrar todos los ápices con ambos extremos en esa recta.
Sus subintervalos quedan borrados, por lo que esas columnas pierden toda su altura.
Es exactamente el recorte del uniforme al rango dos dentro de ese bloque.
En efecto, cada soporte con al menos tres clases del bloque pierde su condición generadora.
El ideal uniforme restringido al bloque cuenta esos soportes mediante sus intervalos internos.
Esto también sigue del [lema de bloques](../raiz/BLOQUES.md).
Ningún guardián izquierdo del argumento anterior empieza en $B$.
Por tanto las pérdidas por aristas siguen siendo exactamente $b$.

**Corolario.** Supongamos que $G$ es bipartito y los vecindarios de sus columnas están anidados.
Ubiquemos todos los vértices aislados al final, como columnas de vecindario vacío.
La primera columna incide en cada fila no aislada.
Sus triples requieren distintos puntos de $H$, por unicidad de rectas.
Así $h$ alcanza la cantidad de filas. Una sola lista de columnas basta.
Puede conservarse su orden original aunque se intercalen pesos mayores que $b$.
La misma prueba termina al alcanzar cualquier columna pesada.

En particular, tomemos un cuadrado latino de cualquier orden $n$.
Usemos como triples cada fila, columna y símbolo de una entrada.
Las parejas dentro de una población determinan inicialmente rectas ordinarias.
Ponemos peso común $b$ en los símbolos y pesos independientes en filas y columnas.
El grafo exterior es $K_{n,n}$ y se aplica el corolario.
También podemos declarar colineal toda la población de columnas.
En el espacio inicial, los $n^2$ triples requieren al menos $n$ puntos para cubrirlos.
En efecto, cada punto incide en exactamente $n$ triples.

**Ejemplo racional.** Tomemos los puntos $(1+t^2,t+t^3)$ para los parámetros
$$
(2,-3,-1/2,1/3),\ (4,-5/3,-1/4,3/5),\ (-7/6,-1/13,6/7,13).
$$
Cada bloque corresponde a una población del cuadrado latino de orden cuatro.
El [programa](ferrers.py) determinó todas las ternas colineales mediante determinantes racionales.
Encontró las dieciséis requeridas y verificó el ideal para doce pesos concretos.

El mismo programa comprobó 240 espacios adicionales con 8.611 triples.
Incluyó 80 configuraciones con rectas adicionales dentro de las columnas.
Todas las comprobaciones usaron el numerador calculado directamente desde las rectas. [Registro](ferrers.log)

La [revisión independiente](../geometry/rev_ferrers.py) examinó todos los subintervalos conservados.
Contrastó 60 geometrías y 774 aristas contra el numerador completo. [Registro independiente](../geometry/rev_ferrers.log)
