# Revisión independiente de INTERCALAR_MARCAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md). La demostración permite que crezca el número de marcas bajo las dos cotas de §1. No exige uniformidad de sus pesos. En especial, no encontré una condición adicional sobre las intersecciones de secantes en ordinarios.

## 1. Identidad independiente para el balance

Sea $D$ la masa total y sea $a_x$ el peso de un punto cualquiera, incluidos los ordinarios. Pongo $X_x=t^{-a_x}-1$. Para un pivote $i$ de una recta y el conjunto $U$ de puntos posteriores de esa recta, la diferencia de la fusión frente a las partes individuales, después de multiplicar la serie por $(1-t)^3$, es
$$
 -t^D X_i\sum_{\substack{J\subseteq U\\ |J|\ge2}}\prod_{j\in J}X_j .
$$
En efecto, la masa $M$ después del pivote da el factor del piso $t^{D-M-a_i}[a_i]_t$. El término de la escalera cambia en
$$
 t^M\left(\sum_{j\in U}t^{-a_j}-t^{-\sum_{j\in U}a_j}-(|U|-1)\right)
$$
después de multiplicar por $(1-t)^2$. Al expandir $\prod_{j\in U}(1+X_j)$ se cancelan los grados cero y uno. El signo es negativo y el factor que queda es $t^D X_i$. La fórmula también da cero con $|U|\le1$.

Por tanto la suma sobre una recta $R$ distinta de la base es
$$
 -t^D\sum_{\substack{I\subseteq R\\|I|\ge3}}\prod_{x\in I}X_x.
$$
Cada subconjunto aparece una vez, con pivote su primer elemento. Esto verifica directamente la independencia del orden local. En el recorrido real basta que quede a lo sumo un punto de $R$ en la base. En el virtual solo se requieren las fusiones no triviales. La parte de letras individuales de la serie se preserva por la palabra común de pivotes. La aditividad de las correcciones se aplica en cada piso porque las **letras fusionadas** no se reutilizan dentro de él. Una misma letra pivote sí puede intervenir en muchas correcciones. Los pesos coincidentes tampoco alteran la identidad.

## 2. Qué se paga en cada recta

Para dos marcas $i<j$ con $i\le b$, los únicos puntos adicionales de su recta son $g_{ij}$ ordinarios. Se fusiona la marca $j$ con esos ordinarios en el piso de $i$, y luego con cantidades $g_{ij}-1,\ldots,0$ en su tramo. El caso $g_{ij}=0$ no necesita corrección. Un grupo propio no seleccionado de $i$ se paga por el orden marca primero. Un grupo seleccionado se paga por el orden marca última. La primera elección da el grupo puro inicial de tamaño $g$ y los tamaños $g-1,\ldots,2$. La segunda da incrementos $g-1,\ldots,1$ sobre una marca todavía presente. La posición de los ceros no afecta a las fusiones. Las marcas interiores de la base nunca se borran y para ellas se usa el segundo orden. Las rectas sin marcas piden exactamente una parte de cada tamaño $2,\ldots,g-1$. La propia base no pide ningún cambio.

En el piso de una marca $i$, la suma de ordinarios consumidos por las demás marcas y sus grupos propios no seleccionados es
$$
 \sum_{j>i}g_{ij}
 +\left(n-\sum_{j<i}g_{ji}-\sum_{j>i}g_{ij}\right)
 -\left(T_i-\sum_{j<i}g_{ji}\right)=n-T_i .
$$
Las demás marcas consumen una letra propia cada una. Después de esa fila se abren los grupos por separado, de modo que sus primeras demandas tampoco compiten por una misma unidad.

Para la marca exterior $j$ los $j-1$ tramos previos tienen $T_j-\sum_{i<j}g_{ij}$ plazas después de las listas iniciales. Es justo la suma de tamaños de sus grupos seleccionados. Hay al menos $(j-1)(30K-1)$ ceros, más que $7K$ por tramo para reservas y $K$ por tramo para redondeos al empaquetar las listas positivas. En particular, los primeros $K$ pisos y los últimos $6K$ de un tramo nunca exigen superponer una lista positiva seleccionada con la apertura o el traslado. Las cotas sobre $D_i$ admiten las reservas aun restando los $g_{ij}$ primeros lugares. Las hipótesis hacen $T=O(rK^2)=o(n/K)$, de modo que hay grupos suficientes tanto para la selección como para los ceros de las marcas de la base. Si $b=0$ no se requiere selección ni prefijo.

## 3. Ventanas y cambios de espesor

La comparación de cortes usa el espesor **del piso nuevo**. La masa disponible para los rectángulos en el piso anterior supera a la nueva justo en ese espesor. Por eso la ventana es $[l,l+c]$ incluso al entrar en una marca de peso menor que $w$. La esquina de lados $l,M-l$ al final del espesor alcanza grado $D-3$.

- Al abrir el piso de la marca, cada grupo no final pierde una unidad y la deja a su derecha. Así conserva su extremo y el corte interno nuevo se apoya en él. Solo el último grupo pierde una unidad de masa total. También puede desaparecer si era unitario.
- En la reducción simultánea posterior se pierde masa en la última parte afectada. Los cortes a su derecha retroceden $w$ y los anteriores se conservan o se crean $w$ antes de un extremo anterior. Dejar la unidad residual de una pareja es compatible con esto. Sin bajas queda una unidad final disponible.
- Los comienzos $p_{ij}$ tienen separaciones de al menos $3K$. Tras la apertura y la reducción pierden a lo sumo $K$ cada uno, luego conservan separaciones de al menos $2K$. Cada incremento intermedio puede crecer dentro de su espacio fusionando unidades. Cuando baja en uno, el corte reaparece $w$ antes de su testigo. El extremo global sigue teniendo $n-o(n)$ unidades disponibles porque $T+rK=o(n)$.
- Para pasar al pivote siguiente las diferencias con los destinos son de cero a $5K$. Para la cola son de cero a $2K$. El máximo de las dos sucesiones ordenadas conserva el orden y desplaza cada marca cero o $w$ por paso. Una parte anterior de masa $a>w$ y origen $x$ solo prohíbe cortes en $(x,x+a-w)$. La nueva parte trasladada conserva cubierto ese intervalo. Si $a\le w$ no hay prohibición. Se admiten marcas contiguas.
- Al final del traslado, quitar la primera marca deja la fila siguiente con todas las fusiones abiertas. Cada corte pedido tiene un testigo exactamente un peso de esa marca más adelante. Al entrar en la cola basta abrir la comparación con la disposición individual del prefijo y luego fusionar. La pérdida de una unidad en el borde global no exige ningún corte interior nuevo.

En todos estos pasos un testigo de un corte propio permanece propio por la diferencia de masas. Las fórmulas controlan posiciones en múltiplos de $w$ solo para las unidades ordinarias. La suma de los pesos propios anteriores da la posición efectiva, sin hipótesis de divisibilidad.

## 4. Cola y área disponible

El tramo de $B=4mK$ unidades tiene espacio para los incrementos máximos por los destinos de §4. Los ceros restantes de cada marca superan $B$ desde cierto índice porque $T=o(n/K)$ y $B=o(n/K)$. Por tanto los últimos $B$ pasos ya pueden consumir unidades sin tocar partes aumentadas. La región restante de largo $N-s$, con $N=n-d-T-B$, tiene área $\binom N2$. Las rectas sin marcas consumen a lo sumo $\binom n2-e$ en partes no unitarias. La diferencia deja al menos $e-O(nrK^2)$, que domina $nK^2$ por hipótesis.

Al abrir un intervalo de ancho $j$, cada intervalo previo de ancho al menos $j$ ya gastó una parte de cada tamaño menor y al menos una de $j$. Como las cantidades $c_j$ no crecen con $j$, alcanza para el descenso completo. En un supuesto fallo al abrir, quedarían menos de $2K$ de ancho. Los triángulos que corta el borde y los descensos cuestan en conjunto $O(NK)$ de área. El final no utilizado de a lo sumo un intervalo por ancho cuesta $O(NK^2)$. Estas pérdidas no alcanzan el margen. Si $K=2$ no hay partes ordinarias que empaquetar.

Un intervalo empieza haciendo solo fusiones y después suelta por la derecha. Incluso cuando la última pareja se abre en el mismo paso en que llega el borde, el corte interno que reaparece, si es propio, se apoya en el extremo anterior de la pareja. Las supresiones finales de unidades mantienen cada corte o lo desplazan $w$ a la izquierda. Las marcas de la base siguen separadas y la pieza final de rango dos es vacía.

Finalmente, la estimación de pares del corolario da $e=\Omega(n^2/K^2)$ si $rK^4=o(n)$. De ahí $nrK^2/e=O(rK^4/n)\to0$ y también $rK^3=o(n)$. El resultado sigue sometido a la hipótesis de a lo sumo una recta con tres o más marcas.
