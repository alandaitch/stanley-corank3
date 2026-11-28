# M↑: pilas gruesas con pistas de haz

Fecha: 28 de noviembre de 2026.
Carpeta: `avances-2026-11-28/m-arriba/`.
`PU` abrevia `avances-2026-11-28/pesos-uno-y-dos`. `DG` abrevia `avances-2026-11-28/dprima-grueso`.
`INF` abrevia `continuacion-2026-11-27/informe.md`. `EST` abrevia `avances-2026-11-28/estrategia`.

## 0. Resumen

| Enunciado | Estado |
|---|---|
| Conjetura M↑ completa | **Abierto.** No la probé. |
| Lema σ0: $\sigma=0$ equivale a unidades en $L_0$ o unidades colineales | Probado. Control: 2.270.304 casos. |
| Teorema P: un sistema de pistas da una pila toda gruesa | Probado. Control: cada pila hallada pasó el verificador. |
| Teorema H: cadenas de haz más D′, con hipótesis (H1), (H2), (H3) | Probado. Control: 1.824 instancias con hipótesis, cero fallas. |
| Corolario H.1: $L_0$ con muchos dobles y muchos puntos exteriores | Probado. Familia infinita con masas $\ge7$. |
| Corolario H.2: unidades exteriores genéricas, pisos finos abajo | Probado. Da M↑ con uno o dos pisos finos. |
| Algoritmo H sin hipótesis | **Falso** como regla universal. Falla en 49 de 4.546 instancias del catálogo. |
| Sistema de pistas para toda geometría con unidades en $L_0$ | **Falso** si $a_0=0$. Contraejemplo de 16 puntos, $n=21$. |
| Conjetura P↑: unidades en $L_0$ y $a_0\ge1$ implican un sistema de pistas | Evidencia. 6.826 de 6.826 instancias con $u_0\ge1$ y $a_0\ge1$. |

M↑ queda probada en dos familias: la del Teorema H y la del Corolario H.2.
En la primera vale $\sigma=0$ y $H$ par. La regla M↑ pide entonces una pila toda gruesa.
En la segunda, M↑ pone uno o dos pisos finos abajo.
Esto es M↑ cuando $L_0$ tiene masa máxima. Las pruebas no usan esa hipótesis.
El caso general sigue abierto. La sección 8 dice qué falta.
Las pruebas son nuevas. No tienen revisión independiente.

## 1. Marco

$N$ tiene rango tres y pesos en $\{1,2\}$. $S$ es la matroide simple de sus puntos.
$L_0$ es la recta terminal. Tiene $a_0$ dobles y $u_0$ unidades. Su masa es $K=2a_0+u_0$.
$X$ es el conjunto de puntos fuera de $L_0$. Escribimos $x=|X|$ y $n_S=|S|=x+a_0+u_0$.
En las secciones 3 a 5 **todas las unidades están en $L_0$**. Entonces $X$ sólo tiene dobles.
Vale $n=2x+K$ y $H=n-K=2x$.

Una *recta secundaria* es una recta de $S$ distinta de $L_0$. Para ella $m_L=|L|-1$.
Una recta secundaria corta a $L_0$ en a lo sumo un punto. Contiene a lo sumo una unidad.
Es *impar* si contiene una unidad. Es *par* si no. $\mathcal E$ es el conjunto de rectas pares.
Una recta impar pesa $2m_L+1$. Una recta par pesa $2m_L+2$.
$\mathcal O_u$ es el conjunto de rectas secundarias por la unidad $u$: es el *haz* de $u$.
En el haz, $m_L=|L\cap X|$ y $\sum_{L\in\mathcal O_u}m_L=x$. $d_u$ cuenta las rectas de $S$ por $u$.

Definimos, para $c\ge1$,
$$R^u_c=\sum_{L\in\mathcal O_u}(m_L-c)^+,\quad R^U_c=\sum_uR^u_c,\quad
R^E_c=\sum_{L\in\mathcal E}(m_L-c)^+,\quad \beta^E_c=\#\{L\in\mathcal E:m_L\ge c+1\}.$$
Ponemos $J_u=\max_{\mathcal O_u}m_L-1$ y $J_E=\max_{\mathcal E}m_L-1$. Si $\mathcal E$ es vacío, $J_E=0$.
Vale $R^u_1=x-(d_u-1)\le x-1$. Vale $R^u_c>R^u_{c+1}$ para $c\le J_u$. Vale $R^u_c=0$ para $c>J_u$.

*Tablero.* Hay $a_0+u_0$ *filas completas*, de longitud $x$.
Hay una *fila de escalera* de cada longitud $1,\dots,x-1$.
Hay $n_S-s$ filas de longitud al menos $s$, para $1\le s\le x$.

*PVE.* Usamos la definición de `EST/PROPUESTA.md`, sección 1.
Usamos el Lema 7.1 de `PU/RESULTADO.md`. Una PVE con último piso de total $K$ realiza $H_N$ si y sólo si
$$x_c+y_c+y_{c-1}=\Lambda_{c+1}\qquad(c\ge2).\tag{7.1}$$
$x_c$ e $y_c$ cuentan partes de tamaño $c$ en pisos finos y gruesos.
$\Lambda_l$ cuenta rectas secundarias de masa al menos $l$. La recta $L_0$ no necesita masa máxima.

## 2. Lema σ0: cuándo la pila es toda gruesa

$U_e$ es la cantidad de unidades fuera de $L_0$. $u_L$ es la cantidad de unidades de $L$.
Usamos $\sigma=\sum_{L\ne L_0}\lfloor u_L/2\rfloor-\lfloor U_e/2\rfloor$ (`DG/RESULTADO.md`, sección 7).
Con $H$ par y $\sigma=0$, la regla M↑ pide una pila toda gruesa. Es la Conjetura G0.

**Lema σ0.** Sea $U_e$ par. Vale $\sigma=0$ si y sólo si ocurre uno de estos dos casos.
- (a) Todas las unidades están en $L_0$.
- (b) Todas las unidades están en una recta $L_1\ne L_0$.

**Probado.**

*Prueba.* Si vale (a), cada recta secundaria tiene a lo sumo una unidad. Entonces $\sigma=0$.
Si vale (b), $u_{L_1}\in\{U_e,U_e+1\}$ y $\lfloor u_{L_1}/2\rfloor=U_e/2$.
Toda otra recta secundaria tiene a lo sumo una unidad. Entonces $\sigma=0$.

Supongamos $\sigma=0$ y $U_e\ge2$. Sea $\mathcal L_2$ el conjunto de rectas secundarias con $u_L\ge2$.
Un par de unidades no contenido en $L_0$ está en una sola recta de $\mathcal L_2$. Entonces
$$\binom{U_e}2+U_eu_0=\sum_{L\in\mathcal L_2}\binom{u_L}2.$$
Vale $\binom u2=r(u)\lfloor u/2\rfloor$, con $r(u)=u-1$ si $u$ es par y $r(u)=u$ si $u$ es impar.
Una recta secundaria tiene a lo sumo $U_e$ unidades exteriores y una unidad de $L_0$.
Si $u_0=0$: $u_L\le U_e$ y $r(u_L)\le U_e-1$. Si $u_0\ge1$: $r(u_L)\le U_e+1$.
Como $\sum\lfloor u_L/2\rfloor=U_e/2$, el lado derecho es a lo sumo $r_{\max}U_e/2$.

Caso $u_0\ge1$. Resulta $(U_e-1)/2+u_0\le(U_e+1)/2$. Entonces $u_0=1$ y hay igualdad.
La igualdad exige $u_L=U_e+1$ en toda recta de $\mathcal L_2$. Esa recta contiene todas las unidades.

Caso $u_0=0$. Hay igualdad con $r_{\max}=U_e-1$. Toda recta de $\mathcal L_2$ tiene $u_L\in\{U_e,U_e-1\}$.
Si alguna tiene $U_e$ unidades, vale (b). Con $U_e=2$ ese es el único caso.
Si no, $U_e\ge4$. Sea $L$ con $U_e-1$ unidades y $z$ la unidad restante.
Las rectas de $z$ a las unidades de $L$ están en $\mathcal L_2$ y tienen dos unidades.
Deberían tener $U_e-1$ o $U_e$ unidades. Entonces $U_e\le3$. Contradicción. $\square$

*Lectura.* G0 tiene sólo dos casos geométricos. En ambos las unidades son colineales.
El Teorema P no pide que la recta terminal tenga masa máxima.
En el caso (b) podemos tomar $L_1$ como recta terminal. Eso lo reduce al caso (a).
Para Stanley basta entonces estudiar unidades sobre la recta terminal.
G0 literal pide terminar en la recta de masa máxima. En el caso (b) esa forma queda abierta.

## 3. Teorema P: de un sistema de pistas a una pila toda gruesa

Todas las unidades están en $L_0$ y $u_0\ge1$.

**Definición.** Una *cadena* es una lista $\ell_1\ge\ell_2\ge\dots\ge\ell_r\ge1$ de enteros $\le x$.
Dos etiquetas consecutivas son distintas, salvo que ambas valgan $x$. Ponemos $\ell_c=0$ para $c>r$.
Un *sistema de pistas* consta de cadenas *normales* y de $u_0$ cadenas llamadas *pistas*.
Una pista puede ser vacía. El sistema cumple tres condiciones.
- (P1) Para cada $c\ge1$, las etiquetas $\ell_c$ de las pistas suman $R^U_c$. Las de las normales suman $R^E_c$.
- (P2) Cada etiqueta ocupa una fila propia del tablero, de longitud al menos su valor.
  La primera etiqueta de una cadena normal ocupa dos filas. Cada pista ocupa además una fila completa, su *ancla*.
- (P3) Si $u_0=1$, alguna fila completa no es ancla ni lleva etiqueta de la pista.
  *Corrección de la revisión:* la condición se lee en la asignación de filas de (P2). Esa fila puede llevar una etiqueta normal.

**Teorema P.** Un sistema de pistas da una PVE con $x$ pisos gruesos que termina en $L_0$ y realiza $H_N$.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**

*Prueba.*

*Paso 1: tamaños finos.* Fijamos un piso $s$, con $1\le s\le x$.
Una cadena normal con $\ell_1\ge s$ aporta un *ladrillo* de tamaño $1+\#\{c:\ell_c\ge s\}$.
Una pista aporta, en todo piso, una parte de tamaño $1+\#\{c:\ell_c\ge s\}$.
Cada unidad de esos tamaños corresponde a una fila distinta de longitud al menos $s$, por (P2).
Entonces los tamaños suman a lo sumo $n_S-s$. Completamos con *unidades sueltas* hasta $n_S-s$.

*Paso 2: orden.* El piso 1 se ordena de cualquier modo.
Pasamos de $s$ a $s+1$, con $s<x$. Una parte está *afectada* si su cadena tiene una etiqueta igual a $s$.
Una parte afectada pierde exactamente uno: las etiquetas repetidas valen $x$.
Cambiamos cada parte afectada $w$ por $(w-1,1)$. En la última afectada dejamos sólo $w-1$.
El uno nuevo es una unidad suelta. En una pista, la pista es el trozo $w-1$.
Un ladrillo normal de tamaño uno pasa a ser unidad suelta. Una pista de tamaño uno sigue siendo pista.
Si no hay partes afectadas, quitamos una unidad suelta.
Esa unidad existe: los mismos ladrillos y pistas caben en $n_S-s-1$, por el paso 1.
En ambos casos el total baja uno. Los tamaños coinciden con los del paso 1.

*Paso 3: pisos gruesos.* El piso grueso $s$ duplica cada parte fina. Después resta uno a cada pista.
Su total es $2(n_S-s)-u_0=n-2s$. Su espesor es dos. El último total es $K$.
Cada piso tiene dos partes. Con $u_0\ge2$ hay dos pistas.
Con $u_0=1$, la fila de (P3) da un ladrillo o una unidad suelta en todo piso.

*Paso 4: ventanas.* La posición gruesa de una frontera es dos veces su suma fina, menos las pistas a su izquierda.
Miramos el paso de $s$ a $s+1$.
Las fronteras anteriores a la última parte afectada conservan su posición gruesa.
La frontera interna de un cambio $(w-1,1)$ queda dos unidades debajo de la frontera derecha vieja.
El trozo $w-1$ conserva la pista, si la había. La cuenta de pistas a la izquierda no cambia.
Las fronteras posteriores a la última parte afectada bajan dos.
Sin partes afectadas, las fronteras posteriores a la unidad quitada bajan dos.
Así cada corte $l'$ del piso $s+1$ tiene un corte $l$ del piso $s$ con $l\in\{l',l'+2\}$.
Esa es la regla de ventanas con espesor dos.

*Paso 5: conteo.* Ponemos $\ell_0=x$ en cada pista. Una pista tiene tamaño fino $j+1$ en $\ell_j-\ell_{j+1}$ pisos.
Por (P1), las partes gruesas de masa $2j+1$ son $R^U_j-R^U_{j+1}$, con $R^U_0=u_0x$.
Ese número es $\#\{L\text{ impar}:m_L\ge j+1\}=\#\{L\text{ impar}:w(L)\ge2j+3\}$.
Los ladrillos normales de tamaño fino $j+1\ge2$ son $R^E_j-R^E_{j+1}=\#\{L\text{ par}:w(L)\ge2j+4\}$.
Faltan las unidades sueltas. El Lema 1 de `INF` cuenta pares fuera de $L_0$:
$$\sum_{s=1}^x(n_S-s)=2R_1+R_2+R_3+\dots+b,\qquad R_c=R^U_c+R^E_c .$$
Aquí $b$ cuenta las rectas secundarias. Esa identidad no usa que $L_0$ sea máxima.
Las partes de tamaño fino $j+1\ge2$ suman $\sum_{j\ge1}(j+1)(R_j-R_{j+1})=2R_1+R_2+\cdots$.
Entonces hay $b$ partes de tamaño fino uno. Las pistas aportan $u_0x-R^U_1=\sum_u(d_u-1)$.
Vale $b=|\mathcal E|+\sum_u(d_u-1)$. Quedan $|\mathcal E|$ unidades sueltas, de masa dos.
Toda recta par pesa al menos cuatro. En resumen, para $c\ge1$,
$$y_c=\#\{L\ne L_0:\ w(L)\ge c+2,\ w(L)\equiv c\pmod 2\}.$$
Entonces $y_c+y_{c-1}=\Lambda_{c+1}$ para $c\ge2$. Vale (7.1) con $x_c=0$.
El Lema 1 de `EST/PROPUESTA.md` da un ideal puro con función de Hilbert $h(N^*)$. $\square$

*Observación.* Sólo importan las sumas por nivel de las pistas. No hace falta una pista por haz.
El intento previo (`DG/INTENTOS.md`) pedía un ladrillo de haz por unidad. Esa exigencia sobra.

## 4. Algoritmo H y Teorema H

### 4.1. Algoritmo H

*Fase 0.* Cada unidad toma una fila completa como ancla. Quedan $a_0$ filas completas y la escalera.

*Fase 1 (haces).* La pista de $u$ es su *cadena de haz* $(R^u_1,R^u_2,\dots,R^u_{J_u})$.
Ordenamos todas las etiquetas de haz de mayor a menor.
Cada etiqueta retira la menor fila libre de longitud suficiente. Esa fila es una *reserva*.

*Fase 2 (D′ sobre $\mathcal E$).* Los niveles son $1,\dots,J_E$. La necesidad inicial es $\nu_i=R^E_i$.
Aplicamos D′ (`INF`, sección 2) a las filas libres. Las filas libres son $f_0\ge f_1\ge\cdots$.
Una ronda con $p$ niveles activos usa las ofertas $o_i=\min(x,f_p+p-i)$.
Paga $o_i$ en el prefijo máximo $1,\dots,q$ con $\nu_i\ge o_i$. Retira $f_0,\dots,f_q$ si $q>0$.
Los niveles $q+1,\dots,p$ salen. Cada resto positivo es la etiqueta final de su nivel.
Cada salida retira la menor fila libre suficiente, dos en el nivel uno. Esas filas son reservas.
Las etiquetas de la ronda forman una cadena normal. Después $p$ pasa a valer $q$.

Ponemos $Z_U=\sum_uJ_u$ y $Z=J_E+Z_U$. $Z_U$ es la cantidad de etiquetas de haz.
Sea $N(r)=\#\{(u,c):R^u_c\ge r\}$ y $\delta=\max\big(0,\max_{1\le r<x}(N(r)-(x-r))\big)$.
Vale $\delta\le Z_U$. Con $u_0=1$ vale $\delta=0$, porque $R^u_c\le x-c$.

### 4.2. Enunciado

**Teorema H.** Supongamos que todas las unidades están en $L_0$, con $u_0\ge1$. Supongamos:
- (H1) $a_0\ge J_E+1+\delta$;
- (H2) $|\mathcal E|\ge\lfloor x/2\rfloor+\binom Z2+Z$;
- (H3) $x\ge Z+1$.

Entonces el Algoritmo H termina y produce un sistema de pistas.
Por el Teorema P, el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**
Si $J_E=0$, basta (H1). $L_0$ no necesita masa máxima.

### 4.3. Prueba

**Lema H1 (fase 1).** La fase 1 siempre halla fila. Usa a lo sumo $\delta$ filas completas.
Al terminar quedan al menos $J_E+1$ filas completas libres.

*Prueba.* Toda etiqueta de haz es menor que $x$. Una fila completa siempre es suficiente.
El conteo siguiente vale para toda etiqueta sin fila de escalera libre suficiente.
Una etiqueta va a una fila completa sólo si no hay fila de escalera libre suficiente.
Sea $v$ la última etiqueta enviada a una fila completa. Sea $f$ la cantidad de esos envíos.
Las etiquetas anteriores valen al menos $v$. Las de escalera ocupan filas de longitud al menos $v$.
Al procesar $v$, las $x-v$ filas de escalera de longitud $\ge v$ están ocupadas.
Hasta $v$ inclusive se procesaron $(x-v)+f$ etiquetas, todas $\ge v$. Entonces $(x-v)+f\le N(v)$.
Resulta $f\le\delta$. Por (H1) las filas completas alcanzan y sobran $J_E+1$. $\square$

**Lema H2 (primera ronda).** En la primera ronda de la fase 2 todas las ofertas valen $x$.

*Prueba.* Hay $p=J_E$ niveles y $J_E+1$ filas completas libres. Entonces $f_p=x$. $\square$

**Desigualdad (E1).** Para $1\le i\le J_E$ y $B=\beta^E_i$ vale $R^E_i-x\le\binom B2-iB$.

*Prueba.* Es la desigualdad (1) de `INF` para la subfamilia $\mathcal E$.
Tomamos las $B$ rectas pares con $m_L>i$. Vale $m_L\le|L\cap X|$.
Un punto de $X$ en $v$ de esas rectas aporta $v-1\le\binom v2$ repeticiones.
Dos rectas comparten a lo sumo un punto. Entonces $\sum m_L\le x+\binom B2$. Restamos $iB$. $\square$

**Lema H3 (descenso).** En la fase 2, si $i\ge2$ está activo con $\nu_i>0$, entonces $\nu_{i-1}>\nu_i$.

*Prueba.* Es el Lema 3 de `INF`. Al inicio la diferencia es $\beta^E_{i-1}\ge\beta^E_i\ge1$.
En cada ronda anterior los niveles $i-1$ e $i$ pagaron sus ofertas.
Vale $o_{i-1}-o_i=1$ si $o_i<x$ y $0$ si no. La diferencia actual es $\beta^E_{i-1}-c$.
Aquí $c$ cuenta las rondas anteriores con $o_i<x$. Las llamamos rondas contadas.
Por el Lema H2, la primera ronda no es contada y el nivel $i$ pagó $x$ en ella.
En una ronda contada vale $f_p<x$. Las filas libres desde $f_p$ tienen longitudes distintas.
Entonces quedan a lo sumo $p+f_p=i+o_i$ filas libres.
Cada ronda contada retira al menos $i+1$ filas. Si quedan $d$ rondas contadas, $i+o_i\ge(i+1)d$.
Así $o_i\ge1+(i+1)(d-1)$. Sumamos las $c$ rondas contadas y usamos (E1):
$$c+(i+1)\binom c2\le R^E_i-x\le\binom{\beta^E_i}2-i\beta^E_i .$$
Si fuera $c\ge\beta^E_i$, el lado izquierdo superaría al derecho. Entonces $c<\beta^E_i\le\beta^E_{i-1}$. $\square$

**Lema H4 (filas).** Al comenzar una ronda de la fase 2 con demanda positiva existe $f_p$.

*Prueba.* Seguimos el Lema 2 de `INF`. Suponemos correctas las rondas anteriores.

*Identidad.* La *demanda ponderada* es $2\nu_1+\nu_2+\cdots+\nu_{J_E}$.
El *desperdicio* $W$ suma dos términos. En la fase 1: longitud de la fila menos etiqueta.
En la fase 2: longitud retirada menos pago ponderado, con el pago del nivel uno contado doble.
El área total del tablero es $2R_1+R_2+\cdots+b$, por el Lema 1 de `INF`.
Las anclas retiran $u_0x=R^U_1+\sum_u(d_u-1)$. Además $b=|\mathcal E|+\sum_u(d_u-1)$.
Restando anclas, filas de haz y filas de la fase 2 resulta
$$\text{demanda ponderada}+|\mathcal E|=\text{área libre}+W.\tag{I}$$

*Estructura.* (R) Toda longitud de escalera menor que una fila libre está libre o es una reserva.
En efecto, un retiro regular toma las $q+1$ filas libres más largas.
Si retira una fila, retira también toda fila libre mayor.

*Desperdicio regular.* Una ronda con $q>0$ desperdicia $(o_0-o_1)+\sum_{i=0}^q(f_i-o_i)$.
El término $o_0-o_1$ vale uno sólo si $o_1<x$. Entonces $f_p<x$ y quedan hasta $p+f_p=o_1+1\le x$ filas.
Cada una de esas rondas retira al menos dos filas. Esos términos suman a lo sumo $\lfloor x/2\rfloor$.
Si $f_i>o_i$, entonces $o_i=f_p+p-i$. Hay $f_i-f_p-1$ longitudes estrictamente intermedias.
A lo sumo $p-i-1$ están libres. Por (R), al menos $f_i-o_i$ son reservas.
Cargamos una unidad a cada una de $f_i-o_i$ reservas intermedias. El cargo se asocia a la fila $f_i$.

*Desperdicio de salidas.* Una salida paga $v$ y retira la menor fila libre suficiente, de longitud $w$.
Desperdicia $w-v$. Por (R), cada longitud de $[v,w)$ es una reserva anterior.
Cargamos una unidad a cada una. El cargo se asocia a la fila retirada.
Lo mismo vale en la fase 1: allí no hubo retiros regulares.
Los cargos de una reserva se asocian a filas retiradas distintas y mayores que ella.

*Estado sin filas.* Supongamos una ronda con $p\ge1$ niveles activos, demanda positiva y sólo $m\le p$ filas libres.
Hay $z\le Z_U+J_E-p=Z-p$ reservas: las de haz y una por cada nivel que salió.
Ninguna fila libre es completa. Si lo fuera, por (R) habría al menos $x-z\ge x-Z+p\ge p+1$ filas libres, por (H3).
Sea $Y$ la cantidad de pares (reserva, fila libre mayor). Por (R), ordenando las filas libres,
$$\text{área libre}=\binom{m+1}2+Y.\tag{II}$$

*Cuenta por reserva.* Numeramos las reservas por orden de creación. Fijamos la número $\ell$.
Tomamos la primera ronda posterior a su creación con a lo sumo $p'$ filas libres mayores que ella.
Aquí $p'$ es la cantidad de niveles activos de esa ronda. La ronda sin filas garantiza que existe.
Antes de esa ronda no hubo cargos regulares. Un cargo regular exige $f_{p''}$ menor que la reserva.
Entonces habría a lo sumo $p''$ filas mayores, contra la elección de la ronda.
Antes sólo cargaron salidas posteriores: a lo sumo $z'-\ell$, con $z'$ reservas al comenzar esa ronda.
Desde esa ronda hay a lo sumo $p'$ filas libres mayores. Cada cargo posterior retira una distinta.
Las que siguen libres dan los pares de $Y$. En total la reserva recibe a lo sumo $z'-\ell+p'\le Z-\ell$.
Usamos $z'\le Z-p'$. La salida doble del nivel uno no precede a otra ronda.

*Cierre.* Sumando,
$$W+Y\le\lfloor x/2\rfloor+\sum_{\ell=1}^{z}(Z-\ell)\le\lfloor x/2\rfloor+\binom Z2-\binom p2 .$$
Por (I), (II) y $m\le p$, la demanda ponderada es a lo sumo $p+\lfloor x/2\rfloor+\binom Z2-|\mathcal E|$.
Por (H2) es a lo sumo $p-Z\le0$. Esto contradice la demanda positiva. $\square$

**Fin de la prueba del Teorema H.** Seguimos la Proposición 4 de `INF`.
El Lema H4 da las ofertas. Vale $o_i\le f_i$ y $o_i-o_{i+1}\in\{0,1\}$.
Si $q<p$, vale $\nu_{q+1}<o_{q+1}$. Por el Lema H3, los restos positivos decrecen estrictamente.
Entonces cada resto queda debajo de su oferta. La salida del nivel $i$ puede usar $f_i$.
La salida del nivel uno dispone de $f_0$ y $f_1$. Elegir la menor fila suficiente conserva esto.
Las etiquetas de cada cadena decrecen estrictamente, salvo empates en $x$.
Cada ronda con prefijo retira filas. Una ronda sin prefijo termina. El algoritmo termina.
Las cadenas normales pagan $R^E_c$ en cada nivel. Las cadenas de haz pagan $R^U_c$. Vale (P1).
Cada etiqueta ocupó una fila propia suficiente. Vale (P2).
Por el Lema H1 queda una fila completa sin ancla ni etiqueta de haz. Vale (P3).
Si $J_E=0$ no hay fase 2. Sólo se usa el Lema H1. $\square$

## 5. Corolarios del Teorema H

**Corolario H.1.** Todas las unidades están en $L_0$, con $u_0\ge1$. Supongamos
$$a_0\ge Z+1\qquad\text{y}\qquad x\ge Z\,(J_E+1).$$
Entonces vale Stanley para $N^*$. **Probado.**

*Prueba.* (H1) sale de $\delta\le Z_U$. Si $J_E=0$ basta eso. Sea $J_E\ge1$.
Las rectas por un doble de $L_0$ parten $X$ en bloques de tamaño $\le J_E+1$. Son rectas pares.
Dobles distintos dan rectas distintas. Entonces $|\mathcal E|\ge a_0x/(J_E+1)\ge(Z+1)x/(J_E+1)$.
Como $Z\ge J_E$, vale $|\mathcal E|-x/2\ge x(Z+1)/(2J_E+2)\ge Z(Z+1)/2$. Eso es (H2).
(H3) sale de $x\ge2Z\ge Z+1$. $\square$

**Versión con una sola cota.** Sea $\mu$ el máximo de $m_L$ entre las rectas secundarias.
Vale $Z\le(u_0+1)(\mu-1)$. Bastan $a_0\ge(u_0+1)(\mu-1)+1$ y $x\ge(u_0+1)(\mu-1)\mu$.

**Familia de ejemplo.** Sea $X\subset\mathrm{AG}(2,q)$ con a lo sumo $\mu$ puntos colineales.
Sea $L_0$ la recta del infinito, con sus $q+1$ direcciones. Elegimos $u_0$ direcciones como unidades.
Las demás direcciones y los puntos de $X$ son dobles.
Si $q\ge(u_0+1)\mu$ y $|X|\ge(u_0+1)(\mu-1)\mu$, vale Stanley.
Con $\mu=3$ entran las cúbicas planas: una recta por una unidad pesa hasta $7$ y una recta par pesa hasta $8$.
El Teorema F6 de `DG` cubre masas hasta seis. Esta familia agrega masas mayores, con cualquier $\mu$.
El control `control_cor.py` verificó la familia con $\mu\in\{3,4\}$ y $q\in\{7,11,13\}$.

**Relación con M↑.** En esta familia $\sigma=0$ y $H=2x$. M↑ pide una pila toda gruesa.
El Teorema H la construye. No usa el signo de $b'$.

## 6. Corolario H.2: unidades exteriores genéricas

Ahora admitimos unidades fuera de $L_0$. Sea $U_e$ su conjunto y $N_0=N-U_e$.

**Corolario H.2.** Supongamos que $N_0$ tiene una PVE toda gruesa que termina en $L_0$ y realiza $H_{N_0}$.
Por ejemplo, $N_0$ y $L_0$ cumplen el Teorema P o el Teorema H. Supongamos un orden $z_1,\dots,z_r$ de $U_e$ con dos condiciones.
- Para $i<r$, toda recta por $z_i$ en $N-\{z_1,\dots,z_{i-1}\}$ pesa a lo sumo tres.
- Toda recta por $z_r$ en $N_0\cup\{z_r\}$ pesa a lo sumo cuatro.

Entonces existe una PVE con $r$ pisos finos abajo y $x$ pisos gruesos arriba. Realiza $H_N$. **Probado.**
Con $r=1$ es el patrón de M↑ para $H$ impar.
Con $r=2$ y $u_0\ge1$ es el patrón de M↑ para $H$ par y $\sigma>0$.

*Prueba.* El piso fino $i$ es la contracción real por $z_i$ en $N_i=N-\{z_1,\dots,z_{i-1}\}$.
Sus partes son $w(L)-1$ para las rectas $L$ de $N_i$ por $z_i$. Tiene al menos dos partes.
Arriba va la pila gruesa de $N_0$.

*Ventanas.* Un bloque inferior de masa a lo sumo $\tau+1$ no prohíbe cortes (hecho 4 de `PU`, sección 9.1).
Entre pisos finos $\tau=1$ y el piso inferior tiene partes $\le2$.
Entre el último piso fino y el primer grueso $\tau=2$ y el piso inferior tiene partes $\le3$.

*Conteo.* Una recta de masa $w$ por $z_i$ aporta la parte fina $w-1$ y pasa a pesar $w-1$.
En (7.1) la recta cuenta $[w-1=c]+[w-1\ge c+1]=[w\ge c+1]$. Las demás rectas no cambian.
Por inducción en $i$, (7.1) vale para $N$. El último piso suma $K$. $\square$

*Con $r=2$:* si $u_0\ge1$, la recta por $z_1$ y una unidad de $L_0$ tiene dos unidades. Entonces $\sigma>0$.

Las condiciones valen si cada unidad exterior sólo está en rectas de dos puntos.
Eso es una extensión libre de un punto. La última unidad admite además rectas $\{z,\text{doble},\text{unidad de }L_0\}$.

## 7. Evidencia y límites

Todos los controles usan el verificador de `PU/nucleo.py`: cierre, pureza y función de Hilbert.
El vector $h$ se calcula desde la geometría.

| Control | Programa y registro | Resultado |
|---|---|---|
| Lema σ0, catálogo de 4 a 9 puntos, toda recta $L_0$ con $U_e$ par | `control_sigma0.py`, `control_sigma0.log` | 2.270.304 casos, cero fallas; $\sigma$ coincide con la fórmula de área en 201.955 |
| Algoritmo H, catálogo de 4 a 9 puntos, unidades en $L_0$ máxima | `control_haz.py`, `control_haz_catalogo9.log` | 4.497 de 4.546 pilas correctas; 49 fallas del algoritmo |
| Teorema H al azar, $q\in\{5,7,11,13\}$ | `control_H.py`, `control_H_*.log` | 1.495 instancias con (H1), (H2), (H3): 1.495 ideales correctos |
| Familia de ejemplo, $\mu\in\{3,4\}$ | `control_cor.py`, `control_cor_*.log` | 329 con hipótesis H, todos correctos; 159 cumplen el Corolario H.1 y tienen una recta secundaria de masa $\ge7$ |
| Total con hipótesis H | los dos anteriores | 1.824 instancias, cero fallas; 399 cumplen el Corolario H.1 |
| Pasos de la prueba: Lemas H1 y H2, identidad (I) | `control_lemas.py`, `control_lemas_1.log` | 557 instancias con hipótesis, 557 pasan |
| Corolario H.2, de 1 a 3 unidades exteriores libres | `hmas.py`, `control_Hmas_*.log` | 793 pilas armadas, 793 correctas; en 7 casos faltó la pila base |
| Variantes A, B y C, catálogo de 4 a 9 puntos | `control_pistas.py`, `control_pistas_catalogo9.log` | 4.546 de 4.546 (A: 4.497, B: 49) |
| Variantes A, B y C al azar, $n\le72$ | `control_pistas_azar_2.log`, `control_pistas_azar_3.log` | 2.994 de 3.000; las 6 fallas tienen $a_0=0$ y $u_0\ge7$ |
| Variantes A, B y C con $L_0$ no máxima | `control_no_maxima.py`, `control_no_maxima_11.log` | 600 de 600 |
| Algoritmo H por clases de $(u_0,a_0)$ | `tabla_fallas.py`, `tabla_fallas.log` | catálogo: 49 fallas, todas con $u_0\ge3$; azar: 335 fallas en 1.500, todas con $u_0\ge3$ |
| Planos $\mathrm{PG}(2,q)$ enteros, $q\le7$, unidades en una recta | `planos.py`, `planos.log` | $u_0=1$: el Algoritmo H sirve y (H2) falla; $u_0=2$: sirve B; $u_0=q+1$: sirve B si $q\le3$ |
| $\mathrm{PG}(2,5)$ con una recta de unidades, $n=56$ | `plano5.py`, `plano5.log` | sistema de pistas a mano, ideal correcto |
| Falla voraz con $x=12$, $u_0=12$ | `pistas_a_mano.py`, `pistas_a_mano.log` | sistema de pistas a mano, ideal correcto |

**Límite del Algoritmo H.** Sin las hipótesis, el Algoritmo H no es universal.
Todas las fallas medidas tienen $u_0\ge3$ (`tabla_fallas.log`).
Con $u_0\le2$ y $L_0$ máxima no falló: 3.023 instancias del catálogo y 707 al azar.
Con $L_0$ no máxima sí puede fallar con $u_0=2$: en $\mathrm{PG}(2,q)$ entero falla (H1) y sirve la variante B.
La causa es clara. Cada cadena de haz pone su recta más larga en el piso uno.
Con muchas unidades y pocos dobles en $L_0$, el piso uno no tiene lugar.
El plano proyectivo muestra el efecto: las cadenas de haz de todos los puntos de $L_0$ no caben en el piso dos.

**Pistas voraces (sin prueba).** `pistas.py` paga $R^U_c$ nivel por nivel con las filas libres más largas.
Usa a lo sumo $u_0$ etiquetas por nivel. La variante B corre antes de D′. La variante C corre después.
El Teorema P se aplica a toda pila hallada. Con A, B y C juntas quedaron 6 fallas en 8.146 instancias. Las 6 tienen $a_0=0$ y $u_0\ge7$.
En una de ellas no existe ningún sistema de pistas (párrafo siguiente).
En otra sí existe y la regla voraz no lo halla: $x=12$, $u_0=12$, $R^U=(52,13,1)$.
Allí sirven las pistas $(8,6,1)$, $(9,7)$, $(2)$, $(3)$, $(4)$, $(5)$, $(10)$, $(11)$ y cuatro pistas vacías.

**Contraejemplo: sin dobles en $L_0$ puede no haber sistema de pistas.** **Falso** el enunciado sin restricción.
La instancia está en `contraejemplo_pistas.json`. Vive en $\mathrm{PG}(2,11)$.
$L_0$ tiene 11 unidades y ningún doble. Hay $x=5$ dobles exteriores. $n=21$ y $K=11$.
Sus datos son $R^U_1=6$, $R^U_2=1$, $R^E_1=1$ y $|\mathcal E|=1$.
Tras las anclas quedan las filas de escalera $1,2,3,4$.
La cadena normal usa dos filas. La etiqueta de pista del nivel dos usa una fila.
El nivel uno de las pistas suma $6$ con etiquetas $\le4$: usa al menos dos filas.
Hacen falta cinco filas y hay cuatro. No existe sistema de pistas.
M↑ sí vale allí: el MILP de `PU` halló una pila toda gruesa, verificada contra $h$ (`fallas_milp_3.log`).
Sus pisos tienen $13,13,13,7,9$ partes impares. Un sistema de pistas tendría $11$ en cada piso.
La pila correcta funde pistas de a dos en algunos pisos y parte unidades sueltas en otros.

**Conjetura P↑.** Si todas las unidades están en una recta $L_0$ con $a_0\ge1$, existe un sistema de pistas.
**Evidencia**, no prueba. Las muestras tienen 6.826 instancias con $u_0\ge1$, $a_0\ge1$ y $L_0$ máxima: todas con sistema de pistas.
Son 4.012 del catálogo y 2.814 al azar. Las 6 fallas están entre las 186 instancias al azar con $a_0=0$.
El catálogo tiene además 489 instancias sin unidades y 45 con $a_0=0$. La construcción funcionó en todas.
Sin unidades, la construcción es D′ dilatado.

**Ejemplo con ajuste exacto.** Sea $\mathrm{PG}(2,q)$ con una recta $L_0$ de unidades y los demás puntos dobles.
Allí $a_0=0$, $\mathcal E$ es vacío y $R^U_c=(q+1)q(q-c)$. La demanda es igual al área de la escalera.
Las etiquetas son exactamente $1,\dots,q^2-1$. Para $q=5$ sirven las pistas
$(24,19,15,12)$, $(23,18,14,6)$, $(22,17,13,5)$, $(21,16,8,4)$, $(20,11,7,2)$, $(10,9,3,1)$.
El Teorema P da el ideal. `plano5.py` lo verificó contra $h$: $n=56$, $K=6$.
Para $q=7$ no busqué el sistema de pistas. Las reglas voraces no lo hallan.
Por el Teorema P, P↑ daría Stanley cuando las unidades son colineales y su recta tiene un doble.

## 8. Qué queda abierto

- **M↑ completa.** Falta el caso $\sigma>0$ sin genericidad: unidades no colineales.
  Falta también una prueba de P↑ para el caso $\sigma=0$.
- **Pistas fundidas.** Con $a_0=0$ hace falta que dos pistas compartan un ladrillo par en algunos pisos.
  El conteo del Teorema P debe rehacerse para ladrillos con dos anclas.
- **Caso (b) literal.** Con las unidades en $L_1\ne L_0$, la pila del Teorema P termina en $L_1$.
  M↑ pide terminar en $L_0$. Para Stanley esa diferencia no importa.
- **Pistas eficientes con prueba.** La cuenta del Lema H4 cobra $Z-\ell$ a cada reserva de haz.
  Esa cota es grosera. Para un plano proyectivo con una unidad, (H2) falla y el algoritmo funciona.
  Hace falta cobrar menos a las reservas de haz, o usar pistas voraces con un Lema H3 nuevo.
  Con pistas voraces la primera ronda de D′ ya no ofrece $x$. El Lema H3 pierde su base.
- **Pisos finos reales abajo.** El Corolario H.2 pide rectas cortas por las unidades exteriores.
  Con una recta larga por $z$ hace falta alinear un ladrillo grueso de tamaño $w-3$ sobre el bloque fino $w-1$.
  D′ no controla qué ladrillos aparecen en el primer piso grueso.

## 9. Archivos

| Archivo | Contenido |
|---|---|
| `haz.py` | Algoritmo H: cadenas de haz, D′ sobre filas dadas, armado de pisos y marcas |
| `control_haz.py`, `control_haz_catalogo9.log` | Algoritmo H en el catálogo de 4 a 9 puntos |
| `control_H.py`, `control_H_*.log`, `cola_H_*.out` | hipótesis (H1), (H2), (H3) y verificación al azar |
| `control_cor.py`, `control_cor_*.log` | familia de ejemplo del Corolario H.1 |
| `hmas.py`, `control_Hmas_*.log` | Corolario H.2: pisos finos reales abajo |
| `control_lemas.py`, `control_lemas_1.log` | pasos de la prueba del Teorema H en datos |
| `control_sigma0.py`, `control_sigma0.log` | Lema σ0 en el catálogo |
| `control_no_maxima.py`, `control_no_maxima_11.log` | pistas con recta terminal no máxima |
| `fallas_milp.py`, `fallas_milp_3.log` | MILP en las fallas de las variantes A, B y C |
| `tabla_fallas.py`, `tabla_fallas.log` | Algoritmo H por clases de $(u_0,a_0)$ |
| `planos.py`, `planos.log`, `plano5.py`, `plano5.log` | planos proyectivos con unidades en una recta |
| `pistas_a_mano.py`, `pistas_a_mano.log` | sistema de pistas para una falla de la regla voraz |
| `contraejemplo_pistas.json` | geometría sin sistema de pistas ($a_0=0$) |
| `pistas.py`, `control_pistas.py`, `control_pistas_*.log` | pistas voraces, variantes B y C |
| `INTENTOS.md` | intentos que no salieron |

Los programas importan `PU/nucleo.py` y `DG/perfiles.py` sólo para leer.
El cómputo pasó por la cola de la Mac.
