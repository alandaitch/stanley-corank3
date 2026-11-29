# D′ bicolor `OE`: un contraejemplo a la Conjetura B, la arena corregida y el caso de una unidad

Abreviaturas. `MA` = `avances-2026-11-28/m-arriba/RESULTADO.md`. `INF` = `continuacion-2026-11-27/informe.md`.
`DC` = `avances-2026-11-29/dos-capas/RESULTADO.md`. `PU` = el informe de pesos uno y dos que cita `MA`.
En todo el texto las unidades están en $L_0$ y $L_0$ tiene masa máxima, salvo aviso.

## 0. Estados

| Enunciado | Estado |
|---|---|
| Reproducción: el D′ bicolor `OE` propio termina y da pila verificada en el catálogo | Evidencia. 4.546 instancias, 5.856 pares $(N,L_0)$, todas verificadas contra $h$ calculado por soportes. |
| Conjetura B de `MA` tal como está escrita (`OE` produce un sistema bicolor) | **Falso.** Contraejemplo real: dual de un hiperóvalo de $\mathrm{PG}(2,8)$, $n=65$, $K=9$, $u_0=9$. Viola (B3). |
| (F4): `OE` da a lo sumo $u_0$ cadenas impares | **Falso.** Mismo contraejemplo: 11 cadenas impares con $u_0=9$. 321 perfiles de arcos con $q\le32$. |
| En ese contraejemplo `OE` termina y la pila de `arena.py` es correcta | Probado por cómputo (verificador contra $h$). |
| Teorema P‴: el Teorema P″ vale con (B3) cambiada por (B3*) $\#\{s:A_s\text{ impar}\}\le b_O$ | Probado salvo detalles (usa los pasos 1, 3 y 5 de P″ sin cambios). |
| Proposición 3.2: (B3*) vale si $b_O\ge x$, si $u_0\le1$ o si $n_O\le u_0$ | Probado. |
| (B3*) en las corridas de `OE` | Evidencia. Sin fallas: catálogo, 450 al azar, 2.410 arcos, 4.400 subestructuras de arcos. La cota $b_O\ge x$ o $u_0\le1$ cubre todo el catálogo y 428 de 450 al azar. |
| Lema D1: descenso de necesidades del proceso impar (corre primero) | Probado. |
| Lema D2: descenso del proceso par si el nivel cobró $x$ alguna vez | Probado. Sin esa hipótesis: abierto (la hipótesis falla en 162 de 442 arcos y 7 de 372 al azar; el descenso vale igual). |
| (F6) como invariante de cada ronda | **Falso.** Negativa en rondas que terminan bien: 41 de 450 corridas al azar, 73 de 464 arcos. |
| Teorema U1 ($u_0=1$): con $b_E\ge\min(\lfloor x/2\rfloor,\lfloor\sqrt{R^E_1-1}\rfloor)+\binom{J_E}2+J_OJ_E$, `OE` da un sistema bicolor completo y la pila | Probado salvo detalles (lectura fina del tablero perforado; control: 1.176 de 1.176). |
| Cobertura de U1 | 1.038 de 1.038 corridas del catálogo con $u_0=1$; 92 de 92 al azar; 46 de 46 arcos. `DC` 14.5 cubre 91 de 92 al azar. Falla en $\mathrm{AG}(2,7)$ menos una recta. |
| Conjetura B* (corregida): `OE` termina y cumple (B3*) y $n_E\le b_E$ | **Abierto.** Evidencia sin fallas en todo lo medido. Con $u_0=1$ falta sólo la terminación fuera de U1. |
| Terminación de `OE` con $u_0\ge2$ | **Abierto.** Falta el análogo del Lema 2 de `INF` para el proceso que corre segundo. |

## 1. Marco y unidades

Tablero de *filas unitarias*: $K$ de longitud $x$ y dos de cada longitud $1,\dots,x-1$. Hay $n-2s$ de longitud $\ge s$.
El proceso impar usa una fila unitaria de base. El proceso par usa dos. Cada nivel usa dos filas unitarias.
Una fila fina son dos filas unitarias. `OE` corre primero todo el proceso impar.

**Identidad de área (probada).** Sea $D$ la demanda ponderada pendiente en filas unitarias:
$D=3\nu^O_1+2\sum_{c\ge2}\nu^O_c+4\nu^E_1+2\sum_{c\ge2}\nu^E_c$. Sea $F$ el área libre y $W$ el desperdicio acumulado. Entonces
$$D+(b_O+2b_E)=F+W .$$
*Prueba.* Al inicio $W=0$ y $F=x(K+x-1)=\sum_s(n-2s)$. Una recta impar con $m$ dobles pide $3(m-1)+(m-1)(m-2)=m^2-1$.
Una recta par pide $4(m-1)+(m-1)(m-2)=m^2+m-2$. Por (A) de `MA`, la diferencia es $b_O+2b_E=2S$.
Cada ronda resta lo mismo de los dos lados, salvo el desperdicio. $\square$
El programa controla esta identidad con `assert` en cada ronda.

## 2. Reproducción e instrumentación

`dbic.py` es un D′ bicolor propio y corto. `correr` registra en cada ronda: proceso, $p$, $q$, filas libres, $D$, $F$, $W$,
$Y=F-\text{área mínima de }m\text{ filas}$, los pares (reserva, fila libre mayor), las ofertas y el descenso.
`h_dual` calcula $h(N^*)$ con la suma sobre soportes de rango 3 y $T_N(1,y)$. `verificar` controla cierre, pureza y función de Hilbert.
La pila sale de `arena.py` de `MA`. El D′, el cálculo de $h$ y el verificador son propios.

| Control | Archivo | Resultado |
|---|---|---|
| Catálogo de 4 a 9 puntos, toda $L_0$ admisible | `control.py 9`, `control_cat9.log` | 4.546 instancias, 5.856 pares: 5.856 pilas verificadas |
| Al azar, $\mathrm{PG}(2,q)$, $q\le11$, hasta 26 puntos exteriores | `azar.py 11 200`, `azar.py 12 250`, `azar_*.log` | 450 de 450 verificadas ($h$ por soportes si hay $\le17$ puntos; si no, por la fórmula de `nucleo.py`) |
| Arcos maximales, $q\le32$ (sección 3) | `arcos.py`, `arcos_pila.py`, `arcos_*.log` | 2.410 perfiles: `OE` termina en todos; 2.410 pilas armadas; 234 verificadas (las de $n\le70$) |
| Subestructuras reales de arcos: $\mathrm{PG}(2,8)$ y Denniston de grado 4 y 8 en $\mathrm{PG}(2,16)$ | `arco8_azar.py`, `arco16_azar.py`, `arco8_azar_2.log`, `arco16_*.log` | 4.400 instancias: nunca faltan filas; (B3) falla en 71; (B3\*) nunca; 2.111 pilas verificadas, las demás armadas |

Medidas por ronda (`stats.py`, `f6literal.py`, `sinx.py`):
- El descenso $\nu_{i-1}>\nu_i$ vale en todas las rondas de todas las corridas.
- El proceso par empieza sin $2J_E+2$ filas de longitud $x$ en 26 de 4.293 corridas del catálogo y en 213 de 442 arcos.
- Filas sobrantes mínimas al empezar una ronda: 2 (par) y 4 (impar) en el catálogo.

## 3. La Conjetura B es falsa como está escrita; la arena se corrige

### 3.1. Contraejemplo

Sea $\mathcal K$ un arco maximal de grado $n'$ en $\mathrm{PG}(2,q)$, $q$ par: toda recta lo corta en $0$ o $n'$ puntos.
Tiene $q(n'-1)+n'$ puntos. Existen para todo $n'\mid q$ (Denniston).
Sea $\ell_\infty$ una recta exterior. $N$ tiene $X=\mathcal K$ (dobles) y $L_0\subseteq\ell_\infty$ con $u_0$ unidades y $a_0$ dobles.
Por cada punto de $\ell_\infty$ pasan $x/n'$ secantes, cada una con $n'$ puntos de $X$.

**El menor caso.** $q=8$, $n'=4$, $L_0=\ell_\infty$ con sus 9 puntos como unidades. Entonces $x=28$, $K=9$, $n=65$.
Hay 63 rectas impares de masa 9 ($m_L=4$) y ninguna par. $L_0$ y las 63 tienen masa 9: $L_0$ es máxima.
Espacio real (`denniston8.py`): el arco es el conjunto de las 28 rectas exteriores a un hiperóvalo $O$ de $\mathrm{PG}(2,8)$, en el plano dual.
$L_0$ son las 9 rectas por un punto de $O$. El programa controla que $O$ es hiperóvalo, que cada par de puntos de $N$ está en una sola recta y las masas.

`OE` termina y da 11 cadenas impares:
$(28,28,28),(27,26,25),(24,23,10),(21,20),(19,18),(16,11),(15),(13),(12),(8),(6)$.
Entonces $D_O=\sum(x-\ell_1)=119>b_O=63$. (B3) falla. Hay $11>u_0$ cadenas impares: (F4) falla.
Las cinco estrategias de `bicolor.py` del autor dan las mismas cadenas.

**Lo que sí pasa.** `arena.py` arma igual la pila, con su búsqueda y con la regla de la prueba. El verificador la acepta
contra $h$ calculado por conteo de generadores sobre las rectas (`denniston8.log`).
Así (B3) es suficiente pero no necesaria. La sección 3.2 da la condición correcta.

**La familia.** `arcos.py` recorre $q\in\{4,8,16,32\}$, todo $n'\mid q$ y todo $(u_0,a_0)$ con $L_0$ máxima: 2.410 perfiles.
(F4) falla en 321. `OE` nunca se queda sin filas. `arena.py` arma la pila en los 2.410.
El mecanismo: todas las rectas impares tienen masa $K$ y $x\approx K^2/2$. Las filas de longitud $x$ se gastan en dos rondas.
Después cada ronda baja las ofertas en unas $K/2$ celdas. El déficit del nivel uno crece en forma cuadrática.

### 3.2. Teorema P‴

**(B3\*)** $\Pi:=\#\{1\le s\le x: A_s\text{ impar}\}\le b_O$ y $n_E\le b_E$.

Como $n-2s\equiv K\equiv u_0$, vale $A_s\equiv u_0+a_O(s)\pmod 2$, con $a_O(s)$ la cantidad de cadenas impares vivas en el piso $s$.

**Teorema P‴.** Un sistema con (B1), (B2), (B3\*) y (B4) da una PVE con $x$ pisos gruesos que realiza $H_N$. **Probado salvo detalles.**

*Prueba.* Seguimos la prueba del Teorema P″ (`MA` 10.3). Sólo cambian el orden del piso 1 y la regla para quitar dos unidades.

*Orden.* En el piso 1 van primero las cadenas pares, en cualquier orden. Después van las impares, con $\ell_1$ no creciente de izquierda a derecha.
Toda la arena va en el último bolsillo. Llamamos *último bolsillo* al que sigue al último ítem.

*Regla.* Al pasar de $s$ a $s+1$ quitamos 2 del último bolsillo si tiene al menos 2.
Si no, los quitamos del bolsillo que sigue al ítem afectado ($\Delta_t=2$) más a la derecha. Ese bolsillo recibió un depósito de 2.
Si no hay ítems afectados, los quitamos de un bolsillo interior con masa $\ge2$.

*La regla es válida.* Sea $D_t$ lo quitado antes del ítem $t$. La regla da $D_t=0$ a la izquierda del bolsillo elegido y $D_t=2$ a su derecha.
A la derecha del ítem afectado más a la derecha todos los ítems tienen $\Delta_t=0$. Entonces $0\le D_t\le2$ y $D_t+\Delta_t\le2$.
El paso 3 de P″ sólo usa esas dos desigualdades. Las ventanas valen igual.
*Existencia.* Si un ladrillo par muere, deja un resto y deposita 2: hay ítem afectado.
Si no hay restos, los bolsillos suman $A_{s+1}+2\ge2$ por (B2). Si ningún bolsillo interior tiene $\ge2$ y el último tiene $\le1$, los bolsillos suman $\le1$.
Eso es imposible. Además los bolsillos interiores son pares (invariante de abajo), así que "masa $\ge2$" equivale a "no vacío".

*Invariante:* todo bolsillo interior tiene masa par. Vale en el piso 1. Se conserva:
- un depósito suma 2;
- quitar 2 de un bolsillo de masa $\ge2$ conserva su paridad;
- un resto que pasa a la arena une dos bolsillos interiores pares y suma 2; si era el último ítem, cae en el último bolsillo;
- un ladrillo impar que muere es el ítem vivo más a la derecha: los de su derecha son impares con $\ell_1$ menor o igual, ya muertos o muriendo.
  Se une con el último bolsillo. Si mueren varios a la vez, los bolsillos entre ellos son interiores y pares.

Entonces el piso $s$ tiene a lo sumo un bolsillo impar, el último. Como los bolsillos suman $A_s-2\rho_s\equiv A_s$, hay $\pi_s=[A_s\text{ impar}]$.
*Paso 4.* El piso admite $o_s$ unos con $o_s\equiv A_s$ y $\pi_s\le o_s\le A_s-2\rho_s$. P″ prueba $\sum_s(A_s-2\rho_s)\ge b_O$ con $n_E\le b_E$.
Las paridades coinciden porque $\sum_sA_s=2b_E+b_O$. Con $\sum_s\pi_s=\Pi\le b_O$ elegimos $\sum_so_s=b_O$.
El paso 5 (conteo) no cambia. $\square$

*Detalles no repasados.* Las ventanas del bolsillo nuevo y del resto usan el paso 3 de P″ tal cual. No lo reescribí línea por línea.

**Proposición 3.2.** (B3\*) en su mitad impar, $\Pi\le b_O$, vale en cada uno de estos casos. **Probado.**
- (a) $b_O\ge x$. En particular si $2u_0\ge K-1$.
- (b) $u_0\le1$ y la corrida es la de `OE`.
- (c) $n_O\le u_0$ (la vieja (B3)).

*Prueba.* (a) $\Pi\le x$. Por una unidad $u$ pasan rectas impares que parten $X$. Cada una tiene a lo sumo $(K-1)/2$ puntos de $X$.
Entonces pasan al menos $2x/(K-1)$. Dos unidades no comparten recta secundaria. Así $b_O\ge2u_0x/(K-1)\ge x$ si $2u_0\ge K-1$.
(c) Si $a\le u_0$, entonces $[a\not\equiv u_0]\le u_0-a$. Sumando en $s$: $\Pi\le u_0x-\sum_sa_O(s)=u_0x-R^O_1=b_O$.
Usamos $R^O_1=\sum\ell_1=\sum_sa_O(s)$ y $b_O=u_0x-R^O_1$ (`MA` 10.2).
(b) Con $u_0=0$ no hay rectas impares y $A_s\equiv K$ es par. Con $u_0=1$ vale $R^O_1=x-b_O<x$.
La primera ronda impar ofrece $x$ (Lema S1 de `MA`). El nivel uno no paga: todos los niveles salen. Hay una sola cadena impar. Vale (c). $\square$

*Medida* (`b3star.py`, `cobertura.py`). (B3\*) vale en todas las corridas medidas. (a) o (b) cubre las 5.856 del catálogo, 428 de 450 al azar y 395 de 464 arcos.

## 4. Descenso de necesidades

**Lema D1.** En `OE`, si el nivel $i\ge2$ del proceso impar está activo con $\nu_i>0$, entonces $\nu_{i-1}>\nu_i$. **Probado.**

*Prueba.* Como en el Lema 3 de `INF`. La diferencia inicial es $\beta^O_{i-1}=\#\{L\text{ impar}:m_L\ge i\}$.
En cada ronda anterior los dos niveles fueron regulares. La diferencia baja en uno justo cuando $u_i<x$. Sea $c$ la cantidad de esas rondas.
La primera ronda ofrece $x$ en todos los niveles (Lema S1 de `MA`) y el nivel $i$ cobró $x$.
*Ronda contada.* $u_i=f_p+p-i$ con $f_p=r_{2p}<x$ (la fila unitaria en el lugar $2p$, contando desde 0 arriba).
Debajo del lugar $2p$ hay a lo sumo una fila de longitud $f_p$ y dos de cada longitud menor. Entonces hay a lo sumo $2(p+f_p)=2(i+u_i)$ filas libres.
Si faltan $d$ rondas contadas, incluida esta, cada una quita al menos $2i+1$ filas. Entonces $2(i+u_i)\ge(2i+1)d$ y $u_i\ge i(d-1)+1$.
Sumando: $c+i\binom c2<R^O_i-x\le\binom B2-iB$, con $B=\beta^O_i$ (Lema S2 de `MA`).
Si $c\ge B$, queda $(i+1)B+(i-1)\binom B2<0$. Absurdo. Entonces $c<B\le\beta^O_{i-1}$. $\square$

**Lema D2.** En `OE`, sea $i\ge2$ un nivel par activo con $\nu_i>0$. Si el nivel $i$ cobró $x$ en alguna ronda anterior, entonces $\nu_{i-1}>\nu_i$. **Probado.**

*Prueba.* Igual, con base de dos filas: hay a lo sumo $2(i+u_i)+1$ filas libres y cada ronda contada quita al menos $2i+2$.
Queda $u_i\ge(i+1)(d-1)+1$ y $c+(i+1)\binom c2<R^E_i-x\le\binom B2-iB$. $\square$

La hipótesis vale si el proceso par empieza con al menos $2J_E+2$ filas de longitud $x$.
*Medida* (`sinx.py`). Un nivel par sigue activo dos rondas sin cobrar $x$ en 0 de 4.293 corridas del catálogo, 7 de 372 al azar y 162 de 442 arcos.
El descenso vale en todas. Sin la hipótesis, la prueba da sólo $c+(i+1)\binom c2<R^E_i\le x+\binom B2-iB$. No alcanza: **abierto**.

## 5. (F6) no es un invariante

`MA` 15.3 pide (F6): $W+Y<S+p$ en toda ronda del proceso que corre segundo. Medí las dos lecturas de $Y$ en filas finas (`f6literal.py`):
pares (reserva, fila libre mayor), y $F$ menos el área mínima.

| Corridas | (F6) violada, $Y$ por pares | (F6) violada, $Y$ por área | Peor margen |
|---|---|---|---|
| Catálogo, 5.856 | 4 | 0 | $-1/4$ |
| Al azar, 450 | 41 | 38 | $-233/4$ |
| Arcos, 464 | 73 | 70 | $-1059/4$ |

En todas esas corridas `OE` termina. Entonces (F6) es **falsa** como enunciado por ronda.
La prueba de `INF` sólo la necesita en el estado hipotético sin filas, y allí la obtiene de cargos por reserva.
Ese es el enunciado correcto que falta: una cota de $W+Y$ en el primer estado sin filas, no en cada ronda.

## 6. Una unidad: Teorema U1

Aquí $u_0=1$, $K=2a_0+1$ y $L_0$ es máxima. `DC` 14.4 prueba: hay una sola cadena impar, $\ell_c=R^O_c$;
las etiquetas $R^O_1>\dots>R^O_{J_O}$ son distintas y menores que $x$; $a_0\ge J_E+2$; la holgura par es exactamente $E_1=b_E$.

**Lema U0 (tablero perforado).** El proceso par de `OE` es el D′ fino de `INF` con necesidades $R^E_i$ sobre el tablero $\mathfrak B^*$:
$a_0$ filas finas de longitud $x$ y una de cada longitud de $\{1,\dots,x-1\}\setminus\{R^O_1,\dots,R^O_{J_O}\}$. **Probado salvo detalles.**

*Prueba.* La única ronda impar saca, por salidas, las dos filas unitarias de cada longitud $R^O_c$ ($c\ge2$),
las dos de longitud $\lambda=R^O_1$ y una de longitud $\lambda+1$ (o una de longitud $x$ si $\lambda=x-1$).
Leemos el proceso par en los lugares impares $r_{2i+1}$. Arriba de $\lambda+1$ los pares quedan corridos: $(x,x),\dots,(x,x-1),(x-1,x-2),\dots,(\lambda+2,\lambda+1)$.
La fila suelta de longitud $\lambda+1$ los vuelve a alinear. La lectura fina es $\mathfrak B^*$.
Un retiro regular quita las $2q+2$ filas de arriba: las filas finas $0,\dots,q$. Una salida de valor $v$ quita las dos filas unitarias menores suficientes:
la fila fina menor suficiente. Este paso es el de la Proposición 15.1 de `MA`. No lo escribí para cada configuración de corrimientos.
*Control* (`perforado.py`): las cadenas pares de `OE` coinciden con D′ fino sobre $\mathfrak B^*$ en 1.176 de 1.176 corridas con $u_0=1$. $\square$

**Teorema U1.** Sea $u_0=1$ y $L_0$ de masa máxima. Supongamos
$$b_E\ \ge\ \min\Big(\Big\lfloor\frac x2\Big\rfloor,\ \big\lfloor\sqrt{R^E_1-1}\big\rfloor\Big)+\binom{J_E}2+J_OJ_E .\tag{U}$$
(Si $J_E=0$ no hay proceso par y (U) no hace falta.) Entonces `OE` termina y da un sistema bicolor con (B1), (B2), (B3) y (B4). Por el Teorema P″, el vector $h$ de $N^*$ es una O-sucesión pura.
**Probado salvo detalles** (los del Lema U0 y el repaso del Lema 2 de `INF` con agujeros, escrito abajo).

*Prueba.* *Descenso.* $\mathfrak B^*$ tiene $a_0\ge J_E+2$ filas completas. La primera ronda par ofrece $x$ en todos sus niveles.
Las filas finas menores que $x$ tienen longitudes distintas. El Lema 3 de `INF` vale sin cambios: usa sólo esos dos hechos y (1) para las rectas pares (Lema S2 de `MA`).

*Filas.* Seguimos el Lema 2 de `INF` sobre $\mathfrak B^*$. Los $J_O$ agujeros cuentan como reservas creadas en el tiempo cero.
La identidad (3) vale con $b=b_E$ (`DC` 14.4(d)). Supongamos un primer estado con $m\le p$ filas libres y demanda positiva.
- *Incrementos.* Un término $u_0-u_1$ vale 1 sólo en una ronda regular con $u_1<x$. Son las rondas contadas del nivel uno.
  En la primera hay a lo sumo $u_1+1\le x$ filas, y cada una quita dos: a lo sumo $\lfloor x/2\rfloor$.
  Además el Lema 3 con $i=1$ da $u_1\ge2d-1$. Los pagos contados suman al menos $c_1^2$ y a lo sumo $R^E_1-\nu_1\le R^E_1-1$.
  Entonces la suma de incrementos es $\le\min(\lfloor x/2\rfloor,\lfloor\sqrt{R^E_1-1}\rfloor)$.
- *Ninguna fila libre mide $x$.* Toda longitud bajo una fila libre está libre, reservada o perforada.
  Hay $z\le J_O+(J_E-p)$ reservas y agujeros. Si una fila libre midiera $x$, quedarían al menos $x-z\ge p+1$ filas.
  Usamos $x\ge J_O+J_E+1$: la recta impar mayor y la par mayor comparten a lo sumo un punto exterior.
- *Cargo de un agujero.* Sea $T$ la primera ronda con a lo sumo $p'$ filas libres mayores que el agujero.
  Antes de $T$ no hay cargos regulares; cada salida par lo carga a lo sumo una vez. Las salidas pares antes de $T$ son a lo sumo $J_E-p'$:
  el nivel uno sigue activo. Después de $T$, cada cargo usa una fila mayor distinta y las libres dan los pares pendientes.
  Total: a lo sumo $J_E-p'+p'=J_E$ por agujero, $J_OJ_E$ en total.
- *Cargo de una reserva par* número $\ell$: a lo sumo $J_E-\ell$, como en `INF`. Suman $\le\binom{J_E}2-\binom p2$.
Entonces $W+X\le\min(\dots)+J_OJ_E+\binom{J_E}2-\binom p2$. La demanda es al menos $\binom{p+1}2+p$ y el área libre $\binom{m+1}2+X\le\binom{p+1}2+X$.
Por (3): $b_E\le\min(\dots)+J_OJ_E+\binom{J_E}2-\binom p2-p$, que contradice (U) para $p\ge1$.

*Cadenas.* Con filas y descenso, la Proposición 4 de `INF` da (B1) y etiquetas con filas propias. Eso da (B2).
La cadena impar cabe justa en las filas de sus longitudes (`DC` 14.4(b)).

*(B3), mitad impar.* Una cadena impar con $\ell_1=R^O_1$: $\epsilon=0$ y $D_O=x-R^O_1=b_O$ (`DC` 14.4(a)).

*(B3), mitad par: $n_E\le b_E$.* Una cadena par con $\ell_1<x$ nace en una ronda con $u_1<x$ o en la última ronda.
Desde la primera ronda con $u_1<x$ quedan a lo sumo $u_1+1\le x$ filas finas y cada ronda quita al menos dos.
Entonces $n_E\le\max(\lfloor x/2\rfloor,1)\le x$. Por el Lema S3 de `MA` para el color par, $b_E\ge a_0x/(a_0-1)>x$ (`DC` 14.3).

*(B4).* $a_0\ge1$, así que $K\ge3$. Un ladrillo par mide a lo sumo $2J_E+2\le2a_0-2<K$. Un ladrillo impar mide a lo sumo $2J_O+1\le K-2$.
Cada piso suma $n-2s\ge K$. Ningún piso es un solo ladrillo. $\square$

*Comparación.* `DC` 14.5 pide $E_1\ge\lfloor x/2\rfloor+\binom{J_E}2+J_E(J_O+1)$ y no cierra $n_E\le b_E$ ni (B4).
(U) baja el cobro de la perforación a $J_OJ_E$ y el término de incrementos a $\min(\lfloor x/2\rfloor,\lfloor\sqrt{R^E_1-1}\rfloor)$.
El término $\sqrt{R^E_1-1}$ también mejora la cota de incrementos del Lema 2 de `INF`.

*Cobertura* (`cobertura.py`). (U) vale en las 1.038 corridas del catálogo con $u_0=1$, en las 92 al azar y en los 46 arcos con $u_0=1$. `DC` 14.5 falla en una de las 92 al azar.
Falla en el testigo de (F3): $\mathrm{AG}(2,7)$ menos una recta, $x=42$, $J_O=6$, $J_E=5$, $b_E=49$, $R^E_1=245$.
Allí (U) pide $15+10+30=55$. `OE` igual termina allí (`MA` 11.3; también con `dbic.py`, y en $\mathrm{AG}(2,11)$ menos una recta).

## 7. Conjetura B corregida

**Conjetura B\*.** Con las unidades en $L_0$ de masa máxima, `OE` nunca se queda sin filas y sus cadenas cumplen (B3\*).
Por el Teorema P‴, B\* da el caso (a) de la Conjetura G0. **Abierto.**
- Evidencia: sin fallas en 5.856 corridas del catálogo, 450 al azar, 2.410 arcos y 4.400 subestructuras de arcos (filas, (B3\*) y $n_E\le b_E$).
- Con $u_0=1$: B\* se reduce a (E) de `DC`, la terminación sobre $\mathfrak B^*$. U1 la prueba bajo (U).
- Con $b_O\ge x$: (B3\*) es automática. Falta sólo la terminación.

## 8. Qué queda abierto

1. **Terminación del proceso que corre segundo.** Hace falta la cota de $W+Y$ en el primer estado sin filas. No es (F6) por ronda: esa es falsa.
   Con $u_0=1$, los cargos por agujero ($J_OJ_E$) no alcanzan en $\mathrm{AG}(2,q)$ menos una recta. Hay que contar cargos reales:
   un agujero de longitud $h$ sólo recibe cargos de filas mayores que $h$, y los agujeros $R^O_c$ están espaciados.
   Medida (`cargos.py`, `cargos.log`): en $\mathrm{AG}(2,q)$ menos una recta, los cargos reales de la corrida son mucho menores que las cotas.

   | $q$ | $b_E$ | incrementos (cota) | cargos a agujeros (cota $J_OJ_E$) | máx. por agujero (cota $J_E$) | cargos a reservas pares |
   |---|---|---|---|---|---|
   | 7 | 49 | 8 (15) | 11 (30) | 3 (5) | 9 |
   | 11 | 121 | 19 (32) | 21 (90) | 6 (9) | 7 |
   | 13 | 169 | 25 (43) | 33 (132) | 6 (11) | 13 |

   Las cotas de incrementos usan $\lfloor\sqrt{R^E_1-1}\rfloor$. Los cargos se miden sin pares pendientes: el final normal no es un estado sin filas.
   Lectura: los incrementos crecen como $q\approx\sqrt x$ y los cargos a agujeros como $2J_O$ o $3J_O$, no como $J_OJ_E$.
2. **Terminación del proceso impar (primero) con $u_0\ge2$.** Los pares de filas unitarias se corren; cada nivel puede desperdiciar 1 por ronda en la fila superior.
   Ese desperdicio no tiene reserva que lo cargue. El Lema 2 de `INF` no se traslada tal cual.
3. **Descenso del proceso par sin cobro de $x$.** Abierto (Lema D2 lo da con cobro).
4. **(B3\*) con $b_O<x$ y $u_0\ge2$.** Sin fallas medidas. Sin prueba. El arco de grado 4 en $\mathrm{PG}(2,8)$ muestra que no sale de $n_O\le u_0$.
5. **Lema U0 y Teorema P‴, detalles.** Escribir la lectura fina para toda configuración de corrimientos y repasar el paso 3 de P″ con la regla nueva.

## 9. Archivos

| Archivo | Contenido |
|---|---|
| `dbic.py` | D′ bicolor propio con registro; $h$ por soportes; verificador del ideal |
| `control.py`, `control_cat9.log`, `corridas_cat9.pkl` | catálogo completo |
| `azar.py`, `azar_11.log`, `azar_12.log`, `corridas_azar_*.pkl` | geometrías al azar |
| `arcos.py`, `arcos_5.log` | perfiles de arcos maximales; fallas de (F4) |
| `arcos_pila.py`, `arcos_pila_4.log`, `arcos_pila_5.log` | pilas de los arcos y verificación |
| `arcos_reg.py`, `corridas_arcos16.pkl` | registros de los arcos con $q\le16$ |
| `denniston8.py`, `denniston8.log` | espacio real del contraejemplo y su pila verificada |
| `stats.py`, `f6literal.py`, `sinx.py` | medidas por ronda: márgenes, (F6), cobro de $x$ |
| `b3star.py`, `cobertura.py` | (B3\*) y cobertura de las hipótesis cerradas |
| `perforado.py` | control del Lema U0 |
| `arco8_azar.py`, `arco16_azar.py` y sus `.log` | búsqueda de fallas en subestructuras reales de arcos |
| `cargos.py`, `cargos.log` | cargos reales del Lema 2 de `INF` sobre el tablero perforado |
| `INTENTOS.md` | bitácora |
