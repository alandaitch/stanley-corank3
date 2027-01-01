# Varias marcas con secantes y una cota sobre los pesos menores

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Marcamos un conjunto $T$ de rango tres con $r$ puntos. Cada marcado $v$ tiene peso entero positivo $a_v$. Los $n$ puntos restantes son ordinarios de peso entero positivo común $w$. Definimos
$$
 A=\sum_{v\in T}a_v,\qquad B=\max_{v\in T}a_v .
$$
Llamamos secantes a las rectas que contienen dos o más marcas y al menos un ordinario. Sea $S$ la suma de las cantidades de ordinarios de esas secantes, contando con repetición. Sea $K$ el máximo número de ordinarios en cualquier recta.

**Teorema.** Fijemos $r$. En una sucesión con $n\to\infty$ suponemos
$$
 A-B\le w,\qquad K=o(n),\qquad SK=o(n).
 \tag{1}
$$
Para la restricción a $T$ suponemos dado un ideal puro de la serie del dual de su expansión. Pedimos que su proyección en $x,y$ quepa en la escalera de algún orden de los pesos individuales que empiece por un máximo. Entonces vale Stanley para el dual de la expansión de $N$ desde cierto índice. La prueba es a mano y es uniforme en los pesos.

En particular, la hipótesis sobre la restricción se cumple para **cuatro marcas cualesquiera de rango tres**. En cuatro puntos hay a lo sumo una recta de tamaño mayor que dos. Sirve [EXTENSION_CENTROS, §3](EXTENSION_CENTROS.md) para cualquier orden. Si las cuatro marcas están alineadas ya se tiene [CENTROS_FIJOS](CENTROS_FIJOS.md), sin cotas sobre los pesos.

Como $S\le\binom r2 K$, basta $K=o(\sqrt n)$ para las dos últimas condiciones de (1). Se admite también $K=o(n)$ y un número acotado de ordinarios en cada secante. No se exige que las secantes sean disjuntas ni que haya una sola. La marca de peso máximo puede pesar arbitrariamente más que cada ordinario.

## 2. El balance por líneas

Construimos una pila sobre $z$ con $n$ pisos de espesor $w$ y masa $A+(n-s)w$ en el piso $s$. Tomamos un orden de las marcas como en §1 y llamamos $a$ a la primera marca. La unidad de masa ordinaria es $w$.

Un piso se da por una composición de esa masa. Cada corte propio $l$ da el rectángulo $x<l$, $y<A+(n-s)w-l$. Para cada corte propio $l$ nuevo necesitamos un corte anterior en $[l,l+w]$. El último piso será exactamente la composición prescrita sobre $T$. Encima se pega el ideal de la restricción trasladado $nw$ en $z$.

Usamos las siguientes frecuencias entre todos los pisos.

- Por cada secante con conjunto de marcas $C$ y $g$ ordinarios se hace una parte de cada tamaño
$$
 \sum_{v\in C}a_v+jw,\qquad 0\le j<g .
$$
- Por cada recta con una única marca $v$ y $g$ ordinarios se hace una parte de tamaño $a_v+jw$ por cada $0\le j<g$.
- Por cada recta que evita las marcas, llamada restante, con $g$ puntos se hacen las partes $2w,3w,\ldots,(g-1)w$. El resto se completa con unidades.

En efecto, al borrar ordinarios reales hasta llegar a $T$, sobre cada recta se recorren precisamente los ordinarios que van quedando en ella. Al no haber marcas el cero se omite. Las cantidades de unidades quedan fijadas por masa. Los pisos reales tienen la serie requerida por borrado y contracción, sumando al final la pieza trasladada de $T$. La serie de los pisos de espesor común solo depende de las frecuencias globales de las partes por la [fórmula de las escaleras](../../avances-2026-11-28/estrategia/PROPUESTA.md). El balance vale incluso si varias frecuencias coinciden por sus pesos. La ventana y la hipótesis sobre la proyección dan cierre por divisores. Cada esquina al final de un espesor tiene grado $A+nw-3$. Los maximales de la pieza trasladada también. Siempre hay dos o más partes, porque ninguna recta contiene todas las marcas.

## 3. El tramo de secantes

Para una secante de $g$ ordinarios hacemos $g$ pisos consecutivos con su parte de índices $j=g-1,\ldots,0$. Detrás o delante ponemos los pesos individuales de las marcas que no pertenecen a esa secante. Elegimos el orden para que el primer bloque contenga a $a$. Todas las partes de marcas van antes de cualquier parte ordinaria. Conservamos el orden dentro de cada tramo. Hacemos un tramo por secante, en cualquier orden. Son $S$ pisos en total. Aunque dos secantes compartan un ordinario, usamos posiciones distintas para sus listas.

En una transición interna todos los cortes dentro de la zona de marcas quedan quietos o se mueven $w$ a la izquierda. Entre tramos, el piso anterior terminó con índice cero, así que esa zona tenía masa $A$. Dejaremos a su derecha al menos $rK$ unidades sueltas. Cada corte nuevo de la zona de marcas mide
$$
 b+jw,\qquad B\le b\le A,\quad 0\le j\le K .
$$
Sirve el corte anterior $A+jw$, por (1). Esta misma cuenta permite pasar a una lista de marcas individuales sin incrementos. Más adelante permitirá iniciar simultáneamente una torre por marca con la misma primera marca $a$. Entonces el índice acumulado $j$ puede ser de hasta $rK$.

Pasamos, como en las pruebas por sucesiones, a subsucesiones de una sucesión de fallos. Sea $e$ la cantidad de restantes. Se tiene
$$
 S=o(n/K),\qquad S=o(\sqrt n).
$$
La segunda relación se sigue de $S=O_r(K)$ y (1). Si $S=0$ usamos el prefijo vacío. Si $S>0$ y $nS=o(e)$, completamos los primeros $S$ pisos con unidades después de las partes de marcas. Los cortes ordinarios del piso nuevo se apoyan exactamente o con un desplazamiento de $w$ en el anterior, porque la zona de marcas baja $w$ dentro de un tramo y al cambiar de tramo su masa no disminuye. Al final las marcas suman $A$ y el resto son unidades. Esto incluye el caso $e=\Theta(n^2)$.

En §4 tratamos el coste de esos primeros pisos cuando no alcanza esta estimación. Llamaremos $t$ a la longitud final del prefijo, incluidos los posibles pisos añadidos.

## 4. Cómo llenar el prefijo con pocas unidades

Supongamos $S>0$ y $e=O(nS)$. Entonces $e=o(n^2)$. Ponemos $x=\sqrt e$. Se cumplen
$$
 x\to\infty,\qquad K=O(x),\qquad x=o(n),\qquad n\le (1+o(1))e.
 \tag{2}
$$
En efecto, desde los puntos exteriores a una recta de tamaño ordinario $K$ se pierden a lo sumo $r$ pares por punto hacia esa recta al exigir que las rectas usadas sean restantes distintas de ella. Por la misma cuenta de Cauchy de [TRIANGULO_DISPERSO, §2](TRIANGULO_DISPERSO.md), $(K-r)^2(n-K)\le en$ si $K\ge r$. La cota $K=o(n)$ da la de $K$ en (2). Un máximo acotado es imposible pues las $e+O_r(n)$ rectas con ordinarios no cubrirían todos los pares.

Escribimos $\gamma_j$ para el número de restantes de tamaño al menos $j+1$. Para $j=o(n/x)$ se cumple
$$
 \gamma_j\ge(1-o(1))n .
 \tag{3}
$$
Es (3) de [PREFIJO_TRIANGULO](PREFIJO_TRIANGULO.md). La prueba solo usa que las rectas por marcas cubren $O(Kn)$ pares, aquí $O_r(Kn)$. Esto da la última desigualdad de (2). Las cuentas (2) y (3) valen siempre que $e=o(n^2)$ bajo (1).

Tomamos enteros $h,D$ con
$$
 \sqrt S=o(h),\qquad h=o(D),\qquad D=o(n/x)
$$
y con $D$ potencia de dos. Es posible pues $n/x$ es al menos una constante por $\sqrt{n/S}$ y $S=o(\sqrt n)$. Así $D=o(n/K)$ y $D=o(x)$ por (2). En particular $D^2=o(n)$.

### El tramo fijo

En cada piso del prefijo inicial, después de las marcas y algunas unidades, reservamos un intervalo fijo, medido en unidades ordinarias respecto del origen $A$. Tiene extremos de índices
$$
 L=(r+2)K,\qquad n-S .
$$
Hay espacio pues $K=o(n)$ y $S=o(n)$. Las partes de marcas terminan a más tardar en $A+Kw$, de modo que todavía quedan al menos $rK$ unidades sueltas antes de ese intervalo. Dentro del intervalo fijo hacemos en todos los pisos la misma composición de anchos enteros en unidades de $w$. Cada ancho está entre uno y $h$ y aparece $O(n/h^2)$ veces por piso. Basta repetir cíclicamente $1,\ldots,h$ y truncar el último bloque adonde haga falta. Completamos con unidades sueltas a ambos lados.

Todos los cortes del intervalo conservan su posición. Los anteriores a él usan §3. Los posteriores conservan su índice o se suprimen cuando disminuye la masa. Esto verifica la ventana. En todo el tramo hay
$$
 O_r(KS)+O(S^2)+O(nS/h^2)=o(n)
$$
unidades sueltas. Cada otro tamaño ordinario aparece $O(nS/h^2)=o(n)$ veces.

### El final del prefijo

El piso $S$ tiene una zona inicial de marcas de masa $A$, luego $L$ unidades y después el intervalo de anchos de a lo sumo $h$. Añadimos pisos con todas las marcas individuales en el orden de §1, sin incrementos, y siempre las $L$ unidades. En el primer paso tras los tramos se aplica §3 para abrir el último grupo. Sobre el intervalo posterior aplicamos [PREFIJO_TRIANGULO, §§4.4 y 4.5](PREFIJO_TRIANGULO.md), midiendo anchos en unidades. Allí se usa una masa inicial $M$, aquí $M=n-S-L\sim n$, y un ancho inicial máximo, aquí $h=o(D)$.

Recordamos el resultado de esas operaciones. Se ajustan los cortes en $O(D)$ pasos para tener tramos de tamaño $D$ entre dos de tamaño $D-1$. Se dividen los tramos interiores simultáneamente por mitades hasta llegar a parejas y los extremos se acortan en una unidad por paso. Todas las ventanas permanecen en el intervalo, con el origen y el extremo desplazados como lo pide su masa. El último piso tiene anchos de a lo sumo dos, con unidades en sus extremos. La cuenta de los dos apartados da a lo sumo $3n/4+o(n)$ unidades y, en cada tamaño mayor, a lo sumo $5n/8+o(n)$ apariciones. El coste de las $L$ unidades extra es $O_r(KD)=o(n)$. El máximo de los tamaños ordinarios es $O(D)=o(x)$.

Así, en todos los regímenes con $e=o(n^2)$ tenemos un prefijo con
$$
 t=o(n/K),\qquad U\le(1-\eta)e,\qquad c_j\le(1-\eta)\gamma_j\quad(j\ge2),
 \tag{4}
$$
para una constante $\eta>0$. Aquí $U$ cuenta las unidades sueltas y $c_j$ las partes ordinarias de tamaño exacto $j$ en el prefijo. Si $c_j>0$, se tiene $j=o(x)$ y $\gamma_j/K\to\infty$ uniformemente, por (3). Cuando solo hicimos tramos de secantes con unidades valen las mismas condiciones con $t=S$.

### Entrada a las torres

Ordenamos las torres de la continuación como en §1, antes de todas las partes ordinarias de su primer piso. Ya se verificaron los cortes de la zona de marcas por §3. Los cortes propios restantes son de la forma $A+jw$ y tienen testigo en $A+jw$ o $A+(j+1)w$ porque la zona ordinaria final del prefijo solo tiene unidades y parejas. Si $t=0$ no hay transición que verificar.

## 5. Las listas de la continuación

**Lema de continuación en orden prescrito.** Para §§5 a 7 alcanza con tener $r$ fijo, $K=o(n)$ y un prefijo de longitud $t=o(n/K)$ que use todas las partes de secantes, $t-S_v$ entradas de índice cero de cada marca $v$ y ninguna entrada positiva de las rectas con una sola marca. Si $e=o(n^2)$ se piden (4) y las dos condiciones que la siguen sobre los tamaños usados. Si $e=\Theta(n^2)$ se pide $t=o(\sqrt n)$ y que no se hayan hecho partes ordinarias de tamaño mayor que uno. En este último caso $U\le nt=o(e)$.

En estas condiciones se puede construir la continuación con las frecuencias faltantes, la ventana interior y **cualquier orden prescrito de las torres**. En su primer piso todas las torres van antes de las demás partes y cada incremento es el máximo de su lista. Al final solo quedan los pesos propios en ese orden. La construcción no requiere $A-B\le w$. Quien use el lema debe verificar el paso al primer piso de la continuación y la proyección para el pegado final. En la prueba del teorema esas condiciones se verifican en §§1 a 4.

Ponemos $k=n-t\sim n$ y numeramos desde uno los pisos posteriores. En el piso local $s$ habrá una parte $a_v+j_s(v)w$ por marca y partes ordinarias hasta reunir $A+(k-s)w$.

Sea $S_v$ el número de ordinarios en las secantes que contienen la marca $v$. Las demás rectas por $v$ con ordinarios los reparten en grupos de tamaños $g$ que suman $n-S_v$. La lista de la torre es la unión de los intervalos $0,\ldots,g-1$, quitando $t-S_v$ ceros que ya se usaron en el prefijo. Hay suficientes, pues hay al menos $(n-S_v)/K$ grupos y $t=o(n/K)$. Se ordena de forma no creciente. La lista de $k$ valores desciende a lo sumo una unidad por paso y termina en cero. Para $i\ge1$ los números
$$
 z_i(v)=\sum_g(g-i)^+
$$
dan las posiciones de sus descensos mientras son positivos, y
$$
 k-z_1(v)\ge(n-S_v)/K+S_v-t\longrightarrow\infty .
 \tag{5}
$$

Las demandas ordinarias para el resto de la pila son
$$
 E_i=D_i-\sum_{j>i}c_j,\qquad
 D_i=\sum_{M\text{ restante}}(|M|-1-i)^+ .
$$
Necesitamos exactamente $E_i$ partes ordinarias de tamaño al menos $i+1$ en unidades, para cada $i\ge1$. En el caso $e=\Theta(n^2)$ no se descontó ninguna y ponemos $c_j=0$.

La masa del tablero posterior es $\binom k2$. El margen antes de desplazamientos sobre los pedidos de las torres y la demanda ordinaria ponderada $2E_1+\sum_{i\ge2}E_i$ es
$$
 e-U .
 \tag{6}
$$
En efecto, sobre todos los pisos hay $\binom n2$ unidades de masa además de los pesos de marcas. Por cada recta con marcas y con $g$ ordinarios, los incrementos pagados suman $\binom g2$, incluidos los de las secantes. Cada restante de tamaño $g$ usa $\binom g2-1$ unidades de masa en partes no unitarias. Quedan $e$ unidades sueltas y el prefijo usó $U$. Es la misma cuenta de pares de [MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md).

## 6. Muchas restantes

Supongamos $e=\Theta(n^2)$. Usamos [MT_COMPARABLE](MT_COMPARABLE.md). En la continuación solo intervienen torres de altura $o(n)$, de manera que no se requiere aplazar ningún inicio. Damos los ajustes de las cotas.

Sea $m=\lceil5\sqrt n\rceil$. Reservamos una cadena ordinaria de etiquetas
$$
 q_i=\min(D_i,k-3(i+1))
$$
en los niveles positivos de $D_i$, y cero en el resto. Son estrictamente decrecientes mientras positivas porque $K=o(n)$ y $k\sim n$. Los restos $D_i-q_i$ son no negativos, convexos y no crecientes. Así las partes faltantes de cada tamaño exacto tienen cantidades no crecientes.

Los restos se anulan para $i\ge m$. En efecto, para $f$ restantes activas e $I$ incidencias en ellas tenemos $I^2\le n(I+f^2)$ e $I\ge(i+2)f$. Resulta $I\le2n$ y $f\le i/10$. Por intersecciones
$$
 D_i\le n+\binom f2-(i+1)f .
$$
Para $f\ge4$ basta esta cota, pues $t=o(\sqrt n)$. Para $f<4$ usamos $D_i\le 3K=o(n)$ y, si queda demanda, $k-3(i+1)\sim n$.

En cada torre una altura $j=j_s(v)>0$ satisface $s\le z_j(v)\le n(1-j/K)$. Por tanto
$$
 \sum_v j_s(v)\le rK(k-s)/n+rKt/n .
$$
El último sumando es $o(1)$. Para $s<k$ la suma es a lo sumo $(k-s)/2$ desde cierto índice y para $s=k$ vale cero. La cadena ordinaria mide a lo sumo $(k-s)/3$ porque si su altura es $a\ge2$, entonces $s\le q_{a-1}\le k-3a$. Hay espacio para todo.

Se completa con unidades y se usan las transiciones de MT. La regla de [MT_COMPARABLE, §§5 y 6](MT_COMPARABLE.md) forma las partes faltantes en los tramos de unidades que persisten durante franjas de $\lfloor k^{3/4}\rfloor$ pisos. Las pérdidas allí son $O(k^{7/4}+k^{3/4}m^2+km)=o(n^2)$, incluyendo los redondeos y las franjas omitidas. El margen (6) es de orden $n^2$. Las condiciones necesarias son las mismas, pues hay un número fijo de torres, una sola cadena al principio y faltan solo tamaños hasta $m$. Se puede descartar el primer piso para el relleno a coste $O(n)$.

## 7. Pocas restantes

Supongamos $e=o(n^2)$ y retomemos (2) a (6). Usamos el tablero con créditos de [TRIANGULO_DISPERSO, §§3 a 5](TRIANGULO_DISPERSO.md), con estos cambios.

- No hay filas de tamaño $k$, pues el piso final no lleva masa ordinaria. Hay una de cada largo entre uno y $k-1$. Los pedidos de las torres son los $z_i(v)$ positivos desde $i=1$ sin ninguna duplicación. Es el tablero de [TORRES_DISPERSAS, §3](TORRES_DISPERSAS.md) con $d=0$.
- Hay $O_r(K)$ pedidos. Su separación en la zona de largo $O(x)$ bajo $k$ tiende a infinito dentro de cada torre porque $z_i-z_{i+1}\ge z_i/K$. Las distancias al tope tienden a infinito por (5). La prueba de bloques de TRIANGULO_DISPERSO da, para las mayores filas libres $f_0,f_1,\ldots$ hasta el último nivel de demanda, $k-f_i=O_r(i+1)$ y $f_{i-1}-f_i=O_r(1)$.
- La demanda original satisface, con $b_i=D_i-D_{i+1}=\gamma_{i+1}$,
$$
 D_i-k\le\binom{b_i}2-(i+1)b_i+t .
$$
Basta contar directamente las incidencias de las restantes activas sobre los $n$ ordinarios. Si el nivel sigue activo tras el primer pago regular, $b_i\ge f_i/K$, de modo que $t=o(b_i)$. Esto reemplaza (4) de TRIANGULO_DISPERSO por la misma cota o una mejor en la prueba de vida.
- Por (4), $E_i-E_{i+1}\ge\eta b_i$. Cuando esa diferencia se ha rebajado, $b_i/K\to\infty$ uniformemente. La prueba de vida en fronteras rebajadas usa $D_{i+1}\le Kb_i$ y controla la cantidad de pagos menores que $k$ por $O(\sqrt{K b_i})=o(b_i)$. En las fronteras no rebajadas se usa la cota de incidencias anterior. La dispersión de las salidas posteriores usa solo las demandas originales para índices de al menos $\epsilon x$ y $\epsilon>0$ fijo. Sigue siendo así porque el prefijo solo tocó tamaños $o(x)$. Se tienen $k=O(x^2)$ y $O_r(x)$ huecos y reservas. Por ello las mismas cuentas de crédito y dispersión de aquel §4 dan coste posterior $o(e)$.
- El margen inicial de (6) es al menos $\eta e$. El desplazamiento $C$ de las torres y las salidas iniciales es $O_r(K^2)$. Si $C/e$ tiende a un límite positivo, entonces $K$ es de orden $x$. En la cuenta de pares hacia una recta de tamaño $K$ se pierden a lo sumo $r$ por punto exterior y $je=o(nK)$ al omitir las restantes de tamaño a lo sumo $j$, para cada $j$ fijo. Así $\gamma_j\ge\alpha e$ para una misma $\alpha>0$ y cualquier $j$ fijo desde cierto índice, por Cauchy. Se pueden aplicar las rebajas adicionales de una cantidad fija de niveles de [TRIANGULO_DISPERSO, §5](TRIANGULO_DISPERSO.md) si $C/e$ tiende a $z\ge\eta/2$. Dan ahorro $(z-\eta/4+o(1))e$ y dejan la mitad de la cota inferior sobre diferencias.
- Cada $z_i(v)$ es una pérdida real de una unidad del incremento de la torre. Al iniciar la continuación las torres se ponen en el orden indicado antes de toda cadena ordinaria. Las unidades liberadas se marcan por corridas como en TORRES_DISPERSAS, §§5 y 6. Hay $r+1$ corridas especiales contando la primera cadena ordinaria. Al ser $r$ fijo, se recupera área de al menos $C-o(e)$ para reponer las rebajas con los rectángulos de aquella prueba. Los bloques se pueden tomar dentro de la continuación omitiendo su primer piso. En éste aún no había unidades liberadas por las cadenas. El cálculo de área perdida sigue siendo $O_r(x^{3/2})$.

Estas verificaciones permiten completar el tablero y realizar las demandas $E_i$. Las torres positivas de peso propio $a_v$ se conservan siempre. La transición de MT funciona con pesos que no sean múltiplos de $w$, pues se acorta en $w$ cada parte afectada, se deja una unidad a su derecha salvo en la última afectada y si no hay descensos se borra una unidad libre. Los cortes conservan su posición o tienen testigo anterior exactamente $w$ a la derecha.

## 8. Final y límites

En ambas ramas la última composición solo tiene los pesos de las marcas en su orden inicial por la masa $A$. Sirve el pegado de §2. Esto contradice los fallos y prueba el resultado. $\square$

Una pila que deja siempre separadas las marcas no da la parte de una secante. En cambio, después de reunirlas no se pueden abrir siempre en otro paso. Por ejemplo, si un primer bloque de dos marcas de pesos $b,c$ se abre en ese orden, el nuevo corte $b$ necesita un corte anterior en $[b,b+w]$. Si $c>w$ falla cuando el bloque anterior era la primera parte de tamaño $b+c$. En §3 el límite $A-B\le w$ evita ese problema. La otra limitación es la espera de las torres. Si una marca ajena a muchas secantes no tiene suficientes grupos, pueden faltar ceros para esperar todos los tramos del prefijo. La hipótesis $SK=o(n)$ lo asegura aquí. El argumento no resuelve todos los pesos.

[Revisión independiente](REVISION_MARCAS_LIVIANAS.md).
