# Cilindros por color con una clase de peso común

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Perfiles y dos pruebas

Sea $N$ un matroide simple de rango $r\ge2$ sobre $T\sqcup Q$,
con $n=|T|\ge1$ y $m=|Q|\ge1$.
Se dan peso común $a$ a las letras de $T$ y pesos individuales $w_p$
a los puntos $p\in Q$, enteros positivos.
El objetivo es el vector $h$ de independencia del dual de la expansión paralela.

Un perfil $P$ asigna un color de $1$ a $r$ a cada punto de $Q$,
e indica las cantidades $c_i(P)$ de letras de $T$ de cada color,
enteras no negativas de suma $n$.
Todos los colores deben aparecer, por un punto de $Q$ o por una cantidad positiva.
El sitio tiene anchuras
$$
              v_i(P)=a c_i(P)+\sum_{p\in Q:\ P(p)=i} w_p .
$$
Su caja consiste en los exponentes no negativos menores estrictamente
que cada anchura. También se admitirán cajas vacías por anchura cero
y anchuras infinitas sin restricción en ese exponente.
Una familia finita $\mathcal F$ de perfiles distintos es válida
si para todos esos pesos la unión de las cajas tiene la serie objetivo.
La pureza sale de la suma común de anchuras.

Aquí se busca una misma familia para todos los pesos con una clase común.
En [Tipos universales](TIPOS_POR_RESTRICCION.md) se distinguían todos los puntos.
Al identificar los pesos de $T$ ni siquiera se necesita fijar qué letras de $T$
tienen cada color. Los dos ensayos siguientes no usan identidades en $T$.

**Prueba A, cruces.** Para cada $p\in Q$ fije primero los pesos restantes,
incluido $a$. Para cada color $i$ tome exclusivamente los perfiles con $P(p)=i$.
Llame $U_i$ a la unión de sus cajas al dar peso cero a $p$ y $C_i$
a la unión al darle peso infinito, dejando sin cota la coordenada $i$.
Se pide para todos los pesos restantes
$$
                       C_i\cap C_j\subseteq U_i\cap U_j
                                  \qquad(i\ne j).                     \tag{1}
$$
Basta tomar un perfil de cada color y comprobar el maximal de la caja finita
de intersección de sus dos cilindros, si no es vacía.
Puede cubrirlo un perfil distinto en cada una de las dos uniones de la derecha.
Para un punto y pesos exteriores dados, (1) es la condición de cruce de
[Cilindros de inserción](CILINDROS_DE_INSERCION.md), §2.

**Prueba B, clausuras.** Para $S\subseteq Q$ sea $J_S$ la unión de las cajas
con $a=1$, peso infinito en $S$ y cero en $Q\setminus S$.
Se pide la igualdad
$$
 (1-z)^r H_{J_S}(z)=
 \sum_{A\subseteq T:\ r_N(A\cup S)=r}
                 (1-z)^{|A|}z^{n-|A|}.                               \tag{2}
$$
Aquí $H$ cuenta todos los exponentes por grado, sin repetición.
Basta ensayar cada conjunto independiente $I\subseteq Q$,
incluido el vacío, y cada $Q\cap\operatorname{cl}_N(I)$.

**Teorema candidato CPCOX1.**
La familia es válida si y solo si pasa ambas pruebas.
Para la prueba A basta tomar
$$
           1\le a\le m!,\qquad 1\le w_q\le m!(n+1)\quad(q\ne p).       \tag{3}
$$
Para rango tres la prueba B solo necesita el vacío, los puntos,
las parejas, las rectas trazadas sobre $Q$ y sus bases si existen.
El ensayo de las bases consiste en verificar que cada una reciba
los tres colores en un perfil.
Para $m$ fijo, comprobar una familia dada en rango tres requiere
solo un número polinómico de operaciones en $n$.

## 2. Multiafinidad independiente de la serie buscada

Para $0<t<1$ ponga $z=t^a$ y $x_p=t^{w_p}$.
Escriba $G$ para el numerador de la unión de cajas,
multiplicando su serie por $(1-t)^r$.
La inclusión y exclusión da una función de $z,x_p$
que utiliza productos y máximos. En efecto cada intersección contribuye,
aparte del signo, el producto sobre los colores $i$ de
$$
              1-\max_{P\text{ en la intersección}}
                      z^{c_i(P)}\prod_{p:\ P(p)=i}x_p .              \tag{4}
$$
Se extiende por continuidad al cubo cerrado.
También vale para pesos reales no negativos por esta fórmula.

El numerador buscado es
$$
 \sum_{A\subseteq T,\ B\subseteq Q:\ r_N(A\cup B)=r}
        (1-z)^{|A|}z^{n-|A|}
        \prod_{p\in B}(1-x_p)\prod_{p\in Q\setminus B}x_p .            \tag{5}
$$
Se obtiene agrupando por soporte los subconjuntos generadores de la expansión,
como en Tipos universales, §2.
La igualdad para todos los pesos enteros positivos implica igualdad
en todo el cubo. Primero se usan denominadores comunes y se cambia la variable
para pasar a pesos racionales, luego se usa continuidad.

Afirmamos que (1) equivale a que (4), sumada con sus signos,
sea afín por separado en cada $x_p$.
Para verlo, fije los demás pesos enteros y varíe el peso entero $f$ de $p$.
En el color $i$ la unión $U_i(f)$ crece alargando todas sus fibras
a lo largo del eje $i$ en $f$ unidades sobre la base del cilindro,
admitiendo longitud inicial cero.
Así su serie es
$$
               t^f H_{U_i}+(1-t^f)H_{C_i}.
$$
El exceso de multiplicidad
$$
       K_f=\sum_i H_{U_i(f)}-H_{\bigcup_i U_i(f)}
$$
cuenta cada exponente tantas veces como colores que lo alcanzan menos uno,
con valor cero si no lo alcanza ninguno.
Es no decreciente por coeficientes y constante para $f$ suficientemente grande,
pues todas las intersecciones entre dos cilindros de ejes distintos son finitas.

Si el numerador total es afín en $t^f$, lo es $K_f$ para $0<t<1$.
Al ser constante para más de un valor de $t^f$, lo es desde $f=0$.
Esto obliga a (1), pues para todo exponente finalmente compartido
se conservan desde el comienzo todos los colores que lo alcanzan al final.
Recíprocamente, (1) asegura esa conservación y la constancia de $K_f$,
así que la serie total es afín en $t^f$.
La identidad de interpolación entre $x_p=0,1$ se extiende a todos los pesos
mediante la misma dilatación y continuidad de antes.
Esto prueba la afirmación.

El polinomio (5) es multiafín en las variables $x_p$.
Una vez verificada (1), basta comparar (4) y (5) en los vértices de esas variables,
dejando $z$ libre.
Tomar $x_p=0$ en $S$ y $x_p=1$ fuera de $S$ da exactamente (2).
Para un $S$ cualquiera elija una base $I$ de $S$.
Entonces $I\subseteq S\subseteq Q\cap\operatorname{cl}_N(I)$.
El segundo miembro de (2) es el mismo para los tres conjuntos.
Las uniones de cajas del primero están contenidas una en la siguiente,
así que la igualdad en los dos extremos la implica en el medio.
Queda probada la equivalencia.
Si $I$ ya tiene rango $r$, se pide la unión de todo el ortante.
Esto equivale a tener una caja sin ninguna cota, por finitud de la familia.

## 3. Cotas de los ensayos

Normalice $a$ a uno y considere las $m-1$ razones $w_q/a$ para $q\ne p$.
Para un par de cilindros de (1), la caja de intersección tiene por lados
mínimos de formas afines o una sola forma, con coeficientes cero o uno
y términos constantes enteros entre cero y $n$.
Decidir si un sitio restante domina esas anchuras solo usa comparaciones
entre tales formas.

Si la inclusión falla para pesos positivos, falla en un abierto,
porque cada sitio de alguna de las dos uniones pierde estrictamente
en al menos una coordenada y la caja de cruce tiene todas sus anchuras positivas.
Se puede evitar toda igualdad de formas no idénticas.
Fije los signos de esas diferencias en un punto de fallo
y añada la positividad de las razones.
Exija que los lados positivos de todas las desigualdades estrictas,
escritas con cero al otro lado, sean al menos $\varepsilon$,
con $0\le\varepsilon\le1$.
Maximice $\varepsilon$. Hay un vértice óptimo con $\varepsilon>0$,
pues el poliedro es no vacío, no contiene rectas y el objetivo está acotado.
La matriz de un sistema de $m$ igualdades activas independientes
tiene coeficientes en $\{-1,0,1\}$ y términos independientes
de valor absoluto a lo sumo $n+1$.
Por Cramer, multiplicar por el valor absoluto del determinante
da los pesos enteros de (3), usando ese determinante en valor absoluto para $a$.
Conservan el fallo. Esto prueba la cota.

Para $r=3$ se puede calcular (2) sin enumerar los subconjuntos de $T$.

* En el vacío sirve el numerador por las rectas de $T$ si tiene rango tres,
  o cero si no lo tiene.
* Para un punto $p$, los grupos de $T$ sobre rectas por él tienen tamaños $g_j$.
  Si hay $s$ grupos, el valor es
  $1-\sum_j z^{n-g_j}+(s-1)z^n$,
  restando a uno las posibilidades de no usar ningún grupo
  o usar exactamente uno.
* Para al menos dos puntos en una recta $L$ el valor es $1-z^{|T\setminus L|}$.
  Se pide que entre algún punto de $T$ fuera de la recta.

Para las cajas de $J_S$ basta partir cada eje en los $n$ intervalos unitarios
y una cola desde $n$ inclusive. Cada producto de esos intervalos
está dentro o fuera de la unión y su serie es explícita.
Los perfiles distintos son a lo sumo $3^m\binom{n+2}{2}$.
Estas cotas y (3) prueban la afirmación de complejidad de CPCOX1. $\square$

## 4. Una condición necesaria por parejas en rango tres

**Teorema candidato CPCOX2.**
Para dos perfiles de una familia que pasa la prueba A se pueden asignar las identidades en $T$
de modo que el grafo de cambios de color no tenga ciclos dirigidos.
Esta elección se permite por separado para cada pareja de perfiles.
Los sitios de dos perfiles distintos son diferentes para todos los pesos positivos.

En efecto, si $p$ pasa de $i$ a $j$, llame $U,V$ a las anchuras de los dos perfiles
con $p$ borrado. Sus sumas son la misma masa $D$.
En el tercer color $k$ tome el mínimo de las dos anchuras.
La caja de cruce de (1) tiene lados
$V_i,U_j,\min(U_k,V_k)$, todos positivos.
Su suma no supera $D$ porque cabe en una caja con $p$ borrado.
Por tanto, para todos los pesos restantes,
$$
               V_i\le U_i\quad\text{o bien}\quad V_j\ge U_j .         \tag{6}
$$
En particular los dos sitios originales no pueden ser iguales,
pues entonces la suma de los tres lados del cruce sería $D+w_p$.
Si los dos perfiles coinciden sobre $Q$, dos vectores distintos
de cantidades en $T$ también dan sitios distintos.

Mire el grafo solo de cambios en $Q$.
Un ciclo de longitud dos contradiría (6) dando un peso muy grande
al punto que hace el cambio inverso al de $p$.
En un ciclo de longitud tres, dé peso muy grande a los otros dos puntos del ciclo.
También se contradice (6).
Queda un grafo acíclico.

Escriba $d_i$ para la cantidad final menos inicial de letras de $T$ en cada color.
Buscamos un orden que respete las flechas y tenga $d_i\le0$ en el primer color
y $d_k\ge0$ en el último.
Para cada flecha $i\to j$ se excluye $d_i>0>d_j$ mediante (6),
tomando muy grande el peso común.

* Si hay un camino $i\to j\to k$, se necesita $d_i\le0$.
  De otro modo, tome el peso común muy grande frente al de los puntos
  de $Q$ y después haga aún mayor el del punto que pasa de $j$ a $k$.
  Fallaría (6) para el primer paso.
  De igual modo se necesita $d_k\ge0$ usando el camino al revés.
* Si las flechas son de una fuente común a los otros dos colores,
  la variación de la fuente no puede ser positiva,
  pues algún destino tendría variación negativa.
  Algún destino tiene variación no negativa, y sirve como último.
  La situación de dos fuentes y un destino común se obtiene invirtiendo las flechas.
* Con una sola dirección $i\to j$, si $d_i>0$ se usa el orden $k,i,j$,
  y si $d_j<0$ se usa $i,j,k$. En otro caso se usa $i,k,j$.
  Sin flechas basta ordenar las variaciones de menor a mayor.

En el orden hallado, las cantidades finales acumuladas de $T$
no superan a las iniciales en ningún prefijo.
Asigne las letras de $T$ en el mismo orden de identidades en ambas listas,
con los bloques de colores en ese orden.
Cada letra conserva su color o avanza. Esto prueba CPCOX2. $\square$

Así se obtiene un grafo necesario de compatibilidad, más permisivo
que identificar las mismas letras en todas las coloraciones.
Se buscan cliques con el cardinal del último coeficiente,
pero para certificar una solución se exigen las dos pruebas de CPCOX1.

## 5. Grafos de intervalos

Suponga de nuevo rango tres, con $n\ge2$.
Toda recta larga que toca $Q$ es una terna con dos puntos de $Q$ y uno de $T$.
La restricción a $T$ es arbitraria.
Dibuje el grafo sobre $Q$ que une los dos puntos de cada terna mixta.
Fije un orden $q_1,\ldots,q_m$.

**Teorema candidato CPCOX3.**
Si para cada $i$ sus vecinos posteriores forman un tramo inicial
$q_{i+1},\ldots,q_{r_i}$, posiblemente vacío,
existe una familia válida para todos los pesos individuales de $Q$
y todo peso común de $T$.
Estos son los grafos de intervalos con el orden de los extremos izquierdos.
En efecto, sirven los intervalos cerrados $[i,r_i]$,
tomando $r_i=i$ para el tramo vacío.
Recíprocamente, en una representación por intervalos ordenada por extremos izquierdos
los vecinos posteriores cumplen la condición.

Además, la condición es necesaria si se pide que al insertar $Q$ en ese orden
tras $T$, por un solo eje y con los grupos reales en las palabras,
se cumplan las ventanas de cortes para todo vector de esos pesos.
En esta necesidad se admite que las palabras cambien con los pesos.

**Construcción.**
Use un certificado puro del caso monocromo para $T$,
vacío si tiene rango menor que tres.
A peso uno sus sitios positivos suman $n$,
de modo que sus proyecciones caben en la escalera de $n$ partes de tamaño uno.
Para peso $a$ se dilatan las anchuras por $a$,
como en [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md), §5.

Insertamos en orden los puntos de $Q$.
La primera fila usa solo las $n$ letras de $T$.
Para una fila cualquiera las parejas reales unen a cada vecino anterior
con una letra distinta de $T$.
Podemos elegir sus posiciones entre las $n$ letras de $T$
porque tienen el mismo peso y podemos permutarlas en cada fila.

Al pasar de la fila de $q_j$ a la de $q_{j+1}$, abra las parejas
que no sigan siendo requeridas por el mismo punto anterior de $Q$.
Todas las demás parejas de puntos anteriores permanecen en sus lugares.
No hay ningún punto de $Q$ anterior a $q_j$ que deba pasar
de estar suelto a estar emparejado, por la hipótesis.
Si $q_j$ debe ir emparejado en la nueva fila,
elija una letra de $T$ libre y sustitúyala por la pareja con $q_j$.
Hay lugar porque los vecinos anteriores de $q_{j+1}$ son a lo sumo $n$.
En otro caso inserte $q_j$ suelto en un extremo.

Cada corte previo se mantiene o avanza el peso de $q_j$.
Las ventanas permiten pegar las losas con las escaleras de las palabras sucesivas,
como en [Centros alternados](CENTROS_ALTERNADOS.md), §3.
Esto da la serie por borrado y contracción y la pureza por los grados de las esquinas.
Todas las cajas de grado máximo tienen anchuras de perfiles fijos.
En efecto, los sitios de $T$ se trasladan en la suma de los pesos de $Q$,
y cada corte propio de una fila asigna todos los puntos de las filas
desde ella hasta el final a la tercera coordenada.
Las dos primeras son las cantidades y los puntos a ambos lados del corte.

**Necesidad para las ventanas.**
Si falla la condición, para ciertos $i<j<m$ la letra $q_i$
está suelta en la fila de $q_j$ pero debe ir emparejada en la de $q_{j+1}$.
Ponga $a=2$, $w_{q_j}=1$ y dé a los puntos anteriores pesos
$2(n+1)$ por potencias distintas de dos.
Elija cualquier peso positivo para los restantes.
Un corte viejo es par y su nuevo testigo debe ser él o él más uno.
Al borrar la letra $q_j$ del testigo nuevo se obtiene exactamente
el corte viejo, por paridad, aun si dicha letra forma parte de una pareja.
Esa masa determina unívocamente el subconjunto de puntos anteriores
y la cantidad de letras de $T$.
Use ahora los dos cortes viejos que rodean la letra suelta $q_i$.
Esto incluye el corte cero o el total si está en un extremo,
con el correspondiente extremo nuevo como testigo.
Entre los dos cortes nuevos correspondientes se encuentra $q_i$ pero ninguna letra de $T$,
imposible si está en pareja.
Esto demuestra CPCOX3. $\square$

**Ejemplo.** En Fano tome una recta como $T$ y su complemento como $Q$.
El grafo es completo, luego existe una familia válida con cuatro pesos individuales
y un quinto peso común de la recta.
La versión con siete pesos individuales no admite una sola familia válida,
por la Proposición 4.2 de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md).

## 6. El cardinal en la geometría uniforme

**Teorema candidato CPCOX4.**
Suponga que $N$ es uniforme, de rango $r$ cualquiera del §1.
La familia es válida si y solo si pasa la prueba A y
$$
                        |\mathcal F|=\binom{n+m-1}{r-1}.
$$
Así se elimina la prueba B en este caso.

En cualquier rango, una familia que pasa A tiene sitios distintos
para pesos positivos. Dos perfiles distintos solo en las cantidades de $T$
dan anchuras distintas. Para dos que difieren en el color de $p$,
una coincidencia de sitios dejaría una caja de cruce cuyas anchuras suman
más que la masa con $p$ borrado, contradicción.

A pesos uno, el certificado del uniforme usa todas las composiciones positivas
de $n+m$ en $r$ partes como sitios. En efecto, el dual es el uniforme
de rango $n+m-r$ sobre $n+m$ puntos.
El coeficiente de su vector $h$ en grado $j\le n+m-r$
es $\binom{r-1+j}{r-1}$, pues en la fórmula de independencia
hasta ese grado se pueden incluir todos los subconjuntos,
obteniendo la serie de $(1-t)^{-r}$.
Queda probado el cardinal necesario.
Recíprocamente, con ese cardinal y A se tienen todas las composiciones positivas
a pesos uno, por el número de sitios distintos.

Al borrar un punto $p$ de $Q$, quite su asignación,
descarte los perfiles que pierden un color y suprima repeticiones.
Esta operación conserva la prueba A para cada otro punto.
En efecto se puede hacer tender a cero el peso de $p$ en la identidad multiafín
de §2, obteniendo la misma identidad para la nueva familia.
La fórmula (4) con $x_p=1$ da exactamente su numerador.

Sea $v$ una composición positiva de $n+m-1$ en $r$ partes.
Para cada $i$ existe un perfil de anchuras $v+e_i$ a pesos uno.
Si $p$ tiene color $j$ en el perfil de índice $i$,
entonces lo tiene también en el perfil de índice $j$.
De lo contrario, al variar $p$, los dos cilindros respectivos se cruzarían
en una caja que alcanza $v$ en todos los ejes y $v_j+1$ en el eje $j$.
Esto es imposible por (1), dado que la masa tras el borrado es $|v|$.
Por tanto $v$ aparece en el borrado.
Se puede iterar el argumento mientras haya composiciones positivas.
Si dejan de existir no queda sitio de ningún perfil sobreyectivo,
como se deduce de (5) para soportes que no generan.

Así, para cada subconjunto de $Q$ que se conserva con peso uno,
dando peso cero al resto y uno a todo $T$, se obtiene la serie del uniforme
en esa restricción o la nula si no genera.
En particular, para cada $0<t<1$ y $z=t$, los dos numeradores del §2
coinciden en la cuadrícula $x_p\in\{1,t\}$.
Al ser multiafines en esas variables son idénticos para ese $z$.
Variando $t$ se obtiene la igualdad completa. $\square$

## 7. Controles

El [programa](cilindros_por_color.py) requiere Python 3.10 o posterior
con aserciones activas. Véase el [registro](cilindros_por_color.log).

~~~sh
python3 -B cilindros_por_color.py | diff - cilindros_por_color.log
~~~

Para el uniforme de rango tres con cuatro puntos se probaron
todas las familias de cardinal tres con dos letras comunes y dos individuales
o con tres comunes y una individual.
De las 1414 familias, 52 pasaron ambas pruebas y 48 pasaron solo B.
Se añadieron 80 ensayos aleatorios de rango cuatro con cinco puntos
y una familia de ese rango dada por los cortes de una palabra,
que pasó ambas pruebas.
El ensayo de A usó la cota (3) y se detuvo al primer fallo en cada familia.
En las que pasaron se hicieron 192 comprobaciones de cardinal en restricciones,
incluidas las que no generan.
Se contrastó además la serie con la unión de cajas de cortes del uniforme
en dos vectores de pesos por familia aceptada.

En CPCOX3 se construyeron perfiles para dieciséis grafos de intervalos,
incluido Fano con su recta de peso común.
Para verificar A se usó una prueba suficiente más directa en esos ejemplos.
En la coordenada del mínimo del cruce se pidió al testigo dominar
una de las dos formas lineales completas y se comprobó la dominación
coeficiente por coeficiente en los tres ejes.
Hubo 7893 comprobaciones de cruces, con sus dos uniones cada una.
Se verificó la compatibilidad por parejas y se ensayó B en todos
los subconjuntos de $Q$, sumando las cajas por una cuadrícula finita con colas.
Se incorporaron las rectas reales de las ternas mediante rondas
de emparejamientos disjuntas en aristas.
