# Tres puntos dobles y las reservas de la primera ronda

**Teorema.** Sean tres clases dobles y todas las demás unitarias.
Sea $V$ la cantidad de unitarias.
Sea $J+2$ la segunda mayor masa de recta, contando empates.
Alcanza $V≥125$ o $J≥13$ para obtener un ideal puro del dual.
También se admite multiplicar todos los pesos por un mismo entero positivo.

## Familias de rectas y presupuesto

Usamos las [cotas de partida y su doble enumeración](TRES_DOBLES_REDUCCION.md).
Sólo quedan $1≤J≤16$ y $V≤239$.
Para cada registro $(J,k,K,e,H)$ se elige una recta principal $A$ de masa $K$.
La masa exterior es $k$. Hay $e$ rectas sin dobles.
La mayor de ellas contiene $H$ unitarios, cuando existe.
Los registros sin tales rectas pasan este filtro sin cambios.
Los demás tienen $H≥2$.
Quitamos $A$ antes de contar las rectas secundarias.

Llamemos $a$ al número de dobles en $A$ y $l=K-2a$.
Cada lápiz por un doble particiona los unitarios.
Fuera de $A$ sus grupos no vacíos tienen tamaños $1≤g≤J$.
En cada lápiz incidente quitamos el grupo correspondiente a $A$, si contiene unitarios.
Allí quedan $V-l$ unidades, repartidas entre al menos $H-\mathbf1_{l>0}$ grupos.
En los restantes hay $V$ unidades y al menos $H$ grupos.
En efecto, cada grupo contiene hasta un punto de la recta sin dobles elegida.
Si $a=0$ exigimos $H=K$. En otro caso exigimos $H≤J+2$.
Reutilizamos las cotas geométricas por uniones a $A$ del manuscrito citado.

Sea $I$ la suma de incidencias en todas las rectas sin dobles.
La prueba anterior da $I(I-V)≤Ve(e-1)$.
Tomamos $I_{\max}$ como el mayor entero permitido, limitado por $H+(e-1)c$.
Aquí $c=\min(H,J+2)$. Exigimos $I_{\max}≥H+2(e-1)$.
Las demás longitudes sin dobles están entre dos y $c$.
Para maximizar una suma convexa creciente, las llenamos sucesivamente hasta $c$.
El traslado de una unidad hacia una longitud mayor nunca reduce esa suma.
Aplicamos esto a $\binom g2$ y $(g-j-1)^+$.
La mayor longitud $H$ se incluye entre las secundarias únicamente si $a>0$.
Denotemos por $P_0$ la cota resultante para sus parejas secundarias sin dobles.
Escribamos $P=(\binom V2-\binom l2-P_0)^+$.
Entonces los grupos restantes de los lápices cubren al menos $P$ parejas, contando repeticiones.
Su masa total es $U=3V-al$. Por tanto $2P≤U(J-1)$.

## Necesidades, diferencias y prefijos

Sea $R_j=\sum_{L\ne A}(w(L)-j-1)^+$.
Escribamos $D_j=R_j-R_{j+1}$, con $R_{J+1}=0$.
Reemplazamos momentáneamente cada secundaria con $b≥1$ dobles por $b$ líneas de masa $g+2$.
Aquí $g$ cuenta sus unitarios, incluyendo el caso $g=0$.
El aumento desde $g+2$ hasta $g+2b$ cuesta como máximo $2(b-1)$ en $R_j$.
En $D_j$ cuesta a lo sumo una unidad si $b≥2$.
La suma de diferencias hasta $j$ para una recta vale $\min(j,w(L)-2)$.
Su aumento también vale hasta $2(b-1)$.
Las copias sobrantes sólo aumentan esas tres cotas superiores.
Por las tres parejas de dobles, $\sum_{L\ne A}(b_L-1)^+≤\delta=3-(a-1)^+$.
Esto justifica agregar $2\delta,\delta,2\delta$ a las tres cotas, respectivamente.

Maximizamos los términos $(g-j+1)^+$ concentrando los grupos de cada lápiz.
Con masa $n$, mínimo $r$ de grupos y techo $J$, usamos $\max(r,\lceil n/J\rceil)$ grupos.
Unir grupos o trasladar masa hacia un grupo mayor favorece este máximo.
Concretamente, ordenamos longitudes, dejamos una unidad por grupo y llenamos hasta $J$.
La lista así obtenida domina todos los prefijos decrecientes, agregando ceros cuando corresponda.
Esto también prueba el máximo por concentración cuando unir grupos completos excedería $J$.
Para contar grupos de tamaño al menos $j$ sirven $\lfloor n/j\rfloor$ y, cuando $j>1$,
$\lfloor(n-r)/(j-1)\rfloor$.

Obtenemos dos mejoras usando $P$. Para $0≤g≤J$ y $1≤j≤J$ vale
$$
 jJ\mathbf1_{g≥j}\;≤\;J\min(j,g)\;≤\;g(j+J-1)-g(g-1).
$$
Para $g≥j$, la segunda desigualdad equivale a $(g-j)(J-g)≥0$.
Para $g≤j$ su diferencia es $g(j-g)≥0$.
Así $(U(j+J-1)-2P)/(jJ)$ acota el número de grupos con tamaño suficiente.
Asimismo $(U(j+J-1)-2P)/J$ acota la suma de sus prefijos $\min(j,g)$.

En las $e-1$ rectas restantes, sea $u=I_{\max}-H-2(e-1)$.
Aportan hasta $\min(e-1,\lfloor u/j\rfloor)$ a $D_j$ si $c≥j+2$.
Para el prefijo aportan hasta $\min(u,(e-1)\min(j,c-2))$.
Agregamos la contribución de $H$ cuando corresponde.
Combinamos las cotas para $D_j$ con las dos del [primer barrido](TRES_DOBLES_REDUCCION.md).
Sea $q_*$ el último nivel cuya cota superior para $R_j$ alcanza $k$.
El prefijo regular inicial tiene longitud $q≤q_*$, porque inicialmente se ofrecen filas completas.
Si ningún nivel alcanza $k$, las necesidades positivas estrictamente decrecientes salen en la primera ronda.
La [prueba de vida y presupuesto](REGIMENES_PARA_CLASES_DOBLES.md) justifica esas salidas.

## Rondas y enumeración

Denotemos por $T$ la cantidad de rondas contadas antes del primer fallo hipotético.
El descuento por reservas iniciales resta $\binom{J-q}2$ al costo usual.
Las reservas de esa ronda son exactas y no se cargan desplazamientos entre ellas.
El [argumento de amortización](../geometry/UN_PESO_Y_MUCHOS_PUNTOS.md) sólo requiere esa propiedad.
El presupuesto firmado es $e$ para dobles colineales y $e-1$ en otro caso.
Por integridad, cualquier fallo requiere
$$ T≥T_* =\max(0,e-\tbinom J2+\tbinom{J-q_*}2).$$
Conservamos el [límite por alturas individuales](../local/DOS_CLASES_DOBLES.md).
Sea $X_j$ la cantidad de rondas contadas con prefijo regular de longitud hasta $j$.
En orden cronológico, las longitudes nunca crecen.
Al terminar la primera ronda de ese tramo, quedan hasta $\sum_{s≤j}D_s$ unidades en nivel uno.
Las diferencias sólo disminuyen mientras ambos niveles siguen activos.
El pago del nivel que sale tampoco excede al superior.
Con $t$ rondas contadas por pagar quedan al menos $2t$ filas.
La primera oferta regular paga al menos $2t-1$, por unicidad de longitudes inferiores a $k$.
Sumar los impares siguientes da $(X_j-1)^+{}^2≤\sum_{s≤j}D_s$.
Además $(j+2)T≤k+\sum_{s≤j}X_s$ contando las filas consumidas por prefijos cortos.
Estas cuentas producen el [primer filtro](prefijo_y_pares.cpp).

A continuación imponemos conjuntamente los límites de todos los prefijos menores.
La [demostración de las desigualdades anidadas](../geometry/REVISION_RONDAS_ANIDADAS.md) incluye cada costo y cada transición.
El [segundo barrido](rondas_anidadas.cpp) prueba $x=0,\ldots,T_{\max}$ para cada $X_j$.
Descarta un registro únicamente si todas sus alternativas contradicen alguna desigualdad necesaria.
Los máximos de $V$ retenidos, para $J=2,\ldots,12$, fueron
$$11,18,28,37,46,56,69,80,92,109,124.$$
Ninguno subsistió para $J=1$ ni $13≤J≤16$.
Junto con la reducción inicial, esto prueba el teorema. □

El [control independiente de pares](../hall/rev_prefijos_tres_dobles.py) reconstruyó las particiones.
El [control independiente de rondas](../geometry/rev_rondas_anidadas.py) cotejó 109.860 alternativas del segundo filtro.
Los [ensayos por incidencias reales](../hall/rev_rondas_contadas.py) analizaron 700 espacios.
[Prefijos](prefijo_y_pares.log) · [Anidamiento](rondas_anidadas.log) · [Auditoría](../geometry/rev_rondas_anidadas.log)

Los valores retenidos son cotas de búsqueda. No certifican realizabilidad.
