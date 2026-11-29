# Dos capas: el perfil a medias y los ladrillos

Fecha: 29 de noviembre de 2026.
Carpeta: `avances-2026-11-29/dos-capas/`.
`PU` abrevia `avances-2026-11-28/pesos-uno-y-dos`. `DG` abrevia `avances-2026-11-28/dprima-grueso`.
`MA` abrevia `avances-2026-11-28/m-arriba`. `EST` abrevia `avances-2026-11-28/estrategia`.
`INF` abrevia `continuacion-2026-11-27/informe.md`.

## 0. Resumen

**No probé el teorema completo.** La conjetura de Stanley con pesos uno y dos sigue abierta.
Probé la terminación del núcleo de un algoritmo de dos capas. Falta probar su último paso en general.
Lo probé en una familia nueva: todas las unidades en una recta, en cantidad al menos $7|D|+4$ (Teorema W).
La sección 14 compara con el D′ bicolor de `MA`. Allí está la desigualdad que falta.

| Enunciado | Estado |
|---|---|
| Lema A: un piso grueso equivale a dos pasos finos con una capa oculta | Probado. |
| Lema M: movimiento general entre dos pisos (pérdidas, borrado, fusiones) | Probado. Control: 8.000 sistemas al azar. |
| Teorema C: un sistema de ladrillos con nacimientos da una PVE | Probado. |
| Proposición V1: D′ sobre el perfil a medias termina si vale la holgura (V-b) | Probado. Usa el Lema 9.2′ de `PU`. |
| Proposición V1.1: con las unidades en la recta terminal, (V-b) vale siempre | Probado. Control: 700 de 700. |
| Teorema V: si el Algoritmo V completa, su pila realiza $H_N$ | Probado. Cada salida pasó el verificador contra $h$. |
| Teorema W: todas las unidades en una recta, con $u_0\ge7\lvert D\rvert+4$ | Probado. Familia nueva para $x\ge9$. Control: 160 de 160. |
| Proposición X: exterior cualquiera y $u_0$ sobre un umbral calculable | Probado. En parte ya conocido. Control: 90 de 90. |
| El Algoritmo V completa en todo perfil | **Falso.** Completa en 3.382 de 3.391 perfiles con $b'<0$ y en 710 de 750 al azar. |
| Algoritmo V con la regla "otra terminal" de `MA` | Evidencia. Completa en los 3.391 perfiles con $b'<0$ (sección 14.4). |
| El perfil a medias y V1 prueban la terminación del D′ bicolor de `MA` | **Abierto.** Prueban la parte de filas de una variante fundida. Falta la arena (sección 14.2). |
| Con una unidad: rigidez, cadena impar única, holgura exacta $E_1$ | Probado (sección 14.3). |
| Con una unidad: enunciado (E), D′ par sobre el tablero perforado | **Abierto.** Falta la desigualdad (E*) de la sección 14.3. Evidencia: 1.560 de 1.560. |
| Los dos contraejemplos a las pistas | Resueltos por ladrillos y por el Algoritmo V. Ideales verificados. |
| "La capa gruesa es una pila de $N_0$" como regla del patrón DC | **Falso.** Grilla $2\times3$ con dos unidades, $n=14$. |
| Cadenas sin nacimientos, y ladrillos con nacimientos, como modelos universales | **Falso.** Fallan en pocos perfiles. |
| Conjeturas DC e INV: un piso fino por unidad exterior, toda recta terminal | Evidencia. MILP y ladrillos, sin fallas del patrón. |

Ideas nuevas:
1. **Perfil a medias.** La capa gruesa no sigue la geometría de los dobles. Sigue las masas partidas por dos: $p_L=\lfloor w_L/2\rfloor$.
   Dos unidades de una recta valen un doble. La desigualdad D3 de `DG` es la desigualdad (1) de `INF` para ese perfil.
   Así los Lemas 2 y 3 de `INF` se aplican tal cual a la capa gruesa.
2. **Lema M.** El anidamiento de D′, de las pistas y de las cadenas de Young sale de una sola regla de movimiento.
   Un piso grueso admite pérdidas de una celda. Las partes de tamaño $\le3$ son libres.
3. **Algoritmo V.** Abajo van a lo sumo dos pisos finos de partes chicas. Arriba va el D′ a medias dilatado, con marcas y bolsillos.
   No usa programa entero grande. Resuelve perfiles con $n=70$ en un segundo.

## 1. Marco

$N$ tiene rango tres y pesos en $\{1,2\}$. $n$ es la masa total. $L_0$ es la recta terminal, de masa $K$. $H=n-K$.
$X$ es el conjunto de dobles fuera de $L_0$, con $x=|X|$. $U_e$ es el conjunto de unidades fuera de $L_0$, con $f_e=|U_e|$.
$L_0$ tiene $a_0$ dobles y $u_0$ unidades. Escribimos $N_0=N-U_e$.
$\Lambda_l$ cuenta las rectas distintas de $L_0$ con masa al menos $l$. $\Phi_c=\sum_{L\ne L_0}(w_L-c)^+$.
$\tau(2m)=m(m-1)$, $\tau(2m+1)=m^2$ y $T=\sum_{L\ne L_0}\tau(w_L)$, como en `DG`.

Una PVE es una lista de pisos $(\tau_s,\pi_s)$, $s=1,\dots,k$, con $\tau_s\in\{1,2\}$ (`EST/PROPUESTA.md`, sección 1).
$c_s=\tau_1+\dots+\tau_s$ y $W_s=n-c_s$. $\pi_s$ es una composición de $W_s$ con al menos dos partes. $W_k=K$.
*Ventanas:* cada corte $l'$ de $\pi_{s+1}$ tiene un corte $l$ de $\pi_s$ con $l'\le l\le l'+\tau_{s+1}$.
*Conteo* (Lema 7.1 de `PU`): la PVE realiza $H_N$ si y sólo si
$$x_c+y_c+y_{c-1}=\Lambda_{c+1}\qquad(c\ge2).\tag{7.1}$$
$x_c$ e $y_c$ cuentan partes de tamaño $c$ en pisos finos y gruesos.
$A_T$ es el área gruesa: la suma de los totales de los pisos gruesos.
El *presupuesto fino* es $B=T-A_T$. El Lema B de `DG` dice $\sum_c\lfloor c/2\rfloor x_c=B$.

Patrones de espesores, todos con los finos abajo salvo INV:
- **M↑**: $f\in\{0,1,2\}$ pisos finos y $g=(H-f)/2$ gruesos (`DG`, sección 4).
- **DC**: $f_e$ pisos finos abajo y $x$ gruesos arriba. Es una pila virtual que borra primero las unidades.
- **INV**: $x$ gruesos abajo y $f_e$ finos arriba.

## 2. Lema A: el piso oculto

**Lema A.** Sean $\pi$ una composición de $W$ y $\pi''$ una de $W-2$. Son equivalentes:
- (a) cada corte $l''$ de $\pi''$ tiene un corte $l$ de $\pi$ con $l''\le l\le l''+2$;
- (b) existe una composición $\pi'$ de $W-1$ con ventanas finas de $\pi$ a $\pi'$ y de $\pi'$ a $\pi''$.

**Probado.**

*Prueba.* (b) da (a) al componer las dos ventanas.
Supongamos (a). Para cada corte $l''$ elegimos un corte $l(l'')$ de $\pi$ en $[l'',l''+2]$.
Ponemos $m(l'')=l''$ si $l(l'')\le l''+1$. Ponemos $m(l'')=l''+1$ si $l(l'')=l''+2$.
Vale $1\le m\le W-2$, porque $l''\le W-3$. Los valores $m$ son los cortes de $\pi'$.
Cada $l''$ tiene a $m(l'')$ en $[l'',l''+1]$. Cada $m$ tiene a $l(l'')$ en $[m,m+1]$. $\square$

*Lectura.* Una PVE con espesores uno y dos es una pila fina de $H$ capas con algunas capas ocultas.
Sólo las capas visibles entran en (7.1). Una parte visible gruesa de tamaño $c$ cubre los niveles $c$ y $c+1$.

## 3. Lema M: movimiento general

**Lema M.** Sea $\pi$ una composición de $W$ y sea $\tau\ge1$. Hacemos tres pasos.
1. *Pérdidas.* Cada parte $P$ elige $\delta_P$ con $0\le\delta_P\le\min(\tau,|P|)$.
   Cambiamos $P$ por una parte de tamaño $|P|-\delta_P$ seguida de $\delta_P$ *celdas*. Una celda es una parte de tamaño uno.
   Si $\delta_P=|P|$, sólo quedan las celdas. Llamamos $\mathcal Q$ al resultado.
2. *Borrado.* Sea $\mathcal U$ un conjunto de partes de tamaño uno de $\mathcal Q$ que contiene todas las celdas del paso 1.
   Suponemos $|\mathcal U|\ge\tau$. Borramos los $\tau$ elementos de $\mathcal U$ de más a la derecha.
3. *Fusiones.* Fundimos grupos de partes vecinas, a elección.

Sea $\pi'$ el resultado. Es una composición de $W-\tau$.
Entonces cada corte $l'$ de $\pi'$ tiene un corte $l$ de $\pi$ con $l'\le l\le l'+\tau$. **Probado.**

*Prueba.* La parte $P_i$ de $\pi$ ocupa $(u_i,v_i]$. Los cortes de $\mathcal Q$ son de dos clases.
Unos son cortes de $\pi$. Los otros son $v_i-j$ con $1\le j\le\delta_i$ y $v_i-j>u_i$.
Sea $\mathcal Q'$ el resultado del borrado. Un corte de $\mathcal Q'$ es el extremo izquierdo de una parte $R$ que sobrevive.
Su posición es $c-D$. Aquí $c$ es la posición de $R$ en $\mathcal Q$ y $D$ cuenta los borrados a su izquierda. Vale $0\le D\le\tau$.

*Caso 1:* $c$ es corte de $\pi$. Entonces $l=c$ sirve, porque $c-D\le c\le c-D+\tau$.

*Caso 2:* $c=v_i-j$ no es corte de $\pi$. Entonces $R$ es una celda de $P_i$ y pertenece a $\mathcal U$.
$R$ sobrevive y se borran los elementos de $\mathcal U$ de más a la derecha. Entonces todo borrado está a la derecha de $R$. Así $D=0$.
Si $P_i$ fuera la última parte de $\pi$, sus $\delta_i\le\tau$ celdas serían los últimos elementos de $\mathcal U$. Se borrarían todas, y también $R$.
Entonces $P_i$ no es la última parte, y $v_i$ es un corte de $\pi$. Vale $c\le v_i=c+j\le c+\tau$.

Las fusiones sólo quitan cortes. $\square$

**Consecuencias.**
- *Ladrillos.* Un ladrillo puede perder hasta $\tau$ celdas por paso. No importa cuántos ladrillos pierden a la vez.
- *Partes chicas libres.* Una parte de tamaño $\le\tau+1$ se deshace entera en partes de tamaño uno.
  Las celdas vecinas se reagrupan como se quiera después del borrado.
- *Rodadura.* Un ladrillo pierde $r$ celdas a su derecha y se funde con $r$ celdas de su izquierda. Queda igual y corrido $r$ lugares.
  Así las celdas libres cruzan un ladrillo, a razón de $\tau$ menos su pérdida por paso.
- *Nacimientos.* Un ladrillo nuevo nace al fundir celdas vecinas.
- *Casos previos.* El paso de piso de `INF` (sección 4), el Lema P de `DG` y los pasos 2 a 4 del Teorema P de `MA`
  son instancias del Lema M.

*Control* (`control_ladrillos.py`, `control_ladrillos_1.log`, `control_ladrillos_2.log`).
8.000 sistemas al azar con espesores mixtos, nacimientos y pérdidas hasta $\tau$. Las ventanas valieron en todos.

## 4. Sistemas de ladrillos y Teorema C

Fijamos los espesores $\tau_1,\dots,\tau_k$ con suma $H$. $T(s)$ cuenta los pisos gruesos entre $1$ y $s$.

**Definición.** Un *ladrillo* es $B=(\beta;\ell_1\ge\ell_2\ge\dots\ge\ell_r)$ con $r\ge1$ y $1\le\beta\le\ell_r\le k$.
$\beta$ es su piso de nacimiento. Un valor $s<k$ aparece a lo sumo $\tau_{s+1}$ veces entre sus etiquetas.
En el piso $s$ ponemos $b_B(s)=1+\#\{i:\ell_i\ge s\}$. El ladrillo está *vivo* si $\beta\le s\le\ell_1$.
Un *sistema de ladrillos* es una familia finita de ladrillos con tres condiciones.
- (S1) *Caben.* Para cada piso $s$: $\sum_{B:\ell_1\ge s}b_B(s)\le W_s$. La suma incluye los ladrillos sin nacer.
- (S2) *Dos partes.* Para cada piso $s$: $\sum_{B\text{ vivo en }s}(b_B(s)-1)\le W_s-2$.
- (S3) *Conteo.* Para cada $i\ge2$:
  $$\sum_B(\ell_i-\beta+1)+\sum_B\big(T(\ell_{i-1})-T(\beta-1)\big)=\Phi_{i+1}.$$
  Para $i=1$: $\sum_B(\ell_1-\beta+1)+\sum_{s\text{ grueso}}\big(W_s-\sum_{B\text{ vivo en }s}(b_B(s)-1)\big)=\Phi_2$.
  Los términos con una etiqueta inexistente valen cero.

**Teorema C.** Un sistema de ladrillos da una PVE con esos espesores que realiza $H_N$.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**

*Prueba.* *Piso 1.* Listamos los ladrillos en cualquier orden.
Un ladrillo nacido es una parte de tamaño $b_B(1)$. Uno sin nacer es una corrida de $b_B(\beta)$ celdas reservadas.
Completamos con celdas libres hasta $W_1$. Esto cabe por (S1), porque $b_B(\beta)=b_B(1)$ si $\beta>1$.

*Paso de $s$ a $s+1$.* Usamos el Lema M con $\tau=\tau_{s+1}$.
Un ladrillo vivo pierde $\delta=b_B(s)-b_B(s+1)=\#\{i:\ell_i=s\}\le\tau_{s+1}$. Un ladrillo que muere pasa a ser una celda libre.
$\mathcal U$ es el conjunto de celdas libres. Las celdas reservadas quedan fuera.
Tras las pérdidas hay $W_s-\sum_{B:\ell_1\ge s+1}b_B(s+1)\ge\tau_{s+1}$ celdas libres, por (S1) en $s+1$.
Borramos las $\tau_{s+1}$ de más a la derecha. Si $\beta=s+1$, fundimos la corrida reservada en una parte.
El Lema M da las ventanas. (S2) da dos partes en cada piso. El último total es $W_k=K$.

*Conteo.* Las partes de tamaño $\ge2$ son los ladrillos vivos. $B$ mide al menos $i+1$ en los pisos $\beta,\dots,\ell_i$.
(S3) dice: (partes finas $\ge c$) + (gruesas $\ge c$) + (gruesas $\ge c-1$) $=\Phi_c$, para todo $c=i+1\ge2$.
Restar dos valores seguidos de $c$ da (7.1). El Lema 1 de `EST/PROPUESTA.md` termina. $\square$

**Tablero.** (S1) vale si cada etiqueta ocupa una fila propia de longitud suficiente, y la primera ocupa dos.
Las filas son: $\tau_{s+1}$ filas de longitud $s$ para $s<k$, y $K$ filas de longitud $k$.
Con todos los pisos finos es el tablero de D′. Con todos gruesos es el tablero doblado.
D′, D′ dilatado, las pistas de `MA` y las cadenas de Young de `DG` son sistemas de ladrillos.

**Programa.** `ladrillos.py` plantea (S1), (S2) y (S3) como programa entero chico. `disponer` arma los pisos como en la prueba.
Cada pila se verifica aparte: ventanas, cierre, pureza y función de Hilbert.

## 5. El perfil a medias

En esta sección $L_0$ tiene masa máxima. Sea $f\le2$ con $f\equiv H\pmod 2$ y $g=(H-f)/2$.

**Definición.** El *perfil a medias* asigna a cada recta $L\ne L_0$ el tamaño fino $p_L=\lfloor w_L/2\rfloor$.
El *tablero fino* tiene $K_f=\lfloor K/2\rfloor$ filas de longitud $g$ y una fila de cada longitud $1,\dots,g-1$.
$$R^v_i=\sum_{L\ne L_0}(p_L-1-i)^+,\qquad \beta^v_i=\#\{L:p_L\ge i+2\},\qquad J_f=\max_Lp_L-2,$$
$$b^v=K_fg+\binom g2-\sum_{L:\,p_L\ge2}\Big(\binom{p_L}2-1\Big).$$

*Lectura.* Una recta de masa par $2p$ pide las partes gruesas $2p-2,\dots,4,2$ (Proposición 9.1 de `PU`).
Son los ladrillos finos $p-1,\dots,2,1$ dilatados.
Una recta de masa impar $2p+1$ pide $2p-1,\dots,5,3,1$. Son los mismos ladrillos finos con una celda más, y un uno final.
El perfil a medias no mira qué puntos son dobles. Sólo mira las masas.
Si todas las unidades están en $L_0$, entonces $p_L$ es la cantidad de dobles de $L$.
El tablero fino tiene entonces $a_0+\lfloor u_0/2\rfloor$ filas completas. Los pares de unidades de $L_0$ son filas.

**Proposición V1.** Supongamos $J_f\ge1$ y
- (V-a) $J_f<g$;
- (V-b) $b^v\ge\lfloor g/2\rfloor+\binom{J_f}2+J_f-1$.

Entonces D′ (`INF`, sección 2) sobre el tablero fino, con necesidades $R^v_i$, termina.
Sus etiquetas decrecen estrictamente en cada cadena, salvo empates en $g$. El nivel $i$ suma $R^v_i$.
Cada etiqueta tiene una fila propia suficiente, dos para el nivel uno.
(V-a) vale siempre si $f\le1$. **Probado.** La prueba usa el Lema 9.2′ de `PU`, cuya revisión externa está pendiente.

*Prueba.* Aplicamos el Lema 9.2′ de `PU` al perfil numérico $(K_f+g,\ K_f,\ \{p_L\})$. Hay que ver sus tres hipótesis.

(H1) pide $J_f<g$ y $K_f\ge J_f+2$. Lo primero es (V-a).
Como $K\ge w_L$ para toda recta, vale $\lfloor K/2\rfloor\ge\lfloor w_L/2\rfloor$. Entonces $K_f\ge J_f+2$.
Si $f\le1$: una recta corta a $L_0$ en a lo sumo una clase, de peso $\le2$. Tiene masa $\ge w_L-2$ fuera de $L_0$.
Así $w_L-2\le H$, y $p_L-1\le\lfloor H/2\rfloor=g$. Entonces $J_f+1\le g$.

(H2) Fijamos $i\ge1$ y las $B=\beta^v_i$ rectas con $w_L\ge2i+4$.
Una clase exterior de peso $a$ en $v$ de ellas se cuenta $v$ veces. El exceso es $a(v-1)\le2\binom v2$.
Dos rectas comparten a lo sumo una clase. Entonces $\sum(w_L-2)\le H+2\binom B2$. Luego
$$R^v_i=\sum\Big(\Big\lfloor\frac{w_L}2\Big\rfloor-1-i\Big)\le\frac{\sum(w_L-2)-2iB}2\le\frac H2+\binom B2-iB.$$
El lado izquierdo es entero. Entonces $R^v_i-\lfloor H/2\rfloor\le\binom B2-iB$.
Es la desigualdad (1) de `INF` para el perfil a medias. También es D3 de `DG` con índice $2i+1$.
Como $g\ge\lfloor H/2\rfloor-1$, vale $R^v_i-g\le\binom B2-iB+1<B+(i+1)\binom B2$. Eso es (H2).

(H3) es (V-b), por la definición de $b'$ en el Lema 9.2′. $\square$

**Proposición V1.1 (unidades en la recta terminal).** Supongamos que todas las unidades están en $L_0$.
Sea $L_0$ de masa máxima y $J_f\ge1$. Entonces (V-a) y (V-b) valen con $f=0$. **Probado.**
No se pide nada sobre $a_0$. Con $a_0\le1$ los sistemas de pistas de `MA` pueden no existir.

*Prueba.* Aquí $H=2x$, $g=x$ y $p_L=d_L$, la cantidad de dobles de $L$. Sea $J=J_f$.
Sea $L_1\ne L_0$ con $J+2$ dobles. A lo sumo uno está en $L_0$. Entonces $x\ge J+1$, que es (V-a).
Sea $\ell_2$ la cantidad de rectas $L\ne L_0$ con $d_L\ge2$.
Contamos los pares de dobles no contenidos en $L_0$: $\sum_{L\ne L_0}\binom{d_L}2=\binom x2+a_0x$.
Con $K_f=a_0+\lfloor u_0/2\rfloor$ resulta $b^v=\lfloor u_0/2\rfloor\,x+\ell_2$.
*Rectas.* Si $a_0\ge1$, los pares (doble de $L_0$ fuera de $L_1$, doble de $L_1$ fuera de $L_0$) dan rectas distintas con dos dobles.
Sumando $L_1$: $\ell_2\ge(a_0-1)(J+1)+1$. Además $K\ge w(L_1)\ge2J+4$ da $K_f\ge J+2$.

*Caso $u_0\ge2$ y $a_0\ge1$.* $b^v\ge(K_f-1)(J+1)+1+\lfloor u_0/2\rfloor(x-J-1)\ge(J+1)^2+x-J$.
*Caso $u_0\ge2$ y $a_0=0$.* $\lfloor u_0/2\rfloor=K_f\ge J+2$. Entonces $b^v\ge(J+2)x+1\ge x+(J+1)^2+1$.
En los dos casos $b^v\ge\lfloor x/2\rfloor+\binom J2+J-1$.
*Caso $u_0\le1$.* Entonces $a_0=K_f\ge J+2\ge3$. Los dobles forman un espacio lineal de rango tres.
Sus rectas son $L_0\cap D$ y las $\ell_2$ contadas. Como en el Lema 1 de `INF`, hay al menos tantas rectas como puntos: $\ell_2+1\ge a_0+x$.
También $\ell_2\ge(J+1)^2+1$. Promediando, $\ell_2\ge x/2+(J^2+3J+3)/2\ge\lfloor x/2\rfloor+\binom J2+J-1$. $\square$

**Observación (de dónde sale la holgura).** Vale
$$b^v=\Lambda_4+\tfrac12\Big(\sum_{w_L\text{ impar}}\Big\lfloor\frac{w_L}2\Big\rfloor-B-(K\bmod2)\,g\Big).$$
Sale de $A_T=2\big(K_fg+\binom g2\big)+(K\bmod2)g$, $\tau(2p)=2\binom p2$ y $\tau(2p+1)=2\binom p2+p$.
La holgura fina cuenta las partes gruesas de tamaño dos y tres, no las unidades sueltas.
Eso corrige la lectura de `DG` (sección 9.3): el papel de $b$ lo cumplen las partes chicas.

**Medida** (`criterio_v.py`, `criterio_v.log`). Catálogo de 7 a 9 puntos, todos los pesos, recta terminal de masa máxima: 5.985 perfiles.
(V-a) y (V-b) valen con algún $f\le2$ en 3.388 de los 3.391 perfiles con $b'<0$.
Con $f\le6$ valen en 5.962 de 5.985. Para $f\ge3$ la medida sólo mira (H1) y (H3).

**Control** (`control_v1.py`, `control_v1.log`). Casos con (V-a) y (V-b): 3.778 del catálogo y 2.278 al azar con hasta 40 puntos.
D′ terminó en los 6.056. Las etiquetas y las sumas por nivel son las del enunciado.

## 6. Algoritmo V

**Entrada.** El perfil $(n,K,\text{masas})$ con $L_0$ de masa máxima. Un número $f$ de pisos finos. Un *recorte*: hasta dos rectas.

**Paso 0 (recorte).** Una recta recortada de masa $w$ paga su nivel $w-1$ con una parte fina de tamaño $w-1$ en el piso $f$.
La capa gruesa la ve con masa $w-1$. Llamamos perfil recortado al resultado. Los pasos siguientes usan sus masas $w'$.
Ponemos $E_c=\#\{w'\text{ par}\ge2c+2\}$, $O_c=\#\{w'\text{ impar}\ge2c+3\}$ y $B'=\sum\tau(w')-A_T$.

**Paso 1 (D′ a medias).** Corremos D′ sobre el perfil a medias. Cada cadena es un ladrillo fino.
Su tamaño en el piso grueso $j$ es $c_B(j)=1+\#\{\text{etiquetas}\ge j\}$.

**Paso 2 (marcas).** Un ladrillo fino de tamaño $c\ge2$ es un ladrillo grueso de tamaño $2c$, o $2c+1$ si lleva *marca*.
Una *meseta* es una corrida de pisos donde el ladrillo tiene el mismo tamaño fino.
Las marcas de una meseta forman un prefijo. Si una meseta queda entera marcada, la meseta siguiente empieza marcada.
Marcamos $O_c$ incidencias de tamaño fino $c$. Elegimos primero los pisos con resto impar de celdas.
$T_B(j)=2c_B(j)+\text{marca}$ es el tamaño grueso.

**Paso 3 (pisos gruesos).** El piso grueso 1 lleva los ladrillos en un orden fijo y después las celdas libres.
El paso de $j$ a $j+1$ sigue el Lema M con $\tau=2$:
- un ladrillo pierde $T_B(j)-T_B(j+1)\le2$ celdas a su derecha;
- un ladrillo rueda: pasa a su derecha celdas de su izquierda, hasta completar dos con su pérdida;
- un ladrillo que baja a tamaño fino uno pierde dos celdas; su resto, de tamaño dos o tres, queda un piso como *parte forzada*;
- las partes chicas se deshacen en celdas;
- se borran las dos celdas de más a la derecha.

Un *bolsillo* es una corrida de celdas entre ladrillos. La *cola* es el último bolsillo.

**Paso 4 (partes chicas).** Un programa entero chico reparte:
- $m_{s,c}$ partes finas de tamaño $c\in\{2,3,4\}$ en el piso fino $s$;
- treses y doses en cada bolsillo; el resto del bolsillo son unos;
- un dos forzado puede tomar una celda vecina y pasar a tres.

Sus ecuaciones, con $x_c=\sum_sm_{s,c}$:
$$x_2+x_3+2x_4=B',\qquad y_3=O_1-x_4,\qquad y_2=E_1+x_4-x_3 .$$
Sus cotas: el área de cada piso fino y de cada bolsillo.
Una parte fina de tamaño $\ge3$ en el piso $s<f$ pide encima una parte de tamaño al menos uno menor.
Una parte recortada de tamaño $m\ge5$ pide en el piso grueso 1 un ladrillo de tamaño $\ge m-2$, o un tres si $m=5$.

**Paso 5 (pisos finos).** Se arman de arriba hacia abajo.
Bajo un piso ya armado, una búsqueda ordena el multiconjunto del piso inferior con un corte en cada ventana.

**Salida.** La lista de pisos. `resolver_v` prueba $f=H\bmod2,\ H\bmod2+2,\dots$ y los recortes candidatos.

**Teorema V (corrección).** Si los pasos 0 a 5 terminan, la salida es una PVE que realiza $H_N$.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**

*Prueba.* *Ventanas.* Entre pisos gruesos vale el Lema M.
Las marcas dan pérdidas entre cero y dos. En una meseta la marca sólo se apaga: pérdida uno.
En una caída de tamaño fino la pérdida es $2+\varepsilon-\varepsilon'$. La regla de continuación da $\varepsilon'\ge\varepsilon$.
Un ladrillo que rueda pierde a lo sumo dos celdas y se funde con celdas vecinas. Las partes chicas miden $\le3$ y se deshacen.
Las dos celdas borradas son las de más a la derecha. Los bolsillos se parten por fusión de celdas.
En los pisos finos y en la interfaz, el paso 5 exige un corte inferior en cada ventana.

*Conteo.* D′ da $\beta^v_{c-1}=E_c+O_c$ incidencias de tamaño fino $c\ge2$. Con las marcas, $y_{2c}=E_c$ e $y_{2c+1}=O_c$.
Entonces $y_m+y_{m-1}=\Lambda'_{m+1}$ para $m\ge5$, con $\Lambda'$ del perfil recortado.
Para $m=4$ y $m=3$, (7.1) son las dos ecuaciones del paso 4.
Para $m=2$: las celdas gruesas suman $A_T=\sum\tau(w')-B'$. El perfil todo grueso tiene $O_1$ treses, $E_1$ doses y $O_0$ unos.
Despejando, los unos gruesos son $y_1=O_0-x_2+x_3-x_4=\Lambda'_3-x_2-y_2$. Eso es (7.1) con $c=2$.
Una recta recortada cambia $\Lambda_l$ sólo en $l=w$. Lo paga su parte fina de tamaño $w-1$.
Así (7.1) vale para $N$. El Lema 1 de `EST/PROPUESTA.md` termina. $\square$

**Lema V2 (las marcas existen en cantidad).** Para cada $c\ge2$ hay un marcado por prefijos con $O_c$ marcas. **Probado.**

*Prueba.* Bajamos desde el tamaño mayor. Hay $E_c+O_c\ge O_c$ incidencias de tamaño $c$.
Las marcas forzadas en el tamaño $c$ son a lo sumo las mesetas enteras marcadas del tamaño $c+1$.
Son a lo sumo $O_{c+1}\le O_c$. $\square$

**Qué está probado de la terminación.**

| Paso | Estado |
|---|---|
| 1. D′ a medias | Probado bajo (V-a) y (V-b), sin recorte. Probado sin hipótesis numérica si las unidades están en $L_0$. |
| 2. Marcas | Probado en cantidad. Que quepan en cada piso lo controla el programa. No falló nunca. |
| 3. Pisos gruesos | Probado: es el Lema M. Pide dos celdas en la cola; si no, el programa arma sin rodar. |
| 4. Partes chicas | **Abierto.** Es el único paso que falla en las pruebas. |
| 5. Pisos finos | Abierto. Falló una vez en el catálogo. |

## 7. Teoremas W y X: muchas unidades en la recta terminal

Son familias donde todos los pasos se prueban. $D$ es el conjunto de dobles y $d_L$ cuenta los dobles de la recta $L$.

**Teorema W.** Sea $N$ de rango tres con pesos en $\{1,2\}$. Supongamos que todas las unidades están en una recta $L_0$.
Sea $a_0=|L_0\cap D|$ y sea $u_0$ la cantidad de unidades.
- (a) Si $D$ tiene rango tres, $a_0\ge d_L$ para toda recta $L\ne L_0$ y $u_0\ge4|D|+1$, el vector $h$ de $N^*$ es una O-sucesión pura.
- (b) Si $u_0\ge7|D|+4$, el vector $h$ de $N^*$ es una O-sucesión pura. No hay condición sobre los dobles.

**Probado.** La parte (a) usa sólo `INF`. La parte (b) usa el Lema 9.2′ de `PU`, cuya revisión externa está pendiente.
Las rectas por una unidad pueden llevar muchos dobles.

*Prueba.* Sea $x=|D|-a_0\ge1$. Una recta $L\ne L_0$ tiene a lo sumo una unidad. Es *impar* si la tiene y *par* si no.
$E_c$ y $O_c$ cuentan las rectas pares e impares con $d_L\ge c+1$. Una recta par pesa $2d_L$ y una impar $2d_L+1$.
Usamos $x$ pisos gruesos de total $W_j=n-2j$. Con $\sigma=0$ (`MA`, Lema σ0), la Proposición 9.1 de `PU` da dos hechos.
(7.1) equivale a $y_{2c}=E_c$, $y_{2c+1}=O_c$ para $c\ge1$, e $y_1=O_0$. Además $\sum_jW_j=\sum_L\tau(w_L)$.
Sea $J+2$ el mayor $d_L$ con $L\ne L_0$. Si $J\le0$ no hay ladrillos y los pasos 1 y 2 sobran.

*Paso 1: cadenas finas.* Corremos D′ con las masas $d_L$ sobre un tablero de $K^*$ filas completas y $x$ pisos.
En (a) ponemos $K^*=a_0$. El espacio $S|D$ es simple, de rango tres, con recta máxima $L_0\cap D$. Vale la Proposición 4 de `INF`.
En (b) ponemos $K^*=a_0+t$ con $t=\max(J,\,J+2-a_0)$. Las $t$ filas nuevas son $t$ pares de unidades de $L_0$.
Vemos las hipótesis del Lema 9.2′ de `PU` para el perfil $(K^*+x,\ K^*,\ \{d_L\})$.
(H1): $K^*\ge J+2$ por la elección de $t$. La recta con $J+2$ dobles tiene a lo sumo uno en $L_0$. Entonces $x\ge J+1$.
(H2): es la cuenta de la Proposición V1, con $p_L=d_L$ y $H=2x$.
(H3): los pares de dobles no contenidos en $L_0$ dan $\sum_{L\ne L_0}\binom{d_L}2=\binom x2+a_0x$.
Entonces $b'=tx+\ell_2\ge Jx$, con $\ell_2=O_1+E_1$. Y $Jx-\lfloor x/2\rfloor\ge(J-\tfrac12)(J+1)\ge\binom J2+J-1$.
Vale $t\le J+2\le x+1$. Entonces $2t\le u_0$ y los pares de unidades alcanzan.
En los dos casos el ladrillo fino $B$ mide $c_B(j)$ en el piso $j$. Hay $E_c+O_c$ incidencias de tamaño fino $c\ge2$.
Los ladrillos caben en las filas: $\sum_Bc_B(j)\le K^*+x-j$.
La primera etiqueta de cada cadena ocupa dos de las $K^*+x-1$ filas. Hay $r\le(K^*+x-1)/2$ cadenas.

*Paso 2: marcas.* Marcamos $O_c$ incidencias de cada tamaño $c\ge2$, como en el paso 2 del Algoritmo V (Lema V2).
$T_B(j)=2c_B(j)+\text{marca}$ no crece y baja a lo sumo dos por piso.

*Paso 3: pisos.* El piso 1 lleva los ladrillos y después una *cola* con todas las celdas libres.
Su cola mide $W_1-\sum_BT_B(1)\ge2(a_0+x-1)+u_0-2(K^*+x-1)-r=u_0-2t-r$. En (a), $t=0$.
El paso de $j$ a $j+1$ es el Lema M con $\tau=2$:
- un ladrillo pierde $T_B(j)-T_B(j+1)$ celdas a su derecha; quedan como unos, salvo las del último ladrillo, que caen en la cola;
- un ladrillo que baja a tamaño fino uno mide cuatro o cinco; pierde dos celdas y su resto, de tamaño dos o tres, es una parte *forzada* del piso $j+1$;
- una parte forzada se deshace en unos en el paso siguiente; las partes de la cola se deshacen;
- se borran dos celdas de la cola.

La cola pierde a lo sumo dos celdas por paso. Entonces la cola del piso $j$ mide al menos $u_0-2t-r-2(x-1)$.

*Paso 4: partes chicas.* Sean $F_3$ y $F_2$ las cantidades de partes forzadas de tamaño tres y dos.
Un tres forzado viene de una meseta de tamaño dos entera marcada. Entonces $F_3\le O_2\le O_1$.
Un dos forzado viene de una meseta de tamaño dos con una incidencia sin marca. Entonces $F_2\le E_2\le E_1$.
Repartimos $O_1-F_3$ treses y $E_1-F_2$ doses entre las colas, parejo. Toda otra celda libre es un uno.
El piso $j$ recibe a lo sumo $\lceil O_1/x\rceil$ treses y $\lceil E_1/x\rceil$ doses. Ocupan a lo sumo $3(O_1+E_1)/x+5$ celdas.
Una recta con dos dobles queda fijada por un par de dobles no contenido en $L_0$. Entonces $O_1+E_1\le\binom x2+a_0x$.
Hace falta $u_0-2t-r-2(x-1)\ge\tfrac32(x-1)+3a_0+5$. Con la cota de $r$ basta
$$u_0\ge2{,}5\,t+3{,}5\,a_0+4x+1.$$
En (a) es $u_0\ge3{,}5\,a_0+4x+1$, y basta $u_0\ge4|D|+1$. En (b), $t\le x+1$ y basta $u_0\ge7|D|+4$.
La misma cota deja siempre dos celdas en la cola para el borrado.

*Paso 5: conteo.* Los ladrillos dan $y_{2c}=E_c$ e $y_{2c+1}=O_c$ para $c\ge2$. Hay $O_1$ treses y $E_1$ doses.
Las demás partes son unos. Su cantidad es $\sum_jW_j-\sum_L\tau(w_L)+O_0=O_0$.
Así vale (7.1). Cada piso tiene dos partes y el último suma $K$. El Lema 1 de `EST/PROPUESTA.md` termina. $\square$

**Novedad.** Con $x\le8$ el caso ya estaba cubierto por `OCHO_EXTERIORES_COMUNES` (ver `DG`, sección 6). La novedad empieza en $x\ge9$.
El Teorema U de `PU` pide una sola recta de masa $\ge4$ por unidad. Aquí una unidad admite muchas.
El Teorema H de `MA` pide (H2), que falla si muchas unidades tienen rectas con tres dobles.
Los Teoremas F6 y 9.1 de `DG` piden rectas por unidades de masa $\le5$.
La cota sobre $u_0$ es fuerte. La usa sólo el paso 4. Bajarla es el problema 1 de la sección 12.

**Corolario W.1.** Sea $N_0$ como en el Teorema W. Agreguemos unidades exteriores $z_1,\dots,z_r$ con las condiciones del Corolario H.2 de `MA`:
para $i<r$, toda recta por $z_i$ en $N-\{z_1,\dots,z_{i-1}\}$ pesa a lo sumo tres; toda recta por $z_r$ en $N_0\cup\{z_r\}$ pesa a lo sumo cuatro.
Entonces vale Stanley para $N$, con $r$ pisos finos abajo. **Probado**: el Teorema W da la pila toda gruesa que pide ese corolario.

**Controles** (`teorema_w.py` arma la pila de la prueba, sin programa entero). Cada pila se verificó contra $h$ de la geometría.

| Control | Programa y registro | Resultado |
|---|---|---|
| (a), dobles al azar en $\mathrm{PG}(2,41)$ | `control_w.py`, `control_w_1.log` | 20 de 20 |
| (a), dobles en grilla en $\mathrm{PG}(2,67)$, $3\le x\le10$ | `control_w2.py`, `control_w2_1.log` | 40 de 40 |
| (a), grillas grandes en $\mathrm{PG}(2,97)$, $8\le x\le15$, $n\le121$ | `control_w2_2.log` | 30 de 30; 29 con $x\ge9$ |
| (b), $a_0\le2$ y $L_0\cap D$ no máxima, $\mathrm{PG}(2,97)$, $4\le x\le12$ | `control_w3.py`, `control_w3_1.log`, `control_w3_2.log` | 70 de 70; 33 con $x\ge9$ |

En 124 de los 160 casos hay rectas impares con tres o más dobles.

### 7.1. Proposición X: exterior cualquiera

Ahora las unidades exteriores se admiten. El patrón es DC: $f_e$ pisos finos abajo y $x$ gruesos arriba.

**Proposición X.** Sea $N$ de rango tres con pesos en $\{1,2\}$ y sea $L_0$ una recta con $x\ge1$ dobles fuera de ella.
Sean $p_L=\lfloor w_L/2\rfloor$ y $R_i=\sum_{L\ne L_0}(p_L-1-i)^+$, con $J=\max_Lp_L-2$. Ponemos
$$\rho=\sum_{i=1}^{J}\Big\lceil\frac{R_i}x\Big\rceil+\Big\lceil\frac{R_1}x\Big\rceil,\qquad B=T-A_T,\qquad A_T=\sum_{j=1}^x(n-f_e-2j).$$
Supongamos $u_0\ge2{,}5\,\rho+3\Lambda_4/x+5$. Si $f_e\ge1$, supongamos además $u_0\ge2B$.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.** La prueba no usa D′.

**Corolario X.1.** Sea $M$ la cantidad de puntos fuera de $L_0$. Basta $u_0\ge2M^4+5a_0M+9$.

*Prueba de X.* *Pisos finos.* El piso fino 1 lleva $B$ doses y unos. Los demás pisos finos son todos unos.
$B\ge0$ por la Proposición DC1 de la sección 10. Los doses caben porque $2B\le u_0\le n-1$. Si $f_e=0$, entonces $B=0$.

*Cadenas llenas.* En el nivel $i$ ponemos $\lfloor R_i/x\rfloor$ etiquetas iguales a $x$ y, si sobra, una etiqueta igual al resto.
La cadena número $t$ toma la etiqueta número $t$ de cada nivel. $R_i$ decrece estrictamente mientras es positivo.
Entonces cada cadena tiene primero etiquetas $x$ y después restos estrictamente decrecientes.
El ladrillo fino $B$ mide $c_B(j)=1+\#\{\text{etiquetas}\ge j\}$ y baja a lo sumo uno por piso.
Hay $R_{c-1}-R_c=E_c+O_c$ incidencias de tamaño fino $c\ge2$. Aquí $E_c$ y $O_c$ cuentan las masas pares e impares con $p_L\ge c+1$.
En el piso 1 los ladrillos finos suman $\rho$. Hay a lo sumo $\rho/2$ cadenas.

*Pisos gruesos.* Seguimos los pasos 2 a 4 de la prueba del Teorema W, con las marcas del Lema V2.
La cola del piso 1 mide al menos $2a_0+u_0+2x-2-2{,}5\,\rho$. La cola del piso $j$ mide al menos $u_0+2a_0-2{,}5\,\rho$.
Repartimos $O_1$ treses y $E_1$ doses, menos los forzados. Cada piso recibe a lo sumo $3\Lambda_4/x+5$ celdas de ellos.
La hipótesis da ese lugar. Toda otra celda libre es un uno.

*Ventanas.* Los pisos finos tienen partes $\le2$. Se deshacen en cada paso, por el Lema M. Entre pisos gruesos vale el Lema M.

*Conteo.* No hay partes finas de tamaño $\ge3$, y $x_2=B$.
Las partes gruesas de tamaño $c\ge2$ son las del perfil todo grueso: $y_c=\#\{L:w_L\ge c+2,\ w_L\equiv c\}$.
Entonces $y_c+y_{c-1}=\Lambda_{c+1}$ para $c\ge3$. Las celdas gruesas suman $A_T=T-B$. Los unos gruesos son $y_1=O_0-B$.
Para $c=2$: $x_2+y_2+y_1=B+E_1+O_0-B=\Lambda_3$. Vale (7.1). $\square$

*Prueba de X.1.* Una recta con $p_L\ge3$ tiene dos puntos exteriores. Hay a lo sumo $\binom M2$, con $p_L\le M+1$.
Entonces $\rho\le M^4/4+M$. Una recta de masa $\ge4$ tiene dos puntos exteriores, o un doble exterior y un doble de $L_0$.
Entonces $\Lambda_4/x\le M^2/2+a_0$. La Proposición DC1 da $B\le a_0M+M^4/2$. Sumar las cotas da el enunciado. $\square$

**Novedad de X.** El caso con unidades y dobles exteriores ya tenía un teorema de umbral:
`continuacion-ponderada/raiz/EXTENSION_DE_CUALQUIER_GEOMETRIA.md` agrega unidades genéricas a una recta y usa las mismas cadenas llenas, en un tablero fino.
Ese teorema pide que entre los exteriores aparezcan los pesos uno y dos.
Aquí la hipótesis es una desigualdad calculable sobre $N$. Cubre también el exterior de dobles solos, que es el caso del Teorema W.
Para ese caso el Teorema W da una cota lineal.
A cambio, X prueba ese caso sin el Lema 9.2′ de `PU`, con una cota mayor.

**Control** (`teorema_x.py`, `control_x.py`, `control_x_1.log`, `control_x_2.log`). Exterior de hasta nueve puntos con pesos mezclados, $8\le u_0\le64$, $n\le79$.
90 casos con la hipótesis, 90 ideales correctos contra $h$. En 71 hay unidades exteriores y en 64 hay ladrillos.

## 8. Resultados del Algoritmo V

Cada "sí" es un ideal verificado: ventanas, cierre, pureza y función de Hilbert.

| Prueba | Programa y registro | Resultado |
|---|---|---|
| Catálogo de 7 a 9 puntos, perfiles con $b'<0$ | `exp_v.py`, `exp_v_0_3391_neg.log` | 3.382 de 3.391 |
| El mismo catálogo, todos los perfiles: D′ fino de `INF` o Algoritmo V | `exp_v3.py`, `exp_v3.log` | 5.914 de 5.985 |
| Al azar, subconjuntos de $\mathrm{PG}(2,q)$, $18\le n\le48$ | `exp_v2.py`, `exp_v2_11.log` | 291 de 300 |
| Al azar, $17\le n\le51$, mitad de unidades | `exp_v2_12.log` | 299 de 300 |
| Al azar, $37\le n\le71$, pocos puntos de peso uno | `exp_v2_13.log` | 120 de 150 |
| Unidades en $L_0$, $L_0$ de masa máxima, 10 a 24 puntos | `exp_g0.py`, `exp_g0_1.log` | 293 de 300; (V-b) en 300 |
| Unidades en $L_0$, 16 a 36 puntos | `exp_g0_2.log` | 344 de 400; (V-b) en 400 |
| Dos contraejemplos a las pistas y la grilla $2\times3$ | `casos_v.py`, `casos_v.log` | 3 de 3 |

En el catálogo con $b'<0$ el algoritmo usó $f=0$ en 1.108 perfiles, $f=1$ en 1.583 y $f=2$ en 691. Es el patrón M↑.
Usó un recorte en 103 perfiles. Los 1.108 perfiles con $\sigma=0$ salieron todos.
Casi todas las fallas son del paso 4: "las partes chicas no entran". Con $H$ par y $\sigma>0$ aparece antes "presupuesto negativo" con $f=0$.
El tiempo por perfil es menor que 1,2 segundos con $n\le71$. El MILP de `PU` no decide esos tamaños.

**Límite medido.** Con muchos dobles y $n$ grande el paso 4 falla más: 30 de 150 en `exp_v2_13.log`.
De esas 30 fallas, 25 tienen $H$ par y $\sigma>0$. La causa está en la sección 12.

## 9. Los contraejemplos a las pistas

`MA` y su revisión dan dos geometrías con unidades en $L_0$ y sin sistema de pistas.

| Caso | $n$, $K$, pisos | Cadenas de ladrillos (Teorema C) | Algoritmo V |
|---|---|---|---|
| $\mathrm{PG}(2,11)$, $a_0=0$, $u_0=11$ | 21, 11, 5 | $(5,5,2,1)$, $(3,2)$ | $f=0$; una cadena fina $(2)$ |
| $\mathrm{PG}(2,7)$, $a_0=1$, $u_0=7$ | 23, 9, 7 | $(7,7,4,3,2,1)$, $(7,6)$, $(7,4)$, $(1)$ | $f=0$ |

Los cuatro ideales pasaron el verificador (`contra_pistas.py`, `contra_pistas.log`, `casos_v.log`).
Las pistas fallan porque atan cada unidad a una fila completa. El perfil a medias junta las unidades de $L_0$ de a dos.
En el primer caso el tablero fino tiene cinco filas completas y $b^v=31$. (V-b) pide $b^v\ge2$.

## 10. El perfil de la capa fina en el patrón DC

**Proposición DC1 (presupuesto y paridad).** En el patrón DC vale $A_T=T(N_0)$, la suma de $\tau$ sobre las rectas de $N_0$ distintas de $L_0$.
Para cada recta $L$, sea $e_L$ su cantidad de unidades exteriores y $b_L=w_L-e_L$. En toda PVE de patrón DC:
$$\sum_c\lfloor c/2\rfloor x_c=\sum_L\sum_{i=0}^{e_L-1}\Big\lfloor\frac{b_L+i}2\Big\rfloor,\qquad
\#\{\text{partes finas impares}\}=\sum_L\sum_{i=0}^{e_L-1}[b_L+i\text{ impar}].$$
Las unidades sueltas finas cuentan como partes impares. **Probado.**

*Prueba.* $\sigma(N_0)=0$ porque las unidades de $N_0$ están en $L_0$ (`MA`, Lema σ0). La Proposición 9.1 de `PU` da $A_T=T(N_0)$.
El Lema B de `DG` da $\sum\lfloor c/2\rfloor x_c=T(N)-A_T$. Vale $\tau(w)-\tau(w-1)=\lfloor(w-1)/2\rfloor$.
Sumar sobre las $e_L$ unidades de cada recta da la primera fórmula. El área fina es $\sum_L\sum_i(b_L+i)$, la de la pila real.
Restar dos veces el presupuesto da la cantidad de partes impares. $\square$

*Lectura.* Si las rectas por unidades exteriores sólo tienen dobles y una unidad, casi no hay partes impares.
Entonces la capa fina no tiene holgura: sus partes son pares y llenan los pisos.

**Perfil real.** La pila real que borra primero las unidades da partes finas $b_L+i$, $0\le i<e_L$.
Su capa gruesa tiene el perfil de $N_0$. Es la forma literal de la idea de dos capas.

**Proposición DC2.** El patrón DC con capa gruesa de perfil $N_0$ puede no existir. **Falso** como regla universal.

*Contraejemplo* (`grilla.py`, `grilla.log`). Dobles $d_{rc}$ con $r\in\{1,2\}$, $c\in\{1,2,3\}$. Unidades $z_1,z_2$.
Rectas: las filas con $z_1$, las columnas con $z_2$, $\{z_1,z_2\}$ y los seis pares de dobles restantes.
$L_0=\{d_{11},d_{22}\}$. $n=14$, $K=4$, $f_e=2$, $x=4$. Masas secundarias: $7,7,5,5,5,4,4,4,4,4$.
Con el perfil de $N_0$ arriba, (7.1) obliga las partes finas $6,6,4,4,4$ y una unidad.
Los pisos finos suman 13 y 12. Las únicas divisiones son $\{6,6,1\},\{4,4,4\}$ y $\{4,4,4,1\},\{6,6\}$.
En la primera, los cortes $4$ y $8$ piden cortes inferiores en $\{4,5\}$ y $\{8,9\}$. Ningún orden de $6,6,1$ los da.
En la segunda, el corte $6$ pide un corte inferior en $\{6,7\}$. Ningún orden de $4,4,4,1$ lo da.
`grilla.py` repite la enumeración. $\square$

En esa geometría sí hay PVE de patrón DC, con otro perfil:
finos $(6,4,3)$, $(6,4,2)$; gruesos $(4,2,3,1)$, $(4,2,2)$, $(2,2,2)$, $(2,2)$. Ideal verificado contra $h$.
El patrón INV admite allí el perfil real, con una cadena de Young:
gruesos $(5,3,2,2)$, $(5,3,2)$, $(3,3,2)$, $(3,2,1)$; finos $(2,2,1)$, $(2,2)$. Ideal verificado contra $h$.
Con una fila como recta terminal, el Algoritmo V da una pila con $f=1$ (`casos_v.log`).

**Medida** (`exp6.py`). Perfil real fijado, ladrillos con nacimientos, toda recta terminal, $8\le n\le16$:
DC 248 de 423 perfiles; INV 389 de 426.

*Consecuencia.* El perfil no se puede fijar de antemano. Cada recta pide cubrir los niveles $2,\dots,w_L-1$.
Una parte fina cubre un nivel. Una parte gruesa cubre dos niveles seguidos. Sólo importan los totales.

## 11. Evidencia sobre los patrones DC e INV

| Experimento | Programa y registro | Resultado |
|---|---|---|
| DC, MILP, catálogo 6 a 8 puntos, $n\le13$, toda recta terminal | `exp1.py`, `exp1_1.log` | 40 instancias, 538 rectas, 538 sí |
| DC, MILP, catálogo 7 a 9 puntos, $13\le n\le15$, toda recta | `exp1b.py`, `exp1b_2.log` | 30 instancias, 598 rectas, 598 sí |
| DC, MILP, $14\le n\le19$, recta máxima y dos al azar | `exp1c.py`, `exp1c_11.log`, `exp1c_12.log` | 120 instancias, 360 rectas, 360 sí |
| INV, MILP, catálogo 6 a 8 puntos, $n\le13$, toda recta | `exp4.py`, `exp4_1.log` | 136 perfiles, 136 sí |
| INV, ladrillos con nacimientos, $16\le n\le26$ | `exp8.py`, `exp8_inv_1.log`, `exp8_inv_2.log` | 1.009 de 1.010 perfiles |
| El perfil sin ladrillos de la fila anterior, MILP | `caso_falla.py` | hay PVE de patrón INV; ideal verificado |
| DC, ladrillos con nacimientos, $16\le n\le26$ | `exp8_dc_3.log` | 477 de 487 perfiles |
| M↑, ladrillos con nacimientos, $8\le n\le18$ | `exp5.py`, `exp5_ma_t_7.log` | 228 de 231 perfiles |
| Cadenas con capas ocultas, sin nacimientos, $8\le n\le16$ | `exp7.py` | DC 332 de 341; INV 329 de 341 |

Qué nacimientos hacen falta (`exp9.py`, 341 perfiles, $8\le n\le16$):

| Modelo | DC | INV |
|---|---:|---:|
| sin nacimientos | 332 | 329 |
| nacen sólo ladrillos de tamaño dos | 332 | 335 |
| nacen ladrillos de hasta dos etiquetas | 332 | 340 |
| nacen sólo en el piso 1 o en la interfaz | 332 | 340 |
| nacimientos en todo piso | 332 | 341 |

**Conjetura DC.** Para toda $N$ y toda recta $L_0$ existe una PVE de patrón $(1^{f_e},2^x)$ que termina en $L_0$.
**Conjetura INV.** Lo mismo con el patrón $(2^x,1^{f_e})$.
Las dos son **evidencia**. El MILP no halló ninguna falla de los patrones.
Los perfiles chicos no distinguen DC de INV. Tampoco distinguen la recta terminal.

## 12. Qué queda abierto

**Caso que queda, con precisión.** El paso 4 del Algoritmo V falla cuando el presupuesto fino $B'$ no se paga con partes chicas.
- Una parte fina par no desperdicia área. Una impar desperdicia una celda. El área fina sobra poco: $A_F-2B'$ es chico.
- Sin desperdicio, una recta de masa impar admite una sola parte fina par $2c$. Una recta de masa par no admite ninguna.
  Con $c\le2$ la parte no pide apoyo. Con $c\ge3$ pide un ladrillo grueso de tamaño $\ge2c-2$ en el primer piso grueso.
- El algoritmo usa $c\le2$ y hasta dos recortes, que son el caso $c$ máximo.
- Con $H$ par y $\sigma>0$ hay dos pisos finos. Si hay pocas rectas de masa impar, hacen falta muchas partes finas grandes con apoyo.
  El primer piso de D′ tiene pocos ladrillos grandes. Es el problema de la pared (`INTENTOS.md`, intento 2).

Con las unidades en $L_0$ no hay pisos finos. Allí el paso 4 falla por la forma de los bolsillos y por la paridad de las marcas.
Faltan: un orden de ladrillos y un marcado con prueba de que los treses y doses entran.

El Teorema W y la Proposición X evitan el problema con una cola grande: piden muchas unidades en $L_0$.

Lista de problemas:
1. **Paso 4.** Probar que el reparto existe, al menos con las unidades en $L_0$. Daría Stanley para unidades colineales en una recta de masa máxima.
2. **Pared.** Un D′ a medias cuyo primer piso tenga los ladrillos que piden las partes finas grandes.
3. **Holgura.** (V-b) falla en tres perfiles del catálogo con $b'<0$. Falta una condición geométrica general fuera de la Proposición V1.1.
4. **Régimen $b'\ge0$.** D′ fino o el Algoritmo V resuelven 2.532 de 2.594 perfiles. Quedan 62.
   Con otra recta terminal quedan 28. La pila fina de `MA` los cubre (sección 14.4).
5. **Conjeturas DC e INV.** Sin prueba.
6. **Revisión.** El Lema 9.2′ de `PU` sostiene la Proposición V1. Su revisión externa está pendiente.
7. **Enunciado (E).** Con una unidad, D′ para las rectas pares sobre el tablero perforado (sección 14.3).
   Falta la desigualdad (E*): $W+Y\le E_1-\binom{p+1}2$ en los estados sin filas del Lema H4 de `MA`.
8. **Arena con $u_0\ge2$.** Falta (F4) de `MA`, o el criterio (S) de la sección 14.2 para la variante fundida.

## 13. Archivos

| Archivo | Contenido |
|---|---|
| `base.py` | catálogo, subconjuntos de $\mathrm{PG}(2,q)$, perfiles |
| `alg_v.py` | Algoritmo V: D′ a medias, marcas, bolsillos, partes chicas, pisos finos |
| `teorema_w.py`, `control_w.py`, `control_w2.py`, `control_w3.py` | construcción y controles del Teorema W |
| `teorema_x.py`, `control_x.py` | construcción y control de la Proposición X |
| `control_v1.py`, `control_v1.log` | control de la Proposición V1 |
| `criterio_v.py`, `criterio_v.log` | hipótesis (V-a) y (V-b) en el catálogo |
| `exp_v.py`, `exp_v2.py`, `exp_v3.py`, `exp_g0.py`, `casos_v.py`, `resumen_v.py`, `ver_g0.py` | pruebas del Algoritmo V |
| `*.log`, `*.out` | registros de cada programa; la última línea trae el resumen |
| `ladrillos.py` | sistemas de ladrillos: programa entero, cadenas y armado de pisos (Teorema C) |
| `cadenas.py` | cadenas con capas ocultas sobre el tablero de $(n,K)$ |
| `control_ladrillos.py` | control al azar del Lema M |
| `contra_pistas.py` | los dos contraejemplos a las pistas, por ladrillos |
| `grilla.py`, `caso_grilla.py`, `caso_grilla2.py` | grilla $2\times3$: geometría, pilas a mano y MILP |
| `control_afin.py` | primer piso de D′ en $\mathrm{AG}(2,q)$ |
| `milp2.py` | copia local del MILP de `PU` con topes para partes finas |
| `exp1.py`, `exp1b.py`, `exp1c.py`, `resumen1.py`, `exp4.py` | patrones DC e INV con MILP |
| `exp2.py`, `exp3.py`, `exp5.py`, `exp7.py`, `exp8.py`, `exp9.py`, `exp6.py`, `caso_falla.py`, `ver_inv.py` | sistemas de ladrillos y cadenas |
| `prueba_ma.py`, `prueba_ma_geo.py`, `prueba_ma28.py` | reglas de `MA` en los perfiles donde falla el Algoritmo V |
| `prueba_terminal.py`, `prueba_terminal2.py` | Algoritmo V y D′ fino con otra recta terminal |
| `prueba_f3.py` | testigo (F3) de `MA` en el perfil a medias y en el Algoritmo V |
| `prueba_e.py`, `prueba_e_1.log`, `prueba_e_2.log`, `prueba_e_red11.log` | enunciado (E): cadena impar justa y proceso par sobre el tablero perforado |
| `control_14.py`, `control_14_3.log` | control numérico de la sección 14.3 |
| `INTENTOS.md` | caminos que no salieron |

Los programas leen `PU/nucleo.py`, `PU/pilas_milp.py`, `PU/dprima.py`, `DG/perfiles_9.json` y los catálogos.
Los programas `prueba_ma*.py` y `prueba_e.py` importan los programas de `MA` sin cambiarlos.
No escriben fuera de esta carpeta. El MILP de `exp1c.py` pasó por la cola de la Mac.

## 14. Adenda: el D′ bicolor de `MA`

Fecha: 29 de noviembre de 2026. Responde a un pedido de la coordinación.
`MA` (secciones 10 a 13) da un algoritmo sin fallas medidas: D′ bicolor más pisos finos de arena.
Le falta la prueba de terminación. Son los huecos (F1) a (F4) de su sección 11.3.
Pregunta: ¿el perfil a medias, el Lema M y la Proposición V1 cierran esos huecos?

**Respuesta.** No del todo. Cierran la parte de filas en una variante fundida. No dan la arena.
Con una sola unidad reducen todo a un enunciado de un color: (E), en 14.3. Allí está la desigualdad que falta.

| Enunciado | Estado |
|---|---|
| Diccionario: $R^v_i=R^E_i+R^O_{i+1}$; un sistema bicolor es un sistema fundido con marcas constantes | Probado (14.1). |
| El proceso fundido termina con las unidades en $L_0$ de masa máxima. No tiene (F1), (F2) ni (F3) | Probado (Proposición V1.1; usa el Lema 9.2′ de `PU`). |
| El testigo de (F3) cumple (V-b): $55\ge35$ | Probado por cuenta. Control: `prueba_f3.py`. |
| El proceso fundido produce un sistema bicolor de `MA` | **Falso.** Sus cadenas cambian de color. |
| V1 prueba la terminación de `OE` tal como está definido | **Abierto.** V1 acota la suma de los colores, no cada color. |
| Criterio (S): basta para el paso 4 con $f=0$ | Probado (14.2). |
| El Algoritmo V cumple (S) siempre | **Falso.** Falla en el testigo de (F3), que tiene $u_0=1$. |
| Con $u_0=1$: una sola cadena impar, forzada y sin desperdicio; holgura exacta $E_1$; cota $E_1\ge a_0(J_O+1)$ | Probado (14.3). Parte ya está en `MA`. |
| Con $u_0=1$: (E) vale si $E_1\ge\lfloor x/2\rfloor+\binom{J_E}2+J_E(J_O+1)$ | Probado salvo detalles (Proposición 14.5). Mejora (H2) de `MA`. |
| Con $u_0=1$: el proceso par termina sobre el tablero perforado, enunciado (E) | **Abierto** sin esa hipótesis. Falta la desigualdad (E*). Evidencia: 1.560 de 1.560. |
| Con $u_0\ge2$: a lo sumo $u_0$ cadenas impares, (F4) de `MA` | **Abierto.** Evidencia de `MA`. |
| Reglas de `MA` en los 9 perfiles donde falla el Algoritmo V | Evidencia: 9 de 9 con pila verificada (14.4). |
| Algoritmo V con la regla "otra terminal" en esos 9 perfiles | Evidencia: 9 de 9 con pila verificada (14.4). |

### 14.1. Diccionario

Aquí $H=2x$, $\sigma=0$ y $f=0$. Usamos $m_L$, $R^O_c$, $R^E_c$, $b_O$, $b_E$, $J_O$, $J_E$ de `MA`, secciones 10.1 y 11.3.
- *Tablero.* `MA` usa filas unitarias. Dos filas unitarias iguales forman una fila fina. Resulta el tablero fino de la sección 5.
  Si $K$ es impar sobra una fila unitaria completa.
- *Rectas.* Una recta par tiene $m_L=p_L-1$. Una recta impar tiene $m_L=p_L$.
- *Niveles.* $R^v_i=R^E_i+R^O_{i+1}$ para $i\ge1$. Entonces $J_f=\max(J_E,J_O-1)$.
- *Ladrillos.* Una cadena par con $j$ etiquetas vivas mide $2j+2$. Es un ladrillo fino de tamaño $j+1$ sin marca.
  Una cadena impar con $j\ge2$ etiquetas vivas mide $2j+1$. Es un ladrillo fino de tamaño $j$ con marca.
  Una cadena impar con una etiqueta viva mide tres. En el Algoritmo V ese tres es una parte chica.
- *Arena.* $b_O=O_0$ unos y $b_E=E_1$ doses. Los $O_1$ treses son ladrillos en `MA` y partes chicas aquí.

Un *sistema fundido* es una familia de cadenas con un marcado. Sus sumas por nivel son $R^v_i$. El marcado cumple las reglas del paso 2.

**Proposición 14.1.** Tomemos un sistema bicolor. Borramos la primera etiqueta de cada cadena impar y marcamos esa cadena entera.
Resulta un sistema fundido: sus etiquetas de nivel $i$ suman $R^v_i$. La recíproca es falsa. **Probado.**

*Prueba.* El nivel $i$ nuevo junta las etiquetas $\ell_i$ pares y las $\ell_{i+1}$ impares. Suman $R^E_i+R^O_{i+1}$.
Los tamaños coinciden por el diccionario. Recíproca: el paso 2 del Algoritmo V apaga marcas dentro de una meseta. $\square$

*Lectura.* El proceso fundido reserva filas para los dos colores a la vez. No decide el color de cada cadena.
`OE` decide primero el color. Paga las rectas impares con cadenas propias. Esas cadenas son pistas de las unidades.

### 14.2. Qué queda probado y qué no

**Filas: probado en la variante fundida.** La Proposición V1.1 prueba que el proceso fundido termina.
Vale con todas las unidades en $L_0$ y $L_0$ de masa máxima. Es la hipótesis de la Conjetura B de `MA`.
- Hay un solo proceso. Ningún proceso arranca con el tablero gastado. (F1) no aparece.
- El desperdicio es el de un solo D′: $\lfloor x/2\rfloor+\binom{J_f}2+J_f-1$. No hay término cruzado $J_OJ_E$. (F2) no aparece.
- (V-b) reemplaza a la desigualdad falsa de (F3). Está probada: $b^v=\lfloor u_0/2\rfloor x+\ell_2$ supera la cota.
- Testigo de (F3) ($\mathrm{AG}(2,7)$ menos una recta, $n=99$, $K=15$, $x=42$): $u_0=1$, $J_f=5$, $b^v=\ell_2=55$. La cota pide $35$.
  D′ a medias termina allí con 11 cadenas (`prueba_f3.py`, `prueba_f3.log`).

**Filas: abierto para `OE`.** V1 no prueba que termine el proceso par de `OE`.
V1 controla la suma $R^E_i+R^O_{i+1}$ sobre el tablero entero. `OE` pide controlar $R^E_i$ sobre el tablero que dejó el proceso impar.

**Arena: abierto en las dos rutas.** Corremos los pasos 1 a 3. Sean $\mu_q$ las masas de los bolsillos de todos los pisos gruesos.
Sean $\varphi_2$ y $\varphi_3$ las cantidades de doses y treses forzados. Los bolsillos no incluyen las partes forzadas.

**(S)** Vale $\varphi_2\le E_1$. Existen enteros $0\le t_q\le\lfloor\mu_q/3\rfloor$ con $\sum_qt_q=O_1-\varphi_3$ y $\#\{q:\mu_q+t_q\ \text{impar}\}\le O_0$.

**Proposición 14.2.** Sea $f=0$. Si vale (S), el paso 4 termina y el Teorema V da la pila.
Sin el ascenso de doses forzados, (S) también es necesaria. **Probado.**

*Prueba.* El bolsillo $q$ recibe $t_q$ treses, $o_q$ unos y doses en el resto. Hace falta $o_q\equiv\mu_q+t_q$ y $o_q\le\mu_q-3t_q$.
El mínimo de $\sum_qo_q$ es la cantidad de bolsillos con $\mu_q+t_q$ impar. Cada $o_q$ sube de a dos.
El máximo es $\sum_q(\mu_q-3t_q)=O_0$ más el doble de los doses no forzados. Las paridades coinciden porque el área cierra.
Con $\sum_qo_q=O_0$ los doses son los que pide el conteo. Las ventanas valen por el Lema M: las partes chicas son libres. $\square$

*Consecuencias necesarias.* Sea $\pi$ la cantidad de bolsillos impares. Sea $\pi^{(1)}$ la cantidad de bolsillos de masa uno. Entonces
$$\pi\le O_0+O_1-\varphi_3,\qquad\pi^{(1)}\le O_0 .$$
La primera es la forma fundida de (B3) de `MA`, $\sum_s\pi_s\le b_O$. Dice: *bolsillos impares $\le$ partes chicas impares*.

**(S) no sale de V1.** El marcado por prefijos viola (S) en el testigo de (F3): "las partes chicas no entran" (`prueba_f3.log`).
El D′ bicolor `OE` sí da pila allí (`MA`, sección 11.3). El Lema 14.3 explica la causa.

### 14.3. El caso mínimo: una unidad

**Lema 14.3 (rigidez).** Sean todas las unidades en $L_0$. Sea una pila toda gruesa que realiza $H_N$.
Cada piso tiene una cantidad de partes impares congruente con $u_0$ módulo dos. La pila tiene $u_0x$ partes impares.
Si $u_0=1$, cada piso tiene exactamente una parte impar. **Probado.**

*Prueba.* El piso $s$ suma $n-2s\equiv K\equiv u_0$. Por la Proposición 9.1 de `PU`, $y_c=\#\{L:w_L\ge c+2,\ w_L\equiv c\}$.
Las partes impares son $\sum_{L\text{ impar}}(w_L-1)/2=\sum_{L\text{ impar}}d_L=u_0x$. Con $u_0=1$ hay $x$ pisos y cada uno tiene al menos una. $\square$

Con $u_0=1$ las marcas no son libres: en cada piso hay un solo ladrillo marcado, o un tres, o un uno.
Eso es la pista de la unidad. El proceso fundido no la reserva. Por eso falla el paso 4.

**Proposición 14.4 (una unidad).** Sea $u_0=1$ y $L_0$ de masa máxima. Sea $u$ la unidad. Sean $d_1,\dots,d_r$ los dobles de las rectas por $u$.
- (a) Un sistema bicolor tiene a lo sumo una cadena impar. Sus etiquetas son $\ell_c=R^O_c=\sum_i(d_i-c)^+$.
  Vale (F4). La mitad impar de (B3), $\epsilon x+D_O\le b_O$, vale con igualdad.
- (b) Las etiquetas $R^O_1>R^O_2>\dots>R^O_{J_O}$ son distintas y menores que $x$.
  Cada una cabe justa en la fila fina de la escalera de su longitud. La cadena impar no desperdicia nada.
- (c) Quedan $a_0$ filas finas completas y vale $a_0\ge J_E+2$. El proceso par ofrece $x$ en todos sus niveles en su primera ronda.
- (d) Pagadas todas las rectas, quedan exactamente $E_1=b_E$ celdas finas libres. Una celda fina es una fila fina en un piso.

**Probado.**

*Prueba.* (a) Por el Lema 14.3 el piso uno tiene una sola parte impar. Cada cadena impar aporta un ladrillo impar al piso uno.
Con una cadena, (B1) da $\ell_c=R^O_c$. Además $\epsilon=0$ y $D_O=x-R^O_1=r=b_O$.
Sin cadena impar, $r=x$, $\epsilon=1$ y $D_O=0$: otra vez hay igualdad.
(b) $R^O_c-R^O_{c+1}=\#\{i:d_i>c\}\ge1$ mientras $R^O_c>0$. Y $R^O_1=x-r<x$.
(c) La base impar ocupa la fila unitaria de $u$. Una recta par cumple $2d_L\le K=2a_0+1$. Entonces $d_L\le a_0$ y $J_E=\max d_L-2\le a_0-2$.
El proceso par necesita $J_E+1$ filas finas completas.
(d) Dos dobles exteriores están en una sola recta: $\sum_{L\text{ par}}\binom{d^{\rm ext}_L}2+\sum_i\binom{d_i}2=\binom x2$.
Las rectas pares por dobles de $L_0$ suman $a_0x$ dobles exteriores. Entonces $\sum_{L\text{ par}}\binom{d_L}2=\binom x2-\sum_i\binom{d_i}2+a_0x$.
El tablero tiene $a_0x+\binom x2$ celdas finas. La cadena impar ocupa $\sum_i\binom{d_i}2$. Los ladrillos pares ocupan $\sum_{L\text{ par}}\binom{d_L}2-E_1$.
La resta da $E_1$. $\square$

*Qué es nuevo.* Las partes (b) y (c) ya están en `MA`: son los Lemas H1 y H2 del Teorema H, con $\delta=0$.
La parte (a) es nueva: sale de la rigidez. La parte (d) es nueva: da la holgura exacta.

**La desigualdad que falta, con $u_0=1$.** Sea $\mathfrak B^*$ el *tablero perforado*:
$a_0$ filas finas de longitud $x$ y una fila fina de cada longitud de $\{1,\dots,x-1\}\setminus\{R^O_1,\dots,R^O_{J_O}\}$.

**(E)** D′ (`INF`, sección 2) con necesidades $R^E_i$, $1\le i\le J_E$, termina sobre $\mathfrak B^*$. **Abierto en general.**

(E) dice que el Algoritmo H de `MA` termina con una sola unidad.
(E) da (B1) y (B2): las cadenas pares de D′ más la cadena impar de la parte (a).
Faltan la mitad par de (B3), $n_E\le b_E$, y (B4). Con ellas, el Teorema P″ de `MA` da la Conjetura G0 para $u_0=1$.
Esas dos condiciones se controlan aparte. No las probé.

*Lo probado.* El Teorema H de `MA` prueba (E) bajo dos hipótesis. Con $u_0=1$ son
$$E_1\ \ge\ \Big\lfloor\frac x2\Big\rfloor+\binom{J_E+J_O}2+J_E+J_O\qquad\text{y}\qquad x\ge J_E+J_O+1 .$$
Su hipótesis $a_0\ge J_E+1$ vale siempre, por la parte (c). La segunda desigualdad de arriba también vale siempre.
La recta impar mayor y la recta par mayor comparten a lo sumo un punto. Entonces $x\ge(J_O+1)+(J_E+1)-1$.
Con $u_0=1$ y $L_0$ de masa máxima, el Teorema H sólo pide la primera.
El Lema 9.2′ de `PU` pide una holgura de $\lfloor x/2\rfloor+\binom{J_E}2+J_E-1$ sobre un tablero sin perforar.
Aquí la holgura es $E_1$, por la parte (d). La diferencia entre las dos cotas es el *cobro de la perforación*:
$$\Delta_H=J_EJ_O+\binom{J_O}2+J_O+1 .$$

*Lo que da la geometría.* Con $u_0=1$ y $L_0$ de masa máxima valen tres cotas. **Probado.**
$$E_1\ge\frac{a_0x}{a_0-1}>x,\qquad E_1\ge(a_0-1)(J_E+1)+1\ge(J_E+1)^2+1,\qquad E_1\ge a_0(J_O+1)\ge(J_E+2)(J_O+1).$$
Las dos primeras son el Lema S3 de `MA` para un color. La tercera es nueva.
*Prueba de la tercera.* Sea $L_1$ la recta por $u$ con $J_O+1$ dobles exteriores.
Los pares (doble de $L_0$, doble de $L_1$) dan rectas pares distintas con dos dobles.
Dos pares en una misma recta darían dos puntos de $L_0$ o dos de $L_1$. Además $a_0\ge J_E+2$. $\square$

**Control** (`control_14.py`, `control_14_3.log`). Son 400 casos con una unidad en $L_0$ de masa máxima.
Valen en los 400: el Lema 14.3 sobre la pila armada, las partes (b), (c) y (d), la tercera cota y $x\ge J_E+J_O+1$.

**Proposición 14.5 (cobro sin $\binom{J_O}2$).** Sea $u_0=1$ y $L_0$ de masa máxima. Supongamos
$$E_1\ \ge\ \Big\lfloor\frac x2\Big\rfloor+\binom{J_E}2+J_E(J_O+1).$$
Entonces vale (E). **Probado salvo detalles**: no repasé cada paso del Lema H4 de `MA` con el cambio.
El resto de la prueba del Teorema H no cambia. Da un sistema de pistas y, por el Teorema P de `MA`, la pila.

*Prueba.* Seguimos el Lema H4 de `MA`. Por la parte (b), la fase 1 no desperdicia. No carga a ninguna reserva.
Una reserva de haz recibe cargos sólo de la fase 2. Antes de su ronda especial cargan las salidas: a lo sumo $J_E-p'$.
Desde esa ronda hay a lo sumo $p'$ cargos más. En total recibe a lo sumo $J_E$, en lugar de $Z-\ell$.
Las reservas de salida reciben a lo sumo $J_E-\ell'$, como en `INF`. Entonces
$$W+Y\le\Big\lfloor\frac x2\Big\rfloor+J_EJ_O+\binom{J_E}2-\binom p2 .$$
Con (I) y (II) de `MA`, la demanda ponderada es a lo sumo $p+\lfloor x/2\rfloor+J_EJ_O+\binom{J_E}2-E_1\le0$. $\square$

El cobro baja de $\Delta_H$ a $J_EJ_O+1$. El término cruzado queda.
En el testigo de (F3) la hipótesis pide $66$ y $E_1=49$. No alcanza, y D′ igual termina allí.

**Lo que falta exactamente.** Tomemos un estado de la fase 2 con $p$ niveles activos. Tiene a lo sumo $p$ filas libres.
Sea $W$ el desperdicio acumulado. Sea $Y$ la cantidad de pares (reserva, fila libre mayor). Son las definiciones del Lema H4 de `MA`.
$$\textbf{(E*)}\qquad W+Y\ \le\ E_1-\binom{p+1}2 .$$
(E*) implica (E): por las identidades (I) y (II) de `MA`, la demanda ponderada sería $\le0$. **Abierto.**
- Las cotas probadas de $W+Y$ cuentan cargos por reserva. Dan $\lfloor x/2\rfloor+\binom{J_E}2+J_EJ_O$. No alcanzan.
- La geometría da $E_1\ge\max\big(x+1,\ (J_E+1)^2+1,\ (J_E+2)(J_O+1)\big)$. Cada término cubre un sumando, no la suma.
- Una cota de $E_1$ que sume los tres términos es **falsa** en general: testigo de (F3).
- Queda un solo camino: una cuenta de $W+Y$ más fina.
  Una salida con resto chico desperdicia hasta $J_O$ celdas si las filas $1,\dots,J_O$ están perforadas.
  Eso pide una sola recta larga por $u$. No sé si ese cargo convive con el cargo $\lfloor x/2\rfloor$.
  `MA` llegó a la misma lectura en (F3): hay que contar rondas, no filas.

**Evidencia de (E)** (`prueba_e.py`, `prueba_e_1.log`, `prueba_e_2.log`). Una unidad en $L_0$ de masa máxima, $q\in\{3,5,7\}$, $x\le34$.
La cadena impar justa y el proceso par de `MA` terminaron en los 1.560 casos. Incluye los testigos de (F3) con $q=3,5,7$.
`arena.pila_arena` armó la pila en los 1.560. Todas pasaron el verificador contra $h$. `OE` también dio pila en los 1.560.
El testigo de (F3) con $q=11$ ($n=243$, $x=110$) también dio pila verificada (`prueba_e_red11.log`).
`MA` informa lo mismo de su Algoritmo H: sin fallas con $u_0\le2$ (`tabla_fallas.log`).

**Con $u_0\ge2$.** El Lema 14.3 deja holgura: un piso puede tener $u_0-2$ o $u_0+2$ partes impares.
Falta (F4): el proceso impar da a lo sumo $u_0$ cadenas. Falta también el descenso del proceso par.
No tengo una forma más precisa que la de `MA`. En la variante fundida falta (S).
Evidencia propia: con $u_0\ge2$ el Algoritmo V completó 384 de 384 casos de `exp_g0`. Las 63 fallas tienen $u_0=1$.

### 14.4. Los 9 perfiles

Son 9 perfiles con $b'<0$ (`exp_v_0_3391_neg.log`). Allí el Algoritmo V no completa con $L_0$ de masa máxima.
Cada pila contada pasó el verificador de `PU/nucleo.py` contra $h$.

| Prueba | Programa y registro | Resultado |
|---|---|---|
| Reglas de `MA` sin geometría (`control_final.resolver`) | `prueba_ma.py`, `prueba_ma.log` | 9 de 9: arena 1, otra terminal 8 |
| Reglas de `MA` con la geometría de ejemplo | `prueba_ma_geo.py`, `prueba_ma_geo.log` | 9 de 9: arena 1, haz 5, otra terminal 3 |
| Algoritmo V con otra recta terminal | `prueba_terminal.py`, `prueba_terminal.log` | 9 de 9 |
| Los 71 perfiles del catálogo sin pila en `exp_v3.log`, con otra terminal | `prueba_terminal2.py`, `prueba_terminal2.log` | 43 de 71: los 9 con $b'<0$ y 34 con $b'\ge0$ |
| Los 28 restantes, con la pila fina de `MA` (`control_todo.pila_fina`) | `prueba_ma28.py`, `prueba_ma28.log` | 28 de 28 |

Detalle con $L_0$ de masa máxima:
- $n=13$, $K=5$, masas $4^{13},3,3$. La receta arena arma dos pisos finos, $(3,2,2,1^5)$ y $(2,3,3,3)$. El Algoritmo V falla allí en el paso 5.
- Cinco perfiles con $n=17$, $K=8$ y dos rectas de masa 7. La receta haz usa el piso fino real $(6,6,2,2)$ y cadenas propias.
  Es un recorte de las dos rectas de masa 7 con apoyo fijado. El Algoritmo V prueba ese recorte y falla en el paso 4.
- Tres perfiles con $n=15$, $K=7$, $\sigma=2$. Las reglas de `control_final.resolver` no los arman con $L_0$ de masa máxima.

Detalle con otra terminal:
- $n=17$: la recta de masa 7 da $H=10$. El Algoritmo V arma una pila toda gruesa en cuatro perfiles.
  El quinto tiene masas $7,7,6,6,6,4^7,3,3$. Allí usa la recta de masa 6, $f=1$ y el recorte $(7,7)$.
- $n=15$: la recta de masa 6 da $H=9$ y $f=1$, con piso fino $(3,2,2,2,2,2,1)$.
- $n=13$: la recta de masa 4 da $H=9$ y $f=1$, con piso fino $(2,2,1^8)$.

**Corrección del Algoritmo V.** Se agrega la regla de `MA`: si falla con la recta de masa máxima, probar las otras rectas terminales.
Con esa regla completa en los 3.391 perfiles con $b'<0$. **Evidencia**, no prueba.
El Teorema V no usa que $L_0$ tenga masa máxima. La Proposición V1 sí lo usa.
Catálogo entero: D′ fino, Algoritmo V y otra terminal dan 5.957 de 5.985. La pila fina de `MA` cubre los otros 28.
Esos 28 tienen un solo punto exterior, o una sola recta secundaria de masa $\ge3$.

**Lectura.** Fijemos $L_0$ de masa máxima y no usemos la geometría. Las dos rutas fallan en ocho perfiles comunes.
La causa probable es la pared (sección 12): partes finas grandes que piden apoyo.
Cambiar de recta terminal cambia la paridad de $H$ y quita los pisos finos difíciles.
En los tres casos de $n=15$ ninguna ruta arma M↑ con $L_0$ de masa máxima.
