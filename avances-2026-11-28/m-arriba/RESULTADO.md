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
| Conjetura P↑: unidades en $L_0$ y $a_0\ge1$ implican un sistema de pistas | **Falso.** Contraejemplo de la revisión: $\mathrm{PG}(2,7)$, $a_0=1$, $u_0=7$, $x=7$, $n=23$. |

M↑ queda probada en dos familias: la del Teorema H y la del Corolario H.2.
En la primera vale $\sigma=0$ y $H$ par. La regla M↑ pide entonces una pila toda gruesa.
En la segunda, M↑ pone uno o dos pisos finos abajo.
Esto es M↑ cuando $L_0$ tiene masa máxima. Las pruebas no usan esa hipótesis.
El caso general sigue abierto. La sección 8 dice qué falta.
Una revisión independiente confirmó el Lema σ0, los Teoremas P y H y los Corolarios H.1 y H.2 (`revision/continuacion/m-arriba/INFORME.md`).
La misma revisión refutó la Conjetura P↑.

**Segunda ronda (secciones 10 a 16).** Lo nuevo, sin revisión todavía:
- **Probado:** Teorema P″ (sistemas bicolores con arena, sin anclas) y Teorema Q (pisos finos de arena). Cubren los dos contraejemplos a los sistemas de pistas.
- **Probado:** Lemas S1, S2 y S3, pasos parciales hacia la terminación.
- **Probado:** Proposición 15.1: el proceso par del D′ bicolor, corrido primero, termina. Usa el perfil a medias de `avances-2026-11-29/dos-capas`.
- **Probado:** Lema R: la relajación real del sistema bicolor siempre tiene solución (sección 16).
- **Evidencia:** un algoritmo explícito (D′ bicolor y pisos finos) da pila verificada en los 5.985 perfiles del catálogo de 4 a 9 puntos,
  en los 15.119 perfiles del catálogo de 10 puntos y en 2.400 perfiles al azar.
- **Evidencia:** Conjetura B: con las unidades en $L_0$ de masa máxima, el D′ bicolor `OE` termina. Daría el caso (a) de G0.
- **Falso:** la desigualdad (F3), análogo bicolor de (2); la estrategia `OE` como regla para el caso (b) del Lema σ0;
  y la condición por piso (F5) para colorear las cadenas del D′ a medias (tres testigos).
- **Abierto:** M↑ completa y el caso completo de pesos 1 y 2. Falta la prueba de terminación.
  La desigualdad que falta para la Conjetura B es (F6): $W+Y<S+p$ en la corrida bicolor (sección 15.3).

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

**Conjetura P↑ (falsa).** Decía: si todas las unidades están en una recta $L_0$ con $a_0\ge1$, existe un sistema de pistas.
**Falso.** La revisión (`revision/continuacion/m-arriba/INFORME.md`, observación 6) halló un contraejemplo.
Vive en $\mathrm{PG}(2,7)$: $a_0=1$, $u_0=7$, $x=7$, $n=23$, $K=9$, $R^U=(15,2,1)$ y $R^E=(2,1)$.
Hacen falta ocho filas y quedan siete. Allí existe otra pila toda gruesa, verificada contra $h$.
Lo que sigue queda sólo como medición. Las muestras tienen 6.826 instancias con $u_0\ge1$, $a_0\ge1$ y $L_0$ máxima: todas con sistema de pistas.
Son 4.012 del catálogo y 2.814 al azar. Las 6 fallas están entre las 186 instancias al azar con $a_0=0$.
El catálogo tiene además 489 instancias sin unidades y 45 con $a_0=0$. La construcción funcionó en todas.
Sin unidades, la construcción es D′ dilatado.

**Ejemplo con ajuste exacto.** Sea $\mathrm{PG}(2,q)$ con una recta $L_0$ de unidades y los demás puntos dobles.
Allí $a_0=0$, $\mathcal E$ es vacío y $R^U_c=(q+1)q(q-c)$. La demanda es igual al área de la escalera.
Las etiquetas son exactamente $1,\dots,q^2-1$. Para $q=5$ sirven las pistas
$(24,19,15,12)$, $(23,18,14,6)$, $(22,17,13,5)$, $(21,16,8,4)$, $(20,11,7,2)$, $(10,9,3,1)$.
El Teorema P da el ideal. `plano5.py` lo verificó contra $h$: $n=56$, $K=6$.
Para $q=7$ no busqué el sistema de pistas. Las reglas voraces no lo hallan.
La sección 10 reemplaza el sistema de pistas por una noción más amplia.

## 8. Qué queda abierto

- **M↑ completa.** Falta el caso $\sigma>0$ sin genericidad: unidades no colineales.
  Falta también el caso $\sigma=0$ completo: P↑ es falsa y el sistema de pistas no alcanza.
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

## 10. Segunda ronda: cadenas bicolores con arena

Fecha: 29 de noviembre de 2026. Las secciones 1 a 9 no cambian, salvo las correcciones sobre P↑.

| Enunciado | Estado |
|---|---|
| Teorema P″: un sistema bicolor da una pila toda gruesa | Probado. Control: cada pila hallada pasó el verificador. |
| El sistema bicolor cubre los dos contraejemplos a los sistemas de pistas | Probado por construcción (`contra_bicolor.py`, `contra_bicolor.log`). |
| D′ bicolor `OE`: termina con las unidades en $L_0$ de masa máxima | **Evidencia.** 4.546 instancias del catálogo, 5.360 al azar y 36 redes, sin fallas. |
| D′ bicolor `OE` con las unidades en otra recta (caso (b) del Lema σ0) | **Falso** como regla: 10 fallas en 1.900 instancias al azar. Otra estrategia sirvió en las 10. |
| Teorema Q: pisos finos de arena más sistema bicolor dan M↑ | Probado. |
| Algoritmo explícito para pesos 1 y 2 (D′ bicolor y pisos finos) | **Evidencia.** 5.985 perfiles de 4 a 9 puntos, 15.119 de 10 puntos y 2.400 al azar, todos con pila verificada. |
| Conjetura G0 por D′ bicolor | Abierto. Falta la prueba de terminación (sección 11.3). |

### 10.1. Marco

$L_0$ es la recta terminal, de masa $K$. Suponemos $H=n-K=2x$ y $\sigma=0$.
Por el Lema σ0, las unidades son colineales. No pedimos que estén en $L_0$.
Una recta secundaria es *impar* si su masa $w$ es impar y *par* si no.
Una recta impar con $w=2m+1\ge3$ pide las partes gruesas $2m-1,\dots,3,1$. Ponemos $m_L=m$.
Una recta par con $w=2m+2\ge4$ pide las partes gruesas $2m,\dots,4,2$. Ponemos $m_L=m$.
$b_O$ cuenta las rectas impares de masa $\ge3$. $b_E$ cuenta las rectas pares de masa $\ge4$.
$R^O_c=\sum_{L\text{ impar}}(m_L-c)^+$ y $R^E_c=\sum_{L\text{ par}}(m_L-c)^+$, para $c\ge1$.
Con todas las unidades en $L_0$, estas definiciones coinciden con las de la sección 1.

Como $\sigma=0$, el área cierra (Proposición 9.1 de `PU`):
$$\sum_{s=1}^x(n-2s)=\sum_{L\text{ impar}}m_L^2+\sum_{L\text{ par}}m_L(m_L+1).\tag{A}$$

### 10.2. Sistema bicolor

Una *cadena* es una lista $x\ge\ell_1\ge\ell_2\ge\dots\ge\ell_r\ge1$. Dos etiquetas consecutivas son distintas, salvo que valgan $x$.
En el piso $s$ la cadena tiene $j(s)=\#\{c:\ell_c\ge s\}$ etiquetas vivas. Está *viva* si $j(s)\ge1$.
Un *sistema bicolor* es una familia de cadenas impares y otra de cadenas pares.
Una cadena impar viva aporta un *ladrillo* de tamaño $2j(s)+1$. Una cadena par viva aporta uno de tamaño $2j(s)+2$.
El sistema cumple cuatro condiciones.
- (B1) Para cada $c\ge1$, las etiquetas $\ell_c$ de las cadenas impares suman $R^O_c$. Las de las pares suman $R^E_c$.
- (B2) En cada piso $s$, los ladrillos vivos suman a lo sumo $n-2s$. El resto, $A_s$, es la *arena* del piso.
- (B3) Sea $\epsilon=1$ si $A_1$ es impar y $\epsilon=0$ si no. Sea $D_O=\sum(x-\ell_1)$ sobre las cadenas impares.
  Sea $n_E$ la cantidad de cadenas pares con $\ell_1<x$. Pedimos $\epsilon x+D_O\le b_O$ y $n_E\le b_E$.
- (B4) $K\ge3$ y ningún piso consta de un solo ladrillo sin arena.

**Teorema P″.** Un sistema bicolor da una PVE con $x$ pisos gruesos que termina con total $K$ y realiza $H_N$.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**

No hay anclas. Las cadenas impares pueden ser más o menos que las unidades.
Con todas las unidades en $L_0$ vale $b_O=u_0x-R^O_1$. Entonces (B3) vale si hay a lo sumo $u_0$ cadenas impares y $n_E\le b_E$.
En efecto, $D_O=n_Ox-R^O_1$, y $\epsilon=1$ obliga $n_O<u_0$ por paridad.

### 10.3. Prueba del Teorema P″

*Lema de zonas.* Sean dos pisos consecutivos y $\tau=2$ el espesor del superior.
Un corte superior $l'$ falla sólo si cae en un bloque inferior $(a,b]$ con $a<l'<b-2$.
Entonces los bloques inferiores de tamaño $\le3$ no prohíben nada.
Un bloque inferior $(a,b]$ de tamaño $\ge4$ pide una parte superior que contenga $(a,b-2]$.

*Paso 1: forma de cada piso.* Un piso es una lista de *ítems* y *bolsillos* alternados.
Un ítem es un ladrillo vivo o un *resto*. Un bolsillo es arena: partes de tamaño 1 y 2.
Hay un bolsillo antes del primer ítem y uno después de cada ítem. Un bolsillo puede estar vacío.
En el piso 1 los ladrillos van en cualquier orden y toda la arena va en el último bolsillo.

*Paso 2: paso de $s$ a $s+1$.* Un ladrillo con una etiqueta igual a $s$ pierde dos. Decimos que está *afectado*.
Un ladrillo par de tamaño 4 afectado muere. Deja un resto: un ítem de tamaño 2 durante un piso.
Un ladrillo impar de tamaño 3 afectado muere. Pasa entero a la arena.
Un resto del piso $s$ pasa a la arena en el piso $s+1$.
Cada ítem afectado que sigue siendo ítem deposita 2 en el bolsillo que lo sigue.
Un ítem que pasa a la arena une sus dos bolsillos vecinos y les suma su masa.
Después quitamos 2 unidades de arena, empezando por el último bolsillo y siguiendo hacia la izquierda.
La arena alcanza: los depósitos menos 2 dan $A_{s+1}\ge0$, por (B2).

*Paso 3: ventanas.* Sea $D_t$ lo quitado de los bolsillos anteriores al ítem $t$. Vale $0\le D_t\le2$.
El ítem $t$ empieza en $a_t-D_t$ y termina en $b_t-D_t-\Delta_t$, con $\Delta_t\in\{0,2\}$ su caída.
Si $\Delta_t=2$, su bolsillo recibe 2. Entonces lo quitado sale de bolsillos posteriores y $D_t=0$.
En todo caso $D_t+\Delta_t\le2$. El ítem nuevo contiene $(a_t,b_t-2]$. Sus bordes distan a lo sumo 2 de un corte viejo.
El bolsillo nuevo que sigue al ítem $t$ queda dentro de $[b_t-2,a_{t+1}]$.
Allí los bloques viejos son arena, restos o ladrillos impares de tamaño 3: miden a lo sumo 3.
Por el lema de zonas, toda partición de ese bolsillo en unos y doses es válida.
Un resto ocupa $(a,a+2]$ sobre su ladrillo viejo $(a,a+4]$. Cumple el lema de zonas.

*Paso 4: unos y doses.* Sea $\rho_s$ la cantidad de restos del piso $s$.
Un bolsillo de masa $\mu$ admite cualquier cantidad de unos entre $\mu\bmod2$ y $\mu$, con la paridad de $\mu$.
Sea $\pi_s$ la cantidad de bolsillos impares del piso $s$.
El piso $s$ admite $o_s$ unos para todo $o_s\equiv A_s$ con $\pi_s\le o_s\le A_s-2\rho_s$.
Un depósito es par. Un resto que pasa a la arena es par. Unir bolsillos no aumenta $\pi_s$.
Quitar 2 desde la derecha no aumenta $\pi_s$: o sale de un bolsillo, o vacía un bolsillo impar y cambia otro.
Sólo un ladrillo impar que muere agrega una masa impar: tres. Entonces $\pi_s\le\epsilon+\#\{\text{cadenas impares con }\ell_1<s\}$.
Sumando, $\sum_s\pi_s\le\epsilon x+D_O\le b_O$, por (B3).
Además $\sum_s(A_s-2\rho_s)=2b_E+b_O-2n_E\ge b_O$. La igualdad $\sum_sA_s=2b_E+b_O$ sale de (A) y (B1).
Las paridades coinciden. Elegimos entonces los $o_s$ con $\sum_so_s=b_O$. Quedan $b_E$ doses.

*Paso 5: conteo.* Los ladrillos impares de tamaño $2j+1\ge3$ son $R^O_j-R^O_{j+1}=\#\{L\text{ impar}:w\ge2j+3\}$.
Los ladrillos pares de tamaño $2j+2\ge4$ son $R^E_j-R^E_{j+1}=\#\{L\text{ par}:w\ge2j+4\}$.
Hay $b_O$ unos y $b_E$ doses. Entonces $y_c=\#\{L:w(L)\ge c+2,\ w(L)\equiv c\}$ para todo $c\ge1$.
Vale (7.1) con $x_c=0$. Cada piso tiene dos partes por (B4). El último piso suma $K$.
El Lema 1 de `EST/PROPUESTA.md` termina la prueba. $\square$

### 10.4. Los contraejemplos, resueltos

En el contraejemplo de la revisión ($\mathrm{PG}(2,7)$, $n=23$, $K=9$, $R^O=(15,2,1)$, $R^E=(2,1)$) sirve este sistema:
cadenas impares $(7,2,1)$, $(7)$ y $(1)$; cadena par $(2,1)$.
Los ladrillos suman $19,12,6,6,6,6,6$ en los pisos de total $21,19,\dots,9$. Hay tres cadenas impares y siete unidades.
`contra_bicolor.py` arma la pila de ese sistema y las del D′ bicolor. El verificador las acepta.
El caso $n=21$ de la sección 7 también recibe pila con las cinco estrategias (`contra_bicolor.py`, `contra_bicolor.log`).

## 11. D′ bicolor

### 11.1. Algoritmo

El tablero tiene *filas unitarias*: $K$ de longitud $x$ y dos de cada longitud $1,\dots,x-1$.
Hay $n-2s$ filas unitarias de longitud al menos $s$.
Una etiqueta ocupa dos filas unitarias. La base de una cadena par ocupa dos. La base de una cadena impar ocupa una.
Dos procesos D′ comparten el tablero. El proceso impar paga $R^O_c$. El proceso par paga $R^E_c$.
Cada ronda es la de D′ (`INF`, sección 2), con la fila fina $f_i$ leída de a pares de filas unitarias.
En el proceso impar, la base toma la fila unitaria más larga y el nivel $i$ toma las dos siguientes.
La *estrategia* decide qué proceso corre cada ronda. `OE` corre primero todo el proceso impar. `EO` hace lo contrario.
`alt` alterna rondas. `niveles` corre el proceso con más niveles activos. `mayor` corre el de mayor necesidad en el nivel uno.
Después, `arena.py` arma la pila del Teorema P″ y controla (B2), (B3) y (B4).
`arena.py` elige los corrimientos con una búsqueda que minimiza los bolsillos impares.
Con la opción `regla="derecha"` usa la regla exacta de la prueba: quitar dos unidades desde la derecha.

### 11.2. Evidencia

| Control | Programa y registro | Resultado |
|---|---|---|
| Catálogo de 4 a 9 puntos, unidades en $L_0$ máxima | `control_bicolor.py catalogo 9`, `control_bicolor_catalogo9.log` | 4.546 de 4.546 con cada una de las cinco estrategias |
| Perfiles del catálogo con $\sigma=0$ y $H$ par (los dos casos del Lema σ0) | `perfil_bicolor.py`, `perfil_bicolor.log` | 1.157 de 1.157 con cada estrategia |
| Azar, $q\le11$, $x\le24$, unidades en $L_0$ máxima | `control_bicolor.py azar 1 600`, `control_bicolor_azar_1.log` | `OE`, `alt`, `niveles`: 600 de 600; `EO`: 590; `mayor`: 592 |
| Azar, $q\le13$, unidades en $L_0$ máxima, $n\le136$ | `busca_contra_B.py`, `busca_contra_B_*.log` | `OE`: 4.760 de 4.760 |
| Regla exacta de la prueba del Teorema P″, catálogo, `OE` | `control_regla.py 9`, `control_regla.log` | 4.546 de 4.546 pilas correctas; siempre a lo sumo $u_0$ cadenas impares |
| Contraejemplos y planos enteros | `control_bicolor.py contra`, `control_bicolor_contra.log` | $\mathrm{PG}(2,7)$ con $n=23$: pila correcta; planos con $a_0\le1$ y $L_0$ no máxima: 4 fallas |
| $L_0$ no máxima | `control_bicolor.py nomax 1 300`, `control_bicolor_nomax_1.log` | 256 de 300; las fallas tienen $K\le3$ y violan (B4) |

Todas las pilas contadas pasaron el verificador de `PU/nucleo.py` contra $h$.
Las fallas de `EO` y `mayor` violan (B3): producen demasiadas cadenas impares.
Con las unidades en $L_0$ de masa máxima, `OE` no falló nunca.

### 11.3. Qué falta para una prueba

**Conjetura B.** Si todas las unidades están en $L_0$ y $L_0$ tiene masa máxima, el D′ bicolor con la estrategia `OE` produce un sistema bicolor.
Por el Teorema P″, la Conjetura B da el caso (a) de la Conjetura G0. **Evidencia**, no prueba.
No hallé contraejemplos: 4.546 instancias del catálogo, 5.360 al azar con $n\le136$ y 36 redes (`redes.py`, `redes2.py`).

**Caso (b): `OE` no es universal.** Con las unidades en otra recta $L_1$ y $L_0$ de masa máxima, `OE` falló en 10 de 1.900 instancias al azar.
El proceso par se queda sin filas. Los testigos están en `busca_contra_B_b_33.log` y `busca_contra_B_b_41.log`.
El menor tiene 22 puntos de $\mathrm{PG}(2,5)$, $n=40$, $K=12$ y cuatro unidades. En las 10 sirve otra estrategia.
En las 10 también sirve alguna estrategia con $L_1$ como recta terminal (`caso_b_fallas.py`).
Los 1.157 perfiles del catálogo con $\sigma=0$ incluyen el caso (b): allí las cinco estrategias sirven.

Lo que sí está probado, con todas las unidades en $L_0$ de masa máxima. $J_O$ y $J_E$ son los niveles de cada color: $J=\max m_L-1$.

**Lema S1 (primera ronda).** El proceso que corre primero ofrece $x$ en todos sus niveles en su primera ronda. **Probado.**
*Prueba.* Una recta impar cumple $2(J_O+1)+1\le K$. El proceso impar necesita $2J_O+1$ filas unitarias completas y hay $K$.
Una recta par cumple $2(J_E+1)+2\le K$. El proceso par necesita $2J_E+2$. $\square$

**Lema S2 (desigualdad (1) por color).** Para cada color y cada nivel $i$, con $B$ rectas de ese color con $m_L>i$:
$R_i-x\le\binom B2-iB$. **Probado:** es (E1) de la sección 4.3, aplicada a esa subfamilia de rectas.

**Lema S3 (cotas de la arena).** Sea $S=b_E+b_O/2$ la arena en filas finas. Entonces:
- (a) $S\ge xK/(K-1)>x$;
- (b) $S\ge(J_O+1)^2+\tfrac12$ si hay rectas impares con $m_L\ge1$;
- (c) $S\ge(J_E+1)^2+1$ si hay rectas pares con $m_L\ge1$.

**Probado.**

*Prueba.* (a) Las rectas secundarias por un punto $p\in L_0$ parten $X$.
Una recta por una unidad tiene a lo sumo $(K-1)/2$ puntos de $X$. Una recta por un doble de $L_0$ tiene a lo sumo $(K-2)/2$.
Entonces una unidad está en al menos $2x/(K-1)$ rectas impares. Un doble de $L_0$ está en al menos $2x/(K-2)$ rectas pares.
Una recta impar pesa $\tfrac12$ en $S$ y una par pesa $1$. Resulta $S\ge u_0x/(K-1)+2a_0x/(K-2)\ge xK/(K-1)$.

(b) Sea $L_1$ una recta impar por la unidad $u_1$ con $m=J_O+1$ puntos de $X$.
Los pares $(p,y)$ con $p\in L_0\setminus\{u_1\}$, $y\in L_1\cap X$ dan rectas distintas entre sí y distintas de $L_1$.
Dos de ellas iguales contendrían dos puntos de $L_0$ o dos de $L_1$.
Son impares si $p$ es unidad y pares si $p$ es doble. Con $L_1$: $S\ge\tfrac12((u_0-1)m+1)+a_0m=\tfrac{K-1}2m+\tfrac12\ge m^2+\tfrac12$.
Usamos $K\ge2m+1$.

(c) Sea $L_2$ una recta par con $m_L=J_E+1$. Si corta a $L_0$ en un doble $p_2$, tiene $J_E+1$ puntos de $X$.
Los pares con $p\in L_0\setminus\{p_2\}$ dan $S\ge(\tfrac K2-1)(J_E+1)+1\ge(J_E+1)^2+1$. Usamos $K\ge2J_E+4$.
Si no corta a $L_0$, tiene $J_E+2$ puntos de $X$ y la cota mejora. $\square$

Lo que falta. Son cuatro enunciados.
- **(F1) Descenso del segundo proceso.** El proceso par puede empezar sin $2J_E+2$ filas completas.
  Pasó en 348 de 1.372 corridas al azar (`estadistica_OE.py`). El Lema 3 de `INF` resta el pago $x$ de la primera ronda. Sin ese pago no cierra.
- **(F2) Cota de desperdicio.** La cuenta de reservas del Lema H4 da $\lfloor x/2\rfloor+\binom{J_O+J_E}2$ más términos lineales.
  El término cruzado $J_OJ_E$ sobra: la desigualdad con ese término falla en 50 de 5.557 instancias (`holguras.py`).
- **(F3) No hay análogo de la desigualdad (2).** Medí $S\ge\lfloor x/2\rfloor+\binom{J_O+1}2+\binom{J_E+1}2$ en 5.557 instancias al azar, sin fallas.
  Pero es **falsa** en general. Testigo (`redes.py`): $X=\mathrm{AG}(2,7)$ menos una recta, $L_0$ la recta del infinito,
  la dirección de la recta quitada es unidad y las otras siete son dobles. Allí $n=99$, $K=15$, $x=42$, $J_O=6$, $J_E=5$, $S=52$ y la cota pide $57$.
  Con $q=11$ da $S=126$ contra $155$. El Lema S3 da sólo $S\ge\max(x,(J+1)^2)$, con $J=\max(J_O,J_E)$.
  En esos testigos el D′ bicolor `OE` igual termina. La pila de $q=7$ pasó el verificador.
  Entonces la cota de desperdicio de `INF` es demasiado gruesa aquí. El término $\lfloor x/2\rfloor$ cuenta rondas con incremento.
  En los testigos esas rondas son del orden de $q$, no de $x/2$. Una prueba debe contar rondas, no filas.
- **(F4) Arena.** En 1.500 corridas al azar el proceso impar produjo a lo sumo $u_0$ cadenas. Eso da (B3). Falta probarlo.

## 12. M↑ con $\sigma>0$: pisos finos de arena

Aquí $L_0$ tiene masa máxima y las unidades son arbitrarias. $\sigma$ es la de `DG`, sección 7.
M↑ pone $f$ pisos finos abajo y $x=(H-f)/2$ pisos gruesos arriba. $f=1$ si $H$ es impar. $f=2$ si $H$ es par y $\sigma>0$.
$T=\sum_L\tau(w_L)$ es la suma de partes de la solución toda gruesa. $A_T=\sum_{s=1}^x(n-f-2s)$ es el área gruesa.

### 12.1. Teorema Q

Un *piso fino de arena* sólo tiene partes de tamaño 1, 2 y 3. Si hay dos pisos finos, el de abajo sólo tiene partes 1 y 2.
Sean $x_1,x_2,x_3$ las cantidades totales de esas partes.

**Teorema Q.** Supongamos:
- (Q1) los pisos finos suman $n-1$ (y $n-2$ el segundo);
- (Q2) $x_3\le b_E$ y $x_2\le b_O+x_3$;
- (Q3) $x_2+x_3=T-A_T$;
- (Q4) existe un sistema bicolor para los pisos gruesos: (B1) con las mismas $R^O_c,R^E_c$; (B2) con totales $n-f-2s$;
  (B3) y (B4) con $b_O'=b_O-x_2+x_3$ y $b_E'=b_E-x_3$ en lugar de $b_O$ y $b_E$.

Entonces la lista de pisos es una PVE con el patrón de M↑ y realiza $H_N$. **Probado.**

*Prueba.* *Ventanas.* Entre pisos finos el espesor es uno y el piso inferior tiene partes $\le2$.
Entre el último fino y el primer grueso el espesor es dos y el piso inferior tiene partes $\le3$.
Esos bloques no prohíben cortes (hecho 4 de `PU`, sección 9.1). Entre pisos gruesos vale el Teorema P″.

*Área.* Los ladrillos gruesos suman $T-2b_E-b_O$, por (B1). La arena gruesa suma $A_T-T+2b_E+b_O$.
Por (Q3) eso es $2b_E'+b_O'$. Entonces el paso 4 del Teorema P″ vale con $b_O'$ unos y $b_E'$ doses.

*Conteo.* Sea $\hat y_c=\#\{L:w\ge c+2,\ w\equiv c\}$. La pila tiene $y_c=\hat y_c$ para $c\ge3$, $y_2=\hat y_2-x_3$, $y_1=\hat y_1-x_2+x_3$.
Para $c=2$: $x_2+y_2+y_1=\hat y_2+\hat y_1=\Lambda_3$. Para $c=3$: $x_3+y_3+y_2=\Lambda_4$. Para $c\ge4$ no cambia nada.
Vale (7.1). El último piso suma $K$. $\square$

*Lectura.* Un dos fino cubre el nivel tres de una recta impar y reemplaza su uno grueso.
Un tres fino cubre el nivel cuatro de una recta par y cambia su dos grueso por un uno grueso.
Los unos finos son libres. (Q3) equivale a la cuenta de partes finas impares del Lema B.

### 12.2. Bloques finos grandes

La arena sola no siempre alcanza. Entonces el piso fino lleva bloques grandes.

**Regla del paso fino.** Una recta de masa $w$ puede dar un paso fino en un nivel $l\equiv w\pmod 2$, con $3\le l\le w$.
Aporta la parte fina $l-1$, que cubre el nivel $l$. Sus partes gruesas son $w-2,w-4,\dots,l$ y $l-3,l-5,\dots$
Debajo del paso la recta cambia de color. Cada nivel de $3$ a $w$ queda cubierto una vez. **Probado** (cuenta directa de niveles).
El Teorema Q usa los casos $l=3$ (dos fino) y $l=4$ (tres fino).

**Regla de cobertura.** Un bloque fino $(a,a+c]$ con $c\ge4$ pide en el primer piso grueso una parte que contenga $(a,a+c-2]$.
Es el lema de zonas de la sección 10.3. Sirve cualquier ladrillo de tamaño $\ge c-2$ bien ubicado, o un dos fijo si $c=4$.

Los programas usan tres recetas. Cada una es un **criterio**: el programa controla ventanas y conteos, y el verificador controla el ideal.
- *bloques* (`marriba2.py`, numérica): cuatros finos bajo doses fijos, cincos finos bajo ladrillos,
  y a lo sumo un bloque grande por color bajo los ladrillos más grandes.
  Con dos pisos finos, el de abajo es de arena (unos y doses) y el de arriba lleva los bloques.
- *haz* (`impar.py`, $H$ impar, geométrica): el piso fino es la contracción real por una unidad exterior $z$.
  Sea $\sigma'=\sigma(N-z)$. Se parten $\sigma'/2$ doses en $(1,1)$. Vale $\sigma(N)=\sigma(N-z)+\#\{L\ni z:w_L\text{ par}\}$.
  Cada recta $L\ni z$ con $w_L\ge5$ recibe una cadena propia en escalera $(m-1,\dots,1)$. Su primer ladrillo mide $w_L-3$.
- *otra terminal* (`otra_terminal.py`): las recetas anteriores con otra recta terminal $L_0'$, de masa $K'<K$.
  El Lema 7.1 no pide masa máxima. Sirve para Stanley. No es M↑ literal.
  Con $H$ par y $\sigma>0$ conviene una masa $K'$ de otra paridad: queda un solo piso fino.

Con dos pisos finos, `marriba.py` admite además rectas de masa 4 con dos pasos finos: un tres abajo y un dos encima.

### 12.3. Evidencia

Todas las pilas pasaron el verificador de `PU/nucleo.py` contra $h$.

| Control | Programa y registro | Resultado |
|---|---|---|
| Perfiles del catálogo con $b'<0$ (3.391) | `control_final.py catalogo`, `control_final_catalogo.log` | 3.391 de 3.391 con pila; 3.352 con patrón M↑ literal |
| – $H$ par, $\sigma=0$ (1.108) | ídem | 1.108 con D′ bicolor |
| – $H$ impar (1.588) | ídem | arena 1.322, bloques 258, haz 5, otra terminal 3 |
| – $H$ par, $\sigma>0$ (695) | ídem | arena 630, bloques 29, otra terminal 36 |
| 300 geometrías al azar de `DG`, $n\le30$, $b'<0$ | `control_final.py azar`, `control_final_azar.log` | 300 de 300; 275 con patrón M↑ literal |
| Todos los perfiles del catálogo con pesos 1 y 2 (5.985) | `control_todo.py`, `control_todo.log` | 5.984 de 5.985; con $b'\ge0$: D′ fino 1.923, arena 667, bloques 3 |
| Catálogo de 10 puntos: 5.374.976 instancias, 15.119 perfiles | `catalogo10.py`, `catalogo10_*.log` | 15.119 de 15.119 con recetas numéricas: D′ fino 4.020, arena 10.178, bloques 711, otra terminal 210 |
| Geometrías nuevas al azar, cualquier $b'$, $n\le80$ | `control_azar2.py`, `control_azar2_*.log` | 2.400 de 2.400 perfiles distintos |
| Conjetura B, unidades en $L_0$ máxima | `busca_contra_B.py a`, `a0`, `grande`, `denso`; `busca_contra_B_*.log` | 4.760 instancias ($n\le136$): `OE` nunca falló |
| Caso (b): unidades en otra recta, $L_0$ máxima | `busca_contra_B.py b`, `caso_b_fallas.py` | 1.900 instancias: `OE` falló en 10; otra estrategia sirvió en las 10 |
| Conjetura B en redes: $\mathrm{AG}(2,q)$ menos $t$ rectas, $q\le11$ | `redes.py`, `redes2.py`, sus `.log` | `OE` termina en las 36; verificadas contra $h$ las de $n\le120$ |

El perfil pendiente del catálogo es $n=11$, $K=5$, cinco rectas secundarias de masa 5, $b'=0$.
Pide rectas de masa 5 con dos pasos finos (un cuatro abajo y un tres encima). No lo programé.
A mano sirve: finos $(4,4,2)$ y $(3,1,3,2)$; gruesos $(3,3,1)$ y $(3,1,1)$. El verificador la acepta (`pendiente_a_mano.py`).
Así los 5.985 perfiles del catálogo tienen pila verificada.

### 12.4. Un solo piso fino con recta terminal libre

`un_fino.py` prueba las masas de recta como masa terminal, de mayor a menor.
Sólo acepta patrones con a lo sumo un piso fino: todo grueso con $\sigma'=0$, o un piso fino con $H'$ impar.
Usa las recetas numéricas *arena* y *bloques*.
Con $b'<0$ resuelve 3.390 de 3.391 perfiles del catálogo. Usa la masa máxima en 2.688 y una de las tres siguientes en 702.
El perfil restante tiene todas sus rectas de masa 4: no hay otra paridad. Lo cubre la receta de dos pisos finos.
**Evidencia.** Sugiere una meta más simple que M↑ literal: elegir la recta terminal y usar a lo sumo un piso fino.

### 12.5. Lectura

- Hay un algoritmo explícito y rápido para casi todo el caso de pesos 1 y 2: D′ bicolor arriba y pisos finos abajo.
  Antes, la existencia salía de un MILP.
- Lo probado son las reducciones: Teoremas P″ y Q, la regla del paso fino y la regla de cobertura.
- Lo no probado es la terminación: que el D′ bicolor nunca se queda sin filas y que alguna receta de pisos finos siempre aplica.

## 13. Qué queda abierto tras la segunda ronda

La sección 15 precisa la desigualdad que falta para la Conjetura B: (F6).

- **Conjetura B (terminación del D′ bicolor con $\sigma=0$).** Es el paso que falta para G0. Ver la sección 11.3.
  Falta el descenso estricto del segundo proceso cuando empieza sin filas completas (F1).
  Falta una cota de desperdicio más fina que la de `INF`: su análogo geométrico (F3) es falso (`redes.py`).
  Falta la cota de cadenas impares (F4).
  La sección 15 dice qué da y qué no da el perfil a medias: prueba el proceso par; falta (F6).
  La sección 16 da otra vía: redondear la solución real del Lema R.
- **Pisos finos.** Falta una regla única, con prueba, que elija los pasos finos.
  Las recetas de la sección 12.2 cubren todas las muestras, pero son cuatro y no tienen prueba de alcance.
- **M↑ literal con $H$ par y $\sigma>0$.** En 36 perfiles del catálogo sólo hallé pila con otra recta terminal.
  El MILP de `DG` sí halla el patrón literal. Falta la receta con dos pisos finos y bloques grandes.
- **Recta terminal no máxima.** El D′ bicolor falla con $K\le3$ (viola (B4)). No importa para M↑.

## 14. Archivos de la segunda ronda

| Archivo | Contenido |
|---|---|
| `arena.py`, `control_regla.py`, `control_regla.log` | armado de la pila del Teorema P″ y control de la regla de la prueba |
| `bicolor.py`, `control_bicolor.py`, `control_bicolor_*.log` | D′ bicolor sobre filas unitarias y sus controles |
| `perfil_bicolor.py`, `perfil_bicolor.log` | D′ bicolor sobre perfiles numéricos con $\sigma=0$ |
| `contra_bicolor.py`, `contra_bicolor.log` | los dos contraejemplos a los sistemas de pistas, resueltos |
| `busca_contra_B.py`, `busca_contra_B_*.log` | búsqueda de contraejemplos a la Conjetura B |
| `holguras.py`, `estadistica_OE.py` | desigualdades candidatas y estadística de la corrida `OE` |
| `redes.py`, `redes2.py`, sus `.log` | instancias estructuradas: (F3) falla y el D′ bicolor termina |
| `caso_b_fallas.py`, `caso_b_fallas.log` | fallas de `OE` en el caso (b) |
| `un_fino.py`, `un_fino*.log` | un solo piso fino con recta terminal libre |
| `marriba.py`, `marriba_0_3391.log` | Teorema Q: pisos finos de arena más D′ bicolor |
| `marriba2.py`, `marriba2_impar.log` | receta *bloques* para $H$ impar |
| `impar.py`, `control_impar_*.log` | receta *haz*: piso fino real y cadenas propias |
| `otra_terminal.py`, `otra_terminal.log` | receta *otra terminal* |
| `control_marriba.py`, `control_marriba.log`, `control_marriba_azar.py`, `control_marriba_azar.log` | controles intermedios |
| `control_final.py`, `control_final_catalogo.log`, `control_final_azar.log` | control final con $b'<0$ |
| `control_todo.py`, `control_todo.log` | todos los perfiles del catálogo |
| `control_azar2.py`, `control_azar2_*.log` | geometrías nuevas al azar |
| `pendiente_a_mano.py`, `pendiente_a_mano.log` | el perfil pendiente del catálogo, a mano |
| `catalogo10.py`, `perfiles_10.pkl`, `catalogo10_*.log` | catálogo de 10 puntos: perfiles y control |
| `v1.py`, `control_v1.py`, `control_v1_*.log` | intento con marcas libres (ver INTENTOS) |

Los controles de esta ronda corrieron directo: cada uno tarda menos de dos minutos y la cola estaba ocupada.

## 15. El perfil a medias y la Conjetura B

`DC` abrevia `avances-2026-11-29/dos-capas`. En esta sección todas las unidades están en $L_0$ y $L_0$ tiene masa máxima.
Pregunta del coordinador: ¿la reducción de `DC` al perfil a medias prueba la terminación del D′ bicolor?
Respuesta: prueba una parte (el proceso par). No prueba la Conjetura B. Abajo queda dicho qué desigualdad falta.

| Enunciado | Estado |
|---|---|
| Proposición 15.1: el proceso par del D′ bicolor, corrido primero, termina | Probado. Usa `DC` (V1.1) y el Lema 9.2′ de `PU`. Control: 5.557 instancias. |
| El D′ a medias da cadenas para $R^E_i+R^O_{i+1}$ | Probado en `DC` (V1.1). Control propio: 5.557 instancias. |
| (F5): las cadenas del D′ a medias dejan celdas libres para los ladrillos impares, piso por piso | **Falso** en general. Vale en 5.554 de 5.557; tres testigos con $a_0=0$. |
| Conjetura B (el D′ bicolor `OE` termina) | **Abierto.** Evidencia sin cambios. En los tres testigos de (F5), `OE` termina. |
| (F6): cota $W+Y<S+p$ para la corrida bicolor | **Abierto.** Es la desigualdad que falta. |

### 15.1. Diccionario

El perfil a medias de `DC` usa $p_L=\lfloor w_L/2\rfloor$. Con las unidades en $L_0$, $p_L$ es la cantidad de dobles de $L$.
Para una recta par, $p_L=m_L+1$. Para una recta impar, $p_L=m_L$. Entonces
$$R^v_i=\sum_L(p_L-1-i)^+=R^E_i+R^O_{i+1}.$$
El tablero fino de `DC` tiene $K_f=\lfloor K/2\rfloor$ filas completas y la escalera $1,\dots,x-1$.
En el perfil a medias, las partes gruesas 1, 2 y 3 no son ladrillos. Un ladrillo fino con $j$ etiquetas vivas es $2j+2$ (par) o $2j+3$ (impar).
En el sistema bicolor, el tres es un ladrillo impar con una etiqueta. Por eso el proceso impar tiene un nivel más, $R^O_1$.
La base de una cadena impar bicolor ocupa una fila unitaria: media fila fina. El perfil bicolor impar no es un perfil fino.

### 15.2. Lo que la reducción sí da

**Proposición 15.1.** El proceso par del D′ bicolor, corrido antes que el impar, termina.
Sus cadenas cumplen (B1) para el color par y cada etiqueta tiene filas propias. **Probado.**
La prueba usa la Proposición V1.1 de `DC` y el Lema 9.2′ de `PU`. `DC` avisa que la revisión externa de ese lema está pendiente.

*Prueba.* *Tablero.* Ordenamos las filas unitarias de mayor a menor. El proceso par lee la fila fina $i$ en el lugar $2i+2$.
Con $K$ par o impar, esas longitudes son $x$ ($K_f$ veces) y después $x-1,x-2,\dots,1$.
Un retiro regular quita los primeros $2q+2$ lugares. Una salida quita las dos filas unitarias suficientes más cortas.
En los dos casos la lista de longitudes finas cambia como en el tablero fino estándar.
Entonces el proceso par, corrido primero, es el D′ fino del subperfil par $\{p_L:L\text{ par}\}$ sobre el tablero de `DC`.

*Hipótesis del Lema 9.2′ para ese subperfil.* (H1): $K\ge w_L=2p_L$ da $K_f\ge J_E+2$. Una recta con $J_E+2$ dobles tiene a lo sumo uno en $L_0$: $x\ge J_E+1$.
(H2): es el Lema S2. (H3): la holgura del subperfil es al menos $b^v$, porque quitar rectas resta términos $\binom{p_L}2-1\ge0$.
La Proposición V1.1 da $b^v\ge\lfloor x/2\rfloor+\binom{J_f}2+J_f-1$, con $J_f\ge J_E$. La cota crece con $J$. $\square$

*Salvedad.* El Lema 9.2′ habla del D′ con recorte de niveles finales nulos. `bicolor.py` no recorta. En los controles no hubo diferencia.

*Control* (`control_par_primero.py`, `control_par_primero.log`): 4.057 instancias del catálogo y 1.500 al azar. El proceso par terminó en todas.
En las mismas 5.557, el D′ a medias de `DC` también terminó.

### 15.3. Por qué eso no prueba la Conjetura B

Hay dos rutas. A cada una le falta una desigualdad distinta.

**Ruta 1: colorear las cadenas del D′ a medias.** Cada ladrillo se pinta par ($2j+2$) o impar ($2j+3$) en cada piso.
Un ladrillo impar usa una celda más que su dilatación. Sea $u_s$ la cantidad de celdas finas libres del piso $s$.
El piso grueso $s$ tiene $c_s=2u_s+(K\bmod2)$ celdas libres. Sea $r_s(j)$ la cantidad de cadenas con $j$ etiquetas vivas en el piso $s$.
Esta ruta necesita, al menos:

**(F5)** existen enteros $0\le\omega_s(j)\le r_s(j)$ con
$$\sum_s\omega_s(j)=\#\{L\text{ impar}:p_L\ge j+2\}\ \ (j\ge1)\qquad\text{y}\qquad\sum_j\omega_s(j)\le c_s\ \ (1\le s\le x).$$
La holgura (V-b) de `DC` sólo controla $\sum_su_s=b^v$. No controla cada piso.
(F5) es un flujo máximo. `holgura_por_piso.py` lo mide: vale en 5.554 de 5.557 instancias.
**Es falsa** en tres, al azar, con $a_0=0$, $u_0=12$ y $n\in\{60,64\}$. Allí las celdas libres quedan en los pisos bajos y faltan arriba.
En esos tres testigos el D′ bicolor `OE` termina y su pila pasa el verificador (`f5_testigos.py`).
Esto concuerda con `DC`: su Algoritmo V completa en 293 de 300 y en 344 de 400 casos con las unidades en $L_0$, y (V-b) vale en todos.
Conclusión: con las cadenas del D′ a medias tal cual, la Ruta 1 no alcanza. Haría falta otro sistema de cadenas a medias en esos casos.

**Ruta 2: el D′ bicolor.** Reserva filas para las celdas impares: la base impar es una fila unitaria. Por eso no sufre (F5).
Pero el Lema 9.2′ no se aplica al proceso impar ni al proceso que corre segundo. Sea $S=b_E+b_O/2$.
$W$ es el desperdicio acumulado de los dos procesos, en filas finas. $Y$ cuenta los pares (reserva, fila libre mayor).
Vale la identidad: demanda ponderada pendiente $+\,S=$ área libre $+\,W$.
Supongamos el descenso estricto. En un estado sin filas del proceso par, con $p$ niveles activos y $m\le p$ filas libres:
la demanda ponderada es al menos $p+\binom{p+1}2$ y el área libre es a lo sumo $\binom{p+1}2+Y$. Entonces $W+Y\ge S+p$.
La desigualdad que falta es:

**(F6)** en toda ronda del proceso que corre segundo, $W+Y<S+p$.

Con (F6), el descenso (F1) y la cota de cadenas impares (F4), la prueba de `INF` cierra para la estrategia `OE`.
La cota de `INF` para $W+Y$ es $\lfloor x/2\rfloor$ más una suma sobre reservas. Aquí da $\lfloor x/2\rfloor+\binom{J_O+J_E}2$.
Eso no alcanza: $S$ puede ser del orden de $\max(x,J^2)$ (Lema S3 y `redes.py`).
El perfil a medias explica por qué hay margen: el núcleo de ladrillos grandes tiene holgura $b^v=\lfloor u_0/2\rfloor x+b_E+\#\{L\text{ impar}:m_L\ge2\}$.
Lo que no tiene margen es el reparto por piso de las partes impares chicas. Eso es (F5) en la Ruta 1 y (F6) en la Ruta 2.

### 15.4. Archivos

| Archivo | Contenido |
|---|---|
| `control_par_primero.py`, `control_par_primero.log` | Proposición 15.1 y D′ a medias en datos |
| `holgura_por_piso.py`, `holgura_por_piso.log` | condición (F5) como flujo máximo; testigos |
| `f5_testigos.py`, `f5_testigos.log` | el D′ bicolor en los testigos de (F5) |
| `lema_R.py`, `lema_R.log` | promedio de pilas reales: solución fraccionaria monótona (sección 16) |

## 16. Lema R: la relajación real siempre tiene solución

Todas las unidades están en $L_0$. No se pide masa máxima.

**Lema de arreglos.** Un sistema bicolor sin las condiciones (B3) y (B4) equivale a dos arreglos de enteros $a^O_c(s),a^E_c(s)\ge0$, con $c\ge1$ y $1\le s\le x$, tales que:
- (M1) $a_c(s)\ge a_c(s+1)$;
- (M2) $a_c(s+1)\ge a_{c+1}(s)$ para $s<x$, y $a_c(x)\ge a_{c+1}(x)$;
- (M3) $\sum_sa^O_c(s)=R^O_c$ y $\sum_sa^E_c(s)=R^E_c$;
- (M4) $\sum_c2a^E_c(s)+2a^E_1(s)+\sum_c2a^O_c(s)+a^O_1(s)\le n-2s$.

**Probado.** $a_c(s)$ cuenta las cadenas del color con $\ell_c\ge s$. A la inversa, la cadena $i$ lleva $\ell_{i,c}=\#\{s:a_c(s)\ge i\}$.
(M2) da $\ell_{i,c}>\ell_{i,c+1}$, salvo empates en $x$. (M4) es (B2): un ladrillo par mide $2j+2$ y uno impar $2j+1$.

**Lema R.** El sistema (M1) a (M4) siempre tiene una solución real. **Probado.**

*Prueba.* Fijamos un orden $y_1,\dots,y_x$ de $X$. La pila real contrae $y_s$ en el piso $s$.
Una recta secundaria $L\ni y_s$ con $r$ puntos de $X$ posteriores a $y_s$ da una parte de masa $2r+1$, $2r+2$ o $2r$.
Los tres casos son: $L$ impar, $L$ par que corta a $L_0$, y $L$ par que no corta a $L_0$.
Sea $a^\pi_c(s)$ la cantidad de esas partes con al menos $c$ etiquetas, por color. Las etiquetas son $r$, $r$ y $r-1$.
Para cada orden vale (M3): una recta con $m_L$ partes aparece con $m_L-1,\dots,1,0$ etiquetas.
Para cada orden vale (M4): las partes del piso $s$ suman $n-2s$.
Promediamos sobre todos los órdenes. La probabilidad de $y_s\in L$ no depende de $s$.
Dado eso, $r$ es hipergeométrica: cuenta puntos de $L$ entre los $x-s$ lugares posteriores. Decrece en ley con $s$. Eso da (M1).
Quitar un lugar posterior baja $r$ a lo sumo en uno. Eso da (M2). El promedio conserva (M3) y (M4). $\square$

*Control* (`lema_R.py`, `lema_R.log`): 40 instancias con $x\le7$, todos los órdenes, fracciones exactas. Las cuatro condiciones valen en las 40.

*Lectura.* La versión fraccionaria del caso (a) de G0 vale siempre. La Conjetura B pide una solución entera.
Falta un redondeo que conserve (M1) a (M4). **Abierto.** El promedio no da cadenas: sólo da el arreglo.
