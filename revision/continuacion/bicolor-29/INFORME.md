# Revisión adversarial: D′ bicolor `OE`, 29 de noviembre

Objeto: `avances-2026-11-29/bicolor/RESULTADO.md` (versión final, sin editar).
Revisor: un agente de IA, solo. Leí el código del autor. No lo ejecuté. No lo usé para ningún veredicto.
Todo control usa programas propios de esta carpeta. El vector $h$ sale de un conteo propio de conjuntos generadores.
Ese conteo coincide con la fuerza bruta en configuraciones chicas (`rv_sanidad.py`).

## Tabla de veredictos

| # | Enunciado | Veredicto |
|---|---|---|
| 1 | Contraejemplo a la Conjetura B literal (hiperóvalo de PG(2,8), $n=65$, $K=9$, $u_0=9$, $x=28$) | **Confirmado.** `OE` propio da las 11 cadenas del texto. $D_O=119>b_O=63$: viola (B3). La pila P‴ propia pasa el verificador contra $h$. |
| 1′ | Conjetura B tal como está escrita | **Falso** (contraejemplo de la fila 1). Pero en ese ejemplo existe otro sistema bicolor con (B3) (ILP propio): la falla es de `OE`. |
| 2 | Teorema P‴ ((B3) cambiada por (B3\*)) | **Probado.** Completé el detalle pendiente (paso 3 de P″ con la regla nueva). Control: 347 sistemas al azar con (B1), (B2), (B3\*), (B4) y sin (B3), 4 con $\Pi=b_O$; cero fallas. |
| 3 | Lema U0 (tablero perforado) | **Probado.** El detalle se cierra con un argumento de paridad (sección 3.1). Control: 1.700 instancias, cero discrepancias. |
| 3′ | Teorema U1 ($u_0=1$, bajo (U)) | **Probado.** Rehíce el Lema 2 de `INF` con agujeros. Los hechos citados de `DC` 14.x los reprobé (sección 3.3). |
| 3″ | Cobertura de U1 | **Correcta como medida, no universal.** (U) falla en AG(2,q) menos una recta para $q=7,11,13$. También falla en 10 de 1.500 instancias propias al azar con $n\le160$. `OE` terminó en todas. |
| 4a | Lema D1 | **Probado.** |
| 4b | Lema D2 (con la hipótesis de cobro de $x$) | **Probado.** |
| 4c | Proposición 3.2 (a), (b), (c) | **Probado.** (a) usa $L_0$ de masa máxima, supuesto global del texto. |
| 5a | (F4) es falsa | **Confirmado.** Hiperóvalo: 11 cadenas con $u_0=9$. Perfiles de arcos: 321 de 2.410, mismas cifras que el autor. |
| 5b | (F6) por ronda es falsa | **Confirmado**, con las dos lecturas de $Y$. Falla ya en la primera ronda par en muchas corridas que terminan bien. |

No hallé errores matemáticos. Hay dos observaciones de redacción (sección 2.3). La cobertura de U1 no es universal, y el texto no dice lo contrario.

## 1. El contraejemplo a la Conjetura B

Programa: `rv_hiperovalo.py`. Construcción propia, sin el código del autor.
- GF(8) con $t^3+t+1$. $O$ = cónica $\{(1,t,t^2)\}\cup\{(0,0,1)\}$ más el núcleo $(0,1,0)$. Controlé que toda recta corta a $O$ en 0 o 2 puntos.
- Puntos de $N$: las 28 rectas exteriores a $O$ (peso 2) y las 9 rectas por un punto $P\in O$ (peso 1).
- Rectas de $N$: para cada punto $Q$ del plano, las rectas elegidas que pasan por $Q$. Controlé que cada par de puntos de $N$ está en una sola recta.
- Resultado: $n=65$, $K=9$, $x=28$. Hay 64 rectas, todas de masa 9: $L_0$ y 63 impares con $m_L=4$. Ninguna par.
- $b_O=63$, $b_E=0$, $R^O=(189,126,63)$. Vale (A).

`OE` propio, escrito desde `INF` sección 2 y `MA` 11.1, da exactamente
$(28,28,28),(27,26,25),(24,23,10),(21,20),(19,18),(16,11),(15),(13),(12),(8),(6)$.
- (B1), (B2), (B4): valen.
- (B3): $D_O=119>63=b_O$. Falla. También hay $11>u_0=9$ cadenas impares: (F4) falla.
- (B3\*): $\Pi=9\le63$. Vale. $n_E=0$.
- Arena por piso: $A=(12,10,8,6,4,2,3,1,2,0,0,0,1,2,0,1,2,0,0,1,1,2,0,0,1,1,1,2)$.

Pila: armé la PVE con la regla del Teorema P‴ (`rv_lib.build_pve`). Los unos van al azar entre pisos y bolsillos.
Cinco semillas. Las cinco pasan el verificador propio: ideal de orden, pureza en grado $n-3=62$ y función de Hilbert igual a $h(N^*)$.
$h$ sale del conteo de conjuntos generadores sobre las rectas reales. $\sum h=38.304$.

Conclusión: la Conjetura B de `MA` 11.3 es falsa como está escrita. (B3) es suficiente y no necesaria.

**Hallazgo propio: la falla es de `OE`, no de (B3).** Programa: `rv_hiper_ilp.py`. Busqué con un ILP sistemas impares con (B1), (B2) y $n_O$ cadenas.
Para $n_O\in\{7,8,9\}$, (B3) vale sola: $\epsilon=[n_O\text{ par}]$ y $D_O=28n_O-189$.
- $n_O=9$: existe. Ejemplo: $(19,8,1),(28,26,7),(27,25,12),(21,17,9),(15,4,2),(22,19,13),(21,4,3),(20,13,11),(16,10,5)$. Cumple (B1)–(B4), $D_O=63=b_O$.
- $n_O=8$: existe, con $\epsilon=1$ y $D_O=35$.
- $n_O=7$: no existe (el ILP lo declara infactible).
La pila del sistema con $n_O=9$ pasa el verificador (tres semillas). Entonces este ejemplo también sale con el Teorema P″ original.
Lo que falla es la elección de cadenas de `OE`. El contraejemplo refuta la Conjetura B, no la estrategia "sistema bicolor con (B3)".

## 2. Teorema P‴

### 2.1. Lectura de la prueba

Releí cada paso contra `MA` 10.3.

- *Regla y desigualdades.* La regla quita 2 de un solo bolsillo. Entonces $D_t\in\{0,2\}$: 0 a la izquierda del bolsillo elegido y 2 a su derecha.
  Caso 1 (último bolsillo): $D_t=0$ para todo ítem. Caso 2: los ítems a la derecha del bolsillo elegido están a la derecha del ítem afectado más a la derecha. Tienen $\Delta_t=0$.
  Caso 3: no hay ítems afectados, $\Delta_t=0$ siempre. En los tres casos $0\le D_t\le2$ y $D_t+\Delta_t\le2$.
- *Detalle pendiente: el paso 3 de P″.* Lo repasé con la regla nueva. Usa sólo esas dos desigualdades:
  - inicio nuevo $a_t-D_t$: el corte viejo $a_t$ cae en $[a_t-D_t,a_t-D_t+2]$;
  - fin nuevo $b_t-D_t-\Delta_t$: el corte viejo $b_t$ cae en la ventana;
  - el ítem nuevo contiene $(a_t,b_t-2]$: lema de zonas para el ladrillo viejo;
  - el bolsillo nuevo tras el ítem $t$ queda en $[b_t-2,a_{t+1}]$; si mueren ítems intermedios, esos bloques viejos miden 2 o 3.
  El primer bolsillo queda en $[0,a_1]$. Un piso sin ítems es un solo bolsillo de masa $\ge K\ge3$. Nada cambia. El detalle se cierra.
- *Existencia del bolsillo.* Correcta. Redacción: donde dice "si no hay restos" debe decir "si no hay ítems afectados".
  Sin ítems afectados no nacen restos, así que los bolsillos suman $A_{s+1}+2\ge2$.
  El caso 2 nunca elige el último bolsillo: si el ítem afectado más a la derecha es el último ítem, el último bolsillo recibió 2 y aplica el caso 1.
- *Invariante (bolsillos interiores pares).* Correcto. Los restos vienen de cadenas pares y quedan a la izquierda de toda cadena impar.
  Un ladrillo impar de tamaño 3 muere en la transición $s\to s+1$ sólo si $\ell_1=s$. Los impares a su derecha tienen $\ell_1\le s$: ya murieron o mueren a la vez.
- *Paso 4.* $\pi_s=[A_s$ impar$]$ porque los bolsillos suman $A_s-2\rho_s$. $\sum_s\rho_s=n_E$. Con $n_E\le b_E$ vale $\sum_s(A_s-2\rho_s)\ge b_O$.
  Las paridades cierran: $o_s\equiv A_s$ y $\sum_sA_s=2b_E+b_O$. Existe una elección con $\sum o_s=b_O$ si y sólo si $\Pi\le b_O$.
- *Paso 5.* No depende del orden. Sin cambios.

### 2.2. Control

Programa: `rv_P3.py` con `rv_geo.py`. Subconjuntos al azar de PG(2,q), $q\in\{3,5,7\}$. Unidades en una recta $L_0$, dobles fuera. Se exige (A).
Cadenas al azar por color con (B1). Se filtran (B2), (B4), $n_E\le b_E$ y (B3\*). Se exige que (B3) falle.
La PVE sale de la regla literal de P‴. El orden de las cadenas pares, el bolsillo interior del caso 3 y el reparto de unos son al azar.

| Corrida | Sistemas sin (B3) | De ellos con $D_O>b_O$ | Fallas |
|---|---|---|---|
| semilla 1 | 30 | — | 0 |
| semilla 2 | 150 | 150 | 0 |
| semilla 3 | 150 | 150 | 0 |
| semilla 7, $u_0\le2$, sólo $b_O-\Pi\le2$ | 17 (4 con $\Pi=b_O$) | 17 | 0 |

Controles negativos:
- 12.987 sistemas con (B3\*) violada y las demás condiciones: la construcción se traba siempre en el reparto de unos, como predice el paso 4.

Perfiles de arcos sin (B3) (`rv_arcos_pila.py 170`): 7 perfiles con $n\le170$, $q\in\{4,8,16\}$. Las 7 pilas P‴ pasan el verificador.
Aquí $h$ sale de la lista completa de rectas del perfil (plano proyectivo: toda recta de $N$ es $L_0$ o una secante del arco).
El margen mínimo $b_O-\Pi$ es 54: estos perfiles no ponen a prueba el borde $\Pi=b_O$.
- Pisos permutados al azar en pilas correctas: el verificador rechaza 188 de 281 (las demás permutaciones siguen siendo válidas).

### 2.3. Veredicto

**Probado.** El único detalle declarado (paso 3) se completa sin cambios. Queda una corrección de redacción ("restos" por "ítems afectados").

## 3. Teorema U1, Lema U0 y cobertura

### 3.1. Lema U0: prueba completa por paridad

Ordeno las filas unitarias en forma creciente: $a_0\le a_1\le\dots\le a_{2M-1}$. Las filas finas del proceso par son $a_0,a_2,a_4,\dots$
(la menor de cada par, leído desde arriba). Afirmo que cada operación del proceso par sobre filas unitarias equivale a la de D′ fino.
- Retiro regular: quita las $2q+2$ filas de arriba. Las demás conservan la paridad de su posición. Se van las filas finas $0,\dots,q$.
- Salida de valor $v$, niveles $\ge2$: quita las dos filas unitarias menores $\ge v$, en posiciones $k,k+1$.
  - Si $k$ es par, se va la fina $a_k$. Las posiciones mayores bajan 2 y conservan su paridad.
  - Si $k$ es impar, se va la fina $a_{k+1}$. Las finas siguientes pasan a ser $a_{k+3},a_{k+5},\dots$
  - En los dos casos se va la menor fila fina $\ge v$, porque $a_{k-1}<v$.
- Salida del nivel uno: cuatro filas unitarias son dos salidas seguidas. Se van las dos filas finas menores suficientes.
- Ofertas: $f_i$ es la fila fina $i$ desde arriba en las dos lecturas. La falta de filas coincide: $2p+2$ unitarias equivalen a $p+1$ finas, porque la cantidad es par.

Falta el estado inicial. Después de la ronda impar quedan $2a_0+2x-2J_O-2$ filas unitarias: es par.
En orden creciente, debajo de $\lambda+1$ hay una cantidad par (pares completos o agujeros). Así $\lambda+1$ cae en posición par.
Desde allí cada longitud $\lambda+2,\dots,x-1$ aparece una vez en posición par. Las $2a_0+1$ filas de longitud $x$ empiezan en posición impar: dan $a_0$ finas.
Si $\lambda=x-1$, quedan $2a_0$ filas de longitud $x$ y la cuenta es igual. La lectura fina es $\mathfrak B^*$.
Entonces el proceso par de `OE` es D′ fino sobre $\mathfrak B^*$, ronda por ronda. **Probado.**
Observación: el argumento vale para cualquier tablero unitario de tamaño par. No usa la forma de los corrimientos.

Control (`rv_U1.py`): las cadenas pares de `OE` propio coinciden con D′ fino propio sobre $\mathfrak B^*$ en 1.700 instancias con $u_0=1$ y en AG(2,q) menos una recta, $q=5,7,11,13$.

### 3.2. El Lema 2 de `INF` con agujeros

Repasé cada término.
- Identidad (3) con $b=b_E$: la verifiqué a mano. La ronda impar desperdicia 1 fila unitaria. El área unitaria es el doble del área fina más $x-\lambda-1$ (pares corridos).
  Queda demanda fina $+\,b_E=$ área fina de $\mathfrak B^*$.
- Incrementos: cada ronda contada del nivel uno paga $u_1\ge2d-1$ (Lema 3 con $i=1$). La suma es $\ge c^2$ y $\le R^E_1-\nu_1\le R^E_1-1$.
  Además $c\le\lfloor x/2\rfloor$. Correcto.
- Ninguna fila libre mide $x$: usa $x\ge J_O+J_E+1$. Correcto: la recta impar mayor tiene $J_O+1$ puntos de $X$, la par mayor al menos $J_E+1$, y comparten a lo sumo uno.
- Cargo de un agujero $\le J_E$: antes de $T$ no hay cargos regulares (un cargo regular exige $f_{p'}$ menor que el agujero). Las salidas antes de $T$ son $\le J_E-p'$ porque el nivel uno sigue activo. Después, a lo sumo $p'$ filas mayores. Correcto.
- Reservas pares: $\sum_{\ell=1}^{J_E-p}(J_E-\ell)=\binom{J_E}2-\binom p2$. Correcto.
- Cierre: demanda $\ge\binom{p+1}2+p$ por el descenso; área libre $\le\binom{p+1}2+X$. Da $b_E\le\min(\dots)+J_OJ_E+\binom{J_E}2-\binom p2-p$. Contradice (U) para $p\ge1$.

### 3.3. Dependencias de `DC` 14.x, reprobadas

La revisión de `dos-capas-29` no cubre la adenda 14. Reprobé lo que U1 usa:
- $a_0\ge J_E+2$: una recta par tiene masa $2J_E+4\le K=2a_0+1$.
- Una sola cadena impar con $\ell_c=R^O_c$: $R^O_1=x-b_O<x$ y la primera ronda ofrece $x$ (Lema S1). Todos los niveles salen. Las etiquetas decrecen estrictamente.
- $\epsilon=0$: $A_1\equiv u_0+a_O(1)=2$. Si $R^O_1=0$, no hay cadena impar y $\epsilon x=x=b_O$. (B3) vale igual.
- $b_E\ge a_0x/(a_0-1)>x$: una recta par por un doble de $L_0$ tiene a lo sumo $a_0-1$ puntos de $X$, por paridad de la masa.
- (B4): ladrillo par $\le2J_E+2\le2a_0-2<K$; ladrillo impar $\le2J_O+1\le K-2$; cada piso suma $\ge K$.
- $n_E\le\max(\lfloor x/2\rfloor,1)$: cada ronda que crea una cadena par con $\ell_1<x$ quita al menos dos filas finas de un total $\le x$.

**Veredicto U1: probado.** Los detalles declarados (U0 y el repaso del Lema 2) quedan cerrados.

### 3.4. Cobertura

| Instancia | (U) pide | $b_E$ | (U) | `OE` | Sistema (B1)–(B4) | Pila verificada |
|---|---|---|---|---|---|---|
| AG(2,5) menos una recta | 23 | 25 | vale | termina | sí | sí |
| AG(2,7) menos una recta | 55 | 49 | falla | termina | sí | sí |
| AG(2,11) menos una recta | 158 | 121 | falla | termina | sí | no armada |
| AG(2,13) menos una recta | 230 | 169 | falla | termina | sí | no armada |

Los números de AG(2,7) coinciden con el texto: $x=42$, $J_O=6$, $J_E=5$, $b_E=49$, pide $15+10+30=55$.
Al azar (`rv_U1.py`, $u_0=1$, $L_0$ máxima): con $n\le80$, (U) vale en 200 de 200. Con $n\le160$, falla en 10 de 1.500.
En las 1.700, `OE` termina, hay una sola cadena impar, U0 vale y el sistema cumple (B1)–(B4). Armé y verifiqué 407 pilas: cero fallas.
Lectura: la cifra "92 de 92 al azar" del autor es correcta para su muestra. (U) no cubre todo $u_0=1$. El texto ya marca abierta la terminación fuera de U1.

## 4. Lemas D1, D2 y Proposición 3.2

**Lema D1. Probado.** Rehíce la cuenta.
- Filas libres en una ronda contada: hasta la posición $2p$ hay $2p+1$; debajo, a lo sumo una de longitud $f_p$ y dos de cada longitud menor. Total $\le2(i+u_i)$.
- Con $d$ rondas contadas restantes, $(2i+1)d\le2(i+u_i)$ da $2u_i\ge2i(d-1)+d$, o sea $u_i\ge i(d-1)+1$.
- La primera ronda paga $x$ al nivel $i$ (Lema S1, y el nivel $i$ fue regular en toda ronda previa). Con $\nu_i>0$: $c+i\binom c2<R^O_i-x\le\binom B2-iB$.
- Si $c\ge B$: $(i+1)B+(i-1)\binom B2<0$. Absurdo. Si $B=0$, la desigualdad $0<0$ ya es absurda.

**Lema D2. Probado.** Base de dos filas: total $\le2(i+u_i)+1$; cada ronda contada quita $\ge2i+2$. Da $u_i\ge(i+1)(d-1)+1$.
La hipótesis de cobro de $x$ reemplaza al Lema S1. El cierre es $(i+1)B+i\binom B2<0$. Correcto.
La frase "la hipótesis vale si el proceso par empieza con $2J_E+2$ filas de longitud $x$" es correcta: todas las ofertas de la primera ronda par valen $x$.

**Proposición 3.2. Probado.**
- (a) $\Pi\le x\le b_O$. Si $2u_0\ge K-1$: cada unidad está en $\ge2x/(K-1)$ rectas impares con puntos de $X$. Usa $L_0$ de masa máxima.
- (c) $A_s\equiv u_0+a_O(s)$, porque $n\equiv K\equiv u_0$. Con $a_O(s)\le u_0$: $[a_O(s)\not\equiv u_0]\le u_0-a_O(s)$. Sumando, $\Pi\le u_0x-R^O_1=b_O$.
- (b) $u_0=0$: $\Pi=0$. $u_0=1$: una sola cadena impar (sección 3.3) y se aplica (c).

Control (`rv_rondas.py`, 1.500 corridas al azar con $L_0$ máxima, $n\le140$): D1 sin violaciones; descenso par sin violaciones; (B3\*) en todas.

## 5. Las afirmaciones "falso"

**(F4). Confirmado falso.** Hiperóvalo: 11 cadenas impares con $u_0=9$.
Perfiles de arcos (`rv_arcos.py`, perfil numérico, $q\in\{4,8,16,32\}$): 2.410 perfiles, `OE` termina en todos, (F4) y (B3) fallan en 321, (B3\*) nunca falla, $n_E\le b_E$ siempre.
Las cifras coinciden con las del autor.

**(F6). Confirmado falso como invariante por ronda.** `rv_rondas.py`, 1.500 corridas al azar donde `OE` termina:
- $Y$ por área ($F$ menos el área mínima): (F6) falla en 221. En 120 falla ya en la primera ronda par.
- $Y$ por pares (reserva, fila libre mayor): falla en 236.
Observación: con $Y$ por área, (F6) equivale a "demanda $<$ área mínima de $m$ filas $+\,p$". Al empezar el proceso par la demanda es grande y casi todas las filas son largas.
Por eso (F6) por ronda nunca fue plausible. El enunciado útil es el que el autor propone: una cota de $W+Y$ sólo en el primer estado sin filas.

## 6. Programas

Todos en `revision/continuacion/bicolor-29/`. Un hilo, menos de 3 minutos cada uno.

| Programa | Qué hace |
|---|---|
| `rv_lib.py` | $h$ por conteo de generadores; `OE` desde la especificación; chequeo de (B1)–(B4) y (B3\*); PVE con la regla de P‴; verificador del ideal |
| `rv_sanidad.py` | $h$ contra fuerza bruta (Fano con pesos 1 y 2) |
| `rv_hiperovalo.py` | contraejemplo: espacio real, `OE`, condiciones, pilas verificadas |
| `rv_hiper_ilp.py` | ILP: sistemas con (B3) para el hiperóvalo, y su pila |
| `rv_geo.py` | perfiles al azar en PG(2,q) con unidades en $L_0$ |
| `rv_P3.py`, `rv_P3_tight.log` | control del Teorema P‴ con sistemas sin (B3). Uso: `rv_P3.py semilla N extra [brecha]`; corridas `1 30`, `2 150 15`, `3 150 30`, `7 60 20 2` |
| `rv_U1.py` | Lema U0, Teorema U1, (U) y AG(2,q) menos una recta |
| `rv_rondas.py` | D1, D2, (F6) por ronda, (B3\*) en corridas de `OE` |
| `rv_arcos.py` | perfiles de arcos maximales: (F4), (B3), (B3\*) |
| `rv_arcos_pila.py`, `rv_arcos_pila.log` | pilas P‴ de perfiles de arcos sin (B3) |
