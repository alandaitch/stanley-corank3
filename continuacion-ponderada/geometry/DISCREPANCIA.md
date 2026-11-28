# Un criterio por cantidad de rectas para un centro excepcional

Un centro $p$ tiene peso positivo arbitrario.
Todos los puntos exteriores comparten cualquier peso positivo.
Presentamos la construcción para pesos exteriores unitarios.
La dilatación planar de las marcas permite después cualquier peso exterior común.

## Criterio abstracto

Sean $f_0,\ldots,f_{k-1}$ las capacidades diagonales de la escalera.
También se permite el prefijo obtenido reservando una recta exterior máxima.
Usamos las notaciones y el criterio de sombras de DIAGONALES.
Los $f_i$ son enteros no negativos y forman una sucesión cóncava.
Sean $F_0\ge\cdots\ge F_J>0$ las demandas correspondientes.
Suponemos $J\ge1$. El caso $J=0$ usa sólo etiquetas cero.
Escribimos
$$B=\sum_i f_i=\sum_jF_j,\qquad b=F_0-F_1,\qquad M=\max_i f_i.$$
Geométricamente, $b$ cuenta las rectas exteriores correspondientes.

**Teorema.** Sea $A=1+\lceil\log_2(J+1)\rceil$.
La condición $b\ge4MA(J+1)$ garantiza una palabra de diagonales.
Por consiguiente existe un certificado puro para cualquier peso del centro $p$.

**Frecuencias.** Definamos $S=2MA$ y
$$\alpha_j=\frac{F_j+S}{B-S(J+1)}\quad(1\le j\le J),\qquad
\alpha_0=1-\sum_{j=1}^J\alpha_j.$$
El denominador es positivo porque $B\ge b\ge2S(J+1)$.
Además $\alpha_0\ge\alpha_1\ge\cdots\ge\alpha_J>0$.
La primera desigualdad equivale a
$$B-b+(J+1)S\le B-S(J+1),$$
que es exactamente nuestra hipótesis.
Las restantes siguen del orden de las demandas.

**Elección de alturas.** Escribimos $p_0=1$, $p_j=\alpha_j/\alpha_0$ para $1\le j\le J$.
Ponemos $p_{J+1}=0$.
En los enteros $0,\ldots,J$ asignamos masas $p_j-p_{j+1}$.
Entonces la cola $[j,J]$ tiene masa $p_j$.

Dividimos estos enteros mediante un árbol binario de intervalos consecutivos.
Cada división separa cantidades de posiciones tan parejas como sea posible.
Su altura es $H=\lceil\log_2(J+1)\rceil$.
En cada nodo de masa positiva sea $q$ la fracción correspondiente al hijo izquierdo.
En su visita número $n$, enviamos esa visita al hijo izquierdo cuando
$$\lfloor nq\rfloor>\lfloor(n-1)q\rfloor.$$
En otro caso se envía al hijo derecho.
Los nodos de masa cero nunca reciben visitas.
Se genera así una sucesión infinita de hojas, que serán alturas de tramos.

Tras $n$ visitas, cualquier cola $[j,J]$ tiene conteo distante de $np_j$ en hasta $H$.
Lo probamos inductivamente para cada nodo y una cola de su intervalo.
Escribamos $n_L=nq+e$, $|e|\le1$, y $n_R=n(1-q)-e$.
Para una cola contenida en el hijo derecho, el error adicional mide hasta $|p_R e|$.
Aquí $p_R$ es su masa relativa dentro de ese hijo.
El otro caso incluye todo el derecho y parte del izquierdo.
El conteo esperado según las visitas reales es $n_R+p_Ln_L$.
Difiere del esperado según las masas en $(p_L-1)e$.
Ambos coeficientes tienen valor absoluto hasta uno.
Las hojas cumplen error cero.
Así cada nivel incrementa la cota a lo sumo en uno.

**Palabra válida.** Reemplazamos cada altura $h$ por las etiquetas $0,1,\ldots,h$.
Entre los primeros $n$ tramos, la etiqueta $j>0$ aparece $np_j+e_j$ veces.
Acabamos de probar $|e_j|\le H$.
La longitud de esos tramos es $n/\alpha_0+\sum_{j=1}^J e_j$.
Por tanto, descontar la proporción $\alpha_j$ deja error absoluto hasta $H(1+J\alpha_j)$.
Un tramo parcial añade hasta $1+(J+1)\alpha_j$ a ese error.
Para cualquier prefijo, la discrepancia de la etiqueta $j$ queda acotada por
$$A\bigl(1+(J+1)\alpha_j\bigr).$$

Truncamos la palabra tras $k$ posiciones.
Sea $C_j$ su capacidad ponderada de etiqueta $j$.
Por suma por partes, el error ponderado está acotado por la discrepancia anterior multiplicada por
$$f_{k-1}+\sum_{i=0}^{k-2}|f_{i+1}-f_i|\le 2M.$$
La desigualdad sigue porque la sucesión cóncava es unimodal.
Concluimos
$$C_j\ge B\alpha_j-2MA\bigl(1+(J+1)\alpha_j\bigr)=F_j.$$
La palabra empieza en cero y sólo reinicia o incrementa su etiqueta.
El criterio de sombras produce las marcas y el certificado requerido. $\square$

## Cota independiente de la geometría exterior

Sea $L$ una recta exterior máxima, con $K$ puntos.
Escribamos $W$ para la cantidad de puntos exteriores y $k=W-K$.
Supongamos que cada otra recta exterior tiene a lo sumo $m\ge3$ puntos.

**Corolario.** Existe un certificado para toda multiplicidad del centro si
$$k\ge 1+8(m-1)\bigl(1+\lceil\log_2(m-1)\rceil\bigr)\binom m2.$$

**Prueba.** Reservamos las últimas $K-1$ diagonales a $L$, como en DIAGONALES.
Para el prefijo, $J\le m-2$.
El área $B$ cuenta los pares pagados por las rectas secundarias.
Cada una paga a lo sumo $\binom m2$, luego $b\ge B/\binom m2$.
La concavidad no negativa da $B\ge (k-1)M/2$.
En efecto, se interpola linealmente entre un máximo y cada extremo no negativo.
Las áreas de los dos triángulos suman $(k-1)M/2$.
La suma discreta domina la integral de la interpolación.
La hipótesis implica $b\ge4MA(J+1)$.
Aplicamos el teorema al prefijo y conservamos el sufijo reservado. $\square$

El nuevo umbral crece como $O(m^3\log m)$.
La cota precedente de FINITUD_POR_LONGITUD crecía como $O(m^6)$.
El criterio por $b$ puede aplicarse directamente a todos los puntos, sin reservar una recta.
Sigue abierta la existencia de la palabra sin condiciones de tamaño o incidencia.

**Controles.** discrepancia_umbrales.py reconstruye independientemente pares y demandas en cinco espacios genuinos.
rev_discrepancia.py comprueba otra familia de restricciones afines y las capacidades de cada palabra.
El ensayo exhaustivo ensayo_palabra.cpp examinó los 1.048.576 subconjuntos exteriores de $PG(2,4)$.
En sus 364 perfiles no triviales hubo palabra.
También la hubo en 4.084 perfiles distintos de 50.000 restricciones muestreadas de $PG(2,5)$.
