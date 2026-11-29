# D′ grueso: balance, caída de la regla M y una familia nueva

Fecha: 28 de noviembre de 2026.
Carpeta: `avances-2026-11-28/dprima-grueso/`.
`PU` abrevia `avances-2026-11-28/pesos-uno-y-dos`. `EST` abrevia `avances-2026-11-28/estrategia`.

## 0. Resumen

| Enunciado | Estado |
|---|---|
| Lema B: balance entre partes finas y área gruesa | Probado. Control: 6.344 pilas. |
| Proposición 3.1: condición necesaria de la regla M | Probado. |
| Conjetura 10.4 (regla M para $b'<0$) | **Falso.** Tres contraejemplos del catálogo de 9 puntos. |
| Conjetura M↑: mismos pisos gruesos, pero arriba | Evidencia. 3.391 de 3.391 perfiles y 300 de 300 al azar. |
| Lema P: cadenas de particiones dan PVE | Probado. |
| Teorema F6: unidades en una recta, demás rectas de masa $\le 6$ | Probado. Control: 14.596 ideales. |
| Corolario F6.1: parábolas con direcciones mixtas | Probado. Familia infinita nueva. |
| Lema N: obstrucción para el Teorema I | Probado. |
| D′ grueso general; Conjetura G0 ($\sigma=0$ da pila toda gruesa) | Abierto. Evidencia: 1.108 de 1.108. |

La Conjetura 10.4 es falsa. La falla no contradice a Stanley.
Los tres contraejemplos cumplen el Teorema D. Además admiten otras pilas, verificadas contra $h$.
La familia nueva cubre geometrías con $b'<0$ fuera de U, U4, D, D6, 10.1, 10.1′ y C1 a C6.
(Corrección de la revisión: con $x\le8$ puntos fuera de $L_0$ la cubre `OCHO_EXTERIORES_COMUNES`; la novedad de F6.1 empieza en $q=9$.)
Fuera de G lo comprobé por cómputo hasta $q=13$.

## 1. Marco

$N$ tiene rango tres y pesos en $\{1,2\}$. $n$ es la masa total.
$L_0$ es la recta terminal, de masa $K$. Escribimos $H=n-K$.
$\lambda_\mu$ cuenta las rectas distintas de $L_0$ con masa $\mu$. $\Lambda_l$ cuenta las de masa $\ge l$.
Una PVE es una lista de pisos $(\tau_s,\pi_s)$ con $\tau_s\in\{1,2\}$ (ver `EST/PROPUESTA.md`, sección 1).
$x_c$ e $y_c$ cuentan partes de tamaño $c$ en pisos finos y gruesos.
Usamos el Lema 7.1 de `PU/RESULTADO.md`. La pila realiza $H_N$ si y sólo si
$$x_c+y_c+y_{c-1}=\Lambda_{c+1}\qquad(c\ge2).\tag{7.1}$$
La prueba de (7.1) no usa que $L_0$ sea máxima. Sólo usa que el último piso suma $K$.
Escribimos $\tau(2m)=m(m-1)$, $\tau(2m+1)=m^2$ y $T=\sum_{L\ne L_0}\tau(w_L)$.
$A_T$ es el área de los pisos gruesos: la suma de sus totales $W_s$.
$\sigma$ es el de la Proposición 9.1 de `PU`, con $h=\lfloor H/2\rfloor$.

## 2. Lema B: balance

**Lema B.** En toda PVE que realiza $H_N$ vale
$$\sum_{c\ge1}\Big\lceil\tfrac{c-1}{2}\Big\rceil\,x_c \;=\; T-A_T .$$
**Probado.**

*Prueba.* Fijemos los $x_c$. Las ecuaciones (7.1) determinan los $y_c$ desde arriba.
Para $c$ grande, $y_c=0$. Las ecuaciones son lineales.
Con $x=0$ la solución es la de la Proposición 9.1: $\sum_c c\,y_c=T$.
Una unidad extra en $x_c$ cambia $y_{c-1},y_{c-2},y_{c-3},\dots$ en $-1,+1,-1,\dots$.
Los $y_{c'}$ con $c'\ge c$ no cambian.
Así $\sum_i i\,y_i$ cambia en $-(c-1)+(c-2)-\cdots=-\lceil (c-1)/2\rceil$.
Por linealidad, $A_T=\sum_c c\,y_c=T-\sum_c\lceil (c-1)/2\rceil x_c$. $\square$

*Lectura.* Una parte fina de tamaño $c$ consume $\lfloor c/2\rfloor$ unidades de presupuesto.
Las unidades finas consumen cero.
Un piso fino de total $W$ aporta a lo sumo $\lfloor W/2\rfloor$.
Así, una PVE con ese patrón de espesores exige
$$0\le T-A_T\le\sum_{s\ \text{fino}}\lfloor W_s/2\rfloor .\tag{B}$$

*Control* (`balance.py`, `balance.log`). La igualdad vale en las 6.344 pilas guardadas.

## 3. La regla M cae

**Proposición 3.1.** Supongamos $H$ impar. La regla M pone $g=(H-1)/2$ gruesos y un fino arriba.
Esa PVE existe sólo si $\sigma\le K$.
Si $H$ es par y $\sigma>0$, la regla M existe sólo si $\sigma\le 2K$. **Probado.**

*Prueba.* Con $H$ impar, la cuenta por pares de la Proposición 9.1 da $2(A_T-T)=\sigma-K$.
La rehicimos con $h=g$: aparece $2A_T=\binom n2-\binom K2-n+g+1$.
El Lema B da $\sum\lceil (c-1)/2\rceil x_c=(K-\sigma)/2$. El lado izquierdo es $\ge0$.
Con $H$ par, los gruesos van de $n-2$ a $K+2$. Entonces $T-A_T=K-\sigma/2\ge0$. $\square$

**Contraejemplos a la Conjetura 10.4.** Los tres son espacios lineales de 9 puntos del catálogo.
El índice es la posición en `catalog3_9.pkl`. Sus rectas de tres puntos son:

| Índice | Dobles | Rectas de tres puntos | $n$ | $K$ | $b'$ | $\sigma$ |
|---|---|---|---|---|---|---|
| 70 | 0,1,2,3 | 078, 168, 258, 267, 348, 357, 456 | 13 | 4 | −1 | 6 |
| 97 | 0,1,2,3 | 078, 158, 167, 248, 257, 347, 368, 456 | 13 | 4 | −2 | 6 |
| 147 | 0,1,2,4 | 058, 067, 138, 157, 237, 268, 456, 478 | 13 | 4 | −1 | 8 |

En los tres $H=9$ y $\sigma>K=4$. La Proposición 3.1 prohíbe la regla M.
Cuenta directa para el primero: toda recta pesa $\le4$. Entonces $y_c=0$ para $c\ge3$.
(7.1) da $y_2=11-x_3$ e $y_1=10+2x_3$. Luego $x_2=-1-x_3<0$.
El MILP del autor anterior también declara infactible la regla M (`contra_M.log`).

*Stanley vale en los tres.* Cumplen el Teorema D: toda recta pesa $\le4$.
Las unidades tienen rango tres, o tres unidades son colineales.
Además, `contra_M.py` halló pilas con otros patrones. Las verificó contra $h$ calculado desde la geometría.
Por ejemplo, el patrón $(1,1,1,1,1,2,2)$ sirve en los tres.

*Alcance en el catálogo* (`reglaM_cat.py`, `reglaM_*.log`, `balance.log`).
Hay 3.391 perfiles distintos con $b'<0$, de 7 a 9 puntos y pesos 1 y 2.
La regla M da pila verificada en 3.388. Falla exactamente en los tres de la tabla.
Son los únicos perfiles con $H$ impar y $\sigma>K$. Ninguno tiene $H$ par y $\sigma>2K$.
**Evidencia:** en el catálogo, la regla M funciona si y sólo si pasa la Proposición 3.1.

## 4. La regla M↑

**Regla M↑.** Usa el mismo $g$ de la regla M. Pone los pisos finos abajo y los gruesos arriba.

**Proposición 4.1.** Para M↑, el presupuesto del Lema B vale $(n-1-\sigma)/2$ si $H$ es impar.
Vale $n-2-\sigma/2$ si $H$ es par y $\sigma>0$.
(B) se cumple si y sólo si $\sigma\le n-1$, o $\sigma\le 2n-4$, respectivamente. **Probado.**

*Prueba.* Bajar un piso fino resta uno al total de cada grueso de encima.
Con $H$ impar, $A_T$ baja en $g$. Así $T-A_T=(K-\sigma)/2+g=(n-1-\sigma)/2$.
El piso fino de abajo suma $n-1$ y aporta hasta $\lfloor (n-1)/2\rfloor$.
Con $H$ par, los dos finos suman $n-1$ y $n-2$. Aportan hasta $n-2$. $\square$

*Lectura.* M arriesga el presupuesto en un piso de total $K$. M↑ lo hace en un piso de total $n-1$.

**Conjetura M↑.** Si $b'<0$, la regla M↑ admite una PVE. **Evidencia:**
- catálogo: 3.391 de 3.391 perfiles con $b'<0$, todos verificados contra $h$ (`reglaMa_cat.py`, `reglaMa_0_3391.log`);
- al azar: 300 de 300 geometrías de $\mathrm{PG}(2,q)$, $q\in\{3,5,7\}$, $n\le30$, verificadas contra $h$ de la geometría (`azar_Marriba.py`, `azar_Marriba_1.log`).

No está probada. Su núcleo es la Conjetura G0 de la sección 7.

## 5. Lema P: cadenas de particiones

**Lema P.** Sean $\tau_1,\dots,\tau_k\in\{1,2\}$ con suma $H$. Pongamos $W_s=n-\tau_1-\cdots-\tau_s$.
Sean $\lambda^{(1)}\supseteq\cdots\supseteq\lambda^{(k)}$ particiones con $|\lambda^{(s)}|=W_s$.
Cada una tiene al menos dos partes. Escribimos cada $\lambda^{(s)}$ en orden decreciente.
Entonces $(\tau_s,\lambda^{(s)})$ es una PVE. **Probado.**

*Prueba.* Sea $P_j$ la suma de las $j$ primeras partes de $\lambda^{(s)}$. Sea $P'_j$ la de $\lambda^{(s+1)}$.
Tomamos $j<\ell(\lambda^{(s+1)})\le\ell(\lambda^{(s)})$. Entonces $P_j$ es un corte de $\lambda^{(s)}$.
La inclusión da $P'_j\le P_j$.
Además $P_j-P'_j\le\sum_i(\lambda^{(s)}_i-\lambda^{(s+1)}_i)=W_s-W_{s+1}=\tau_{s+1}$.
Esa es la regla de ventanas de la PVE. $\square$

Así basta elegir una cadena en el retículo de Young. Cada paso quita $\tau$ casillas.
Después se cuentan las partes con (7.1).

*Programa* (`filas.py`). Plantea el Lema P como programa entero chico.
Las variables cuentan filas del tablero por nivel. Hall da la dominancia entre niveles.
Resuelve un perfil en milisegundos, también con $n$ grande.

*Alcance.* Las cadenas no bastan siempre. Con la regla M resolvieron 2.956 de 3.391 perfiles (`filas_M_0_3391.log`).
Con M↑ al azar resolvieron 273 de 300. El MILP general cubrió el resto.
Las fallas necesitan partes que se dividen, como $w\to(w-1,1)$ en D′.

## 6. Teorema F6: unidades sobre una recta

**Teorema F6.** Sea $N$ de rango tres con pesos en $\{1,2\}$ y al menos una unidad.
Supongamos que todas las unidades están en una recta $L_0$.
Supongamos que toda recta $L\ne L_0$ pesa a lo sumo $6$.
Sea $x$ la cantidad de puntos fuera de $L_0$. Supongamos además
$$\text{(C)}\qquad \lambda_6=0\quad\text{o}\quad \lambda_4+\lambda_6\ge x .$$
(C) vale si $L_0$ tiene al menos dos dobles.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**

$L_0$ no necesita masa máxima. No hay cota para la cantidad de puntos ni para $K$.

*Prueba.* Sean $X$ los puntos fuera de $L_0$. Todos son dobles.
Sean $u_0$ las unidades y $a_0$ los dobles de $L_0$.
Vale $n=2x+2a_0+u_0$ y $K=2a_0+u_0$. Además $H=2x$.

*Paso 1: tipos de rectas.* Una recta $L\ne L_0$ corta a $L_0$ en a lo sumo un punto.
- Por una unidad: $1+2|L\cap X|\le6$. Pesa $3$ (tangente) o $5$ (secante).
- Por un doble de $L_0$: pesa $4$ ($\{p,y\}$) o $6$ ($\{p,y,y'\}$).
- Sin punto de $L_0$: pesa $4$ ($\{y,y'\}$) o $6$ ($\{y,y',y''\}$).

Ponemos $E=\lambda_5$ y $F=\lambda_6$.

*Paso 2: partes pedidas.* Usamos sólo pisos gruesos, $j=1,\dots,x$, de total $T_j=n-2j$.
(7.1) con $x_c=0$ pide $y_4=F$, $y_3=E$, $y_2=\lambda_4+F$, $y_1=\lambda_3+E$.
En efecto: $y_2+y_1=\Lambda_3$, $y_3+y_2=\Lambda_4$, $y_4+y_3=\Lambda_5$ e $y_4=\Lambda_6$.

*Paso 3: dos conteos.* Cada unidad $u$ reparte $X$ entre sus rectas. Da $\lambda_3(u)+2\lambda_5(u)=x$.
Sumando, $\lambda_3=u_0x-2E$. Contamos pares de $X$ y pares (doble de $L_0$, punto de $X$):
$$\binom x2+a_0x=\lambda_4+E+3F.\tag{6.1}$$
Un par de $X$ está en una secante, en $\{p,y,y'\}$, en $\{y,y'\}$ o en $\{y,y',y''\}$. La última aporta tres pares.
Un par $(p,y)$ está en $\{p,y\}$ o en $\{p,y,y'\}$. La última aporta dos pares.

*Paso 4: cota de las secantes.* Ordenamos $X$ como $y_1,\dots,y_x$.
Las secantes por $y_i$ hacia puntos anteriores pasan por unidades distintas.
Cada una contiene un solo punto anterior. Entonces son a lo sumo $\min(u_0,i-1)$. Así
$$E\le\sum_{i=0}^{x-1}\min(u_0,i).\tag{6.2}$$

*Paso 5: pisos.* Ponemos $R_j=x-j+a_0$. El piso $j$ lleva $f_j$ cuatros, $t_j$ doses, $s_j$ treses y $u_0-s_j$ unos.
Exigimos $2f_j+t_j+s_j=R_j$. Entonces su total es $2R_j+u_0=n-2j$.
- Treses: $b_j=\min(u_0,R_j,u_0+R_j-2)$. Llenamos voraz desde $j=1$: $s_j=\min(b_j,\text{resto})$.
  Vale $\min(u_0,x-j)\le b_j$, porque $|L_0|\ge2$ y $u_0\ge1$. Por (6.2), los treses caben.
  $b_j$ no crece con $j$. Entonces $s_j$ no crece.
- Cuatros: voraz desde $j=1$, con $f_j\le\lfloor (R_j-s_j)/2\rfloor$.
  La capacidad es al menos $\big(\sum_j(R_j-s_j)-x\big)/2=(3F+\lambda_4-x)/2$, por (6.1).
  Por (C) es al menos $F$. Si $a_0\ge2$: $\lambda_4+\lambda_6\ge a_0x/2\ge x$, por la segunda cuenta de (6.1).
- Doses: $t_j=R_j-s_j-2f_j\ge0$. Por (6.1), suman $\lambda_4+F$.
- Unos: suman $u_0x-E=\lambda_3+E$, por el paso 3.

Cada piso tiene al menos dos partes. Si $R_j>s_j$, tiene $u_0\ge1$ impares y otra parte.
Si $R_j=s_j$, la cota $b_j$ da $u_0\ge2$. El último piso suma $n-2x=K$.

*Paso 6: anidamiento.* El orden de cada piso es: cuatros, doses, impares.
Sea $l'$ un corte del piso $j+1$. Buscamos un corte del piso $j$ en $[l',l'+2]$.
En el piso $j$, los huecos entre cortes miden a lo sumo tres, salvo dentro de los cuatros.
Así sólo fallan las posiciones $4i+1$ con $i<f_j$ (Lema Z de `avances-2026-11-28/rectas-de-tres`).
Los cortes del piso $j+1$ entre cuatros y doses son pares.
Los cortes impares del piso $j+1$ están después de su comienzo de impares $B_{j+1}$.
Vale $B_{j+1}-(4f_j-2)=2(s_j-s_{j+1}+t_j)\ge0$, porque $s$ no crece.
Entonces ningún corte cae en $4i+1$ con $i<f_j$. Las ventanas se cumplen.

*Paso 7: cierre.* La lista es una PVE con todos los espesores iguales a dos.
Los pasos 2 y 5 dan (7.1). El Lema 1 de `EST/PROPUESTA.md` da un ideal puro que realiza $H_N$. $\square$

**Observación (el caso $F=0$ ya estaba cubierto).** Sin rectas de masa seis vale el Teorema I de `PU`.
Usamos la base 3 con $m=L_0$ y ápice $y_1$. Insertamos $y_2,\dots,y_x$ como dobles.
Sus grupos pesan a lo sumo tres. La novedad está en las rectas de masa seis.

**Lema N (obstrucción para el Teorema I).** Supongamos que toda clase $p$ tiene dos rectas con $w(L)-a_p\ge4$.
Supongamos $b'<0$ y pesos 1 y 2 presentes. Entonces el Teorema I de `PU` no aplica con ninguna base ni orden.
Tampoco aplican U, U4, D ni D6, que se prueban con el Teorema I. **Probado.**

*Prueba.* La última clase insertada $p_r$ ve a todas las demás.
Sus grupos son $L-p_r$, de peso $w(L)-a_{p_r}$.
Las condiciones (a) y (b) admiten un solo grupo de peso mayor que tres. La hipótesis da dos.
Sin inserciones, $N$ sería una base. La base 1 pide pesos uno. La base 2 pide un peso común.
La base 3 pide un solo punto fuera de una recta. La base 4 pide C6, que exige $b'\ge0$. $\square$

*Corrección de la revisión.* En la base 3, el punto $x$ sólo tiene grupos $\{p\}$ de peso $a_p\le2$. Eso contradice la hipótesis.
U con $t\le1$ no se prueba con el Teorema I. Pero la hipótesis excluye U, U4, D y D6 de modo directo.
Una unidad con dos rectas de masa $\ge5$ viola U y U4. Un doble con dos rectas de masa $\ge6$ viola D y D6.

**Corolario F6.1 (parábolas).** Sea $q\ge7$ impar y $X=\{(t,t^2)\}$ en $\mathrm{AG}(2,q)$.
Sea $L_0$ el conjunto de las $q$ pendientes finitas. Elegimos $u_0\ge2$ pendientes como unidades.
Las demás $a_0=q-u_0\ge3$ pendientes y los puntos de $X$ son dobles.
Entonces vale Stanley. Esta familia queda fuera de todos los resultados previos que conozco. **Probado.**

*Prueba.* $X$ es un arco. La secante de $(t,t^2)$ y $(t',t'^2)$ tiene pendiente $t+t'$.
Por una pendiente pasan $(q-1)/2$ secantes y una tangente. Una secante pesa $5$ o $6$.
$L_0$ tiene $a_0\ge2$ dobles. Se aplica el Teorema F6.
Novedad, con el Lema N:
- un punto de $X$ tiene secantes en $q-1$ pendientes; al menos dos son dobles y pesan seis;
- una pendiente tiene a $L_0$ y $(q-1)/2\ge3$ secantes, con grupos de peso $\ge4$;
- $b'=-\binom q2+q-a_0(q+1)/2<0$.

Quedan fuera 10.1 y 10.1′ (una sola unidad), C1 y las rectas de tres ($|L_0|=q$), C2 (no hay punto común).
También C3 y C4 (una clase excepcional), C5 (unidades colineales) y C6 ($b'<0$).
Hay $2q\ge14$ puntos: no la cubre el cómputo de diez puntos. $\square$

*Corrección de la revisión (novedad).* Con $q=7$ la familia ya estaba cubierta.
`continuacion-ponderada/local/SEIS_EXTERIORES_COMUNES.md` admite hasta siete puntos de peso común fuera de una recta con pesos libres.
`continuacion-ponderada/local/OCHO_EXTERIORES_COMUNES.md` admite hasta ocho.
Aquí $X$ tiene $q$ puntos dobles fuera de $L_0$. La novedad vale sólo para $q\ge9$.
Por la misma razón, toda instancia de F6 con $x\le8$ ya estaba cubierta. En particular, todas las del catálogo de 9 puntos.

La construcción G (Proposición 9.2 de `PU`) tiene hipótesis numéricas.
Comprobé que no aplica para $q\in\{7,11,13\}$ y todo $u_0$ (`novedad_f6.log`). Para $q$ mayor es **evidencia**.

Vale lo mismo con cualquier arco de cualquier plano afín. Las pendientes secantes pueden ser unidades o dobles.
Las pendientes no secantes, si están, deben ser dobles. Hay que revisar (C) y el Lema N en cada caso.
*Corrección de la revisión.* F6 no pide que las pendientes no secantes sean dobles. Lo pide sólo el Lema N.
Con $q$ par el Lema N falla siempre: la pendiente del núcleo tiene un solo grupo de peso $\ge4$, el de $L_0$.

**Controles** (verificador `PU/nucleo.py`: cierre, pureza y función de Hilbert contra $h$ de la geometría).

| Control | Programa | Resultado |
|---|---|---|
| Catálogo de 4 a 9 puntos, todos los pesos 1 y 2 | `control_f6.py catalogo` | 14.384 instancias de F6, 14.384 ideales correctos |
| Arcos al azar en $\mathrm{AG}(2,q)$, $q\in\{5,7,11\}$ | `control_f6.py azar 1 200` | 200 de 200 correctos; 56 con la obstrucción del Lema N |
| Parábolas $q\le13$, $n\le50$ | `control_f6.py parabolas` | 12 de 12 correctos |
| Novedad de las parábolas, $q\in\{7,11,13\}$ | `novedad_f6.py` | 19 de 19: Lema N, sin G, sin C6, sin C2 |
| Caso $F=0$ (versión previa F5) | `control_f5.py`, `parabolas_f5.py` | 2.201 + 150 + 8 ideales correctos |

En el catálogo, 12.210 instancias tienen rectas de masa seis. 56 cumplen el Lema N con $u_0\ge2$.

## 7. Qué queda abierto

- **Conjetura G0.** Si $H$ es par y $\sigma=0$, existe una PVE toda gruesa.
  Evidencia: los 1.108 perfiles del catálogo con $b'<0$, $H$ par y $\sigma=0$ (MILP, `reglaM_*.log`).
  La segunda revisión observó lo mismo en 1.439 casos chicos.
- G0 y una versión con presupuesto darían la Conjetura M↑. El Lema B fija el presupuesto de los pisos finos.
- $\sigma=0$ tiene lectura geométrica: $\sigma=\sum_{L\ne L_0}\lfloor u_L/2\rfloor-\lfloor U_e/2\rfloor$.
  $U_e$ cuenta las unidades fuera de $L_0$. Vale $\sigma=0$ si todas las unidades están en $L_0$.
- F6 usa partes hasta cuatro. Con rectas de masa siete aparecen partes de cinco. El anidamiento deja de ser automático.
  Hace falta un D′ grueso con cadenas. INTENTOS describe la reducción a cadenas de haz.

## 8. Archivos

| Archivo | Contenido |
|---|---|
| `perfiles.py`, `perfiles_9.json` | perfiles únicos del catálogo, $b'$ y $\sigma$ |
| `reglaM_cat.py`, `reglaM_0_1700.log`, `reglaM_1700_3391.log` | regla M en el catálogo (MILP de `PU`) |
| `reglaMa_cat.py`, `reglaMa_0_3391.log` | regla M↑ en el catálogo |
| `azar_Marriba.py`, `azar_Marriba_1.log` | regla M↑ al azar, $n\le30$ |
| `contra_M.py`, `contra_M.log` | contraejemplos: geometría, $h$, patrones que sí sirven |
| `balance.py`, `balance.log` | Lema B y Proposición 3.1 en datos |
| `filas.py`, `prueba_filas.py`, `filas_M_0_3391.log` | Lema P como programa entero |
| `f6.py`, `control_f6.py`, `control_f6_*.log`, `novedad_f6.py`, `novedad_f6.log` | Teorema F6 y controles |
| `f5.py`, `control_f5.py`, `control_f5_azar_1.log`, `parabolas_f5.py`, `parabolas_f5.log`, `novedad_f5.py`, `novedad_f5.log` | caso $F=0$ |

Los programas importan `PU/nucleo.py`, `PU/pilas_milp.py` y `PU/gruesos_cortos.py` sólo para leer.
El cómputo pesado pasó por la cola de la Mac.

## 9. Segunda ronda: G0 con D′ dilatado, desigualdades y extensión de F6

| Enunciado | Estado |
|---|---|
| Teorema 9.1 (criterio G0-B): D′ dilatado de $S-U$ con cola impar | Probado como criterio. Control: 2.593 de 2.593 ideales. |
| El criterio de colas nunca falló bajo sus hipótesis | Evidencia: 2.313 del catálogo y 280 al azar. |
| Conjetura G0 completa | Abierto. |
| Desigualdades D1, D2, D3, D4, D5 | Probado. Sin fallas en 217.157 instancias del catálogo y 3.999 al azar. |
| Análogos gruesos de (2): (2T) y $\Lambda_3\ge h$ | Falso. Testigo de 9 puntos con un doble. |

### 9.1. Teorema 9.1: unidades como defectos de una dilatación

**Hipótesis.** $N$ tiene pesos en $\{1,2\}$ y al menos una unidad. Todas las unidades están en una recta $L_0$.
Toda recta por una unidad, salvo $L_0$, pesa a lo sumo $5$.
Sea $S'$ el espacio simple de los dobles. Sus rectas son las trazas $L-U$ con dos o más puntos.
$S'$ tiene rango tres y $L_0'=L_0-U$ es una recta de $S'$ de tamaño máximo.
No hay cota para las demás rectas.

**Construcción.** Corremos D′ sobre $S'$ con recta principal $L_0'$.
Armamos los pisos como en la sección 4 del informe, con dos reglas de orden.
Al principio van los ladrillos y después las unidades.
Si un paso quita una unidad suelta, quitamos una que no esté en la cola final.
Sea $r_j$ la cantidad de unidades al final del piso fino $j$. Ponemos $r_0=\infty$.
Sea $E$ la cantidad de secantes $\{u,y,y'\}$ por unidades.

**Teorema 9.1.** Supongamos $\sum_j\min(r_j,r_{j-1},u_0)\ge E$. Elegimos $s_j\le\min(r_j,r_{j-1},u_0)$ con suma $E$.
El piso grueso $j$ es la dilatación del piso fino $j$, con estos cambios:
sus $s_j$ últimas partes, que son doses, pasan a tres; al final van $u_0-s_j$ unos.
Entonces la lista es una PVE toda gruesa y realiza $H_N$. **Probado.**

*Prueba.* Sea $x=|S'|-|L_0'|$ y $R_j=|S'|-j$. El piso fino $j$ suma $R_j$.
El piso grueso suma $2R_j+s_j+(u_0-s_j)=n-2j$. Hay $x=H/2$ pisos. El último suma $K$.

*Conteo.* Las rectas de $S'$ distintas de $L_0'$ son de dos clases.
Unas son las rectas de $S$ sin unidades. En $N$ pesan $2|L|$ y piden partes gruesas $2c$, $1\le c<|L|$.
Las otras son los pares $\{y,y'\}$ de las secantes. D′ les da una sola parte, de tamaño uno.
D′ da partes finas de tamaño $c\ge1$ en cantidad igual a las rectas de $S'$ de tamaño $\ge c+1$.
Para $c\ge2$ sólo cuentan las rectas sin unidades. La dilatación da sus partes $2c$.
De los doses, $E$ pasan a tres. Quedan tantos doses como rectas sin unidades.
Los unos suman $u_0x-E=\lambda_3+\lambda_5$, por la partición de cada haz de unidad (sección 6, paso 3).
Las partes coinciden con la solución toda gruesa de (7.1).

*Anidamiento.* Sea $T_j=R_j-r_j$, el comienzo fino de la cola. En el piso grueso la cola empieza en $2T_j$.
Antes de $2T_j$, los cortes gruesos son el doble de los finos. Desde $2T_j$, las partes miden a lo sumo tres.
Sea $l'$ un corte del piso $j+1$.
- Si $l'\ge 2T_j-2$: $[l',l'+2]$ contiene a $2T_j$ o cae en una cola de huecos $\le3$.
- Si $l'<2T_j-2$: $l'$ no está en la zona marcada del piso $j+1$.
  Esa zona empieza en $2(R_{j+1}-s_{j+1})\ge 2T_j-2$, porque $s_{j+1}\le r_j$.
  Entonces $l'=2l$ con $l$ corte fino. D′ da un corte fino viejo en $\{l,l+1\}$.
  Ese corte está antes de $T_j$. Su posición gruesa es exacta. Dista a lo sumo dos.

Cada piso tiene al menos dos partes. El Lema 1 de `EST/PROPUESTA.md` cierra la prueba. $\square$

*Alcance* (`g0b.py`, `control_g0b.py`, `control_g0b_catalogo.log`, `control_g0b_azar.log`).
- Catálogo de 5 a 9 puntos: 2.313 instancias con las hipótesis. El criterio valió en todas. 2.313 ideales correctos.
- Subconjuntos al azar de $\mathrm{AG}(2,q)\cup\ell_\infty$, $q\in\{5,7\}$: 280 con las hipótesis, 280 ideales correctos.
  168 quedan fuera de F6. 136 quedan fuera de F6 y cumplen la obstrucción del Lema N.

*Relación con G0.* Las hipótesis dan $H$ par y $\sigma=0$, con $\sigma$ calculado sobre $L_0$. El teorema es el D′ dilatado de la consigna.
Las unidades son defectos: cada una convierte un doble de cola en tres y agrega un uno.
Falta probar que el criterio de colas vale siempre. También faltan unidades fuera de $L_0$ y rectas de unidad más pesadas.

### 9.2. Extensión de F6

F6 pedía masa $\le6$ en toda recta distinta de $L_0$. El Teorema 9.1 levanta esa cota para las rectas sin unidades.
Esas rectas pueden ser arbitrarias, si $L_0-U$ sigue siendo máxima en $S'$.
A cambio pide D′ en $S'$ y el criterio de colas.
Las rectas por unidades siguen con masa $\le5$, como en F6.
No obtuve una extensión que contenga a F6 entero. F6 no pide que $L_0-U$ sea máxima.

### 9.3. Desigualdades

$L_0$ es una recta de masa máxima $K$. Ponemos $k=n-K$ y $h=\lfloor k/2\rfloor$.
Para $L\ne L_0$, $w_L$ es su masa. $J=\max_{L\ne L_0}w_L-2$. $b$ cuenta todas las rectas secundarias.
$|L|$ cuenta clases. Para $i\ge1$:
$$\beta_i=\#\{L\ne L_0:w_L\ge i+2\},\quad R_i=\sum_{L\ne L_0}(w_L-1-i)^+,$$
$$\beta^T_i=\#\{L\ne L_0:w_L\ge i+3\},\quad R^T_i=\sum_{L\ne L_0}\Big\lceil\tfrac{w_L-2-i}{2}\Big\rceil^+ .$$
$R^T_i$ cuenta las partes de tamaño $\ge i+1$ de la pila toda gruesa (Proposición 9.1 de `PU`).

**D1.** $J\le k$. **Probado.** $J\le k-1$ es **falso** (2.196 fallas en el catálogo).
*Prueba.* $L$ corta a $L_0$ en a lo sumo una clase, de peso $\le2$. Fuera de $L_0$ tiene masa $\ge w_L-2$.

**D2 (análogo de (1)).** $R_i-k\le 2\binom{\beta_i}2-(i-1)\beta_i$. **Probado.**
La forma sin pesos $R_i-k\le\binom{\beta_i}2-i\beta_i$ es **falsa** (141.472 fallas).
*Prueba.* Sean las $B=\beta_i$ rectas con $w_L\ge i+2$. Cada una tiene masa $\ge w_L-2$ fuera de $L_0$.
Una clase exterior de peso $a$ en $v$ de ellas se cuenta $v$ veces en lugar de una.
El exceso es $a(v-1)\le2\binom v2$. Dos rectas se cortan en a lo sumo una clase.
Así $\sum(w_L-2)\le k+2\binom B2$. Restamos $(i-1)B$. $\square$

**D3 (análogo grueso de (1)).** $R^T_i-h\le\binom{\beta^T_i}2-\Big\lceil\tfrac{(i-1)\beta^T_i-(k\bmod2)}{2}\Big\rceil$. **Probado.**
La forma $R^T_i-h\le\binom{\beta^T_i}2-i\beta^T_i$ es **falsa** (181.162 fallas).
*Prueba.* Para $w\ge i+3$ vale $\lceil (w-2-i)/2\rceil\le (w-1-i)/2$. Sumamos y usamos la prueba de D2:
$R^T_i\le\big(k+2\binom B2-(i-1)B\big)/2$. Restamos $h=(k-(k\bmod2))/2$. El lado izquierdo es entero. $\square$
D3 es la cota de vida que necesitaría un D′ grueso. Tiene holgura cero en el catálogo.

**D4.** $b+1\ge$ cantidad de clases. **Probado:** es la prueba del Lema 1 del informe sobre el espacio simple subyacente.

**D5.** Para toda recta secundaria $L_1$: $b\ge(|L_0|-1)(|L_1|-1)+1$. **Probado** como en el Lema 1 del informe:
los pares de $(L_0\setminus L_1)\times(L_1\setminus L_0)$ dan rectas distintas.

**Análogos gruesos de (2): falsos.** Probé $\Lambda_3\ge\lfloor h/2\rfloor+\binom{J_T}2+J_T$, con $J_T=\lceil (J+2)/2\rceil-2$.
Probé también $\Lambda_3\ge h$. Fallan 2 y 25 veces en el catálogo.
Testigo para ambas: índice 379 del catálogo de 9 puntos, con el punto 8 doble.
Ahí $n=10$, $K=6$, $h=2$ y sólo una recta secundaria pesa $\ge3$.
Lectura: en la pila gruesa, el papel de $b$ no lo cumplen las partes chicas. Lo cumple $\sigma$, que puede ser cero.
Un D′ grueso no tendrá desperdicio libre. El Lema B lo dice exacto: con $\sigma=0$ el área sobra cero.

*Registros:* `desigualdades.py`, `desigualdades_catalogo.log`, `desigualdades_azar.log`, `testigos_desig.py`, `testigos_desig_dobles.py` y sus `.log`.

## 10. Tercera ronda: colas, unidades virtuales y una reducción a D′

| Enunciado | Estado |
|---|---|
| Proposición 10.1: $E\le\min(B,C,b^{2}_{\mathrm{ext}})$ sin usar D′ | Probado. |
| Conjetura 10.2 (colas): enunciado sólo sobre D′ de $S'$ | Evidencia. 769.233 casos sin falla. |
| Lema 10.4: dinámica de las colas con la regla de orden | Probado. |
| Teorema 10.5: colas con etiquetas distintas y $u_0$ grande | Probado. Control: 550 ideales correctos. |
| Lema 10.6: migración de unidades | Probado. |
| Teorema 10.7 (criterio G0-C): unidades emparejadas en puntos virtuales | Probado como criterio. Control: 35.200 de 35.200. |
| Teorema 10.8: G0-C sin tope por unidad | Probado con una hipótesis sobre D′ (etiquetas distintas). Control: 230 de 230. |
| Conjetura 10.9 (pérdida): $\sum_j(U_j-\min(r_j,r_{j-1}))\le x-1$ | Evidencia. 8.983 de 8.983. Probado con etiquetas distintas. |
| Versión numérica de 10.2 | **Falso.** Testigo de 27 puntos. |
| Cotas por piso de las colas | **Falso.** Testigos guardados. |
| Condición de colas del Teorema 9.1 siempre | Abierto. Reducido a 10.2. |
| G0 completa y M↑ | Abierto. |

Resumen de la ronda. No probé que la condición de colas valga siempre.
La reduje a dos enunciados sobre D′ de un espacio simple, sin pesos: la Conjetura 10.2 y la Conjetura 10.9.
Con la idea de unidades virtuales (Teorema 10.7) bajé la hipótesis «$L_0-U$ máxima» a «$L_0-U$ más $\lfloor u_0/2\rfloor$ puntos, máxima».
El Teorema 10.8 quita el tope por unidad. Su única hipótesis no geométrica es que D′ tenga etiquetas distintas.
La Conjetura 10.9 la quitaría.

### 10.1. Cota de $E$ sin D′

Usamos las hipótesis del Teorema 9.1. Sea $x=|X|$. Ponemos
$$B=\sum_{i=0}^{x-1}\min(u_0,i),\qquad C=u_0\lfloor x/2\rfloor .$$
$b^{2}_{\mathrm{ext}}$ cuenta las rectas de dos puntos de $S'$ que no cortan $L_0'$. $b_{\mathrm{ext}}$ cuenta todas las rectas de $S'$ que no cortan $L_0'$.

**Proposición 10.1.** $E\le\min(B,C,b^{2}_{\mathrm{ext}})$. **Probado.**

*Prueba.* $E\le B$ es (6.2). El haz de una unidad parte a $X$. Sus secantes son pares disjuntos: a lo sumo $\lfloor x/2\rfloor$.
Así $E\le C$. Cada secante $\{u,y,y'\}$ deja en $S'$ la recta $\{y,y'\}$. Esa recta no corta $L_0'$.
Secantes distintas dan pares distintos. Así $E\le b^{2}_{\mathrm{ext}}$. $\square$

**Conjetura 10.2 (colas).** Sea $S'$ simple de rango tres y $L_0'$ una recta de tamaño máximo. Corremos D′ con las reglas de orden.
Sea $A(u_0)=\sum_j\min(r_j,r_{j-1},u_0)$. Entonces $A(u_0)\ge\min(B,C,b_{\mathrm{ext}})$ para todo $u_0\ge1$.

El enunciado no menciona a $N$. Por la Proposición 10.1, implica el Teorema 9.1 sin condición.
(Corrección de la revisión: «las reglas de orden» son las dos del Teorema 9.1. La regla de la sección 10.3 no cambia nada en la práctica: en 34.524 corridas las cadenas de D′ ya salen ordenadas por primera etiqueta.)

*Evidencia* (`colas_D.py`, `colas_D_*.log`, `colas_orden.log`):
- subconjuntos al azar de $\mathrm{PG}(2,q)$, $q\in\{5,7\}$, hasta 30 puntos: 115.633 casos, cero fallas;
- catálogo de 4 a 10 puntos, toda recta máxima, todo $u_0\le x+1$: 161.576 casos, cero fallas (`colas_D_cat10.log`);
- 6.000 subconjuntos más al azar: 469.026 casos, cero fallas (`colas_D_azar.log`);
- con la regla de orden de la sección 10.3: 22.998 casos más, cero fallas.

### 10.2. Lo que cae

- **Versión numérica.** D′ sólo ve el perfil de $S'$. La cota por pares da $b^{2}_{\mathrm{ext}}\le\Psi=\binom x2-\sum_{L\ne L_0'}\binom{|L|-1}2$.
  Con $\Psi$ en lugar de $b_{\mathrm{ext}}$, la Conjetura 10.2 es **falsa**: 23 fallas en 29.083 casos (`colas_psi.log`).
  Testigo: un subconjunto de 27 puntos de $\mathrm{PG}(2,7)$, con $u_0=2$, $A=19$ y objetivo $20$.
  Una prueba de 10.2 debe usar la geometría de $S'$, no sólo su perfil.
- **Sin $b_{\mathrm{ext}}$.** Con objetivo $\min(B,C)$ es **falsa**. Testigo mínimo: el plano de Fano, $L_0'=\{0,1,6\}$, $u_0=3$, $A=5<6$ (`colas_D_sinbext_cat9.log`).
- **Sin $C$.** Con objetivo $\min(B,b_{\mathrm{ext}})$ es **falsa**: 256 fallas al azar, testigo de 27 puntos (salida de `colas_D2.py`).
- **Por niveles.** $\#\{j:\min(r_j,r_{j-1})\ge t\}\ge\min(\lfloor x/2\rfloor,\lfloor b_{\mathrm{ext}}/t\rfloor)$ para todo $t$ es **falsa** (`colas_nivel.py`). Testigo de 7 puntos.
- **Por piso.** $r_j\ge x-j$ falla en el 14 % de los pisos. (Corrección de la revisión: `colas_medir.log` da 240 de 1.404 pisos, el 17 %. El catálogo de 10 puntos da el 14 %.) $r_j\ge\min(u_0,x-j)$ falla con $u_0=1$ cerca del tope (`colas_medir.log`).
  $\min(r_j,r_{j-1})\ge\lfloor (x-j)/2\rfloor$ falla en 1.929 de 3.000 casos al azar (`colas_mitad.py`).

### 10.3. Dinámica de las colas

**Regla de orden.** Ordenamos los ladrillos iniciales por primera etiqueta decreciente, en forma estable.
La sección 4 del informe lo permite: el orden inicial es libre.

Sea $n_j$ la cantidad de etiquetas iguales a $j$, contando dos veces las de nivel uno. Sea $U_j$ la cantidad de unidades del piso $j$.

**Lema 10.4.** Valen estas afirmaciones. **Probado.**
1. $U_j=K'+x-j-\sum_{i\ge j}n_i$. Así $U_{j+1}=U_j-1+n_j$.
2. En el paso $j$, los ladrillos que pasan a tamaño uno son los de primera etiqueta $j$.
   Con la regla de orden forman el bloque final de ladrillos.
3. Una unidad del medio nace sólo cuando dos o más ladrillos pierden en el mismo paso.
4. Si todas las etiquetas menores que $x$ son distintas, no hay unidades del medio. Entonces $r_j=U_j$.
   Además $r_{j+1}-r_j\in\{-1,0,1\}$, y sube sólo en pasos de disolución.

*Prueba.* (1) El ladrillo de una cadena mide $1+\#\{\text{etiquetas}\ge j\}$ mientras su primera etiqueta es $\ge j$.
Es la cantidad de casilleros de etiquetas $\ge j$ de la cadena, con dos para el nivel uno. El resto de $W_j=K'+x-j$ son unidades.
(2) El ladrillo mide uno en el piso $j+1$ si y sólo si su primera etiqueta es $\le j$. Las etiquetas de una cadena decrecen.
Con la regla de orden, a la derecha de un ladrillo que se disuelve sólo hay primeras etiquetas $\le j$.
Las menores ya se disolvieron. Las iguales se disuelven ahora.
(3) En la sección 4, una unidad del medio nace de un perdedor que no es el último. Una disolución del bloque final se suma a la cola.
(4) Con etiquetas distintas hay a lo sumo un perdedor por paso. Por (2), un ladrillo que se disuelve es el último.
Si no hay perdedores, se quita una unidad de la cola. $\square$

**Teorema 10.5.** Supongamos las hipótesis del Teorema 9.1, la regla de orden y etiquetas menores que $x$ distintas.
Supongamos $u_0\ge\max_j\min(r_j,r_{j-1})$. Entonces vale la condición de colas. **Probado.**

*Prueba.* Con $u_0$ grande, $A=\sum_jr_j-\sum_j(r_j-r_{j-1})^+$.
Por el Lema 10.4, $r_j=U_j$ y $\sum_jU_j=b$, el total de rectas secundarias de $S'$ (sección 4 del informe).
Cada subida de $r$ es un paso de disolución $j=\ell_1<x$. Son a lo sumo $x-1$. Así $A\ge b-(x-1)$.
Escribimos $b=b_{\mathrm{mid}}+b_{\mathrm{ext}}$. $b_{\mathrm{mid}}$ cuenta las rectas secundarias que cortan $L_0'$.
Por cada $p\in L_0'$, sus rectas secundarias parten a $X$ en bloques de a lo sumo $K'-1$ puntos.
Entonces $b_{\mathrm{mid}}\ge K'\lceil x/(K'-1)\rceil\ge x$. Así $A\ge b_{\mathrm{ext}}+1>E$. $\square$

*Alcance* (`teo103.py`, `teo103.log`). De 2.584 instancias con las hipótesis del Teorema 9.1, 550 cumplen las del Teorema 10.5.
Las 550 dan ideales correctos contra $h$.

**Lema 10.6 (migración de unidades).** En un paso fino, una unidad del medio puede correrse a la derecha hasta el punto de corrimiento del paso.
El punto de corrimiento es el último perdedor, o la unidad quitada. **Probado.**

*Prueba.* Correr una unidad a la derecha baja en uno los cortes que salta. Cada corte nuevo tiene el viejo a distancia uno.
Los cortes saltados están a la izquierda del punto de corrimiento. No tenían otro corrimiento. $\square$

El lema vacía las unidades del medio en todo paso cuyo punto de corrimiento está en la cola.
Por ejemplo, en un paso sin perdedores conviene quitar la última unidad y correr las del medio. No alcanzó para una prueba general.

### 10.4. Unidades virtuales: Teorema 10.7

La idea: dos unidades de $L_0$ pesan lo mismo que un doble. Las emparejamos en puntos virtuales.

**Construcción.** Hipótesis: unidades en $L_0$, rectas por unidades de masa $\le5$, $x\ge2$.
Ponemos $t=\lfloor u_0/2\rfloor$ y $\varepsilon=u_0-2t$.
$S^\circ$ es $S'$ más $t$ puntos virtuales $v_1,\dots,v_t$ sobre $L_0'$.
Las rectas nuevas son $L_0^\circ=L_0'\cup\{v_i\}$ y los pares $\{v_i,y\}$, $y\in X$. $S^\circ$ es simple y de rango tres.
Pedimos que $L_0^\circ$ sea máxima en $S^\circ$: toda recta de $S'$ tiene a lo sumo $a_0+t$ puntos.
Corremos D′ sobre $S^\circ$ con las reglas de orden. Sea $r^\circ_j$ la cola del piso $j$ y $v_j=\min(r^\circ_j,r^\circ_{j-1})$.
Sea $Z=E+tx$. Elegimos $c_j\le v_j$ con $\sum_jc_j=Z$, y $s_j\le\lfloor (2c_j+\varepsilon)/3\rfloor$ con $\sum_js_j=E$.
El piso grueso $j$ es la dilatación del piso fino $j$ sin sus $c_j$ últimas unidades.
Al final va un bloque de total $2c_j+\varepsilon$: $s_j$ treses y $o_j=2c_j+\varepsilon-3s_j$ unos.

**Teorema 10.7.** Si existen esos $c_j$ y $s_j$, la lista es una PVE toda gruesa que realiza $H_N$. **Probado.**

*Prueba.* *Totales.* $|S^\circ|=x+a_0+t$ y $n=2|S^\circ|+\varepsilon$. El piso $j$ suma $2(|S^\circ|-j)+\varepsilon=n-2j$.
Hay $x$ pisos. El último suma $2(a_0+t)+\varepsilon=K$.

*Conteo.* Las rectas secundarias de $S^\circ$ son tres clases.
Las rectas sin unidades de $S$ (rectas pares). Los $E$ pares de secantes. Las $tx$ rectas virtuales.
D′ da partes de tamaño $c\ge2$ sólo a rectas de tres o más puntos. Son rectas pares, porque las rectas de unidad tienen a lo sumo dos puntos en $S'$.
La dilatación da sus partes $2c$. D′ da una unidad por recta secundaria. Quedan sin convertir tantas como rectas pares.
Los bloques suman $E$ treses y $\sum(2c_j+\varepsilon)-3E=u_0x-E$ unos. Es lo que pide (7.1): sección 6, paso 3.

*Anidamiento.* Es la prueba del Teorema 9.1. El bloque del piso $j+1$ empieza en $2(R^\circ_{j+1}-c_{j+1})$.
Eso es $\ge 2T_j-2$ porque $c_{j+1}\le r^\circ_j$. En la cola, todas las partes miden a lo sumo tres. $\square$
(Corrección de la revisión: falta ver que cada piso tiene dos partes. Si la base queda vacía, el bloque suma $2c_j+\varepsilon\ge4$ con partes $\le3$. Si la base tiene partes, el bloque es no vacío o la base es el piso fino entero.)

*Comparación con 9.1.* Con $u_0=1$ es el Teorema 9.1. Con $u_0\ge2$ cambian dos cosas.
(Corrección de la revisión: con $u_0=1$ el Teorema 10.7 contiene al 9.1. Se recupera con $c_j=s_j$. Además admite $s_j\ge2$ en un piso.)
La hipótesis de recta máxima es más débil: $a_0+\lfloor u_0/2\rfloor$ en lugar de $a_0$.
Desaparece el tope $u_0$ por piso: los unos salen de las rectas virtuales, no de un bloque fijo.

*Elección de $c_j$.* `g0c.py` maximiza $\sum_j\lfloor (2c_j+\varepsilon)/3\rfloor$ con un programa dinámico.
El reparto voraz falló por treses en 187 casos del catálogo. El programa dinámico, en ninguno.

*Control* (`g0c.py`, `control_g0c.py`, `control_g0c_catalogo.log`, `control_g0c_azar.log`).
- Catálogo de 5 a 9 puntos: 3.600 instancias con las hipótesis, 3.600 ideales correctos. 1.743 quedan fuera del Teorema 9.1.
- Catálogo de 10 puntos: 31.360 de 31.360 (`control_g0c_cat10.log`). 17.436 fuera de 9.1; 18 fuera de 9.1, F6 y el Teorema I.
- Al azar en $\mathrm{AG}(2,q)\cup\ell_\infty$, $q\in\{5,7\}$: 240 de 240. 68 fuera de 9.1; 13 fuera de 9.1, F6 y el Teorema I.

### 10.5. Teorema 10.8 y la conjetura de pérdida

**Teorema 10.8.** Supongamos las hipótesis de la construcción 10.4, con $u_0\ge6$.
(Corrección de la revisión: «construcción 10.4» es la de la sección 10.4. No es el Lema 10.4 ni la Conjetura 10.4 de la sección 0.)
Supongamos al menos $x-1$ rectas pares. Supongamos que D′ de $S^\circ$ tiene etiquetas menores que $x$ distintas.
Entonces existen $c_j$ y $s_j$, y vale la conclusión del Teorema 10.7. **Probado.**

*Prueba.* *Colas.* El Lema 10.4 vale para $S^\circ$. Como en el Teorema 10.5, $\sum_jv_j\ge b(S^\circ)-(x-1)$.
$b(S^\circ)$ es la suma de rectas pares, $E$ y $tx$. Con $x-1$ rectas pares o más, $\sum_jv_j\ge Z$.
Tomamos $c_j$ voraz desde abajo.
*Treses.* Los pisos con $c_j>0$ son a lo sumo $x$. Así $\sum_j\lfloor (2c_j+\varepsilon)/3\rfloor\ge(2Z-2x)/3$.
Eso es $\ge E$ si $E\le 2(t-1)x$. Por la Proposición 10.1, $E\le u_0\lfloor x/2\rfloor\le tx+x/2$.
Con $t\ge3$ vale $tx+x/2\le 2(t-1)x$. $\square$

Sin el tope por unidad, la única hipótesis que mira D′ es la de etiquetas distintas. La usa este paso:

**Conjetura 10.9 (pérdida).** Sea $S^\circ$ simple de rango tres con recta máxima. Con la regla de orden,
$$\sum_j\big(U_j-\min(r_j,r_{j-1})\big)\le x-1 .$$
Con etiquetas distintas es la cuenta de la prueba del Teorema 10.5: **probado**.
En general es **evidencia**: 3.000 de 3.000 al azar, 5.736 de 5.736 en el catálogo hasta 10 puntos (`colas_L.py`, `colas_L_cat10.log`) y 247 de 247 en las instancias de 10.7 (`teo108.log`).
Si vale, el Teorema 10.8 rige sin la hipótesis de etiquetas distintas.
Así G0 queda probada para la familia «unidades en una recta, rectas de unidad de masa $\le5$, $u_0\ge6$, $a_0+\lfloor u_0/2\rfloor$ máxima, $x-1$ rectas pares».

*Control* (`teo108.py`, `teo108.log`). 230 instancias al azar con las hipótesis del Teorema 10.8. Las 230 dan ideales correctos.
169 quedan fuera del Teorema 9.1.

### 10.6. Las hipótesis del Teorema 9.1, una por una

- **Unidades fuera de $L_0$.** El Teorema 9.1, el 10.7 y F6 no piden que $L_0$ tenga masa máxima. Sólo piden una recta con todas las unidades.
  Por el Lema σ0 de `avances-2026-11-28/m-arriba`, $\sigma=0$ obliga unidades colineales, en una recta $M$.
  Tomamos $M$ como recta terminal. La pila sigue toda gruesa: $n-w(M)$ es par.
  Para Stanley esto basta. Si G0 se lee con terminal de masa máxima, el caso $M\ne L_0$ queda abierto.
- **Rectas por una unidad de masa $\ge7$.** Cada parte de esa recta en $S'$ debe subir en uno. Son ladrillos, no unidades.
  Marcar ladrillos rompe el anidamiento fuera de la cola. Es el problema de las cadenas de haz.
  El Teorema H de `avances-2026-11-28/m-arriba` lo resuelve con hipótesis. No lo dupliqué. Las unidades virtuales no lo arreglan.
- **$L_0-U$ no máxima.** El Teorema 10.7 la baja a $a_0+\lfloor u_0/2\rfloor$. Más puntos virtuales cambiarían $K$. No hallé otro reemplazo.
- **Búsqueda dirigida de contraejemplos a G0** (`g0_fuera.py`, `g0_fuera_*_1.log`). Subconjuntos de $\mathrm{PG}(2,q)$, $q\in\{3,5,7\}$, con $H$ par, $\sigma=0$ y $n\le26$.
  Terminal de masa máxima. Familia A: unidades colineales en $M\ne L_0$. Familia B: unidades en $L_0$ con rectas de unidad de masa $\ge7$.
  Familia C: unidades en $L_0$, rectas de unidad de masa $\le5$, fuera del Teorema 9.1.
  120 de 120 en cada familia tienen pila toda gruesa, verificada contra $h$. No apareció ningún contraejemplo.
