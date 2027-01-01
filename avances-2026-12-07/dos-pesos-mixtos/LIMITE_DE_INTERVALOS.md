# Rigidez de la regla de alturas cuando se distinguen las sumas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Qué se puede cambiar

En [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md), abreviada AI, se puede intentar elegir las pérdidas por la recurrencia sin usar las incidencias. Ese intento **no basta en general**, incluso permitiendo cualquier orden. Damos la obstrucción exacta a la libertad numérica con sumas distintas y un ejemplo con cada peso repetido una cantidad arbitraria de veces.

Sea $N$ simple de rango tres. Los distintos pesos se llaman colores $v$ y tienen multiplicidades $m_v$. Pedimos que todas las sumas
$$
 \sum_v e_v v,\qquad 0\le e_v\le m_v,\quad e_v\text{ enteros}
$$
sean diferentes para vectores diferentes. Por ejemplo sirven las potencias sucesivas de una base mayor que todas las multiplicidades.

**Lema.** En cualquier palabra de pesos $w_i$, toda elección de pérdidas que siga AI, (6), admite conjuntos $S_{ij}\subset\{i+1,\ldots,j-1\}$ con
$$
 D_{ij}=\sum_{k\in S_{ij}}w_k .
$$
Si el conjunto es no vacío contiene $i+1$ o $j-1$. Bajo la hipótesis de sumas distintas, la igualdad AI, (5), equivale a la identidad en indeterminadas independientes $z_v$
$$
 \sum_{i<j}z_{w_i}z_{w_j}
 \left(\prod_{k\in S_{ij}}(1+z_{w_k})-1\right)
 =
 \sum_{L}\ \sum_{\substack{T\subseteq L\\ |T|\ge3}}
 \prod_{p\in T} z_{w_p}. \tag{1}
$$
Las rectas $L$ de tres o más puntos son las reales, con los pesos correspondientes.

**Prueba.** Si la pérdida es cero se usa el vacío. Si es positiva la elección de uno de los dos vecinos en el mínimo añade a su conjunto la posición que acaba de entrar. Esa posición es nueva y adyacente a un extremo. Esto prueba lo primero por inducción.

Multiplicamos AI, (5), por $(x-1)^3$. Usamos primero indeterminadas $y_v$ en lugar de $x^v$. Todos los exponentes de $y_v$ están entre cero y $m_v$, pues en cada producto se usan posiciones distintas. La sustitución $y_v=x^v$ separa todos los monomios de ese rango por hipótesis. Podemos por tanto comparar los polinomios en las $y_v$. Cambiamos $y_v=1+z_v$. En la derecha, cada subconjunto de al menos tres puntos de una recta se obtiene una vez por sus extremos en la palabra de puntos reales. El cambio de variables es invertible. Queda (1). $\square$

## 2. Un peso por punto

**Teorema.** Si además $m_v=1$ para cada color, en cada orden que admite AI, (5) y (6), se tiene necesariamente $D_{ij}=d_{ij}$, la masa interior real de la recta de $i,j$. Cada recta de al menos tres puntos debe aparecer en uno o dos intervalos consecutivos. En particular
$$
 \sum_{L:\ |L|\ge3}(|L|-2)\le n-1 . \tag{2}
$$

**Prueba.** En (1) el coeficiente de $z_{w_i}z_{w_k}z_{w_j}$ con $i<k<j$ solo puede proceder de la celda $(i,j)$. Es uno si y solo si $k\in S_{ij}$. A la derecha es uno si y solo si $i,k,j$ son colineales. Queda determinado cada conjunto. Si en una recta hubiera dos huecos no vacíos, tomamos el punto inmediatamente anterior al primer hueco y el inmediatamente posterior al segundo. Hay al menos un punto de la recta entre ambos, pero ninguna de las dos posiciones interiores adyacentes está en ella. Se contradice el lema. Cada recta ocupa por tanto al menos $|L|-2$ adyacencias de la palabra. Ninguna adyacencia sirve a dos rectas distintas. Esto da (2). $\square$

Para un orden fijo queda una prueba exacta de viabilidad. Se calculan las alturas reales de AI y se verifica su condición (1). Si falla, cambiar solo las pérdidas no puede reparar ese orden. Las dos cotas de AI, §3, son suficientes. Aquí no se afirma que sean necesarias.

## 3. Muchas copias de cada peso

Supongamos que todas las rectas tienen a lo sumo tres puntos. En (1) todos los coeficientes son no negativos y el lado derecho es homogéneo de grado tres o nulo. Cada celda de pérdida positiva usa por tanto **una sola** posición interior, adyacente a uno de sus extremos. Aun si los pesos se repiten, se requiere exactamente el multiconjunto de tipos de ternas originales.

**Corolario.** Para cada $m\ge1$ hay un ejemplo con siete pesos, todos de multiplicidad $m$, en el que no sirven AI, (5) y (6), en ningún orden.

Usamos colores indexados por los residuos módulo siete y pesos $(m+1)^i$, $0\le i\le6$. Sobre los colores tomamos las siete ternas
$$
 \{i,i+1,i+3\}\pmod 7 .
$$
Cada par de colores aparece una vez porque las seis diferencias ordenadas de $0,1,3$ son distintas. En cada color numeramos sus puntos por residuos módulo $m$. Para cada terna de colores en el orden mostrado tomamos todas las ternas de puntos con índices $p,q,p+q$ módulo $m$. Ningún par se repite, ya que en una terna de colores dos índices determinan el tercero. Completamos las demás rectas con pares. Esto define un matroide simple de rango tres, pues cada par determina una recta y hay puntos fuera de ella. Hay $7m^2$ ternas.

Asignemos cada celda positiva a la adyacencia formada por su posición interior y el extremo vecino. Si hay dos opciones elegimos una. Para una adyacencia dada, sus dos colores tienen que ser distintos y determinan el tercer color. Cada una de las $m$ posiciones de ese tercer color puede participar a lo sumo una vez con esa adyacencia. Las tres posiciones determinan los dos extremos y por tanto la celda. Luego las $7m-1$ adyacencias pueden pagar a lo sumo $(7m-1)m$ ternas. Faltan al menos $m$. Esto prueba el corolario. $\square$

## 4. Alcance del fallo

La obstrucción recae sobre los bloques rectangulares de AI con una única palabra de pesos. No limita otras particiones de los monomios. Para $m=1$ el ejemplo es el plano de Fano, que sí admite una pila para todo peso por [la prueba en conos](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md). Para continuar conviene permitir órdenes distintos en regiones distintas, con una condición explícita para el cierre por divisores al pasar de una región a otra.

[Revisión independiente](REVISION_LIMITE_DE_INTERVALOS.md).
