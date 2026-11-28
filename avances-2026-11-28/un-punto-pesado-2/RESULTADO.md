# Un punto pesado (2): pegado independiente del peso

Fecha: 28 de noviembre de 2026. Revisión: solo IA y cómputo. Falta revisión humana.
Las rutas son relativas a la carpeta base del proyecto.
`UPP` abrevia `avances-2026-11-28/un-punto-pesado`.

## Resumen

| Resultado | Estado |
|---|---|
| Lema P (idea I1): el teorema H para todo $a$ se reduce a un problema de peso uno | probado |
| Lema E (idea I2): para $a\ge W$, una pila fina con $W_k\ge a+1$ pasa de $a$ a $a+1$. Corrección de la revisión: el lema cubre solo pilas con $W_k\ge a+1$ | probado |
| Fórmula de $c_\mu$ de I2 y su signo | probado |
| Idea I4 (bloques que no prohíben cortes) | probado (reformulación directa) |
| Teorema T (torres flexibles) y corolarios T1, T2, T3 | probado |
| I1 vale en todo el catálogo hasta 10 puntos | evidencia exhaustiva (cómputo) |
| I1 vale en los espacios grandes probados, hasta 57 puntos | evidencia (cómputo) |
| I1 vale en unos 1.980 perfiles numéricos, realizables o no | evidencia (cómputo) |
| Teorema H en general | abierto |

Qué cambia respecto de lo previo.

- El teorema H se reduce a una sola pregunta de peso uno por par $(N,p)$ (sección 1).
- Esa pregunta nunca falló. Formulamos la conjetura P (sección 3).
- La conjetura P parece puramente numérica. Solo usa dos datos de la geometría (sección 3.3).
- El teorema T extiende el teorema 3 de `UPP` a rayos desiguales y exteriores arbitrarias.
  Pide resolver un programa entero chico. Cada solución es un certificado para todo $a$.

## 0. Notación y hechos previos

$N$ es un espacio lineal simple de rango 3. Fijamos un punto $p$.
$N(a)$ es $N$ con peso $a\ge1$ en $p$ y peso uno en el resto.
$Q=N\setminus p$ tiene $W$ puntos. Los rayos son las rectas por $p$, con tamaños sin $p$ iguales a $g_1,\dots,g_t$.
Una exterior es una recta que evita $p$. Escribimos $\ell$ su tamaño. Vale $\ell\le t$: una exterior corta cada rayo a lo sumo una vez.
$\pi$ denota una composición de $W$ que ordena los rayos. $E(\pi)$ es su escalera.
$H_X$ es el polinomio $h$ del dual de $X$. $P$ es la contracción de $N$ por $p$.

Usamos tres hechos previos.

- (F1) `continuacion-2026-11-27/informe.md`, identidad (14): $H_{N(a)}=y^aH_Q+[a]_yH_P$ y $H_{E(\pi)}=H_P$.
- (F2) Lema 1 de `avances-2026-11-28/estrategia/PROPUESTA.md`: una PVE es un ideal puro. Su función de Hilbert es $h$ si y sólo si vale la condición (N).
- (F3) Lemas 0, 1 y 3 de `UPP/RESULTADO.md` (pegado por marcas, filas con marcas y sistema entero).

Si $Q$ es colineal, $N$ es un casi lápiz. Entonces el piso único $E(1,\dots,1)\times[0,a)$ ya sirve (lo controla `i1.py`). Desde ahora $Q$ tiene rango 3.

## 1. Lema P: pegado independiente del peso (idea I1)

**Lema P.** Sea $\pi$ un orden de los rayos y $E=E(\pi)$.
Sea $\Gamma'\subset\mathbb N^3$ un ideal de orden puro con función de Hilbert $H_Q$.
Supongamos que su sección $z=0$ está contenida en $E$. Entonces, para todo $a\ge1$,
$$\Gamma_a=\big(E\times[0,a)\big)\cup\big(\Gamma'+a\,e_3\big)$$
es un ideal de orden puro con función de Hilbert $H_{N(a)}$. Así $h(N(a)^*)$ es una O-sucesión pura.

*Prueba.* Cierre. La parte inferior es cerrada porque $E$ lo es.
Sea $(x,a+z)$ en la parte superior. Bajar en $x$ o en $y$ queda en $\Gamma'+ae_3$.
Bajar en $z$ con $z\ge1$ también. Con $z=0$ se llega a $(x,a-1)$, y $x\in\Gamma'_0\subseteq E$.

Pureza. $\Gamma'$ es puro de grado $W-3$. Sus maximales trasladados tienen grado $W+a-3$.
Nada de la parte inferior los domina. Siguen maximales en $\Gamma_a$.
Un punto $(x,z)$ con $z<a-1$ está debajo de $(x,z+1)$. No es maximal.
Si $(x,a-1)$ es maximal, $x$ es maximal en $E$. Las esquinas de $E$ tienen grado $W-2$.
El grado total es $W+a-3$. Todos los maximales tienen ese grado.

Hilbert. La serie es $[a]_yH_E+y^aH_{\Gamma'}=[a]_yH_P+y^aH_Q$. Por (F1) es $H_{N(a)}$. $\square$

**Corolario P1 (reducción a peso uno).** Para un par $(N,p)$ son equivalentes:

1. Existe $\Gamma'$ como en el lema P, para algún orden $\pi$.
2. $N(1)$ tiene un ideal puro con función de Hilbert $H_{N(1)}$ cuya sección $z=0$ es $E(\pi)$ para algún orden $\pi$ de los rayos.

Si valen, el teorema H vale para $(N,p)$ y todo $a\ge1$.

*Prueba.* (1)⇒(2) es el lema P con $a=1$.
(2)⇒(1). Sea $\Gamma$ el ideal de (2). Pongamos $\Gamma'=\{v-e_3: v\in\Gamma,\ v_3\ge1\}$.
$\Gamma'$ es cerrado. Su sección $z=0$ está en la de $\Gamma$, que es $E(\pi)$.
Un maximal de $\Gamma'$ da un maximal de $\Gamma$ de grado $W-2$. Luego $\Gamma'$ es puro de grado $W-3$.
Su serie es $(H_{N(1)}-H_P)/y=H_Q$, por (F1) con $a=1$. $\square$

**Observación P2 (versión con pisos).** Tomemos $\Gamma'$ una PVE de $Q$.
La condición $\Gamma'_0\subseteq E(\pi)$ es la ventana del primer piso de $\Gamma'$, de ancho $\tau'_1$.
Con $\tau'_1=1$ es la "ventana 1" del enunciado de I1.
Pesos uno en $Q$ permiten también espesores 2: la condición (N) empieza en $\mu=3$.
Todas las pilas halladas en este trabajo usan espesores 1.

**Idea I4 (verificada).** La ventana pide, para cada corte superior $l'$, un corte inferior $l\in[l',l'+\tau]$.
Falla exactamente cuando $[l',l'+\tau]$ cae dentro de un bloque inferior $(u,v)$: $u<l'$ y $l'+\tau<v$.
Eso exige $v-u\ge\tau+2$. Un bloque de masa $\le\tau+1$ no prohíbe nada.

## 2. Cómputo de I1

`nucleo.py` busca pilas finas (todos los espesores 1) por profundidad, con memoria.
Usa el conteo de partes del lema (F2) con espesores 1. Para $\mu\ge2$:
$$C_\mu=\#\{L\subseteq Q:|L|>\mu\}-[W_k>\mu].$$
$C_\mu$ cuenta las partes de tamaño $\mu$ en todos los pisos de $Q$. $W_k$ es la masa final.
`milp_i1.py` resuelve lo mismo con la programación entera de `estrategia/milp.py` (parámetro `piso0`).
Cada pila hallada se verificó con el verificador propio de `UPP/verificador.py`: cierre, pureza y función de Hilbert.

| Prueba | Pares $(N,p)$ | Perfiles distintos | Sin I1 | Ideales verificados | Registro |
|---|---:|---:|---:|---|---|
| Catálogo completo, 4 a 10 puntos | 56.724 | 1.020 | 0 | 1.020 perfiles × $a\in\{1,2,3,7\}$ | `registros/i1_m10.json` |
| Espacios grandes, entradas 0 a 191 de `grandes.py` (planos y subconjuntos con $q\le7$, hasta 57 puntos) | todos | 836 | 0 | 836, con $a\in\{1,3,7\}$ | `registros/i1_grandes.log` |
| Entradas 192 a 435, hasta 45 puntos ($q=8,9$ y grillas) | todos | 994 | 0 | 994, con $a\in\{1,3,7\}$ | `registros/i1_grandes_resto*.log` |

Los espacios grandes incluyen PG(2,q) y AG(2,q) para $q\le7$, AG(2,q) con uno a tres puntos del infinito,
subconjuntos al azar de PG(2,q), grillas reales con hasta tres puntos del infinito, triángulos y diseños transversales.
Incluyen la grilla con el punto del infinito de las columnas, donde fallaron las secciones de `UPP`.
Las corridas se cortaron por tiempo en la grilla $3\times7$. Faltan grillas mayores, triángulos y diseños.
Los diseños ya están cubiertos por el teorema 3 de `UPP`. Los perfiles pueden repetirse entre corridas.
Un perfil de la grilla $3\times7$ no se decidió por programación entera en 10 minutos. La búsqueda exacta lo resolvió en 0,1 s.

**Por qué alcanza el perfil.** La condición (N) solo usa los tamaños de las rectas.
Por eso I1 depende solo de los tamaños de los rayos y de las exteriores.
Los programas agrupan los pares por perfil.

## 3. Conjetura P y su forma numérica

**Conjetura P.** Para todo espacio lineal simple $N$ de rango 3 y todo punto $p$ vale I1.
Más precisamente, $Q$ tiene una PVE fina cuyo primer piso cabe en $E(\pi_p)$ con ventana 1.

Por el lema P, la conjetura P implica el teorema H.

### 3.1. Formas canónicas

Medimos restricciones de I1 en todo el catálogo hasta 10 puntos (1.013 perfiles con $Q$ de rango 3).
Programas: `hipotesis_i1.py` y `canonica.py`.

| Restricción | Fallas hasta 10 puntos |
|---|---:|
| Rayos en orden decreciente, masa final libre | 0 |
| Rayos en orden creciente, masa final libre | 0 |
| Masa final 2, orden libre | 0 |
| C1: orden decreciente y primer piso de $Q$ igual al encogimiento | 0 |
| C2: orden decreciente y masa final 2 | 0 |
| Masa final igual a la recta máxima de $Q$ | 165 |
| C1 y C2 a la vez | 1 (8 puntos) |

El encogimiento hace esto. Cada rayo $v\ge3$ pasa a $(v-1,1)$; el último de ellos pasa a $v-1$.
Cada rayo de tamaño 2 pasa a $(1,1)$. Sin rayos de 3 o más puntos el primer piso es libre.

Con masa final 2 cada recta de $Q$ aporta una parte de cada tamaño $2,\dots,\ell-1$. Ninguna recta es especial.
Una pila real que borra hasta dos puntos cumple esos conteos en cualquier orden.
Así C2 es la relajación virtual de "borrar $p$ primero y después cualquier orden".

### 3.2. Holgura exacta

Sea una pila fina de $Q$ con masa final $W_k$. Su masa total es $\sum_{s\ge1}(W-s)$.
Cada recta aporta una parte de cada tamaño $2,\dots,\ell-1$, salvo la corrección $[W_k>\mu]$.
Las partes de tamaño $\ge2$ ocupan $\binom W2-\#\{\text{rectas}\}-\binom{W_k}{2}+1$. La masa total es $\binom W2-\binom{W_k}2$.
Las unidades son exactamente $\#\{\text{rectas de }Q\}-1$, para toda masa final $W_k$.
La holgura es lineal en $W$. La masa total es cuadrática en $W$. Es un empaquetamiento casi exacto.

### 3.3. Forma numérica

`perfiles_libres.py`, `perfiles_libres_modos.py` y `perfiles_milp.py` prueban perfiles inventados.
Un perfil libre tiene rayos $g_i$ y exteriores de tamaños $3\le\ell\le t$, con
$$\sum_{\text{ext}}\binom{\ell}{2}\le\sum_{i<j}g_ig_j .$$
No se pide que exista la geometría.

| Prueba | Perfiles | Sin I1 |
|---|---:|---:|
| Al azar, $W\le14$ (búsqueda exacta) | 1.039 | 0 |
| Pares agotados con exteriores $\le t$ | 186 | 0 (salvo el degenerado $W=2$) |
| Exteriores $\le t$, corte al azar | 358 | 0 (salvo $W=2$) |
| Programación entera, $12\le W\le40$, masa final 2 | 400 | 0 |
| Exteriores mayores que $t$ (no geométrico) | 359 | 2 |
| El doble de pares disponibles (no geométrico) | 430 | 321 |

**Conjetura P numérica.** Sean $t\ge2$, $g_i\ge1$ y exteriores $3\le\ell_j\le t$ con la cota de pares.
Entonces existe una pila fina con pared $(g_1,\dots,g_t)$, ventana 1 y los conteos $C_\mu$.

Las dos fallas no geométricas mínimas son rayos $(6,1)$ con exteriores $(4)$ o $(3,3)$.
Ahí una exterior corta un rayo dos veces. Las dos hipótesis numéricas son necesarias en los ensayos.

## 4. Lema E: estabilidad en $a$ (idea I2)

Tomemos una pila fina de $N(a)$: pisos de espesor 1, masas $n-1,\dots,W_k$, con $n=W+a$. El punto $p$ nunca se borra.

**Conteo (I2, verificado).** Por (F2), para $\mu\ge2$ las partes de tamaño $\mu$ suman
$$c_\mu=\#\{\text{ext}:\ell>\mu\}+\#\{i:g_i+a>\mu\}-(t-1)[a>\mu]-[W_k>\mu].$$
Con $p$ en la recta final $L$ vale $W_k=a+g_L$. El último término quita el rayo $L$.
Así queda la fórmula del enunciado.
Signo. Corrección de la revisión: el signo pide la hipótesis $W_k=a+g_L$ para un rayo $L$.
Sin ella puede salir $c_\mu=-1$. Ocurre si $a+\max g_i\le\mu<W_k$ y no hay exteriores mayores que $\mu$.
Con la hipótesis: si $a>\mu$, los $t$ rayos cumplen $g_i+a>\mu$.
Sus términos dan $t-(t-1)-1=0$. Queda $\#\{\text{ext}>\mu\}\ge0$. Si $a\le\mu$ no hay términos negativos salvo el de $L$, compensado por el rayo $L$.

**Lema E.** Sea $a\ge W$. Supongamos una pila fina de $N(a)$ con masa final $W_k\ge a+1$.
Entonces cada piso tiene exactamente una parte de tamaño $\ge a$.
Sumar una unidad a esa parte en cada piso da una pila fina de $N(a+1)$ con masa final $W_k+1$.
Por inducción, $N(a')$ tiene pila fina para todo $a'\ge a$.

*Prueba.* Partes grandes. Para $\mu\ge a\ge W$ no hay exteriores de tamaño $>\mu$, pues $\ell\le W-1$.
Entonces $c_\mu=\#\{i:g_i>\mu-a\}-[W_k>\mu]$. Sumando sobre $\mu\ge a$ se obtienen $W-(W_k-a)$ partes grandes.
Hay $k=n-W_k=W-(W_k-a)$ pisos. Dos partes grandes suman $2a>n-1$. Cada piso tiene a lo sumo una.
Entonces cada piso tiene exactamente una.

Ventanas. Sea $[x_s,y_s)$ la parte grande del piso $s$. Los demás cortes son izquierdos ($\le x_s$) o derechos ($\ge y_s$).
Vale $x_s\le(n-s)-a=W-s$ e $y_s\ge a$.
Sea $l'$ un corte del piso $s+1$ y $l$ su corte del piso $s$, con $l'\le l\le l'+1$.
Si $l'$ es izquierdo y $l$ derecho: $a\le l\le l'+1\le W-s<a$. Absurdo.
Si $l'$ es derecho y $l$ izquierdo: $a\le l'\le l\le W-s<a$. Absurdo.
Ambos están del mismo lado. El estiramiento suma 0 a los dos o 1 a los dos. La ventana se conserva.

Conteos. Las partes chicas miden $<W\le a$ y no cambian. Las grandes pasan de $\mu$ a $\mu+1$.
Comparamos con el $c'_\mu$ de $N(a+1)$ y masa final $W_k+1$.
Para $\mu<a$: $c'_\mu=\#\{\text{ext}>\mu\}=c_\mu$.
Para $\mu=a$: $c'_a=t-(t-1)-1=0$, y no hay partes de tamaño $a$.
Para $\mu>a$: $c'_\mu=\#\{i:g_i>\mu-1-a\}-[W_k>\mu-1]=c_{\mu-1}$.
Los conteos coinciden. Por (F2) la pila nueva es válida. $\square$

**Nota sobre la cota (corrección de la revisión).** Con $a=W-1$ la regla de estiramiento se rompe.
Sea $N$ una recta de $W-1$ puntos, un punto $u$ fuera y $p$ fuera. Tomemos $a=W-1$.
Ejemplo con 7 puntos: recta $\{2,\dots,6\}$, $p=0$, $a=5$, $W_k=6$.
La pila $(1^5,5),(5,4),(5,3),(5,2),(5,1)$ verifica contra $h$.
El estiramiento da $(1^5,6),(6,4)$. El corte 6 no tiene corte 6 ni 7 abajo.
La ventana se rompe en $s=1$, donde $W-s<a$ falla.
Con 4 puntos en posición general y $a=2$, la pila $(2,2),(1,1,1)$ tiene dos partes grandes en un piso.
La ruptura afecta la prueba, no el enunciado. En esos casos $N(a+1)$ tiene pila.
Registro: `revision/continuacion/un-punto-2/t4_lemaE_8.json`.

**Corolario E1.** Sea $(N,p)$ un par. Si $N(W)$ tiene una pila fina con masa final $\ge W+1$, vale el teorema H para todo $a\ge W$.
Entonces quedan solo los pesos $a=1,\dots,W-1$: una cuenta finita.
El recíproco también vale para $a\ge W+1$: restar una unidad a la parte grande conserva todo.
Corrección de la revisión: el recíproco pide una pila de $N(a)$ con masa final $W_k\ge a+2$.
El tablero de rayos de `continuacion-ponderada/raiz/TABLERO_DE_RAYOS.md` es una pila de este tipo.

**Cómputo** (`exp_i2.py`, `registros/i2.log`). Catálogo hasta 8 puntos (166 perfiles), $1\le a\le W+2$.
Se verificaron 1.386 ideales. Se estiraron y verificaron 497 pilas con $a\ge W$. Hubo 0 fallas.
La búsqueda agotó nodos en un solo caso: el casi lápiz de 8 puntos con $a=9$. Ese caso tiene la pila de un piso.

## 5. Idea I3: $p$ en el medio

Espesores $(1^j,a,1^r)$ con $j\ge1$. La ventana hacia el piso de $p$ tiene ancho $a$.
Por I4, un bloque inferior de masa $\le a+1$ no prohíbe cortes de ese piso.
La transición siguiente tiene ventana 1.

**Cómputo** (`exp_i3.py`, `registros/i3.log`). Catálogo hasta 7 puntos y $a\in\{2,3,5,8\}$.
Siempre alcanzó $j=1$: 272 casos (68 perfiles por 4 pesos), 0 fallas, 272 ideales verificados.
Con $j=1$ el piso de abajo tiene masa $n-1$ y el de $p$ masa $W-1$.

**Qué opción sirve.** En todo el catálogo probado sirven las tres. I1 sirve siempre y no depende de $a$.
No encontramos un par $(N,p)$ que obligue a elegir I2 o I3. La idea I5 no hace falta en el rango medido.

## 6. Teorema T: torres flexibles

Este teorema resuelve casos de la conjetura P con un programa entero chico.
Usa el pegado por marcas de `UPP`.

Fijemos un orden $g_1,\dots,g_t$ de los rayos. Pongamos $h_j=g_1+\cdots+g_{j-1}$.
Sea $b_w=\#\{\text{exteriores con }\ell>w\}$, contando las exteriores de dos puntos.

**Teorema T.** Supongamos enteros $n_{w,j}\ge0$, con $w\ge2$ y $2\le j\le t$, tales que
$$\sum_{w}w\,n_{w,j}\le g_j\quad\forall j,\qquad \sum_j h_j\,n_{w,j}\ge b_w\quad\forall w\ge2 .$$
Entonces el teorema H vale para $(N,p)$ y todo peso $a\ge1$.

*Prueba.* Sea $E=E(g_1,\dots,g_t)$ y $l_i=g_1+\cdots+g_i$.
La fila $y$ con $l_{i-1}\le y<l_i$ tiene ancho $W-l_i=g_{i+1}+\cdots+g_t$.
Llamamos torre $j$ a las columnas $[W-l_j,W-l_{j-1})$. Tiene ancho $g_j$.
Aparece exactamente en las filas $y<h_j$. Cada fila es la unión de sus torres.

Ranuras. En la torre $j$ ponemos $n_{w,j}$ ranuras de ancho $w$, contiguas desde la izquierda.
Caben por la primera desigualdad. A cada ranura le damos una altura $c\in[0,h_j]$.
Elegimos las alturas para que las ranuras de ancho $w$ sumen exactamente $b_w$. La segunda desigualdad lo permite.

Segmentos. En la fila $y<h_j$, una ranura de altura $c$ está activa si $y\ge h_j-c$.
Activa, forma un segmento. Inactiva, sus columnas son unidades.
Las columnas de la torre fuera de las ranuras son unidades. Marcamos el extremo derecho de cada segmento.

Apoyo. Al subir una fila, las ranuras activas solo aumentan. Algunas torres desaparecen por la derecha.
Los extremos de la fila $y+1$ son extremos de la fila $y$. Los bordes de las torres son extremos en todas las filas.
Vale la regla de apoyo del lema 1 de `UPP`. Ese lema marca además las esquinas.

Conteo. Hay $b_w$ segmentos de ancho $w\ge2$. Las celdas de $E$ son $\sum_{i<j}g_ig_j$.
Cada par de puntos de rayos distintos está en una sola exterior. Luego $\sum_{w\ge1}w\,b_w=\sum_{\text{ext}}\binom{\ell}{2}=\sum_{i<j}g_ig_j$.
Por diferencia hay exactamente $b_1$ segmentos de ancho 1.
El lema 1 de `UPP` traduce esto en el histograma (M). El lema 0 de `UPP` da el ideal puro para todo $a$. $\square$

**Corolario T1.** Sean $g=\min_i g_i$ y $\ell^*$ la mayor exterior. Supongamos $g\ge\ell^*-1$.
Supongamos también que hay a lo sumo $g^2$ exteriores con tres o más puntos.
Entonces el teorema H vale para $(N,p)$ y todo $a$.

*Prueba.* Sea $m=\ell^*-1\le t-1$. El lema 3 de `UPP` da $N_{w,c}\ge0$, con $1\le w,c\le m$,
tales que $\sum_c cN_{w,c}=g$ y $\sum_w wN_{w,c}=g$.
Ponemos $n_{w,j}=N_{w,j-1}$ para $w\ge2$. La torre $j$ usa ancho $\le g\le g_j$.
Como $h_{c+1}\ge cg$, las ranuras de ancho $w$ dan $\sum_c h_{c+1}N_{w,c}\ge g^2\ge b_2\ge b_w$. $\square$

**Corolario T2 (plano afín).** Sea $N$ un plano afín de orden $q\ge3$, no necesariamente desarguesiano. Sea $p$ cualquier punto.
Entonces el teorema H vale para todo $a$.

*Prueba.* Hay $t=q+1$ rayos de $g=q-1$ puntos. Hay $q^2-1$ exteriores, todas de $q$ puntos.
Así $b_w=q^2-1=g(g+2)$ para $2\le w\le g$. La torre $j=c+1$ tiene altura $cg$, con $1\le c\le g+1$.
Ponemos $n_{w,c+1}=[c=w+1]+[c=g+1-w]$ para $2\le w\le g$.
La torre $c+1$ recibe a lo sumo los anchos $c-1$ y $g+1-c$. Suman a lo sumo $g$.
Las ranuras de ancho $w$ dan $(w+1)g+(g+1-w)g=g(g+2)=b_w$ copias. Si $w=g/2$, la entrada vale 2 y la cuenta es la misma. $\square$

**Corolario T3 (plano proyectivo menos un punto).** Sea $\Pi$ un plano proyectivo de orden $q\ge3$ y $x$ un punto.
Sea $N=\Pi\setminus x$ y $p$ cualquier punto de $N$. Entonces el teorema H vale para todo $a$.

*Prueba.* Ordenamos los rayos: $q$ de tamaño $q$ y al final el rayo $px$, de tamaño $q-1$.
La torre $c+1$ tiene altura $cq$ y ancho $q$ para $c\le q-1$. La torre $q+1$ tiene ancho $q-1$ y altura $q^2$.
Las exteriores por $x$ son $q$, de $q$ puntos. Las otras $q^2-q$ tienen $q+1$ puntos.
Así $b_w=q^2$ para $2\le w\le q-1$ y $b_q=q^2-q$.
Para $2\le w\le q-2$ ponemos una ranura de ancho $w$ en las torres $w+1$ y $q-w+1$. Dan $wq+(q-w)q=q^2$ copias.
Ponemos el ancho $q-1$ en la torre $q+1$: da $q^2$ copias. Ponemos el ancho $q$ en la torre $q$: da $(q-1)q$ copias.
La torre $c+1$, con $2\le c\le q-2$, recibe los anchos $c$ y $q-c$. Suman $q$. Las torres $2$, $q$ y $q+1$ cumplen su ancho. $\square$

Los corolarios T2 y T3 son casos de `continuacion-ponderada/geometry/PERFORACION_TOTAL_TRANSVERSAL.md`.
Allí se quita un punto de cada grupo de un $TD(q+1,q)$. Nuestras pruebas son cortas y no usan cómputo.
`torres_familias.py` resolvió el sistema entero sin la construcción explícita: AG para $3\le q\le31$ y PG menos un punto para $3\le q\le30$.
Con $q=31$ el programa entero agotó su tiempo. El corolario T3 cubre ese caso. Registro: `registros/torres_familias.log`.
`registros/torres_planos.log` verifica los ideales de AG(2,4), AG(2,5) y de PG(2,4), PG(2,5) menos un punto.
`corolarios_t.py` controla las ranuras de T2 y T3 para $3\le q\le200$.
También construye y verifica sus ideales en AG(2,q) y PG(2,q) menos un punto, para $q\in\{3,4,5,7\}$ (`registros/corolarios_t.log`).

El corolario contiene el teorema 3 de `UPP`. Allí $b_2=g^2$ y $\ell^*=t\le g+1$.
El teorema T admite rayos desiguales, exteriores de varios tamaños y alturas parciales.
Las alturas parciales resuelven el problema de divisibilidad señalado en la sección 6 de `UPP`.

**Cómputo** (`torres_flex.py`, `exp_torres.py`, `registros/torres_flex.log`).
Cada certificado construye las marcas y el ideal del lema 0. Se verificó contra $h$ para $a\in\{1,2,5\}$.

| Prueba | Perfiles | Con certificado T | Ideales verificados | Verificación mala |
|---|---:|---:|---:|---:|
| Catálogo, 4 a 10 puntos | 1.020 | 524 | 524 | 0 |
| Espacios grandes con al menos tres rayos de $\ge3$ puntos | 3.623 | 352 | 168 (hasta 30 puntos) | 0 |

Registros: `registros/torres_flex.log` y `registros/torres_grandes.log` (programa `torres_grandes.py`).
En el catálogo hasta 10 puntos, toda falla de T tiene a lo sumo dos rayos de 3 o más puntos.
Hasta 9 puntos tiene a lo sumo uno. Esos casos caen en `continuacion-ponderada/geometry/TERCER_RAYO_TRES.md`.
Ese teorema previo pide a lo sumo dos rayos de más de tres puntos. No lo revisamos aquí.
En los espacios grandes T cubre cerca del 10 % del régimen difícil. Cubre las estructuras regulares: diseños, planos afines, planos sin un punto.
T falla cuando las exteriores largas piden segmentos más anchos que los rayos.
Ejemplo: AG(2,4) más un punto del infinito, en un punto afín. Rayos $(4,3,3,3,3)$, tres exteriores de 5 puntos.
Los segmentos de ancho 4 solo caben en la torre del rayo de 4. Las torres de ancho 3 alojan una ranura cada una.
Faltan copias de los anchos 2 y 3. I1 sí vale allí (programación entera).

## 7. Qué queda abierto

- La conjetura P en general. Es el único paso que falta para el teorema H.
- Una prueba de la conjetura P numérica. Debería ser una cuenta de empaquetamiento, como el lema 2 de D′.
- La holgura es lineal y la masa cuadrática (sección 3.2). Una prueba necesita un esquema casi exacto.

**Mejor idea siguiente.** Dos caminos.

1. Marcas no alineadas. El teorema T alinea los segmentos con las torres. Eso desperdicia ancho.
   El lema 0 de `UPP` admite cualquier segmentación con la regla de apoyo. Conviene medir esa versión con programación entera.
2. Probar C1 por inducción sobre los pisos.
   C1 fija el primer piso de $Q$: el encogimiento de $\pi_p$. La pared nueva es otra composición.
   Hace falta caracterizar las paredes alcanzables. Con ellas el paso inductivo se vuelve una comparación de ventanas.

El teorema T usa otra forma de $\Gamma'$: columnas sobre $E$, como el lema 0 de `UPP`. No usa pisos.

## 8. Archivos

- `nucleo.py`: perfiles, pila fina por profundidad, ideal de una PVE y verificación.
- `i1.py`, `registros/i1_m10.json`: I1 en el catálogo.
- `grandes.py`: espacios grandes (cuerpos finitos propios, grillas, diseños).
- `milp_i1.py`, `i1_grandes.py`, `registros/i1_grandes.log`: I1 por programación entera.
- `hipotesis_i1.py`, `canonica.py`, `registros/hipotesis_i1.log`, `registros/canonica_*.log`: formas canónicas.
- `perfiles_libres.py`, `perfiles_libres_modos.py`, `perfiles_milp.py`: perfiles numéricos.
- `i2.py`, `exp_i2.py`, `registros/i2.log`: I2 y lema E.
- `exp_i3.py`, `registros/i3.log`: I3.
- `torres_flex.py`, `exp_torres.py`, `registros/torres_flex.log`: teorema T.
- `torres_familias.py`, `corolarios_t.py`: corolarios T2 y T3.
- `dprima_pared.py`, `registros/dprima_pared.log`: el primer piso de D′ contra la pared.
