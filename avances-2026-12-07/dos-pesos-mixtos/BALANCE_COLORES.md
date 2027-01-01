# Sumas parciales de permutaciones dentro de cada color

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general de la conjetura.

## 1. Lema

Sean $s\ge1$ colores y una palabra finita de estos colores. Para cada color $i$ se da un multiconjunto de números reales en $[-\delta,\delta]$, tantos como las apariciones del color. Se pueden asignar biyectivamente a sus apariciones de manera que, para todo prefijo de la palabra, la suma asignada difiera de la suma de las medias correspondientes a sus letras en valor absoluto a lo sumo
$$
 \delta\big((4+2\sqrt2)\sqrt{s}+2\big).                         \tag{1}
$$
Por tanto, si cada color suma cero, la misma cota vale para el valor absoluto de todas las sumas parciales. Para $s=10^8$ el factor de $\delta$ es menor que $69\,000$, en particular menor que $s/1000$. Los colores vacíos se pueden ignorar.

## 2. Redondeo en dos órdenes

Consideremos una lista de números $p_j\in[0,1]$ de suma entera $T$, con dos órdenes totales de sus posiciones. Se pueden elegir $X_j\in\{0,1\}$ con
$$
 \left|\sum_{j\in I}(X_j-p_j)\right|<1
$$
para todo prefijo $I$ de cualquiera de los dos órdenes. Es el redondeo en dos órdenes. Incluimos la prueba.

Para una lista no vacía construimos un árbol para cada orden. Sus hojas son las posiciones. Cada prefijo no vacío forma un nodo. El nodo de tamaño $k\ge2$ tiene como hijos el prefijo anterior y la hoja de la posición $k$ en ese orden. El de tamaño uno ya es hoja. Orientamos el primer árbol desde la raíz hacia las hojas y el segundo en sentido contrario. Unimos las hojas correspondientes mediante arcos del primero al segundo con capacidades entre cero y uno. Cerramos el circuito con un arco de la segunda raíz a la primera de flujo obligado $T$. A cada arco de árbol que separa un conjunto $I$ de hojas le ponemos como cotas el piso y el techo de $\sum_{j\in I}p_j$.

Hay una circulación real, dando a los arcos de unión los valores $p_j$ y a los de los árboles las sumas correspondientes. Para obtener una entera, si quedan arcos de flujo no entero, cada vértice incidente a ellos tiene al menos dos de esos arcos por conservación. En su grafo subyacente hay un ciclo, admitiendo dos arcos paralelos. Se recorre el ciclo, sumando un mismo valor a los arcos a favor y restándolo a los demás, hasta que alguno alcance el entero vecino. No se cruzan las cotas enteras ni se altera la conservación. Tras un número finito de pasos todos los flujos son enteros. Los valores en los arcos de unión dan lo pedido. La lista vacía es inmediata.

## 3. Una partición simultánea

Supongamos que las posiciones de la palabra se han dividido en a lo sumo $N$ grupos, con $N\ge1$. En cada grupo no vacío $i$ hay $n_i$ posiciones, de las que queremos marcar exactamente $r_i$, y se da un peso $d_i\in[0,w]$. Escribimos $p_i=r_i/n_i$. Se pueden elegir las marcas de modo que, para todo prefijo, si $E_i$ es la cantidad de marcas presentes del grupo $i$ menos $p_i$ veces la cantidad de posiciones presentes de ese grupo, se tenga
$$
 \left|\sum_i d_i E_i\right|\le w(\sqrt N+1/2).                 \tag{2}
$$

Para $w=0$ basta cualquier elección. Para $w>0$ dividimos $[0,w]$ en $L=\lceil\sqrt N\rceil$ intervalos de igual ancho, asignando un extremo común a uno solo. Reunimos en cada intervalo los grupos cuyo peso pertenece a él. En el conjunto de sus posiciones aplicamos §2 con valores $p_i$. El primer orden es el inducido por la palabra. El segundo concatena los grupos, respetando dentro de cada uno el orden de la palabra. La suma de los valores es entera, incluso al terminar cada grupo del segundo orden, así que la cantidad real de marcas en cada grupo es $r_i$.

Dado cualquier prefijo de la palabra, su restricción a cada intervalo de pesos es un prefijo en el primer orden. Por tanto $|\sum_{i\text{ del intervalo}}E_i|<1$. Su restricción a cada grupo es también un prefijo de ese grupo en el segundo orden. Como al comienzo del grupo el error acumulado era exactamente cero, $|E_i|<1$.

Reemplazar cada $d_i$ por el punto medio de su intervalo cuesta a lo sumo $Nw/(2L)$ en la suma buscada. Con los puntos medios, el valor absoluto es a lo sumo la suma de los $L$ puntos medios, que vale $wL/2$. Se obtiene (2) porque $L+N/L\le2\sqrt N+1$.

## 4. Refinamiento de valores

Empezamos con todas las posiciones de cada color reunidas en un grupo propio, con su multiconjunto prescrito. A cada posición le damos provisionalmente la media de su grupo. Si $\delta=0$ terminamos. De lo contrario dividimos el intervalo de los valores $[-\delta,\delta]$ sucesivamente por mitades, con una convención fija en las fronteras.

En el nivel $k\ge0$ cada grupo consiste en posiciones del mismo color con un multiconjunto ya prescrito en un intervalo de ancho $w_k=2\delta\,2^{-k}$. Hay a lo sumo $N_k=s2^k$ grupos no vacíos. Al dividir cada multiconjunto según las mitades de su intervalo, llamamos $r_i$ al tamaño de la mitad superior y $d_i$ a la diferencia de su media menos la de la mitad inferior. Si una mitad está vacía tomamos $d_i=0$. En todos los casos $0\le d_i\le w_k$.

Marcamos las posiciones como en §3 y asignamos las marcadas al grupo superior y las demás al inferior. Cada hijo recibe exactamente las posiciones que necesita. Al cambiar la media provisional de cada posición por la de su nuevo grupo, su incremento es
$$
 d_i(X-p_i)
$$
donde $X$ indica si quedó marcada. En consecuencia el cambio en la suma de cualquier prefijo está acotado por (2) en valor absoluto.

El procedimiento termina al quedar en cada grupo solo valores iguales, lo que ocurre en un número finito de pasos porque hay finitos valores distintos y $w_k$ tiende a cero. Entonces las medias son una asignación exacta de los multiconjuntos. Sumando los errores de todos los niveles se obtiene a lo sumo
$$
 \sum_{k\ge0}2\delta\,2^{-k}\big(\sqrt{s2^k}+1/2\big)
 = \delta\left(\frac{2\sqrt s}{1-1/\sqrt2}+2\right).
$$
Esto prueba (1). $\square$

[Revisión independiente](REVISION_BALANCE_COLORES.md).
