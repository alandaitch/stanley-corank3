# Revisión adversaria: colas de D′ (29-11)

Material: `RESULTADO_congelado.md` de esta carpeta (versión final del autor).
Fecha: 29 de noviembre de 2026. Trabajo entre 05:03 y 05:45 UTC.
Las rutas son relativas a esta carpeta.
Todos los programas `rv_*.py` son propios. No importan código del autor ni de REV.
El D′ propio sale de `continuacion-2026-11-27/informe.md`, secciones 2 y 4.
El vector $h$ sale por otra vía. Cuento los generadores de $N$ por tamaño: total menos subconjuntos de rango $\le2$.
Después paso de $f(M)$ a $h(M)$. No uso el numerador de la sección 6.7 ni el Lema 1 de PROPUESTA.
Único dato leído del autor: la lista de rectas del espacio de 76 puntos (`contra_109_orden.log`). Mi programa la verifica como espacio lineal.

## 1. Veredictos

| Enunciado | Veredicto |
|---|---|
| Teorema C (10.7 y 10.8 sin hipótesis sobre D′, $u_0\ge2$) | **probado** |
| Corolario C1 | **probado** (detalle menor fuera del enunciado: obs. 10) |
| Teorema A ($r_j\ge\varphi_j$, $A(u_0)\ge\Lambda(u_0)$, pérdida $\le W$) | **probado** |
| Proposición 1 (identidad de la pérdida) | **probado** |
| Proposición 3 ($W\le\lfloor x/2\rfloor+\binom{J+1}2$) | **probado** |
| Corolario 4 | **probado** |
| Corolario 5 | **probado** |
| Teorema 10.5′ | **probado** |
| Lema 0, Lema 1, Lema 7, Lema S (auxiliares) | **probado** |
| Contraejemplo a 10.2: 32 puntos | **confirmado**: $A(2)=22<25$ |
| Contraejemplo a 10.2: 83 puntos | **confirmado**: $A(1)=19<28$ en las 15 rectas máximas |
| Contraejemplo a 10.9: 24 puntos | **confirmado**: pérdida 14 contra $x-1=13$ (orden de rondas y regla 10.3) |
| Contraejemplo a 10.9 con todo orden: 76 puntos | **confirmado**: pérdida mínima 43 en los 12 órdenes, $x-1=42$ |
| Criterio de colas del 9.1 con $u_0=1$: masa 243 | **confirmado**: $A(1)=43<55=E$ con todo orden |
| Teorema 10.8 sin etiquetas, órdenes de DG: masa 100 | **confirmado**: $\sum_jv_j=744<745=Z$; regla inversa: 759 e ideal correcto |
| Criterio 10.7 con todo orden, masa 216 (extra) | **confirmado**: faltan 2 o 3 |
| Fila «Teorema 10.8 sin etiquetas, $x-1$ rectas pares, cualquier orden: abierto» | **resuelto: falso**. Construí la $N$ de masa 262 (obs. 13) |

No hallé ninguna falla en las pruebas. El único cambio de estado es la fila abierta de la sección 8.3.

## 2. Detalle de las pruebas

1. **Lema 0 y Lema 1 (P1 a P3).** Correctos.
   (P1): a la derecha del último perdedor nada cambia. La cola no se acorta.
   Lema 0.2: cada fila tiene a lo sumo un casillero. Las filas de largo $\ge j$ son $n-j$.
2. **Proposición 1.** Correcta y exacta. El término $j=1$ es cero por (O1): $U_1=r_1$.
   Cada término $c_j$ coincide con $(\mathrm{mid}_j+n_j-1)^+$ en los tres casos. Revisé la aritmética de cada caso.
   No depende del orden de los ladrillos ni de qué unidad del medio quita (O2).
3. **Teorema A.** Correcto. El único caso fino es (P3).
   Ahí la fila de largo $j<x$ es única. No tiene etiqueta $j$ porque $n_j=0$.
   Es libre final, o cuenta en $\omega_j$. En ambos casos $r_{j+1}\ge\varphi_{j+1}$.
   Las partes 2 a 4 salen de $\varphi$ no creciente y de $\Lambda(u)=\sum_j\min(\varphi_j,u)$.
   El alcance «sin (O2) es falso» se confirma: quitar siempre la unidad de más a la derecha viola $r_j\ge\varphi_j$ en 15.751 de 30.504 corridas (`rv_sinO2.py`).
   En el catálogo hasta 10 puntos esa violación no aparece.
4. **Proposición 3.** Correcta. Revisé estos puntos.
   - Paso 2: si $u_1<x$, entonces $f_p<x$ y hay a lo sumo $f_p+p\le x$ filas libres.
   - Paso 3, caso $f_i=x$: se deduce $f_p<x$; si no, $u_i=x=f_i$.
   - Paso 3: un largo $h$ ausente, retirado antes en la misma ronda, salió por una salida. El retiro regular de la ronda precede a las salidas.
   - Paso 4: cada cargo de salida a $h$ corresponde a la reserva nueva que crea esa salida. Son distintas.
   - Desde $t_0$, cada cargo retira una de las $A_{t_0}$ filas libres mayores que $h$. Las filas no vuelven a quedar libres.
   - Con $z=J+1$, la salida doble del nivel uno es la última. Antes de $t_0$ el nivel uno sigue activo.
   La prueba vale igual para las variantes literal y recorte.
5. **Corolario 4.** Correcto. En 2, el caso $u_0\ge g$ deja la suma de la cola vacía, porque $a_l\le g-l<0$.
   $\binom{g-u_0}2\le\binom{g-u_0+1}2$ cierra la cuenta.
6. **Corolario 5.** Correcto. Planos: en $\mathrm{PG}(2,q)$, $J=q-1$, $x=q^2$ y $\binom q2\le\lceil q^2/2\rceil-1$ para $q\ge2$.
7. **Lema 7.** Correcto en las cinco partes, también con $J=0$.
   En 2, $L_1$ no es traza de secante y no tiene unidades: las rectas de unidad tienen a lo sumo dos dobles.
8. **Teorema 10.5′.** Correcto. $u_0\ge r_1=\varphi_1$ da $\Lambda(u_0)=F$. El Lema 7.4 da $b_{\mathrm{mid}}\ge W+1$.
9. **Teorema C.** Correcto.
   - $S^\circ$ es simple y $L_0^\circ$ es máxima por (H3). Con $t=1$, (H3) obliga $a_0\ge1$: $L_0^\circ$ es recta.
   - $b(S^\circ)=N_{\mathrm{par}}+E+tx$: las rectas de $S'$ son las pares y las trazas. $L_0$ tiene unidades y no cuenta en $N_{\mathrm{par}}$.
   - $\delta=0$ si $u_0\ge4$: $E\le u_0\lfloor x/2\rfloor\le(u_0-2)x$.
   - Lema S: en la fase 1 cada resta saca un piso malo. En la fase 2, si $c_j-1$ es malo, $c_j\ge2$.
   - Caso $u_0=2$, $E=x$: $x$ es par y $\sum_j\rho_j\equiv x\pmod3$ excluye $x+1$.
   - La conclusión es una PVE toda gruesa que realiza $H_N$. Con $u_0\in\{2,3\}$ y $a_0=1$, $L_0$ puede no tener masa máxima en $N$. El enunciado no lo afirma.
10. **Corolario C1.** Correcto. En los tres casos $L_0$ tiene masa máxima en $N$. Así vale G0 también con terminal de masa máxima.
    Detalle fuera del enunciado: la frase «Si $x=1$ ... basta el Teorema 9.1» falla con $a_0=1$.
    Ahí $S'$ tiene dos puntos y no tiene rango tres, así que el Teorema 9.1 no aplica. (H1) ya pide $x\ge2$. El enunciado no se afecta.
11. **Comparación con DG.** La frase «DG ... omitía el término $\varepsilon x$» es justa: la cota de DG era válida pero más débil.

## 3. Contraejemplos

12. Todos los contraejemplos citados se reproducen con mi código (`rv_contra.py`, `rv_contra2.py` y sus `.log`).
    - 32 puntos: $K=6$, $x=26$, $b_{\mathrm{ext}}=b^2_{\mathrm{ext}}=25$, $B=49$, $C=26$, $A(2)=22$. Igual en 3 rectas máximas, 2 variantes y 3 órdenes. Con orden 7, déficit 16 con $u_0=2$.
    - 83 puntos: elegí cinco rectas sin tres concurrentes. Hay 15 rectas de 9 puntos. En todas: $x=74$, $b=127$, $b_{\mathrm{ext}}=28$, $b^2_{\mathrm{ext}}=0$, $A(1)=19$.
    - 24 puntos: cadenas, $U_j$ y $r_j$ idénticos a los del texto. Pérdida 14 con el orden de rondas y con la regla 10.3. Regla inversa: 8, que es el mínimo sobre todos los órdenes. $W=21$.
    - 76 puntos: pérdida entre 43 y 102 sobre 6 órdenes y 2 elecciones de (O2). El máximo 102 iguala a $W$: la cota pérdida $\le W$ del Teorema A se alcanza.
    - Masa 243: armé $N$ y comprobé que es espacio lineal. $A(1)=43$ y $\Lambda(1)=41$ con todo orden. A lo sumo 43 pisos tienen $U_j,U_{j-1}\ge1$: no depende del orden. Con $q=13$: $A(1)=55<78$.
    - Masa 100: armé otra $N$ con el mismo perfil, con mi propia elección de ternas y emparejamientos. $\sum_jv_j=744<745$ con el orden de rondas y la regla 10.3. Regla inversa: pérdida 16, suma 759, ideal correcto contra $h$.
    - Masa 216: armé $\mathrm{AG}(2,4)$ sobre $\mathrm{GF}(4)$. $E=656$, $Z=3508$. Suma 3506 o 3505 según el orden.
13. **Hallazgo: la fila abierta de la sección 8.3 es falsa** (`rv_262_construir.py`, `rv_262.log`, `rv_262_espacio.txt`).
    Construí la $N$ de masa 262 que el autor dejó sin armar.
    - $X$: una recta $M$ de 55 puntos y un conjunto $Z$ de 21.
    - 26 rectas de cinco puntos: una cuaterna de $Z$ y un punto de $M$. Las cuaternas no comparten pares.
    - 48 rectas de tres puntos: un par libre de $Z$ y un punto de $M$.
    - Dos bloques con un punto común de $Z$ reciben puntos distintos de $M$. Los demás pares son rectas de dos puntos: 961.
    - $L_0$ tiene 110 unidades y ningún doble. Las 961 rectas de dos puntos se reparten en 110 emparejamientos: son las secantes.
    El programa comprueba que $N$ es espacio lineal y que toda recta de unidad tiene masa $\le5$.
    Datos: $u_0=110$, $a_0=0$, $t=55$, $J=53$, $x=76$, $E=961$, $N_{\mathrm{par}}=75=x-1$, $Z=5141$.
    Valen (H1), (H3), $u_0\ge6$ y $x-1$ rectas pares: todas las hipótesis del Teorema 10.8 de DG salvo etiquetas.
    D′ da $(76,76,76,50,\dots)$, $(76,28,1)$, $(27)$. Con los 6 órdenes, las 2 elecciones de (O2) y las 2 variantes: $\sum_jv_j\le5140<5141$.
    La pérdida mínima es 76. Así el Teorema 10.8 sin etiquetas es falso con cualquier orden de ladrillos.
    Esto no dice nada de G0 ni de Stanley para esa $N$. El Teorema C no aplica: (H4) pide muchas más rectas pares.
    Dos semillas distintas arman el espacio al primer intento.
14. **Observación sobre 10.9 con orden libre.** En el catálogo hay un espacio de 10 puntos donde un orden pierde 5 y $x-1=4$.
    Es $\{0,2,7\},\{0,4,8\},\{0,5,6\},\{1,2,6,8,9\},\{3,4,5,7,9\}$, con el ladrillo de la cadena $(1)$ primero.
    Con el orden de rondas o la regla 10.3 pierde 2. La frase «el mínimo está entre 17 y 24 puntos» vale sólo para el orden de DG. Conviene decirlo.
15. La sección 1 dice que las variantes literal y recorte difieren en 3 de 3.235 corridas. Mis corridas no hallaron diferencias de cadenas en el catálogo hasta 10 puntos. No lo pude cotejar. No afecta ningún enunciado.

## 4. Controles propios

| Programa | Qué controla | Resultado |
|---|---|---|
| `rv_core.py` | D′ literal y recorte, pisos con (O1), (O2) y orden libre, medidas, chequeo de Lema 0, Teorema A, Proposiciones 1 y 3, Corolario 4 | núcleo |
| `rv_geo.py` | espacios, $h$ por conteo de generadores, ideal de una pila, cierre, pureza y conteo | núcleo |
| `rv_pesos.py` | $N$ bajo (H1), Lema S como en la prueba, pila del Teorema C, ideal contra $h$ | núcleo |
| `rv_cat.py` (`rv_cat10.log`) | catálogo hasta 10 puntos, toda recta máxima, todos los órdenes y dos (O2) | 138.148 corridas, 0 fallas; 4.936 ideales finos correctos |
| `rv_azar.py` (`rv_azar_*.log`) | lo mismo en subconjuntos de $\mathrm{PG}(2,q)$ hasta 70 puntos, con y sin puntos virtuales; redes; planos; datos numéricos con la identidad de pares | 55.272 + 968 + 42.740 corridas, 0 fallas; máximo de $W$ menos la cota: $-1$ |
| `rv_Wchica.py` | evidencia del autor: $W\le\lfloor x/2\rfloor+\binom J2$ en espacios reales | 174.836 casos, 0 violaciones |
| `rv_sinO2.py` | alcance del Teorema A sin (O2) | 15.751 violaciones de 30.504 |
| `rv_105.py` | Teorema 10.5′ | 76.456 casos, 0 fallas |
| `rv_lemaS.py` | Lema S y capacidad de treses con datos numéricos | 200.000 y 182.904 casos, 0 fallas |
| `rv_teoC.py` (`rv_teoC_s2.log`) | Teorema C de punta a punta, $S'$ en $\mathrm{PG}(2,q)$ | 2.793 instancias con hipótesis (352 en consola + 2.441), ideales correctos |
| `rv_teoC2.py` (`rv_teoC2_s2.log`) | casos borde: $J=0$, $\delta>0$, $u_0=2$ con $E=x$ | 12.627 instancias (2.625 + 10.002), ideales correctos; 1.879 con $u_0=2$, $E=x$ |
| `rv_teoC3.py` (`rv_teoC3_s2.log`) | muchas rectas de 3 y 4 puntos, $W^\circ>0$, $\delta>0$ | 7.613 instancias (3.728 + 3.885), ideales correctos |
| `rv_teoC_redes.py` (`rv_teoC_redes.log`) | redes de $\mathrm{AG}(2,q)$, $q\in\{5,7\}$, $u_0$ de 2 a 7, incluidas las $N$ de REV | 120 de 120 correctas |
| `rv_C1.py` (`rv_C1_s4.log`) | Corolario C1 en sus bordes: (H3) y (H4) salen solas | 5.404 instancias, 0 hipótesis falsas, ideales correctos; 2.043 en el borde exacto |
| `rv_negativo.py` | control negativo del verificador | 226 pilas alteradas, 226 rechazadas |
| `rv_contra.py`, `rv_contra2.py` (`.log`) | contraejemplos del autor | todos confirmados |
| `rv_262.py`, `rv_262_construir.py` (`rv_262.log`, `rv_262_espacio.txt`) | perfil de masa 262 y su construcción | criterio 10.7 falla con todo orden |

Cada corrida usó un núcleo, menos de 3 minutos y poca memoria. No quedan procesos corriendo.
No modifiqué archivos fuera de esta carpeta.
