# Revisión de Centros de pesos sin cota superior

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Examiné [Centros recientes](CENTROS_RECIENTES.md) en papel sin programas ni registros del autor.

## Primera ronda. Participación de las letras

Normalizo por $K$. El último centro puede tener cualquier peso porque no es letra de ninguna fila posterior. Para $m\ge1$ los pesos $W_m$ de las letras entrantes no decrecen y son al menos cinco. Los ordinarios miden a lo sumo uno y los bloques con centro $t$ miden $w(t)+v_m(t)$ con $0\le v_m(t)\le1$. Ninguno contiene dos centros. Para $w(t)\le W_m-1$ no hay zona prohibida, incluso en la igualdad. Por tanto la desigualdad estricta en $J_m$ es la apropiada.

La letra que entra está en $J_m$. Si un centro anterior se mantiene, todo centro que lo precedía desde ese borde tiene peso mayor o igual y también se mantiene. Al retirar un sufijo no se cambia ninguna suma anterior a un centro retenido. Los empates no presentan un caso distinto porque el umbral no distingue entre letras del mismo peso. Con las listas de todos los centros no se necesita retirar ninguno y el mismo razonamiento de prefijos se conserva.

Si $r=1$ solo interesa la entrada. Si se incluyen todos los anteriores, la suma sobre descartados es cero y $m+3\le r+2$. Resulta la condición del teorema a partir de la del criterio. El ejemplo con marcas de masa $w$ cuenta bien los bloques de centros descartados, al no tener parejas internas de $Q$ en la lista correspondiente a ningún centro.

## Segunda ronda. Sumas de relleno y extremo reservado

Para el conjunto de posiciones usadas $J$, la masa de ordinarios libres es $D-\sum_t v_m(t)$, con la suma sobre todos los anteriores. Por la condición (1) es al menos
$$
 3+\sum_{t\in J}(1-v_m(t)).
$$
Así no se cuenta dos veces la masa retenida por los centros descartados. En un lado con inicio $a$ y $l$ posiciones, el relleno ideal para la posición $j$ es $a+\sum_{i<j}(1-v_i^*)$, no decreciente. Por tanto $a+\sum_{i<l}(1-v_i^*)$ alcanza para todas sus posiciones. Al redondear hacia abajo queda un déficit menor o igual que uno y la masa adherida de la posición que sigue no hace rebasar el próximo objetivo. Un bloque que no entra permanece disponible.

El grupo de la recta con el centro siguiente, si existe, está libre por la ausencia de tres centros colineales. Si el alto tiene posiciones, se puede fijar como primer bloque de su relleno, porque el objetivo empieza en tres y el grupo mide a lo sumo uno. Si el alto está vacío quedan tres unidades de margen además de lo que exige el lado bajo. En este caso se puede reservar el bloque al extremo opuesto. El resto central, incluidos los centros retirados con sus grupos enteros, no cambia los dos rellenos. En $m=0$ el orden inicial de [Media por centro](MEDIA_POR_CENTRO.md) ya incluye el extremo requerido y no se usa (1).

## Tercera ronda. Signos y extremos de las zonas

Escribí los errores de redondeo como $\eta,\eta'\in[-1,0]$. Al pasar de bajo a alto el avance del inicio es $3+\eta'-\eta\in[2,4]$. Una zona de longitud a lo sumo uno llega como máximo al final del bloque viejo de masa al menos cinco. Al pasar de alto a bajo en índice $j\ge1$ han cambiado el prefijo de centros en $W_m$ y el objetivo ordinario en $1-3=-2$. El avance del inicio es $W_m-2+\eta'-\eta\in[W_m-3,W_m-1]$. Si la zona no está vacía, su extremo derecho está a distancia a lo sumo
$$
 W_m-1+w(t)+v_m(t)-W_m\le w(t)
$$
del comienzo antiguo. El lugar es seguro incluso cuando $W_m$ es mucho mayor que $w(t)$. Las igualdades en los extremos están permitidas.

El nuevo centro del lado bajo ocupa el borde en sí. Si hay grupo, la zona desde ese lado es exactamente el intervalo abierto desde cero hasta la masa reservada en la fila anterior. Si no hay grupo, la zona es vacía. La misma prueba vale cuando no quedaba ningún centro en el sector alto viejo. No hace falta fijar la posición relativa de los cortes en la zona central. La inversión de las dos palabras lleva el avance $v$ a $W_m-v$, luego las conclusiones desde ambos extremos se aplican a la misma transición física. Las palabras son las contracciones reales y los pasos de series y pureza de MC se conservan.

**Dictamen favorable.** No encontré objeciones pendientes.

## Cuarta ronda. Ajuste opcional de las cantidades

En unidades originales, para cada centro $t$ sea $c_t$ el máximo de $v_j(t)$ en las filas en que está en $J_j$, o cero si no hay ninguna. Se puede debilitar (1) a
$$
 D\ge3K+\sum_{t\in J_m} c_t+\sum_{t\notin J_m}v_m(t),
$$
con las dos sumas sobre anteriores. El mismo ajuste sirve si en lugar de $J$ se usan siempre todos los centros anteriores.

En efecto, en la escala normalizada se sustituye el término $j$ de cada objetivo por la suma de $c_t/K$ sobre los centros que lo preceden desde ese borde. La necesidad de relleno por letra ahora crece en $(c_t-v_m(t))/K\ge0$, y la nueva desigualdad da la disponibilidad por la misma cuenta. Al pasar a alto el avance sigue en $[2,4]$. Al pasar a bajo en una posición no inicial el incremento de la suma de objetivos ordinarios por la incorporación de la nueva letra es algún $\gamma\in[0,1]$ en lugar de uno. El avance del inicio está en $[W_m-4,W_m-1]$ con $W_m$ normalizado. Sigue siendo positivo y el extremo derecho de la zona conserva la misma cota. No cambia la regla para el nuevo centro inicial.
