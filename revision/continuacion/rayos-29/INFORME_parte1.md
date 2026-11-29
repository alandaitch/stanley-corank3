# Revisión de la Parte I de `RESULTADO_congelado.md` (rayos, 29 de noviembre)

Revisor: IA independiente, sin delegar. Fecha: 29 de noviembre de 2026.
Objeto: copia congelada, secciones 1 a 8. No usé el código del autor para ningún veredicto.
Estado: final.

## Tabla de veredictos

| Enunciado | Veredicto | Control propio |
|---|---|---|
| Lema 0 (balance (N)) y forma (C) | probado | 3.600 pilas al azar: identidad de numeradores coeficiente a coeficiente |
| Teorema 1 (tablero ⇒ pila fina para todo $a\ge1$) | probado | 44.621 pilas de tablero, $a=1..W+2$, ideal verificado directo |
| Teorema 2 ($a\ge W$ ⇒ toda pila fina con masa final $a+g_L$ es tablero) | probado | enumeración exhaustiva $m\le7$, $a=W$: 44.621 pilas, todas tablero |
| Corolario 2.1 (no depende de $a$) | probado como está escrito; la lectura "sin tablero no hay pila fina para $a\ge W$" es incompleta (D2, D7) | contraejemplo a la lectura: pila fina con masa final virtual $a+1$ |
| Teorema 3 (versión de peso uno) | probado | enumeración $m\le7$: 5.417 pilas con últimas partes prescritas; equivalencia sin discrepancias |
| Sección 6: torre no creciente, tablero de filas, (C2) por Hall | probado | catálogo $m\le10$ |
| Lema 4 (cadenas ⇒ pared de un lado) | probado | todas las salidas de T en el catálogo, orden inicial al azar |
| Algoritmo T (definición) | bien definido | implementación propia desde el texto |
| Lema 5 (a)–(d) | probado | catálogo $m\le10$, todo $p$, todo rayo |
| Identidad (I) y Lema 6 (cargos) | probado | (I) controlada en cada ronda; cota de cargos controlada en 495 fallas reales de T |
| Lema 7 (alcanzan las filas, bajo (B)) | probado salvo detalles de redacción (D3) | ver arriba |
| Lema 8 (vida) | probado salvo detalles de redacción (D4) | instrumentado en catálogo $m\le10$ |
| Proposición 9 | probado | ninguna falla de T con (B): catálogo y 45.554 perfiles de estrés |
| Teorema 10 (criterio ralo) | probado | pilas finales verificadas contra $h$ |
| Lema 11 (cotas para $e$) | probado | catálogo $m\le10$ |
| Corolario 12 ($W\ge3H(H-1)$ ⇒ (B)) | probado | álgebra rehecha; el catálogo no alcanza la hipótesis |
| Comentario "desperdicio cero" de la cadena forzada (sección 6) | impreciso, no se usa (D5) | cuenta a mano |

## Detalle

No encontré ningún enunciado falso ni ningún paso que falle en las secciones 1 a 8.
Rehice a mano cada prueba. Abajo van los puntos que conviene precisar.

### D0. Lo que rehice a mano

- Lema 0. Rehice la serie de una escalera, la suma por pisos y la fórmula (Z) por inclusión-exclusión sobre rectas, clases y vacío.
  El coeficiente de $y^{n-\mu}$ coincide con el texto. El cierre de grado usa que ambos polinomios tienen grado $\le n-3$. Correcto.
  (C) sale de sumar (N) desde $\mu+1$: usa $c_{n-1}=0$, $a\le n-1$ y $n-k\le n-1$. Correcto.
- Teorema 1. Ventanas por lado y conteo (C) en los dos casos $\mu<a$ y $\mu\ge a$. Correcto.
- Teorema 2. Sin exteriores de masa $\ge a$ ($\ell\le t\le W\le a$). Exactamente una parte $\ge a$ por piso ($2a>n-s$).
  Los testigos no cruzan la parte grande. Las dos desigualdades usan $x_s\le W-s<a$ e $y_s\ge a$. Correcto.
- Teorema 3. Las últimas partes de tamaño $\ge2$ suman $k-(t-1)$ pisos. Quedan $t-1$ pisos con $j_s=0$. Correcto.
- Sección 6. $z_u$ estrictamente decreciente, $Z\subset[1,k-1]$, $|Z|=h$, $H_s-H_{s+1}=1-[s\in Z]$, $H_k=r$. Correcto.
- Lema 4. Un ladrillo pierde a lo sumo una unidad porque las etiquetas $<k$ de una cadena son distintas.
  (P2) en los tres casos: partir $(w-1,1)$, último afectado con pérdida, quitar una unidad. Correcto.
- Lema 5. (a) $k\ge(h+1)+(t-2)$ y $J\le t-2$. (b) $\sum_sH_s=\binom W2-\sum_i\binom{g_i}2$. (c) y (d) correctos.
- Identidad (I), Lema 6, Lema 7, Lema 8, Proposición 9, Teorema 10, Lema 11, Corolario 12: rehechos. Ver D3 y D4.

### D1. Teorema 2: la hipótesis $a\ge W$ no se puede bajar a $a=W-1$

No es una falla. Es una observación sobre el alcance.
Ejemplo: $N$ son 4 puntos en posición general, $W=3$, $a=2$, $n=5$, $L$ cualquier rayo ($g_L=1$, $k=2$).
La pila $\big((2,2),(1,1,1)\big)$ es fina, tiene masa final $a+g_L=3$ e ideal con función de Hilbert $h(N(2)^*)$.
Su primer piso tiene dos partes de tamaño $\ge a$. No es una torre con pared.
Las pilas $\big((1,1,2),(2,1)\big)$ y $\big((2,1,1),(1,2)\big)$ también valen y violan (P2).
En la enumeración con $a=W-1$ y $m\le7$ aparecen 23 pilas así. Con $a=W$ no aparece ninguna.

### D2. Corolario 2.1: alcance

El corolario es correcto tal como está escrito: habla de pilas finas con masa final $a+g_L$.
La lectura del resumen va más lejos. Dice "el problema no depende de $a$" y "no existe un $a_0$ que ayude".
Eso vale sólo para pilas finas (espesor uno) con $p$ en la recta final.
No dice nada de pilas con espesores, ni de otras masas finales.
Además, para $a<W$ existen pilas finas con masa final $a+g_L$ que no son tableros (D1).
El corolario no excluye que una de ellas exista para algún $a<W$ cuando no hay tablero. Así lo dice el ítem 2, que pide todo $a$.
Sugerencia: escribir "sin tablero, ninguna pila fina con masa final $a+g_L$ existe para $a\ge W$" y no más.
Hay además una familia de pilas finas que el corolario no ve: las de recta final virtual (D7).

### D7. Para $a\ge W$ hay pilas finas con masa final que no es la de ningún rayo

Esto no contradice ningún enunciado de la Parte I. Corrige la lectura "sin tablero no hay pila fina para $a\ge W$".

Ejemplo. $N$ tiene 5 puntos y las rectas largas $\{0,3,4\}$ y $\{1,2,4\}$. Sea $p=4$. Hay dos rayos, $g=(2,2)$, y $W=4$.
Las exteriores son las cuatro rectas de dos puntos $\{0,1\},\{0,2\},\{1,3\},\{2,3\}$.
Para todo $a\ge1$ la pila
$$\big((1,1,a+1),\ (1,a+1),\ (1,a)\big)$$
es fina y su ideal tiene función de Hilbert $h(N(a)^*)$. Lo verifiqué directo para $a=1,\dots,7$ (`p1_otras.py` y control a mano).
Su masa final es $a+1$. Ningún rayo tiene $g=1$. Para $a\ge W$ ninguna recta de $N(a)$ tiene masa $a+1$.

Forma general. Repetí la prueba del Teorema 2 sin fijar la masa final. Para $a\ge W$:

- una masa final $n-k\le a$ es imposible: las $W$ partes de tamaño $\ge a$ caerían en los $W-1$ pisos con masa $>a$;
- entonces $n-k=a+g$ con $1\le g\le\max_ig_i$, y (C) exige $\#\{i:g_i>x\}\ge[g>x]$;
- la pila es una torre con multiconjunto $\bigcup_{\text{todos los rayos}}\{0,\dots,g_i-1\}$ menos $\{0,\dots,g-1\}$, más una pared de dos lados con (P2) y (P3).

El Teorema 1 vale igual para esta torre virtual: el conteo (C) da $\#\{i:g_i>\mu-a\}-[g>\mu-a]$ para $\mu\ge a$ y cero para $\mu<a$.
Control: enumeración exhaustiva de todas las pilas finas con $a=W$, todo $k$ y $m\le6$ (hasta 2.000 por caso).
Todas tienen la forma generalizada. Para $m\le6$ aparecen 14 pilas con masa final virtual, entre 4.720 pilas.

Consecuencia. El problema independiente de $a$ es el de los tableros para $(N,p,g)$ con $1\le g\le g_{\max}$, no sólo $g=g_L$ con $L$ real.
La frase "sin tablero no hay pila fina con $p$ en la recta final para ningún $a\ge W$" es correcta sólo si "recta final" significa un rayo real.
Para las geometrías sin tablero real, una torre virtual es un candidato que el texto no considera.
No sé si existe un caso con tablero virtual y sin tablero real.

### D3. Lema 7: detalles de redacción

La prueba es la del Lema 2 de `C27`, con los huecos tratados como reservas creadas en el instante cero. Es correcta.
Pasos implícitos que conviene escribir:

- Antes de la ronda $A$, cada salida que carga la reserva $\ell$ tiene resto positivo y crea al menos una reserva de número mayor que $\ell$.
  Una salida del nivel 1 retira dos filas y puede cargar dos veces, pero crea dos reservas. De ahí la cota $z'-\ell$.
- La cota $\lfloor k/2\rfloor$ para los términos $u_0-u_1$ cuenta las rondas regulares desde el primer incremento. Cada una retira dos filas de a lo sumo $k$.
- "Ninguna fila libre mide $k$": las reservas de longitud $k$ no restan filas cortas. La cota $1+(k-1-h)-z$ sigue valiendo.

Control: en 495 fallas reales de T (perfiles sin (B), con $L$ no necesariamente mayor) valen área libre $=\binom{m+1}2+X$,
$z\le J-p$ y $D+X\le\lfloor k/2\rfloor+\sum_{\ell\le z}(J-\ell)+Jh$. La identidad (I) vale en cada ronda de todas las corridas.

### D4. Lema 8: detalles de redacción

- Si la ronda actual es la primera, la diferencia es $\beta_{i-1}>0$ y no hay nada que probar. El texto no lo separa.
- Si $v=\beta_i=1$, la desigualdad $c+(i+1)\binom c2<0$ es imposible. El enunciado queda vacío: el nivel $i$ termina en la primera ronda.
  El texto escribe "$c\le v-2$", que en ese caso es una contradicción, no una cota. La conclusión no cambia.
- La cota de filas libres $p+f_p$ usa $f_p<k$, que sale de $u_i<k$. Correcto pero implícito.

Control: el Lema 8 no pide (B). Lo instrumenté en cada ronda de T sin (B): catálogo completo $m\le10$ con $L$ mayor
y 26.079 perfiles abstractos que cumplen sólo 5(a), 5(c) y 5(d). Ninguna violación.

### D5. Sección 6: "la cadena forzada tiene desperdicio cero"

Es un comentario y no se usa en ninguna prueba.
Con la convención de (I) (nivel 1 doble), la cadena $(z_1,\dots,z_h)$ ocupa filas de longitudes $k,z_1,\dots,z_h$ y paga $2z_1+z_2+\dots+z_h$.
El desperdicio es $k-z_1=t-1$, no cero. La diferencia la absorbe el término $b$ de `C27`: los $t-1$ rayos cuentan como rectas secundarias.
Además, `C27` pide que $L_0$ sea una recta máxima de $N$. El rayo $L$ puede no serlo (una exterior puede tener hasta $t$ puntos).
Por eso la frase "el tablero de rayos es D′ para $N$ con $L_0=L$" es una analogía. Los Lemas 7 y 8 se prueban de nuevo, y está bien que así sea.

### D6. Observaciones menores

- Lema 0 y Teorema 2 usan $W\ge2$. Vale porque $N$ tiene rango 3.
- Teorema 10 con $H=2$: la pared de unidades cumple (P2) porque las sumas parciales de $(1,\dots,1)$ son todos los enteros de $1$ a $H_s$.
- La nota sobre el plano proyectivo es correcta: con $g_i=q$, $t=q+1$, $k=q^2$, $J=q-1$, (B) pide $\lfloor q^2/2\rfloor+\binom{q-1}2+q(q-1)\approx2q^2$ y $e=q^2$.

## Programas

Todos en `revision/continuacion/rayos-29/`. No importan código del autor.
Usan sólo el catálogo de datos `catalog3_10.pkl` (sus cantidades 1, 2, 4, 9, 23, 68, 383, 5249 coinciden con OEIS A001200 menos el colineal).
$h(N(a)^*)$ se calcula siempre por el vector $f$ de $M=N(a)^*$: complementos de generadores de $N(a)$, contados por fuerza bruta.

| Programa | Qué controla | Resultado |
|---|---|---|
| `p1_lib.py` | geometría, $h$ por vector $f$, ideal de una pila: cierre, pureza, Hilbert | biblioteca |
| `p1_lema0.py` | Lema 0: numerador de $(1-y)^3(P_\Gamma-H)$ coeficiente a coeficiente; (N)⇔(C)⇔Hilbert | 3.600 pilas al azar, 0 fallas |
| `p1_teo12.py` | Teoremas 1 y 2: enumeración exhaustiva con $a=W$ (y $a=W-1$) | $m\le7$: 44.621 pilas, todas tablero; T1 para $a=1..W+2$ sin fallas; con $a=W-1$, 23 no tableros (D1) |
| `p1_teo3.py` | Teorema 3, ambas direcciones | $m\le7$: 5.417 pilas, 0 fallas, 0 discrepancias |
| `p1_algT.py` | algoritmo T, (C1), (C2), Lema 4, (P1)–(P3) | biblioteca |
| `p1_catT.py` | Teorema 10 en el catálogo, $L$ rayo mayor | $m\le10$: 56.724 casos, T termina siempre; 0 fallas de cadenas o pared; 7.095 ideales verificados contra $h$ |
| `p1_lemas.py` | Lemas 5, 8 y 11, Corolario 12, (H1), (H2) | $m\le10$, todo $p$ y todo rayo: 0 fallas |
| `p1_estres.py` | Proposición 9 con perfiles abstractos y subconjuntos de PG(2,5), PG(2,7) | 45.554 perfiles; ninguno con (B) y T fallido |
| `p1_desp.py` | identidad (I) en cada ronda; cota de cargos del Lema 7 en fallas reales | 495 fallas, cota válida en todas |
| `p1_vida.py` | Lema 8 sin (B), perfiles abstractos | 26.079 perfiles, 0 violaciones |
| `p1_pgfull.py` | Teorema 10 de punta a punta en subconjuntos de PG(2,3) y PG(2,5) con 10 a 13 puntos | 294 casos con (B); 1.176 ideales verificados contra $h$ ($a\in\{1,2,3,W\}$) |
| `p1_otras.py` | pilas finas con $a\ge W$ y todo $k$; forma generalizada (D7) | $m\le6$: todas con forma generalizada; masas finales virtuales presentes |

Registros: `p1_teo12_m7W.log`, `p1_teo3_m7.log`, `p1_lemas_m10.log`, `p1_catT_m10.log`, `p1_otras_m6.log`.
