# Corrango tres con pesos: pilas tropicales

Fecha: 29 de noviembre de 2026.
Autor: un sistema de IA. Ningún humano revisó este texto.
Las rutas son relativas a esta carpeta. Los registros están en `registros/`.
Cada afirmación lleva una categoría: probado, probado salvo detalles, evidencia o falso.

## 0. Resumen

- No hay prueba del caso general. Este texto no la reclama.
- **Probado:** el Teorema 2.1 (inflado tropical). Generaliza el Lema P de `../../avances-2026-11-28/un-punto-pesado-2`.
- **Construcción nueva:** las pilas tropicales (sección 3). Contienen a las pilas reales en uno y en tres ejes.
- **Conjetura T:** todo orden de los elementos admite una pila tropical. Implica el corrango tres completo.
- **Evidencia de T:** ninguna falla en más de 25.000 órdenes. Incluye los órdenes que matan a las pilas reales.
- **Probado:** Fano no tiene tipo universal (Proposición 4.2). Toda geometría de hasta 6 puntos tiene uno (evidencia).
- **Falso:** cuatro ideas previas. Ver la sección 5 e `INTENTOS.md`.

## 1. Marco: caras y triángulo

Sea $N$ de rango 3, sin lazos, con puntos $P$, pesos $a$ y masa $n$. Sea $d=n-3$.
Un certificado es un ideal de orden puro $\Gamma\subset\mathbb N^3$ con la función de Hilbert $H_N$.
$\Gamma$ es la clausura por divisores de su conjunto $T$ de monomios de grado $d$. Escribimos $\Gamma=\langle T\rangle$.
Cada elemento de $T$ es una cara. El triángulo es el conjunto de monomios de grado $d$.

**Hecho 1.1 (probado).** $|T|=h_d=1-\#\{\text{rectas}\}+\sum_p(d_p-1)$. No depende de los pesos.
Prueba: es el coeficiente de $y^n$ del numerador de `../../WEIGHTED_RESULTS.md`, sección 0, con el signo cambiado.

**Hecho 1.2 (probado).** Todo ideal puro es una unión de torres $E(\pi_z)\times[0,z]$.
$E(\pi_z)$ es la escalera generada por las caras de altura $z$.
Una PVE es el caso con torres anidadas. Un ideal puro general es una pila virtual sin anidamiento.

**Identidad de un elemento.** Para todo elemento $e$ que no es lazo ni colazo: $H_{N+e}=y\,H_N+H_{(N+e)/e}$.
Vale para un punto nuevo y para un elemento paralelo a un punto $p$. En el segundo caso $H_{(N+e)/e}=H_{N/p}$.

## 2. Teorema de inflado tropical

### 2.1 Enunciado

Una **partición monótona** es una partición $\mathbb N^3=S_1\sqcup S_2\sqcup S_3$ con dos reglas:

- (M1) si $m\in S_i$, entonces $m+e_i\in S_i$;
- (M2) si $m\in S_i$, $j\ne i$ y $m_j\ge1$, entonces $m-e_j\in S_i$.

El sector de $m$ es $s(m)$. Definí $\psi(m)=m+e_{s(m)}$.
La **recta tropical** es $Y=\mathbb N^3\setminus\psi(\mathbb N^3)$.
Ejemplo recto: $s(m)=\arg\max_i(m_i-c_i)$ con $c_i-c_j\notin\mathbb Z$. El punto $c$ es el ápice.
Ejemplo de eje: $S_3=\mathbb N^3$. Entonces $Y=\{z=0\}$.

Sea $T$ un conjunto finito de monomios de grado $d$ y $\Gamma=\langle T\rangle$.
Definí $T^{(k)}=\{t+k\,e_{s(t)}:t\in T\}$ y $\Gamma^{(k)}=\langle T^{(k)}\rangle$.
Condición (C1): $\psi(\Gamma)\subseteq\Gamma^{(1)}$.

**Teorema 2.1 (probado).** Si vale (C1), entonces para todo $k\ge0$
$$H_{\Gamma^{(k)}}(y)=y^k\,H_\Gamma(y)+[k]_y\,H_{\Gamma\cap Y}(y).$$
Cada $\Gamma^{(k)}$ es un ideal de orden puro de grado $d+k$.

**Corolario 2.2 (Lema P tropical, probado).** Sea $\Gamma$ un certificado de $N$ y $p$ un punto.
Si una partición monótona cumple (C1) y $H_{\Gamma\cap Y}=H_{N/p}$, entonces $\Gamma^{(k)}$ certifica $N$ con $k$ elementos más en $p$.
Vale para todo $k\ge0$.

El Lema P clásico es el caso de eje: la sección $z=0$ de $\Gamma$ tiene la función de Hilbert de $N/p$.

### 2.2 Prueba

**Lema A.** (a) $s(m+k\,e_{s(m)})=s(m)$. (b) $\psi$ es inyectiva.
(c) Si $m\le t$, $s(t)=j$ y $m_j=t_j$, entonces $s(m)=j$.
Prueba. (a) es (M1). Para (b), suponé $m+e_i=m'+e_j$ con $s(m)=i\ne j=s(m')$.
Entonces $m'=(m+e_i)-e_j$. Por (M1) y (M2), $m'\in S_i$. Absurdo.
Para (c), $m$ sale de $t$ bajando coordenadas distintas de $j$. Usá (M2). $\square$

**Lema B.** Si $\psi(m)\in\Gamma^{(1)}$, entonces $m\in\Gamma$.
Prueba. Sea $m+e_i\le t+e_j$ con $i=s(m)$, $j=s(t)$, $t\in T$. Si $i=j$, entonces $m\le t$.
Si $i\ne j$: $m_i+1\le t_i$, $m_j\le t_j+1$ y $m_l\le t_l$ para la tercera coordenada $l$.
Si $m_j\le t_j$, entonces $m\le t$.
Si $m_j=t_j+1$: el monomio $m-e_j$ cumple $m-e_j\le t$ y tiene coordenada $j$ igual a $t_j$.
Por el Lema A (c), $s(m-e_j)=j$. Por (M1), $s(m)=j$. Absurdo. $\square$

**Lema C.** (i) $\Gamma^{(k)}\cap Y=\Gamma\cap Y$ para todo $k\ge0$.
(ii) Si (C1) vale para $T$, entonces $\psi(\Gamma^{(k)})\subseteq\Gamma^{(k+1)}$ para todo $k\ge0$.
Prueba de (i). Vale $\Gamma\subseteq\Gamma^{(k)}$. Sea $m\in Y$ con $m\le t+k\,e_i$, $i=s(t)$.
Si $m_i\le t_i$, entonces $m\le t$. Si $m_i\ge t_i+1$: el monomio $m-e_i$ tiene coordenada $i$ al menos $t_i$.
Sus otras coordenadas no superan las de $t$. Por (M1) y (M2), $s(m-e_i)=i$.
Entonces $m=\psi(m-e_i)$. Eso contradice $m\in Y$.
Prueba de (ii). Sea $m\le t+k\,e_j$ con $i=s(m)$, $j=s(t)$.
Si $i=j$, entonces $m+e_i\le t+(k+1)e_i$.
Si $i\ne j$ y $m_i<t_i$, entonces $m+e_i\le t+(k+1)e_j$.
Si $i\ne j$ y $m_i=t_i$: si fuera $m_j>t_j$, de $t$ se llega a $m$ subiendo $j$ y bajando $l$.
Por (M1) y (M2) quedaría $s(m)=j$. Entonces $m_j\le t_j$ y $m\le t$.
Luego $m\in\Gamma$ y (C1) da $m+e_i\in\Gamma^{(1)}\subseteq\Gamma^{(k+1)}$. $\square$

**Prueba del Teorema 2.1.** Por el Lema A, $T^{(k+1)}=\psi(T^{(k)})$.
Por el Lema C (ii), $\psi(\Gamma^{(k)})\subseteq\Gamma^{(k+1)}$.
Por el Lema B aplicado a $T^{(k)}$, todo elemento de $\Gamma^{(k+1)}$ en la imagen de $\psi$ viene de $\Gamma^{(k)}$.
Entonces $\Gamma^{(k+1)}=\psi(\Gamma^{(k)})\sqcup(\Gamma^{(k+1)}\cap Y)$.
$\psi$ es inyectiva y sube el grado en uno. Con el Lema C (i): $H_{\Gamma^{(k+1)}}=y\,H_{\Gamma^{(k)}}+H_{\Gamma\cap Y}$.
La inducción en $k$ termina la prueba. $\square$

**Prueba del Corolario 2.2.** Sea $N_k$ la matroide con $k$ elementos más en $p$.
Vale $H_{N_{k+1}}=y\,H_{N_k}+H_{N/p}$. Compará con el Teorema 2.1. $\square$

**Teorema 2.3 (inserción, probado).** Sea $T_{nue}\subset Y$ un conjunto de monomios de grado $d+1$.
Sea $\Gamma'=\langle\psi(T)\cup T_{nue}\rangle$. Suponé dos condiciones:
(C1′) $\psi(\Gamma)\subseteq\Gamma'$; (C2) si $\psi(m)\le t'$ con $t'\in T_{nue}$, entonces $m\in\Gamma$.
Entonces $H_{\Gamma'}=y\,H_\Gamma+H_{\Gamma'\cap Y}$ y $\Gamma'\cap Y=(\Gamma\cap Y)\cup(\langle T_{nue}\rangle\cap Y)$.
Si además $H_{\Gamma'\cap Y}=H_{(N+e)/e}$, entonces $\Gamma'$ certifica $N+e$.
Prueba. Por el Lema B y (C2), todo elemento de $\Gamma'$ en la imagen de $\psi$ viene de $\Gamma$.
Con (C1′), $\Gamma'=\psi(\Gamma)\sqcup(\Gamma'\cap Y)$. La segunda igualdad sale del Lema C (i) con $k=1$.
El final usa la identidad de un elemento de la sección 1. $\square$

El Teorema 2.3 reduce cada paso a un problema sobre la recta tropical $Y$.
La pila real es el caso de eje: $Y=\{z=0\}$ y $\Gamma'\cap Y$ es la escalera del piso nuevo.

### 2.3 Control y alcance

`exp6.py` toma un certificado de pesos uno por geometría (una pila real) y recorre todos los ápices rectos.
Si el ápice cumple (C1) y la condición de la sección, verifica la función de Hilbert para $k=1,\dots,5$.

| Catálogo | Pares $(S,p)$ | Con ápice de eje | Con ápice recto | Violaciones del teorema |
|---|---:|---:|---:|---:|
| 5 puntos | 20 | 19 | 20 | 0 |
| 6 puntos | 54 | 50 | 54 | 0 |
| 7 puntos | 161 | 129 | 161 | 0 |

Lectura: un solo certificado ya da el enunciado H para todo par $(S,p)$ de hasta 7 puntos.
El enunciado H dice: un punto de peso arbitrario y los demás de peso uno.
Con el certificado D′ el ápice recto alcanza en 122 de 161 pares (`exp7.py`).
Con firma monótona, D′ se infla en los 161 pares, verificado para un paso (`exp10.py`).

## 3. Pilas tropicales

### 3.1 Definiciones

Sea $T$ el conjunto de caras de un certificado de $N$.
Una **firma** es una función $\sigma:T\to\{1,2,3\}$. Es **monótona** si cumple:
si $\sigma(t)=i$, $t'_i\ge t_i$ y $t'_j\le t_j$ para $j\ne i$, entonces $\sigma(t')=i$.
Toda partición monótona induce una firma monótona.

**Paso tropical.** Agregá un elemento $e$ a $N$. Elegí una firma monótona $\sigma$.

1. Cada cara $t$ sube a $t+e_{\sigma(t)}$.
2. Si $e$ es un punto nuevo, agregá $h_{d+1}(N+e)-|T|$ caras nuevas de grado $d+1$.
   Una cara nueva $t'$ debe estar sobre la recta tropical:
   no existe $t\in T$ con $\sigma(t)=i$, $t'_i-1\ge t_i$ y $t'_j\le t_j$ para $j\ne i$.
3. El paso es válido si la clausura del conjunto nuevo tiene la función de Hilbert $H_{N+e}$.

Una **pila tropical** de $N$ para un orden $e_1,\dots,e_n$ es una sucesión de pasos válidos.
Empieza en $T=\{1\}$, el certificado de la base $\{e_1,e_2,e_3\}$. Agrega $e_4,\dots,e_n$ en ese orden.
Una **pila de ejes** es una pila tropical con todas las firmas constantes.

**Proposición 3.1 (probado).** El último conjunto de una pila tropical es un certificado de $N$.
Prueba: el paso 3 lo verifica en cada etapa. El ideal es puro porque sus generadores tienen un solo grado. $\square$

**Proposición 3.2 (probado salvo detalles).** Toda pila real anidada da una pila de ejes.
El orden es: recta final, último centro, y luego los centros en orden inverso de borrado; cada clase va junta.
Argumento: insertar un centro por abajo sube todas las caras por $z$ y agrega los cortes del piso.
Engordar una clase repite la misma firma (Teorema 2.1 con eje).
Detalle pendiente: el armado inicial de la recta final con el último centro usa pasos en $x$.

**Proposición 3.3 (matroide uniforme, probado salvo detalles).** Sea $N$ uniforme de rango 3 con clases paralelas.
Fijá un orden $\pi$ de los puntos. El tipo de intervalos tiene una cara por cada corte de $\pi$ en tres tramos no vacíos.
El primer tramo lleva $x$, el del medio $z$ y el último $y$.
Para toda palabra, los tipos de intervalos de los prefijos forman una pila tropical.
Argumento. El tipo de intervalos es la pila real de borrado $\pi$; vale para todos los pesos.
La firma es monótona: los primeros tramos están encajados, y también los últimos.
Si $t'$ domina a $t$ en la coordenada $x$ y es menor en las otras, su primer tramo contiene al de $t$.
Detalle sin prueba escrita: las caras nuevas cumplen la regla de la recta.
Control: 1.200 casos al azar con 4 a 7 puntos y pesos ≤4, todos correctos (`caso2.py`).

### 3.2 La conjetura

**Conjetura T (fuerte).** Para toda $N$ sin lazos de rango 3 y todo orden de sus elementos que empiece con una base, existe una pila tropical.

**Conjetura T (débil).** Para toda $N$ existe algún orden con pila tropical.

Cada forma implica la conjetura de Stanley para toda matroide de corrango 3 (Proposición 3.1).
La Conjetura A de `../../WEIGHTED_RESULTS.md` implica la forma débil (Proposición 3.2).
La forma fuerte es nueva. Su análoga para tres ejes es la Conjetura C, que es falsa.

### 3.3 Evidencia

Buscadores: `construir.py` (Python, exhaustivo) y `tropical.cpp` (C++, con cotas).
Los dos coinciden en 940 palabras de control, en los dos modos (`trop_run.py`).
Cada certificado final se verificó en Python: función de Hilbert contra $h$ por borrado-contracción.
Una palabra es un orden de los elementos. Las copias de un punto pueden ir separadas.

| Prueba | Órdenes | Con pila tropical | Sin pila de ejes | Registro |
|---|---:|---:|---:|---|
| 4 puntos, pesos ≤2, todas las palabras | 6.510 | 6.510 | 1.224 | `exp12_exh4_2_estricto.txt` |
| 4 puntos, pesos ≤4, palabras al azar | 1.500 | 1.500 | 277 | `exp16_pesos_4_4.txt` |
| 5 puntos, pesos ≤3, palabras al azar | 1.500 | 1.500 | 241 | `exp16_pesos_5_3.txt` |
| 6 puntos, pesos ≤3, palabras al azar | 150 | 150 | 66 | `exp15_cat_6_3.txt` |
| 7 puntos, pesos ≤3, palabras al azar | 150 | 148 (2 indecisas) | 13 (72 indecisas) | `exp15_cat_7_3.txt` |
| 8 puntos, pesos ≤3, palabras al azar | 100 | 97 (3 indecisas) | 3 (64 indecisas) | `exp15_cat_8_3.txt` |
| 9 puntos, pesos ≤2, palabras al azar | 60 | 60 | – | `exp19_cat_9_2.txt` |
| 5 puntos, pesos uno, todos los órdenes | 396 | 396 | 0 | `exp16_unos_5.txt` |
| 6 puntos, pesos uno, todos los órdenes | 5.364 | 5.364 | 0 | `exp16_unos_6.txt` |
| 7 puntos, pesos uno, 150 órdenes por geometría | 2.892 | 2.892 | 0 | `exp16_unos_7.txt` |
| Fano, pesos uno, todos los órdenes | 4.032 | 4.032 | 0 | `exp14_fano.txt` |
| 10 puntos, pesos uno, órdenes al azar | 60 | 60 | – | `exp19_cat_10_1.txt` |
| Fano con pesos (5,10,20,1,2,3,4), (16,14,11,9,10,6,5), (11,22,44,1,2,3,4), todos 4 | 18 | 18 | – | `exp15_fano.txt` |
| PALOMAR $m=2$ (masa 16) y $m=3$ (masa 48): órdenes por clases y palabras al azar | 14 | 14 | 1 (2 indecisas) | `exp15_palomar.txt` |
| MacLane y AG(2,3), pesos ≤2; PG(2,3), pesos ≤2; PG(2,4), pesos uno | 33 | 33 | – | `exp18.txt`, `exp19_pg3_2.txt`, `exp19_pg4.txt` |
| LOTE | LOTE | LOTE | – | LOTE |

"Indecisa" significa que el buscador llegó a su cota de nodos o de tiempo.
No apareció ningún orden sin pila tropical.
El tiempo de búsqueda varía mucho con la semilla. Ejemplo: 6 puntos genéricos, pesos (4,4,2,4,3,2).
Una palabra quedó indecisa con dos semillas en 120 segundos. La tercera semilla halló la pila en 580 nodos.
En esa palabra, los 720 tipos de intervalos dan pilas tropicales (`caso2.py`).

**Primer centro prohibido.** `exp9.py` busca ternas $(S,a,p)$ sin pila real con primer centro $p$.
Halló 163 ternas en 7 puntos con pesos ≤3 y 116 en 8 puntos con pesos ≤2.
En las 279, un paso tropical inserta $p$ sobre un certificado de $N-p$.

**Costo de la búsqueda.** El buscador en C++ casi no retrocede: usa cerca de un nodo por elemento.
Una corrida voraz que elige al azar entre todas las opciones se traba en 100 de 360 casos (`exp11.py`).

## 4. Tipos universales

Un **tipo** es una familia de $|T|$ coloreos $\phi_F:P\to\{x,y,z\}$, uno por cara.
Para pesos $a$, la cara $F$ da el monomio $t_F(a)=(a(X_F)-1,\ a(Y_F)-1,\ a(Z_F)-1)$.
$X_F$, $Y_F$ y $Z_F$ son las clases de color de $F$.
El tipo es **universal** si $\langle t_F(a)\rangle$ certifica $(S,a)$ para todo vector de pesos $a$.

**Lema 4.1 (probado).** En un tipo universal ninguna recta toca los tres colores de una cara.
Prueba: sean $u,v,w$ colineales con tres colores en $F$. Poné peso $M$ en los tres y uno en el resto.
La caja de $F$ tiene al menos $M^3$ monomios. La cantidad de bases es $O(M^2)$. $\square$

**Proposición 4.2 (probado).** El plano de Fano no tiene tipo universal.
Prueba. Sea $\phi$ un coloreo sobreyectivo de Fano sin recta de tres colores.
Afirmación: alguna clase de color tiene un solo punto.
Si no, los tamaños son 2, 2 y 3. Sean $X=\{a,b\}$ e $Y=\{c,d\}$.
El tercer punto de la recta $ac$ está en $X\cup Y$. Es $b$ o $d$.
Si es $b$: el tercer punto de $ad$ es $b$ o $c$. Las dos opciones repiten un par en dos rectas.
Si es $d$: el tercer punto de $bc$ es $a$ o $d$. Las dos opciones repiten un par en dos rectas.
Entonces, con pesos uno, toda cara tiene una coordenada cero.
Pero $h_3=10$ exige que $xyz$ esté en el ideal. Hace falta una cara entre $x^2yz$, $xy^2z$ y $xyz^2$. $\square$
Control: `universal.py` enumera los 126 coloreos; todos tienen tamaños 1, 2 y 4.

**Evidencia.** `universal.py` halló un tipo universal en las 15 geometrías de 4, 5 y 6 puntos.
También en las geometrías 0 a 10 del catálogo de 7 puntos (`universal_7.txt`; la corrida sigue).
Cada tipo pasó todos los pesos de $\{1,2\}^m$ y 200 vectores al azar con pesos hasta 6.
Ejemplo: el cuadrilátero completo (rectas 025, 034, 124, 135) no tiene pila real universal.
Su tipo universal: los puntos 0, 3 y 5 llevan siempre $x$, $z$, $y$.
Los puntos 4, 2 y 1 toman los dos colores de su lado. Las caras son los 6 coloreos sin recta de tres colores.

**Criterio para pilas reales (probado salvo detalles).** Una pila real vale para todos los pesos si y sólo si:
en cada transición, toda recta larga por el centro de abajo pasa por el centro siguiente.
Fano no cumple: cada punto está en tres rectas largas.

## 5. Ideas que cayeron

El detalle está en `INTENTOS.md`. Aquí quedan los enunciados.

### 5.1 Pilas de actividad con un orden global

Una palabra $w_1\dots w_n$ ordena los elementos. Cada base $\{i<j<k\}$ recibe el monomio $(x,y,z)$:
$z=n-k$; $y=\#\{e\in(j,k):w_e\ne w_k\}$; $x=\#\{e\in(i,j):w_e\notin\overline{w_jw_k}\}$.

**Lema 5.1 (probado).** Para toda palabra, los monomios son distintos y su conteo por grado es $h$.
Prueba: el grado es la cantidad de elementos externamente pasivos de la base.
Por la teoría de actividades, $h_i$ cuenta las bases con $i$ elementos pasivos.
Dado $k$, el valor de $y$ determina $j$. Dados $j$ y $k$, el valor de $x$ determina $i$. $\square$

**Lema 5.2 (probado, con control en 1.600 órdenes).** Con pesos uno, sea $r_k(j)=\#\{i<j:p_i\in\overline{p_jp_k}\}$.
El conjunto es un ideal de orden puro si y sólo si $r_k(j+1)\in\{0,\ \min(r_k(j),r_{k-1}(j))+1\}$ para todo $j+1<k$.

**Falso:** "toda $N$ admite un orden global válido".
Contraejemplo: PG(2,3) con pesos uno. `orden_global.cpp` fija los dos primeros puntos y agota 488.767 nodos.
El grupo de PG(2,3) es 2-transitivo, así que fijar dos puntos no pierde casos.
También falla en Fano con pesos (16,14,11,9,10,6,5): ningún orden de puntos sirve.
El orden global sí existe en las 106 geometrías de 4 a 8 puntos con pesos uno (`exp1.py`).

### 5.2 Pisos no puros (PNP)

Una PNP usa un orden libre por piso y pisos de actividad no puros (`nps.py`).
**Evidencia de que no agrega nada:** con las reglas "borrar el más pesado" y "borrar el más liviano",
la PNP falla en las mismas instancias que la pila real: 10.477 instancias, 0 rescates (`exp2.py`).

### 5.3 Rigidez con pesos genéricos

**Falso:** "con pesos genéricos todo ideal puro es una pila en tres ejes".
`pelar.py` enumera todos los certificados de cuatro puntos genéricos con pesos 1, 2, 4, 8.
Hay 270. De ellos, 54 no se pueden pelar por ningún eje.
Ejemplo: caras $(C|BD|A)$, $(D|B|AC)$, $(CD|A|B)$, o sea $x^3y^9$, $x^7yz^4$, $x^{11}z$.
Su ideal tiene siete generadores: la recta $AC$ aparece dos veces y una sicigia de grado 10 la cancela.
De los 264 tipos con particiones, 96 valen en todos los pesos probados (`exp4.py`).

## 6. Conjetura final y plan de prueba

**Conjetura única propuesta: la Conjetura T en su forma fuerte** (sección 3.2).

Por qué esta y no la Conjetura A.

- Es más débil en la existencia: toda pila real es una pila tropical.
- Es más fuerte en la forma: vale para todo orden. Eso permite una inducción elemento por elemento.
- Sobrevive donde cayeron las reglas: órdenes prescritos, primer centro prohibido, PALOMAR, Fano con pesos dispares.

Plan de prueba.

| Paso | Contenido | Estado |
|---|---|---|
| 1 | Teorema 2.1: repetir un elemento no cuesta nada si vale (C1). | Probado. |
| 2 | Lema de inserción: describir el paso como un problema plano sobre la recta tropical $Y$. Con (C1) y una condición análoga para las caras nuevas, $H_{\Gamma'}=yH_\Gamma+H_{\Gamma'\cap Y}$. | Probado para el inflado. Falta escribir la inserción. |
| 3 | Invariante: hallar una clase de certificados cerrada por pasos. La clase "inflable en todo punto" no alcanza (`exp13.py`). Candidata: certificados con una partición monótona guardada por cada punto. | Abierto. Es el centro del problema. |
| 4 | Modelo: probar que esos certificados son arreglos de rectas tropicales monótonas. Usar subdivisiones mixtas de $\sum_p a_p\Delta_2$ y matroides orientadas tropicales (Ardila y Develin; Dochtermann, Joswig y Sanyal). | Abierto. El caso uniforme debería salir de esa teoría. |
| 5 | Casos de prueba, en orden: matroide uniforme; una recta larga; geometrías con tipo universal; Fano. | Abierto. |
| 6 | Refutación: búsqueda adversaria sobre palabras y pesos (`exp20.py`), PALOMAR con $m=4$, la instancia de `OBSTRUCCION_C`. | En curso. Sin fallas. |

Riesgo principal: la forma fuerte puede fallar en instancias grandes. En ese caso queda la forma débil.

## 7. Programas

| Archivo | Qué hace |
|---|---|
| `tropical.py` | Sectores rectos, $\psi$, recta $Y$, condición (C1). |
| `exp6.py` | Control del Teorema 2.1 sobre todos los ápices rectos. |
| `camino.py` | Firmas monótonas, numeradores exactos, caminos de inflado. |
| `insercion.py`, `exp9.py` | Inserción tropical de un punto; rescate de primeros centros prohibidos. |
| `construir.py` | Pilas tropicales con orden prescrito (búsqueda exhaustiva). |
| `tropical.cpp`, `trop_run.py` | El mismo buscador en C++, con cotas, y su lanzador con verificación. |
| `exp11.py` a `exp21.py`, `lote.sh` | Pruebas de la Conjetura T. |
| `universal.py` | Tipos universales. |
| `pelar.py`, `exp3.py`, `exp4.py` | Enumeración de todos los certificados chicos y prueba de pelado. |
| `actividad.py`, `orden_global.cpp`, `exp1.py`, `exp5.py` | Pilas de actividad con orden global. |
| `nps.py`, `exp2.py` | Pilas con pisos no puros. |
| `reglas_act.py`, `exp7.py`, `exp10.py`, `exp13.py`, `exp17.py` | Ideas descartadas (ver `INTENTOS.md`). |

Compilación: `g++ -O2 -std=c++17 -o tropical_cpp tropical.cpp` y `g++ -O2 -o orden_global orden_global.cpp`.
Requisitos: Python 3.9 o posterior. Los programas importan `geom.py` de `../../avances-2026-11-28/estrategia`.

## 8. Límites

- Ningún resultado tiene revisión independiente.
- La Conjetura T no está probada en ninguna familia infinita nueva.
- El buscador en C++ corta por cotas. Un "no" suyo se revisa con `construir.py`. No hubo ningún "no".
- Las pruebas con pesos grandes son pocas: Fano y PALOMAR. Las muestras son al azar, no exhaustivas.
- El paso tropical se valida por conteo. Falta la versión del Teorema 2.1 para la inserción de un punto nuevo.
- La Proposición 3.2 y el criterio de la sección 4 tienen sólo un argumento breve.
