# Teorema H por inflado tropical: caminos de muescas

Fecha: 29 de noviembre de 2026, cierre 06:40 UTC. Autor: un sistema de IA. Ningún humano revisó este texto.
Rutas relativas a esta carpeta. Registros en `registros/`. Fallas en `INTENTOS.md`.
"Probado" significa: prueba escrita aquí, sin revisión independiente.

## 0. Resumen

| Enunciado | Estado |
|---|---|
| Teorema H para toda $S$ y todo $p$ | **abierto** |
| Lema N: un camino por una muesca de cada piso de una pila fina da (C1) y calcula la sección | probado |
| Proposición 4: con $p$ fuera de toda recta máxima, ninguna partición independiente de $z$ sirve sobre D′ | probado |
| Teorema R: pila real fina anidada con recta final $L\ni p$ y muescas del bloque de $p$ en cadena ⇒ $S(a)$ tiene certificado para todo $a$ | probado (usa el Teorema 1 revisado y el Teorema 2.1 de `general`, que rehice aquí) |
| En el Teorema R, la condición de sección se cumple sola para toda pila con recta final $L\ni p$ | probado (Lema 5) |
| Regla A (D′ fijo y muescas) o regla B (pila real del Teorema R) cubren los 4.226 pares de 5 a 9 puntos | evidencia: todos verificados contra el conteo de bases, $a=1,\dots,5$ |
| Conjetura R (implica el Teorema H): toda $(S,p)$ tiene una pila real fina anidada con recta final por $p$ y muescas del bloque de $p$ en cadena | abierto; evidencia: regla B sola cubre los 4.226 pares de 5 a 9 puntos, verificados |
| Par de 43 puntos de PG(2,8) que resiste a los ejes | evidencia: regla B halla la pila; el ideal coincide con $h$ para $a=1,\dots,5$. No es criterio cerrado |
| Par de 48 puntos de PG(2,8) | evidencia: pared $x=0$ con recta final de 4 puntos (no máxima), hallada por búsqueda; verificada para $a=1,\dots,5$. No es criterio cerrado |
| "El certificado D′ se infla en todo punto" | **falso** (5 pares de 8 puntos; ninguna firma monótona sirve) |
| "La regla A sola cubre todo $p$ en una recta máxima" | **falso** (3 pares de 8 puntos, 63 de 9) |
| Regla A en PG(2,q): cubre $q=2$; falla en $q=3,4,5$ | falso para planos |
| PG(2,q) y AG(2,q), $q\le5$: pared $x=0$ con torre (caso del Teorema R) | evidencia: búsqueda con memoria, verificada para $a=1,\dots,5$ |

Lectura en tres líneas.
El inflado por caminos de muescas reduce (C1) a una condición de cadena sobre muescas. Es finita y local.
Con una pila real cuya recta final pasa por $p$, la condición de sección sale gratis. Sólo queda la cadena.
No sé probar que exista una pila con cadena para toda $(S,p)$. Ese es el hueco exacto.

## 1. Notación

$S$ es simple de rango 3 con $n$ puntos. $W=n-1$, $d=n-3$. $p$ es un punto.
Rayos de $p$: tamaños $g_1,\dots,g_t$ de los conjuntos $\ell\setminus p$, $\ell$ recta por $p$. Suman $W$.
$K$ es el tamaño máximo de recta y $k=n-K$.
Para una composición $c=(c_1,\dots,c_r)$ de $W'$, con sumas parciales $L_0=0,\dots,L_r=W'$:
$E(c)=\bigcup_{i=1}^{r-1}[0,L_i)\times[0,W'-L_i)\subset\mathbb N^2$. Es la escalera de `general` con los ejes cambiados.
La **muesca** del ladrillo $j$ es $n_j=(L_{j-1},\,W'-L_j)$. Su grado es $W'-c_j$. No está en $E(c)$.
$H_{S/p}=H_{E(g)}$ (fórmula (14) de `WEIGHTED_RESULTS.md`, sección 0).

Una **pila fina** es $\Gamma=\bigcup_{z=0}^{h-1}E(\pi_z)\times\{z\}$, con $\pi_z$ composición de $W-z$ con dos partes o más y $E(\pi_{z+1})\subseteq E(\pi_z)$.
Todas las esquinas de todos los pisos tienen grado $d$. Entonces $\Gamma$ es puro de grado $d$.
La pila D′ (`filas_dprima` en `base.py`) es fina con $h=k$.
Una pila real fina con recta final $L$ es una pila real de `WEIGHTED_RESULTS.md` con pesos uno y $Q_{k'+1}=L$, $k'=n-|L|$.
Su piso $z=s-1$ tiene por partes los tamaños de los bloques del centro $j_s$.

## 2. Lema N (caminos de muescas)

Sea $P=(p_0,p_1,\dots)$ un camino reticular en $\mathbb N^2$ con $p_0=0$ y pasos $e_1$ o $e_2$, con infinitos pasos de cada tipo.
Sea $f_i(a)$ el instante del paso en dirección $i$ que sale de la coordenada $i$ igual a $a$.
Definí $s_P(m)=1$ si $f_1(m_1)>f_2(m_2)$ y $s_P(m)=2$ si no. El sector 3 queda vacío.

**Lema N (probado).** Sea $\Gamma$ una pila fina. Elegí un ladrillo $j_z$ en cada piso, con muesca $n_z$ y valor $c_z=\pi_z(j_z)$.
Suponé que las muescas $\{n_z\}$ forman una cadena en el orden producto. Sea $P$ un camino que pasa por todas.
(i) $s_P$ es una partición monótona.
(ii) Vale (C1).
(iii) $\Gamma\cap Y\cong\Phi=\{(u,z):u<\ell_z\}$, con $\ell_z=W-z-c_z$ si $z<h$ y $\ell_z=0$ si no. El grado de $(u,z)$ es $u+z$.
(iv) $H_{\Gamma\cap Y}=H_{S/p}$ si y sólo si, para todo $v\ge2$:
$$\#\{z<h:c_z=v\}+[\,2\le v\le W-h\,]=\#\{i:g_i\ge v\}.\tag{N1}$$

*Prueba de (i).* $s_P(m)=\arg\max(f_1(m_1),f_2(m_2))$ con $f_i$ estrictamente crecientes y sin empates.
Subir la coordenada ganadora o bajar otra no cambia el ganador. La tercera coordenada no interviene. $\square$

*Prueba de (iii), primera parte: $Y=P\times\mathbb N$.* Como $S_3=\emptyset$, $m\in Y$ si y sólo si $(m_1,m_2)\in Y_2$.
$Y_2$ es la recta tropical de la partición plana. $\psi$ es inyectiva y sube el grado. Entonces $Y_2$ tiene un punto por grado.
$P$ también tiene un punto por grado. Basta ver $P\subseteq Y_2$.
Sea $p_r=(x,y)$ con $x\ge1$ y suponé $s_P(p_r-e_1)=1$: $f_1(x-1)>f_2(y)$.
En el instante $r$ el camino está en la columna $x$. Entonces $f_1(x-1)<r$. Está en la fila $y$. Entonces $f_2(y)\ge r$. Absurdo.
El caso $y\ge1$ es simétrico. $\square$

*Prueba de (iii), segunda parte.* $E(\pi_z)$ es un ideal de orden y $P$ es monótono. Entonces $E(\pi_z)\cap P$ es un prefijo de $P$.
El prefijo termina en la primera salida. Las celdas menores que $n_z$ están en $E(\pi_z)$:
si $x<L_{j-1}$ caen en la caja $j-1$, y si $x=L_{j-1}$, $y<W-z-L_j$, caen en la caja $j$.
El camino llega a $n_z$ por celdas menores. Entonces la primera salida es $n_z$ y el prefijo tiene $\deg n_z=W-z-c_z$ celdas. $\square$

*Prueba de (ii).* $\psi$ conserva $z$. Las esquinas de cada piso son caras.
Basta ver, en cada piso $F=E(\pi_z)$: para $m\in F$ con $i=s_P(m)$ existe una esquina $t$ de $F$ con $m+e_i\le t+e_{s_P(t)}$.
Si hay una esquina $t\ge m$ con $t_i>m_i$, sirve. Si alguna esquina $t\ge m$ tiene $t_i=m_i$ y $s_P(t)=i$, sirve.
Queda el caso malo. Sea $i=1$. Entonces $m+e_1\notin F$ y la única esquina $t\ge m$ con $t_1=m_1$ cumple $s_P(t)=2$.
Luego $f_2(m_2)<f_1(m_1)<f_2(t_2)$. El paso que sale de la columna $m_1$ ocurre a una altura $y$ con $m_2<y\le t_2$.
La celda $(m_1,y)$ está en $F$ y $(m_1+1,y)$ no. Es la primera salida. Por (iii) es una muesca $n=(L_{j-1},W'-L_j)$ alcanzada desde la izquierda.
Entonces $m_1=L_{j-1}-1$ e $y=W'-L_j$. La columna $L_{j-1}$ tiene altura $W'-L_j$. Como $m+e_1\notin F$, $m_2\ge W'-L_j=y$.
Eso contradice $m_2<y$. El caso $i=2$ es simétrico. $\square$

*Prueba de (iv).* El complemento de $E(g)$ es la unión de los conos $n_i+\mathbb N^2$.
Dos conos distintos se cortan en grado $\ge W$. Entonces, para $j\le W-1$, faltan $\sum_i(j-(W-g_i)+1)_+$ celdas de grado $j$.
En $\Phi$ faltan $\#\{z:\ell_z+z\le j\}$ celdas de grado $j$. Ambos conjuntos viven en grados $\le d=W-2$.
Igualá las diferencias primeras para $j\le W-2$: $\#\{z:\ell_z+z=j\}=\#\{i:g_i\ge W-j\}$.
Con $v=W-j$: $\ell_z+z=W-c_z$ si $z<h$ y $\ell_z+z=z$ si $z\ge h$. Sale (N1). $\square$

**Corolario N (probado).** Si además vale (N1), entonces $S(a)$ tiene certificado para todo $a\ge1$.
Prueba: Corolario 2.2 de `general` con la partición $s_P$. El certificado es $\{t+(a-1)e_{s_P(t)}:t\in T\}$. $\square$

Rehíce en esta sesión las pruebas de los Lemas A, B y C y del Teorema 2.1 de `general` (sección 2.2). No hallé errores.

## 3. Proposición 4 (límite de las particiones independientes de $z$)

**Proposición 4 (probado).** Sea $\Gamma$ puro con $\Gamma\subset\{z<h\}$ y $h\le W-2$.
Si una partición independiente de $z$ cumple (C1) y la condición de sección, entonces $p$ tiene un rayo $g_i\ge W-h$.
Para D′ ($h=k$): $p$ está en una recta de tamaño $K$, o sea en una recta máxima.

*Prueba.* $\Gamma\cap Y\subseteq P\times[0,h)$ tiene a lo sumo $h$ celdas de grado $h$.
Si todo $g_i\le W-h-1$, la fórmula de (iv) da $H_{E(g)}(h)=h+1$. Absurdo. $\square$

Consecuencia: con $p$ fuera de las rectas máximas hay que cambiar la pila o usar el sector 3.

## 4. Teorema R (pila real con $p$ en la recta final)

**Lema 5 (probado).** Sea una pila real fina anidada con recta final $L\ni p$. En cada piso elegí el bloque de $p$.
Entonces sus valores cumplen (N1) con $h=n-|L|$.

*Prueba.* Los centros son los puntos fuera de $L$. Cada uno está en una sola recta $\ell_i\ne L$ por $p$.
El bloque de $p$ en el piso del centro $j_s\in\ell_i$ es $\ell_i\cap Q_{s+1}$. Contiene a $p$.
Al borrar en orden los $g_i$ puntos de $\ell_i\setminus p$, ese bloque mide $g_i,g_i-1,\dots,1$. Cada valor aparece una vez.
Entonces $\#\{z:c_z=v\}=\#\{i:\ell_i\ne L,\ g_i\ge v\}$. Además $W-h=|L|-1$ es el rayo de $L$.
El término $[v\le W-h]$ cuenta ese rayo. Sale (N1). $\square$

**Teorema R (probado).** Sea $L$ una recta por $p$. Suponé una pila real fina anidada con recta final $L$.
Suponé que las muescas de los bloques de $p$ forman una cadena. Entonces $S(a)$ tiene certificado para todo $a\ge1$.

*Prueba.* El Teorema 1 de `WEIGHTED_RESULTS.md` (revisado) da que la pila certifica $S$.
El Lema N da (C1) y la sección. El Lema 5 da (N1). El Corolario N cierra. $\square$

Casos particulares. Bloque de $p$ siempre primero: el camino es el eje $y$ y la partición es el eje $x$ (pared $x=0$).
Bloque de $p$ siempre último: pared $y=0$. Son las paredes con torre de `rayos`. El Teorema R permite cualquier posición en cadena.
La recta $L$ no necesita ser máxima. Puede tener dos puntos.

## 5. Datos (tarea 1) y regla (tarea 2)

### 5.1 Familias sobre D′ fijo (`exp1.py`, `registros/exp1_7_8.log`)

Familias: ejes; caminos en los planos $xy$, $yz$, $xz$ (particiones independientes de una coordenada); ápices rectos.
Cada éxito se verificó contra el conteo de bases (`geom.hvec_subsets`) para $a=1,\dots,5$. Cero fallas.

| Puntos | Pares | $p$ en recta máxima: con camino $xy$ | $p$ fuera: con camino $xz$ o $yz$ | Sin familia |
|---:|---:|---:|---:|---:|
| 5 | 20 | 17 de 17 | 3 de 3 | 0 |
| 6 | 54 | 45 de 45 | 9 de 9 | 0 |
| 7 | 161 | 132 de 132 | 29 de 29 | 0 |
| 8 | 544 | 404 de 407 | 133 de 137 | 7 |

Ejes solos en 7 puntos: $z$ 65, $y$ 75, $x$ 30. Ápice recto: 122. El camino $xy$ domina cuando $p$ está en una recta máxima.

### 5.2 Regla combinada (`regla.py`, `registros/regla_8.log`, `registros/regla_9.log`)

- Regla A. Si $p$ está en una recta máxima: D′ fijo y búsqueda de muescas que cumplan cadena y (N1) (`muescas.buscar`).
- Regla B. Si no: pila real fina con recta final $L\ni p$ ($L$ de mayor a menor tamaño), ventanas finas y cadena de muescas del bloque de $p$. Búsqueda en profundidad.
- Regla C (de reserva): pila real y cualquier elección de muescas. No hizo falta.

| Puntos | Pares | Regla A | Regla B | Sin regla | Verificados ($a=1..5$, bases) |
|---:|---:|---:|---:|---:|---:|
| 7 | 161 | 132 | 29 | 0 | 161 |
| 8 | 544 | 404 | 140 | 0 | 544 |
| 9 | 3.447 | 2.469 | 978 | 0 | 3.447 |

Por posición de $p$ (9 puntos): fuera de rectas máximas, 915, todos por B.
En una recta máxima, 1.319: A 1.316, B 3. En dos, 623: A 563, B 60. En tres o más, 590, todos por A.
La regla B es una búsqueda por caso. No es una hipótesis cerrada.
En 5 y 6 puntos la regla también cubre los 74 pares (A 62, B 12), verificados. Total de 5 a 9 puntos: 4.226 de 4.226.

¿Aportan las cadenas algo sobre las paredes clásicas? `tipo.py` clasifica la primera solución hallada.

| Puntos | A, cadena genuina | A, pared $x=0$ | B, cadena genuina | B, pared $x=0$ | B, pared $y=0$ |
|---:|---:|---:|---:|---:|---:|
| 7 | 102 | 30 | 21 | 4 | 4 |
| 8 | 363 | 41 | 108 | 18 | 14 |

Aviso: es la primera solución de la búsqueda. Un par con cadena genuina puede tener también una pared. No lo medí.

### 5.3 Espacios grandes (`exp2.py`, `registros/exp2_grandes.log`)

Verificación: $T^{(a-1)}$ contra la fórmula de rectas de `general`, sección 1 ($a=1,\dots,5$), por alturas (`muescas.hilb_rapido`).

| Espacio | Resultado |
|---|---|
| PG(2,2) | regla A, verificado |
| PG(2,3), PG(2,4) | regla A falla; regla B halla pila, verificado |
| PG(2,5) | regla A falla (búsqueda completa: no hay elección); regla B no halla pila con 3.000 nodos |
| AG(2,3) con 0 a 4 puntos del infinito | todos los perfiles cubiertos (A o B), verificados |
| AG(2,4) con 0, 1, 2, 4 puntos del infinito | cubiertos por B, verificados |
| AG(2,4) con 5 puntos del infinito (es PG(2,4) con otra numeración) | A falla; B no halla pila con 3.000 nodos |
| AG(2,5) con 1, 2, 5 puntos del infinito | cubiertos por B, verificados |
| AG(2,5) y AG(2,5) con 6 puntos del infinito (= PG(2,5)) | A falla; B no halla pila con 3.000 nodos |

Corrección posterior (sección 6.1): la búsqueda rápida de paredes cubre PG(2,q) y AG(2,q) para $q=3,4,5$.
Lectura. En los planos completos la regla A falla siempre desde $q=3$.
La regla B depende del orden de búsqueda: halló PG(2,4) con una numeración y no con otra.
Los planos son el punto débil. Un "no halla" de B es un tope de búsqueda, no una refutación.
STS(13) y STS(19) cíclicos: regla A, verificados. Espacios al azar de 12 puntos (3): todos los perfiles cubiertos (A o B), verificados (`registros/exp2_grandes_52_66.log`).
Las corridas de AG(2,7), redes y grillas murieron a las 05:52 UTC por una señal externa (código 144) junto con todos mis procesos. No las repetí por tiempo.

## 6. Casos de prueba del coordinador (PG(2,8))

Fuente: `pared/registros/caza_union_52_resisten.json`. Programa: `resisten.py`. Registro: `registros/resisten.log`.

- 43 puntos, rayos $8,8,8,3,3,3,3,3,3$. Regla A falla (no hay elección de muescas en D′).
  Regla B halla una pila real fina con recta final una de las rectas enteras por $p$.
  El bloque de $p$ va primero en los 34 pisos. Es una pared $x=0$ con torre.
  (C1) y la sección se verificaron en forma exacta. El ideal coincide con $h(S(a)^*)$ para $a=1,\dots,5$.
  Estado: **evidencia**. La pila sale de una búsqueda, no de una hipótesis cerrada.
  Dato útil para `rayos`: el par admite una pared con torre fina (bloque de $p$ primero en todo piso).
  Lo que falta es un criterio cerrado que la construya.
- Familia de seis rectas en PG(2,q) (`seis.py`, construida desde el marco $p=(1{:}0{:}0)$, $A=(0{:}0{:}1)$, $B=(0{:}1{:}0)$, $C=(1{:}1{:}1)$).
  $q=4,5,7$ (19, 25, 37 puntos): hay pared $x=0$ con torre (regla B o `pared_rapida.py`). Verificado para $a=1,\dots,5$. El caso $q=8$ es el par de 43 puntos.
  Las pilas halladas no siguen un patrón visible. No obtuve una construcción para todo $q$.
- 48 puntos, rayos $8,8,8,8,3,3,3,3,3$. Regla A falla.
  `pared_rapida.py` halla una pared $x=0$ con torre cuya recta final es una recta de 4 puntos por $p$ (un rayo de 3), no una recta máxima.
  La búsqueda tardó 1.228 s: las cuatro rectas máximas por $p$ fallaron antes como recta final. El ideal coincide con $h$ para $a=1,\dots,5$.
  Estado: **evidencia**. Lectura: elegir la recta final por $p$ fuera de las máximas es lo que destraba este par.

### 6.1 Búsqueda rápida de paredes (`pared_rapida.py`, `registros/pared_rapida.log`)

Si el bloque de $p$ va siempre primero (o siempre último), las muescas caen en un eje y la cadena vale sola.
Entonces completar la pila depende sólo de (puntos que quedan, cortes del piso anterior). Memoricé los estados fallidos.
Los órdenes de bloques se arman de a uno y se podan por ventana.
Resultados: seis rectas $q=4,5$, pared $x=0$, en menos de un segundo. Par de 43 puntos: pared $x=0$ en 24 s.
Par de 48 puntos: pared $x=0$ con recta final de 4 puntos, 1.228 s. Planos PG(2,q) y AG(2,q), $q\le5$: pared $x=0$, menos de un segundo.
Seis rectas $q=7$ (37 puntos): pared $x=0$, 275 s. Todos verificados para $a=1,\dots,5$.
Seis rectas $q=8$ desde mi generador: pared $x=0$, 314 s (coincide con el par de 43). $q=9$ y planos de orden 7 no terminaron; los corté a las 06:36 UTC.
Muestra de 8 perfiles de `pared/registros/caza_union_52_fuera.json` con la regla B lenta: no terminó (`registros/muestra_fuera_52.log`). No la repetí con la búsqueda rápida.

**Respuesta al coordinador.** La regla cubre los dos pares de PG(2,8), pero por búsqueda, no con hipótesis cerradas.
Los dos certificados son paredes $x=0$ con torre (caso axial del Teorema R). El de 48 puntos usa una recta final no máxima.
El Teorema R de esta carpeta cubre ambos con esas pilas. No verifiqué si el Teorema 1 de `rayos` admite una recta final no máxima.
Falta un criterio cerrado que construya esas paredes.

## 7. Qué queda abierto

**Conjetura R (abierto).** Para toda $(S,p)$ existe una recta $L\ni p$ y una pila real fina anidada con recta final $L$ cuyas muescas del bloque de $p$ forman una cadena.
Por el Teorema R implica el Teorema H. Evidencia: `conjR.py` la halla en los 20, 54, 161, 544 y 3.447 pares de 5 a 9 puntos, sin usar D′.
Cada pila hallada pasó el control exacto de (C1) y sección y el conteo de bases para $a=1,\dots,5$ (`registros/conjR_9v.log`).
Planos: la búsqueda rápida de paredes (sección 6.1) halla la pila en PG(2,q) y AG(2,q) para $q=3,4,5$ (`registros/planos_pared.log`).
La regla B lenta no la hallaba con topes chicos. El tope era el problema, no el plano.

1. **El hueco exacto.** Para toda $(S,p)$, ¿existe una pila fina (real o virtual) con recta final por $p$ y una elección de muescas en cadena que cumpla (N1)?
   Con pilas reales, (N1) es automática (Lema 5). Falta la existencia de una pila real anidada fina con recta final $L\ni p$ y cadena.
   La existencia de pilas reales anidadas ya es abierta (Conjetura A). Con D′ hay existencia (Teorema A), pero (N1) no es automática.
2. Una variante de D′ donde el bloque de $p$ exista. D′ no ve la geometría: sólo los tamaños de recta. No sabe dónde está $p$.
3. Las particiones con sector 3 no vacío. No hallé una forma cerrada de su sección para pilas.

## 8. Archivos

| Archivo | Qué hace |
|---|---|
| `base.py` | Pila D′, particiones por funciones crecientes, (C1), sección, verificación por conteo de bases. |
| `exp1.py` | Familias sobre D′ en el catálogo. |
| `muescas.py` | Regla de muescas, Hilbert por alturas, fórmula de rectas. |
| `exp2.py` | Regla A en el catálogo (contra control exacto) y en espacios grandes. |
| `exp3.py` | Firmas monótonas sobre D′ en los pares sin familia. |
| `exp4.py`, `exp5.py` | Fallas de la regla A; última parte de las filas de D′. |
| `variante.py` | D′ con orden inicial libre. No resolvió las fallas. |
| `reales.py` | Pilas reales finas por fuerza bruta. |
| `regla.py` | Reglas A, B, C combinadas. |
| `resisten.py` | Pares de PG(2,8) del coordinador. |
| `ver.py`, `ver2.py` | Muestran muescas usadas. |
| `pared_rapida.py`, `planos_pared.py` | Búsqueda de paredes con torre con memoria; planos. |
| `conjR.py` | Conjetura R en el catálogo, con verificación (argumento `v`). |
| `seis.py` | Familia de seis rectas en PG(2,q). |
| `tipo.py` | Clasifica soluciones: pared o cadena genuina. |
| `grandes_b.py` | Regla B con orden de torre (cortada, sin resultados). |

Reproducir: `python3 regla.py 9 0 100` (y tramos), `python3 conjR.py 9 v`, `python3 pared_rapida.py ../pared/registros/caza_union_52_resisten.json`.
