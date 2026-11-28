# Hasta tres clases independientes con multiplicidades arbitrarias

Sea $B$ un conjunto independiente de hasta tres puntos del dual simplificado.
Los puntos de $B$ tienen pesos enteros positivos arbitrarios.
Todos los demás puntos tienen un mismo peso $b\ge1$.
Su simplificación $Q_0$ tiene rango tres.
Cada recta que toca $B$ contiene hasta dos puntos de $Q_0$.
Las rectas que evitan $B$ admiten cualquier longitud.

**Teorema.** El vector $h$ del dual es una O-sucesión pura.

**Polinomios de las caras.** Denotemos por $Q$ el núcleo con sus pesos.
Sea $W=b|Q_0|$. Numeremos $B$ mediante algunos índices de $\{1,2,3\}$.
Sea $a_i$ el peso del punto especial $i$.
Escribamos $a(I)=\sum_{i\in I}a_i$ y $n=W+a(B)$.
Para $S\subseteq B$, definamos $Q_S=(Q\cup S)/S$ usando representantes simples en $S$.
Los lazos que produzca la contracción siguen presentes en esta definición.
Como $Q$ genera, $Q_S$ tiene rango $3-|S|$.

Clasifiquemos cada subconjunto generador según los puntos especiales que toca.
La suma de $(x-1)^{|A|}$ sobre subconjuntos no vacíos de una clase vale $x^{a_i}-1$.
Los subconjuntos exteriores permitidos generan $Q_S$.
Tomamos $x=1/y$ y multiplicamos por $y^n/(1-y)^3$.
La independencia de $S$ deja exactamente $3-|S|$ factores inferiores para $Q_S$.
Resulta
$$
H_N(y)=\sum_{S\subseteq B} y^{a(B\setminus S)}
 \prod_{i\in S}[a_i]_y\ H_{Q_S}(y).
$$
Aquí $H_X$ siempre denota el polinomio del dual de $X$.

**Diagramas.** En tres variables, tomemos un certificado $I$ para $Q$.
Para $b=1$ sirve el teorema del dual simple.
Para $b>1$ dilatamos las tres coordenadas del certificado unitario.
Cada celda se convierte en un cubo de lado $b$.
Su polinomio es $[b]_y^3H_{Q_0}(y^b)=H_Q(y)$, por el numerador de rectas.
Todos sus maximales tienen grado $W-3$.

Para $S=\{i\}$ usamos la escalera $E_i$ de la contracción en las otras dos coordenadas.
Las partes de su composición tienen tamaño $b$ o $2b$.
En la versión unitaria, cualquier punto $(x,y)$ de grado hasta $|Q_0|-3$ pertenece a ella.
En efecto, la ventana de cortes $[y+1,|Q_0|-x-1]$ contiene al menos dos enteros.
Ninguna parte de tamaño hasta dos permite dos cortes internos consecutivos ausentes.
La dilatación conserva esta inclusión. Así, cada proyección requerida de $I$ cabe en $E_i$.

Para $S=\{i,j\}$, sea $g_{ij}$ el peso de los puntos de $Q$ sobre $ij$.
La contracción tiene rango uno, $g_{ij}$ lazos y $W-g_{ij}>0$ elementos paralelos restantes.
Su polinomio es $[W-g_{ij}]_y$. Los lazos de la contracción corresponden a colazos al dualizar.
En concreto, en la suma por generadores, su factor $x^{g_{ij}}$ cancela la normalización correspondiente.
Usamos un intervalo de longitud $W-g_{ij}$ sobre el eje restante.
Para tres índices contraídos, todos los elementos son lazos y el polinomio vale uno.

Ordenemos primero y último los grupos de cada $E_i$ según las rectas especiales incidentes.
En una escalera de peso total $W$, el primer grupo acota la primera coordenada.
El último acota la segunda. Un grupo extremo de peso $g$ pone el máximo en $W-g-1$.
Colocamos el grupo $ij$, cuando es no vacío, sobre el extremo que acota el eje restante.
Para $B$ de tamaño tres, las dos rectas $ij$ e $ik$ son distintas por independencia.
Sus grupos de núcleo no vacíos también son distintos. Así, ambos extremos pueden asignarse.
Un grupo vacío no impone restricción, pues toda coordenada ya es menor que $W$.
Con estas elecciones, la sección de $E_i$ sobre el eje restante cabe en el intervalo de $ij$.
Si $g_{ij}>0$, esa sección llena todo el intervalo. Lo mismo ocurre para $E_j$.

**Unión de las caras.** Para un monomio de exponentes $u$ sea
$$S=\{i\in B:u_i<a_i\}.$$
En los índices de $S$ permitimos todos los exponentes menores que $a_i$.
En las otras coordenadas especiales restamos $a_i$.
Exigimos que el vector restante pertenezca al diagrama asignado a $S$.
Para $S$ vacío, ese diagrama es $I$.
Las regiones obtenidas son disjuntas. Su polinomio es la suma anterior.

Al bajar un exponente permanecemos en su diagrama o cruzamos un umbral.
Cada cruce proyecta el diagrama superior al diagrama adyacente.
Las inclusiones verificadas garantizan cierre por divisores.
Si cruzamos hacia tres índices bajos, basta el punto de dimensión cero.

**Pureza.** En una región maximal, los exponentes bajos alcanzan todos $a_i-1$.
Las coordenadas restantes deben estar sobre un maximal del diagrama correspondiente.
Para $|S|=0$ o $1$, el grado total es $n-3$.
Para $S=\{i,j\}$, el grado candidato es $n-3-g_{ij}$.
Si $g_{ij}>0$, el extremo pertenece a la sección completa de $E_i$.
Podemos aumentar $u_j$ desde $a_j-1$ hasta $a_j$ y entrar en esa escalera.
Así, ese candidato tampoco termina antes de grado $n-3$.
Con $g_{ij}=0$ ya alcanza el grado final.
Si $|S|=3$, cualquier intervalo adyacente tiene longitud positiva.
Podemos aumentar una coordenada y entrar en ese intervalo.
Todo maximal tiene por tanto el mismo grado. $\square$

**Controles.** Las dos implementaciones reconstruyen los ideales por exponentes.
El programa cubo.py incluye núcleos con dilatación común y rectas con dos puntos especiales.
El control independiente rev_cubo.py verifica las tres cardinalidades posibles de $B$.
