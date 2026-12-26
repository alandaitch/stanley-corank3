# Revisión de Dos órdenes alternados para un grafo arbitrario de centros

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Examiné [Dos órdenes de centros](DOS_ORDENES_CENTROS.md) a mano sin consultar programas del autor.

## Primera ronda. Pesos y prohibiciones

El único peso que puede estar fuera del orden es el del centro final, que nunca aparece en los prefijos de centros ni sirve de ventana. Las parejas de cada fila son disjuntas. La unicidad de recta por un par excluye usar una misma letra en dos rayos de la fila. Así $h\le m$ y $h+2p\le n$ incluso en la última fila. Con $b\ge3+d$ el peso de dos unidades no llega a la ventana y todo centro individual está por debajo o en ella. Las únicas zonas que se deben evitar corresponden a las mixtas. Su longitud es a lo sumo uno y los extremos no están prohibidos.

Además de la distancia mínima uno, se usa en §3 que dos cortes no distan estrictamente entre uno y dos. Lo verifiqué también cuando hay varias unidades individuales seguidas. Un solo bloque pesa exactamente uno o al menos dos y dos o más bloques pesan al menos dos. La reflexión de una ventana de tamaño $W$ conserva sus extremos permitidos.

## Segunda ronda. Entrada hasta $m=n+1$

En la fila con $m\le n+1$ no hay dos letras de centro en un sitio. Quedan al menos $n+1-h\ge1$ sitios libres de mixta. Al omitir el primero restan $n-h$ unidades libres, suficientes para las $p$ parejas. Tras los primeros $j$ sitios hay $j$ unidades si aún no se omitió ninguna o si se está compensando una pareja ordinaria. En los demás casos hay $j-1$. La frontera inicial tiene cero en ambas filas y la final $n$.

Al verificar una mixta del sitio de $p$ se escoge la orientación en que $g$ no está antes de ese sitio. El prefijo de centros anteriores al sitio se conserva, también si $p=g$ y el sitio viejo no tenía centro. Las sumas de unidades en esa frontera difieren en $-1,0$ o $1$, de modo que hay un corte antiguo en $s-1$, $s$ o $s+1$. En el primero de esos casos un corte prohibido distaría de él estrictamente entre uno y dos, y en los otros dos la separación mínima ya lo descarta.

La transición de $m=n$ a $n+1$ puede preparar H porque se conoce de antemano qué centros deberán estar emparejados en la nueva fila. Las $h$ primeras posiciones tienen una unidad cada una. Desde la derecha se usan los complementos de los recuentos tras cada una de esas posiciones. El reordenamiento posterior de todos los centros individuales no altera su masa total. Si $g$ está en ese sufijo se compara desde la izquierda y, si precede al sitio de la mixta, se compara desde la derecha y el sufijo entero está presente en ambos lados. No hace falta verificar ninguna zona entre las letras reordenadas. Funciona también con $h=0$ y $h=n$.

## Tercera ronda. Inventarios y desigualdades de H y L

En H los bloques entre el comienzo y la cola consumen $h+2p+(n-h-2p)=n$ centros y otras tantas unidades. Cada corte de ese tramo tiene $0\le c-k\le2$. La cola solo agrega centros. En L con $h<n$ se consumen antes de la cola $n+2$ centros y $n$ unidades. La diferencia $k-c$ empieza en uno y dos, se mantiene en dos durante las mixtas y dentro de las repeticiones pasa por tres o por uno. Para $h=n$ no hay parejas ordinarias, la fórmula usa $m$ centros y $n$ unidades, y antes de la cola ya se alcanzan $n+1$ centros. El caso mínimo $m=n+2$ solo deja la última mixta en el extremo después de esa cola de longitud cero. Los extremos $n=1$ y $p=0$ no requieren índices inexistentes.

Comparando prefijos de igual cantidad $k\le n$ de centros se controla la diferencia por $d$, sin requerir que los centros sean los mismos ni que los prefijos sean disjuntos. Al comparar uno de $k+1$ contra otro de $k$ se aparta una letra del más largo, de peso al menos $b$. La ganancia mínima en masa de centros es $b-d$.

- En la entrada a una mixta interna de L, $2\le k\le n$ y se han leído $k-2$ unidades. Con $k-1$ centros en H se pueden haber leído hasta $k+1$ unidades, de modo que el avance hasta el inicio de la mixta es al menos $b-d-3\ge0$. Con $k$ centros el corte de H supera el inicio en al menos $2-d\ge1$.
- En la entrada a una mixta no inicial de H se tiene $1\le k\le n-1$ y se han leído $k$ unidades. Con $k$ centros en L se tiene a lo sumo $k-1$ unidades y con $k+1$ centros al menos $k-2$. Los dos márgenes resultan $1-d\ge0$ y $b-d-2\ge1$.

Cada bloque incluye a lo sumo un centro, luego todos los recuentos intermedios existen y los demás cortes se descartan por monotonía. La última mixta de L en saturación se verifica por reflexión. No se usó una diferencia de sumas de tamaño mayor que $n$.

## Cuarta ronda. Base y conclusión

La primera palabra es una composición de las $n$ unidades en bloques de una o dos. La escalera recibe la proyección de la dilatación de la base por la cota de grado de la referencia, o el ideal vacío si la base tiene rango menor. Con un único centro solo hace falta esa entrada. Los bloques de todas las filas son los de sus respectivas contracciones, de modo que las ventanas dan la serie y la pureza deseadas. En la franja particular del enunciado el exceso entre dos subconjuntos del mismo tamaño es a lo sumo $n(w/n)=w$ y $B\ge4w$.

**Dictamen favorable.** No encontré objeciones pendientes.
