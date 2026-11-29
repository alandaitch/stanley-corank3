# Corrango tres con pesos: pilas tropicales

Fecha: 29 de noviembre de 2026. Versión final, cerrada a las 05:55 UTC.
Autor: un sistema de IA. Ningún humano revisó este texto.
Las rutas son relativas a esta carpeta. Los registros están en `registros/`.
Cada enunciado lleva una marca: **probado**, **probado salvo detalles**, **evidencia**, **falso** o **abierto**.
"Probado" significa: prueba escrita aquí, sin revisión independiente.

## 0. Resumen

- No hay prueba del caso general. Este texto no la reclama.
- **Probado:** Teorema 2.1 (inflado tropical) y Teorema 2.3 (inserción). Generalizan el Lema P de `un-punto-pesado-2`.
- **Construcción nueva:** las pilas tropicales (sección 3). Contienen a las pilas reales.
- **Conjetura T (abierto):** todo orden de los elementos admite una pila tropical. Implica el corrango tres completo.
- **Evidencia de T:** más de 23.000 órdenes con pila tropical. Ninguno refutado. Quedaron 13 indecisos por cotas de búsqueda.
- **Evidencia nueva:** todo arreglo de rectas tropicales genuinas probado da un tipo universal (1.900 de 1.900, sección 5).
- **Probado:** Fano no tiene tipo universal (Proposición 4.2).
- **Falso:** cuatro ideas previas (sección 6 e `INTENTOS.md`).

## 1. Marco

Sea $N$ una matroide de rango 3, sin lazos, con $n$ elementos.
Un punto es una clase paralela. Su peso $a_p$ es su tamaño. Una recta es un cerrado de rango 2.
La masa $w(L)$ de una recta es su cantidad de elementos. $d_p$ es la cantidad de rectas por $p$.
Las rectas de dos puntos cuentan.

**Vector $h$ (probado, fórmula de `../../WEIGHTED_RESULTS.md`).** Para $0\le g\le n-3$, $h_g(N)$ es el coeficiente de $y^g$ en
$$\frac{1-\sum_L y^{\,n-w(L)}+\sum_p(d_p-1)\,y^{\,n-a_p}+D\,y^n}{(1-y)^3},\qquad D=\#\{\text{rectas}\}-1-\sum_p(d_p-1).$$

Escribimos $H_N(y)=\sum_g h_g(N)\,y^g$. Para un conjunto $\Gamma$ de monomios, $H_\Gamma$ cuenta sus elementos por grado.

Un **certificado** de $N$ es un conjunto $T$ de monomios de grado $n-3$ en $\mathbb N^3$ con esta propiedad:
para cada $g$, la cantidad de monomios de grado $g$ que dividen a algún elemento de $T$ es $h_g(N)$.
Su clausura por divisores $\langle T\rangle$ es un ideal de orden puro. Entonces $h(N)$ es una O-sucesión pura.
Cada elemento de $T$ es una **cara**.

**Hecho 1.1 (probado).** $|T|=h_{n-3}=1-\#\{\text{rectas}\}+\sum_p(d_p-1)$. No depende de los pesos.
Dato del coordinador, sin revisar aquí: ese número es $|\mu(N)|$ y cuenta las regiones acotadas de un arreglo afín que realiza $N$.

**Hecho 1.2 (probado).** La cantidad de monomios de grado $n-3-j$ fuera de $\langle T\rangle$ es
$\sum_L\binom{w(L)-1-j}{2}-\sum_p(d_p-1)\binom{a_p-1-j}{2}$, con $\binom k2=0$ si $k<2$.
Lectura: cada recta quita del triángulo de grado máximo un triángulo de lado $w(L)-3$.
Los triángulos de las rectas por $p$ se solapan en triángulos de lado $a_p-3$.
Dato del coordinador, sin revisar: es el lenguaje de Cook y Nagel y de Ardila y Billey.

**Identidad de un elemento (probado).** Si $e$ no es lazo ni colazo de $N+e$: $H_{N+e}=y\,H_N+H_{(N+e)/e}$.
Si $e$ es paralelo a un punto $p$ de $N$, entonces $H_{(N+e)/e}=H_{N/p}$.

## 2. Teoremas de inflado y de inserción

### 2.1 Enunciados

Una **partición monótona** es una partición $\mathbb N^3=S_1\sqcup S_2\sqcup S_3$ con dos reglas:

- (M1) si $m\in S_i$, entonces $m+e_i\in S_i$;
- (M2) si $m\in S_i$, $j\ne i$ y $m_j\ge1$, entonces $m-e_j\in S_i$.

El sector de $m$ es $s(m)$. Definí $\psi(m)=m+e_{s(m)}$ y la **recta tropical** $Y=\mathbb N^3\setminus\psi(\mathbb N^3)$.
Ejemplo recto: $s(m)=\arg\max_i(m_i-c_i)$ con $c_i-c_j\notin\mathbb Z$. El punto $c$ es el ápice.
Ejemplo de eje: $S_3=\mathbb N^3$; entonces $Y=\{z=0\}$.

Sea $T$ un conjunto finito de monomios de grado $d$ y $\Gamma=\langle T\rangle$.
Definí $T^{(k)}=\{t+k\,e_{s(t)}:t\in T\}$ y $\Gamma^{(k)}=\langle T^{(k)}\rangle$.
Condición (C1): $\psi(\Gamma)\subseteq\Gamma^{(1)}$.

**Teorema 2.1 (probado).** Si vale (C1), entonces para todo $k\ge0$:
$H_{\Gamma^{(k)}}(y)=y^k\,H_\Gamma(y)+[k]_y\,H_{\Gamma\cap Y}(y)$.

**Corolario 2.2 (Lema P tropical, probado).** Sea $T$ un certificado de $N$ y $p$ un punto.
Si una partición monótona cumple (C1) y $H_{\Gamma\cap Y}=H_{N/p}$, entonces $T^{(k)}$ certifica $N$ con $k$ elementos más en $p$.
El Lema P clásico es el caso de eje.

**Teorema 2.3 (inserción, probado).** Sea $T_{nue}\subset Y$ un conjunto de monomios de grado $d+1$ y $\Gamma'=\langle\psi(T)\cup T_{nue}\rangle$.
Suponé (C1′) $\psi(\Gamma)\subseteq\Gamma'$ y (C2): si $\psi(m)\le t'$ con $t'\in T_{nue}$, entonces $m\in\Gamma$.
Entonces $H_{\Gamma'}=y\,H_\Gamma+H_{\Gamma'\cap Y}$ y $\Gamma'\cap Y=(\Gamma\cap Y)\cup(\langle T_{nue}\rangle\cap Y)$.
Si además $H_{\Gamma'\cap Y}=H_{(N+e)/e}$, entonces $\psi(T)\cup T_{nue}$ certifica $N+e$.

### 2.2 Pruebas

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
Si $i=j$, entonces $m+e_i\le t+(k+1)e_i$. Si $i\ne j$ y $m_i<t_i$, entonces $m+e_i\le t+(k+1)e_j$.
Si $i\ne j$ y $m_i=t_i$: si fuera $m_j>t_j$, de $t$ se llega a $m$ subiendo $j$ y bajando $l$.
Por (M1) y (M2) quedaría $s(m)=j$. Entonces $m_j\le t_j$ y $m\le t$.
Luego $m\in\Gamma$ y (C1) da $m+e_i\in\Gamma^{(1)}\subseteq\Gamma^{(k+1)}$. $\square$

**Prueba del Teorema 2.1.** Por el Lema A, $T^{(k+1)}=\psi(T^{(k)})$.
Por el Lema C (ii), $\psi(\Gamma^{(k)})\subseteq\Gamma^{(k+1)}$.
Por el Lema B aplicado a $T^{(k)}$, todo elemento de $\Gamma^{(k+1)}$ en la imagen de $\psi$ viene de $\Gamma^{(k)}$.
Entonces $\Gamma^{(k+1)}=\psi(\Gamma^{(k)})\sqcup(\Gamma^{(k+1)}\cap Y)$.
$\psi$ es inyectiva y sube el grado en uno. Con el Lema C (i): $H_{\Gamma^{(k+1)}}=y\,H_{\Gamma^{(k)}}+H_{\Gamma\cap Y}$. $\square$

**Prueba del Corolario 2.2.** Usá la identidad de un elemento: $H_{N_{k+1}}=y\,H_{N_k}+H_{N/p}$. $\square$

**Prueba del Teorema 2.3.** Por el Lema B y (C2), todo elemento de $\Gamma'$ en la imagen de $\psi$ viene de $\Gamma$.
Con (C1′), $\Gamma'=\psi(\Gamma)\sqcup(\Gamma'\cap Y)$. La segunda igualdad sale del Lema C (i) con $k=1$.
El final usa la identidad de un elemento. $\square$

### 2.3 Controles

- `exp22.py`: 400 particiones monótonas al azar y conjuntos $T$ al azar. El Lema C y el Teorema 2.1 valen en todos.
- `exp6.py`: un certificado de pesos uno por geometría y todos los ápices rectos. Verifica $k=1,\dots,5$.

| Catálogo | Pares $(S,p)$ | Con ápice de eje | Con ápice recto | Violaciones |
|---|---:|---:|---:|---:|
| 5 puntos | 20 | 19 | 20 | 0 |
| 6 puntos | 54 | 50 | 54 | 0 |
| 7 puntos | 161 | 129 | 161 | 0 |

Lectura (**probado con cómputo**): un punto de peso arbitrario y los demás de peso uno, en toda geometría de hasta 7 puntos.

## 3. Pilas tropicales y la Conjetura T

### 3.1 Definición completa (para programar sin leer el código)

**Entrada.** Una matroide $N$ de rango 3 sin lazos y un orden $e_1,\dots,e_n$ de sus elementos.
$\{e_1,e_2,e_3\}$ es una base. $N_i$ es la restricción de $N$ a $\{e_1,\dots,e_i\}$.

**Estado.** $T_i$: un conjunto de monomios $(t_1,t_2,t_3)\in\mathbb N^3$ de grado $i-3$.

**Inicio.** $T_3=\{(0,0,0)\}$.

**Paso de $T_i$ a $T_{i+1}$.**

1. Elegí una firma $\sigma:T_i\to\{1,2,3\}$ **monótona**:
   para $t,t'\in T_i$ y $k=\sigma(t)$, si $t'_k\ge t_k$ y $t'_j\le t_j$ para los dos $j\ne k$, entonces $\sigma(t')=k$.
2. Formá $U=\{t+e_{\sigma(t)}:t\in T_i\}$.
3. Elegí un conjunto $V$ de monomios de grado $i-2$ con $|V|=h_{i-2}(N_{i+1})-|T_i|$.
   Cada $v\in V$ cumple la **regla de la recta**: no existe $t\in T_i$ con $k=\sigma(t)$, $v_k-1\ge t_k$ y $v_j\le t_j$ para $j\ne k$.
   Si $e_{i+1}$ es paralelo a un elemento anterior, entonces $V=\emptyset$.
4. $T_{i+1}=U\cup V$. El paso es **válido** si $T_{i+1}$ es un certificado de $N_{i+1}$ (definición de la sección 1).

Una **pila tropical** para el orden dado es una sucesión $T_3,\dots,T_n$ de pasos válidos.
Una **pila de ejes** usa sólo firmas constantes.

**Variante tipada.** Cada cara guarda, para cada punto $p$, un sector o nada.
Al agregar un elemento del punto $p$: la firma debe coincidir con lo guardado para $p$.
Después del paso, cada cara movida guarda $\sigma(t)$ para $p$. Las caras nuevas no guardan nada.

**Proposición 3.1 (probado).** $T_n$ es un certificado de $N$. Prueba: el punto 4 lo verifica. $\square$

**Proposición 3.2 (probado salvo detalles).** Toda pila real anidada da una pila de ejes.
Orden: recta final, último centro y luego los centros en orden inverso de borrado; cada clase va junta.
Insertar un centro por abajo sube todas las caras por $z$ y agrega los cortes del piso.
Detalle pendiente: el armado inicial de la recta final usa pasos en $x$.

**Proposición 3.3 (matroide uniforme, probado salvo detalles).** Sea $N$ uniforme de rango 3 con clases paralelas.
Fijá un orden $\pi$ de los puntos. El tipo de intervalos tiene una cara por cada corte de $\pi$ en tres tramos no vacíos.
El primer tramo lleva la coordenada 1, el último la 2 y el del medio la 3.
Para toda palabra, los tipos de intervalos de los prefijos forman una pila tropical tipada.
Argumento: el tipo de intervalos es una pila real que vale para todos los pesos.
La firma es monótona porque los primeros tramos están encajados, y también los últimos.
Detalle sin prueba escrita: la regla de la recta para las caras nuevas.
Control: 1.200 casos al azar con 4 a 7 puntos y pesos ≤4 (`caso2.py`).

### 3.2 La conjetura

**Conjetura T (abierto).** Para toda $N$ y todo orden que empiece con una base, existe una pila tropical.

**Conjetura T tipada (abierto).** Lo mismo con pilas tipadas. Implica T.

**Conjetura T débil (abierto).** Para toda $N$ existe algún orden con pila tropical.

Cada forma implica la conjetura de Stanley en corrango 3 completo (Proposición 3.1).
La Conjetura A implica la forma débil (Proposición 3.2, salvo detalles).
La análoga de T para pilas en tres ejes es la Conjetura C, que es **falsa** (`PALOMAR_CONJETURA_C.md`).

### 3.3 Evidencia de T

Buscadores: `construir.py` (Python, exhaustivo) y `tropical.cpp` (C++, con cotas; modo 2 = tipada).
Coinciden en 940 palabras de control (`trop_run.py`). Cada certificado final se verificó en Python contra $h$.
Una palabra es un orden de los elementos; las copias de un punto pueden ir separadas.

| Prueba | Órdenes | Con pila tropical | Sin pila de ejes | Registro |
|---|---:|---:|---:|---|
| 4 puntos, pesos ≤2, todas las palabras | 6.510 | 6.510 (también tipada) | 1.224 | `exp12_exh4_2_estricto.txt`, `exp23_exh4_2.txt` |
| 4 puntos, pesos ≤4, al azar | 1.500 | 1.500 | 277 | `exp16_pesos_4_4.txt` |
| 5 puntos, pesos ≤3, al azar | 1.500 | 1.500 | 241 | `exp16_pesos_5_3.txt` |
| 5 y 6 puntos, pesos ≤3, al azar, tipada | 600 | 600 | – | `exp23_cat_5_3.txt`, `exp23_cat_6_3.txt` |
| 6 puntos, pesos ≤4, al azar | 400 | 400 (1 tras reintento) | – | `lote_cat_6_4.txt`, `reintento_lote.txt` |
| 7 puntos, pesos ≤3, al azar, tipada | 200 | 194; 6 indecisas | – | `exp23_cat_7_3.txt` |
| 7 puntos, pesos ≤3, al azar | 150 | 148; 2 indecisas | 13; 72 indecisas | `exp15_cat_7_3.txt` |
| 8 puntos, pesos ≤3, al azar | 100 | 97; 3 indecisas | 3; 64 indecisas | `exp15_cat_8_3.txt` |
| 9 puntos, pesos ≤2; 10 puntos, pesos uno | 120 | 120 | – | `exp19_cat_9_2.txt`, `exp19_cat_10_1.txt` |
| Pesos uno: 5 y 6 puntos, todos los órdenes; 7 puntos, muestra; Fano, todos | 12.684 | 12.684 | 0 | `exp16_unos_*.txt`, `exp14_fano.txt` |
| Fano con pesos (5,10,20,1,2,3,4), (16,14,11,9,10,6,5), (11,22,44,1,2,3,4), todos 4 | 18 | 18 | – | `exp15_fano.txt` |
| Fano y PALOMAR ($m=2,3$), variante tipada | 12 | 11; 1 indecisa (Fano, todos 3, palabra al azar) | – | `exp24.txt` |
| PALOMAR $m=2$ (masa 16) y $m=3$ (masa 48) | 14 | 14 | 1; 2 indecisas | `exp15_palomar.txt` |
| MacLane, AG(2,3), PG(2,3) con pesos ≤2; PG(2,4) con pesos uno | 33 | 33 | – | `exp18.txt`, `exp19_pg3_2.txt`, `exp19_pg4.txt` |
| Búsqueda adversaria sobre palabras, 5 y 6 puntos, pesos ≤3 | 65 arranques | sin fallas | – | `exp20_*.txt` |

"Indecisa": el buscador llegó a su cota. Ningún orden quedó refutado.
**Indeciso importante:** PALOMAR con $m=4$ (masa 128), orden que borra $x_1,\dots,x_4$ primero.
Tres corridas sin decidir: 1.500 segundos (libre) y dos de 1.100 segundos (tipada). Registros: `exp21_palomar4.txt`, `exp27_s*.txt`.
Para ese orden no hay pila real en tres direcciones (`PALOMAR_CONJETURA_C.md`). Falta decidir la pila tropical.

**Primer centro prohibido (evidencia).** Hay 279 ternas $(S,a,p)$ sin pila real con primer centro $p$.
Son 163 en 7 puntos con pesos ≤3 y 116 en 8 puntos con pesos ≤2.
En las 279, un paso tropical inserta $p$ sobre un certificado de $N-p$ (`exp9.py`).

**Costo.** El tiempo de búsqueda varía mucho con la semilla. Los reinicios cortos resuelven casi todo.
Una corrida voraz sin retroceso se traba en 100 de 360 casos (`exp11.py`). La elección de cada paso importa.

## 4. Tipos universales

Un **tipo** es una familia de $|T|$ coloreos $\phi_F:P\to\{1,2,3\}$, uno por cara.
Para pesos $a$, la cara $F$ da el monomio $t_F(a)=(a(X_F)-1,\ a(Y_F)-1,\ a(Z_F)-1)$, con $X_F,Y_F,Z_F$ las clases de color.
El tipo es **universal** si $\{t_F(a)\}$ certifica $(S,a)$ para todo vector de pesos $a$.

**Lema 4.1 (probado).** En un tipo universal ninguna recta toca los tres colores de una cara.
Prueba: sean $u,v,w$ colineales con tres colores en $F$. Poné peso $M$ en los tres y uno en el resto.
La caja de $F$ tiene al menos $M^3$ monomios. La cantidad de bases es $O(M^2)$. $\square$

**Proposición 4.2 (probado).** El plano de Fano no tiene tipo universal.
Prueba. Sea $\phi$ un coloreo sobreyectivo de Fano sin recta de tres colores.
Afirmación: alguna clase de color tiene un solo punto.
Si no, los tamaños son 2, 2 y 3. Sean $X=\{a,b\}$ e $Y=\{c,d\}$.
El tercer punto de la recta $ac$ está en $X\cup Y$. Es $b$ o $d$.
Si es $b$: el tercer punto de $ad$ es $b$ o $c$. Las dos opciones ponen un par en dos rectas.
Si es $d$: el tercer punto de $bc$ es $a$ o $d$. Las dos opciones ponen un par en dos rectas.
Entonces, con pesos uno, toda cara tiene una coordenada cero.
Pero $h_3=10$ exige que $xyz$ esté en el ideal. Hace falta una cara entre $x^2yz$, $xy^2z$ y $xyz^2$. $\square$
Control: los 126 coloreos de Fano sin recta de tres colores tienen tamaños 1, 2 y 4.

**Evidencia.** `universal.py` halló un tipo universal en las 15 geometrías de 4, 5 y 6 puntos.
También en las geometrías 0 a 13 del catálogo de 7 puntos (`universal_7.txt`; la corrida se cortó ahí).
Cada tipo pasó todos los pesos de $\{1,2\}^m$ y 200 vectores al azar con pesos hasta 6.
Falta un criterio finito que pruebe la universalidad de un tipo dado (**abierto**).

## 5. Arreglos de rectas tropicales genuinas (punto 3 del coordinador)

**Arreglo.** Cada punto $p$ de $S$ es una recta tropical con ápice $v_p=(x_p,y_p)$.
Sus rayos van al oeste, al sur y al noreste. El sector de $c$ es $\arg\max(0,\ c_x-x_p,\ c_y-y_p)$.
Los ápices son genéricos de a pares: los $x_p$, los $y_p$ y los $x_p-y_p$ son distintos.
Entonces dos rectas se cortan en un solo punto.
La matroide $S$ se define así: tres o más puntos son colineales si sus rectas tropicales pasan por un mismo punto.
Las caras son las celdas con los tres colores. El coloreo de una cara es el sector de cada recta.

**Enunciado 5.1 (evidencia; prueba abierta).** Esa familia de coloreos es un tipo universal de $S$.
Evidencia: 1.900 arreglos al azar con 4 a 7 rectas y ápices enteros (`exp25.py`).
En los 1.900, $S$ es un espacio lineal y la cantidad de caras es $h_d$.
En los 1.900, el tipo certifica 25 vectores de pesos al azar con pesos ≤4. Hay 1.316 arreglos con rectas de tres puntos.
Consecuencia si se prueba: la conjetura de Stanley con todos los pesos para esa clase de $S$.

**Enunciado 5.1 bis (evidencia).** Agregar una recta tropical genuina es un paso tropical de la sección 3.1.
La firma manda cada cara vieja a una de sus partes; las otras partes y las celdas recién acotadas son caras nuevas.
Evidencia: 727 de 727 pasos en 300 arreglos al azar con órdenes al azar (`exp28.py`).
Entonces, en esa clase, la Conjetura T vale para todo orden si vale el Enunciado 5.1.

**Hecho 5.2 (probado).** En un arreglo así, toda recta de $S$ tiene a lo sumo tres puntos.
Prueba: por un punto pasan a lo sumo tres rayos de direcciones distintas.
Dos rectas tropicales con rayos de igual dirección por ese punto comparten una coordenada. $\square$

**Hecho 5.3 (probado, condicional).** Si vale el Enunciado 5.1, Fano no tiene arreglo genuino. Sale de la Proposición 4.2.

**Ruta de prueba del Enunciado 5.1 (abierto, con partes probadas).**
Sea $\tau_k(c)$ el peso de las rectas tropicales que tienen a $c$ en su sector abierto $k$.
Etiquetá cada vértice $c$ del arreglo con el monomio de exponentes $\tau_k(c)$. Sea $I$ el ideal de esas etiquetas.
Etiquetá cada celda acotada con el mínimo común múltiplo de sus vértices.

- **Probado:** el cruce de las rectas de una recta $L$ de $S$ tiene etiqueta de grado $n-w(L)$.
- **Probado salvo detalles:** una arista sobre la recta tropical de $p$ tiene etiqueta de grado $n-a_p$.
  Razón: vistas desde la arista, las rectas de un extremo y las del otro ocupan sectores distintos.
  Caso escrito: sobre un rayo oeste, las rectas del extremo oeste quedan en el sector 1; las del extremo este, en los sectores 0 y 2.
  Los rayos sur y noreste son análogos; no los escribí.
- **Probado:** la parte acotada de la recta tropical de $p$ es un árbol con $d_p$ cruces.
  Si contiene el ápice, el ápice es un vértice de grado $n-a_p$ y cancela una arista.
  El aporte neto es $(d_p-1)\,y^{n-a_p}$.
- **Evidencia:** cada celda acotada de dimensión 2 tiene etiqueta de grado $n$, igual a $t_F(a)$ por $xyz$.
- **Evidencia:** en 300 arreglos con pesos ≤3, los monomios de grado $\le n-3$ fuera de $I$ son exactamente $\langle t_F(a)\rangle$.
  Además todo monomio de grado $n-2$ está en $I$ (`exp26.py`).
- **Abierto:** el complejo acotado con esas etiquetas es una resolución celular de $I$.
  Es el tipo de teorema de Dochtermann, Joswig y Sanyal para ideales de tipo grueso.
  Por dualidad de Alexander, $I$ corresponde al ideal generado por los tipos gruesos de las celdas.
  Falta verificar que su teorema cubre arreglos no genéricos y rectas repetidas (los pesos).

Si valen los dos últimos puntos, el numerador de $S/I$ es $1-\sum_Ly^{n-w(L)}+\sum_p(d_p-1)y^{n-a_p}+Dy^n$.
Entonces $S/I$ es artiniano, tiene la función de Hilbert $h$ y su zócalo vive en grado $n-3$.
Los monomios fuera de $I$ forman el ideal puro $\langle t_F(a)\rangle$. Eso es el Enunciado 5.1.

**Lectura propuesta por el coordinador (abierto).** Una pila tropical es un arreglo de pseudorrectas tropicales, una por elemento.
La firma monótona es el sector de la recta nueva que contiene cada celda acotada.
Marco: matroides orientadas tropicales (Ardila y Develin; Horn) y subdivisiones mixtas de $n\Delta_2$.
Lo que este texto aporta a esa lectura: el Enunciado 5.1, la Proposición 3.3 y la regla de la recta del paso 3.
No verifiqué que cada firma monótona venga de una pseudorrecta. Tampoco lo contrario.

**Antecedente de Oh (abierto, no verificado).** El coordinador cita a Suho Oh (2013): matroides cotransversales.
En corrango 3 es el caso de $N$ transversal de rango 3. No verifiqué que las pilas tropicales lo contengan.
Vínculo natural: por el Lema 4.1, cada cara de un tipo universal es un producto $X_F\times Y_F\times Z_F$ de bases.

## 6. Ideas que cayeron

El detalle está en `INTENTOS.md`.

- **Falso:** "toda $N$ admite un orden global de actividad". Contraejemplo: PG(2,3) con pesos uno (`orden_global.cpp`, 488.767 nodos).
  Queda un lema **probado**: para toda palabra, los monomios de actividad tienen el conteo $h$ (`actividad.py`).
  Queda un criterio **probado, con control**: con pesos uno, el orden vale si y sólo si
  $r_k(j+1)\in\{0,\min(r_k(j),r_{k-1}(j))+1\}$, con $r_k(j)=\#\{i<j:p_i\in\overline{p_jp_k}\}$.
- **Evidencia negativa:** los pisos no puros no agregan órdenes de borrado: 10.477 instancias, 0 rescates (`nps.py`, `exp2.py`).
- **Falso:** "con pesos genéricos todo ideal puro es una pila en tres ejes".
  Cuatro puntos genéricos con pesos 1, 2, 4, 8 tienen 270 certificados; 54 no se pelan por ningún eje (`pelar.py`).
  Ejemplo: $T=\{x^3y^9,\ x^7yz^4,\ x^{11}z\}$.
- **Falso:** "todo certificado se infla en todo punto": 10.108 de 40.788 pares fallan (4 puntos, pesos ≤3).
  Causa: certificados accidentales por coincidencias de pesos.
- **Falso:** reglas canónicas de actividad para todo orden (`reglas_act.py`).

## 7. Conjetura final y plan de prueba

**Conjetura única propuesta: la Conjetura T tipada** (sección 3.2). Su enunciado completo está en la sección 3.1.

Por qué esta y no la Conjetura A.

- Toda pila real es una pila tropical. La existencia es más fácil.
- Vale, en las pruebas, para todo orden. Eso permite una inducción elemento por elemento.
- Sobrevive donde cayeron las reglas: órdenes prescritos, primer centro prohibido, PALOMAR hasta $m=3$, Fano con pesos dispares.

**Invariante candidato para la inducción (abierto).** El estado es un tipo parcial: caras con sectores guardados.
Invariante: para cada punto presente $p$ existe una partición monótona $s^p$ de $\mathbb N^3$ con tres propiedades.
(I1) $s^p$ coincide con lo guardado para $p$ en cada cara.
(I2) $s^p$ cumple (C1).
(I3) $H_{\Gamma\cap Y^p}=H_{N/p}$, con $Y^p$ la recta tropical de $s^p$.
Con (I1) a (I3), el Corolario 2.2 da gratis toda repetición de $p$.
Falta probar que el invariante se puede conservar al insertar un punto nuevo o al repetir otro punto.
Aviso: la versión débil "cada punto admite algún inflado" no se conserva en corridas voraces (`exp13.py`).

Plan.

| Paso | Contenido | Estado |
|---|---|---|
| 1 | Teoremas 2.1 y 2.3: cada paso es un problema sobre una recta tropical. | Probado. |
| 2 | Probar el Enunciado 5.1. Dos rutas: el Teorema 2.3 paso a paso (Enunciado 5.1 bis), o la resolución celular de la sección 5. | Abierto. Evidencia: 1.900 arreglos y 727 pasos. |
| 3 | Probar que el invariante (I1) a (I3) se conserva. Es el centro del problema. | Abierto. |
| 4 | Pasar de rectas genuinas a pseudorrectas: usar matroides orientadas tropicales y subdivisiones mixtas. | Abierto. |
| 5 | Casos de prueba, en orden: uniforme (Proposición 3.3), rectas de tres puntos, Fano. | Uniforme: probado salvo detalles. |
| 6 | Refutación: PALOMAR con $m=4$, la instancia de `OBSTRUCCION_C`, búsqueda adversaria con masas grandes. | Sin fallas. $m=4$ indeciso. |

Riesgo principal: T puede fallar en instancias grandes. En ese caso queda la forma débil.

## 8. Programas

| Archivo | Qué hace |
|---|---|
| `tropical.py`, `exp6.py`, `exp22.py` | Sectores, $\psi$, recta $Y$, (C1); controles de los teoremas. |
| `camino.py`, `exp8.py` | Firmas monótonas, numeradores exactos, caminos de inflado. |
| `insercion.py`, `exp9.py` | Inserción tropical de un punto; primeros centros prohibidos. |
| `construir.py` | Pilas tropicales con orden prescrito (búsqueda exhaustiva). |
| `tropical.cpp`, `trop_run.py` | El mismo buscador en C++ y su lanzador con verificación. Modos: 0 libre, 1 ejes, 2 tipada. |
| `exp11.py` a `exp24.py`, `exp27.py`, `lote.sh`, `lote2.sh`, `reintentar*.py`, `caso*.py` | Pruebas de la Conjetura T. |
| `exp25.py`, `exp26.py`, `exp28.py` | Arreglos de rectas tropicales genuinas, su ideal de vértices y sus pasos (sección 5). |
| `universal.py` | Tipos universales. |
| `pelar.py`, `exp3.py`, `exp4.py` | Todos los certificados chicos y prueba de pelado. |
| `actividad.py`, `orden_global.cpp`, `exp1.py`, `exp5.py`, `nps.py`, `exp2.py`, `reglas_act.py`, `exp7.py`, `exp10.py`, `exp13.py`, `exp17.py` | Ideas descartadas. |

Compilación: `g++ -O2 -std=c++17 -o tropical_cpp tropical.cpp`. El binario `tropical_cpp_t` es el mismo programa.
Los programas importan `geom.py` de `../../avances-2026-11-28/estrategia`.

## 9. Límites

- Ningún resultado tiene revisión independiente.
- La Conjetura T no está probada en ninguna familia infinita nueva. El caso uniforme ya era conocido por pilas reales.
- El buscador en C++ corta por cotas. Un "no" suyo se debe revisar con `construir.py`. No hubo ningún "no".
- Las pruebas con masas grandes son pocas. PALOMAR con $m=4$ quedó indeciso.
- La variante tipada se probó menos que la variante libre.
- Las Proposiciones 3.2 y 3.3 tienen sólo un argumento breve.
- Los datos del coordinador (puntos 1, 2, 4 y 5 de su mensaje) no se revisaron aquí.
