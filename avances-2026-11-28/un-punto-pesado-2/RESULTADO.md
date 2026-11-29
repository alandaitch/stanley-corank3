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

**Tercera ronda (secciones 9 a 12).** Estado parcial; ver la sección 9 para el detalle.

| Resultado | Estado |
|---|---|
| Teorema TX (ranuras compuestas) y TX′ (ranuras deslizantes) | probado; certificado por programa entero |
| Lema 10.5: forma explícita de (★) del teorema 10.1′ | probado |
| Teorema TP (puentes entre torres) | probado; certificado por programa entero |
| 10.1′, T y TP cubren todos los perfiles medidos: 1.020 del catálogo y 4.139 grandes | cómputo de certificados, cada uno verificable |
| Teorema TL (puentes largos); cubre las siete grillas del hueco con $m\in\{9,10\}$, donde fallan 10.1′, T y TP | probado; certificado por programa entero |
| Caza de contraejemplos a la conjetura P | sin contraejemplo (sección 13) |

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

## 9. Tercera ronda: régimen duro y frontera

Las secciones 0 a 8 no cambian, salvo las correcciones marcadas de la revisión.
Lo nuevo está en las secciones 9 a 16. Revisión de las secciones 0 a 8: `revision/continuacion/un-punto-2/INFORME.md`.
Régimen duro: pares $(N,p)$ con al menos tres rayos de tres o más puntos.

### 9.1. Teorema TX: torres con ranuras compuestas

Usamos la notación del teorema T: orden $g_1,\dots,g_t$, alturas $h_j=g_1+\cdots+g_{j-1}$, demandas $b_w$.
Una ranura compuesta de tipo $\kappa$ es una partición $\kappa$ de $u=|\kappa|$, con $u\le g_j$.
Vive en $u$ columnas contiguas de la torre $j$. Tiene tres fases, de abajo hacia arriba:
unidades, los segmentos de $\kappa$ durante $x$ filas, y un solo segmento de ancho $u$ durante $y$ filas, con $x+y\le h_j$.
El teorema T es el caso $\kappa=(1^u)$ o $\kappa=(u)$.

**Teorema TX.** Supongamos enteros $n_{j,\kappa},X_{j,\kappa},Y_{j,\kappa}\ge0$ tales que
$$\sum_\kappa|\kappa|\,n_{j,\kappa}\le g_j,\qquad X_{j,\kappa}+Y_{j,\kappa}\le h_j\,n_{j,\kappa},$$
$$\sum_{j,\kappa}X_{j,\kappa}\,\mathrm{mult}_w(\kappa)+\sum_{j,\,|\kappa|=w}Y_{j,\kappa}=b_w\quad\forall w\ge2 .$$
Entonces el teorema H vale para $(N,p)$ y todo $a\ge1$.

*Prueba.* Repartimos los totales entre las $n_{j,\kappa}$ ranuras. Llenamos cada ranura hasta $h_j$ filas: primero $y$, después $x$.
La condición $X+Y\le h_jn$ garantiza que alcanza. Cada ranura recibe $x_i+y_i\le h_j$.
En la ranura, la fila $y<h_j$ muestra un segmento de ancho $u$ si $y\ge h_j-y_i$.
Muestra los segmentos de $\kappa$ si $h_j-y_i-x_i\le y<h_j-y_i$. Debajo muestra unidades.
Al subir una fila, cada ranura pasa de unidades a $\kappa$ o de $\kappa$ a un segmento. Solo se borran extremos.
Los bordes de torres son extremos en todas las filas donde existen. Vale la regla de apoyo, como en el teorema T.
Hay exactamente $b_w$ segmentos de ancho $w\ge2$. La cuenta de celdas da $b_1$ segmentos de ancho 1.
Los lemas 1 y 0 de `UPP` terminan la prueba. $\square$

**Límite estructural.** Toda variante alineada con torres necesita $\ell^*-1\le\max_{j\ge2}g_j$.
Un segmento de ancho $w$ cabe solo en una torre de ancho $\ge w$.
Si una exterior es más larga que todos los rayos más uno, ninguna variante de torres sirve.

### 9.2. Ranuras deslizantes

Leímos los certificados del criterio M alineado (`marcas_milp.py`, opción `alinear`) donde TX falla.
El criterio M es el pegado por marcas de `UPP` con segmentación libre, resuelto por programa entero.
Aparece siempre el mismo motivo: un corte que se corre una columna a la izquierda en cada fila.
La regla de apoyo lo permite: el extremo nuevo $k-1$ se apoya en el extremo $k$ de abajo.

Una ranura deslizante de tipo $(u,k_0,k_1)$, con $u\ge2$ y $u>k_0\ge k_1\ge1$, tiene estas fases, de abajo hacia arriba:
unidades; la composición $(k,u-k)$ durante $r_k\ge1$ filas, para $k=k_0,k_0-1,\dots,k_1$; un segmento $(u)$ durante $y$ filas.
La suma de filas es a lo sumo $h_j$.

**Teorema TX′ (compuestas y deslizantes).** Agreguemos al programa del teorema TX variables
$n_{j,\tau}$, $Y_{j,\tau}$ y $Z_{j,\tau,k}$ para cada tipo deslizante $\tau=(u,k_0,k_1)$, con
$$Z_{j,\tau,k}\ge n_{j,\tau}\ (k_1\le k\le k_0),\qquad Y_{j,\tau}+\sum_kZ_{j,\tau,k}\le h_j\,n_{j,\tau}.$$
El ancho $u$ entra en la cota de la torre. En la demanda $b_w$, el estado $k$ aporta $[k=w]+[u-k=w]$ por fila, y la fase final aporta $[u=w]$.
Si el programa tiene solución, el teorema H vale para $(N,p)$ y todo $a$.

*Prueba.* Igual que TX. El reparto da a cada ranura al menos una fila por estado y a lo sumo $h_j$ filas.
La transición de unidades a $(k_0,u-k_0)$ solo borra extremos. Lo mismo $(k_1,u-k_1)\to(u)$.
La transición $(k,u-k)\to(k-1,u-k+1)$ crea el extremo $k-1$. Se apoya en el extremo $k$ de la fila de abajo.
Los extremos $u$ y los bordes de ranuras y torres están en todas las filas. Vale la regla de apoyo. $\square$

`torres_ext.py` (función `ranuras_mixtas`) resuelve el programa. `filas_mixtas` construye las marcas.
Cada certificado se verifica con el ideal del lema 0 contra $h$.

**Medición de TX′.** En una muestra al azar de 120 perfiles del régimen duro de `grandes.py`:
T cubre 8 y TX′ cubre 72 (`registros/muestra_duro_1.log`).
Sobre los perfiles grandes donde falla T, TX′ cubre 1.506 de los primeros 2.601 (58 %; `registros/tx_grandes.log`, corrida cortada al cierre). Se verificaron 338 ideales, 0 malos.
El resto pide segmentos más anchos que las torres. Lo cubren 10.1′ (sección 10) o los puentes (secciones 12 y 14).
En la familia AG(2,q) más $c$ puntos del infinito, $3\le q\le9$, T, TX o TX′ cubren todos los casos salvo $q=9$, $c=1$, punto afín (`registros/tx_familias.log`). Ese caso cae en 10.1′.

## 10. La condición (★) del teorema 10.1′ en forma explícita

`PUD` abrevia `avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md`. El teorema 10.1′ está en su sección 11.
Allí $S=N$, $x=p$ y $S'=Q$. El teorema da el ideal para todo peso $a$ de $p$ y peso común $b$ en $Q$.
Sean $K'$, $k'=W-K'$, $J$ y $R_l=\sum_{L\ne L_0}(|L|-1-l)^+$ los datos de D′ de $Q$.
Sean $\gamma_1\ge\gamma_2\ge\cdots$ los rayos no designados, con cortes $c_j=\gamma_1+\cdots+\gamma_j$ y $c_0=0$.

**Lema 10.5.** (★) con orden decreciente equivale a esto: para cada $j\ge1$ con $\gamma_j\ge3$ y $c_{j-1}<\min(k',c_r)$,
$$\gamma_j-2\le J\qquad\text{y}\qquad R_{\gamma_j-2}\ \ge\ c_{j-1}+1 .$$

*Prueba.* Vale $R_l-R_{l+1}=\#\{L\ne L_0:|L|\ge l+2\}\ge1$ para $l\le J$. Así $R_1>R_2>\cdots>R_J>0$.
Para $s\le k'$, la función $\varphi(s)-1=\#\{l\le J:R_l\ge s\}$ baja a lo sumo una unidad cuando $s$ sube una.
Entonces $Z+1+\varphi(Z+1)$ no decrece en $Z<k'$.
Para $Z\in[c_{j-1},c_j-1]$ el menor corte $\ge Z+1$ es $c_j$. El peor caso es $Z=c_{j-1}$.
La condición queda $\gamma_j\le1+\varphi(c_{j-1}+1)$.
Si $\gamma_j\le2$ vale siempre. Si no, equivale a $\#\{l\le J:R_l\ge c_{j-1}+1\}\ge\gamma_j-2$.
Como $R$ decrece, esto es $\gamma_j-2\le J$ y $R_{\gamma_j-2}\ge c_{j-1}+1$. $\square$

`estrella.py` compara las dos formas en 5.025 perfiles (catálogo y espacios grandes): 0 diferencias.

**Lectura.** $R_{\gamma-2}$ suma, sobre las rectas de $Q$ distintas de $L_0$, el exceso $|L|-\gamma+1$ de las rectas de al menos $\gamma$ puntos.
La condición pide que ese exceso supere la masa de los rayos anteriores.
Las rectas largas de $Q$ alimentan (★). Los rayos iguales aportan exceso 1 cada uno.
Por eso 10.1′ falla cuando los rayos son largos y las exteriores cortas: diseños transversales $TD(t,g)$ con $t<g$ y grillas con un punto del infinito.
Ese es justo el régimen de las torres: allí los segmentos caben en las torres.

## 11. Cobertura por teoremas

Decisión por par $(N,p)$, sin buscar pilas:

1. Si $Q$ es colineal, sirve el piso único (sección 0).
2. Si vale (★) en la forma del lema 10.5, sirve el teorema 10.1′ de `PUD`. Es una cuenta cerrada.
3. Si no, se prueba el teorema T, y después TX′. Son programas enteros chicos con certificado.
4. Si no, se prueban los puentes: TP (sección 12) y TL (sección 14).
5. Como último recurso, el criterio M: marcas libres por programa entero (`marcas_milp.py`).

El lema E no hace falta: todos esos criterios valen para todo $a$ a la vez.
Estado de 10.1′: probado por otro agente. Su archivo pide aún la confirmación de un revisor.

### 11.1. Medición

Programas: `cobertura.py` (catálogo), `estrella.py`, `fuera_101.py` (espacios grandes).

| Conjunto | Perfiles | Piso único | 10.1′ | T | TX′ además | M además | Sin cubrir |
|---|---:|---:|---:|---:|---:|---:|---:|
| Catálogo, 4 a 10 puntos | 1.020 | 7 | 1.011 | 2 | 0 | 0 | 0 |
| Espacios grandes (`grandes.py`) | 4.139 | 0 | 4.064 | 72 | 0 | 3 | 0 |
| Régimen duro dentro de los grandes | 3.623 | 0 | 3.548 | 72 | 0 | 3 | 0 |

Así los teoremas cerrados o con certificado chico (10.1′, T) cubren todo el catálogo.
En los espacios grandes cubren 4.136 de 4.139 perfiles. Los otros 3 tienen certificado M verificado contra $h$.
Registros: `registros/cobertura_catalogo.log`, `registros/fuera_101.log`.

**Dónde falla 10.1′.** Solo en 75 perfiles de los grandes. Todos son diseños transversales $TD(t,g)$ con $t<g$ o grillas reales con un punto del infinito.
Allí los rayos son largos y las exteriores cortas. El lema 10.5 lo explica.
El teorema T cubre 72 de los 75: todos los diseños y las grillas con exteriores de a lo sumo $g+1$ puntos.

**Las tres clases que quedan fuera de 10.1′, T y TX′.**

| Espacio | $p$ | Rayos | Exteriores largas |
|---|---|---|---|
| grilla $5\times7$ con un punto del infinito | punto del infinito de las rectas de 5 | $(5^7)$ | cinco de 7 |
| grilla $6\times7$ con dos puntos del infinito | punto del infinito de las rectas de 6 | $(6^7,1)$ | seis de 8 |
| grilla $6\times7$ con tres puntos del infinito | igual | $(6^7,2)$ | seis de 8 |

Patrón: grilla real $m\times n$, $p$ el punto del infinito de las rectas cortas, y exteriores de $\ge g+2$ puntos.
Los segmentos de ancho $\ge g+1$ no caben en torres. Las transversales de la grilla son pocas y cortas, y (★) falla.
La sección 12 cubre las tres con un teorema nuevo (puentes entre torres).

**Resultado de la sección 11 con la sección 12.** 10.1′, T y TP cubren el 100 % de los perfiles medidos: 1.020 del catálogo y 4.139 de los espacios grandes.

## 12. Teorema TP: puentes entre torres

Las tres clases de la sección 11 piden segmentos más anchos que cualquier torre.
Los certificados del criterio M muestran cómo: un segmento cruza el borde entre dos torres en las filas bajas.
Más arriba, un corte desliza hacia el borde. Cuando la torre derecha termina, el borde ya es un extremo.

**Puente.** Sea $B$ el borde entre la torre $j$ (derecha, altura $h_j$, ancho $g_j$) y la torre $j+1$ (izquierda).
Un puente de tipo $(a,c,k_1)$, con $1\le a\le g_{j+1}$, $1\le c\le g_j$, $u=a+c$ y $k_1\in\{a,a+1\}$, $k_1\le u-1$, ocupa las columnas $[B-a,B+c)$.
En las filas $y<h_j$, de abajo hacia arriba: unidades; el segmento $(u)$ durante $Y$ filas; la composición $(k,u-k)$ durante $r_k\ge1$ filas, para $k=u-1,\dots,k_1$.
La última de esas filas es $y=h_j-1$. Luego, en las $g_j$ filas $h_j\le y<h_{j+1}$, queda el segmento $[B-a,B)$.
Cada borde admite a lo sumo un puente. La torre $j$ cede $c$ columnas a su izquierda. La torre $j+1$ cede $a$ columnas a su derecha.

**Teorema TP.** Agreguemos al programa del teorema TX′ un puente opcional por borde, con variables binarias $z_{j,\tau}$ y enteras $Y_{j,\tau}$, $r_{j,\tau,k}$:
$$\sum_\tau z_{j,\tau}\le1,\qquad r_{j,\tau,k}\ge z_{j,\tau},\qquad Y_{j,\tau}+\sum_kr_{j,\tau,k}\le h_j\,z_{j,\tau}.$$
Los anchos cedidos entran en las cotas de ambas torres. En la demanda $b_w$, el puente aporta $Y[u=w]$, $r_k([k=w]+[u-k=w])$ y $g_j[a=w]$.
Todos los anchos usados deben ser a lo sumo $m=\ell^*-1$.
Si el programa tiene solución, el teorema H vale para $(N,p)$ y todo $a\ge1$.

*Prueba.* Las ranuras propias de cada torre se ubican entre las columnas cedidas. Siguen las reglas de TX′.
Regla de apoyo en el puente. Pasar de unidades a $(u)$ o a $(u-1,1)$ solo borra extremos.
El paso $(u)\to(u-1,1)$ crea el extremo $B+c-1$. Se apoya en $B+c$.
El paso $(k,u-k)\to(k-1,u-k+1)$ crea el extremo $B-a+k-1$. Se apoya en $B-a+k$.
Los extremos $B-a$ y $B+c$ están en todas las filas $y<h_j$: son bordes de regiones vecinas.
En la fila $h_j$ desaparece la torre $j$. El extremo final de la fila es $B$.
La fila de abajo tiene el extremo $B-a+k_1\in\{B,B+1\}$. Así $B$ tiene apoyo.
Arriba, el segmento $[B-a,B)$ no cambia. Desaparece junto con la torre $j+1$.
Conteo. Los segmentos de ancho $w\ge2$ suman $b_w$. Las celdas dan $b_1$ segmentos de ancho 1.
Los lemas 1 y 0 de `UPP` terminan la prueba. $\square$

**Cómputo** (`puentes.py`, `exp_puentes.py`, `registros/puentes.log`).
TP cubre las tres clases de la sección 11 y nueve grillas más con el punto del infinito de las rectas cortas, hasta $6\times8$.
También cubre 60 de 60 perfiles de una muestra donde falla T (hasta 30 puntos).
Hubo 72 certificados verificados contra $h$ y 0 verificaciones malas.

## 13. Caza de contraejemplos a la conjetura P

Un contraejemplo sería un par $(N,p)$ sin pila fina de $Q$ con pared $\pi_p$, en ningún orden de rayos ni masa final.
Programas: `caza.py` (densos y planos), `frontera.py`, `grillas_finas.py`, `grillas_inf_escaneo.py`, `franjas.py`.
Cada "sí" se verificó contra $h$ (cierre, pureza y función de Hilbert) hasta 40 puntos.

| Búsqueda | Perfiles nuevos | Con I1 | Sin I1 | Registro |
|---|---:|---:|---:|---|
| Densos de 11 a 16 puntos en PG(2,4) y PG(2,5), $p$ en 3 a 6 rectas largas, tres semillas | 623 | 623 | 0 | `registros/caza_densos_*.log` |
| Planos de orden 7 con 0 a 4 puntos del infinito, punto afín y punto del infinito | 9 | 9 | 0 | `registros/caza_planos.log` |
| Solo $t$ rayos largos en PG(2,q), $q\le9$ (`frontera.py`) | 40 | 40 por teoremas (10.1′ en 23, T en 17) | 0 | `registros/frontera_0.json` |
| Grillas del hueco, $m\in\{9,10\}$ (sección 14) | 7 | 7 por TL | 0 | `registros/grillas_hueco*.log` |
| Grillas del hueco con $m=11$: $n\in\{24,27,31\}$ | 3 | 3 por TL ($n=31$ sin verificar contra $h$) | 0 | `registros/grillas_hueco_11*.log` |
| Grillas $m\times n$ con $p$ en las rectas cortas y $n>2m+1$ ($m\le4$, $n\le11$) | 8 | 8 (por 10.1′) | 0 | `registros/grillas_finas.log` |
| Franjas de AG(2,q), $q\in\{5,7\}$, $p$ punto del infinito de las columnas | 4 | 4 (por 10.1′) | 0 | `registros/franjas_5-7_0.log` |
| Grillas $m\le8$, $n\le20$, uno a tres puntos del infinito: 1.539 perfiles; falla (★) en 521 | 521 | 521 por teoremas: T en 460, puente simple en 61 | 0 | `registros/grillas_inf_escaneo.log`, `registros/grillas_inf_ilp.log` |

En la fila de grillas, el puente simple es TL con $s=1$. Esos 521 certificados no se verificaron uno por uno.
Las construcciones de TP y TL se verificaron contra $h$ en más de 80 casos (`registros/puentes.log`, `registros/tl_escala.log`, `registros/grillas_hueco*.log`).

Los planos afines de orden 7, 8 y 9 con $0\le c\le q+1$ puntos del infinito caen todos en el teorema 10.1′, en los dos tipos de punto.
Lo mide `planos_teoremas.py` (`registros/planos_teoremas.log`). La búsqueda exacta allí solo confirma.

## 14. Teorema TL: puentes que cruzan varias torres

**El hueco.** `grillas_escaneo.py` evalúa en forma cerrada las grillas $m\times n$, con $p$ el punto del infinito de las rectas de $m$ puntos.
Marca si vale (★) y si el ancho máximo $n-1$ cabe en una torre ($\le m$) o en un puente simple ($\le2m$).
Para $m\le8$ y $n\le30$, toda grilla tiene (★) o anchos $\le2m$. Ahí bastan 10.1′, T y TP.
Con $m=9$, $n\in\{20,21\}$, y con $m=10$, $22\le n\le26$, fallan (★) y los puentes simples. Registro: `registros/grillas_escaneo.log`.

**Puente largo.** Indices de torres $j=2,\dots,t$; la torre $j$ ocupa $[L_j,L_j+g_j)$, con $L_t=0$ y $L_j=L_{j+1}+g_{j+1}$.
La torre $j$ desaparece en la fila $h_j$. En la franja $[h_j,h_{j+1})$ hay $g_j$ filas y el extremo final de cada fila es $L_j$.
Un puente $(J,s,a,c)$, con $s\ge1$, ocupa $[x_0,x_1)$ con $x_0=L_{J-1}-a$ y $x_1=L_{J-s}+c$.
Cubre entero las torres $J-1,\dots,J-s+1$. Sea $d_i=L_i-x_0$. Sus fases, de abajo hacia arriba:

- Fase 0, filas $y<h_{J-s}$: unidades; $(u_0)$ durante $Y_0$ filas, con $u_0=d_{J-s}+c$; $(k,u_0-k)$ con $r_k\ge1$ filas, para $k=u_0-1,\dots,k_0$, donde $x_0+k_0=L_{J-s}+[c\ge2]$. La última fila es $h_{J-s}-1$.
- Franja $i$, para $i=J-s,\dots,J-2$: exactamente $g_i$ filas. Primero $(d_i)$ durante $Y_i\ge1$ filas; después $(k,d_i-k)$ con $r_k\ge1$, para $k=d_i-1,\dots,d_{i+1}+1$.
- Franja final $i=J-1$: el segmento $(a)$ durante $g_{J-1}$ filas.

Con $s=1$ es el puente del teorema TP.

**Teorema TL.** Agreguemos al programa del teorema TX′ puentes largos con variables binarias $z_P$ y enteras $Y$, $r$ por fase.
Cada borde $L_i$ lo cruza a lo sumo un puente. Los anchos cedidos entran en las cotas de las torres.
Las filas de cada fase cumplen las cotas de arriba. Todos los anchos usados son a lo sumo $m=\ell^*-1$.
La demanda $b_w$ suma las copias de todas las fases y $g_{J-1}[a=w]$.
Si el programa tiene solución, el teorema H vale para $(N,p)$ y todo $a\ge1$.

*Prueba.* Regla de apoyo dentro de una fase: como en TP, cada paso crea a lo sumo el extremo $e-1$ junto a un extremo $e$.
Cambio de fase. En la fila $h_i-1$ el puente tiene un extremo en $L_i$ o $L_i+1$. En la fila $h_i$ desaparece la torre $i$.
El extremo final $L_i$ tiene apoyo. El estado nuevo $(d_i)$ solo tiene los extremos $x_0$ y $L_i$.
El extremo $x_0$ es borde de la región vecina en todas las filas. Igual el extremo derecho $x_1$ mientras existe la torre $J-s$.
La franja $i$ termina con un extremo en $L_{i+1}+1$. Eso da el apoyo en la fila $h_{i+1}$.
La franja final conserva $[x_0,L_{J-1})$ hasta que desaparece la torre $J$.
Las ranuras propias no tocan las columnas de los puentes. El conteo y el cierre son los del teorema T. $\square$

`puentes_largos.py` implementa el programa (matriz dispersa) y la construcción de las marcas.
`grillas_hueco.py` lo aplica a las grillas del hueco.

**Cómputo** (`tl_escala.py`, `registros/tl_escala.log`). TL resolvió grillas con ancho pedido mayor que $2m$:
$3\times8$, $3\times9$, $4\times10$, $5\times12$, $6\times14$ y $7\times16$ (hasta 113 puntos). Cada certificado se verificó contra $h$.
Usa puentes con $s=2$. Ejemplo $7\times16$: dos puentes, uno cruza tres torres.
En la grilla $9\times20$ del hueco (181 puntos) el programa completo no decidió en 1.200 s (`registros/grillas_hueco_1200s.log`).
Los certificados chicos usan dos puentes con $a\le2$ y $s\le2$. Con esa restricción el programa se achica.
Así TL resolvió las dos grillas del hueco con $m=9$: $9\times20$ (181 puntos, 198 s) y $9\times21$ (190 puntos, 239 s).
Las dos verificaron contra $h$ (`registros/grillas_hueco_restringido.log`). En ambas falla (★) y el ancho pedido supera $2m$.
Con $m=10$ el hueco va de $n=22$ a $n=26$. Resultados (`registros/grillas_hueco_10*.log`):

| Grilla | Puntos | Restricción | Resultado | Tiempo |
|---|---:|---|---|---:|
| $10\times22$ | 221 | $a\le2$, $s\le2$ | certificado verificado; tres puentes | 1.734 s |
| $10\times23$ | 231 | $a\le2$, $s\le3$ | certificado verificado | 288 s |
| $10\times24$ | 241 | $a\le2$, $s\le3$ | certificado verificado; un puente cruza tres bordes | 331 s |
| $10\times25$ | 251 | $a\le2$, $s\le3$ | certificado verificado | 1.290 s |
| $10\times26$ | 261 | $a\le2$, $s\le3$ | sin decidir en 2.700 s | — |
| $10\times26$ | 261 | $a\le1$, $s\le3$ | certificado verificado; un puente cruza tres bordes | 904 s |
| $11\times24$ | 265 | $a\le2$, $s\le2$ | sin decidir en 2.400 s | — |
| $11\times24$ | 265 | $a\le1$, $s\le3$ | certificado verificado; dos puentes | 279 s |
| $11\times27$ | 298 | $a\le1$, $s\le3$ | sin decidir en 1.800 s | — |
| $11\times27$ | 298 | $a\le1$, $s\le3$, 3.000 s | certificado hallado; tres puentes, uno cruza tres bordes; verificado contra $h$ en una corrida repetida (`registros/grillas_hueco_11x27_verif.log`, 876 s) | 1.283 s |
| $11\times31$ | 342 | $a\le1$, $s\le3$ | sin decidir en 1.800 s | — |
| $11\times31$ | 342 | $a\le1$, $s\le3$, 3.000 s | certificado hallado; tres puentes; sin verificar por tamaño | 1.863 s |

Con $s\le2$ y $a\le2$, las grillas $10\times24$ y $10\times26$ son infactibles por ancho: un puente cubre a lo sumo 22 columnas.


## 15. Qué queda abierto tras la tercera ronda

- La conjetura P sigue sin prueba general. No hallamos contraejemplos.
- Cobertura por teoremas: todo perfil medido cae en 10.1′, T, TP o TL. Eso no es una prueba para todo $(N,p)$.
- Riesgo concreto: grillas $m\times n$ con $p$ en las rectas cortas, donde falla (★) y el ancho pedido supera $2m$.
  El hueco crece con $m$: para $m=13$ va de $n=28$ a $n=39$ (`registros/grillas_escaneo_11_13.log`).
  TL cubrió todo el hueco con $m=9$ y $m=10$ (siete grillas, hasta 261 puntos). Con $m=11$ halló certificados para $n=24$, $27$ y $31$ (el último sin verificar contra $h$). No probamos los demás $n$ del hueco de $m=11$ a $13$. Más arriba el programa entero se vuelve caro.
  No hay prueba de que TL alcance siempre: el ancho pedido crece como $n$ y un puente con $s$ cruces cubre unas $(s+1)m$ columnas.
- Una prueba general podría combinar el lema 10.5 con TL: (★) falla solo si las rectas largas de $Q$ son pocas.
  Pocas rectas largas dejan torres anchas o puentes libres. Falta convertir esa dicotomía en una cuenta.

## 16. Archivos de la tercera ronda

- `torres_ext.py`: teoremas TX y TX′ (ranuras compuestas y deslizantes), programa, marcas y verificación.
- `puentes.py`: teorema TP. `puentes_largos.py`: teorema TL (matriz dispersa).
- `marcas_milp.py`: criterio M general y alineado. `exp_marcas.py`: corrida en fallas de T.
- `cobertura.py`, `estrella.py`, `fuera_101.py`: cobertura por teoremas y lema 10.5.
- `exp_tx.py`, `tx_familias.py`, `planos_teoremas.py`: mediciones de TX′ y de planos con puntos del infinito.
- `exp_puentes.py`, `grillas_finas.py`, `grillas_escaneo.py`, `grillas_inf_escaneo.py`, `grillas_hueco.py`: grillas de frontera.
- `caza.py`, `frontera.py`, `franjas.py`, `muestra_duro.py`: caza de contraejemplos y muestras del régimen duro.
- Registros en `registros/` con los mismos nombres.
