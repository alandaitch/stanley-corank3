# Un centro arbitrario con tercer rayo acotado y muchos puntos

**Teorema.** Fijemos $g$. Existe una función computable $W_0(g)$ con la propiedad siguiente.
Un centro $p$ tiene peso arbitrario. Los $W$ puntos exteriores tienen un peso común arbitrario.
Hasta dos rayos por $p$ contienen más de $g$ puntos exteriores.
Para $W\ge W_0(g)$, el dual cumple la conjetura de Stanley.
Para $g$ fijo, decidirla en toda la familia se reduce a finitas simplificaciones.

No exigimos una cota sobre el mayor rayo, las rectas exteriores ni sus cantidades.
La cota computable obtenida es grande. El argumento no resuelve su resto finito.

## Rectángulos para cualquier longitud fija

Sea $\ell\ge3$. Un sitio marcado tiene distancia cero.
En una franja rectangular de altura $h$ y anchura $w$ marcamos techo y borde derecho.
La distancia de cada sitio es el mínimo de sus distancias a ambos bordes.
No hay atajos por franjas vecinas: un camino que salga ya habrá tocado alguno.
Los sitios con distancia al menos $v\ge1$ son $(h-v)(w-v)^+$ cuando $v<h$.

**Lema 1.** Existe un rectángulo finito donde las distancias positivas reproducen $N$ rectas de longitud $\ell$.
Su área es como máximo $N(\binom\ell2-1/2)$.

**Demostración.** Elijamos $h=2\ell^2+2$ y, para $1\le v\le\ell-2$, definamos
$$ F_v=\binom{\ell-v}{2}/(h-v).$$
Pongamos $F_v=0$ para niveles superiores.
Las segundas diferencias $F_v-2F_{v+1}+F_{v+2}$ son no negativas.
En efecto, con $a=h-\ell$, hasta $v=\ell$ se cumple
$$2F_v=(h-v)-(2a+1)+a(a+1)/(h-v).$$
La función recíproca del último término es convexa en ese intervalo.

Tomemos un múltiplo común $N$ de los denominadores.
Para $1\le v\le\ell-2$ colocamos $N(F_v-2F_{v+1}+F_{v+2})$ franjas de ancho $v+1$.
La suma telescópica de $(w-v)^+$ sobre sus anchuras vale $NF_v$.
Por ello hay exactamente $N\binom{\ell-v}{2}$ sitios de distancia al menos $v$.
Es precisamente la cola positiva correspondiente a esas $N$ rectas.

La anchura total vale $N(2F_1-F_2)$, incluyendo $F_2=0$ cuando corresponda.
Por recta, el área ahorrada respecto de $\binom\ell2$ es
$$ \binom\ell2-h(2F_1-F_2)=\frac{(h-\ell)(h-\ell+1)}{(h-1)(h-2)}\ge\tfrac12 .$$
También se obtiene la última cota usando $h-1>2\ell^2$ en los dos cocientes.
Esto prueba el lema. $\square$

## Empaquetado para las rectas largas

Como antes, $D_m$ es el triángulo entero $x,y\ge0$, $x+y\le m$.

**Lema 2.** Para cada entero $d\ge1$ existe $C_d$ computable.
Los triángulos $D_{h_i+d}$, con $h_i\ge1$ y $T=\sum h_i$, caben disjuntos en $D_{T+C_d}$.

**Demostración.** Sea $u=2d+1$ y $b=\binom{u+2}{2}$.
Para cada $1\le j\le d$, agrupemos de a $b$ las entradas de valor $j$.
Podemos sustituirlas por una entrada de valor $bj$.
En efecto, usamos una rejilla triangular con paso $j+d+1$ y $u+1$ filas.
Su mayor grado es $u(j+d+1)+j+d\le bj+d$.
La desigualdad usa $b-u-1=u(u+1)/2\ge u(d+1)$.

Quedan hasta $d(b-1)$ entradas pequeñas.
Si existen, las ponemos seguidas sobre el eje horizontal.
El grado máximo es hasta su suma $S$ más $(d+1)d(b-1)$.
Reemplacemos toda esa familia por una entrada de valor $S+(d+1)d(b-1)+d+1$.
Todas las entradas actuales son al menos $d+1$.

Cada terna $a,b',c\ge d+1$ se reemplaza por su suma.
Los tres triángulos caben en los vértices de $D_{a+b'+c+d}$.
En efecto, la suma de dos grados cualesquiera es estrictamente menor que ese total.
Aplicamos la [regla de los tres vértices](TERCER_RAYO_CUATRO.md).
Al quedar dos o menos entradas, se colocan consecutivamente sobre un eje.
Sirve por tanto
$$C_d=(d+1)d(b-1)+3d+3.$$
Deshacer cada sustitución proporciona todas las posiciones. $\square$

## Área restante y mosaicos

Ordenamos los rayos por tamaño decreciente, dejando uno máximo para el final.
Usamos $r,B$ para los dos mayores tamaños y $H$ para la mayor exterior.
La [pared de triángulos](../raiz/TRIANGULOS_CENTRO.md) puede aplicarse primero.
Si falla, los rayos de tres satisfacen el [criterio lateral](TERCER_RAYO_TRES.md).
Un fallo intermedio de tamaño cuatro ya tiene [una solución alternativa](TERCER_RAYO_CUATRO.md).
El primer rayo y el último siempre funcionan en la prueba lateral.
Si todos los intermedios cumplen sus desigualdades, ya obtuvimos la pared deseada.

Supongamos entonces que falla un rayo intermedio de tamaño $5\le t\le g$.
Sean $n\ge3$ los rayos con al menos $t$ puntos.
Pongamos $Q=\max(r,H)$ y $A_t=\sum_j(g_j-t+1)^+$, usando $g_j$ para los tamaños.
Antes del rayo fallido no aparecen él ni el máximo postergado.
Su comienzo vale hasta $1+(t-1)n+A_t-r-t$.
La demanda lateral $R_{t-2}$ es estrictamente menor que ese comienzo.

Llamaremos largas a las exteriores con $\ell\ge t$.
En el caso $Q=H$ apartamos una exterior máxima.
La suma $T=\sum(\ell-t+1)^+$ recorre sólo las exteriores restantes.
Como $R_{t-2}=T+A_t$, resulta
$$ T\le (t-1)n-r-t.\tag{1}$$
En el caso $Q=r>H$, $T$ incluye todas las exteriores.
Como $R_{t-2}=T+A_t-(r-t+1)$, resulta
$$ T\le(t-1)n-2t+1.\tag{2}$$

Escribamos $C=C_{t-3}$ y $N_t=10C+2t+12$.
La escalera de contracción contiene $D_{W-r-1}$, pues ningún salto supera $r$.

Cuando $Q=r$, sea $V=W-r$.
Puesto que $V\ge B+t(n-2)$, se tiene $V-1-T\ge B+n-2$.
Si $V-1\ge T+C$, el lema 2 coloca los triángulos de todas las largas.
Si esta desigualdad falla, (2) acota $n<N_t$ y $V\le(t-1)N_t+C+1$.

Cuando $Q=H$, sea $U=W-H$.
Ponemos $D_{H-2}$ en el origen, dejando libre $D_{U-r}$ trasladado por $(H-1,0)$.
Si $U-r\ge T+C$, las restantes largas nuevamente caben por el lema 2.
Supongamos lo contrario.
Definamos
$$Z=U-r-B-(t-1)n+2t\ge0.$$
En efecto, $U$ cuenta al menos todos los puntos salvo uno de cada rayo.
Los rayos grandes aportan $r-1$, $B-1$ y al menos $(t-1)(n-2)$ puntos.
Además cada rayo que evita la máxima aporta uno más.
Por (1), $U-r-T\ge Z+r+B-t\ge Z$ y por tanto $Z<C$.

Los puntos fuera de la máxima pertenecen, conjuntamente, a lo sumo a $n+Z$ rayos.
En efecto, hay $n$ grandes.
Cada rayo pequeño con puntos exteriores a la máxima aporta al menos uno a $Z$.
Una recta secundaria toma hasta un punto sobre la máxima.
Por consiguiente, cada entrada $h_i=\ell_i-t+1$ de las largas restantes satisface $h_i\le n+C+1$.
Además $T\ge(t-1)n+B-2t-C\ge3n-t-C$.

Si $n\ge N_t$, repartamos las entradas en tres grupos.
Llenamos los dos primeros hasta superar o alcanzar $2C+1$.
Cada grupo así formado consume hasta $2C+1+n+C+1$.
Quedan al menos $2C+1$ unidades para el tercero por la cota sobre $T$.
Por el lema 2 cada grupo cabe en grado $T_i+C$.
Esos tres triángulos caben en los vértices de $D_T$, pues $T_i\ge2C+1$.
Además $T\le U-r$, así termina el empaquetado.
Si $n<N_t$ y el empaquetado anterior falla, (1) acota $U\le(t-1)N_t+C$.

En ambas posiciones, un fallo de empaquetado deja acotado $U$ o $V$ por
$$P_t=(t-1)N_t+C+t+1.\tag{3}$$

Si obtuvimos el empaquetado, sea $F$ la escalera tras quitar esos triángulos.
Escribamos $S=|F|$.
Su área es exactamente $\sum_{2\le\ell<t}\binom\ell2 e_\ell$, contando las exteriores cortas.
La frontera de la escalera tiene hasta $4W$ aristas en la cuadrícula.
Un triángulo de longitud $\ell$ agrega hasta $4(\ell-1)$ aristas.
Las largas secundarias suman longitudes hasta $tT$.
Incluyendo en su caso la principal, resulta
$$ |\partial F|\le4(2+t^2)W.$$

Elijamos $M\ge t$ múltiplo de las dimensiones de todos los rectángulos del lema 1.
Se consideran las longitudes $3\le\ell<t$.
Para cada $\ell$, un cuadrado $M\times M$ teselado con sus rectángulos paga $b_\ell$ rectas.
Su área por recta es hasta $\binom\ell2-1/2$.
Particionemos el plano entero mediante cuadrados disjuntos de lado $M$.
Cada cuadrado que toca $F$ y su complemento contiene alguna arista de frontera.
Por ello los cuadrados íntegros cubren al menos $S-M^2|\partial F|$ sitios.

Reservemos $\lfloor e_\ell/b_\ell\rfloor$ cuadrados para las tandas completas de cada longitud.
Cada recta sobrante recibe otro cuadrado.
En él marcamos todo salvo el interior de su triángulo $D_{\ell-2}$.
El gasto total en cuadrados es hasta
$$ (1-\eta)S+K_t,qquad \eta=1/(2\binom{t-1}{2}),\qquad K_t=M^2\sum_\ell b_\ell.$$
Las ordinarias no requieren ningún hueco.
Por tanto alcanza la condición $S\ge D_tW$, usando el entero
$$ D_t=\left\lceil\frac{4(2+t^2)M^2+K_t}{\eta}\right\rceil.$$

Dentro de las huellas largas marcamos sólo su diagonal superior.
Dentro de los cuadrados usamos las marcas recién especificadas.
En el resto marcamos todo. Ninguna distancia interna puede acortarse desde afuera.
Cada triángulo alcanza su diagonal antes de salir. Cada franja encuentra techo o borde derecho.
Coinciden todas las distancias positivas, y el área total fija la frecuencia de cero.
Toda esquina de la escalera está marcada por esas mismas propiedades.
El [criterio de marcas](../raiz/MARCAS.md) entrega el certificado puro.

## Justificación del umbral

Para las secundarias largas de ambos casos, los pares consumidos son hasta $(H+t^2)T/2$.
En efecto, para $t\le\ell\le H$ se cumple
$$\frac{\ell(\ell-1)}{\ell-t+1}=\ell+t-2+\frac{(t-1)(t-2)}{\ell-t+1}\le H+t^2.$$

En el caso $Q=H$, la máxima aporta $\binom H2$ pares ya reservados.
Cada punto fuera de ella forma al menos $H-1$ pares con rayos diferentes sobre ella.
Entre los $U$ restantes existen al menos $U(U-r)/2$ pares de rayos distintos.
Esto sigue de que ningún rayo tiene más de $r$ puntos.
Por tanto, usando $T\le U$ y $r\le H$,
$$ S\ge(H-1)U+U(U-r)/2-(H+t^2)T/2\ge U(U-2-t^2)/2.$$
Si $H\ge3U$, ya sirve el [teorema para una exterior dominante](../local/DIAGONALES.md).
Fuera de ese caso, $W<4U$.
Así $U\ge8D_t+t^2+2$ asegura $S\ge D_t W$.

En el caso $Q=r$, los pares de rayos distintos son al menos $rV$ y también $VW/2$.
La segunda desigualdad usa $\sum g_j^2\le rW$.
Como $T\le V$ y $H\le r$, obtenemos simultáneamente
$$S\ge V(r-t^2)/2,\qquad S\ge V(V-t^2)/2.$$
Si $W\ge4t^2$ y $V\ge8D_t$, esto asegura $S\ge D_tW$.
Por otro lado, $r\ge2(V+1)^2$ permite aplicar la [banda del rayo dominante](BANDA_DE_RAYOS.md).
En efecto $H\le V+1$ y el segundo rayo tiene hasta $V$ puntos.

Pongamos $L_t=\max(P_t,8D_t+t^2+3,4t^2)$.
Un resto sin solución por los procedimientos anteriores exige
$$ W<4L_t+2(L_t+1)^2+1.$$
Tomar el máximo de estas cotas sobre $5\le t\le g$ da un umbral anunciado.
Si $g\le4$, vale directamente el [resultado sin umbral](TERCER_RAYO_CUATRO.md).
Todas las paredes obtenidas se dilatan admitiendo los dos pesos independientes. $\square$

Para una simplificación fija, el [criterio semilineal](SEMILINEAL.md) decide la afirmación para todos los pares de pesos.
Por consiguiente, el resto finito es efectivamente decidible.
Aquí no ejecutamos esa decisión para $g\ge5$.

El [control constructivo](paletas_todas_las_longitudes.py) verificó los perfiles mediante distancias directas.
Recorrió 22 longitudes, 1.667.776 sitios y 19.963 triángulos de varios tamaños. [Registro](paletas_todas_las_longitudes.log)
Las [pruebas geométricas con cuadrados](cuartos_en_cuadros.py) incluyeron 105 espacios genuinos. [Registro](cuartos_en_cuadros.log)

## Un umbral polinómico

La cota anterior puede elegirse de orden $O(g^{14})$.
Detallamos los cambios conservando las cotas geométricas (1), (2) y ambas estimaciones de área.

**Paleta entera.** Pongamos $m=2t$, $N=4m^3$, $h=N+m$ y $b=\binom m2$.
Para cada $3\le\ell<m$ usamos una franja de cada anchura $2\le j\le\ell-1$.
Su altura propia es $h_j=N+3j-2\ell+1$.
Se marcan techo y borde derecho, como antes.
Rellenamos con marcas el espacio sobrante hasta la altura uniforme $h$.

Para $v\ge1$, escribamos $Q_v=\binom{\ell-v}{2}$ hasta $v=\ell-2$ y cero después.
Se tiene $Q_v=\sum_j(j-v)^+$.
Para $v=j-1\le\ell-2$, la segunda diferencia de $vQ_v$ vale $3j-2\ell+1$.
En efecto, $\Delta^2Q_v=1$ y $Q_{v+1}-Q_{v+2}=\ell-v-2$.
Sumar dos veces esa identidad da
$$\sum_j(j-v)^+(h_j-v)=NQ_v.$$
Así estas franjas juntas pagan exactamente los niveles positivos de $N$ rectas.
Su anchura total es $w_\ell=\binom\ell2-1\le b$.
Como $mw_\ell/N\le1/4$, el rectángulo envolvente cuesta hasta $\binom\ell2-3/4$ sitios por recta.

**Elegir cuáles triángulos reservar.** Conservamos la máxima separada si $Q=H$.
Entre las demás, reservamos sólo longitudes $\ell\ge2t-2$.
Las inferiores pasan a las paletas enteras.
Cada longitud reservada satisface $\ell\le2(\ell-t+1)$.
Por eso su suma no supera $2T\le2W$, además de la posible máxima separada.
En particular $|\partial F|\le16W$.
El área restante sólo crece respecto de la construcción anterior.

Podemos tomar ahora $C=2t$ en el argumento de empaquetado.
En efecto, cada entrada conservada $h_i=\ell_i-t+1$ satisface $h_i\ge t-1$.
El lema 2 sólo necesita reunir ternas y colocar las dos últimas consecutivamente.
Esto cuesta hasta $2(t-3)+1$ sobre la suma $T'$ de entradas reservadas.
Usamos $T'\le T$ para las cotas (1) y (2).
Si $U-r<T'+C$, la misma demostración da $Z<C$ y $T'\ge3n-t-C$.
Las tres subfamilias, cuando hagan falta, se eligen precisamente entre las entradas reservadas.
Por tanto las constantes $N_t$ y $P_t$ de (3) pasan a ser $O(t)$ y $O(t^2)$.

**Emplazamiento de rectángulos.** Particionemos el plano en tiras horizontales de altura $h$.
En cada tira conservemos los intervalos de columnas enteramente contenidas en $F$.
Cada columna parcialmente ocupada contiene una arista de frontera, dentro de esa columna.
Por tanto conservamos hasta un déficit de $h|\partial F|$ sitios.
El número total de intervalos no supera $|\partial F|$.
En efecto, la columna previa a cada comienzo tiene algún sitio ausente.
Junto a él, en la primera columna completa, hay un sitio presente.
Distintos intervalos producen aristas distintas.

Para cada longitud pagamos primero tandas completas de $N$ rectas.
Cada rectángulo necesario tiene altura $h$ y anchura hasta $b$.
Por longitud quedan menos de $N$ rectas.
Para cubrirlas agrupamos triángulos ordinarios de grado $\ell-2$ en columnas de altura $h$.
Cada columna tiene anchura $\ell-1$ y aloja $\lfloor h/(\ell-1)\rfloor$ triángulos disjuntos.
Como $h\ge2(\ell-1)$, se necesitan hasta $2m$ columnas por longitud.
Los sitios adicionales de esas columnas se marcan.
Entre todas las longitudes, los restos cuestan hasta $2hm^3$ sitios.
Las ordinarias quedan pagadas por el ajuste final de los ceros.

Tomando $\eta=1/(2b)$, los rectángulos y columnas requeridos cuestan hasta $(1-\eta)S+2hm^3$.
Los acomodamos sucesivamente en los intervalos completos de las tiras.
Cuando un rectángulo no cabe, se pasa al intervalo siguiente.
Cada intervalo abandonado deja una anchura menor que $b$.
Así alcanza
$$\eta S\ge h(1+b)|\partial F|+2hm^3.$$
Usando $W\ge t$ y $|\partial F|\le16W$, basta $S\ge D'_tW$, con
$$ D'_t=2b\left(16h(1+b)+2hm^3/t\right)=O(t^7).$$

Las cotas finales para $Q=H$ y $Q=r$ no se modifican.
Con $C=2t$, $P_t=O(t^2)$ y $D'_t=O(t^7)$ obtenemos $L_t=O(t^7)$.
La fórmula final para $W_0$ da $O(g^{14})$, como afirmamos.

La [verificación independiente de las paletas enteras](../hall/rev_paleta_entera.py) recorrió 4.753 rectángulos. [Registro](../hall/rev_paleta_entera.log)
Otra [revisión independiente](../local/rev_areas_tercer_rayo.py) encontró 424 geometrías con fallos laterales.
Verificó 2.816 desigualdades de áreas en 460 geometrías apuntadas. [Registro](../local/rev_areas_tercer_rayo.log)
La [auditoría de los empaquetados](../hall/rev_paleta_fija.py) incluyó 9.600 distribuciones. [Registro](../hall/rev_paleta_fija.log)

Los [ejemplos cíclicos](exterior_dos_transversales.py) contienen dos transversales grandes y muchas cuádruples.
En cada capa restante usamos los trasladados de $\{0,1,4,10\}$ sobre los índices cíclicos.
Sus diferencias garantizan la unicidad de cada pareja, para los tamaños comprobados.
Fallan tanto los triángulos consecutivos como la condición lateral.
Los cuadrados directos reconstruyen el histograma completo de marcas. [Registro](exterior_dos_transversales.log)

El [ensayo de las tiras](tiras_polinomicas.py) cubrió cuatro geometrías cíclicas mediante intervalos enteros.
Sus rayos tenían tamaños cinco, siete, once y quince.
La mayor contenía 9.000.166 puntos, dos transversales principales y 7.800.143 exteriores cortas no ordinarias.
Los conjuntos de diferencias verifican las incidencias sin materializar todos los pares ordinarios.
El programa reconstruye cada histograma de distancias y comprueba el emplazamiento de cada rectángulo. [Registro](tiras_polinomicas.log)

## Reducción del exponente a ocho

Podemos tomar **$W_0(g)=O(g^8)$**.
Mantenemos la selección de triángulos y $|\partial F|\le16W$ de la sección anterior.
Cambiamos la disposición de los rectángulos cortos.

Ahora $m=2t$, $N=4m$ y $h=5m$.
Cada tanda de $N$ rectas de longitud $\ell$ usa las mismas franjas individuales indicadas antes.
La franja de anchura $j$ conserva su propia altura $N+3j-2\ell+1$, entre $j$ y $h$.
Distribuimos las franjas separadamente, sin rellenarlas hasta una altura uniforme.
Las marcas sobre su techo y su borde derecho hacen independientes sus distancias positivas.
La suma ponderada de las correcciones de altura es
$$\sum_{j=2}^{\ell-1} j(3j-2\ell+1)=2\ell-4.$$
En efecto, incluyendo $j=1$ la suma vale cero por las fórmulas de cuadrados y enteros.
La superficie total por recta es
$$\binom\ell2-1+(2\ell-4)/N\le\binom\ell2-1/2.$$
Igual que antes, su perfil positivo total es correcto.

Cada residuo, menor que $N$ por longitud, recibe cuadrados individuales de lado $\ell-1$.
Sumados todos los residuos, su superficie es como máximo $4m^4$.
Ordenemos todos los rectángulos y cuadrados solicitados por anchura no decreciente.
Tienen anchuras enteras hasta $m$ y alturas hasta $h$.

Barramos $F$ de izquierda a derecha, en franjas verticales disjuntas.
Para el siguiente rectángulo, abrimos una franja con su misma anchura $w$.
En cada franja tomamos los intervalos de filas completamente contenidas en $F$.
Cada fila parcialmente cubierta contiene una arista horizontal de frontera.
La pérdida total por esas filas es hasta $m|\partial F|$.
Cada intervalo completo empieza junto a una arista vertical de frontera.
Por tanto el número total de intervalos no supera $|\partial F|$.

Acomodemos rectángulos de esa anchura sucesivamente dentro de esos intervalos.
Si falta altura, pasamos al siguiente, dejando menos de $h$ filas al abandonar uno.
La pérdida por este motivo no supera $mh|\partial F|$.
Cuando se agota una anchura, abandonamos la franja todavía inconclusa.
Esto cuesta hasta $wW$ para cada anchura, pues la altura total de $F$ no supera $W$.
Si al final quedan menos columnas que las requeridas, cuestan hasta $mW$.
Todas estas pérdidas cubren cualquier escenario donde no alcanzaran los emplazamientos.

Sea $b=\binom m2$ y $\eta=1/(2b)$ como antes.
Si $W\ge m^2$, los residuos cuestan hasta $4m^2W$.
Por tanto basta $S\ge D''_t W$, tomando
$$D''_t=2b\left(16m(h+1)+m+\binom{m+1}{2}+4m^2\right)=O(t^4).$$
Para $W<m^2$ ya tenemos la cota finita pretendida.
En la anterior reducción podemos tomar $L_t=O(t^4)$.
Esto reduce el grado del umbral a ocho. $\square$

El [verificador del barrido final](tiras_alturas_libres.py) distribuyó 586.753 rectángulos individuales.
En la geometría mayor comprobó sus 450.143 rectángulos, separados por anchura. [Registro](tiras_alturas_libres.log)

## Umbral cúbico mediante franjas alternas

**Teorema.** Se puede elegir $W_0(g)=O(g^3)$.

Conservemos la selección de triángulos y tomemos $m=2t$, $N=8m$.
Una tanda de $2N$ rectas tendrá dos familias de franjas.
Precisamos una construcción para cada longitud $3\le\ell<m$.

**Primera familia.** Usemos las anchuras positivas $w=\ell-2,\ell-4,\ldots$ y altura $2N$.
Marquemos todo el techo, y sólo los sitios impares del borde derecho.
Numeramos las filas desde cero.
Una salida horizontal desde un sitio derecho sin marca cuesta un paso.
Con ese mismo gasto puede alcanzarse la marca superior del propio borde.
Así las distancias sobreviven cualquier unión con franjas vecinas.

Sea $j$ la distancia vertical al techo, con $0\le j<2N$.
La distancia del sitio de abscisa $x$ es $\min(j,w-1-x+(j\bmod2))$.
Escribamos $U_v=\sum_w(w-v)^+$ y $B_v=\#\{w\ge v\}$.
Sin el techo, cada pareja de filas paga $2U_v+B_v=Q_v$ sitios de nivel $\ge v$.
En efecto, las anchuras alternadas dan $B_v+B_{v+1}=\ell-1-v$ para $1\le v\le\ell-2$.
Tomando diferencias consecutivas obtenemos $Q_v=\binom{\ell-v}{2}$, extendida por cero después.
El techo quita las primeras $v$ filas para esta cuenta, desde arriba.
Por tanto la cola de la familia es $NQ_v-c_v$, con
$$c_v=vU_v+\lfloor v/2\rfloor B_v=(vQ_v-(v\bmod2)B_v)/2.$$

**Segunda familia.** Marquemos techo y borde derecho completos.
Para cada anchura $2\le j<\ell$, usemos la altura
$$h_j=N+3j-2\ell+1+\Delta^2c_{j-1}.$$
Usamos $\Delta^2c_v=c_v-2c_{v+1}+c_{v+2}$.
Por la sección anterior, $\Delta^2(vQ_v)|_{v=j-1}=3j-2\ell+1$.
El término de paridad tiene segunda diferencia de valor absoluto hasta $2B_v\le\ell$.
En particular $|\Delta^2c_v|\le2\ell$.
Resulta $j\le h_j\le16m$.
Sumando dos veces las diferencias obtenemos
$$\sum_{j=2}^{\ell-1}(j-v)^+(h_j-v)=NQ_v+c_v.$$
Así las dos familias pagan exactamente $2NQ_v$ en cada nivel positivo.

**Ahorro.** Sea $P=\binom\ell2$ y $s=\lfloor\ell/2\rfloor$.
Las anchuras alternadas satisfacen $2\sum_w w=P-s$.
La primera familia cuesta $N(P-s)$ sitios.
La segunda cuesta $N(P-1)+2\ell-4+2c_1-c_2$ por la suma telescópica anterior.
Además $2c_1-c_2=B_2$ por cada anchura individual.
Como $N\ge2\ell-4+B_2$, ahorramos al menos $s/2\ge(\ell-1)/4$ sitios por recta.
El ahorro relativo es al menos $1/(2m)$.
Las ordinarias, pagadas por área, satisfacen igualmente esta cota.

Las alturas son hasta $16m$, y las anchuras hasta $m$.
Para cada longitud dejamos menos de $2N=16m$ rectas fuera de las tandas.
Cada una recibe un cuadrado de lado $\ell-1$ con su triángulo habitual.
Todos los residuos juntos cuestan hasta $16m^4$.
Si $W\ge m^2$, este costo es hasta $16m^2W$.
El barrido de la sección anterior admite entonces
$$
 D_t=2m\left(16m(16m+1)+m+\binom{m+1}{2}+16m^2\right)=O(t^3).
$$
Como antes, $S\ge D_tW$ garantiza el certificado.

Para $Q=H$, un posible resto exige $U=O(t^3)$ y $W<4U$.
Para $Q=r$, un posible resto exige $V=O(t^3)$ o $W<4t^2$.
Si $7r\ge3W$, sirve el [teorema del rayo dominante](RAYO_DE_TRES_SEPTIMOS.md).
Fuera de ese caso $W<7V/4$.
El fallo inicial del empaquetado ya acotaba $U$ o $V$ por $P_t=O(t^2)$.
Concluimos $W=O(t^3)$ en todos los restos.
Las constantes son absolutas, y $t\le g$. $\square$

El [control de las franjas alternas](tiras_alternas.py) reconstruyó distancias en 1.684.424 casillas.
También emplazó los rectángulos en cuatro geometrías cíclicas. [Registro](tiras_alternas.log)
La [revisión independiente](../hall/rev_paleta_semimarcada.py) comprobó 2.303 paletas y 405.440 sitios. [Registro](../hall/rev_paleta_semimarcada.log)

## Umbral cuadrático mediante tandas de longitudes diferentes

**Teorema.** Sirve un umbral $W_0(g)=O(g^2)$.

**Paleta conjunta.** Ordenemos las longitudes cortas entre tres y $m-1$, con $m=2t$.
Formemos grupos consecutivos de $32m$ exteriores.
Apartemos inicialmente el último grupo incompleto, si existe.
En un grupo completo llamemos $a,b$ a sus longitudes extremas.
Para cada $j$, escribamos $E_j=\#\{\ell>j\}$ en el grupo actual.

Si existe $a\le j<b$ con $E_j<2(b-j)-1$, retiremos todas las longitudes superiores a $j$.
Repitamos el paso utilizando el nuevo máximo.
Cada descenso del máximo en $d$ unidades retira menos de $2d$ exteriores.
El mínimo $a$ permanece.
Los intervalos iniciales de los grupos tienen interiores disjuntos.
Por tanto se retiran hasta $2m$ exteriores entre todos los grupos completos.
Cada grupo conserva $n\ge30m$ miembros.
Sumando el grupo incompleto, las cantidades apartadas son menores que $34m$.

Tomemos ahora $N=\lfloor n/2\rfloor$ y las franjas alternas de longitud virtual $a$.
Estas franjas dan colas $NQ_v^a-c_v^a$, con los símbolos de la sección anterior.
Para cada anchura $2\le j<b$, agreguemos una franja sólida de altura
$$ h_j=E_j-N\mathbf1_{j<a}+3j-2b+1+\Delta^2 c^a_{j-1}.$$
Si $j\ge a$, el término de curvatura se anula.
El descarte anterior aseguró $E_j\ge2(b-j)-1$, por lo que $h_j\ge j$.
Si $j<a$, tenemos $E_j=n$ y $n-N\ge15m$.
Las cotas anteriores de curvatura nuevamente implican $h_j\ge j$.
En ambos casos $h_j\le40m$.

Ahora $Q_v^\ell=\sum_{2\le j<\ell}(j-v)^+$.
Como antes, las segundas diferencias de $vQ_v^b$ proporcionan el término $3j-2b+1$.
En consecuencia,
$$\sum_{2\le j<b}(j-v)^+(h_j-v)=\sum_\ell Q_v^\ell-NQ_v^a+c_v^a.$$
Sumando ambas familias, obtenemos los perfiles exactos de todas las exteriores del grupo actual.

Sea $P_\ell=\binom\ell2$ y $s_a=\lfloor a/2\rfloor$.
La ganancia respecto de $\sum P_\ell$ es
$$n+N(s_a-1)-(2b-4+B_2^a).$$
En efecto, $\sum_{j=2}^{b-1}jE_j=\sum_\ell(P_\ell-1)$.
Las otras sumas de anchuras ya se evaluaron en la sección anterior.
La ganancia es al menos $n(a-1)/4$.
Para verificarlo, usemos $N\ge(n-1)/2$ y $s_a\ge(a-1)/2$.
Queda un margen de al menos $n/2-(a-3)/4-(2b-4+B_2^a)>0$, pues $n\ge30m$.
Por otro lado, $P_\ell/(2m)\le(\ell-1)/4$.
La pérdida sobre la fracción $1/(2m)$ es entonces hasta $n(b-a)/4$ por grupo.
Sumando grupos cuesta hasta $8m^2$, por la disjunción de los interiores de sus intervalos.
Las $34m$ rectas apartadas reciben cuadrados individuales de lado $\ell-1$.
Su sobrecosto total sobre la fracción ideal es hasta $34m^3$.

**Barrido con anchura creciente.** Delante de cada rectángulo colocamos una franja vertical de su anchura.
Mantenemos una abscisa inicial y una altura ya recorrida en esa franja.
Usamos los mismos intervalos de filas completas de la sección anterior.
Avanzamos horizontalmente cuando el siguiente rectángulo ya no cabe por arriba.
Al aumentar la anchura de $w$ a $w'$, conservamos la abscisa y altura alcanzadas.
Los rectángulos colocados permanecen intactos.
Las columnas nuevas, debajo de la altura recorrida, cuestan hasta $(w'-w)W$.
Entre todas las ampliaciones se pierden hasta $mW$ sitios.

Pongamos $R=40m$. Todo sitio perdido por una fila incompleta dista hasta $m$ de $F^c$.
Medimos distancias con el máximo de las diferencias absolutas de coordenadas.
Al abandonar un intervalo completo quedan menos de $R$ filas.
Cada sitio sobrante dista por tanto hasta $R$ de alguna fila parcialmente ausente.
Una franja final demasiado ancha también encuentra el complemento a distancia menor que $m$.
Exceptuando las ampliaciones contabilizadas, sólo se pierden sitios a distancia hasta $R$ de $F^c$.

En la escalera $E$, su contorno interior de radio $R$ cuesta hasta $4RW$ sitios.
En efecto, dos bandas junto a los ejes cuestan hasta $2RW$.
Para los demás sitios, basta revisar si su trasladado por $(R,R)$ sigue perteneciendo.
La propiedad de ideal justifica ese ensayo.
Los dos desplazamientos sucesivos por cada eje pierden hasta $2RW$ sitios en total.

Consideremos ahora un triángulo reservado, de grado $d=\ell-2$.
Su vecindad de radio $R$ cabe en un triángulo de grado $d+4R$, trasladado.
Se obtiene extendiendo ambos ejes negativamente y la hipotenusa positivamente.
Por consiguiente su contorno exterior cuesta $O(R\ell+R^2)$ sitios.
Las longitudes reservadas son al menos $2t-2$, salvo una posible máxima con $H\ge t$.
Como $R=80t$, el costo anterior es $O(m\ell)$ en todos los casos.
Su suma es $O(mW)$, pues las longitudes reservadas suman hasta $2T+H\le3W$.
Esto demuestra que todo el barrido pierde hasta $O(mW)$ sitios.
Todas las constantes proceden de desigualdades explícitas y computables.

**Umbral.** Del ahorro $S/(2m)$ se deducen el barrido y el sobrecosto de las paletas.
Luego basta
$$ S\ge C(m^2W+m^4)$$
con una constante absoluta computable $C$.
Si el emplazamiento previo de los triángulos falla, $P_t=O(t^2)$ sigue vigente.
En el caso $Q=H$ ya conocemos $H\ge3U$, o bien $W<4U$.
Fuera del caso dominante tenemos $S\ge U(U-2-t^2)/2$.
En el caso $Q=r$, ya conocemos $7r\ge3W$, o bien $V>4W/7$.
Fuera del caso dominante tenemos $S\ge V(V-t^2)/2$.
En ambas situaciones, $W\ge C't^2$ asegura todas las condiciones aumentando la constante absoluta.
Ésta cubre asimismo posibles fallos del emplazamiento previo.
Finalmente $t\le g$ entrega la afirmación. $\square$

El [control de las paletas mixtas](tiras_heterogeneas.py) verificó 80 inventarios por distancias.
Luego efectuó el barrido en cuatro espacios, con hasta 132.078 puntos. [Registro](tiras_heterogeneas.log)
La [auditoría independiente](../hall/rev_paleta_heterogenea.py) verificó 2.080 tandas con 1.196.821 rectas.
También verificó 1.259 recortes y 250 tableros perforados. [Registro](../hall/rev_paleta_heterogenea.log)
