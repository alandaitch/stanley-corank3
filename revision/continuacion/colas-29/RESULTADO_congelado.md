# Colas de D′: dos conjeturas falsas, la cota correcta y una versión incondicional

Fecha: 29 de noviembre de 2026. Carpeta: `avances-2026-11-29/colas/`.
`INF` abrevia `continuacion-2026-11-27/informe.md`.
`DG` abrevia `avances-2026-11-28/dprima-grueso/RESULTADO.md`.
`REV` abrevia `revision/continuacion/dprima-grueso-2/INFORME.md`.

## 0. Resumen

| Enunciado | Estado |
|---|---|
| Conjetura 10.2 de DG (colas) | **Falso.** Confirmé la red de 49 puntos de REV. Doy dos contraejemplos más: 32 y 83 puntos. |
| Conjetura 10.2 con $b^2_{\mathrm{ext}}$ en lugar de $b_{\mathrm{ext}}$ | **Falso.** Plano de orden 5 más un punto: 32 puntos. |
| Conjetura 10.9 de DG (pérdida $\le x-1$) | **Falso.** Espacio explícito de 24 puntos: pérdida 14, $x-1=13$. El exceso no está acotado. |
| Conjetura 10.9 con cualquier orden de ladrillos | **Falso.** Espacio explícito de 76 puntos: pérdida 43 con todo orden, $x-1=42$. |
| Criterio de colas del Teorema 9.1 con $u_0=1$ | **Falso** en una $N$ real de masa 243. |
| Proposición 1: identidad exacta de la pérdida | **Probado.** |
| Teorema A: $r_j\ge\varphi_j$, $A(u_0)\ge\Lambda(u_0)$, pérdida $\le W$ | **Probado.** |
| Proposición 3: $W\le\lfloor x/2\rfloor+\binom{J+1}2$ | **Probado.** |
| Corolario 4: $\Lambda(u_0)\le A(u_0)\le\Lambda(u_0)+W$ y cota en escalera | **Probado.** |
| Corolario 5: la Conjetura 10.9 vale si $\binom{J+1}2\le\lceil x/2\rceil-1$ | **Probado.** |
| Teorema 10.5′: el Teorema 10.5 sin hipótesis sobre D′ | **Probado.** |
| Teorema C: los Teoremas 10.7 y 10.8 sin hipótesis sobre D′, para $u_0\ge2$ | **Probado.** Control: 16.186 ideales correctos de 16.186. |
| Corolario C1: G0 si $a_0\ge J+1$ y $u_0\ge4$; o $a_0\ge2J+3$ y $u_0=3$; o $a_0\ge3J+4$ y $u_0=2$ | **Probado.** |
| Teorema 10.8 de DG sin la hipótesis de etiquetas, con $x-1$ rectas pares | **Falso** con las reglas de orden de DG: en una $N$ de masa 100 no existen los $c_j$. Con otro orden esa $N$ se salva. |
| Criterio del Teorema 10.7 sólo con (H1) y (H3), con cualquier orden de ladrillos | **Falso.** $N$ explícita de masa 216: faltan 2 con todo orden. |
| Teorema 10.8 sin etiquetas, con $x-1$ rectas pares y cualquier orden | **Evidencia** de que es falso: perfil de masa 262, sin construir. **Abierto.** |
| $W\le\lfloor x/2\rfloor+\binom J2$ en espacios reales | **Evidencia.** Falso con datos sólo numéricos. |
| G0 con $u_0=1$ cuando $E$ supera la fila libre más larga | **Abierto.** El criterio de colas falla. |

Lectura. Las colas de D′ no cumplen las cotas conjeturadas.
La cota verdadera sale de las filas que D′ deja libres.
Esa cota cambia la hipótesis de etiquetas del Teorema 10.8 por una cuenta de rectas pares.
Además baja $u_0\ge6$ a $u_0\ge2$. Con sólo $x-1$ rectas pares y el orden de DG, el enunciado es falso.
El orden inicial de los ladrillos cambia la pérdida. Los teoremas de este informe no dependen de él.
Bajo las hipótesis del Teorema 9.1, G0 queda probada para todo $u_0\ge4$.

## 1. Marco

$S$ es un espacio lineal simple de rango tres. $L_0$ es una recta de tamaño máximo $K$.
$x$ cuenta los puntos fuera de $L_0$. $n=K+x$.
Una recta secundaria es una recta $L\ne L_0$. Ponemos $m_L=|L|-1$.
$J=\max_Lm_L-1$. Si toda recta secundaria tiene dos puntos, $J=0$.
$b$ cuenta las rectas secundarias. $b_{\mathrm{ext}}$ cuenta las que no cortan $L_0$. $b_{\mathrm{mid}}=b-b_{\mathrm{ext}}$.
En DG, $S$ es $S'$ (Teorema 9.1) o $S^\circ$ (Teorema 10.7).

**Tablero y D′** (INF, sección 2). Hay $K$ filas de largo $x$ y una fila de cada largo $1,\dots,x-1$.
D′ pone cada etiqueta en una fila de largo mayor o igual. La etiqueta de nivel uno usa dos filas.
Un *casillero* es un par (etiqueta, fila). Casilleros distintos usan filas distintas.
En una ronda regular, la oferta $u_1$ va a las filas $f_0,f_1$. La oferta $u_i$ va a la fila $f_i$, $2\le i\le q$.
En una salida, la etiqueta final va a la menor fila libre suficiente. Esa fila es una *reserva*.

**Dos variantes de D′.** La variante *literal* es la de INF.
La variante *recorte* es la del código del autor (`avances-2026-11-28/pesos-uno-y-dos/dprima.py`).
Antes de cada ronda baja $p$ mientras el nivel $p$ tiene necesidad cero.
Las dos difieren en 3 de 3.235 corridas (`cruce_autor.py`, `cruce_autor.log`).
INF prueba que la literal termina con cadenas válidas. Para la de recorte sólo hay cómputo.
Las pruebas de este informe usan una corrida terminada y no distinguen la variante. Los controles corrieron con ambas.
El Teorema C se enuncia con la variante literal.

**Estado final.** Una *fila libre final* es una fila sin casillero al terminar D′.
$\varphi_j$ cuenta las filas libres finales de largo $\ge j$. $F=\sum_j\varphi_j$ es el *área libre*.
El *desperdicio* de una fila con casillero es su largo menos su etiqueta. $W$ es el desperdicio total.
$\omega_j$ cuenta las filas con casillero de etiqueta $<j$ y largo $\ge j$. Así $W=\sum_j\omega_j$.
$\Lambda(u)$ es la suma de los largos de las $u$ filas libres finales más largas.
Vale $\Lambda(u)=\sum_{j=1}^x\min(\varphi_j,u)$.

**Pisos** (INF, sección 4; DG, sección 9.1). Usamos dos reglas de orden.
- (O1) En el piso 1 van primero los ladrillos y después las unidades.
- (O2) Un paso sin perdedores quita una unidad que no está en la cola final. Si no hay, quita una de la cola.

La regla 10.3 de DG (ladrillos por primera etiqueta decreciente) es optativa. Ningún resultado de este informe la usa.
$U_j$ cuenta las unidades del piso $j$. $r_j$ es la cola: las unidades finales del piso $j$.
$\mathrm{mid}_j=U_j-r_j$ cuenta las unidades del medio. $n_j$ cuenta los casilleros de etiqueta $j$.
$v_j=\min(r_j,r_{j-1})$ con $r_0=\infty$. $A(u_0)=\sum_j\min(v_j,u_0)$.
La *pérdida* es $\sum_j(U_j-v_j)$.

**Lema 0** (hechos conocidos). Para $1\le j\le x$:
1. $U_j=n-j-\sum_{i\ge j}n_i$. Así $U_{j+1}=U_j+n_j-1$. (Lema 10.4(1) de DG.)
2. $U_j=\varphi_j+\omega_j$.
3. $\sum_jU_j=b=F+W$.

*Prueba de 2.* Hay $n-j$ filas de largo $\ge j$. Cada casillero de etiqueta $\ge j$ ocupa una de ellas.
Por 1, $U_j$ cuenta las filas de largo $\ge j$ sin casillero de etiqueta $\ge j$.
Esas filas son libres o tienen etiqueta $<j$. $\square$
*Prueba de 3.* $\sum_jU_j=b$ es $t_1$ de INF, sección 4. Sumamos 2 sobre $j$. $\square$

**Lema 1** (un paso). Sea $1\le j<x$. El paso va del piso $j$ al $j+1$.
- (P1) Si $n_j\ge1$, entonces $r_{j+1}\ge r_j$.
- (P2) Si $n_j=0$ y $\mathrm{mid}_j\ge1$, entonces $r_{j+1}=r_j$.
- (P3) Si $n_j=0$ y $\mathrm{mid}_j=0$, entonces $r_{j+1}=r_j-1$.

*Prueba.* $n_j\ge1$ equivale a que algún ladrillo pierde. Ese paso no quita unidades.
Cada perdedor que no es el último gana una unidad a su derecha. Queda a la izquierda del último perdedor.
El último perdedor sólo se achica. Si llega a tamaño uno, la cola crece. La cola nunca se acorta. Eso da (P1).
Si $n_j=0$, la regla (O2) quita una unidad del medio cuando existe. La cola no cambia. Eso da (P2).
Si no hay unidades del medio, quita una de la cola. Eso da (P3). $\square$

## 2. La Conjetura 10.2 es falsa: confirmación y causa

### 2.1. La red de REV, con código propio

`redes.py` arma la red de 7 clases paralelas de $\mathrm{AG}(2,7)$ y corre D′ propio (`base.py`).
Resultado (`redes.log`): $m=49$, $K=7$, $x=42$, $b=195$, $b_{\mathrm{ext}}=111$, $W=8$, $F=187$.
Las colas son $17,16,15,14,13,12,12,11,10,9,8,7,6,7,6,5,5,5,4,3,2,1,0,1,0,\dots$
Las filas libres finales más largas miden $22,21,20,19,18,15$.

| $u_0$ | $A(u_0)$ | $\Lambda(u_0)$ | $B$ | $C$ | $b_{\mathrm{ext}}$ |
|---|---|---|---|---|---|
| 3 | 64 | 63 | 120 | 63 | 111 |
| 4 | 83 | 82 | 158 | 84 | 111 |
| 5 | 101 | 100 | 195 | 105 | 111 |

Coincide con REV: $A(4)=83<84$ y $A(5)=101<105$.

**El término justo es $C=u_0\lfloor x/2\rfloor$.** $B$ y $b_{\mathrm{ext}}$ quedan lejos.
*Causa.* $C$ pide $u_0$ unidades de cola en $\lfloor x/2\rfloor$ pisos.
Pero las colas bajan de a uno, como una escalera. Las filas libres más largas miden $22,21,20,19,18$.
Así $A(u_0)=22u_0-\binom{u_0}2+1$ para $u_0\le5$. Eso es menor que $21u_0$ desde $u_0=4$.
El Teorema A y el Corolario 4 dan la versión general: $A(u_0)$ es $\Lambda(u_0)$ salvo el desperdicio.

### 2.2. Dos contraejemplos más

Ambos usan el D′ y las colas del autor (`g0b.pisos_con_cola`, `dprima.dprime_chains`).

**Plano de orden 5 más un punto** (`contra_102_b.py`, `contra_102_b.log`). 32 puntos.
El punto nuevo forma una recta de dos puntos con cada punto del plano.
$K=6$, $x=26$, $b_{\mathrm{ext}}=b^{2}_{\mathrm{ext}}=25$. Con $u_0=2$: $A=22<25=\min(B,C,b_{\mathrm{ext}})$, con $B=49$ y $C=26$.
Aquí el término justo es $b_{\mathrm{ext}}$. También cae la versión con $b^{2}_{\mathrm{ext}}$.
Con órdenes 7, 8 y 9 el déficit crece: 16, 26 y 41 con un punto nuevo.
Con órdenes 2, 3 y 4 no hay falla.

**$\mathrm{PG}(2,11)$ menos cinco rectas en posición general** (`contra_102.py`, `contra_102.log`). 83 puntos.
$K=9$, $x=74$, $b=127$, $b_{\mathrm{ext}}=28$, $b^{2}_{\mathrm{ext}}=0$. Con $u_0=1$: $A=19<28$, con $C=37$.
Las rectas exteriores son largas. Pasan por los tres puntos quitados de $L_0$.

Ninguno de los dos da una $N$ que viole el Teorema 9.1.
En el primero, las rectas exteriores forman una estrella: cada unidad usa una sola.
En el segundo no hay rectas exteriores de dos puntos.

### 2.3. El criterio del Teorema 9.1 falla con una sola unidad

REV mostró $N$ reales que violan el criterio con $u_0=4$. Ahí el Teorema 10.7 sí aplica.
Con $u_0=1$ no hay puntos virtuales: el Teorema 10.7 coincide con el 9.1.

**Ejemplo** (`redes_u0.py`, `redes_u0.log`). $S'$ es la red de 11 clases paralelas de $\mathrm{AG}(2,11)$.
$L_0'$ es una recta de la red. $x=110$. Cada recta de la clase faltante tiene 10 puntos fuera de $L_0'$.
Los pares de esos puntos son rectas de dos puntos de $S'$ y no cortan $L_0'$.
Elegimos un emparejamiento perfecto en cada una: 55 pares disjuntos.
Agregamos una unidad $u$ a $L_0'$ y las secantes $\{u,y,y'\}$. Queda una $N$ de masa 243.
Valen las hipótesis del Teorema 9.1 y $E=55$. D′ da $A(1)=43<55$. El criterio falla.
El programa arma $N$ y repite la cuenta con el código de REV.
La falla no depende del orden de los ladrillos: sólo 43 pisos tienen $U_j\ge1$ y $U_{j-1}\ge1$.
Con la red de 13 clases: $A(1)=55<78$.
Esto no contradice a Stanley ni a G0. Sólo dice que esta construcción no cubre esa $N$.

## 3. Identidad exacta de la pérdida

**Proposición 1.** Con las reglas (O1) y (O2),
$$\text{pérdida}=\sum_{j=1}^{x-1}\big(\mathrm{mid}_j+n_j-1\big)^+ .$$
**Probado.**

*Prueba.* En el piso 1 todas las unidades están al final: $U_1=r_1$.
Entonces la pérdida es $\sum_{j=1}^{x-1}c_j$ con $c_j=\mathrm{mid}_{j+1}+(r_{j+1}-r_j)^+$.
Si $n_j\ge1$, (P1) da $c_j=U_{j+1}-r_j=\mathrm{mid}_j+n_j-1$, por el Lema 0.
Si $n_j=0$ y $\mathrm{mid}_j\ge1$, (P2) da $c_j=\mathrm{mid}_j-1$.
Si $n_j=0$ y $\mathrm{mid}_j=0$, (P3) da $c_j=0$.
En los tres casos $c_j=(\mathrm{mid}_j+n_j-1)^+$. $\square$

*Lectura.* Sin unidades del medio, la pérdida es el exceso $\sum_j(n_j-1)^+$ de los intentos de DG.
Una unidad del medio cuesta uno por cada paso con perdedores que atraviesa.
Un paso con un solo perdedor no la quita. Ese es el mecanismo del contraejemplo de la sección 7.

## 4. Teorema A: las colas dominan a las filas libres

**Teorema A.** Sea $S$ simple de rango tres con recta máxima $L_0$. Corremos D′ y armamos los pisos con (O1) y (O2).
1. $r_j\ge\varphi_j$ para todo piso $j$. Además $\mathrm{mid}_j\le\omega_j$.
2. $\min(r_j,r_{j-1})\ge\varphi_j$ para todo $j$.
3. $A(u_0)\ge\Lambda(u_0)$ para todo $u_0\ge1$.
4. $\sum_j\min(r_j,r_{j-1})\ge F=b-W$. Es decir, pérdida $\le W$.

**Probado.**

*Prueba de 1.* Por inducción en $j$. En el piso 1, $r_1=U_1=\varphi_1+\omega_1$ y $\omega_1=0$.
Supongamos $r_j\ge\varphi_j$. La sucesión $\varphi$ no crece.
Si $n_j\ge1$, (P1) da $r_{j+1}\ge r_j\ge\varphi_j\ge\varphi_{j+1}$.
Si $n_j=0$ y $\mathrm{mid}_j\ge1$, (P2) da lo mismo.
Queda $n_j=0$ y $\mathrm{mid}_j=0$. Entonces $r_{j+1}=r_j-1=U_j-1=\varphi_j+\omega_j-1$.
Como $j<x$, hay una sola fila de largo $j$. Ningún casillero tiene etiqueta $j$.
Esa fila es libre final o tiene etiqueta menor que $j$.
Si es libre final, $\varphi_{j+1}=\varphi_j-1$ y $r_{j+1}\ge\varphi_{j+1}$.
Si tiene etiqueta menor, cuenta en $\omega_j$. Entonces $\omega_j\ge1$ y $r_{j+1}\ge\varphi_j=\varphi_{j+1}$.
La segunda afirmación es $r_j=U_j-\mathrm{mid}_j=\varphi_j+\omega_j-\mathrm{mid}_j\ge\varphi_j$. $\square$

*Prueba de 2, 3 y 4.* $r_{j-1}\ge\varphi_{j-1}\ge\varphi_j$ da 2. Sumar $\min(\cdot,u_0)$ da 3.
Con $u_0$ grande, 3 da 4. La igualdad $F=b-W$ es el Lema 0. $\square$

*Alcance.* La prueba sólo usa D′ terminado y las reglas (O1) y (O2). No usa la geometría.
Vale igual con la regla 10.3 o sin ella.
Sin (O2) es falso: quitar siempre la última unidad viola $r_j\ge\varphi_j$ (`control_libres.py`).

## 5. Cota del desperdicio

**Proposición 3.** En toda corrida terminada de D′,
$$W\le\lfloor x/2\rfloor+\binom{J+1}2 .$$
Si las reservas son a lo sumo $J$, vale $W\le\lfloor x/2\rfloor+\binom J2$. Si $J=0$, $W=0$. **Probado.**

La prueba adapta la cuenta del Lema 2 de INF al estado final. Con $J=0$ no hay etiquetas.

*Paso 1: tres fuentes de desperdicio.*
Una ronda regular desperdicia $(u_0-u_1)+\sum_{i=0}^q(f_i-u_i)$. Aquí $u_0=\min(x,f_p+p)$ es la oferta auxiliar.
Una salida que pone la etiqueta $v$ en una fila de largo $w$ desperdicia $w-v$.

*Paso 2: los términos $u_0-u_1$ suman a lo sumo $\lfloor x/2\rfloor$.*
El término vale uno si $u_1<x$ y cero si no. Si $u_1<x$, entonces $f_p+p\le x$.
Las filas libres menores que $f_p$ tienen largos distintos. Hay a lo sumo $f_p+p\le x$ filas libres.
Desde entonces cada ronda regular retira dos filas o más. Quedan a lo sumo $\lfloor x/2\rfloor$ rondas regulares.

*Paso 3: el resto se carga a pares (reserva, fila mayor).*
Sea $i\le q$ con $f_i>u_i$. Entonces $u_i=f_p+p-i$.
$f_i-u_i$ es a lo sumo la cantidad de largos no libres estrictamente entre $f_p$ y $f_i$.
Si $f_i<x$ hay igualdad: entre ambas hay $f_i-f_p-1$ largos y $p-i-1$ filas libres.
Si $f_i=x$, sean $c\ge1$ las filas de largo $x$ entre las posiciones $i$ y $p$. Los largos no libres son $f_i-u_i+c-1$.
Un largo no libre $h<f_i$ no salió en una ronda regular.
Una ronda regular retira las filas mayores. Habría retirado también $f_i$.
Luego $h$ es una reserva. Cargamos $f_i-u_i$ pares $(h,f_i)$ con reservas $h$ distintas.
En una salida, $w$ es la menor fila libre suficiente. Los largos de $[v,w)$ no están libres.
Por el mismo argumento son reservas. Cargamos los pares $(h,w)$.
En la salida doble del nivel uno, la primera fila retirada es reserva para la segunda.
Cada par (reserva, fila) recibe a lo sumo un cargo. La fila es más larga y sale después.

*Paso 4: cargos por reserva.* Numeramos las reservas por orden de creación: $h_1,\dots,h_z$.
Cada nivel sale una vez. El nivel uno usa dos filas. Luego $z\le J+1$.
Fijemos $h=h_\ell$. Sea $A_t$ la cantidad de filas libres más largas que $h$ al empezar la ronda $t$.
Un cargo regular en la ronda $t$ exige $f_p<h$. Entonces $A_t\le p_t$, con $p_t$ los niveles activos.
Sea $t_0$ la primera ronda posterior a la creación de $h$ con $A_{t_0}\le p_{t_0}$.
*Caso a: $t_0$ existe.* Antes de $t_0$ sólo hay cargos de salidas. Cada uno usa una reserva posterior distinta.
Antes de $t_0$ salieron $J-p_{t_0}$ niveles, todos mayores que uno. Crearon a lo sumo $J-p_{t_0}$ reservas.
Así hay a lo sumo $J-p_{t_0}-\ell$ cargos antes de $t_0$.
Desde $t_0$, cada cargo retira una de las $A_{t_0}\le p_{t_0}$ filas más largas. Son a lo sumo $p_{t_0}$.
Total: a lo sumo $J-\ell$ cargos.
*Caso b: $t_0$ no existe.* Sólo hay cargos de salidas: a lo sumo $z-\ell$.

*Paso 5: suma.* Si $z\le J$, cada reserva recibe a lo sumo $J-\ell$ cargos.
La suma $\sum_{\ell=1}^z(J-\ell)$ es a lo sumo $\binom J2$.
Si $z=J+1$, cada reserva recibe a lo sumo $J+1-\ell$. La suma es $\binom{J+1}2$.
Sumamos el paso 2. $\square$

*Nota.* En todos los espacios reales probados vale $W\le\lfloor x/2\rfloor+\binom J2$ (**evidencia**: `control_A_*.log`).
Con datos sólo numéricos es **falso**: $K=25$, $x=3$, diez rectas de cuatro puntos y cinco de tres.
Ahí $J=2$, $W=3$ y la cota chica vale 2. Ese dato cumple (1) y (2) de INF pero no es geométrico.

## 6. Corolarios

**Corolario 4** (la cota correcta para las colas). Para todo $u_0\ge1$:
1. $\Lambda(u_0)\le A(u_0)\le\Lambda(u_0)+W$.
2. Sea $g\le x$ un entero con $\binom{g+1}2\le F$. Entonces $A(u_0)\ge\sum_{i=0}^{u_0-1}(g-i)^+$.
3. Se puede tomar $F\ge b-\lfloor x/2\rfloor-\binom{J+1}2$.

**Probado.**

*Prueba.* La cota inferior de 1 es el Teorema A. Para la superior, $v_j\le U_j=\varphi_j+\omega_j$.
Entonces $\min(v_j,u_0)\le\min(\varphi_j,u_0)+\omega_j$. Sumamos sobre $j$.
Para 2 basta $\Lambda(u_0)\ge T(u_0)$ con $T(u)=\sum_{l=1}^u(g-l+1)^+$.
Sean $a_1\ge a_2\ge\cdots$ los largos de las filas libres finales. Los largos menores que $x$ son distintos.
Si $a_l\ge g-l+1$ para todo $l\le\min(u_0,g)$, listo.
Si no, sea $i\le\min(u_0,g)$ el primer índice con $a_i\le g-i$. Como $a_i<x$, desde $i$ los largos son distintos.
Luego $a_l\le g-l$ para $l\ge i$. La suma de los $a_l$ con $l>u_0$ es a lo sumo $\binom{g-u_0}2$.
Ese binomio vale cero si $u_0\ge g$.
Entonces $\Lambda(u_0)\ge\binom{g+1}2-\binom{g-u_0}2\ge T(u_0)$.
3 es la Proposición 3. $\square$

*Lectura.* $\Lambda(u_0)$ es el término principal exacto. El error es a lo sumo $W$.
$\Lambda$ depende sólo del perfil numérico de $S$, a través de D′.
En la red de 49 puntos, $A(u_0)-\Lambda(u_0)=1$ para todo $u_0\le10$.
Toda cota del tipo $\min(B,C,\cdot)$ falla cuando supera $\Lambda(u_0)+W$.

**Corolario 5** (cuándo vale la Conjetura 10.9). Pérdida $\le\lfloor x/2\rfloor+\binom{J+1}2$.
Si $\binom{J+1}2\le\lceil x/2\rceil-1$, la pérdida es a lo sumo $x-1$. **Probado.**
Es el Teorema A y la Proposición 3. Cubre los planos de orden $q\ge2$: ahí $J=q-1$ y $x=q^2$.

**Corolario 6** (cuándo vale la Conjetura 10.2). Sea $u_0\le x$ y $g=\lfloor x/2\rfloor+\lceil (u_0-1)/2\rceil$.
Si $b\ge\binom{g+1}2+\lfloor x/2\rfloor+\binom{J+1}2$, entonces $A(u_0)\ge C$. **Probado.**
*Prueba.* Vale $g\le x$ y $u_0\le g+1$. El Corolario 4 da $A(u_0)\ge u_0g-\binom{u_0}2\ge u_0\lfloor x/2\rfloor$. $\square$
Es el régimen ralo: $b$ del orden de $x^2/8$ o más. Las redes densas quedan fuera.

## 7. La Conjetura 10.9 es falsa

**Contraejemplo** (`contra_109.py`, `contra_109.log`). 24 puntos, numerados de 0 a 23.
- $L_0=\{0,1,\dots,9\}$ y $L_1=\{0,10,11,\dots,18\}$.
- Ocho rectas de cuatro puntos: $\{3,15,20,21\}$, $\{4,18,22,23\}$, $\{6,11,21,23\}$, $\{6,13,19,22\}$, $\{7,17,21,22\}$, $\{8,18,19,20\}$, $\{9,12,19,21\}$, $\{9,14,20,23\}$.
- Diecinueve rectas de tres puntos: $\{1,11,20\}$, $\{1,15,23\}$, $\{1,17,19\}$, $\{1,18,21\}$, $\{2,12,20\}$, $\{2,15,22\}$, $\{2,16,23\}$, $\{3,10,19\}$, $\{3,12,22\}$, $\{3,17,23\}$, $\{4,10,20\}$, $\{4,13,21\}$, $\{5,14,22\}$, $\{5,15,19\}$, $\{6,17,20\}$, $\{7,10,23\}$, $\{7,16,20\}$, $\{8,16,22\}$, $\{9,10,22\}$.
- Los demás pares son rectas de dos puntos.

El programa comprueba que cada par está en una sola recta. $K=10$, $x=14$, $J=8$, $b=109$.
$R_1=43$, $R_2=15$ y $R_i=9-i$ para $3\le i\le8$.
D′ da las cadenas $(14,14,6,5,4,3,2,1)$, $(14,1)$, $(14)$, $(1)$.
$U_j=7,10,10,10,10,10,10,9,8,7,6,5,4,3$ y $r_j=7,8,8,8,8,8,8,8,8,7,6,5,4,3$.
La pérdida es $14>13=x-1$. **Falso** el enunciado 10.9.
El resultado es igual con el D′ del autor y con el propio, con la regla 10.3 y sin ella, y con $L_0$ o $L_1$ como recta máxima.

*Mecanismo, por la Proposición 1.* La etiqueta 1 aparece en tres cadenas. El paso 1 crea dos unidades del medio.
Los pasos 2 a 6 tienen un solo perdedor: la primera cadena. No quitan unidades.
Los términos de la identidad son $3,2,2,2,2,2,1,0,\dots$ y suman 14.
La recta larga $L_1$ da la corrida densa de etiquetas $6,5,4,3,2,1$.

*Familia* (`familia_109.py`, `contra_109_familia.log`). Dos rectas de $J+2$ puntos, cinco puntos más, ocho rectas de cuatro y $2J+3$ de tres.
La pérdida es $2J-2$ y $x-1=J+5$. El exceso $J-7$ no está acotado.
Con $J=7$ (22 puntos) hay igualdad. Con $J=40$ la pérdida es 78 y $x-1=45$.
No busqué el contraejemplo mínimo. REV no halló fallas hasta 16 puntos.

*Enunciado correcto.* Pérdida $\le W\le\lfloor x/2\rfloor+\binom{J+1}2$ (Teorema A y Proposición 3).
En el ejemplo de 24 puntos: pérdida 14, $W=21$ y la cota vale 43.

### 7.1. El orden de los ladrillos

INF deja libre el orden inicial de los ladrillos. La pérdida depende de ese orden.
DG usa el orden de las rondas o la regla 10.3. En los ejemplos de este informe las dos coinciden.
El Teorema A, la Proposición 3 y el Teorema C valen con cualquier orden.

**Regla inversa.** Primera etiqueta decreciente. Entre iguales, va primero la cadena de la ronda más tardía.
Con ella el ejemplo de 24 puntos pierde 8, no 14 (`orden.py`).
En la familia de la sección 7 no queda ninguna falla: 24.071 perfiles, 749 fallas con la regla 10.3 y ninguna con la inversa.
En el catálogo hasta 9 puntos y en 1.488 espacios al azar, la regla inversa nunca empeora.
Ahí da el mínimo sobre los órdenes de primera etiqueta decreciente (`explora19.py`, `explora19_*.log`). Es **evidencia**.

**Ningún orden salva la Conjetura 10.9** (`contra_109_orden.py`, `contra_109_orden.log`).
El espacio tiene 76 puntos: dos rectas de 33 puntos que se cortan y un conjunto $Z$ de 11 puntos.
Hay 15 rectas de cinco puntos: una terna de $Z$ y un punto de cada recta larga. Hay 11 rectas de tres puntos.
El programa lista las rectas y comprueba que es un espacio lineal. $K=33$ y $x=43$.
D′ da las cadenas $(43,43,43,28,27,\dots,1)$, $(43,17,1)$, $(1)$.
El programa prueba los seis órdenes de ladrillos. La pérdida es 43 en todos, y $x-1=42$. **Falso** para todo orden.
*Mecanismo.* Dos ladrillos nunca se disuelven. Ambos pierden en los pasos 1 y 17.
Cada vez queda una unidad entre los dos, con cualquier orden. La corrida de etiquetas $2,\dots,28$ no deja quitarla.
*Familia* (`familia_orden.py`, `contra_109_orden_familia.log`): con rectas largas de $J+2$ puntos la pérdida es $2J-19$ y $x-1=J+11$.

**El orden óptimo no es monótono** (`contra_109_orden_30.log`). Un espacio explícito de 30 puntos pierde 20 con todo orden de primera etiqueta decreciente, y $x-1=19$.
Un orden no decreciente pierde 14. No hallé una regla que dé siempre el mínimo.

## 8. Consecuencias: versiones incondicionales

Usamos el marco de DG, secciones 9 y 10. $N$ tiene pesos en $\{1,2\}$.
- (H1) Las unidades forman un conjunto $U\ne\emptyset$ dentro de una recta $L_0$. $u_0=|U|$.
  Toda recta por una unidad, salvo $L_0$, tiene masa a lo sumo 5. $X$ es el conjunto de puntos fuera de $L_0$ y $x=|X|\ge2$.

$S'$ es el espacio simple de los dobles. $a_0=|L_0-U|$. $E$ cuenta las secantes de masa 5.
$J$ es el máximo de $|T|-2$ sobre las rectas $T\ne L_0-U$ de $S'$.
$N_{\mathrm{par}}$ cuenta las rectas de $N$ sin unidades, distintas de $L_0$.
Las rectas secundarias de $S'$ son esas $N_{\mathrm{par}}$ rectas y las $E$ trazas de secantes.
$b_{\mathrm{mid}}$ cuenta las rectas de $S'$ que cortan $L_0-U$, salvo $L_0-U$. Todas son rectas pares.

**Lema 7** (rectas pares). Sea $a_0\ge1$.
1. $N_{\mathrm{par}}\ge b_{\mathrm{mid}}\ge a_0\lceil x/(J+1)\rceil$. Si $J=0$, $b_{\mathrm{mid}}=a_0x$.
2. Si $J\ge1$: $b_{\mathrm{mid}}\ge(a_0-1)\max(\lceil x/(J+1)\rceil,J+1)$ y $N_{\mathrm{par}}\ge(a_0-1)(J+1)+1$.
3. Si $a_0\ge J+1$: $N_{\mathrm{par}}\ge\lfloor x/2\rfloor+\binom{J+1}2$.
4. Si $a_0\ge J+2$: $b_{\mathrm{mid}}\ge\lfloor x/2\rfloor+\binom{J+1}2+1$.
5. Si $a_0\ge2J+3$: $N_{\mathrm{par}}\ge x+\binom{J+1}2$. Si $a_0\ge3J+4$: $N_{\mathrm{par}}\ge\tfrac32x+\binom{J+1}2$.

**Probado.**

*Prueba.* 1. Sea $p\in L_0-U$. Sus rectas distintas de $L_0$ no tienen unidades y parten a $X$.
Cada una tiene a lo sumo $J+1$ puntos de $X$. Son al menos $\lceil x/(J+1)\rceil$.
2. Sea $L_1$ una recta de $S'$ con $J+2$ puntos. Tiene tres puntos o más: no es traza de secante.
$L_1$ corta a $L_0-U$ en a lo sumo un punto. Tiene al menos $J+1$ puntos fuera.
Sea $p\in L_0-U$ fuera de $L_1$. Las rectas de $p$ a esos puntos son distintas. Así $p$ tiene al menos $J+1$ rectas.
Hay al menos $a_0-1$ puntos $p$. Ninguna de sus rectas es $L_1$. Eso da las dos cotas.
3. Con $J\ge1$: $N_{\mathrm{par}}\ge x$ por 1 y $N_{\mathrm{par}}\ge J(J+1)+1$ por 2. Promediamos.
4. Con $J\ge1$: $b_{\mathrm{mid}}\ge x+1$ por 1 y $b_{\mathrm{mid}}\ge(J+1)^2$ por 2. Promediamos.
5. El máximo de 2 es al menos $\tfrac12\big(x/(J+1)+J+1\big)$. Multiplicamos por $2(J+1)$ o por $3(J+1)$.
Con $J=0$, 3, 4 y 5 salen de $b_{\mathrm{mid}}=a_0x$ y $x\ge2$. $\square$

### 8.1. Teorema 10.5′

**Teorema 10.5′.** Supongamos (H1), $a_0\ge2$ y $a_0\ge J+2$. Son las hipótesis del Teorema 9.1.
Corremos D′ sobre $S'$. Sea $r_1$ la cola del primer piso: la cantidad de filas sin casillero.
Si $u_0\ge r_1$, entonces $\sum_j\min(r_j,r_{j-1},u_0)\ge b_{\mathrm{ext}}+1>E$. Vale la conclusión del Teorema 9.1.
En particular basta $u_0\ge a_0+x-1$. **Probado.**

*Prueba.* Con $u_0\ge r_1=\varphi_1$, $\Lambda(u_0)=F$. El Teorema A da $A(u_0)\ge F=b-W$.
La Proposición 3 y el Lema 7 dan $b_{\mathrm{mid}}\ge W+1$. Entonces $A(u_0)\ge b_{\mathrm{ext}}+1$.
La Proposición 10.1 de DG da $E\le b_{\mathrm{ext}}$. Hay $a_0+x-1$ filas, así $r_1\le a_0+x-1$. $\square$

*Comparación.* El Teorema 10.5 de DG pedía etiquetas distintas y $u_0\ge\max_jv_j$.
Aquí no hay hipótesis de etiquetas. La condición $u_0\ge r_1$ es más débil, porque $v_1=r_1$.

### 8.2. Teorema C: los Teoremas 10.7 y 10.8 sin hipótesis sobre D′

Sea $u_0\ge2$. $t=\lfloor u_0/2\rfloor$ y $\varepsilon=u_0-2t$. $S^\circ$ es $S'$ más $t$ puntos virtuales (DG, sección 10.4).
Ponemos $\delta=\big(E-(u_0-2)x\big)^+$. Si $u_0\ge4$, $\delta=0$, porque $E\le u_0\lfloor x/2\rfloor$.

**Lema S** (reparto con pocos residuos malos). Sean $\phi_1,\dots,\phi_x\ge0$ enteros, $Z\ge0$, $\delta\ge0$ y $\beta\in\{1,2\}$.
Supongamos $\sum_j\phi_j\ge Z+\delta$. Entonces hay enteros $0\le c_j\le\phi_j$ con $\sum_jc_j=Z$ y esta propiedad:
los pisos con $c_j\equiv\beta\pmod 3$ son a lo sumo $x-\delta$, o son a lo sumo uno. **Probado.**

*Prueba.* Un piso es *malo* si $c_j\equiv\beta$. Empezamos con $c=\phi$.
*Fase 1.* Mientras la suma supera $Z$ y hay un piso malo, restamos uno a un piso malo. Ese piso deja de ser malo.
Si la fase termina con suma $Z$, hubo al menos $\delta$ restas. Quedan a lo sumo $x-\delta$ pisos malos.
*Fase 2.* Si no, no quedan pisos malos y la suma supera $Z$.
Mientras la suma es $\ge Z+2$, bajamos un piso positivo a su mayor valor menor no malo. Baja uno o dos.
Ese valor existe: si $c_j-1\equiv\beta$, entonces $c_j\ge2$ y $c_j-2$ no es malo.
Al final la suma es $Z$ o $Z+1$. Si es $Z+1$, restamos uno a un piso positivo. Queda a lo sumo un piso malo. $\square$

**Teorema C.** Supongamos (H1), $u_0\ge2$ y además:
- (H3) $a_0+t\ge J+2$ y $a_0+t\ge2$. Es decir, $L_0^\circ$ es máxima en $S^\circ$.
- (H4) $N_{\mathrm{par}}\ge\lfloor x/2\rfloor+\binom{J+1}2+\delta$. Si $J=0$ basta $N_{\mathrm{par}}\ge\delta$.

Entonces $N$ tiene una PVE toda gruesa que realiza $H_N$. **Probado.**
La pila es la del Teorema 10.7 con $c_j\le\varphi^\circ_j$. Aquí $\varphi^\circ_j$ cuenta las filas libres finales de D′ sobre $S^\circ$.

*Prueba.* Por (H3), D′ corre sobre $S^\circ$. Sus rectas secundarias son las pares, las $E$ trazas y las $tx$ virtuales.
Así $b(S^\circ)=N_{\mathrm{par}}+E+tx$. Ponemos $Z=E+tx$. El $J$ de $S^\circ$ es el de $S'$.
La Proposición 3 y (H4) dan $F^\circ=b(S^\circ)-W^\circ\ge Z+\delta$.
Todo reparto $c_j\le\varphi^\circ_j$ cumple $c_j\le\min(r^\circ_j,r^\circ_{j-1})$, por el Teorema A.
Falta elegirlo con $\sum_jc_j=Z$ y $\sum_j\lfloor(2c_j+\varepsilon)/3\rfloor\ge E$. Entonces existen los $s_j$ y el Teorema 10.7 concluye.
Sea $\rho_j$ el resto de $2c_j+\varepsilon$ módulo tres. Como $2Z+\varepsilon x=2E+u_0x$,
$$3\sum_j\Big\lfloor\frac{2c_j+\varepsilon}3\Big\rfloor=2E+u_0x-\sum_j\rho_j .$$
Basta entonces $\sum_j\rho_j\le u_0x-E$.

*Caso $\delta=0$.* Tomamos cualquier reparto. $\rho_j\le2$ da $\sum_j\rho_j\le2x\le u_0x-E$.

*Caso $\delta>0$.* Entonces $u_0\in\{2,3\}$, $t=1$ y $\varepsilon=u_0-2$.
Con $\varepsilon=0$, $\rho_j=2$ sólo si $c_j\equiv1$. Con $\varepsilon=1$, $\rho_j=2$ sólo si $c_j\equiv2$. Ese residuo es $\beta$.
Aplicamos el Lema S con $\phi=\varphi^\circ$. Sea $n_b$ la cantidad de pisos malos. Vale $\sum_j\rho_j\le x+n_b$.
Si $n_b\le x-\delta$: $\sum_j\rho_j\le2x-\delta=u_0x-E$.
Si $n_b\le1$ y $u_0=3$: $E\le3\lfloor x/2\rfloor$ da $u_0x-E\ge\tfrac32x\ge x+1$.
Si $n_b\le1$, $u_0=2$ y $E\le x-1$: $u_0x-E\ge x+1$.
Si $n_b\le1$, $u_0=2$ y $E=x$: la identidad da $\sum_j\rho_j\equiv2E+2x\equiv x\pmod 3$.
Entonces $\sum_j\rho_j\ne x+1$ y $\sum_j\rho_j\le x=u_0x-E$. $\square$

**Corolario C1.** Supongamos (H1). Vale G0 para $N$ en cada uno de estos casos:
- $u_0\ge4$ y $a_0\ge J+1$, con $a_0\ge1$;
- $u_0=3$ y $a_0\ge2J+3$;
- $u_0=2$ y $a_0\ge3J+4$.

En particular: las hipótesis del Teorema 9.1 y $u_0\ge4$ dan G0. **Probado.**
Si $x=1$ no hay secantes: $E=0$ y basta el Teorema 9.1.
*Prueba.* (H3) vale porque $t\ge1$ y $a_0\ge J+1$. Con $u_0=3$, $\delta\le x/2$. Con $u_0=2$, $\delta\le x$.
El Lema 7 da (H4) en los tres casos. $\square$

*Comparación con el Teorema 10.8 de DG.*
- Cae la hipótesis de etiquetas distintas. Era la única que miraba D′.
- $u_0\ge6$ baja a $u_0\ge4$. DG acotaba $E$ por $tx+x/2$ y omitía el término $\varepsilon x$.
- Entran $u_0=2$ y $u_0=3$, con más rectas pares.
- «Al menos $x-1$ rectas pares» cambia por (H4). Ninguna implica a la otra.
- Con $a_0\ge J+1$ no hace falta contar rectas pares.
- Con el orden de DG y sólo $x-1$ rectas pares el teorema es falso: sección 8.3.

### 8.3. El Teorema 10.8 sin etiquetas distintas falla con las reglas de orden de DG

El Teorema 10.8 de DG pedía $u_0\ge6$, al menos $x-1$ rectas pares y etiquetas distintas.
DG esperaba quitar la última hipótesis con la Conjetura 10.9. Con las reglas de orden de DG eso es **falso**.

**Contraejemplo** (`contra_107.py`, `contra_107.log`). $X$ tiene 31 puntos: una recta $M$ de 19 puntos y un conjunto $Z$ de 12.
Hay 17 rectas de cuatro puntos: una terna de $Z$ y un punto de $M$. Hay 12 rectas de tres puntos: un par de $Z$ y un punto de $M$.
Los demás pares de $X$ son 156 rectas de dos puntos. $L_0$ tiene 38 unidades y ningún doble.
Las 156 rectas de dos puntos se reparten en emparejamientos, uno por unidad. Cada par $\{y,y'\}$ da la secante $\{u,y,y'\}$.
Queda una $N$ de masa 100 con $a_0=0$, $t=19$, $J=17$, $x=31$, $E=156$ y $N_{\mathrm{par}}=30=x-1$.
El programa arma $N$ y comprueba que es un espacio lineal. Valen (H1) y (H3).
Valen las hipótesis del Teorema 10.8 de DG, salvo la de etiquetas.
D′ sobre $S^\circ$ da las cadenas $(31,31,15,14,\dots,1)$, $(31,2)$, $(1)$. La pérdida es 31.
Entonces $\sum_j\min(r^\circ_j,r^\circ_{j-1})=744<745=Z$. No existen los $c_j$.
El resultado es igual con el D′ del autor, el propio y el de REV, con las dos variantes y con la regla 10.3 o sin ella.

*Con otro orden esa $N$ se salva.* Con la regla inversa de la sección 7.1 la pérdida baja a 16.
Entonces $\sum_j\min(r^\circ_j,r^\circ_{j-1})=759\ge745$. El programa arma la pila del Teorema 10.7 con ese orden.
El ideal verifica contra $h$: correcto. Así G0 vale para esa $N$. Falla la regla de orden, no la construcción.

*Familia* (`familia_107.py`, `contra_107_familia.log`). $M$ de $J+2$ puntos, $|Z|=z$, $z+5$ rectas de cuatro y $J-5$ de tres, con $3(z+5)+J-5\le\binom z2$.
Siempre $N_{\mathrm{par}}=x-1$. La pérdida es $2J-3$ y el déficit es $J-z-4$. No está acotado.
El caso de masa 100 es el menor de la familia.

**Con pocas rectas pares, ningún orden alcanza** (`contra_107_orden.py`, `contra_107_orden.log`).
$X$ tiene 62 puntos: una recta $M$ de 46 puntos y los 16 puntos de $\mathrm{AG}(2,4)$.
Cada una de las 20 rectas afines se alarga con un punto propio de $M$. No hay más rectas largas.
$L_0$ tiene 92 unidades y ningún doble. Las 656 rectas de dos puntos de $X$ son trazas de secantes.
Queda una $N$ de masa 216 con $a_0=0$, $t=46$, $J=44$, $x=62$, $E=656$ y $N_{\mathrm{par}}=21$. Valen (H1) y (H3).
D′ sobre $S^\circ$ da dos cadenas: $(62,62,62,41,40,\dots,1)$ y $(42,21)$. Hay dos órdenes de ladrillos.
La pérdida es 23 o 24. Entonces $\sum_j\min(r^\circ_j,r^\circ_{j-1})$ vale 3506 o 3505, y $Z=3508$.
El criterio del Teorema 10.7 falla con todo orden. **Falso** que (H1) y (H3) basten.
El programa arma $N$, la comprueba con el código de REV y repite la cuenta con tres códigos.
Aquí $N_{\mathrm{par}}=21<x-1$: este ejemplo no toca la hipótesis de rectas pares del Teorema 10.8.

*Con $x-1$ rectas pares y todo orden: sólo evidencia.* Una búsqueda por perfiles halló candidatos.
El menor: $|Z|=21$, 26 rectas de cinco puntos, 48 de tres, $J=53$, masa 262.
Ahí $N_{\mathrm{par}}=75=x-1$ y la pérdida mínima sobre todos los órdenes es 76.
No construí ese espacio: pide 26 cuaternas y 48 pares de $Z$ sin pares repetidos. Queda **abierto**.

*Lectura.* El criterio real del Teorema 10.7 es pérdida$^\circ\le N_{\mathrm{par}}$, con el orden que se elija.
(H4) es una condición geométrica suficiente para todo orden. En el ejemplo de masa 100 pediría 168 rectas pares.
Alguna cota inferior de rectas pares hace falta, aun eligiendo el orden. El umbral justo queda **abierto**.
La variante más fuerte $N_{\mathrm{par}}\ge W^\circ$ falla más seguido: 480 de 39.905 perfiles con $a_0=0$ (`explora16.py`, `explora16.log`).
En espacios chicos nada de esto se ve: 60.712 casos sin falla (`explora14.py`, `explora15.py` y sus `.log`).

### 8.4. Teorema 9.1 con criterio geométrico

**Teorema 9.1′.** Supongamos las hipótesis del Teorema 9.1. Corremos D′ sobre $S'$.
Si $E\le\Lambda(u_0)$, vale el criterio de colas y la conclusión del Teorema 9.1. **Probado** (Teorema A).
Basta $E\le\sum_{i<u_0}(g-i)^+$ para un $g\le x$ con $\binom{g+1}2\le N_{\mathrm{par}}+E-\lfloor x/2\rfloor-\binom{J+1}2$.
Con $u_0=1$ basta $\binom E2\le N_{\mathrm{par}}-\lfloor x/2\rfloor-\binom{J+1}2$.

*Estado por cantidad de unidades, bajo las hipótesis del Teorema 9.1.*
- $u_0\ge4$: G0 **probada** (Corolario C1).
- $u_0=3$: G0 probada si $N_{\mathrm{par}}\ge\lfloor x/2\rfloor+\binom{J+1}2+(E-x)^+$, o si $E\le\Lambda(3)$. El resto, abierto.
- $u_0=2$: G0 probada si $N_{\mathrm{par}}\ge\lfloor x/2\rfloor+\binom{J+1}2+E$, o si $E\le\Lambda(2)$. El resto, abierto.
- $u_0=1$: G0 probada si $E\le\Lambda(1)$, el largo de la fila libre más larga. El resto, abierto.
  El criterio falla en la $N$ de la sección 2.3.

## 9. Controles

Todos los programas son propios, salvo donde se indica. `reproducir.sh` rehace todos los registros.
Corrieron fuera de la cola: cada uno dura segundos o pocos minutos, con un núcleo.
`base.py` tiene un D′ propio con traza y dos variantes, los pisos con (O1) y (O2), y las geometrías.
Los registros con sufijo `_recorte` usan la variante del autor. Los demás usan la literal.

| Programa | Qué controla | Registros | Resultado |
|---|---|---|---|
| `cruce_autor.py` | D′ y pisos propios contra los del autor | `cruce_autor.log` | recorte: 0 diferencias en 3.235; literal: 3 |
| `control_A.py catalogo 10` | Teorema A, Proposiciones 1 y 3, Corolario 4 | `control_A_cat10*.log` | 21.181 casos, 323.152 valores de $u_0$, 0 fallas, ambas variantes |
| `control_A.py azar` | lo mismo, subconjuntos de $\mathrm{PG}(2,q)$, $q\le11$, hasta 45 puntos | `control_A_azar11*.log` | 4.000 casos, 0 fallas, ambas variantes |
| `control_A.py numerico` | lo mismo, datos numéricos con (1) y (2) | `control_A_num12*.log` | 28.444 casos, 0 fallas, ambas variantes |
| `control_A.py sinhip` | lo mismo, datos numéricos sin hipótesis | `control_A_sinhip13*.log` | 54.741 corridas terminadas (54.898 con recorte), 0 fallas |
| `control_cargos.py` | cada paso de la prueba de la Proposición 3, corrida por corrida | `control_cargos*.log` | 78.707 corridas (78.825 con recorte), 0 fallas |
| `control_105.py` | Lema 7 y Teorema 10.5′ | `control_105_*.log` | 4.735 casos, 0 fallas |
| `control_C.py azar`, `catalogo`, `corta`, `redes` | Teorema C con $u_0\ge4$, de punta a punta | `control_C_*.log` | 11.338 ideales correctos de 11.338 |
| `control_D.py larga`, `azar`, `catalogo` | Teorema C con $u_0\in\{2,3\}$ (Lema S) | `control_D_*.log` | 4.848 ideales correctos de 4.848 |
| `contra_102.py`, `contra_102_b.py` | contraejemplos a 10.2, código del autor | `contra_102.log`, `contra_102_b.log` | fallas confirmadas |
| `redes.py`, `redes_u0.py` | red de REV y criterio 9.1 con $u_0$ chico | `redes.log`, `redes_u0.log` | fallas confirmadas |
| `contra_109.py`, `familia_109.py` | contraejemplo a 10.9, código del autor y propio | `contra_109.log`, `contra_109_familia.log` | pérdida 14 contra 13 |
| `contra_109_orden.py`, `familia_orden.py` | 10.9 con todos los órdenes de ladrillos | `contra_109_orden.log`, `contra_109_orden_30.log`, `contra_109_orden_familia.log` | pérdida 43 contra 42 con todo orden |
| `contra_107.py`, `familia_107.py` | $N$ de masa 100: criterio 10.7 con el orden de DG y con la regla inversa; código del autor, propio y de REV | `contra_107.log`, `contra_107_familia.log` | 744 contra $Z=745$; con la regla inversa 759 e ideal correcto |
| `contra_107_orden.py` | $N$ de masa 216: criterio 10.7 con todos los órdenes; código del autor, propio y de REV | `contra_107_orden.log` | 3506 y 3505 contra $Z=3508$ |

`control_C.py` y `control_D.py` no miran D′ para decidir.
Comprueban (H1), (H3) y (H4), arman la pila con $c_j\le\varphi^\circ_j$ y verifican el ideal.
El ideal se verifica contra $h$ con el verificador de REV (`geo.py`, `pve.py`), en modo lectura.
En `control_C.py`: 8.696 instancias tienen $L_0-U$ no máxima, 331 tienen $a_0\le1$, 1.503 tienen etiquetas repetidas y 6.758 tienen $u_0\in\{4,5\}$.
Incluye las dos $N$ de REV de masas 102 y 103, donde el criterio 9.1 falla.
En `control_D.py`: 2.546 instancias tienen $\delta>0$ y 36 tienen $u_0=2$ y $E=x$.
Con la variante recorte se repitieron los modos principales: mismos conteos, 0 fallas.
Aviso: `control_A_num12_recorte.log` quedó vacío. Detuve `reproducir.sh` a mitad de esa corrida por orden de cierre.
La corrida completa anterior de ese modo dio 28.444 casos y 0 fallas. `reproducir.sh` lo rehace.
Los demás registros están completos.
En los datos numéricos, la pérdida supera $x-1$ muchas veces. La cota $W$ nunca falla.

## 10. Qué queda abierto

- El umbral justo de rectas pares para el criterio del Teorema 10.7 con el mejor orden. (H4) alcanza. (H1) y (H3) solas no.
- Construir o descartar el perfil de masa 262 de la sección 8.3.
- Una regla de orden que minimice la pérdida.
- G0 para la $N$ de masa 216 de la sección 8.3.
- G0 con $u_0=1$ cuando $E>\Lambda(1)$. La construcción por colas no alcanza. Tampoco con $u_0\in\{2,3\}$ y pocas rectas pares.
- G0 para la $N$ de masa 243 de la sección 2.3.
- $W\le\lfloor x/2\rfloor+\binom J2$ en espacios reales. Pide geometría.
- El contraejemplo mínimo a la Conjetura 10.9. Está entre 17 y 24 puntos.
