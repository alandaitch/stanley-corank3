# Muchos pares y hasta una sola terna por centro

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos las hipótesis geométricas de [TERNAS_PROPORCIONALES](TERNAS_PROPORCIONALES.md), abreviada TP. En una recta completa los centros tienen pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo. Toda otra recta contiene a lo sumo tres exteriores. Un centro tiene perfil $(t,s)$ si sus rayos de tres exteriores son $t$ y sus rayos de dos o tres exteriores suman $s$.

**Teorema.** Para cada $\eta>0$ existe $n_0(\eta)$ tal que, si $n\ge n_0(\eta)$ y cada centro con $t>0$ y $s\ge2$ cumple
$$
 s\ge\eta n,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

Se admiten los centros binarios y los de perfil $(1,1)$ sin límite. La cota inferior se puede alcanzar casi enteramente con pares. La prueba es a mano y no calcula el umbral.

## 2. Modificación del lema de bandas

Usamos la notación de [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md), abreviada BR. Probaremos su lema bajo las siguientes modificaciones.

- En cada columna pedimos $1\le t_i\le s_i$, $2s_i+t_i\le n$ y $s_i\ge\eta n$.
- Para todas las filas pedimos $k_r\le2p\lambda$ en vez de $k_r\le2p$.

El resto de las hipótesis es el de BR. La segunda modificación permite respetar la capacidad de las filas finales cuando muchas columnas tienen pocas ternas.

Suprimamos el índice de una columna. Sean $\tau=t/n$, $\sigma=s/n$ y $\mu=2\tau+\sigma$. El intervalo posible satisface
$$
 \eta\le\mu\le1,\qquad 2\mu-1\le3\tau .
$$
Usamos las mismas fórmulas de BR, §2, con $q=\mu v$. En particular
$$
 U=\frac{((2\mu-1)^+)^2}{4\mu},\quad
 W=\mu/2,\quad \theta=\frac{\tau-U}{W-U},
$$
$$
 f=(1-\theta)(2q-1)^++\theta q,\qquad
 a=f/q,\qquad d=(q-f)/(1-q).
$$
Las cantidades $a,d$ son los residuos sobre las bases uno y cero respectivamente.

Se tiene $U\le3\tau/4$ porque $(2\mu-1)^+/(4\mu)\le1/4$. Además $W-\tau=\sigma/2\ge\eta/2$. Por tanto $\theta$ está entre dos múltiplos positivos de $\tau$ que solo dependen de $\eta$ y $1-\theta$ está separado de cero. También $a$ está entre dos tales múltiplos de $\tau$. En efecto, el término $(2q-1)^+/q$ está acotado por $6\tau$ y $a\ge\theta$.

En cualquier intervalo compacto interior de $v$ se mantienen separados de cero $1-a,d,1-d$, incluso al admitir $\tau=0$ por continuidad. Para verificarlo, con $\tau>0$ se usa la combinación estricta de BR. Si $\tau=0$, entonces $\mu\le1/2$ y $q<1/2$, de modo que $a=0$ y $d=q/(1-q)$ está estrictamente entre cero y uno. En el intervalo central $I=[1/4,3/8]$ todas estas separaciones dependen solo de $\eta$.

## 3. La última banda y los desplazamientos

Conservamos la partición y la regla de turnos de BR, §3, en todas las bandas interiores. Usamos $\epsilon<1/20$. La banda inicial tiene bases cero. En la última, cada columna con $\mu_i>3/4$ usa base uno. Las restantes conservan la base de su última banda interior.

En una columna de base uno de la banda final permitiremos en la solución fraccional un residuo hasta
$$
 w_i=\min(1,20\tau_i).
$$
Las de base cero admitirán todo el intervalo de cero a uno. Sea $D'$ el conjunto de bases uno de la banda final. Queremos
$$
 |D'|\le k_r\le p+\sum_{i\in D'}w_i
 \tag{1}
$$
en toda fila ordinaria de esa banda.

Al elegir los desplazamientos aleatorios de BR, pedimos las mismas concentraciones de §3. Añadimos controles de proporción de bases uno en cada banda interior sobre las subfamilias $\mu_i\le3/4$ y $\tau_i\ge\epsilon/12$. Aquí siempre dividimos por $p$ y estimamos las sumas correspondientes de probabilidades individuales divididas por $p$. Las mismas cotas de varianza dan errores $o(1)$ con probabilidad tendiente a uno.

Para la primera desigualdad de (1), la contribución individual esperada a $|D'|$ es uno si $\mu_i>3/4$ y, en otro caso, $\mu_i(1-\epsilon)+O(1/M+1/R)$ con $M,R$ de BR. En ambos casos es menor que $2\mu_i(1-\epsilon)$ con margen uniforme al tomar $M,R$ grandes. Así la primera desigualdad se sigue de las concentraciones y la aproximación de $k_r/p$.

Para la segunda pedimos
$$
 \sum_{\substack{i\in D'\\\mu_i\le3/4}}w_i
 \ \ge\ \sum_{\mu_i\le3/4}(2\mu_i-1).
 \tag{2}
$$
Las demás columnas están en $D'$ con $w_i=1$ y $2\mu_i-1\le1$. Así (2) alcanza por la nueva hipótesis $k_r\le2p\lambda$.

La probabilidad de (2) está separada de cero. La probabilidad $p_i$ de entrar en $D'$ para $\mu_i\le3/4$ es al menos $0.95\mu_i-O(1/M+1/R)$. Para $M,R$ suficientemente grandes
$$
 p_iw_i-(2\mu_i-1)\ge w_i/10 .
$$
En efecto, si $\mu_i\le 2/5$ ya basta $1-2\mu_i\ge1/5$. Si $\mu_i>2/5$ y $w_i<1$, usamos $p_i>0.35$ y $2\mu_i-1\le3w_i/20$. Para $w_i=1$ y $\mu_i\le3/4$ sirve $1-1.05\mu_i>1/5$ antes del error. Por tanto, descontado el objetivo de (2), la esperanza es al menos un décimo de la suma de esos $w_i$. Si el objetivo es positivo, el exceso nunca supera esa suma. Si no es positivo, (2) es automática. Podemos cumplir (2) junto con todos los controles de concentración.

## 4. Bordes y filas ordinarias

En la banda inicial usamos el promedio $k_r/p$ en cada entrada. En la final usamos (1). Interpolamos en cada fila con un coeficiente común entre la fila de bases y la fila máxima permitida, cuyas entradas son $1+w_i$ en $D'$ y uno en el resto.

En las bandas interiores usamos los valores iniciales de BR. El ajuste para dar la suma de fila exacta se reparte por igual **solo entre las posiciones de base cero**. Hay al menos $\epsilon p/2$ de ellas desde cierto índice porque $v\le1-\epsilon$ y $\lambda\le1$. Al tomar $M,R$ grandes después de fijar $\epsilon$, el cambio por entrada puede hacerse tan pequeño como se quiera por las concentraciones. En las bases cero ambos márgenes están separados de cero por §2. En $I$ conservamos por lo menos la mitad de las separaciones de §2.

En las filas de borde imponemos además que ninguna columna con $\tau_i<\epsilon/12$ reciba un dos. Si $D_-,D_+$ son los conjuntos de bases uno vecinas, el intervalo de sumas enteras posibles es ahora
$$
 \left[|D_-\cup D_+|,\ p+
 \#\{i\in D_-\cap D_+:\tau_i\ge\epsilon/12\}\right].
$$
La cota inferior se verifica como en BR en el primer borde y los interiores. En el último, $D_-\subset D_+=D'$ y vale la misma comparación de §3 para la primera desigualdad de (1), por el margen uniforme.

Para la cota superior del primer borde basta $k_r\le p$. En los demás, salvo errores $O(1/M+1/R)+o(1)$ después de dividir por $p$, el extremo superior es la media de
$$
 1+\mu_i v_j\mathbf1_{\tau_i\ge\epsilon/12}.
$$
Esto se sigue de los controles adicionales y del cambio de pocas bases en las transiciones interiores. En el último borde basta usar $D_-\subset D_+$. Cuando $\tau_i<\epsilon/12$, tenemos $2\mu_i v_j\le(1+3\tau_i)(1-\epsilon)\le1-3\epsilon/4$. En los demás casos $2\mu_i v_j\le1+\mu_i v_j-\epsilon$. Así hay margen. Elegimos una fila entera en cada borde y la repetimos en su intervalo como en BR.

## 5. Correcciones relativas

Las sumas de dosis de ceros de BR, §5, tienen error por columna a lo sumo $\rho n$. Ahora las sumas de dosis de dos tienen error a lo sumo $\rho\tau_i n$, donde $\rho$ se puede hacer tan pequeño como se quiera en función de $\eta$.

Justificamos la segunda estimación. Las contribuciones ideales a los doses en la columna son $f_i\le C_\eta\tau_i$, y las reales en las bandas extremas son a lo sumo $20\tau_i$ por entrada. Esto da error relativo $O_\eta(\epsilon)$. En el interior, los errores de redondeo de $l_i$ y de las longitudes relativas de las bandas se multiplican por $a_i=O_\eta(\tau_i)$. No hubo ajuste de fila en base uno. La aproximación por puntos medios es uniforme incluso después de dividir $f_i$ por $\tau_i$. Para $\tau_i<\epsilon/12$ se anula el término $(2q_i-1)^+$ en el interior y $\theta_i/\tau_i$ está acotado. Para $\tau_i\ge\epsilon/12$ basta la cota Lipschitz de BR multiplicada por $12/\epsilon$. En las filas repetidas las columnas del primer grupo no aportan doses y en las restantes el coste relativo es $O(bN/(\epsilon n))$. Para los ceros basta la prueba de BR con el ajuste de filas de §4. Primero bajamos $\epsilon$, luego tomamos $M,R$ suficientemente grandes y por último $n,p$ grandes.

En las filas ordinarias de $I$, cada columna tiene al menos $c_\eta n$ posiciones de cada base como en BR. Corregimos su defecto de doses por igual en sus posiciones de base uno. Cada cambio es a lo sumo $\rho\tau_i/c_\eta$. Es admisible por las cotas de §2. Los ceros se corrigen en las posiciones de base cero como en BR. Las transferencias entre filas para recuperar sus sumas usan solo bases cero comunes. En esas posiciones hay holgura uniforme. Podemos aplicar literalmente las cotas de BR, §5, tomando $\rho$ suficientemente pequeño. Las correcciones se mantienen constantes dentro de cada banda ordinaria para cada columna.

En cada banda ordinaria las filas son un vector fijo más un escalar de fila por un vector fijo. En el interior el segundo vector indica las bases cero. En la banda final tiene entradas $w_i$ donde la base es uno y uno en las restantes. En la inicial podemos usar todos unos. En todos los casos los escalares tienen valor absoluto a lo sumo uno, y los vectores tienen entradas de valor absoluto a lo sumo tres. Hay además una fila por intervalo de borde. Basta aplicar el orden de [TRES_BANDAS_DENSAS, §7](TRES_BANDAS_DENSAS.md) en dimensión a lo sumo $3N$, centrando los vectores y dividiéndolos por seis. El error de prefijo respecto de la media es a lo sumo $12(6N+1)$. El valor $b=1000(N+1)$ de BR sigue dando más del doble de ese error en $b/3$. El flujo y la suavización de BR, §6, quedan sin cambios. El tope $w_i$ se usó solo para elegir la tabla fraccional. Queda probado el lema modificado.

## 6. Las sumas de fila del teorema

Seguimos TP. En una sucesión de fallos la cantidad $p_0$ de centros grandes satisface
$$
 n/4-O(1)\le p_0\le n/(2\eta).
$$
En las situaciones de TP, §3, elegimos las constantes adaptadas al lema modificado. En la construcción de $k$ cambiamos el recorte a $\lfloor2p\lambda\rfloor$. Afecta solo a $O(1)$ filas por $cf_r=2p\lambda r/n+O(1)$ y porque $p\lambda$ es de orden $n$. En las estimaciones para el aumento en el intervalo interior basta usar $c\ge\eta/3$ en lugar de $c\ge\eta$. Se aplica el nuevo lema y se completa igual la tabla.

En el caso restante $F_0<Cn$ y $\lim\lambda_0<1$. Usamos los mismos tramos extremos de TP, §4.1, y los mismos instantes de borde. Solo hacen falta precauciones para los bloques laterales. El límite de $\lambda_0$ permite elegir $\xi>0$ tal que una proporción positiva de los grandes cumple
$$
 \mu_i=(2t_i+s_i)/n\le1-\xi .
$$
En esa subfamilia elegimos primero una clase $T_0\le t_i<2T_0$ con $T_0$ potencia de dos. La más poblada tiene al menos una constante por $n/\log n$ centros. Dentro de ella hacemos la selección por celdas de TP, §4.2. Hay una celda de cardinal creciente. Tras pasar a una subsucesión podemos seleccionar $2M_*$ centros para los dos bloques con límites comunes
$$
 t_i/n\to\tau,\qquad (t_i+s_i)/n\to x,\qquad 0\le\tau<x<1 .
$$
Se elige $M_*$ constante suficientemente grande después de conocer los límites. El caso $\tau=0$ requiere otra segunda lista.

Si $\tau>0$, usamos las dos listas de TP, §4.3, de $M_*$ saltos cada una por bloque. Si $\tau=0$, elegimos $0<\omega<x$ tan pequeño que $\omega<1-\max_j v_j$. Así todos los instantes prescritos están en la primera lista, cuyos $M_*$ saltos se eligen como en TP. La fila de transición sigue siendo $d_*=\lfloor n(1-\omega)\rfloor$.

Para la segunda lista de cada bloque en este último caso fijamos un entero $a>2C+5$. Elegimos $M_*$ mucho mayor que $a$. Sea $T'$ la suma de los $t_i$ del bloque. Tenemos $M_*\le T'=o(n)$ y cada $t_i\le2T'/M_*$. Usamos $a$ longitudes distintas positivas de suma $T'$ a distancia acotada de $T'/a$, evitando las longitudes ya elegidas. Para precisar la cuenta, las longitudes de las primeras listas están por encima de $\omega n$. Las prohibidas cerca de $T'/a$ se reducen por tanto a las de los tramos extremos y, para el segundo bloque, a las $a$ de la otra segunda lista. Su cantidad está acotada solo en función de $C,a$. Elegimos $a-2$ enteros próximos evitando los prohibidos. Para los otros dos queda una suma $2T'/a+O_{C,a}(1)$. Podemos elegir uno cerca de $T'/a$ evitando también las opciones que darían al otro un valor prohibido o repetido. Todos quedan a distancia $O_{C,a}(1)$ de $T'/a$. Al fijar $M_*$ suficientemente grande son positivos y superan $2T'/M_*$. Ocurren después de $d_*$ y mayorizan las cargas $t_i$.

La combinación de las tablas binarias de TP, §5, solo pide que la **primera** tabla sea toda de unos en $d_*$. Por tanto sigue funcionando con $a$ saltos en la segunda.

## 7. El tope final

Para la parte central se mantienen $A_r=Q_r+L_r$ y $k_r=r-Q_r-L_r-D_r-G_r$ de TP, §5. Se preservan los incrementos pedidos, la no negatividad, los intervalos de borde y la aproximación lineal. Verificamos el nuevo tope $k_r\le2p\lambda$ para todas las filas.

Los saltos de los dos bloques son disjuntos entre sí y de los dos tramos extremos. Por tanto $r-L_r-D_r$ es no decreciente. Así
$$
 k_r\le n-1-L_{n-1}-D_{n-1}.
$$
Sea $E_*$ el coste de los $2M_*$ centros de los bloques. Entonces
$$
 2p\lambda=n-1-2(F_0+E_*)/n .
$$
Si $\tau>0$, los bloques tienen $4M_*$ saltos en total. Como $E_*\le2M_*(1-\xi)n$ y $F_0<Cn$, alcanza elegir $4M_*\xi>2C$.

Si $\tau=0$, tenemos $2M_*+2a$ saltos. En esos centros $\mu_i\le(1+3t_i/n)/2=1/2+o(1)$, por lo que $2E_*/n\le2M_*+o(1)$ con $M_*$ fijo. Ahora basta $2a>2C+1$. Esto prueba el tope.

Aplicamos el lema modificado, unimos los bloques, hacemos las fusiones y reinsertamos la cadena de perfil $(1,1)$ como en TP. Se descarta la sucesión de fallos. $\square$

**Límite.** El primer intento aplicaba las mismas correcciones absolutas de BR a todas las dosis. Una columna con una sola terna no tolera perder un número fijo de doses en los bordes. La corrección relativa y la prohibición de esos doses resuelven esa dificultad. Si también $s/n$ tiende a cero, los turnos de una cantidad fija de bandas pueden no dar ni una sola banda de base uno a esa columna.

[Revisión independiente](REVISION_PARES_PROPORCIONALES.md).
