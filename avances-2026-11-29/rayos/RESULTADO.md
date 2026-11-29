# Un punto pesado en la recta final: tablero de rayos y pegado transversal

Fecha: 29 de noviembre de 2026. Revisión: solo IA y cómputo. Falta revisión independiente.
Las rutas son relativas a la carpeta base del proyecto.
`C27` abrevia `continuacion-2026-11-27/informe.md`. `TR` abrevia `continuacion-ponderada/raiz/TABLERO_DE_RAYOS.md`.

## 0. Resumen

Objetivo: $h(N(a)^*)$ es O-sucesión pura para todo $N$ simple de rango 3 y todo peso $a$ en un punto $p$.
El teorema general **no queda probado**. Quedan probados cuatro criterios complementarios y la independencia del peso.

| Resultado | Estado |
|---|---|
| Lema 0: balance (N) para pilas finas, con prueba propia | probado |
| Teorema 1: una pared con torre da una pila fina para **todo** $a\ge1$ | probado |
| Teorema 2: si $a\ge W$, toda pila fina con $p$ en la recta final es una pared con torre | probado |
| Corolario 2.1: el problema no depende de $a$. No hace falta monotonía en $a$ | probado |
| Teorema 3: equivalencia con una pila del espacio simple con últimas partes prescritas | probado |
| Teorema 10 (criterio ralo): el algoritmo T termina si $e\ge\lfloor k/2\rfloor+\binom J2+J\,g_2$ | probado |
| Corolario 12: alcanza $W\ge3H(H-1)$ | probado |
| Teorema 17 (criterio denso, **nuevo**): pegado transversal de la pila D′ de $N\setminus p$ con un tablero de torre | probado, usa el Teorema A de `C27` |
| Corolarios 18 y 19: condiciones numéricas explícitas para el pegado | probado |
| Corolario 20: si toda recta que evita $p$ tiene a lo sumo 3 puntos, vale para todo $a$ | probado |
| Todo par $(N,p)$ hasta 10 puntos, con $N\setminus p$ no colineal, cumple el Corolario 18, el 19 o el 20 | cómputo exhaustivo; ideales verificados contra $h$ |
| El algoritmo T termina para toda recta $L$ por $p$, hasta 10 puntos y en 54.728 perfiles grandes | cómputo |
| Lema 21 y Corolario 22: D′ y pegado con cualquier recta final de $N\setminus p$, bajo un presupuesto numérico | probado |
| Lema 23: forma numérica de la terminación, para tableros con huecos y demandas arbitrarios | probado; 200.000 controles al azar |
| Teorema 24 (criterio intermedio, **nuevo**): cadena forzada desde un nivel; mejora el presupuesto (B) | probado |
| Lema 25, Teorema 26 y Corolario 27 (**nuevo**): presupuesto (B′) con la primera ronda; cobra $q_1$ por hueco en lugar de $J$ | probado; 200.000 controles al azar |
| Unión con los criterios de la carpeta `pared` (sección 14): no cubre todo; quedan 2 pares de PG(2,8), de 43 y 48 puntos | falso que cubra, con la evaluación hecha; ejemplos con cómputo |
| En esos 2 pares el algoritmo T termina y su ideal coincide con $h$: la conjetura vale allí para todo $a$ | probado con cómputo (Lema 4 y Teorema 1) |
| El teorema para toda geometría | **abierto** |

Qué queda. Geometrías que no cumplen ningún criterio.
Fuera de los criterios de esta carpeta, el menor par que conozco tiene 41 puntos (`registros/caza2_24.log`).
Fuera de la unión con `pared`, el menor tiene 43 puntos: seis rectas de PG(2,8), tres por $p$ y tres que evitan $p$ (sección 14).
En todos el algoritmo T termina.
Para esas geometrías el rango abierto por criterios cerrados es todo $a\ge6$. No existe un $a_0$ que ayude (Corolario 2.1).

## 1. Marco y notación

$N$ es un espacio lineal simple de rango 3 con $m$ puntos. $p$ es un punto. $W=m-1$.
$N(a)$ es $N$ con peso $a\ge1$ en $p$ y peso uno en el resto. Su masa es $n=W+a$.
Los **rayos** son las rectas por $p$. Sus tamaños sin $p$ son $g_1\ge\dots\ge g_t$, con $t\ge2$ y $\sum g_i=W$.
Las **exteriores** son las rectas que evitan $p$, incluidas las de dos puntos. Son $e$. Su tamaño máximo es $H$.
Para $\mu\ge1$, $b_\mu$ cuenta las exteriores de tamaño mayor que $\mu$. Así $b_1=e$.
$E_i=\sum_{\rm ext}(\ell-1-i)^+$ para $i\ge1$. Vale $E_i=0$ si y sólo si $i\ge H-1$.

Hechos básicos.

- (H1) Una exterior corta cada rayo a lo sumo una vez. Luego $H\le t$.
- (H2) Cada par de puntos en rayos distintos está en una única exterior. Luego $\sum_{\rm ext}\binom{\ell}{2}=\sum_{i<j}g_ig_j$.

**Pila fina.** Es una lista de composiciones $\pi_1,\dots,\pi_k$. La composición $\pi_s$ tiene suma $n-s$ y al menos dos partes.
Un *corte* es una suma parcial propia. Ventana: cada corte $l'$ de $\pi_{s+1}$ tiene un corte $l$ de $\pi_s$ con $l'\le l\le l'+1$.
Para una composición $\pi$ de $M$ con cortes $l$, su escalera es $E(\pi)=\bigcup_l[0,M-l)\times[0,l)$.
El ideal de la pila es $\Gamma=\bigcup_sE(\pi_s)\times\{s-1\}$.
Es el caso de espesores uno de `avances-2026-11-28/estrategia/PROPUESTA.md`, sección 1.

# Parte I. El tablero de rayos

En esta parte fijamos un rayo $L$, la recta final. Ponemos $r=g_L$ y $k=W-r$.

## 2. Lema 0: balance de una pila fina

Sea $c_\mu$ la cantidad total de partes de tamaño $\mu$ en los pisos.
Sea $\lambda_\mu$ la cantidad de rectas de $N(a)$ de masa $\mu$. Sea $\pi_\mu=(t-1)[a=\mu]$.

**Lema 0.** $\Gamma$ es un ideal de orden puro de grado $n-3$.
Su función de Hilbert es $h(N(a)^*)$ si y sólo si, para $3\le\mu\le n-1$,
$$c_{\mu-1}-c_\mu+[\,n-k=\mu\,]=\lambda_\mu-\pi_\mu.\tag{N}$$

*Prueba.* Cierre. Sea $l'$ un corte de $\pi_{s+1}$ y $l$ su testigo. Entonces $l\ge l'$ y $n-s-l\ge n-s-1-l'$.
El rectángulo de $l'$ cabe en el de $l$. Luego $E(\pi_{s+1})\subseteq E(\pi_s)$ y $\Gamma$ es cerrado.
Pureza. Un maximal de $\Gamma$ a altura $s-1$ es una esquina de $E(\pi_s)$. Las esquinas son $(n-s-l-1,\,l-1)$.
Su grado total es $n-3$.
Serie. Para una composición de $M$ con $d$ partes $w_i$ vale (`C27`, sección 4)
$$(1-y)^2P_E=1-\sum_iy^{M-w_i}+(d-1)y^M.$$
Sumando los pisos con el factor $y^{s-1}$,
$$(1-y)^3P_\Gamma=1-y^k-\sum_{\mu\ge1}c_\mu\,(y^{n-1-\mu}-y^{n-\mu})+(\text{términos de grado }n-1\text{ y }n).$$
El coeficiente de $y^{n-\mu}$, con $3\le\mu\le n-1$, es $c_\mu-c_{\mu-1}-[n-k=\mu]$.
Para el dual, sea $Z(x)=\sum_{A\text{ genera}}(x-1)^{|A|}$. Los no generadores caben en una recta.
Contando por rectas y corrigiendo las clases de puntos y el vacío,
$$(1-y)^3H_{N(a)}=1-\sum_{F}y^{n-\text{masa}(F)}+\sum_{x}(d_x-1)(y^{n-a_x}-y^n)+(\#\text{rectas}-1)\,y^n.\tag{Z}$$
Aquí $d_x$ cuenta las rectas por el punto $x$ y $a_x$ es su peso.
El coeficiente de $y^{n-\mu}$, con $3\le\mu\le n-1$, es $-\lambda_\mu+\pi_\mu$. Los puntos de peso uno caen en grado $n-1$.
Ambos polinomios, $P_\Gamma$ y $H_{N(a)}$, tienen grado a lo sumo $n-3$.
Si los numeradores coinciden hasta grado $n-3$, la diferencia $P_\Gamma-H$ multiplicada por $(1-y)^3$ empieza en grado $n-2$.
Su término más bajo es el de $P_\Gamma-H$. Luego $P_\Gamma=H$. La recíproca es inmediata. $\square$

**Conteo.** Sumando (N) desde $\mu+1$ hacia arriba, para $\mu\ge2$,
$$c_\mu=\#\{\text{rectas de masa}>\mu\}-(t-1)[a>\mu]-[\,n-k>\mu\,].\tag{C}$$
(N) vale si y sólo si vale (C) para todo $\mu\ge2$.

## 3. Pared, torre y el Teorema 1

**Torre.** Una torre para $(N,p,L)$ es una sucesión $j_1,\dots,j_k$ de enteros no negativos.
Su multiconjunto es la unión de $\{0,1,\dots,g_i-1\}$ sobre los rayos $i\ne L$.
Ponemos $H_s=W-s-j_s$. Lo llamamos capacidad del piso $s$.

**Pared.** Una pared para una torre es una lista de composiciones $\omega_1,\dots,\omega_k$ con estas condiciones.

- (P1) $\omega_s$ tiene suma $H_s\ge1$.
- (P2) Cada suma parcial de $\omega_{s+1}$, incluido su total, es una suma parcial de $\omega_s$ o una de ellas menos uno. Aquí las sumas parciales de $\omega_s$ incluyen su total.
- (P3) Para cada $\mu\ge2$, las partes de tamaño $\mu$ de todas las $\omega_s$ son exactamente $b_\mu$.

Una **pared de dos lados** es un par de listas $(\omega^I_s)$, $(\omega^D_s)$, con masas $x_s+\rho_s=H_s\ge1$.
Cada lista cumple (P2) por separado. El conteo (P3) se toma sobre las dos listas juntas.
Una composición vacía tiene masa cero y ninguna suma parcial.
Un **tablero** para $(N,p,L)$ es una torre con una pared, de uno o dos lados.

**Teorema 1.** Sea un tablero para $(N,p,L)$. Para cada $a\ge1$ ponemos
$$\pi_s=\big(\omega^I_s,\ a+j_s,\ \overline{\omega^D_s}\big),$$
donde la barra invierte el orden. Entonces $(\pi_s)$ es una pila fina de $N(a)$ y su ideal tiene función de Hilbert $h(N(a)^*)$.
Así $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* La suma de $\pi_s$ es $H_s+a+j_s=n-s$. Hay al menos dos partes porque $H_s\ge1$.
Ventanas. Los cortes de $\pi_s$ son de dos tipos.
Izquierdos: las sumas parciales positivas de $\omega^I_s$, incluido $x_s$.
Derechos: los valores $n-s-d$, con $d$ suma parcial positiva de $\omega^D_s$, incluido $\rho_s$.
Sea $l'$ un corte izquierdo de $\pi_{s+1}$. Por (P2) hay una suma parcial $l$ de $\omega^I_s$ con $l\in\{l',l'+1\}$. Es un corte izquierdo de $\pi_s$.
Sea $l'=n-s-1-d'$ un corte derecho. Por (P2) hay una suma parcial $d\in\{d',d'+1\}$ de $\omega^D_s$.
Entonces $l=n-s-d\in\{l'+1,l'\}$ es un corte derecho de $\pi_s$.
Conteo. Las partes de la torre miden $a+j_s$. Para $\mu\ge2$ aportan $\#\{i\ne L:a\le\mu\le a+g_i-1\}$.
Las paredes aportan $b_\mu$. El segundo miembro de (C) es
$$b_\mu+\#\{i:a+g_i>\mu\}-(t-1)[a>\mu]-[a+g_L>\mu].$$
Si $\mu<a$, los tres últimos términos dan $t-(t-1)-1=0$ y la torre no aporta.
Si $\mu\ge a$, dan $\#\{i\ne L:g_i>\mu-a\}$, que es el aporte de la torre.
Vale (C), luego (N). El Lema 0 termina la prueba. $\square$

**Consecuencias de (P2).** Los totales cumplen $x_{s+1}\le x_s$ y $\rho_{s+1}\le\rho_s$.
Entonces $H_{s+1}\le H_s$, es decir $j_{s+1}\ge j_s-1$: la torre baja de a uno.
Además $H_k=g_L-j_k\ge1$, es decir $j_k\le g_L-1$.

## 4. Teorema 2: la forma está forzada

**Teorema 2.** Sea $a\ge W$. Sea $(\pi_s)$ una pila fina de $N(a)$ con masa final $a+g_L$ e ideal con función de Hilbert $h(N(a)^*)$.
Entonces $(\pi_s)$ tiene la forma del Teorema 1: una torre y una pared de dos lados para $(N,p,L)$.

*Prueba.* Hay $k=W-g_L$ pisos. Vale (C) por el Lema 0.
Partes grandes. Sea $\mu\ge a$. Ninguna exterior mide más que $\mu$, pues $\ell\le t\le W\le a$.
(C) da $c_\mu=\#\{i:g_i>\mu-a\}-[g_L>\mu-a]=\#\{i\ne L:g_i>\mu-a\}$.
Sumando sobre $\mu\ge a$ hay $\sum_{i\ne L}g_i=k$ partes de tamaño al menos $a$.
Dos de ellas suman $2a>W+a-1\ge n-s$. Cada piso tiene a lo sumo una. Luego cada piso tiene exactamente una.
La escribimos $a+j_s$. El conteo anterior dice que $(j_s)$ es una torre.
Lados. La parte grande ocupa $[x_s,y_s)$. Vale $x_s\le n-s-a=W-s$ e $y_s\ge a$.
Sea $l'$ un corte de $\pi_{s+1}$ y $l\in\{l',l'+1\}$ su testigo en $\pi_s$.
Si $l'\le x_{s+1}$ y $l\ge y_s$: $a\le l\le l'+1\le W-s<a$. Absurdo.
Si $l'\ge y_{s+1}$ y $l\le x_s$: $a\le l'\le l\le W-s<a$. Absurdo.
Los testigos quedan del mismo lado. A la izquierda eso es (P2) para las sumas parciales, incluido $x_{s+1}$ si es positivo.
A la derecha medimos desde el extremo derecho: $d'=n-s-1-l'$ y $d=n-s-l\in\{d',d'+1\}$. Es (P2).
Conteo. Las partes de las paredes miden menos que $W\le a$. Para $2\le\mu<a$, (C) da $c_\mu=b_\mu+t-(t-1)-1=b_\mu$.
Las masas cumplen $x_s+\rho_s=n-s-a-j_s=H_s$, y $H_s\ge1$ porque hay dos partes. $\square$

**Corolario 2.1 (el peso no importa).** Para $(N,p,L)$ son equivalentes:

1. existe un tablero (de uno o dos lados);
2. $N(a)$ tiene una pila fina con recta final $L$ y función de Hilbert $h$, para todo $a\ge1$;
3. lo mismo para algún $a\ge W$.

*Prueba.* (1)⇒(2) es el Teorema 1. (3)⇒(1) es el Teorema 2. $\square$

Lectura. Las observaciones 1 y 2 del encargo son correctas y quedan probadas.
La observación 3 se disuelve: no hay un régimen intermedio de $a$.
Un tablero resuelve todos los pesos a la vez. Sin tablero no hay pila fina con $p$ en la recta final para ningún $a\ge W$.
El problema es finito para cada $(N,p,L)$ y no menciona $a$.
El Lema E de `avances-2026-11-28/un-punto-pesado-2/RESULTADO.md` queda contenido en el Teorema 1.

## 5. Teorema 3: versión de peso uno

**Teorema 3.** $(N,p,L)$ tiene un tablero de un lado si y sólo si el espacio simple $N$ tiene una pila fina con estas propiedades.
Tiene $k=W-g_L$ pisos e ideal con función de Hilbert $h(N^*)$.
Para cada $c\ge1$, exactamente $\#\{i\ne L:g_i>c\}$ pisos tienen última parte de tamaño $c+1$.

*Prueba.* (⇒) Es el Teorema 1 con $a=1$ y pared de un lado.
(⇐) Sea $1+j_s$ la última parte del piso $s$ y $\omega_s$ el resto. Los pisos restantes tienen $j_s=0$ y son $t-1$. Es una torre.
Un corte de $\pi_{s+1}$ es a lo sumo $H_{s+1}$. Su testigo es un corte de $\pi_s$, luego a lo sumo $H_s$. Vale (P2).
Por (C) con $a=1$, las partes de tamaño $\mu\ge2$ son $b_\mu+\#\{i\ne L:g_i+1>\mu\}$. La torre aporta el segundo término. Vale (P3). $\square$

**Lectura con D′.** El Teorema A de `C27` da pilas finas de $N$ con cadenas.
El tablero pide además una parte final con tamaños prescritos.
Con torre no creciente esa parte es una cadena forzada (sección 6).
Así el tablero de rayos es D′ para $N$ con $L_0=L$ y una cadena forzada.

## 6. Modelo de cadenas y algoritmo T

**Torre no creciente.** Sea $h=\max_{i\ne L}g_i-1$. Para $1\le u\le h$ sea
$$z_u=\sum_{i\ne L}(g_i-u)^+,\qquad j_s=\#\{u:z_u\ge s\}.$$
Vale $z_u-z_{u+1}=\#\{i\ne L:g_i\ge u+1\}\ge1$ y $z_1=k-(t-1)<k$.
La cantidad de pisos con $j_s\ge c$ es $z_c$. Coincide con el multiconjunto pedido. Es una torre.
Sea $Z=\{z_1,\dots,z_h\}$. Entonces $H_s-H_{s+1}=1$ si $s\notin Z$ y $0$ si $s\in Z$. Además $H_k=r$.

**Tablero de filas.** Para cada altura $y\le H_1$ hay una fila de longitud $\#\{s:H_s\ge y\}$.
Hay $r$ filas de longitud $k$ y una fila de cada longitud de $[1,k-1]\setminus Z$.
Los valores de $Z$ son los **huecos**. Hay $H_s$ filas de longitud al menos $s$.

**Demandas.** $J=H-2$ y $E_i$ para $1\le i\le J$. Vale $E_i-E_{i+1}=\beta_i:=b_{i+1}$.

**Cadenas.** Una cadena es una lista $(\lambda_1,\dots,\lambda_q)$ de enteros de $[1,k]$, con $1\le q\le J$.
Cumple $\lambda_i>\lambda_{i+1}$ o $\lambda_i=\lambda_{i+1}=k$. Pedimos a la familia de cadenas:

- (C1) las etiquetas de nivel $i$ suman $E_i$;
- (C2) para cada piso $s$, $T(s):=\sum_{\lambda_1\ge s}\big(1+\#\{i:\lambda_i\ge s\}\big)\le H_s$.

(C2) equivale a ubicar cada etiqueta en una fila distinta y suficiente, dos filas para la primera.
Es el teorema de Hall para familias anidadas.

**Lema 4.** Una familia de cadenas con (C1) y (C2) da una pared de un lado para la torre no creciente.

*Prueba.* El ladrillo de una cadena mide $1+\#\{i:\lambda_i\ge s\}$ en los pisos $s\le\lambda_1$. Después no existe.
El piso $s$ tiene los ladrillos vivos y $H_s-T(s)\ge0$ unidades. Fijamos un orden inicial cualquiera.
Paso de $s$ a $s+1$, con $s<k$. Las etiquetas menores que $k$ de una cadena son distintas.
Cada ladrillo pierde a lo sumo una unidad. Llamamos afectados a los que pierden.
Sea $\delta=H_s-H_{s+1}\in\{0,1\}$. Cambiamos cada afectado $w$ por $(w-1,1)$.
Si $\delta=1$ y hay afectados, el último afectado pasa solo a $w-1$.
Si $\delta=1$ y no hay afectados, quitamos una unidad. Existe: $T(s+1)=T(s)\le H_{s+1}=H_s-1$.
Un ladrillo que llega a tamaño uno es una unidad. La masa nueva es $H_{s+1}$.
(P2). Antes del lugar donde se pierde masa, cada suma parcial nueva es una anterior o el fin de un afectado menos uno.
Después de ese lugar no hay afectados. Cada suma parcial nueva es una anterior menos uno, incluido el total.
(P3). En el piso $s$ las partes de tamaño al menos $i+1$ son las cadenas con $\lambda_i\ge s$.
Sumando sobre $s$ dan $E_i$. Las de tamaño exacto $\mu\ge2$ son $E_{\mu-1}-E_\mu=b_\mu$.
(P1). $H_s\ge H_k=r\ge1$. $\square$

**Algoritmo T.** Es D′ (`C27`, sección 2) sobre el tablero con huecos y las demandas $E_i$.
Los niveles activos son $1,\dots,p$, con necesidades $\nu_i$. Al comienzo $p=J$ y $\nu_i=E_i$.
Las filas libres son $f_0\ge f_1\ge\cdots$.

1. Si todas las necesidades son cero, terminar. Si falta la fila $f_p$, fallar.
2. Ofertas: $u_i=\min(k,f_p+p-i)$, para $0\le i\le p$. Sea $q$ el mayor prefijo con $\nu_i\ge u_i$ para $i\le q$.
3. Si $q>0$: cada nivel $i\le q$ paga $u_i$. Se retiran las filas $f_0,\dots,f_q$.
4. Los niveles $q+1,\dots,p$ salen. Cada resto positivo $\rho$ es una etiqueta final.
   Retira la menor fila libre de longitud al menos $\rho$; dos filas si es el nivel 1. Esas filas son **reservas**.
5. Los pagos de la ronda, por nivel, forman una cadena. Poner $p=q$ y repetir.

Vale $u_i\le f_i$: las longitudes menores que $k$ son distintas. Los huecos solo agrandan las distancias.

**Torre forzada por rayo.** El rayo $i\ne L$ aporta a la torre los tamaños $a+g_i-1,\dots,a$.
Con torre no creciente las torres de todos los rayos se funden en una cadena: etiqueta $z_u$ en el nivel $u$.
En el lenguaje de $N$ simple ($a=1$), el tablero D′ con $L_0=L$ tiene $r+1$ filas de longitud $k$ y la escalera completa.
La cadena forzada ocupa una fila de longitud $k$ y las filas de longitudes $z_u$. Su desperdicio es cero.
Quitar esas filas da el tablero con huecos. Las demandas bajan de $R_i=E_i+z_i$ a $E_i$.

## 7. Identidad de desperdicio

Ponderamos doble el nivel 1. El área del tablero es $\sum_sH_s$.

**Lema 5.** Valen las siguientes afirmaciones.

- (a) $k\ge h+J+1$. En particular $J\le k-1$.
- (b) $\sum_sH_s=\sum_{i<j}g_ig_j=2E_1+E_2+\cdots+E_J+e$.
- (c) Para $1\le i\le J$ y $B=\beta_i$: $E_i-k\le\binom B2-iB$.
- (d) Si $L$ es un rayo mayor ($g_L\ge g_i$ para todo $i$), las filas iniciales cumplen $f_j\ge k-j$.

*Prueba.* (a) Hay un rayo de $h+1$ puntos y otros $t-2$ rayos fuera de $L$. Luego $k\ge h+1+(t-2)$. Por (H1), $J=H-2\le t-2$.
(b) $\sum_sH_s=kW-\binom{k+1}2-\sum_{i\ne L}\binom{g_i}2=\binom W2-\sum_i\binom{g_i}2=\sum_{i<j}g_ig_j$.
Por (H2) es $\sum_{\rm ext}\binom\ell2$. Una exterior de tamaño $\ell$ aporta $\binom\ell2$ a $2E_1+E_2+\cdots+E_J+e$.
(c) Tomamos las $B$ exteriores con $\ell\ge i+2$. Cada una tiene al menos $\ell-1$ puntos fuera de $L$.
Un punto en $v$ de ellas aporta $v-1\le\binom v2$ repeticiones. Dos rectas comparten a lo sumo un punto.
Luego $\sum(\ell-1)\le k+\binom B2$. Restamos $iB$.
(d) Las primeras $r$ filas miden $k$. Para $j\ge r$, a lo sumo $h$ huecos preceden a la fila $j$.
Entonces $f_j\ge k-(j-r+1)-h\ge k-j$, pues $r\ge h+1$. $\square$

**Desperdicio.** Sea $D$ la longitud retirada menos el pago ponderado acumulado. En todo momento
$$\text{demanda ponderada}+e=\text{área libre}+D.\tag{I}$$
Al comienzo es (b). Cada retiro la conserva. Los aportes a $D$ son:

- ronda regular ($q>0$): $(u_0-u_1)+\sum_{i=0}^q(f_i-u_i)$;
- salida con resto $\rho>0$ y fila $w$: $w-\rho$ por cada fila retirada.

**Lema 6 (cargos).** En una ronda regular, $f_i-u_i$ es a lo sumo la cantidad de huecos y reservas en $(f_p,f_i)$.
En una salida, cada longitud de $[\rho,w)$ es un hueco o una reserva.
En todo momento, cada longitud menor que una fila libre es una fila libre, un hueco o una reserva.

*Prueba.* Un retiro regular toma las filas mayores. Si una longitud se retiró en forma regular, no queda libre ninguna fila mayor.
Entonces las longitudes faltantes debajo de una fila libre son huecos o reservas.
Si $f_i<k$, entre $f_p$ y $f_i$ hay $f_i-f_p-1$ longitudes y a lo sumo $p-i-1$ libres.
Faltan al menos $f_i-f_p-(p-i)=f_i-u_i$. Si $f_i=k$ y $u_i<k$, entre $f_p$ y $k$ faltan al menos $k-f_p-(p-i)$.
En una salida, $w$ es la menor fila libre suficiente. $\square$

Cada unidad de $D$, salvo los términos $u_0-u_1$, se carga así a un hueco o a una reserva.
El cargo usa una fila retirada mayor que ese hueco o reserva. Para un hueco o reserva fijo, las filas usadas son distintas.

## 8. Terminación con presupuesto (criterio ralo)

Ponemos $g_2=\max_{i\ne L}g_i=h+1$.

**Lema 7 (alcanzan las filas).** Supongamos
$$e\ \ge\ \Big\lfloor\frac k2\Big\rfloor+\binom J2+J\,g_2.\tag{B}$$
Si las rondas anteriores terminaron bien, existe $f_p$ al comenzar toda ronda con demanda positiva.

*Prueba.* Supongamos una primera ronda con demanda positiva y $m\le p$ filas libres.
Términos $u_0-u_1$. Valen 0 o 1. Valen 1 sólo si $u_1<k$. Entonces $f_p<k$ y hay a lo sumo $p+f_p=u_1+1\le k$ filas libres.
Cada ronda regular retira al menos dos filas. Esos términos suman a lo sumo $\lfloor k/2\rfloor$.
Reservas. Hay $z\le J-p$, pues cada salida anterior bajó $p$ y el nivel 1 sigue activo.
Las numeramos por orden de creación. Fijemos la reserva número $\ell$.
Sea $A$ la primera ronda posterior que comienza con a lo sumo $p'$ filas libres mayores que ella. Aquí $p'$ son sus niveles activos.
Existe porque la ronda de falla tiene $m\le p$ filas.
Un cargo regular a la reserva pide $f_{p''}$ menor que ella. Esa ronda tiene a lo sumo $p''$ filas mayores. No es anterior a $A$.
Antes de $A$ sólo la cargan salidas posteriores a su creación. Son a lo sumo $z'-\ell$, con $z'$ las reservas al comenzar $A$.
Desde $A$ quedan a lo sumo $p'$ filas mayores. Cada una la carga a lo sumo una vez, o queda libre al final.
Como $z'+p'\le J$, la reserva recibe a lo sumo $J-\ell$ cargos, contando los pares finales.
Huecos. El mismo argumento con creación en el instante cero da a lo sumo $z'+p'\le J$ cargos por hueco.
Ninguna fila libre mide $k$. Si una midiera $k$, ningún retiro regular habría tocado longitudes menores.
Quedarían al menos $1+(k-1-h)-z\ge k-h-J+p\ge p+1$ filas, por el Lema 5(a). Absurdo.
Sea $X$ la cantidad de pares (hueco o reserva, fila libre mayor). Por el Lema 6, el área libre es $\binom{m+1}2+X$.
Sumando los cargos,
$$D+X\le\Big\lfloor\frac k2\Big\rfloor+\sum_{\ell=1}^{z}(J-\ell)+Jh\le\Big\lfloor\frac k2\Big\rfloor+\binom J2-\binom p2+Jh.$$
Por (I) y (B), la demanda ponderada es a lo sumo $\binom{p+1}2-\binom p2-J=p-J\le0$. Contradice la demanda positiva. $\square$

**Lema 8 (vida).** Sea $L$ un rayo mayor. Si el nivel $i\ge2$ está activo con $\nu_i>0$, entonces $\nu_{i-1}>\nu_i$.
Suponemos que las rondas anteriores terminaron bien.

*Prueba.* Al comienzo la diferencia es $\beta_{i-1}>0$. Los dos niveles fueron regulares en toda ronda anterior.
La diferencia baja $u_{i-1}-u_i$ por ronda: uno si $u_i<k$ y cero si $u_i=k$.
Primera ronda. Por los Lemas 5(a) y 5(d), existe $f_J\ge k-J$. Luego $u_i\ge k-i$.
Sea $c$ la cantidad de rondas anteriores, posteriores a la primera, con $u_i<k$.
En una de ellas quedan a lo sumo $p+f_p=u_i+i$ filas libres.
Si faltan $d$ de esas rondas, contando esa, se necesitan $(i+1)d$ filas: cada una retira $f_0,\dots,f_i$.
Luego $u_i\ge(i+1)d-i$. Sumando sobre $d=1,\dots,c$ y agregando la primera ronda,
$$E_i>(k-i)+c+(i+1)\binom c2.$$
Con $v=\beta_i$ y el Lema 5(c): $c+(i+1)\binom c2<\binom v2-i(v-1)$.
El primer miembro crece con $c$. En $c=v-1$ supera o iguala al segundo: la diferencia es $iv(v-1)/2\ge0$.
Entonces $c\le v-2$. Contando la primera ronda hubo a lo sumo $v-1$ bajas.
La diferencia actual es al menos $\beta_{i-1}-(v-1)\ge1$. $\square$

**Proposición 9.** Sea $L$ un rayo mayor y valga (B). El algoritmo T termina.
Sus cadenas son válidas y cumplen (C1) y (C2).

*Prueba.* Inducción sobre las rondas, como en la Proposición 4 de `C27`.
El Lema 7 da las ofertas. Si $q<p$, el nivel $q+1$ tiene $\nu_{q+1}<u_{q+1}$.
Por el Lema 8 los restos positivos decrecen estrictamente y preceden a los ceros.
Las ofertas bajan a lo sumo uno por nivel. Cada resto positivo queda debajo de su oferta $u_i\le f_i$.
Las filas $f_{q+1},\dots,f_p$ no se retiran en la parte regular. El nivel 1, si sale, dispone de $f_0$ y $f_1$.
Hay una asignación de filas distintas. Elegir la menor suficiente la conserva por intercambio.
Los pagos regulares decrecen estrictamente salvo empates en $k$. El primer resto queda debajo del último pago regular.
Cada ronda regular retira al menos dos filas. Una ronda sin prefijo termina el proceso.
Se pagan exactamente las $E_i$: vale (C1). Cada etiqueta ocupa filas propias y suficientes: vale (C2). $\square$

**Teorema 10 (criterio ralo).** Sea $L$ un rayo mayor por $p$. Si vale (B), entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* Proposición 9, Lema 4 y Teorema 1. Si $J\le0$ no hay demandas y la pared es de unidades. $\square$

**Lema 11 (cotas para $e$).** Sea $L$ un rayo mayor y $H\ge3$.

- (i) $e\ge g_Lg_2$.
- (ii) $e\ge W-H+1$.
- (iii) $e\ge Wk/(H(H-1))$.

*Prueba.* (i) Cada par formado por un punto de $L$ y uno del segundo rayo está en una exterior. Una exterior contiene a lo sumo un par así.
(ii) Sea $M$ una exterior de $H$ puntos. Sea $y$ un punto fuera de $M$, distinto de $p$.
Las rectas de $y$ a los puntos de $M$ son $H$ y distintas. A lo sumo una pasa por $p$.
Hay al menos $H-1$ exteriores por $y$ que cortan $M$. Una exterior distinta de $M$ tiene a lo sumo $H-1$ puntos fuera de $M$.
Contando incidencias, las exteriores que cortan $M$ son al menos $W-H$. Se suma $M$.
(iii) $\sum_{i<j}g_ig_j=(W^2-\sum g_i^2)/2\ge(W^2-g_LW)/2=Wk/2$. Cada exterior cubre a lo sumo $\binom H2$ pares. $\square$

**Corolario 12.** Si $W\ge3H(H-1)$, vale (B) con $L$ rayo mayor. Entonces $h(N(a)^*)$ es O-sucesión pura para todo $a$.

*Prueba.* Si $H=2$ no hay demandas. Sea $H\ge3$.
Por (iii), $\lfloor k/2\rfloor\le eH(H-1)/(2W)\le e/6$.
Por (ii), $e\ge3H^2-4H+1\ge3(H-2)^2=3J^2$. Luego $\binom J2\le e/6$.
Por (i), $g_2^2\le e$. Luego $Jg_2\le\sqrt{e/3}\,\sqrt e=e/\sqrt3$.
La suma es a lo sumo $e\,(1/6+1/6+1/\sqrt3)<e$. $\square$

Nota. El Teorema 10 y el Corolario 12 reprueban, con todos los pasos, lo afirmado en `TR`.
`TR` usa $J\,h$ en lugar de $J\,g_2$. La diferencia viene de permitir niveles activos con necesidad cero.
El presupuesto (B) falla en geometrías densas. En un plano proyectivo de orden $q$ pide cerca de $2q^2$ y $e=q^2$.

# Parte II. Pegado transversal (criterio denso)

Idea. El Teorema A de `C27` da una pila fina de $Q=N\setminus p$, sin condición alguna.
Esa pila se pega de costado a un tablero plano grueso, de espesor $a$.
El pegado sólo mira la última parte de cada piso. No toca el resto de la pila.
En esta parte $Q$ no es colineal. Si $Q$ es colineal, $N$ es un casi lápiz y el caso es conocido.

## 9. Lemas de pegado

Sea $P=N/p$ la contracción: rango 2, con clases de tamaños $g_1,\dots,g_t$. $H_X$ es el polinomio $h$ del dual de $X$.

**Lema 13.** $H_{N(a)}=y^aH_Q+[a]_y\,H_P$, con $[a]_y=1+y+\cdots+y^{a-1}$.

*Prueba.* Es la identidad (14) de `C27`. Damos la cuenta. Por (Z),
$$(1-y)^3H_{N(a)}=1-\sum_iy^{W-g_i}-\sum_{\rm ext}y^{n-\ell}+(t-1)y^W+(\text{grados}\ge n-1).$$
Para $Q$: $(1-y)^3H_Q=1-\sum_{F\subset Q}y^{W-|F|}+(\text{grados}\ge W-1)$. Para $P$: $(1-y)^2H_P=1-\sum_iy^{W-g_i}+(t-1)y^W$.
Las rectas de $Q$ son las exteriores y los rayos con $g_i\ge2$. Entonces
$$y^a(1-y)^3H_Q+(1-y^a)(1-y)^2H_P=1-\sum_iy^{W-g_i}+(t-1)y^W-\sum_{\rm ext}y^{n-\ell}+(\text{grados}\ge n-1).$$
Los dos numeradores coinciden hasta grado $n-2$. Los dos polinomios tienen grado a lo sumo $n-3$. Son iguales. $\square$

**Lema 14 (pegado).** Sea $B\subset\mathbb N^2$ un ideal de orden finito con $\sum_{(y,z)\in B}y^{\,y+z}=H_P$.
Sea $\Gamma'\subset\mathbb N^3$ un ideal de orden puro de grado $W-3$ con función de Hilbert $H_Q$.
Sea $C=\{(y,z):(0,y,z)\in\Gamma'\}$ su cara. Supongamos:

- (G1) $C\subseteq B$;
- (G2) todo maximal de $B$ de grado menor que $W-2$ está en $C$.

Entonces, para todo $a\ge1$, $\Gamma_a=\big([0,a)\times B\big)\cup\big(\Gamma'+a\,e_1\big)$ es un ideal de orden puro con función de Hilbert $h(N(a)^*)$.

*Prueba.* Cierre. La parte baja es cerrada porque $B$ lo es. En la parte alta, bajar $y$ o $z$ queda en $\Gamma'+ae_1$.
Bajar $x$ desde $x=a$ lleva a $(a-1,y,z)$, con $(y,z)\in C\subseteq B$.
Pureza. Un maximal de la parte alta es un maximal de $\Gamma'$ trasladado. Su grado es $W-3+a=n-3$.
Un punto $(x,y,z)$ con $x<a-1$ está debajo de $(x+1,y,z)$.
Sea $(a-1,y,z)$ maximal. Entonces $(y,z)$ es maximal en $B$ y no está en $C$: si estuviera, $(a,y,z)$ lo taparía.
Como $H_P$ tiene grado $W-2$, los maximales de $B$ tienen grado a lo sumo $W-2$. Por (G2), $(y,z)$ tiene grado $W-2$.
El grado total es $n-3$.
Serie. La parte baja aporta $[a]_yH_P$ y la alta $y^aH_Q$. El Lema 13 termina. $\square$

Con $B$ puro, (G2) es vacía y queda el Lema P de `un-punto-pesado-2`, con los ejes permutados.
Allí el pegado se hace en la dirección de los pisos y restringe todo el primer piso.
Aquí se hace de costado y restringe sólo la última parte de cada piso.

**Torre general.** Fijamos un rayo final $f$. Sea $T$ el conjunto de los demás rayos y $k_T=W-g_f$.
Una $T$-torre es una sucesión $j_1,\dots,j_{k_T}$ con multiconjunto $\biguplus_{i\in T}\{0,\dots,g_i-1\}$, con $j_{s+1}\ge j_s-1$ y $j_{k_T}=0$.
Su tablero es $B_j=\{(y,z):0\le z<k_T,\ 0\le y<W-z-1-j_{z+1}\}$.
Una **esquina** es una posición $s$ con $s=k_T$ o $j_{s+1}\ge j_s$. Es **defectuosa** si $j_s>0$.

**Lema 15.** $B_j$ es un ideal de orden con $\sum_{B_j}y^{\,y+z}=H_P$.
Sus maximales son $(W-s-1-j_s,\ s-1)$ para las esquinas $s$. Su grado es $W-2-j_s$.

*Prueba.* Las alturas $W-s-j_s$ no crecen con $s$ y la última es $g_f\ge1$. Es un ideal.
Un maximal es la celda más alta de una columna seguida por una columna estrictamente menor, o de la última.
Serie: $(1-y)^2\sum_{B_j}y^{y+z}=1-y^{k_T}-(1-y)\sum_sy^{W-1-j_s}$.
Por el multiconjunto, $\sum_sy^{W-1-j_s}=\sum_{i\in T}(y^{W-g_i}-y^W)/(1-y)$.
Queda $1-\sum_iy^{W-g_i}+(t-1)y^W=(1-y)^2H_P$. $\square$

**Lema 16 (la primera cadena de D′).** Sea $L_0$ una recta máxima de $Q$, con $K$ puntos. Sea $k_Q=W-K$.
Sea $R_i=\sum_{M\ne L_0}(|M|-1-i)^+$, sobre las rectas $M$ de $Q$. Sea $c_i=\min(k_Q,R_i)$ y
$$\lambda_s=1+\#\{i\ge1:c_i\ge s\},\qquad1\le s\le k_Q.$$
Entonces $Q$ tiene una pila fina de $k_Q$ pisos, con ideal puro $\Gamma_Q$ de función de Hilbert $H_Q$, tal que:
la última parte del piso $s$ mide $\lambda_s$ si $\lambda_s\ge2$, y mide al menos 1 si $\lambda_s=1$.

*Prueba.* Usamos el Teorema A de `C27` para $Q$ con $L_0$. Sus niveles son $1,\dots,J_Q$, con $J_Q=\max_{M\ne L_0}|M|-2$.
Primera ronda de D′. Por el Lema 1 de `C27`, $J_Q\le K-2$. Las $J_Q+1$ filas mayores miden $k_Q$. Todas las ofertas valen $k_Q$.
$R_i$ decrece estrictamente mientras es positivo. Pagan $k_Q$ los niveles con $R_i\ge k_Q$. Los demás salen con resto $R_i$.
La primera cadena tiene etiqueta $c_i$ en el nivel $i$. Su ladrillo mide $\lambda_s$ en los pisos $s\le c_1$.
La sección 4 de `C27` ordena los ladrillos libremente. Ponemos ese ladrillo al final y las unidades antes.
Su regla cambia cada afectado $w$ por $(w-1,1)$, salvo el último afectado, que pasa a $w-1$.
Cuando nuestro ladrillo pierde, es el último afectado. No deja unidades detrás. Sigue siendo la última parte mientras vive.
Vive exactamente en los pisos con $\lambda_s\ge2$. Después la última parte mide al menos 1. $\square$

## 10. Teorema 17 y sus corolarios

**Teorema 17 (pegado transversal).** Sean $L_0$, $K$, $k_Q$ y $\lambda_s$ como en el Lema 16.
Sea $f$ un rayo con $g_f\le K$ y sea $(j_s)$ una $T$-torre. Supongamos:

- (D) $j_s\le\lambda_s$ para $1\le s\le k_Q$;
- (E) cada esquina defectuosa $s$ cumple $j_s\ge2$, $s\le k_Q$ y $j_s=\lambda_s$.

Entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* Tomamos $\Gamma'=\Gamma_Q$ del Lema 16 y $B=B_j$. Sea $\mu_s$ la última parte real del piso $s$.
La cara $C$ tiene, en la columna $z=s-1$, altura $W-s-\mu_s$, para $s\le k_Q$. Vale $\mu_s\ge\lambda_s$.
(G1). Por (D), $W-s-\mu_s\le W-s-j_s$. Además $k_Q\le k_T$, pues $g_f\le K$.
(G2). Por el Lema 15, un maximal de grado menor que $W-2$ viene de una esquina defectuosa $s$.
Por (E), $\lambda_s=j_s\ge2$. Entonces $\mu_s=\lambda_s=j_s$ y la celda $(W-s-1-j_s,s-1)$ está en $C$.
El Lema 14 termina. $\square$

**Torre mixta.** Sea $\theta\ge2$ y $z_u=\sum_{i\in T}(g_i-u)^+$.
Parte alta: para $1\le s\le z_\theta$, $j_s=\#\{u\ge1:z_u\ge s\}$. Son los valores mayores o iguales que $\theta$, por capas.
Parte baja: ordenamos los rayos de $T$ por $\min(g_i,\theta)$ decreciente. Cada uno agrega el descenso $\min(g_i,\theta)-1,\dots,1,0$.

Tres hechos, con $G_c=\sum_{i\in T,\,g_i\ge c}g_i$ y $n_c=\#\{i\in T:g_i\ge c\}$.

- (M1) Es una $T$-torre. La cantidad de $s\le z_\theta$ con $j_s\ge c$ es $z_c$, para $c\ge\theta$. La longitud es $z_\theta+\sum\min(g_i,\theta)=k_T$.
  En la parte alta $j_s-j_{s+1}=\#\{u:z_u=s\}\le1$. En la unión pasa de $\theta$ a $\theta-1$.
- (M2) Las esquinas defectuosas están en la parte alta, en posiciones $s<z_\theta$. Allí $j_s\ge\theta\ge2$.
  En la parte baja las esquinas son finales de descenso, con $j_s=0$.
- (M3) Sea $1\le i\le\theta-2$ con $n_{i+2}\ge1$. La última posición con $j_s\ge i+1$ es $G_{i+2}-i-1$.
  En efecto, los descensos con tope al menos $i+2$ van primero y $(g-\theta)^++\min(g,\theta)=g$.

**Corolario 18 (el rayo mayor es recta máxima de $Q$).** Supongamos $g_1\ge H\ge3$.
Sea $T$ el conjunto de los rayos distintos del mayor y $k=W-g_1$. Supongamos, para cada $1\le i\le H-3$,
$$E_i\ \ge\ (i+1)\,(n_{i+2}-1)\qquad\text{o}\qquad z_{i+1}+E_i\ge k.\tag{♣}$$
Entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* $L_0$ es el rayo mayor, $K=g_1$, $k_Q=k$, y $f$ es ese mismo rayo. Tomamos $\theta=H-1$ y la torre mixta.
Las secundarias de $Q$ son los rayos de $T$ y todas las exteriores. Luego $R_i=z_{i+1}+E_i$, y $E_i=0$ para $i\ge\theta$.
Parte alta, $s\le z_\theta$. Si $i\le\theta-1$, $c_i\ge\min(k,z_\theta)\ge s$. Si $i\ge\theta$, $c_i=\min(k,z_{i+1})$, y $c_i\ge s$ equivale a $z_{i+1}\ge s$.
Entonces $\lambda_s=\theta+\#\{u\ge\theta+1:z_u\ge s\}=j_s$. Valen (D) y (E) en la parte alta, por (M2).
Parte baja. Sea $j_s=c\ge2$. Hay que ver $c_{c-1}\ge s$. Ponemos $i=c-1\le\theta-2$. Por (M3), $s\le G_{i+2}-i-1$.
Si $R_i\ge k$, $c_i=k\ge s$. Si no, $c_i=R_i=G_{i+2}-(i+1)n_{i+2}+E_i$.
La primera opción de (♣) da $c_i\ge G_{i+2}-i-1\ge s$. Vale (D). El Teorema 17 termina. $\square$

**Corolario 19 (una exterior es recta máxima de $Q$).** Supongamos $H\ge g_1$ y $H\ge3$. Sea $M_0$ una exterior de $H$ puntos.
Sea $H_2$ el mayor tamaño de las otras exteriores. Sea $E'_i=\sum_{{\rm ext}\ne M_0}(\ell-1-i)^+$.
Sea $f$ un rayo y $\theta\ge\max(2,H_2-1,g_f-1)$. Sea $T$ el resto de los rayos y $k=W-H$.
Sea $R_i=z_{i+1}+(g_f-1-i)^++E'_i$. Supongamos, para cada $1\le i\le\theta-2$,
$$(g_f-1-i)^++E'_i\ \ge\ (i+1)\,(n_{i+2}-1)\qquad\text{o}\qquad R_i\ge k.\tag{♠}$$
Entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* $L_0=M_0$, $K=H\ge g_f$ y $k_Q=k$. Las secundarias de $Q$ son todos los rayos y las exteriores distintas de $M_0$.
Eso da la fórmula de $R_i$. Para $i\ge\theta$: $(g_f-1-i)^+=0$ y $E'_i=0$. Luego $R_i=z_{i+1}$.
La parte alta cabe en la pila: $k-z_\theta=g_f+\sum_{i\in T}\min(g_i,\theta)-H\ge1+(t-1)-H\ge0$, por (H1).
En la parte alta la cuenta del Corolario 18 da $\lambda_s=j_s$.
En la parte baja, para $s\le k$ con $j_s=c\ge2$ e $i=c-1$: (M3) da $s\le\min(k,G_{i+2}-i-1)$.
Si $R_i\ge k$, $c_i=k\ge s$. Si no, $c_i=R_i=G_{i+2}-(i+1)n_{i+2}+(g_f-1-i)^++E'_i\ge G_{i+2}-i-1$.
Las posiciones $s>k$ de la torre están en la parte baja. Sus esquinas no son defectuosas. El Teorema 17 termina. $\square$

**Corolario 20.** Si toda recta que evita $p$ tiene a lo sumo tres puntos, $h(N(a)^*)$ es O-sucesión pura para todo $a\ge1$.

*Prueba.* Si $H=2$ no hay demandas y sirve la pared de unidades (Teorema 1).
Sea $H=3$. Si $g_1\ge3$, el Corolario 18 no pide nada: no hay $i$ con $1\le i\le0$.
Si $g_1\le2$, tomamos el Corolario 19 con $\theta=2$ y cualquier $f$. Tampoco pide nada.
Si $Q$ es colineal, $N$ tiene a lo sumo cuatro puntos. $\square$

**Lectura.** (♣) y (♠) piden exceso exterior en los niveles bajos.
Comparan $E_i$ con la cantidad de rayos largos. Valen en las geometrías densas y regulares.
Probado más abajo: todos los diseños transversales, en particular los planos proyectivos.
Medido en el cómputo: planos afines, redes y subconjuntos de planos.
(B) pide lo contrario: muchas exteriores respecto de $J$ y $g_2$. Vale en las geometrías ralas.

**Lema 21 (D′ con cualquier recta final).** Sea $L_0$ una recta cualquiera de $Q$, con $K\ge2$ puntos.
Sean $k_Q=W-K$, $J_Q=\max_{M\ne L_0}|M|-2$ y $R_i$ como en el Lema 16. Sea $b$ la cantidad de rectas de $Q$ distintas de $L_0$. Supongamos:

- (a) $b\ge\lfloor k_Q/2\rfloor+\binom{J_Q}2+J_Q$;
- (b) $K\ge J_Q+2$, o bien $R_{K-1}<k_Q-(J_Q+1-K)$.

Entonces vale la conclusión del Lema 16 para $L_0$.

*Prueba.* El tablero de D′ para $(Q,L_0)$ tiene $K$ filas de longitud $k_Q$ y una de cada longitud menor.
Es el tablero de la sección 6 con $r=K$ y sin huecos. Las demandas son $R_i$ y la holgura es $b$.
Identidad de área: los pares de puntos no contenidos en $L_0$ son $Kk_Q+\binom{k_Q}2$.
Una secundaria comparte a lo sumo un punto con $L_0$ y aporta $\binom{|M|}2$ pares. Eso da $2R_1+R_2+\cdots+b$.
Una secundaria tiene al menos $|M|-1$ puntos fuera de $L_0$. Luego $J_Q\le k_Q-1$ y vale la cota (c) del Lema 5, con la misma prueba.
Sin huecos vale $f_j\ge k_Q-j$. Los Lemas 6, 7 y 8 y la Proposición 9 se aplican con $h=0$, $g_2=1$ y $e=b$.
D′ termina y sus cadenas cumplen (C1) con sumas $R_i$ y (C2) con capacidades $W-s$.
Primera cadena. Las ofertas de la primera ronda valen $k_Q$ en los niveles $i\le K-1$.
Si $K\ge J_Q+2$ son todas. Si no, por (b) el nivel $K-1$ no paga $k_Q$ y el prefijo es menor que $K-1$.
En los dos casos la cadena es $c_i=\min(k_Q,R_i)$.
Pila. La construcción del Lema 4, sin torre, da composiciones de $W-s$ con la regla de ventanas.
Dos partes. Un piso de una sola parte sería un ladrillo de tamaño $W-s\ge K$. Un ladrillo mide a lo sumo $J_Q+1$.
Si $K\ge J_Q+2$ es imposible. Si no, $s\ge k_Q-(J_Q+1-K)$ y el ladrillo tiene etiqueta de nivel $K-1$ al menos $s$.
Toda etiqueta de nivel $K-1$ es a lo sumo $R_{K-1}$. Contradice (b).
Por el Lema 0 con $a=1$, aplicado al espacio simple $Q$, el ideal es puro con función de Hilbert $H_Q$.
El ladrillo de la primera cadena va al final, como en el Lema 16. $\square$

Si $L_0$ es máxima, (a) y (b) valen por el Lema 1 de `C27`. El Lema 21 da entonces otra prueba de la terminación de D′.

**Corolario 22 (una exterior cualquiera como recta final).** Sea $M_0$ una exterior con $K$ puntos que cumple (a) y (b) del Lema 21.
Sea $H_2$ el mayor tamaño de las otras exteriores. Sea $f$ un rayo con $g_f\le K$ y $\theta\ge\max(2,H_2-1,g_f-1)$.
Con $T$, $k=W-K$, $E'_i$ y $R_i$ como en el Corolario 19, supongamos (♠) para $1\le i\le\theta-2$.
Entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* Es la prueba del Corolario 19 con el Lema 21 en lugar del Lema 16.
Ahora un rayo puede ser más largo que $M_0$. Sigue siendo una secundaria de $Q$ y la fórmula de $R_i$ no cambia.
La parte alta cabe: $k-z_\theta=g_f+\sum_{i\in T}\min(g_i,\theta)-K\ge t-K\ge0$, pues $M_0$ corta $K$ rayos distintos. $\square$

Uso. Sirve cuando hay una exterior larga y aislada y los rayos son más largos que ella.
Tomarla como $L_0$ la saca de las secundarias. Entonces $E'_i=0$ en los niveles altos.

**Diseños transversales.** Un $TD(t,g)$ por $p$ tiene $t$ rayos de $g$ puntos y $g^2$ exteriores de $t$ puntos. Siempre $t\le g+1$.
Si $g\ge t\ge3$ vale (♣): $E_i=g^2(t-1-i)\ge2g^2>(t-2)^2\ge(i+1)(n_{i+2}-1)$ para $i\le t-3$.
Si $t=g+1$ vale (♠) con $\theta=t-1$: $E'_i=(g^2-1)(t-1-i)\ge2(g^2-1)\ge(g-1)^2\ge(i+1)(n_{i+2}-1)$.
Incluye todo plano proyectivo, desarguesiano o no, con un punto pesado.

## 11. Cadena forzada desde un nivel

El tablero fuerza toda la cadena de la torre. El pegado no fuerza nada.
Hay un punto medio: forzar sólo las etiquetas de los niveles altos.

**Lema 23 (forma numérica de la sección 8).** Sean $k\ge2$, $r\ge1$ y un conjunto $Z\subset[1,k-1]$ de $h$ huecos.
El tablero tiene $r$ filas de longitud $k$ y una fila de cada longitud de $[1,k-1]\setminus Z$.
Sean demandas $\nu_1>\nu_2>\cdots>\nu_J>0$ y $\beta_i=\nu_i-\nu_{i+1}$, con $\nu_{J+1}=0$.
Sea $e$ el área del tablero menos $2\nu_1+\nu_2+\cdots+\nu_J$. Supongamos:

- (N1) $k\ge h+J+1$;
- (N2) las filas ordenadas cumplen $f_j\ge k-j$ para $0\le j\le J$;
- (N3) para cada $2\le i\le J$ hay un entero $v_i$ con $1\le v_i\le\beta_{i-1}$ y $\nu_i-k\le\binom{v_i}2-i\,v_i$;
- (N4) $e\ge\lfloor k/2\rfloor+\binom J2+J(h+1)$.

Entonces el algoritmo de la sección 6 con estas demandas termina.
Sus cadenas son válidas, suman $\nu_i$ en el nivel $i$ y ocupan filas distintas y suficientes.

*Prueba.* Es la prueba de la sección 8. La identidad (I) es la definición de $e$.
El Lema 6 no usa hipótesis. El Lema 7 usa (N1) y (N4).
El Lema 8 usa (N1) y (N2) para la primera oferta $u_i\ge k-i$. En lugar del Lema 5(c) usa (N3).
Con $v=v_i$ la cuenta da $c\le v_i-2$. Hubo a lo sumo $v_i-1\le\beta_{i-1}-1$ bajas. La diferencia sigue positiva.
La Proposición 9 no cambia. $\square$

`control_forzada.py` prueba el lema con 200.000 datos al azar, con huecos y demandas arbitrarios.

**Teorema 24 (cadena forzada desde un nivel).** Supongamos $g_1\ge H\ge4$.
Sea $T$ el conjunto de los rayos distintos del mayor, $k=W-g_1$, $h=\max_{T}g_i-1$ y $J=H-2$.
Sea $t'$ la cantidad de rayos de $T$ con al menos dos puntos. Sea $q$ un entero con $1\le q\le J-1$.
Sea $\beta_i=b_{i+1}$, la cantidad de exteriores con al menos $i+2$ puntos, e $y=\sum_{i\in T}\min(g_i,q+1)$. Supongamos:

- (R2) hay un entero $v$ con $1\le v\le\beta_q-y$ y $E_{q+1}-k\le\binom v2-(q+1)\,v$;
- (R3) $e+t'\ge\lfloor k/2\rfloor+\binom J2+J\,\max(h-q,1)$.

Entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

(R2) vale si hay al menos $y$ exteriores con exactamente $q+2$ puntos: sirve $v=\beta_{q+1}$, por el Lema 5(c).
También vale si $\beta_q>y$ y $E_{q+1}\le k-q-1$: sirve $v=1$.

*Prueba.* Trabajamos con $Q$ y $L_0$ el rayo mayor, como en el Corolario 18. $K=g_1$ y $R_i=z_{i+1}+E_i$.
El tablero de D′ tiene $K$ filas de longitud $k$ y la escalera completa. La holgura es $b=e+t'$.
Cadena forzada $C_0$: etiqueta $k$ en los niveles $1,\dots,q$; etiqueta $z_{i+1}$ en cada nivel $i>q$ con $z_{i+1}>0$.
Es una cadena válida: $k>z_{q+2}>z_{q+3}>\cdots$. Ocupa $q+1$ filas de longitud $k$ y las filas de longitudes $z_{i+1}$.
Hay filas: $K\ge H\ge q+3$. Su desperdicio es cero.
Resto. Quedan $K-q-1$ filas de longitud $k$ y $h^\circ=\max(h-q-1,0)$ huecos.
Las demandas son $\nu_i=R_i-k$ para $i\le q$ y $\nu_i=E_i$ para $q<i\le J$. La holgura sigue siendo $b$.
Sea $\beta^Q_i=n_{i+2}+\beta_i$, la cantidad de secundarias de $Q$ con al menos $i+2$ puntos.
Diferencias: $\nu_i-\nu_{i+1}=\beta^Q_i$ si $i<q$; $\nu_q-\nu_{q+1}=\beta_q-(k-z_{q+1})=\beta_q-y$; y $\beta_i$ si $i>q$.
Por (R2), $\beta_q-y\ge1$. Las demandas decrecen estrictamente y son positivas.
(N1) vale por el Lema 5(a). (N2) vale porque $K-q-1\ge h^\circ+1$, es decir $K\ge h+1$.
(N3). Si $i\le q$, tomamos $v_i=\beta^Q_i$: la cota (c) del Lema 5 para $(Q,L_0)$ da $R_i-k\le\binom{v_i}2-iv_i$, y $v_i\le\beta^Q_{i-1}$.
Si $i=q+1$, tomamos el $v$ de (R2): cumple $v\le\beta_q-y=\nu_q-\nu_{q+1}$. Si $i\ge q+2$, tomamos $v_i=\beta_i$ y el Lema 5(c).
(N4) es (R3). Por el Lema 23, D′ paga el resto.
$C_0$ y esas cadenas forman una familia para $(Q,L_0)$: suman $R_i$ por nivel y ocupan filas distintas y suficientes.
Pila. Como en el Lema 21 queda una pila fina de $Q$. Hay dos partes por piso: todo ladrillo mide a lo sumo $\max(h,J+1)<K$.
Ponemos el ladrillo de $C_0$ al final. Vive en todos los pisos y mide $\lambda_s=1+q+\#\{u\ge q+2:z_u\ge s\}$.
Torre. Tomamos la torre mixta de umbral $\theta=q+1$ sobre $T$.
En la parte alta, $s\le z_\theta$: $j_s=\theta+\#\{u\ge\theta+1:z_u\ge s\}=\lambda_s$. En la parte baja, $j_s\le q<\lambda_s$.
Valen (D) y (E). La prueba del Teorema 17 termina, con esta pila en lugar de la del Lema 16. $\square$

Lectura. (R3) mejora (B): la holgura sube a $e+t'$ y el término de huecos baja de $J(h+1)$ a $J(h-q)$.
El precio es (R2): el nivel $q$ debe quedar por encima del nivel $q+1$ con margen.
El espacio de 67 puntos de la sección 12 cumple (R2) y (R3) con $q=1$: hay 91 exteriores de tres puntos contra $y=19$, y $291\ge270$.

**Lema 25 (presupuesto con la primera ronda).** Con los datos del Lema 23, sean $q_1$ el prefijo de la primera ronda
y $W_1$ su desperdicio: la suma de $f_i-u_i$ sobre sus filas regulares más la suma de $w-\rho$ sobre sus salidas.
Supongamos (N1), (N2), (N3) y una de estas dos condiciones: $q_1=0$, o bien

- (N4′) $e\ge\lfloor k/2\rfloor+\binom{q_1}2+q_1\,(h+J-q_1+1)+W_1$.

Entonces vale la conclusión del Lema 23.

*Prueba.* La primera ronda tiene sus filas por (N1) y sus salidas caben, como en la Proposición 9.
Si $q_1=0$ todos los niveles salen en ella y el algoritmo termina.
Si no, después de la primera ronda quedan $q_1$ niveles activos. Hay $J-q_1$ reservas de la primera ronda.
Supongamos una ronda posterior con demanda positiva y $m\le p\le q_1$ filas libres.
Repetimos la cuenta del Lema 7 sólo para los cargos posteriores a la primera ronda.
Fijemos un hueco o una reserva de la primera ronda. Sea $A$ la primera ronda, desde la segunda, con a lo sumo $p'$ filas libres mayores.
Antes de $A$ no recibe cargos regulares. Recibe a lo sumo un cargo por cada salida de las rondas $2,\dots,A-1$: son $q_1-p'$.
Desde $A$ recibe a lo sumo $p'$. En total, a lo sumo $q_1$.
Las reservas creadas desde la segunda ronda reciben a lo sumo $q_1-\ell'$, con $\ell'$ su número de orden. Suman $\binom{q_1}2-\binom p2$.
Los cargos de la primera ronda valen $W_1$. Los términos $u_0-u_1$ suman a lo sumo $\lfloor k/2\rfloor$.
Entonces $D+X\le\lfloor k/2\rfloor+W_1+q_1(h+J-q_1)+\binom{q_1}2-\binom p2$.
Ninguna fila libre mide $k$, por (N1). El área libre es $\binom{m+1}2+X$.
Por (I) y (N4′), la demanda es a lo sumo $p-q_1\le0$. Absurdo. Los Lemas 6 y 8 y la Proposición 9 no cambian. $\square$

`control_ronda1.py` prueba el lema con 200.000 datos al azar.

**Teorema 26 (tablero con la primera ronda).** Sea $L$ un rayo mayor. Sean $q_1$ y $W_1$ el prefijo y el desperdicio de la primera ronda del algoritmo T.
Si $q_1=0$, o si
$$e\ \ge\ \Big\lfloor\frac k2\Big\rfloor+\binom{q_1}2+q_1\,(g_2+J-q_1)+W_1,\tag{B′}$$
entonces $h(N(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* El Lema 5 da (N1), (N2) y (N3) con $v_i=\beta_i$. El Lema 25 reemplaza al Lema 7 en la Proposición 9.
Después se usan el Lema 4 y el Teorema 1, como en el Teorema 10. $\square$

**Corolario 27 (cadena forzada con la primera ronda).** En el Teorema 24 se puede cambiar (R3) por la condición del Lema 25 para el resto.
Sean $J^\circ$ la cantidad de niveles del resto, $h^\circ$ sus huecos, y $q_1^\circ$, $W_1^\circ$ el prefijo y el desperdicio de su primera ronda.
Alcanza $q_1^\circ=0$, o bien $e+t'\ge\lfloor k/2\rfloor+\binom{q_1^\circ}2+q_1^\circ(h^\circ+J^\circ-q_1^\circ+1)+W_1^\circ$.

*Prueba.* La prueba del Teorema 24 verifica (N1), (N2) y (N3) para el resto. El Lema 25 reemplaza al Lema 23. $\square$

Lectura. $q_1$ y $W_1$ se calculan a mano o con `rayos.primera_ronda`. Si $g_L\ge J+1$, $q_1=\#\{i:E_i\ge k\}$.
(B′) cobra $q_1$ por hueco, no $J$. Los niveles que sólo tienen exteriores aisladas salen en la primera ronda.
En el casi lápiz y sus vecinos $q_1=0$. En el espacio de 114 puntos de la sección 12: $q_1=3$, $W_1=187$ y (B′) pide 379 contra $e=841$.
(B′) no mejora (B) cuando todos los niveles son pesados, como en los planos. Ahí sirve el pegado.

## 12. Cómputo

Programas y registros en esta carpeta. Cada ideal se verificó contra $h$: cierre, pureza y conteo por grado.
$h$ se calcula por conteo de generadores (`rayos.py`). Los ideales pegados usan la geometría real, no el perfil.

**Algoritmo T, catálogo completo, 4 a 10 puntos.** Toda terna $(N,p,L)$, con $L$ cualquier recta por $p$.

| Puntos | Ternas $(N,p,L)$ | Perfiles | $L$ rayo mayor: fallas | $L$ rayo menor: fallas | Ideales verificados |
|---:|---:|---:|---:|---:|---:|
| 4 a 8 | 3.641 | 304 | 0 | 0 | 1.216 |
| 9 | 18.979 | 496 | 0 | 0 | 1.984 |
| 10 | 318.962 | 1.331 | 0 | 0 | 5.324 |

Pesos verificados: $a\in\{1,2,3,W+2\}$. Registros: `registros/catalogo_4_8.log`, `registros/catalogo_9_10.log`.
El modo original, que paga $f_i$ en lugar de $u_i$, tampoco falló: `registros/catalogo_4_10_original.log`.
Las cadenas se controlan contra (C1) y (C2) con `control_cadenas`, sin usar el algoritmo.

**Algoritmo T, espacios grandes.** `exp_grandes.py`. Un perfil por cada $(N,p)$ y cada tamaño de rayo $L$.

| Familia | Perfiles | Fallas |
|---|---:|---:|
| PG(2,q), AG(2,q) con puntos del infinito, PG menos un punto; $q\le9$ | 93 | 0 |
| Subconjuntos al azar de PG(2,q), $q\le9$, hasta 60 puntos | 5.849 | 0 |
| Espacios lineales al azar, 6 a 45 puntos | 19.185 | 0 |
| Espacios lineales al azar, 46 a 90 puntos | 17.011 | 0 |
| Una recta larga y pocos puntos, dentro de PG(2,q) | 7.110 | 0 |
| Redes: AG(2,q) con algunas clases paralelas, y subconjuntos | 5.480 | 0 |

Suman 54.728 perfiles. Se verificaron 37.929 ideales en los espacios de hasta 26 puntos.
Los perfiles de PG y AG de orden $q\le100$ tampoco fallan, en los dos modos (`registros/planos_perfil_100.log`).

**Pegado transversal, catálogo completo.** `exp_mixto.py`. Cada par $(N,p)$ con $Q$ no colineal.
El programa busca una torre con (D) y (E), arma $\Gamma_a$ y lo verifica contra $h$ para $a\in\{1,3\}$.

| Puntos | Pares $(N,p)$ con $Q$ no colineal | Con pegado (Teorema 17) | Sin (B) pero con pegado |
|---:|---:|---:|---:|
| 4 a 8 | 782 | 782 | 15 |
| 9 | 3.446 | 3.446 | 33 |
| 10 | 52.489 | 52.489 | 89 |

`control_corolarios.py` controla las condiciones explícitas en 1.537 perfiles: el catálogo y subconjuntos de planos.
Los 1.530 perfiles con $Q$ no colineal cumplen (♣) o (♠), o tienen $H\le2$ (Corolario 20).
En todos, la primera cadena de D′ coincide con la fórmula del Lema 16.

Consecuencia rigurosa, con cómputo: todo espacio simple de rango 3 con hasta 10 puntos cumple la conjetura con cualquier peso en cualquier punto.
Hay dos pruebas independientes: el tablero (Lema 4 y Teorema 1) y el pegado (Teorema 17).

**Los criterios en espacios grandes.** `exp_mixto_grandes.py`, por perfil.
Columnas, excluyentes y en este orden. "Pegado": valen (D) y (E) del Teorema 17 con $L_0$ recta máxima.
"Exterior": no vale el anterior y valen con una exterior $L_0$ del Lema 21. "(B)": no valen los anteriores y vale (B). "Ninguno": el resto.

| Familia | Perfiles | Pegado | Exterior | (B) | Ninguno |
|---|---:|---:|---:|---:|---:|
| Planos proyectivos y afines, $q\le9$ | 57 | 57 | 0 | 0 | 0 |
| Subconjuntos de PG(2,q) | 1.423 | 1.423 | 0 | 0 | 0 |
| Redes | 1.400 | 1.400 | 0 | 0 | 0 |
| Perfiles $TD(t,g)$, $3\le t\le g+1$, $g\le40$ | 780 | 780 | 0 | 0 | 0 |
| Recta larga y pocos puntos | 2.307 | 2.307 | 0 | 0 | 0 |
| Espacios al azar, 6 a 45 puntos | 7.299 | 7.293 | 3 | 3 | 0 |
| Familia construida: una exterior aislada, o dos del mismo tamaño | 525 | 452 | 53 | 20 | 0 |
| Subconjuntos de la familia con una exterior aislada | 3.619 | 3.540 | 79 | 0 | 0 |

(B) solo cubre 628 de 1.128 perfiles de subconjuntos de planos y 2 de 12 de planos (`cobertura.py`).
El pegado cubre todos. Los criterios se complementan.

**Familias construidas.** Buscan geometrías fuera de los criterios. Tienen $s$ rayos de $g$ puntos y $c_1+c_2$ rayos de un punto, con $g$ primo.
Las exteriores forman un $TD(s,g)$ sobre $\mathbb Z_g$. Un bloque recibe $c_1$ puntos chicos: es una exterior aislada de $s+c_1$ puntos.
Cada punto chico recibe además una clase paralela por ese bloque. Un segundo bloque puede recibir otros $c_2$ puntos.
`hueco.py` hace el caso $s=3$ y `hueco_td.py` el caso general. Los programas controlan que cada par de puntos está en una única recta.

| $s$ | $g$ | $c_1$ | $c_2$ | Puntos | (B) | (B′) | Pegado, $L_0$ máxima | Pegado, $L_0$ exterior | Cadena forzada | Algoritmo T |
|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| 3 | 7 | 4 | – | 26 | no | sí | sí, ideal verificado | sí | sí | termina |
| 3 | 11 | 7 | – | 41 | no | sí | no | sí, ideal verificado | sí | termina |
| 3 | 13 | 8 | – | 48 | no | sí | no | sí, ideal verificado | sí | termina |
| 3 | 17 | 13 | – | 65 | no | sí | no | sí | no | termina |
| 3 | 13 | 7 | 4 | 51 | sí | sí | no | no | sí | termina |
| 3 | 17 | 11 | 4 | 67 | no | sí | no | no | sí, ideal verificado | termina |
| 3 | 29 | 22 | 4 | 114 | no | sí | no | no | no | termina |
| 20 | 37 | 14 | 3 | 758 | no | no | no | no | sólo con el Corolario 27 | termina |

Columnas: (B) Teorema 10; (B′) Teorema 26; pegado con $L_0$ máxima, Teorema 17; con $L_0$ exterior, Corolario 22; cadena forzada, Teorema 24.
Con $s=3$ y $g\le31$ (`buscar_hueco.py`, 560 espacios con dos exteriores aisladas) siempre vale algún criterio.
Con $s$ cualquiera y $g\le19$ (`hueco_td.py`, 1.014 espacios) siempre vale algún criterio.
El barrido dirigido con $g\le37$ (`hueco_td_grande.py`, 217 espacios) también queda cubierto, contando el Corolario 27.
El espacio de 758 puntos tiene 20 rayos de 37 puntos, 17 rayos de un punto y exteriores aisladas de 34 y de 23 puntos.
Allí $e=1.369$; (B) pide 2.040 y (B′) pide 1.432. Lo cubre sólo el Corolario 27, con $q=18$ o $q=19$.
Registros: `registros/hueco.log`, `registros/buscar_hueco.log`, `registros/hueco_td.log`, `registros/hueco_td_grande.log`.

**Cazas con perturbaciones.** `caza.py` quita puntos al azar a los espacios construidos: 5.328 perfiles, todos con algún criterio.
`caza2.py` agrega recortes sesgados y subconjuntos de planos con rectas enteras por $p$: 2.447 perfiles.
Allí 25 perfiles quedan fuera de todos los criterios de esta carpeta. Todos son subconjuntos de planos con rectas enteras por $p$.
El menor tiene 41 puntos: rayos $7,7,7,7,4,3,3,2$ y exteriores 8: 2, 7: 6, 6: 23, 5: 12, 4: 6.
En todos el algoritmo T termina. Registros: `registros/caza_*.log`, `registros/caza2_*.log`.
`control_corolario27.py` controla el Corolario 27 en 2.394 casos con hipótesis.

**Control del Teorema 10 con perfiles numéricos.** `control_teorema10.py` enumera perfiles con $W\le14$, geométricos o no.
Son 211.212 perfiles. En los 93.444 que cumplen las hipótesis usadas en la prueba, el algoritmo T termina.
Las 11.395 fallas ocurren fuera de esas hipótesis (`registros/control_teorema10.log`).

**Buscador exacto.** `exacto.py` recorre todas las paredes generales, de uno o dos lados, para una torre dada.
Torres probadas: por capas (no creciente), rayo por rayo de mayor a menor y de menor a mayor.

| Puntos | Perfiles | Torres × lados | Sin pared | Ideales verificados |
|---:|---:|---:|---:|---:|
| 4 a 7 | 113 | 6 | 0 | 1.356 |
| 8 | 191 | 6 | 0 | 2.292 |

Siempre existe pared de un lado, también con torres rayo por rayo. Esas paredes fusionan partes: no son cadenas.

**Qué elecciones sirven** (tarea 1 del encargo).

- Recta final: sirvió cualquier recta por $p$, no sólo el rayo mayor.
- Torre: la no creciente sirvió siempre con cadenas. Las torres rayo por rayo sirvieron con paredes generales, hasta 8 puntos.
- Toda torre cumple $j_{s+1}\ge j_s-1$ (sección 3). Un salto hacia arriba de $\delta$ obliga a la pared a perder $\delta+1$ de masa en un piso.
- Lados: nunca hizo falta el segundo lado.

**Desperdicio real.** `medir_planos.py`. En PG(2,q) el algoritmo T desperdicia cerca de $0{,}4\,q^2$, con $e=q^2$.
El modo original desperdicia cerca de $3q$. La cota de cargos del Lema 7 es muy holgada en geometrías densas.

**Perfiles no geométricos.** `perfiles_libres.py` enumera perfiles numéricos con $W\le11$.
El algoritmo T falla en algunos. Los que miré violan que dos rectas comparten a lo sumo un punto.
Ejemplo: siete rayos de un punto, una exterior de 6 y dos de 3. Ahí no existe ninguna familia de cadenas.

## 13. Qué queda abierto

**Estado por geometría.** Por el Corolario 2.1 la pregunta no depende de $a$.

- Con (B), en particular $W\ge3H(H-1)$: todo $a$ (Teorema 10).
- Con (♣), (♠) o, en general, (D) y (E), para alguna recta final del Lema 16 o del Lema 21: todo $a$ (Teorema 17).
- Con (R2) y (R3) para algún $q$: todo $a$ (Teorema 24).
- Con $q_1=0$ o con (B′): todo $a$ (Teorema 26).
- Exteriores de a lo sumo tres puntos: todo $a$ (Corolario 20).
- Hasta 10 puntos: todo $a$, con cómputo.
- El resto: $a\le5$ por `revision/continuacion/un-punto/INFORME.md`; $a\ge6$ abierto.

**Forma del hueco.** Los pares que quedan fuera de los criterios de esta carpeta son subconjuntos de planos con rectas enteras por $p$.
Tienen tres o más rayos largos, exteriores apenas más largas que los rayos, tamaños repartidos y casi ninguna recta de dos puntos.
Con varios niveles pesados fallan (B) y (B′) por poco. En los niveles altos falla (♠).
El Teorema 24 no aplica: la recta máxima de $N\setminus p$ es una exterior.
La sección 14 los cruza con los criterios de la carpeta `pared`.

**Qué falta probar.** El desperdicio real es mucho menor que las cotas.
Los cargos reales por hueco bajan con el tiempo, porque los niveles van saliendo.
Las cotas cobran $J$ o $q_1$ por hueco durante toda la corrida.
Vía propuesta 1: el Teorema 24 con una exterior como recta final (Lema 21 más cadena forzada).
Vía propuesta 2: iterar el Lema 25 con las primeras rondas, no sólo la primera.
Vía propuesta 3: acotar los niveles activos cuando la ventana cruza cada hueco (`INTENTOS.md`, 2.4).

## 14. Unión con la pared

Fuente: `avances-2026-11-29/pared/RESULTADO.md` y su programa `cobertura_total.py`, función `teoremas`.
Esa función evalúa los criterios T3 (E3), Q, L, D1, D2, M (lema S y teorema M, con HT) y C (cintas), y aparte el 10.1′ de otro trabajo.
No evalúa R (baldosas) ni Q4. Sus búsquedas tienen tope de tiempo. "Pared: ninguno" significa que ninguno de esos aplicó.
Criterios de esta carpeta: Teoremas 10 y 26, Teorema 17 con los Corolarios 18, 19, 20 y 22, Teorema 24 y Corolario 27.
Programas: `union_pared.py`, `union_pared_inverso.py`, `ver_sin_union.py`. El código de `pared` corre en un proceso aparte.

La función `teoremas` prueba el teorema M sólo con cortes por tamaño. La llamo "evaluación por tamaño".
El programa `union_m_completo.py` de `pared` prueba M con todos los subconjuntos $A$ de rayos y dos órdenes de $B$. Lo llamo "M completo".
Programas nuevos para M completo: `union_m_completo_aqui.py`, `regenerar_sin_union.py`, `ver_resisten.py`, `familia_seis_rectas.py`.

| Enunciado | Estado |
|---|---|
| U1. El único perfil sin teorema de `pared` (41 puntos, `PG(2,9)[41]`, $p=32$) cumple (B′) y el Corolario 22 | probado (Teorema 26; hipótesis calculadas sobre el perfil) |
| U2. En la familia de `pared` (semilla 3, hasta 45 puntos) todo perfil sin teorema propio de `pared` cumple un criterio de esta carpeta | evidencia: 1.294 perfiles de 3.185 recorridos |
| U3. Todo perfil del modo "plano" sin criterio de esta carpeta cumple el teorema M de `pared` | evidencia: 34 perfiles de 843 |
| U4. La unión cubre todo par $(N,p)$, con la evaluación por tamaño | **falso**: 4 pares míos, de 48 a 67 puntos, y 183 perfiles de `pared`, desde 43 puntos |
| U5. M completo cubre mis 4 pares de U4 | probado con cómputo: el programa de `pared` arma las filas y las controla |
| U6. La unión cubre todo par $(N,p)$, con M completo y con órdenes de $B$ al azar | **falso** con la evaluación hecha: quedan 2 pares de PG(2,8), de 43 y 48 puntos |
| U7. La unión cubre todo par, con todos los órdenes de $B$ en M y todas las torres del Teorema 17 | abierto: las búsquedas de órdenes y de torres no son exhaustivas |
| U8. En todos los pares de U4 y U6 el algoritmo T termina | cómputo: 4 pares míos y 183 perfiles de `pared` |
| U9. La conjetura vale para los 2 pares de U6, para mi par de 48 puntos y todo $a$ | probado con cómputo: ideal del tablero contra $h$ para $a=1,2$ (Lema 4 y Teorema 1) |
| U10. Un criterio cerrado que cubra los pares de U6 | abierto |

**U1.** Rayos $(7,7,7,5,3,3,2,2,2,2)$. Exteriores: $9,8,7,7$, nueve de 6, 30 de 5, 19 de 4, 12 de 3 y 6 de 2. $e=80$, $k=33$, $J=7$.
(B) pide 86. La primera ronda da $q_1=3$ y $W_1=1$, y (B′) pide 53. Vale el Teorema 26.
También vale el Corolario 22 con una exterior como recta final. El pegado con recta máxima no vale.

**U2.** `union_pared_inverso.py 3 45 100`. De 3.185 perfiles, 1.294 no tienen teorema propio de `pared`: 1.293 sólo tienen el 10.1′ y uno no tiene ninguno.
Los 1.294 cumplen algún criterio de esta carpeta (`registros/union_inverso_3.log`).

**U3.** Modo "plano": subconjuntos de PG(2,q), $q\in\{5,7,8,9\}$, con 3 a 7 rectas enteras por $p$ y hasta 12 puntos más.
Semillas 21 a 24: 843 perfiles; 809 cumplen un criterio de esta carpeta; los otros 34 cumplen M (`registros/union_pared_2*.log`).
En tres muestras de 30 espacios (planos, subconjuntos al azar, diseños recortados) valen criterios de las dos carpetas a la vez (`registros/union_azar_31.log`, `union_td_32.log`, `union_plano_33.log`).

**U4. Con la evaluación por tamaño la unión no cubre.** Modo "plano2": subconjuntos de PG(2,q), $q\in\{7,8,9\}$, con 3 a 5 rectas enteras por $p$ y de 13 a 40 puntos más.
Semillas 41 a 43: 659 perfiles; 620 cumplen un criterio de esta carpeta. Los otros 39 pasaron a `pared`: 35 cumplen M y 4 no cumplen nada.
Registros: `registros/union_plano2_4*.log`.

| Puntos | Rayos | Exteriores (tamaño: cantidad) | M completo: corte $A$ y orden de $B$ |
|---:|---|---|---|
| 48 | $8,8,8,6,5,4,3,3,2$ | 9: 2, 8: 2, 7: 13, 6: 23, 5: 18, 4: 5, 3: 1 | $A$: un rayo de 2 puntos. $B$: $8,8,8,6,5,4,3,3$ |
| 61 | $9,9,9,7,6,5,4,4,4,3$ | 10: 2, 9: 2, 8: 18, 7: 22, 6: 21, 5: 14, 4: 2 | $A$: un rayo de 4 puntos. $B$: $3,4,4,5,6,7,9,9,9$ |
| 65 | $9,9,9,9,6,6,5,5,3,3$ | 10: 2, 9: 7, 8: 22, 7: 22, 6: 24, 5: 3, 4: 1 | $A$: un rayo de 3 puntos. $B$: $9,9,9,9,6,6,5,5,3$ |
| 67 | $9,9,9,9,6,6,6,5,4,3$ | 10: 3, 9: 8, 8: 26, 7: 25, 6: 15, 5: 3, 4: 1 | $A$ vacío. $B$: $9,9,9,9,6,6,6,5,4,3$ |

El de 48 puntos está en `registros/sin_union_plano2_42_48puntos.json`. Los cuatro están en `registros/sin_union_plano2_formato_pared.json`.
En el de 48 puntos, $e=64$, $k=39$, $J=7$. (B) pide 96. La primera ronda da $q_1=4$, $W_1=2$ y (B′) pide 71: falta por 7.
El algoritmo T termina con desperdicio 16 y su ideal coincide con $h$ para $a=1,2$ (`registros/ver_sin_union.log`).
Las cazas de `pared` dan 183 perfiles más fuera de la unión por tamaño, desde 43 puntos (`pared/registros/caza_union_*_fuera.json`).
Los recalculé: ningún criterio de esta carpeta vale y el algoritmo T termina en los 183 (`registros/union_m_completo_aqui.log`).

**U5. M completo cubre mis cuatro pares.** Regeneré los cuatro pares con `regenerar_sin_union.py`. El generador es determinista.
El programa `union_m_completo.py` de `pared` halló un corte válido en cada par. Armó las filas de $B$ y controló apoyo y conteos.
La última columna de la tabla da el corte. En los tres primeros, $A$ es un solo rayo: caso sin hipótesis del teorema M.
Registro: `registros/union_m_completo_cuatro.log`.
Corrección: la versión anterior de esta sección daba esos pares como fuera de la unión. Sólo estaban fuera de la evaluación por tamaño.

**U6. Dos pares resisten.** Fuente: caza de `pared` en modo "tres" (`pared/registros/caza_union_52.log`).
Ese modo conserva tres o cuatro rectas por $p$, dos o tres rectas que evitan $p$ y pocos puntos más.
De 1.180 perfiles, 381 no cumplen ningún criterio de esta carpeta y 168 quedan fuera de la unión por tamaño.
El teorema M con órdenes de $B$ al azar cubre 166 de los 168 (`pared/registros/union_m_azar_52_*.log`).
M completo no cubre los otros dos: 511 cortes vistos en cada uno (`pared/registros/union_m_completo_52_resisten.log`).
Los pares de 54, 57 y 60 puntos que resistían a M completo caen con órdenes al azar (`pared/registros/union_m_ordenes_42_44.log`).
Esos cómputos son de `pared`. Aquí recalculé los criterios de esta carpeta y el algoritmo T (`registros/ver_resisten.log`).

| Puntos | Estructura en PG(2,8) | Rayos | Exteriores (tamaño: cantidad) | $k$ | (B′) pide | $e$ | Desperdicio de T |
|---:|---|---|---|---:|---:|---:|---:|
| 43 | tres rectas por $p$ y tres rectas que evitan $p$ | $8,8,8,3,3,3,3,3,3$ | 9: 3, 6: 24, 5: 18, 4: 18, 3: 1 | 34 | 68 | 64 | 10 |
| 48 | cuatro rectas por $p$, dos rectas que evitan $p$ y cinco puntos más | $8,8,8,8,3,3,3,3,3$ | 9: 2, 8: 1, 7: 12, 6: 28, 5: 14, 4: 7 | 39 | 69 | 64 | 16 |

En los dos, $J=7$ y $q_1=4$. (B) pide 94 y 96. $W_1$ vale 1 y 0. A (B′) le faltan 4 y 5 unidades.
Los dos pares están en `pared/registros/caza_union_52_resisten.json`.

**U9.** En los dos pares el ideal del tablero coincide con $h$ para $a=1$ y $a=2$ (`registros/ver_resisten.log`).
Por el Lema 4 y el Teorema 1 la conjetura vale allí para todo $a$. No es un criterio cerrado: usa la corrida del algoritmo T.

**Familia sin cubrir más chica que conozco.** El par de 43 puntos es la unión de seis rectas de PG(2,8).
Tres rectas pasan por $p$. Las otras tres forman un triángulo con un vértice en cada recta por $p$.
La configuración es única salvo proyectividad: $p$ y los tres vértices forman un marco.
En PG(2,q) tiene $6q-5$ puntos, tres rayos de $q$ puntos y $q-2$ rayos de 3 puntos.
Toda exterior corta las tres rectas por $p$ en puntos distintos. Luego no hay rectas de dos puntos y $e=q^2$.
Tres exteriores tienen $q+1$ puntos. Las demás tienen a lo sumo 6.

| $q$ | Puntos | $e$ | $q_1$ | $W_1$ | (B′) pide | Criterio de esta carpeta |
|---:|---:|---:|---:|---:|---:|---|
| 4 | 19 | 16 | 2 | 0 | 18 | pegado |
| 5 | 25 | 25 | 3 | 0 | 30 | pegado |
| 7 | 37 | 49 | 3 | 1 | 48 | (B′) |
| 8 | 43 | 64 | 4 | 1 | 68 | ninguno |
| 9 | 49 | 81 | 4 | 2 | 79 | (B′) |
| 11 | 61 | 121 | 4 | 2 | 100 | (B′) |
| 13 | 73 | 169 | 4 | 3 | 122 | (B′) |
| 16 | 91 | 256 | 4 | 4 | 155 | (B′) |

Registro: `registros/familia_seis_rectas.log`. El algoritmo T termina en todos.
Con $q_1=4$, (B′) pide $\lfloor(5q-6)/2\rfloor+8q-14+W_1$. Crece como $10{,}5\,q$, y $e=q^2$.
Sólo $q=8$ queda en la franja: el pegado ya no vale y (B′) todavía no alcanza. Estado: evidencia, hasta $q=16$.
El par de 48 puntos tiene cuatro rectas por $p$, dos rectas que evitan $p$ y cinco puntos más. No lo estudié como familia.

**Problema abierto que deja la unión.** Probar la conjetura con un criterio cerrado en estas configuraciones de PG(2,8):
tres o cuatro rectas enteras por $p$, dos o tres rectas enteras que evitan $p$ y los demás rayos de 3 puntos.
Datos comunes: $e=64$, $J=7$, $q_1=4$, ninguna recta de dos puntos.

Por qué falla cada lado. Aquí: $e=q^2$ es fijo y a (B′) le faltan 4 y 5 unidades.
El pegado no vale con ninguna recta final probada (Corolarios 18, 19 y 22).
El Teorema 24 no aplica: la recta máxima de $N\setminus p$ es una exterior ($g_1=8<H=9$).
En `pared`: falla el 10.1′, fallan las hipótesis del teorema D y el criterio HT entero falla en todos los cortes probados (`pared/registros/caso_union_43.log`).

**U7. Límites de la evaluación.** El teorema M admite cualquier orden de $B$. Se probaron dos órdenes monótonos y órdenes al azar.
El Teorema 17 admite cualquier torre con (D) y (E). Mi programa prueba las torres mixtas con umbral.
No evalué el criterio R (baldosas) de `pared`. Por eso U7 queda abierto, no refutado.

**U10. Qué cerraría esos pares.** Candidatos, no probados.
Primero, iterar el Lema 25 con la segunda ronda: faltan 4 y 5 unidades de presupuesto.
Segundo, el Teorema 24 con una exterior como recta final: Lema 21 más cadena forzada.
Tercero, del lado de `pared`: un orden de $B$ no monótono o el criterio R.
El desperdicio real es 10 y 16. La cota (B′) cobra 68 y 69.

## 15. Archivos

- `rayos.py`: geometría, perfiles, vector $h$, tablero con huecos, algoritmo T, armado de pisos, verificador.
- `exp_catalogo.py`, `exp_grandes.py`, `grandes.py`: algoritmo T en el catálogo y en espacios grandes.
- `pegado.py`, `mixto.py`: pila D′ de $Q$, torres mixtas, condiciones (D) y (E), ideal pegado.
- `exp_mixto.py`, `exp_mixto_grandes.py`, `control_corolarios.py`: experimentos del pegado.
- `control_teorema10.py`: control del Teorema 10 con perfiles numéricos.
- `forzada.py`, `exp_forzada.py`, `control_forzada.py`: cadena forzada desde un nivel (Teorema 24) y control del Lema 23.
- `control_ronda1.py`, `control_corolario27.py`: controles del Lema 25, del Teorema 26 y del Corolario 27.
- `caza.py`, `caza2.py`: cazas de espacios fuera de los criterios, con perturbaciones.
- `union_pared.py`, `union_pared_inverso.py`, `ver_sin_union.py`: unión con los criterios de la carpeta `pared` (sección 14).
- `union_m_completo_aqui.py`, `regenerar_sin_union.py`: teorema M de `pared` con todos los cortes, sobre los pares de esta carpeta.
- `ver_resisten.py`, `familia_seis_rectas.py`: pares que resisten a la unión; familia de seis rectas.
- `hueco.py`, `buscar_hueco.py`, `hueco_td.py`, `hueco_td_grande.py`: familias construidas con exteriores aisladas; búsqueda de ejemplos fuera de los criterios.
- `exacto.py`, `exp_exacto.py`: buscador exacto de paredes generales.
- `cobertura.py`, `medir_planos.py`, `exp_planos_perfil.py`, `exp_td.py`, `perfiles_libres.py`, `ver_soluciones.py`: medidas auxiliares.
- `exp_pegado.py`, `exp_pegado_grandes.py`: primera versión del pegado, sin torre mixta. La reemplaza `mixto.py`.
- `registros/`: salidas de las corridas.
- `INTENTOS.md`: intentos fallidos e ideas.
