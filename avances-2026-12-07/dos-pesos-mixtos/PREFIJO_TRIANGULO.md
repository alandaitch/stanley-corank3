# El comienzo de la pila para tres centros independientes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. El problema del primer piso

Usamos la notación de [TRIANGULO_COMPARABLE, §2](TRIANGULO_COMPARABLE.md). Hay $n$ ordinarios de peso uno. Tres centros independientes $p,q,r$ reparten los ordinarios en grupos según las rectas por cada centro. Las restantes son las $e$ rectas que evitan los tres centros. Llamamos $K$ al máximo número de ordinarios en una recta cualquiera.

Trabajamos en sucesiones con
$$
 x=\sqrt e\longrightarrow\infty,\qquad K=O(x),\qquad x=o(n).
 \tag{1}
$$
Tenemos libertad para pasar a subsucesiones. Elegimos $r$ de modo que el máximo $H$ del tamaño de sus grupos sea el menor de los tres máximos. Escribimos $R$ para sus grupos y $R_2$ para la cantidad de ellos de tamaño al menos dos. Los grupos sobre $pr,qr$ tienen tamaños $u,v$. Podemos intercambiar $p,q$. Definimos
$$
 \gamma_j=\#\{M\text{ restante}: |M|\ge j+1\}\qquad (j\ge2).
$$
Hay que usar en la pila $\gamma_j$ partes ordinarias de tamaño exacto $j$ por cuenta de las restantes.

**Lema del prefijo.** Se puede pasar a una subsucesión donde, desde cierto índice, existen $T\ge1$ pisos iniciales de masa $n-s$ en el piso $s$, con las siguientes propiedades.

1. Vale $T=H+o(n/K)$. Hay al menos dos partes por piso y los cortes propios respetan la ventana de uno. El primer piso cumple la condición de la escalera pura de $R$, con los extremos prescritos en §2 de TRIANGULO_COMPARABLE.
2. Por cada grupo de $R$ de tamaño $g\ge3$ se hacen las partes $g-1,\ldots,2$ al comienzo, una por piso. Las de $pr$ y $qr$ van primera y última respectivamente mientras viven. Al final del prefijo las dos partes extremas miden uno y toda parte mide a lo sumo dos. Se puede continuar con cualquier composición de la masa siguiente.
3. Aparte de las partes de $R$, se usan $c_j$ partes de tamaño $j\ge2$ y $U$ unidades. Para cierta constante $\eta>0$ se cumplen
$$
 c_j\le (1-\eta)\gamma_j,\qquad U\le R_2+(1-\eta)e .
 \tag{2}
$$
Los tamaños no unitarios usados por cuenta de las restantes son $o(x)$. En cada tamaño donde $c_j>0$ se cumple $\gamma_j/K\to\infty$ uniformemente.

En el conteo de unidades solo entran partes de tamaño uno. El término $R_2$ será parte del margen aportado por las rectas del núcleo. El lema es a mano.

### Dos recuentos de pares

Para $j=o(n/x)$ tenemos
$$
 \gamma_j\ge(1-o(1))n,\qquad n\le(1+o(1))e .
 \tag{3}
$$
En efecto, las rectas de centros cubren $O(Kn)$ pares. Las restantes de tamaño a lo sumo $j$ cubren $O(ej^2)$. Ambos términos son $o(n^2)$. Para cada $\epsilon>0$, las rectas de tamaño mayor que $(1+\epsilon)\sqrt n$ también cubren $o(n^2)$ pares. Si son $f$ con incidencia total $I$, entonces
$$
 I^2\le n(I+f^2),\qquad f^2\le I^2/((1+\epsilon)^2 n)
$$
por intersecciones de pares de rectas y Cauchy. Luego $I=O_\epsilon(n)$ y sus pares son $O_\epsilon(Kn)$. Para cubrir lo que resta se necesitan al menos $(1-o(1))n/(1+\epsilon)^2$ rectas. Esto prueba (3) al dejar $\epsilon$ arbitrario.

Si $G$ es un grupo de un centro y escogemos $H$ ordinarios suyos, hay al menos
$$
 (H-3)(n-|G|)
 \tag{4}
$$
pares entre esos elegidos y puntos fuera de $G$ en rectas restantes. En efecto, desde un punto exterior se pierden a lo sumo tres por los centros. Cada restante que toca a un elegido cuenta $|M|-1$ pares. En particular, para una subfamilia de $f$ restantes, los pares de (4) en ella son a lo sumo $n\sqrt f$, pues $\sum_M (|M|-1)^2\le n^2$.

## 2. Elegir los tamaños de las partes

Si $nH=o(e)$, hacemos solo los grupos de $R$ y completamos con unidades, como en §3 de TRIANGULO_COMPARABLE. Terminamos en el piso $T=\max(1,H-1)$ de unidades. Cuando $H\le2$ sirve cualquier corte inicial. El gasto $U=O(nH)$ es despreciable.

En adelante $e=O(nH)$ y distinguimos $e=o(nH)$ de $e=\Theta(nH)$. Si $H$ queda acotado, el segundo régimen se tratará directamente en §4. Por ahora suponemos $H\to\infty$.

Nos interesan dos posibilidades.

- **Tamaños crecientes.** Hay enteros $a\to\infty$ con
$$
 a=o(\min(H,n/K)),\qquad \frac{a^2\gamma_a}{nH}\to\infty .
 \tag{5}
$$
Cuando $e=o(nH)$ pedimos además $a=o(n/x)$.
- **Tamaños acotados.** Tenemos $e=\Theta(nH)$ y, para ciertas constantes $J\ge2,\rho>0$,
$$
 \gamma_j\ge\rho e\quad (2\le j\le J),\qquad
 \frac34\sum_{j=2}^J j\gamma_j\ge nH-\frac e2 .
 \tag{6}
$$

Mostramos que por subsucesiones sirve una posibilidad, o bien $e\ge 5nH/4$, caso en que basta el comienzo de unidades ya descrito, con $U\le nH$.

Si $H=o(\sqrt n)$, entonces $n/x\gg\sqrt H$ por $e=O(nH)$. Podemos elegir $\sqrt H\ll a\ll\min(H,n/x)$, donde aquí y en lo que sigue $\ll$ significa cociente que tiende a cero. Sirve (3).

Si $e=\Theta(nH)$ y $K$ es de orden $x$, para cada $j$ fijo hay $\gamma_j\ge\rho e$ con una misma $\rho>0$. En efecto, usamos una recta de tamaño $K$, aunque sea restante. Los pares hacia ella en las restantes distintas de ella son al menos $(K-3)(n-K)$. Se pierden a lo sumo $je=o(Kn)$ al omitir las de tamaño a lo sumo $j$. Aplicamos la última cuenta de (4). Como $K^2$ es de orden $e$, resulta la afirmación. Así se puede elegir $J$ fijo para (6).

Queda $H\ge\epsilon\sqrt n$ para alguna $\epsilon>0$ y $K^2=o(nH)$. Esto último también rige siempre que $e=o(nH)$. Tomamos enteros $b$ con
$$
 \sqrt{n/H}\ll b\ll\min(H,n/K),
$$
y también $b\ll n/x$ cuando $e=o(nH)$. Es posible por las cotas de este párrafo. Si $\max_{2\le j\le b} j^2\gamma_j/(nH)$ tiende a infinito por una subsucesión, vale (5) al tomar un máximo. De otro modo podemos suponer
$$
 \gamma_j\le C nH/j^2\qquad(2\le j\le b)
 \tag{7}
$$
con $C$ fijo.

Para los pares de (4), las restantes de tamaño mayor que $b$ aportan a lo sumo $n\sqrt{\gamma_b}=o(nH)$. Entre las de tamaño a lo sumo $b$ y mayor que un entero fijo $J$ se cuentan a lo sumo
$$
 J\gamma_J+\sum_{j=J}^b\gamma_j=O(CnH/J)
$$
pares. Con $J$ suficientemente grande se cubren al menos $0.95 nH$ pares de (4) por restantes de tamaño a lo sumo $J$. Esto excluye $e=o(nH)$.

Hay dos rectas distintas de centros que tienen al menos $H$ ordinarios. En efecto, los tres centros tienen cada uno un grupo de ese tamaño o mayor y no están alineados. Aplicamos la cuenta anterior a dos de esas rectas. Las restantes de tamaño a lo sumo $J$ que se cuentan dos veces son a lo sumo $H^2$ si evitamos elegir el posible punto de intersección. Si se elige ese punto, descartamos los pares que lo usan, a lo sumo $2n$ en las dos cuentas, y luego vale la misma cota. El exceso es $O(JH^2+n)=o(nH)$. Así, sumando una sola vez,
$$
 \sum_{M\text{ restante},\ |M|\le J} (|M|-1)\ge 1.85 nH .
$$
Por cada tamaño $g\ge2$ vale $\sum_{j=2}^{g-1}j\ge2(g-2)$. Por tanto $\sum_{j=2}^J j\gamma_j\ge2(1.85nH-e)$. Para $e\le5nH/4$ esta última expresión multiplicada por $3/4$ supera $nH-e/2$ con margen de orden $nH$. Podemos recortar la cola con $\gamma_j<\rho e$ tomando $\rho>0$ suficientemente pequeño. Esto da (6).

## 3. Si $e$ es de orden $nH$ y $H$ tiende a infinito

Ponemos $T=H-1$. Usamos las cadenas iniciales de $R$ y unidades, con la regla de §3 de TRIANGULO_COMPARABLE. Los pisos primero y último no se tocan. En ambos casos de §2 bastan franjas de $V$ pisos consecutivos con $V=o(H)$ y $V\to\infty$. En (5) pedimos también $a=o(V)$.

Dentro de cada franja tomamos los tramos de unidades entre cadenas que persisten toda ella. Conservamos separadores al desaparecer cadenas. Las unidades de cada tramo se trasladan juntas cero o una posición a la izquierda y solo entran o salen por los extremos. Estas propiedades se siguen de la regla de descenso del mismo §3. El área perdida en la elección es $o(nH)$. Para verlo, si hay $f$ cadenas al empezar una franja, se pierden $O((f+1)V^2)$ unidades en ella. Sobre todas las franjas la suma de los $f$ es a lo sumo $|R|+n/V$ porque una cadena de tamaño inicial $g-1$ vive a lo sumo $g$ pisos. Para evitar el coste inicial $|R|V^2$, descartamos también una franja al comienzo. Por monotonía, cada cadena viva al comienzo de una franja se puede contar en los $V$ pisos anteriores. Así la suma de $f$ baja a $n/V$. El coste total es $O(nV+HV)=o(nH)$, incluidos los pisos descartados y la posible franja incompleta.

Denotemos por $U_0\le nH$ el número inicial de unidades. Basta cubrir con partes no unitarias un área al menos $(U_0-3e/4)^+$, con error $o(e)$. En un intervalo de ancho $j$ de la franja hacemos una parte de tamaño $j$ en los primeros $V-j+1$ pisos y luego una de cada tamaño $j-1,\ldots,2$, dejando el último piso en unidades. La ventana vale por [MT_COMPARABLE, §6](MT_COMPARABLE.md). En esa operación se cubren $(1-o(1))jV$ posiciones. En cada tramo donde ya no quepa el próximo ancho se pierde a lo sumo el ancho máximo por $V$. El coste conjunto es $O(n\max(a,J))=o(nH)$, usando solo el parámetro correspondiente.

En (5) tomamos anchos entre $\lceil a/2\rceil$ y $a$, con a lo sumo $\lfloor \gamma_a/(2V)\rfloor$ intervalos de cada ancho. Hay capacidad de sobra por (5), pues $\gamma_a\gg nH/a^2$ y $a^2=o(n)$ por $a=o(\min(H,n/K))$. Así $\gamma_a\gg H$. El número de intervalos realmente necesarios es $O(nH/(aV)+1)=o(\gamma_a)$, por lo que los descensos adicionales consumen $o(\gamma_a)$ por tamaño. Todos los tamaños usados tienen $\gamma_j\ge\gamma_a\gg K$ porque $a^2=o(Hn/K)$.

En (6) tomamos a lo sumo $\lfloor3\gamma_j/(4V)\rfloor$ intervalos de ancho $j$ para $2\le j\le J$. También hay capacidad suficiente por el margen entre $nH-e/2$ y $U_0-3e/4$. El redondeo cuesta $O_J(V)=o(e)$. Los descensos adicionales consumen $O(nH/V)=o(e)$ por tamaño. En ambos casos se cumple (2) para algún $\eta>0$. Todos los anchos son $o(x)$ por $a=o(H)$ o por ser acotados. No se crea un piso de un solo bloque porque cada franja termina sin fusiones y conserva la ventana hacia atrás.

## 4. Si $e=o(nH)$ o si $H$ queda acotado

Cuando $e=o(nH)$ tenemos (5) con $a=o(n/x)$. Si $H$ queda acotado y $e=O(nH)$, basta elegir $1\ll a\ll n/x$. Entonces $a^2\gamma_a\gg nH$ por (3), aunque ahora no se pide $a=o(H)$. En los dos casos elegimos una potencia de dos $D$ con
$$
 a\ll D\ll n/x .
 \tag{8}
$$
Por (1) y (3), $D=o(x)$, $D^2=o(n)$ y $D=o(n/K)$. Vamos a construir la primera parte del prefijo hasta $s_*=\max(1,H-1)$. Después, en $O(D)$ pasos, reducimos las partes a unidades y parejas. El coste de reducirlas importa incluso si $e$ es apenas de orden $n$.

### 4.1. Los grupos y sus espacios libres

Si $H\le2$, el primer piso puede empezar con todas las unidades y se puede fusionar cualquier subconjunto de partes adyacentes. Podemos tomar un intervalo entero de $n-1$ unidades libres desde el comienzo y pasar a §4.2.

Supongamos $H\ge3$. Usamos el primer piso de §3 de TRIANGULO_COMPARABLE. El grupo central será el penúltimo. Hacemos que uno de los dos últimos grupos mida $H$. Si un tamaño máximo está prescrito en un extremo, podemos elegirlo como último mediante el intercambio de $p,q$. En otro caso se puede poner un grupo máximo en el penúltimo lugar. Esto es posible porque $|R|\ge n/K\to\infty$. Mantenemos el extremo inicial prescrito, si existe. Ordenamos los demás grupos anteriores al penúltimo por tamaños no decrecientes, salvo ese extremo inicial.

Mientras vive alguna cadena, el último descenso se hace en uno de los dos últimos grupos. Todos los grupos anteriores mantienen fija su masa y su posición. En un grupo de longitud $g$ anterior a los dos últimos, se tiene al inicio del grupo la parte $g-s$ mientras es de al menos dos. Queda libre el sufijo de longitud
$$
 s\quad (s\le g-2),\qquad g\quad(s\ge g-1).
$$
En particular, para $g=1,2$ se tiene libre todo el grupo desde el primer piso. Estos sufijos solo crecen. En los dos últimos grupos, de tamaños $g,h$ con $\max(g,h)=H$, se dejan en los extremos las partes
$$
 \max(g-s,1),\qquad\max(h-s,1).
$$
Entre ellas hay $\min(s,\min(g,h)-1)$ posiciones libres. El intervalo libre crece por la izquierda mientras ambas partes bajan. Cuando termina la más corta, conserva su ancho. Si $h\ge g$ queda quieto. Si $g>h$ se traslada entero una posición a la izquierda por paso, pues la parte de la derecha ya mide uno y el extremo global retrocede. Se comprueba con la misma regla de descensos. Al terminar quedan las dos unidades extremas de ese par de grupos. Contamos estas dos unidades por separado cuando aparecen, a un coste conjunto $O(H)$. La regla es válida también con $g=1$ o $h=1$.

### 4.2. Dividir en intervalos fijos

En la zona anterior a los dos últimos grupos fijamos una partición en intervalos de ancho a lo sumo $a$. En cada piso, dentro de cada intervalo, fusionamos en una sola parte cada tramo consecutivo de posiciones libres. En el intervalo creciente de los dos últimos grupos hacemos lo mismo con una partición de su extensión final medida desde su extremo derecho. Conservamos la partición relativa al trasladarse el intervalo. Esto conserva la ventana. En el primer piso solo se eliminan cortes. En los demás, dentro de las zonas de posiciones fijas, cada antiguo corte eliminado sigue eliminado, pues las posiciones libres solo crecen. Si un corte de llegada $l$ perdiera un testigo $l+1$ eliminado y no tuviera el testigo $l$, en el piso anterior $l,l+1$ estarían dentro de la misma parte fusionada o $l$ sería un extremo. En el primer caso $l$ sigue eliminado, en el segundo el extremo anterior sirve. En efecto, $l+1$ interior a un tramo fusionado implica que $l$ pertenece a la clausura del mismo tramo, y ambos candidatos están en el interior de la masa anterior para un corte propio nuevo. La misma razón vale en la zona creciente final mientras se amplía o se queda quieta. En los pasos en que esa zona se traslada una unidad a la izquierda, sus cortes interiores y sus dos extremos se trasladan juntos. Cada uno tiene su testigo anterior una unidad a la derecha. No hay otro corte a su derecha porque la parte final es una sola unidad. A la izquierda se mantiene la zona inicial fija y la parte de tamaño $g-s$ se acorta sin cortes interiores. Las partes extremas prescritas no se tocan. Al llegar al piso $s_*$ todo es libre salvo a lo sumo dos unidades. Como los anchos son $o(n)$, este piso tiene cortes y por la ventana los anteriores también.

Damos los detalles de la elección de intervalos. Hasta el piso $s_*$ queremos las cotas siguientes, donde $c_j^*$ cuenta las partes usadas por cuenta de las restantes y $U^*$ las unidades.
$$
 \begin{aligned}
 c_j^*&\le n/(j+2)+o(n)+O(nH/a^2) \quad (2\le j\le a),\\
 U^*&\le R_2+o(n)+O(nH/a^2).
 \end{aligned}\tag{9}
$$
Los errores son uniformes en $j$. El último sumando es $o(\gamma_a)$ y en particular $o(e)$.

Separamos las apariciones de partes en cuatro tipos. Llamamos día de terminación de un grupo al piso $\max(1,g-1)$.

- Si un intervalo completo está libre y ya no cambia, su ancho puede repetirse hasta $s_*$. Elegiremos $O(n/a^2)$ intervalos de cada ancho. Esto cuesta $O(nH/a^2)$ por tamaño.
- Antes de su día de terminación, cada grupo de tamaño $g\ge3$ aporta una longitud libre creciente, que toma cada valor $j\le g-2$ una vez. Al partir ese grupo en fragmentos por las fronteras de los intervalos, el fragmento que se está llenando toma cada valor positivo a lo sumo una vez por fragmento. Esto da a lo sumo $\#\{g\ge j+2\}+O(n/a)$ veces cada tamaño $j$, pues hay $O(n/a)$ fronteras. Si se ha llenado ya por completo un fragmento interior del grupo, corresponde al primer tipo. Si es el fragmento derecho y llega hasta el límite del grupo puede quedar detenido, caso del cuarto tipo. Un fragmento en crecimiento todavía no alcanza el comienzo de su grupo. Por su derecha solo podría unirse a un grupo ya terminado. Si esto ocurre se cuenta en el tercer tipo.
- En un intervalo que toca varios grupos, entre el primero y el último de sus días de terminación puede haber un tramo libre que contiene grupos ya terminados sin llenar aún el intervalo. La cantidad de esos tramos en cada piso e intervalo es a lo sumo dos, por el orden de los grupos con una posible excepción inicial. La suma de las diferencias de días extremos sobre todos los intervalos es $O(H)$. En efecto, se acota por la variación total de los días en la lista ordenada con la excepción inicial. Cada frontera entre grupos puede ser interior a un solo intervalo. Los extremos temporales se cuentan tomando los pisos desde el primer día incluido hasta el último excluido. Esto da $O(H)$ apariciones en total.
- Un fragmento derecho ya lleno puede esperar inmóvil mientras termina su grupo. Si su tamaño es $j$ y la posición final del grupo es $r_i$, tiene una frontera de la partición en $r_i-j$. Si el grupo mide $g_i$, cargamos a esa coincidencia a lo sumo $g_i$ pisos. Los casos de intervalo completo se pueden ignorar aquí.

La zona de los dos últimos grupos se trata por separado. Sus intervalos completos se eligen con la misma cota del primer tipo. Hay a lo sumo un fragmento en crecimiento por piso y las unidades de los extremos, de coste $O(H)$. Para $H\le2$ basta el primer tipo.

### 4.3. Existencia de la partición

Para controlar simultáneamente el primer y cuarto tipo usamos una elección aleatoria finita. Formamos bloques de longitud
$$
 B_0=\sum_{j=\lceil a/2\rceil}^a j=\Theta(a^2).
$$
En cada bloque completo ponemos una vez cada ancho de esa suma, en un orden fijo sobre un círculo. Giramos cada bloque de manera uniforme e independiente por una cantidad entera. Al abrirlo por el origen, se corta a lo sumo un intervalo. Así en cada bloque hay a lo sumo tres intervalos de cada ancho. Al final, en un bloque incompleto truncamos una copia sin giro. Las fronteras fijas entre bloques y los extremos finales cuestan $O((n/a^2+1)H)$ por tamaño en el cuarto tipo. Toda la partición tiene $O(n/a)$ fronteras y $O(n/a^2)$ intervalos por ancho, pues $a^2=o(n)$.

Para cada $j\le a$ sumamos los pesos $g_i$ de las posiciones $r_i-j$ que son fronteras interiores de los bloques completos. Sea $X_j$ la suma. La probabilidad de que una posición interior fija sea frontera es $O(1/a)$, por el giro. Por tanto $\mathbb E X_j=O(n/a)$. Dentro de un mismo bloque los pesos posibles para ese $j$ suman $O(a^2+H)$ porque los extremos de esos grupos están en un intervalo de longitud $B_0$, y solo el primer grupo puede extenderse hacia la izquierda. Por independencia entre bloques,
$$
 \operatorname{Var}(X_j)=O((a^2+H)n/a).
$$
Se usa que el segundo momento de cada sumando por bloque es a lo sumo su máximo por su media. La suma de esas varianzas sobre $j$ es $o(n^2)$. Hay entonces giros con $\max_j|X_j-\mathbb E X_j|=o(n)$, por la media de la suma de cuadrados. Para el último bloque incompleto, sus fronteras interiores fijas pueden cargarse todas juntas por $O(a^2+H)$ en cada tamaño, con el mismo argumento de extremos agrupados. Esto completa (9), pues para $j=1$ los grupos que empiezan una parte creciente ya son parte de $R_2$.

### 4.4. Alinear los cortes

Sea $M=n-s_*$ la masa actual. Tenemos una composición de partes de tamaño a lo sumo $a$. Elegimos $b$ igual a $a$ o $a+1$, y un entero $0\le l<D/2$, de modo que
$$
 M-b-2l=ND+D-2
$$
para un entero $N$. Se ajusta primero la paridad y después la clase módulo $D$ con $2l$. Tenemos $N\sim n/D$.

Tomamos $N$ cortes de destino
$$
 t_i=iD-1+l,\qquad 1\le i\le N.
$$
Para cada uno hay un corte actual en $[t_i,t_i+a]$, por el ancho máximo y el margen final $M-t_N=D-1+b+l$. En los $b$ pasos siguientes conservamos solo esos testigos y los movemos hacia la izquierda a lo sumo uno por paso hasta los destinos. La masa global disminuye de uno en uno. El último tramo conserva longitud positiva porque su inicio se mueve a lo sumo uno por paso y al final mide $D-1+l$. Los anchos son positivos por $a=o(D)$. La ventana vale por construcción.

En los siguientes $l$ pasos desplazamos una unidad a la izquierda en cada paso todos los cortes de índice impar. En otros $l$ pasos hacemos lo mismo con los de índice par. Cada corte acaba en $iD-1$. Cada ancho interior va de $D$ a $D+l$ o a $D-l$ y después vuelve. Conserva la positividad y toma un valor dado a lo sumo dos veces. El primer y último ancho son positivos también. Tras los $2l$ pasos hay un primer tramo de ancho $D-1$, luego $N-1$ de ancho $D$ y uno final de ancho $D-1$.

En la alineación todos los anchos son menores que $4D$. En los $b$ pasos iniciales se usaron $O(nb/D)=o(n)$ partes. En los $2l$ pasos posteriores cada tamaño se usa $O(n/D+D)=o(n)$ veces, por los tramos interiores y los dos extremos. No se gastan más que $o(n)$ unidades.

### 4.5. Disolver las partes

Usamos $D-2$ pasos adicionales. En cada paso el tramo final pierde una unidad, de modo que los demás tramos mantienen su masa. En el primero acortamos su parte inicial en una unidad por paso dejando la unidad suelta a la derecha. Termina en unidades y aporta $O(D^2)=o(n)$ posiciones en total. El tramo final termina también en una unidad.

En todos los tramos de ancho $D$ repetimos al mismo tiempo la operación siguiente. Una parte de tamaño $2h$, con $h$ potencia de dos, pasa en $h$ pasos por
$$
 (2h-1,1),\quad(2h-2,2),\quad\ldots,\quad(h,h).
$$
El corte nuevo se mueve una unidad a la izquierda en cada paso. El primer testigo es el extremo derecho anterior del tramo. Se continúa en las dos mitades hasta llegar a partes de dos. Son $D/2+D/4+\cdots+2=D-2$ pasos. En la mitad de los tramos de cuatro, con redondeo entero, cambiamos el último paso de $(3,1)$ a $(2,1,1)$ en lugar de $(2,2)$. Conserva la ventana.

El coste en unidades de las divisiones es a lo sumo
$$
 \sum_{h=2,4,8,\ldots}^{D/2}\frac n{2h}+n/4+O(1)
 \le 3n/4+O(1).
$$
La cuenta de parejas es a lo sumo $5n/8+O(1)$. Las divisiones de $h\ge4$ producen una por tramo, en total a lo sumo $n/4$. El nivel $h=2$ produce en promedio una y media por tramo de cuatro. Para cualquier otro tamaño $j\ge3$ se usan a lo sumo $n/2$ partes. En efecto, cada división produce una de cada tamaño entre uno y $2h-1$ y una repetición del $h$. Para $j=3$ basta la suma geométrica de divisiones. Para $j\ge4$ se omite $h=2$ y aun duplicando los términos desde $h=4$ alcanza $n/2$.

El piso terminal tiene extremos unitarios y anchos de a lo sumo dos. Sirve para cualquier composición siguiente porque para todo corte propio hay un testigo propio en el intervalo de uno. Se tiene $T=s_*+O(D)=H+o(n/K)$. Por (9) y (3) el tamaño dos consume a lo sumo $n/4+5n/8+o(n)+o(\gamma_2)$. Los tamaños de tres en adelante consumen a lo sumo $n/5+n/2+o(n)+o(\gamma_j)$, usando $\gamma_a$ en el error de (9) solo para $j\le a$. Las unidades cuestan a lo sumo $R_2+3n/4+o(e)$. Por (3) y (8), $\gamma_j\ge(1-o(1))n\gg K$ para todos los tamaños usados. Sirve (2) con una constante positiva. Esto prueba el lema. $\square$

## 5. Qué fallaba al completar con unidades

Las cadenas de $R$ de por sí dan los cortes del primer piso. Completar con unidades y esperar $H-1$ pisos puede consumir un área de orden $nH$, muy superior a $e$. Tampoco alcanza disolver de golpe todas las partes del último piso. Una parte de tamaño tres elimina dos cortes consecutivos y puede dejar sin testigo al piso siguiente. Las divisiones del §4.5 llegan a un piso de partes de a lo sumo dos.

El argumento presupone (1) y tres centros independientes. No trata el tablero posterior al prefijo.

[Revisión independiente](REVISION_PREFIJO_TRIANGULO.md).
