# Varios pesos independientes sobre una recta con suficientes puntos de peso común

Sea $A$ una recta de una geometría simplificada de rango tres.
Sean $p_1,\ldots,p_t$ puntos de $A$ con pesos positivos arbitrarios, donde $t≥2$.
Los otros puntos tienen peso entero común $b≥1$.
Sean $c$ sus puntos sobre $A$ y $k$ sus puntos exteriores.

**Teorema.** Si $c≥k(k-1)$, el vector $h$ del dual admite un ideal puro.
No hay límites sobre $t$, los pesos individuales ni las incidencias.
A continuación damos condiciones menos exigentes, calculables desde las rectas.

## Perfiles de las partes

Empecemos con $b=1$. Pongamos $W=c+k$ y $n=W+\sum_p a_p$.
Para cada distinguido $p$, las rectas por $p$ distintas de $A$ particionan los $k$ exteriores.
Escribamos $g_{pj}$ para los tamaños de sus grupos. Definamos
$$
 z^p_u=\sum_j(g_{pj}-u)^+,\qquad d^p_s=\#\{u≥1:z^p_u≥s\},\qquad 1≤s≤k.
$$
Sea $\mathcal L$ el conjunto de rectas que evitan todos los distinguidos.
Ninguna coincide con $A$. Su longitud se escribe $l_L$.
Para el piso $s$ quedan $F_s=W-s-\sum_p d_s^p$ plazas unitarias.
Cada distinguido recibirá su propia parte de longitud $a_p+d_s^p$.

**Criterio.** Para $i≥1$, sea $E_i=\sum_{L\in\mathcal L}(l_L-i-1)^+$.
Tomemos cadenas de etiquetas positivas, de suma $E_i$ en el nivel $i$.
Cada cadena decrece estrictamente, salvo repeticiones permitidas únicamente en $k$.
Sus etiquetas son como máximo $k$.
En cada piso, una cadena activa tiene alguna etiqueta mayor o igual que $s$.
Consume una plaza más que la cantidad de tales etiquetas.
Si en todos los pisos el consumo total es hasta $F_s$, existe un ideal puro para todos los pesos.

**Prueba.** En cada piso, a cada cadena activa asignamos una parte según su consumo.
Agregamos los $t$ distinguidos y partes unitarias hasta alcanzar $n-s$.
Hay al menos dos partes porque $t≥2$.
Cada $z^p_u$ positivo es estrictamente mayor que el siguiente.
Así, cada parte distinguida decrece a lo sumo uno entre pisos.
Igual sucede con las partes de cadena, interpretando su desaparición como una unidad disponible.

Fijemos el orden inicial de las partes.
Cuando algunas decrecen, elijamos una de ellas como pivote.
Las anteriores que decrecen pasan de $v$ a $(v-1,1)$.
En el pivote queda solamente $v-1$.
Las posteriores que decrecen pasan a $(1,v-1)$.
Si no decrece ninguna, eliminamos una unidad disponible.
La factibilidad del piso siguiente garantiza esa unidad.
Los segmentos distinguidos permanecen ordenados.
Todo corte nuevo coincide con alguno anterior o con éste menos uno.
En particular, un corte nuevo junto a una unidad añadida después del pivote recupera el antiguo comienzo.
La escalera de cortes del piso siguiente queda contenida en la anterior.

Coloquemos el piso $s$ en altura $s-1$.
Para cada corte interior $v$, su esquina plana tiene exponentes $(v-1,n-s-v-1)$.
Todas las esquinas de la pila tienen grado $n-3$.
La unión es un ideal puro.

Para comprobar el polinomio, sea $P_m$ el número total de partes de longitud $m≥2$.
Las cadenas contribuyen $E_{m-1}-E_m$, contando rectas de $\mathcal L$ con $l_L≥m+1$.
La cantidad de pisos con $d_s^p=j$ es $z^p_j-z^p_{j+1}$, tomando $z^p_0=k$.
Por tanto el aporte de $p$ a $P_m$ es
$$
 \#\{j:a_p+g_{pj}≥m+1\}-(d_p-1)\mathbf1_{a_p≥m+1},
$$
donde $d_p$ cuenta las rectas por $p$, incluyendo $A$.
En efecto, para $m≥a_p$ alcanza contar los grupos con $g_{pj}≥m-a_p+1$.
Para $m<a_p$ ambos términos se cancelan.

El numerador plano de cada composición de total $N_s=n-s$ es
$$1-\sum_{v\text{ parte}}z^{N_s-v}+(\#\text{partes}-1)z^{N_s}.$$
Sale dividiendo la escalera por intervalos entre cortes sucesivos.
El intervalo $(u,v]$ de un corte interior aporta $z^u[v-u]_z[N_s-v]_z$.
Aquí $[j]_z=1+\cdots+z^{j-1}$.
Multiplicando por $(1-z)^2$ y sumando se cancelan los extremos intermedios.
Para el numerador tridimensional multiplicamos cada piso por $z^{s-1}(1-z)$.
Las constantes suman $1-z^k$, que registra la recta principal $A$.
Las partes aportan $P_m-P_{m-1}$ en grado $n-m$, para $m≥3$.
Así aparecen las demás rectas con signo negativo y sus correcciones puntuales con signo positivo.
Los puntos unitarios sólo afectan grados mayores.
Esto coincide con el [numerador de incidencias](../geometry/SEMILINEAL.md) hasta grado $n-3$.
Ambos polinomios de Hilbert tienen grado máximo $n-3$. Por tanto coinciden.

## Escalar los puntos ordinarios independientemente

Sustituimos cada unidad de un piso por $b$ y cada parte distinguida por $a_p+b d_s^p$.
Ahora el piso ocupa un tramo vertical de anchura $b$.
Cada corte nuevo tiene alguno anterior en su posición o $b$ unidades después.
En efecto, el procedimiento del pivote conserva los distinguidos situados antes de ambos cortes.
Sólo se pierde, o se repone, un bloque de $b$ unidades.
Las esquinas superiores de las losas tienen grado $\sum a_p+bW-3$.
El resultado sigue siendo un ideal puro.

El numerador de las losas y el numerador geométrico son especializaciones de polinomios enteros.
Las variables formales son $z^b,z^{a_1},\ldots,z^{a_t}$.
En las losas se usa la fórmula plana anterior y el factor $z^{b(s-1)}(1-z^b)$.
En el numerador geométrico todos los exponentes son sumas de pesos.
Para $b=1$, ya comprobamos la identidad para todas las elecciones enteras positivas de los $a_p$.
Esto implica la identidad formal.
De haber términos distintos, elijamos $a_p=B^p$, usando $B$ mayor que todos los exponentes formales.
Las potencias resultantes serían distintas por unicidad de la escritura en base $B$.
Por tanto la identidad también vale para cualquier entero $b≥1$.

## Una elección explícita de cadenas

Para cada $L\in\mathcal L$ con $l_L≥3$, usemos una cadena $(l_L-2,l_L-3,\ldots,1)$.
Estas etiquetas dan exactamente $E_i$ y son menores que $k$.
En efecto, $L$ contiene a lo sumo un punto de $A$.
En el piso $s$ consumen en total
$$ T_s=\sum_{L:\,l_L≥s+2}(l_L-s).$$
Por ello basta $W-s≥\sum_p d_s^p+T_s$ para cada $s$.
En particular, basta
$$
 c≥\sum_p(\max_j g_{pj}-1)+\sum_{L:\,l_L≥3}(l_L-1).
$$
Para cada $p$, el primer término utiliza hasta las parejas exteriores de su mayor grupo.
Para cada $L$ larga, sea $v$ la cantidad de puntos fuera de $A$.
Entonces $v≥2$ y $l_L-1≤v≤2\binom v2$.
Las parejas asignadas a todas estas rectas son disjuntas por unicidad de incidencia.
La suma queda bajo $2\binom k2=k(k-1)$, probando el teorema. □

**Dos clases distinguidas.** Siempre se cumple $F_s≥c$.
Sean $u=d^x_s$ y $v=d^y_s$.
Si $u>0$, la definición implica $k-s≥\sum_j\min(g_{xj},u)$.
En el lápiz de $x$ un grupo tiene al menos $u$ puntos.
Si $v>0$, algún grupo de $y$ tiene por lo menos $v+1$ puntos.
Éstos pertenecen a grupos distintos del lápiz de $x$.
Así la suma de mínimos alcanza $u+v$.
Para $v=0$ basta el grupo de $x$, y para $u=0$ se intercambian los papeles.
En particular alcanza $c≥\sum_{L:l_L≥3}(l_L-1)$.
Cuando todas las rectas que evitan ambos puntos son ordinarias, cualquier incidencia restante sirve.

**Controles.** El [constructor](varios_pesos_tablero.py) ensayó hasta quince pesos distinguibles.
Verificó 1.804 escaleras y 66.481 coeficientes entre los 352 perfiles que pasaron el criterio.
En otros 198 perfiles el consumo superó las plazas de alguna capa.
La fórmula suficiente no decide esos casos. [Registro](varios_pesos_tablero.log)
La [auditoría independiente](../local/rev_partes_distinguidas.py) reconstruyó 606 certificados en 230 espacios.
Comparó 74.433 cortes y 47.874.346 monomios. [Registro](../local/rev_partes_distinguidas.log)

## Una cota lineal con cantidad fija de pesos libres

En cada piso vale
$$F_s≥c-\binom{t-1}{2}.$$
Para probarlo, sean $r$ los lápices con altura positiva.
Si $r=0$, la conclusión es inmediata.
Sea $p$ de altura máxima $u$ y tomemos $d=\min(u,r-1)$ otros lápices activos.
Reservemos el grupo máximo de $p$.
Cada grupo máximo elegido fuera de $p$ conserva al menos $h_q=d_s^q$ puntos fuera del reservado.
En efecto, mide al menos $h_q+1$ y pierde a lo sumo una intersección.
La unión de estos $d$ conjuntos exteriores tiene tamaño al menos $\sum h_q-\binom d2$.
Cada parte del lápiz de $p$ encuentra allí hasta $d≤u$ puntos.
En consecuencia
$$k-s≥\sum_j\min(g_{pj},u)≥u+\sum_{q\text{ elegido}}h_q-\binom d2.$$
Los $r-1-d$ lápices omitidos aportan como máximo $u$ cada uno.
El exceso posible sobre $k-s$ resulta $\binom d2+(r-1-d)u$.
Si $d=r-1$, esa expresión es $\binom{r-1}2$.
En caso contrario $d=u$ y la diferencia hasta $\binom{r-1}2$ es $\binom{r-1-d}2$.
Para $r=1$ también vale la afirmación, tomando ese término como cero.
Por tanto el exceso nunca supera $\binom{t-1}2$.

La [compresión por etiquetas máximas](../local/UMBRAL_EN_LA_RECTA.md) usa hasta $\lfloor3k/2\rfloor-1$ plazas en cualquier piso.
Por ello basta
$$c≥\binom{t-1}2+\lfloor3k/2\rfloor-1.$$
El mismo informe prueba otra cota sin dependencia en $t$.
Para $k≥3$ basta $c≥1+\binom{k-1}2$.
Ejemplos racionales prueban su optimalidad para este tablero concreto.
Las dos condiciones se pueden aplicar independientemente.

El [control por lápiz](costo_por_lapiz.py) verificó las desigualdades en 348 geometrías.
Incluyó 18 ejemplos racionales en ambos lados del umbral. [Registro](costo_por_lapiz.log)
