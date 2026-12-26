# Complementos de la Hipótesis U: los seis hallazgos de la auditoría

23 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene una revisión independiente de una IA: §11.

## Alcance

La [auditoría de la Hipótesis U](AUDITORIA_HIPOTESIS_U.md) dio seis hallazgos menores, en su §3. Esta nota los cierra por escrito. No cambia ningún enunciado. No toca las notas citadas. No prueba la Hipótesis U. U con $K=4$ sigue candidata: su cadena no tiene revisión humana.

*Notas citadas.*

| Orden | Nota |
|---|---|
| décima | [Paso por clases](PASO_POR_CLASES.md) |
| undécima | [Forma normal](FORMA_NORMAL.md) |
| duodécima | [Una pareja](UNA_PAREJA.md) |
| decimotercera | [Varias parejas](VARIAS_PAREJAS.md) |
| decimocuarta | [Pareja liviana](PAREJA_LIVIANA.md) |
| decimoquinta | [Continuación canónica](CONTINUACION_CANONICA.md) |
| decimosexta | [Dos parejas](DOS_PAREJAS.md) |
| decimoséptima | [Recorrido reducido W](RECORRIDO_REDUCIDO_W.md) |

La nota [TRES_PAREJAS.md](TRES_PAREJAS.md) es otra, del 13 de diciembre. No está en esta cadena.

*Cómo leer.* «A mano» marca una prueba escrita. «Control» marca un cómputo que contrasta una prueba. «Dato» marca una cifra. Un control no es una prueba.

## Resumen

| Hallazgo | Qué hace esta nota | Tipo |
|---|---|---|
| 1. Uso de U en la décima, §7 | Da el lugar exacto de las cinco piezas en la Proposición RW. Escribe el Lema de la palabra de rangos, que faltaba. | a mano, sobre resultados citados |
| 2. Inversión de esquemas | Prueba la Proposición de la forma inversa. | a mano; control en §7 |
| 3. «Partible» bajo inversión | Prueba la tercera parte del Corolario R. | a mano; control en §7 |
| 4. Cuenta K1 | Prueba el Lema de la cuenta K1 en las dos direcciones. Prueba (R3). | a mano; control en §7 |
| 5. «De qué depende» | Da la tabla completa del Teorema D y de los Teoremas U₀ y U₁. | lectura de las notas |
| 6. Nombres y homónimos | Da la tabla, con la nota de cada nombre. | lectura de las notas |

## 1. Hallazgo 1: el uso de U en la décima nota, §7

*Qué pidió la auditoría.* Escribir cinco piezas del argumento «Para qué sirve U».

*Dónde están.* La Proposición RW de la decimoséptima nota, §2, escribe las cinco. La tabla da cada lugar.

| Pieza | Lugar en la decimoséptima nota | Qué escribe |
|---|---|---|
| 1. Descenso de $C$ a un caso mínimo $C_0$ | §2, Paso 2 | Cada reducción baja letras o parejas. El proceso termina en $C_0$. Las reducciones no quitan $p$, $h$, $r$ ni $r'$. No cambian el orden de los bloques. |
| 2. U para el paso $C\to W_{c-1}$ | §1, «Resultados que usamos»; §2, Paso 7 | U da $k\le 4$ para $C_0$. Sin parejas, el Teorema U₀ da $k\le 3$. |
| 3. Lema H en sus dos partes | §2, Paso 5 | Insertar: $C''$ sale de $C_0$ insertando letras sueltas, más livianas que $n$. El Lema H conserva la continuación en cada inserción. Unir: por el Hecho 3, la continuación de $C''$ continúa a $C'$. |
| 4. Lema D | §2, Paso 4 | Una aplicación por letra quitada. La Proposición R del esqueleto conserva (K1), (K2) y el tipo. |
| 5. $C\to B$ es el paso abstracto | §1, «El paso $C\to B$» y fila «Tipo L»; §2, Paso 1 | Vale $(a,b,e,f)=(p,h,r,r')$, con $p<h<r<r'$. La letra nueva del paso es $n$. Ninguna pareja de $C$ es $\{p,h\}$ ni $\{r,r'\}$. Lo dan los Teoremas L1 y L3 y el Teorema del esqueleto. |

*Qué falta.* Falta un puente. El Paso 7 aplica U a $C_0$, que tiene pesos. El Corolario D2 enuncia U para palabras de rangos. La auditoría, §4.2, da el puente en dos frases. Aquí va con prueba.

**Lema de la palabra de rangos.** Sea $S$ un origen con pesos de un paso abstracto. Sea $\rho(S)$ su palabra de rangos.

1. $S$ tiene continuación si y solo si $\rho(S)$ la tiene.
2. Las palabras de rangos de las reducciones de $S$ son las reducciones de $\rho(S)$.
3. $S$ es un caso mínimo si y solo si $\rho(S)$ lo es. Las dos tienen el mismo $k$.

*Prueba (a mano).* (1) Vale el Principio de borde (undécima nota, §1). $S$ tiene continuación si y solo si tiene una continuación por clases. La continuación por clases mira solo los rangos y los bloques. El Corolario 1 de la décima nota, §2, compara así dos orígenes con pesos. (2) Una reducción de $S$ hace una de dos cosas. Parte una pareja en un orden, o quita una letra suelta de más. Su palabra de rangos es $\rho(S)$ con esa pareja partida, en ese orden. O es $\rho(S)$ sin ese rango suelto. Toda reducción de $\rho(S)$ sale así de una reducción de $S$. (3) Sale de (1) y (2). Las letras de más son las de rango par: $k$ no cambia. $\blacksquare$

*Con el lema.* $C_0$ es un caso mínimo con pesos. Su palabra de rangos es un caso mínimo, con el mismo $k$. El Corolario D2 da $k\le 4$. Es lo que usa el Paso 7.

*Sobre el Lema H.* La auditoría propuso citar también el Lema de inserción (decimotercera, §2). Es la versión por clases del Lema H. La Proposición RW trabaja con pesos: le alcanza el Lema H.

*Lo que no cambia.* El texto de la décima nota, §7, sigue comprimido. La corrección es una cita: la Proposición RW, §2, y este lema. La décima da $c\le 18$, con cuatro genéricas. La auditoría, §4.6, comprobó esa cuenta. La decimoséptima da $c'\le 17$, con tres. Usa además el Teorema U₀. Usa también que una pareja de $C_0$ tiene una letra de más.

*Tipo.* A mano, sobre resultados citados. Son asistidos por cómputo: el Teorema U₀, el Teorema del esqueleto, L1 y L2.

## 2. Hallazgo 2: la inversión de formas y de esquemas

Las definiciones son las de la decimotercera nota, §1 y §3 a §5. La inversa $X^R$ tiene los bloques de $X$ en el orden inverso (duodécima nota, §2). $\bar M$ es el otro modo: $\bar{\mathrm I}=\mathrm{II}$ y $\overline{\mathrm{II}}=\mathrm I$.

*Lugares de la inversa.* Salen de la definición.

- La letra del lugar $m$ de $S^R$ es la del lugar $N+1-m$ de $S$.
- La letra del lugar $m$ de $Y^R$ es la del lugar $N+2-m$ de $Y$. Una letra suelta pasa a una letra suelta.
- Una pareja de $S$ en $j$ y $j+1$ pasa a $N-j$ y $N-j+1$.
- Una pareja de $Y$ en $h$ y $h+1$ pasa a $N+1-h$ y $N+2-h$. Los huecos de $Y^R$ son $h_1^R=N+1-h_2$ y $h_2^R=N+1-h_1$. La pareja del primer hueco pasa al segundo.
- Vale $m\in\partial S^R$ si y solo si $N-m\in\partial S$. Vale $m\in\partial Y^R$ si y solo si $N+1-m\in\partial Y$.

**(Inv1) Servir, invertido.** Sea $m\in\partial S$. Cada fila de la tabla es una equivalencia.

| En $(S,Y)$, lugar $m$ | En $(S^R,Y^R)$, lugar $N-m$ |
|---|---|
| el modo II sirve | el modo I sirve |
| el modo I sirve | el modo II sirve |

*Prueba (a mano).* Sea $m'=N-m$. En el par invertido, el modo I sirve a $m'$ si $m'\in\partial Y^R$ y vale $\mathrm I(m')$. Por el Lema de inversión, eso es $m+1\in\partial Y$ y $\mathrm{II}(m)$. Es «el modo II sirve a $m$». Igual, $m'+1\in\partial Y^R$ es $m\in\partial Y$. $\mathrm{II}(m')$ invertido es $\mathrm I(m)$. $\blacksquare$

**(Inv2) Tramos.** «Vale $M$ en $[x,y]$» para $(S,Y)$ equivale a «vale $\bar M$ en $[N-y,N-x]$» para $(S^R,Y^R)$. Un tramo pasa a un tramo.

*Prueba (a mano).* La función $m\mapsto N-m$ lleva $\partial S\cap[x,y]$ sobre $\partial S^R\cap[N-y,N-x]$. En cada lugar vale (Inv1). Las puntas $x,y\in\partial S$ pasan a $N-y,N-x\in\partial S^R$. $\blacksquare$

**(Inv3) Puntas.** Valen $a_1^R=N-b_2$, $b_1^R=N-a_2$, $a_2^R=N-b_1$ y $b_2^R=N-a_1$.

*Prueba (a mano).* Primera fórmula. Vale $h_1^R-1=N-h_2$. Está en $\partial S^R$ si y solo si $h_2\in\partial S$. Si $h_2\in\partial S$: $a_1^R=N-h_2$ y $b_2=h_2$. Si no: $a_1^R=N-h_2-1$ y $b_2=h_2+1$. Segunda fórmula. Vale $h_1^R=N+1-h_2$. Está en $\partial S^R$ si y solo si $h_2-1\in\partial S$. Si sí: $b_1^R=N+1-h_2$ y $a_2=h_2-1$. Si no: $b_1^R=N+2-h_2$ y $a_2=h_2-2$. La inversa de la inversa es el par original. Las dos fórmulas, aplicadas al par invertido, dan las otras dos. $\blacksquare$

**Proposición de la forma inversa.** Sea $Y^*$ una forma de $S$. Cada tramo $[x,y]$ de modo $M$ pasa a $[N-y,N-x]$, con el modo $\bar M$. Entonces:

1. $(Y^*)^R$, con esos tramos, es una forma de $S^R$. Los tramos quedan en el orden inverso.
2. El tramo inicial pasa al final, y el final al inicial. El centro (c1) pasa a (c2), y (c2) a (c1). (c3) pasa a (c3), con $(p',p)\mapsto(N-p,N-p')$. (c4) pasa a (c4), con $(q,q')\mapsto(N-q',N-q)$.
3. El hueco 1 pasa al hueco 2, y el 2 al 1. Los tipos pasan así: H a H, AI a AII, AII a AI, KP a KP. Los centros conservan su tipo: —, V, K1, W y K3.
4. El esquema $t_1.c.t_2$ pasa a $\bar t_2.c.\bar t_1$, con $\overline{\mathrm{AI}}=\mathrm{AII}$, $\overline{\mathrm{AII}}=\mathrm{AI}$, $\bar{\mathrm H}=\mathrm H$ y $\overline{\mathrm{KP}}=\mathrm{KP}$.
5. La inversión es una biyección entre dos conjuntos de formas. Uno: las de $S$ con destino $Y^*$. Otro: las de $S^R$ con destino $(Y^*)^R$.

*Prueba (a mano).*

*La continuación.* Por el Lema de inversión, $(Y^*)^R$ continúa a $S^R$.

*(G1) y (G2).* El tramo final $[b_2,N]$, de modo $M_2$, pasa a $[0,N-b_2]$. Por (Inv3), es $[0,a_1^R]$. Por (Inv2), vale $\bar M_2$ allí: es (G1) para la inversa. Igual, $[0,a_1]$ pasa a $[N-a_1,N]=[b_2^R,N]$: es (G2).

*(G3).* El intervalo $[b_1,a_2]$ pasa a $[N-a_2,N-b_1]=[b_1^R,a_2^R]$.

- *(c1).* Vale I en $[b_1,a_2]$. Pasa a II en $[b_1^R,a_2^R]$: es (c2). La igualdad $b_1=h_1+1$ da $a_2^R=N-h_1-1=h_2^R-2$. Es la igualdad de (c2).
- *(c2).* Pasa a (c1). La igualdad $a_2=h_2-2$ da $b_1^R=N+2-h_2=h_1^R+1$.
- *(c3).* Vale II en $[b_1,p']$ y vale I en $[p,a_2]$. Pasan a I en $[N-p',a_2^R]$ y a II en $[b_1^R,N-p]$. Sean $p'^R=N-p$ y $p^R=N-p'$. Vale II en $[b_1^R,p'^R]$ y vale I en $[p^R,a_2^R]$: es (c3).
- *(c4).* Vale I en $[b_1,q]$ y vale II en $[q',a_2]$. Pasan a II en $[N-q,a_2^R]$ y a I en $[b_1^R,N-q']$. Sean $q^R=N-q'$ y $q'^R=N-q$. Es (c4). Sus dos igualdades son las de (c1) y (c2), cambiadas de lugar.

*Seguidos.* La función $m\mapsto N-m$ conserva «seguidos en $\partial S$». Con $p'=p-1$ vale $p'^R=p^R-1$. Con $p'=p-2$, una pareja ocupa $p-1$ y $p$. Pasa a $N-p+1$ y $N-p+2$, es decir, a $p^R-1$ y $p^R$. Vale $p'^R=p^R-2$. Con $q$ y $q'$ es igual. Las cotas $b_1\le p'$ y $p\le a_2$ pasan a $b_1^R\le p'^R$ y $p^R\le a_2^R$.

*(G4).* Sea $[x,y]$ un tramo de modo I. Los lugares $x+1,\dots,y$ de $Y^*$ son de letras sueltas. El tramo pasa a $[N-y,N-x]$, de modo II. (G4) pide sueltos sus lugares $N-y+2,\dots,N-x+1$. Son los lugares $y,\dots,x+1$ de $Y^*$, porque $N+2-(N-y+2)=y$. Son sueltos. Sea ahora $[x,y]$ de modo II: los lugares $x+2,\dots,y+1$ son sueltos. El tramo pasa a modo I. (G4) pide sueltos los lugares $N-y+1,\dots,N-x$. Son los lugares $y+1,\dots,x+2$ de $Y^*$.

Eso prueba 1 y 2.

*Tipos de hueco.* Sea $h$ un hueco de $Y^*$. Pasa al hueco $h^R=N+1-h$.

- *Alineación.* Una pareja de $S$ en $h$ y $h+1$ pasa a $N-h$ y $N-h+1$. Ocupa $h^R-1$ y $h^R$. Una pareja en $h-1$ y $h$ pasa a $h^R$ y $h^R+1$. Sin pareja alineada, sigue sin pareja alineada: $j\in\{h-1,h\}$ equivale a $N-j\in\{h^R-1,h^R\}$.
- *Modos.* El tramo anterior a $h$ termina en la punta $a$ de $h$. Pasa a un tramo que empieza en $N-a$, la punta $b$ de $h^R$, por (Inv3). Su modo cambia. Entonces el modo posterior de $h^R$ es el otro del modo anterior de $h$. El modo anterior de $h^R$ es el otro del modo posterior de $h$.

La tabla de tipos da:

| Tipo de $h$ | Alineación y modos de $h$ | Alineación y modos de $h^R$ | Tipo de $h^R$ |
|---|---|---|---|
| H | ninguna; I, II | ninguna; I, II | H |
| AI | en $h$ y $h+1$; I, I | en $h^R-1$ y $h^R$; II, II | AII |
| KP | en $h$ y $h+1$; I, II | en $h^R-1$ y $h^R$; I, II | KP |
| KP | en $h-1$ y $h$; I, II | en $h^R$ y $h^R+1$; I, II | KP |
| AII | en $h-1$ y $h$; II, II | en $h^R$ y $h^R+1$; I, I | AI |

La tabla cubre todos los casos. Con una pareja en $h$, el lugar $h-1$ es punta. El modo II no lo sirve, porque $h\notin\partial Y^*$. El modo anterior es I. Con una pareja en $h-1$, el lugar $h$ es punta. El modo I no lo sirve. El modo posterior es II. Sin pareja alineada valen las dos cosas.

*Cortes de hueco.* El corte de $S$ de H es la letra del lugar $h$. Pasa a la letra del lugar $N+1-h=h^R$. Sea KP con la pareja en $h$. Su corte de $Y$ tiene $P$ y la letra del lugar $h+2$. Esa letra pasa al lugar $N-h=h^R-1$. Es la otra fila de KP.

*Tipos de centro.* (c1) y (c2) se cambian: «—» queda «—». En (c3) vale $p^R-p'^R=p-p'$: V queda V, K1 queda K1. En (c4) vale $q'^R-q^R=q'-q$: W queda W, K3 queda K3.

*Cortes de centro.* En K1, la pareja central pasa a la pareja central. La letra suelta del lugar $p$ de $Y^*$ pasa al lugar $N+2-p=p^R$. Es la letra suelta del corte de $(Y^*)^R$. En W y K3, los lugares $q+1,\dots,q'+1$ de $Y^*$ pasan a $q^R+1,\dots,q'^R+1$. En V y W, la letra de $S$ del corte pasa al corte nuevo.

Eso prueba 3. El hueco 1 pasa al 2 con el tipo $\bar t_1$. El hueco 2 pasa al 1 con el tipo $\bar t_2$. El centro conserva su tipo. Eso prueba 4.

*La biyección.* La inversión de disposiciones es una involución. La de tramos también: $[x,y]\mapsto[N-y,N-x]\mapsto[x,y]$, y $M\mapsto\bar M\mapsto M$. La proposición, aplicada a $S^R$ y $(Y^*)^R$, devuelve la forma de partida. Eso prueba 5. $\blacksquare$

*Clases de inversión.* Con dos parejas, los 13 esquemas forman 8 clases. Tres son su propio inverso: AI.W.AII, KP.V.KP y AII.V.AI. Los otros diez forman cinco pares. Los representantes de la decimotercera nota, §5, son AI.—.AI, AI.—.KP, AI.W.AII, KP.V.AI, KP.V.KP, AII.V.AI, KP.K1.H y AII.K1.H. Con tres parejas, los 5 esquemas forman 4 clases. KP.K1.KP, AII.K1.AI y AI.K3.AII son su propio inverso. KP.K1.AI y AII.K1.KP forman un par. Con una pareja hay 4 clases. Son los pares de formas 1 y 2, 3 y 4, 5 y 6 de la duodécima. La forma 7 queda sola. La Inversión de las formas de la duodécima, §3, da 2, 4 y 6. La proposición agrega 7: H.K1.H es su propio inverso. Sin parejas, H.V.H es su propio inverso.

*Una continuación con dos esquemas.* La proposición habla de cada forma. Una continuación puede tener dos formas y dos esquemas. La inversión lleva los dos a sus inversos. La decimotercera, §7, toma la elección de la prueba de la Proposición G. Esa elección no es simétrica: prefiere (c1) a (c2). El Teorema L y el Teorema D no la usan. El primero habla de cada forma. El segundo, de una forma.

*Dónde se usa.* Teorema L, caso B (decimocuarta nota, §5). Teorema D, «Reducción» (decimosexta nota, §5). Los dos usan además que la pareja del primer hueco pasa al segundo.

*Las cuentas de la auditoría.* Las comprobé una por una. El tramo $[x,y]$ de modo I pasa a $[N-y,N-x]$ de modo II. Los lugares $x+1,\dots,y$ pasan a $N+2-y,\dots,N+1-x$. Vale $b_2^R=N-a_1$ y $a_2^R=N-b_1$. (c1) y (c2) se cambian. (c3) y (c4) quedan. AI pasa a AII; KP, H y K1 quedan. Todas coinciden con la prueba.

*Control.* §7, partes A y B.

## 3. Hallazgo 3: «partible» bajo inversión

Es el renglón que falta en el Corolario R de la duodécima nota, §2.

**Corolario R, tercera parte.** Sea $Q=\{u,v\}$ una pareja de $S$. Sea $S_{uv}$ el origen $S$ con $Q$ partida, con $u$ primero. Sea $Y$ un destino.

1. $(S_{uv})^R=(S^R)_{vu}$.
2. $Y$ continúa a $S_{uv}$ si y solo si $Y^R$ continúa a $(S^R)_{vu}$.
3. $Q$ es partible en $S$ si y solo si es partible en $S^R$. Lo mismo vale para «partible en los dos órdenes». Lo mismo vale para «partible con la misma $Y$», con $Y^R$ en $S^R$.
4. $S$ no tiene parejas partibles si y solo si $S^R$ no las tiene.
5. Sea $z$ una letra suelta de más de $S$. Entonces $(S-z)^R=S^R-z$.

*Prueba (a mano).* (1) Sea $S=B_1\cdots B_r$, con $Q=B_i$. Entonces $S_{uv}=B_1\cdots B_{i-1}\,u\,v\,B_{i+1}\cdots B_r$. Su inversa tiene los bloques en el orden inverso: $B_r\cdots B_{i+1}\,v\,u\,B_{i-1}\cdots B_1$. Es $S^R=B_r\cdots B_1$ con $Q$ partida, con $v$ primero. (2) Es el Lema de inversión para el par $(S_{uv},Y)$, con (1). (3) $Q$ es partible en $S$ si $S_{uv}$ o $S_{vu}$ tiene continuación. Por (1) y el Corolario R, eso equivale a: $(S^R)_{vu}$ o $(S^R)_{uv}$ tiene continuación. Es «$Q$ es partible en $S^R$». Los dos órdenes se cambian entre sí. Con la misma $Y$, se usa (2). (4) Las parejas de $S^R$ son las de $S$. Sale de (3). (5) Es como (1): quitar un bloque conmuta con invertir el orden. $\blacksquare$

*Lectura.* (1) y (5) prueban una frase del Corolario R. Es «Las reducciones conmutan con la inversión». (3) y (4) son lo que usan las notas siguientes.

*Dónde se usa.*

- Lema L′ (decimocuarta nota, §3): «Partir una pareja conmuta con la inversión».
- Teorema L, caso B (decimocuarta, §5): «$S^R$ […] no tiene parejas partibles».
- Lema M′ (decimoquinta, §3): «lo mismo vale en $S$».
- Teorema D, «Reducción» (decimosexta, §5).
- Teorema U₁ (duodécima, §7), con la segunda parte del Corolario R.
- Proposición RW, «Un lado alcanza» (decimoséptima, §2), con la segunda parte.

*Corrección propuesta.* Agregar 1 a 5 al Corolario R de la duodécima nota.

*Control.* §7, parte C.

## 4. Hallazgo 4: la cuenta K1

**Lema de la cuenta K1.** Sea $Y$ una continuación de $S$. Sea $Q=\{u',v'\}$ una pareja de $S$ en los lugares $p-1$ y $p$. Supongamos $p-1\in\partial Y$ y $p\in\partial Y$. Sea $x$ la letra de $Y$ del lugar $p$. Sea $E=L(Y_{p-1})-L(S_{p-2})$. Sea $S'$ el origen $S$ con $Q$ partida, con $u'$ primero. Entonces $Y$ continúa a $S'$ si y solo si vale una de estas cuentas:

- (K1-I) $E\le\mathbf 1_{u'}$;
- (K1-II) $E+\mathbf 1_x\ge\mathbf 1_{u'}$.

*Prueba (a mano).*

*Los lugares de $S'$.* Vale $\partial S'=\partial S\cup\{p-1\}$. Para $m\in\partial S$, $S'_m=S_m$. Además $S'_{p-1}=S_{p-2}\cup\{u'\}$.

*Los lugares viejos.* Sea $m\in\partial S$ un lugar que pide. Las reglas (i) y (ii) para $m$ usan $S_m$, $Y_m$ e $Y_{m+1}$. Son los mismos conjuntos en $S'$. $Y$ continúa a $S$: el lugar $m$ está servido en $S'$.

*El lugar nuevo.* El lugar $p-1$ pide en $S'$. Vale $1\le p-1\le N-1$: una pareja empieza en un lugar de 1 a $N-1$. Entonces $Y$ continúa a $S'$ si y solo si algún modo sirve a $p-1$.

- *Modo I.* Pide $p-1\in\partial Y$, que vale. Pide $L(Y_{p-1})\le L(S_{p-2})+\mathbf 1_{u'}$. Es (K1-I).
- *Modo II.* Pide $p\in\partial Y$, que vale. Pide $L(Y_p)\ge L(S_{p-2})+\mathbf 1_{u'}$. Los lugares $p-1$ y $p$ están en $\partial Y$: la letra $x$ es suelta, y $Y_p=Y_{p-1}\cup\{x\}$. Entonces $L(Y_p)=L(Y_{p-1})+\mathbf 1_x$. La condición es (K1-II). $\blacksquare$

*Lectura.* La dirección «si» no construye un destino: la misma $Y$ sirve. La dirección «solo si» habla de la misma $Y$. Si fallan las dos cuentas, esa $Y$ no continúa a $S'$. Otro destino puede continuarlo.

**Corolario de la cuenta K1.** Sea $Y^*$ una forma de $S$ con centro K1. Sea $Q_c$ la pareja central, en $p-1$ y $p$. Sea $x$ la letra suelta del corte de $Y^*$, en el lugar $p$. Sea $u'$ una letra de $Q_c$ de rango mayor o igual que el de $x$. Entonces $Q_c$ es partible con la misma $Y^*$, con $u'$ primero.

*Prueba (a mano).* El centro K1 es (c3) con $p'=p-2$. Vale $b_1\le p-2$ y $p\le a_2$. Vale $b_1\ge h_1$ y $a_2\le h_2-1$. Entonces $h_1+1\le p-1$ y $p\le h_2-1$: los lugares $p-1$ y $p$ están en $\partial Y^*$. El modo II sirve a $p-2$, porque $p-2=p'$ está en $[b_1,p']$. Entonces $L(Y^*_{p-1})\ge L(S_{p-2})$: vale $E\ge 0$. El rango de $u'$ es mayor o igual que el de $x$. Entonces $[\operatorname{rango}(u')<t]\le[\operatorname{rango}(x)<t]$ en cada $t$: vale $\mathbf 1_{u'}\le\mathbf 1_x$. Entonces $E+\mathbf 1_x\ge\mathbf 1_x\ge\mathbf 1_{u'}$. Vale (K1-II). Por el lema, $Y^*$ continúa a $S$ con $Q_c$ partida. $\blacksquare$

*(R3) de la decimoquinta nota, §5.* Supongamos que $S$ no tiene parejas partibles. Por el corolario, toda letra de $Q_c$ tiene rango menor que el de $x$. Es (R3). Ahora tiene prueba escrita. El corolario es la cuenta «Centro K1» de la decimotercera nota, §8.

*La cuenta K1 completa* (decimoquinta, §5). Dice: con la misma $Y^*$, $Q_c$ es partible si y solo si vale esto. Una letra $u'$ de $Q_c$ cumple (K1-I) o (K1-II). Es el lema, con los dos órdenes. Las dos direcciones tienen prueba.

*El Teorema D.* Usa solo la dirección «si», con $u'$ de rango 0.

- Paso 3: $L(Y^*_{p-1})\le L(A)+\mathbf 1_0$, con $A=S_{p-2}$. Es (K1-I).
- Paso 5, si $z'$ tiene rango 0: $L(Y^*_{p-1})\le L(A)+\mathbf 1_0$. Es (K1-I), «como en el Paso 3».
- Paso 5, si el rango de $z'$ es mayor que el de $y'$: $L(Y^*_p)\ge L(A)+\mathbf 1_0$. Como $L(Y^*_p)=L(Y^*_{p-1})+\mathbf 1_x$, es (K1-II).

Las letras $z'$ e $y'$ son las del Paso 5 de la decimosexta. En «Lo que queda», el Paso 5 no usa la cuenta K1: lleva al caso (δ). Los Pasos 3 y 5 ya hacían la cuenta en el lugar. El Teorema D no usa (R3) ni la dirección «solo si».

*Sin prueba escrita.* Siguen así las cuentas «Hueco KP» y «Esquema AI.W.AII» (decimotercera, §8). Ninguna prueba de la cadena de U las usa. La decimocuarta, §7, menciona la del hueco KP, junto a la del centro K1.

*Control.* §7, parte B.

## 5. Hallazgo 5: de qué depende cada resultado

La auditoría, §5, da una tabla de dependencias. Estas tablas la completan. Agregan el lugar de cada resultado y los pasos del Teorema D. Dan las citas directas de cada prueba. «Esta nota» es este texto. «Asistido» quiere decir asistido por cómputo.

### 5.1 La base

| Resultado | Nota, lugar | Usa | Tipo |
|---|---|---|---|
| Lema de clases, Corolario 1 | décima, §2 | definición literal, con pesos | a mano |
| Principio de borde | undécima, §1 | Lema de clases | a mano |
| Lemas del puente I y II | undécima, §2 | cuentas $L_t$ | a mano |
| Modos de las puntas | duodécima, §1 | cuentas $L_t$ | a mano |
| Lema de inversión | duodécima, §2 | cuentas $L_t$ | a mano |
| Corolario R, partes 1 y 2 | duodécima, §2 | Lema de inversión; tercera parte, renglones 1 y 5 | a mano |
| Corolario R, tercera parte | esta nota, §3 | (1) y (5): definición de la inversa; (2) a (4): Lema de inversión, Corolario R, parte 1 | a mano |
| Lema de la pareja interior | duodécima, §3 | puentes I y II | a mano |
| (F1) y (F2) | duodécima, §3; decimotercera, §1 | reglas (i) y (ii) | a mano |
| Hecho simple, cuenta (1) | decimocuarta, §1 | definiciones | a mano |
| Desigualdad (2) | decimoquinta, §1 | definiciones | a mano |
| Lema de la palabra de rangos | esta nota, §1 | Principio de borde, Corolario 1 | a mano |

### 5.2 Teorema D y corolarios

| Resultado | Nota, lugar | Usa | Tipo |
|---|---|---|---|
| Lema de las puntas | decimotercera, §3 | (F1), (F2), modos de las puntas | a mano |
| Proposición G, con (G4) | decimotercera, §4 | puentes I y II, Lema de las puntas, modos de las puntas | a mano |
| Lema T | decimotercera, §5 | (G4), Lema de la pareja interior | a mano |
| Teorema P, Corolario P | decimotercera, §5 | Proposición G, Lema T | a mano |
| Tablas de tipos, lista de esquemas | decimotercera, §5 | Teorema P, modos forzados | a mano |
| Proposición de la forma inversa | esta nota, §2 | Lema de inversión, tablas de tipos | a mano |
| Lema L | decimocuarta, §2 | cuenta (1), hecho simple, puente I, pareja interior | a mano |
| Lema L′ | decimocuarta, §3 | Lema L, Lema de inversión, Corolario R con su tercera parte | a mano |
| Lema C′ | decimocuarta, §4 | cuentas $L_t$ | a mano |
| Teorema L | decimocuarta, §5 | caso A: Proposición G, Teorema P, lista, tablas, Lemas L, L′ y C′; caso B: forma inversa, Corolario R con su tercera parte | a mano |
| Corolario L (decimocuarta) | decimocuarta, §5 | Teorema L | a mano |
| Lema M | decimoquinta, §2 | cuenta (1), hecho simple, puente I, pareja interior | a mano |
| Lema M′ | decimoquinta, §3 | Lema M, Lema de inversión, Corolario R con su tercera parte | a mano |
| Prueba de (R1) | decimoquinta, §5 | Lema M, Paso 1 del Lema L, desigualdad (2) | a mano |
| Lema de la cuenta K1, dirección «si» | esta nota, §4 | reglas (i) y (ii) | a mano |
| Lema S | decimosexta, §2 | definiciones de (M1), (M2), (M1′), (M2′) y de $W^*$; puntos 3 y 4 por inversión | a mano |
| Lema A⁺ | decimosexta, §4 | desigualdad (2), Lema M′ | a mano |
| Lema Id | decimosexta, §3 | construcción directa; hecho simple | a mano; no hace falta |
| **Teorema D** | decimosexta, §5 | ver abajo | a mano |
| **Corolario D1** | decimosexta, §6 | Corolario L (decimocuarta), Teorema D | a mano |
| **Corolario D2** | decimosexta, §6 | D1, Corolario U₀₁ | asistido, por U₀ y U₁ |

*El Teorema D, paso por paso.*

- Reducción: Proposición G; Teorema L, parte 2; forma inversa; Corolario R con su tercera parte.
- Paso 1: prueba de (R1); Lema A⁺; Lemas M y M′.
- Paso 2: Lema S, puntos 1 y 3.
- Pasos 3 y 5: cuenta K1, dirección «si», hecha en el lugar.
- Paso 4: Lema Id. No hace falta: observación del revisor de la decimosexta.
- Paso 6: Lema M con $Q=Q_1$; Lema S.
- Paso 7: Lemas del puente I y II; cuenta (1).

*Lo que no usa.* El Lema C figura en una tabla de la decimocuarta, §5. La prueba del Teorema L no lo cita: el caso B sale por inversión. El Teorema D no usa (R2), (R3) ni el Lema A. Tampoco usa la dirección «solo si» de la cuenta K1.

### 5.3 Teoremas U₀ y U₁

| Resultado | Nota, lugar | Usa | Tipo |
|---|---|---|---|
| Proposición N | undécima, §3 | puentes I y II, modos forzados, modos de las puntas | a mano |
| Corolario N | undécima, §3 | Proposición N, puentes | a mano |
| Lema de cancelación | undécima, §8 | Corolario N | a mano |
| Vectores realizables, candidatos | undécima, §8 | definiciones | a mano |
| «Un candidato define una estructura válida» | undécima, §8 | cuentas directas, Corolario N | a mano |
| Lema del candidato mínimo | undécima, §8 | Corolario N, Lema de cancelación, realizables | a mano |
| **Teorema U₀** | undécima, §8 | Lema del candidato mínimo; `cota_sin_parejas.cpp` | asistido |
| Proposición N₁ | duodécima, §3 | pareja interior, (F1), (F2), modos de las puntas, puentes | a mano |
| Inversión de las formas | duodécima, §3 | Lema de inversión | a mano |
| Lema del criterio | duodécima, §4 | (a): puentes I y II, modos de las puntas; (b): formas 1, 3, 5 y 7 de la Proposición N₁ | a mano |
| Corolario del criterio | duodécima, §4 | Proposición N₁, Inversión de las formas, Lema del criterio (b) | a mano |
| (E1) a (E3) | duodécima, §5 | cuentas directas | a mano |
| Lema de bajada | duodécima, §5 | (E1), Lema del criterio (a) | a mano |
| Lemas de tope 1 y 3 | duodécima, §6 | (E2), identidad final | a mano |
| Finitud | duodécima, §6 | (E2), (E3), topes | a mano |
| «De los vectores a un dato» | duodécima, §6 | (E3) | a mano |
| **Teorema U₁** | duodécima, §7 | Corolario del criterio, Corolario R, Lema de bajada, (E2), topes, «De los vectores a un dato»; `estructuras_minimas.cpp`, `casos_por_estructura.cpp`, `une_casos_una_pareja.py` | asistido |
| **Corolario U₀₁** | duodécima, §7 | U₀, U₁ | asistido |

### 5.4 El uso de U

| Resultado | Nota, lugar | Usa | Tipo |
|---|---|---|---|
| Proposición RW | decimoséptima, §2 | U, con el Lema de la palabra de rangos (esta nota, §1); U₀; Lema H; Hecho 3; Lema D; Proposición R del esqueleto; Teorema del esqueleto; Teoremas L1 y L3 | a mano, sobre resultados citados. Son asistidos U₀, el Teorema del esqueleto, L1 y L2 |

*Corrección propuesta.* La decimosexta, §6, puede citar las tablas 5.2 y 5.3. Reemplazan su párrafo «De qué depende».

## 6. Hallazgo 6: nombres y homónimos

Ningún homónimo cambia una prueba. Pueden llevar a una cita equivocada. La corrección es la de la auditoría: en cada cita, nombrar la nota.

### 6.1 Conceptos con dos sentidos

| Nombre | Sentido y nota | Otro sentido y nota |
|---|---|---|
| Especial | décima, §3: las ocho letras de las parejas de $B$ y de $E$ | undécima en adelante: $a$, $b$, $e$ y $f$, de rangos 1, 3, 5 y 7. En la ventana de tipo L (decimoséptima, §1): $u$, $v$, $x$, $y$, $p$, $h$, $r$ y $r'$. En el paso $C\to B$, $u$, $v$, $x$ e $y$ son letras de más, salvo que una sea $p$ |
| Genérica | décima, §3: puede estar en una pareja de $C$ | esqueleto, §1, y decimoséptima, §1: suelta en las tres palabras |
| Forma | undécima, §3: forma normal (Proposición N) | duodécima, §3: formas 0 a 7; decimotercera, §4: continuación con tramos y modos; [Parejas del tipo L](PAREJAS_TIPO_L.md), §1: formas (a) y (b) |
| Esquema | duodécima, §4: los esquemas 1 a 7, con segmentos y juntas | decimotercera, §5: una terna, como KP.K1.H. La decimotercera, §5, da la correspondencia |
| Lugar | décima, §1: cantidad de letras hasta una letra suelta | undécima en adelante: el índice, con un orden fijo dentro de cada pareja. Coinciden en las letras sueltas |
| Hecho 3 | [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6, «partir en $C$». Una continuación de $C$ con una pareja partida continúa a $C$. Lo citan la décima, §9, el esqueleto, §1 y §2, y la decimoséptima. La décima, §7, lo usa sin nombre | [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §4: otro enunciado, sobre pilas. El «hecho simple» de la decimocuarta, §1, dice lo mismo, con una o más parejas |
| Paso 1, Paso 2, … | pasos del Lema L (decimocuarta) | pasos del Teorema D (decimosexta) y de la Proposición RW (decimoséptima) |

### 6.2 Enunciados con la misma letra

| Letra | Enunciados de la cadena | Otros enunciados con ese nombre |
|---|---|---|
| A | Corolario A (duodécima, §7); Lema A, con (A1) y (A2) (decimoquinta, §4); Lema A⁺ (decimosexta, §4); pasos (A1) a (A4) del Teorema L (decimocuarta, §5) | Lema A en ULTIMO_PUNTO_LIBRE y en CASO_CRUZADO_TRES_TERNAS |
| C | (C1) a (C6) (undécima, §3); (c1) a (c4) (decimotercera, §4); Lemas C y C′ (decimocuarta, §4) | Lema C en otras cuatro notas |
| D | Teorema D, Corolarios D1 y D2 (decimosexta); Lema D (Dos parejas en el medio, §6; lo citan la décima, el esqueleto y la decimoséptima) | Lema D en ULTIMO_PUNTO_LIBRE y TEOREMA_P_MAS; Corolario D en DOS_NUCLEOS y otras; Pregunta D2 y Teorema D9 en DOMINANCIA_DE_UN_LADO |
| E, F | Corolario E (decimotercera, §2); Corolarios E-I y E-II (undécima, §4); (E1) a (E3) (duodécima, §5); vectores $E(v)$ y $F(v)$ (undécima, §5; duodécima, §1); $E_i$ y $F_i$ (undécima, §8); $E$ de la decimoquinta, §5, y de esta nota; $E$ y $F$ del Teorema D | Corolario E en G2_CON_PESOS. Los vectores coinciden donde se cruzan: $E=E(p-2)$ y $F=F(p)$ |
| F | (F1) y (F2) (duodécima, §3; decimotercera, §1); Proposición F (undécima, §6); tipo F y Proposición F⁺ (esqueleto) | Proposición F y Lema F en otras notas |
| G | Proposición G y (G1) a (G4) (decimotercera, §4) | Corolario G (G2_CON_PESOS); Corolarios G1 y G2 (esqueleto); la letra $g$ |
| H | Lema H (Tres pasos con dos parejas, §2); Lema de inserción, su versión por clases (decimotercera, §2); tipo de hueco H (decimotercera, §5) | Lema H′ (Tres pasos con dos parejas y otras); Lema H0 (SEGMENTOS y BANDAS) |
| K | (K1) y (K2) de la ventana (esqueleto, §1); centros K1 y K3, tipo KP (decimotercera, §5); Lema de la cuenta K1 (esta nota, §4) | Proposición K (DOS_PASOS_PAREJA_ALTA, §4); Corolario K (DOS_NUCLEOS); Lema K (TRES_TERNAS_DOS_EN_EL_MEDIO, §3) |
| L | Lema L, Lema L′, Teorema L, Corolario L (decimocuarta); Corolario L, sin repetición (undécima, §5); Teoremas L1 a L3 y tipo L (Parejas del tipo L; esqueleto) | Teorema L en REGIMEN_LEXICOGRAFICO; Proposición L en DOS_PAREJAS_EN_EL_MEDIO y CIMA_TRES_TERNAS |
| M | Proposición M, con (M1) a (M3) (undécima, §7); Lema M, con (M0) a (M2) (decimoquinta, §2); Lema M′ (decimoquinta, §3) | Proposición M en DOS_PAREJAS_EN_EL_MEDIO |
| N | Proposición N y Corolario N (undécima, §3); Proposición N₁ (duodécima, §3) | Proposición N en DOS_NUCLEOS y DOS_PAREJAS_EN_EL_MEDIO |
| P | Teorema P y Corolario P (decimotercera, §5); Lema P (Once puntos por capas, §7; lo citan la décima y la decimoséptima, §5) | Teorema P en SEGMENTOS y TEOREMA_R_PRIMA; Teorema P+ en TEOREMA_P_MAS |
| R | Corolario R (duodécima, §2); Proposición R, con (R1) a (R3) (decimoquinta, §5); Proposición R del esqueleto, §2 (la citan Parejas del tipo L y la decimoséptima) | Corolarios R y R1 en TEOREMA_R; Corolario R′ en TEOREMA_R_PRIMA; Proposición R en TRES_PASOS_DOS_PAREJAS |
| S | Lema S (decimosexta, §2); el origen $S$ | Lema S en otras cinco notas |
| T | Lema T (decimotercera, §5); tipo T y Proposición T⁺ (esqueleto) | Lema T en PEGADOS_Y_DOMINANCIA y TEOREMA_P_MAS; Teorema T en Tres pasos con dos parejas y otras |
| U | Hipótesis U; Teoremas U₀ y U₁, Corolario U₀₁ (undécima, duodécima) | Lema U (esqueleto, §3; DOS_NUCLEOS). La decimoséptima, §5, lo advierte: «El Lema U no es la Hipótesis U». Pregunta U y lista $U_0$ (CONTINUAR_20 y otras); Proposición U en otras notas |
| W | centro W (decimotercera, §5); $W^*_n$ (decimoquinta, §1); palabras $W_c$ de la ventana; Pregunta W | Lema W en PEGADOS_Y_DOMINANCIA |

### 6.3 Letras con dos usos

| Letra | Usos |
|---|---|
| $g$ | letra nueva del paso abstracto, de rango 9; letra $g=c-1$ de la ventana; en la decimoséptima, §2, la cantidad de genéricas de $C'$ |
| $n$ | letra nueva $n=c-2$ de la ventana; cantidad de parejas en la decimotercera |
| $c$ | cima de la ventana; letra de $S$ en los esquemas; último lugar de $D$ en los Lemas L y M y en el Paso 7 |
| $p$, $h$ | letras de la ventana de tipo L; lugar $p$ de los centros; huecos $h_1$ y $h_2$ |
| $x$ | letra suelta del corte K1; lugar $x$ del Lema L; letra de la pareja $\{x,y\}$ de la ventana |
| $k$, $K$ | $k$ es la cantidad de letras de más; $K$ es la cota de U y también la cantidad de segmentos de un esquema |

### 6.4 Nombres nuevos de esta nota

Lema de la palabra de rangos (§1). (Inv1) a (Inv3) y Proposición de la forma inversa (§2). Corolario R, tercera parte (§3). Lema y Corolario de la cuenta K1, con (K1-I) y (K1-II) (§4). Busqué choques en la carpeta de las notas. «K1» choca con (K1) de la ventana y con el centro K1. El nombre dice «cuenta K1», como las notas. Los nombres (Inv1) a (Inv3) evitan otro choque. La carpeta tiene (S1) a (S5) en TRES_PASOS_TIPO_L y (S1) a (S6) en TEOREMA_R_SAT. Lo señaló el revisor.

## 7. Cómputo

*Programa.* [control_complementos_u.py](complementos_u/control_complementos_u.py). Solo biblioteca estándar. Python 3.9. No usa programas de las notas. Registro: [complementos_u.log](complementos_u/complementos_u.log), salido de ese programa.

*Qué decide «tiene continuación».* Una búsqueda sobre el destino, lugar por lugar, con memoria. Usa las reglas (i) y (ii) por rangos, con las cuentas $L_t$ empaquetadas. Es la misma idea que `minimos.cpp` de la auditoría. La escribí desde las definiciones.

### Parte A: inversión de formas y de esquemas, datos abstractos

*Qué recorre.* Un dato tiene cuatro partes. Son $N$, las parejas de $S$ y los huecos de $Y$. La cuarta dice qué modos sirven a cada lugar de $\partial S$. Pueden ser I, II o los dos. Respeta las reglas de servir, los modos de las puntas y la continuación. Recorre todos los datos con $3\le N\le 10$. Todo par $(S,Y)$ con continuación y $k\le 6$ da uno de esos datos, con $N=k+4$. El recorrido cubre de más: no todo dato sale de un par.

*Qué comprueba.*

- En cada dato: el dato invertido es válido.
- Las puntas pasan como en (Inv3). Vale el Lema de las puntas.
- Las formas del dato invertido son las imágenes de las formas del dato.
- En cada forma vale (G4). Todo lugar de $\partial S$ está en un tramo.
- Los tipos de cada forma están en la tabla. El esquema de la imagen es el inverso.
- Cada junta es alineada o central.
- Si toda pareja es junta, el esquema está en la lista. Su cantidad de parejas es la de la lista.

*Resultado.* 477 227 datos y 357 540 formas. Un dato da a cada lugar un conjunto de modos. En $0$ y en $N$ lo fijan las reglas. Con un solo modo en los demás lugares, serían 80 490 datos. El revisor obtuvo esa cifra. Ninguna falla. Tienen alguna forma 196 895 datos. Un dato sin forma no contradice la Proposición G: la forma puede pedir otro destino. Aparecen los 26 esquemas. Los 26 aparecen también con toda pareja en junta. Cada esquema tiene tantas formas como su inverso. La lista de la decimotercera coincide con la regla de los modos. Da 1, 7, 13 y 5 ternas con 0, 1, 2 y 3 parejas. Da 1, 4, 8 y 4 clases de inversión. Las formas 1 a 7 de la duodécima pasan a 2, 1, 4, 3, 6, 5 y 7.

### Parte B: pares reales

*Qué recorre.* Todo origen con $k\le 2$ y todo destino, por rangos. Arma $S^R$ e $Y^R$ al invertir los bloques, sin usar el Lema de inversión.

*Qué comprueba.*

- (Inv1) en cada lugar.
- La continuación de $(S,Y)$ y la de $(S^R,Y^R)$.
- Las formas y los esquemas de los dos pares.
- El Lema de la cuenta K1, en las dos direcciones. Compara las cuentas con una búsqueda directa sobre $S'$.
- El Corolario de la cuenta K1. Mira cada forma K1 y cada letra $u'$ con la hipótesis.

*Resultado.* Ninguna falla.

| $k$ | Pares $(S,Y)$ | Con continuación | Formas |
|---|---|---|---|
| 0 | 312 | 152 | 176 |
| 1 | 44 640 | 16 544 | 21 272 |
| 2 | 4 294 800 | 1 215 856 | 1 601 092 |

Aparecen los 26 esquemas. Cada esquema aparece tantas veces como su inverso. El Lema de la cuenta K1 tuvo 938 608 casos de pareja y orden. En todos, la búsqueda directa coincide con las cuentas. La misma $Y$ continúa a $S'$ en 912 070. (K1-I) vale en 605 946 y (K1-II) también en 605 946. La igualdad sale de la inversión: lleva un caso de (K1-I) a uno de (K1-II). El Corolario de la cuenta K1 tuvo 91 290 pares de forma K1 y letra $u'$. Son 76 760 casos distintos de origen, destino, pareja y orden. En todos, la pareja central se parte con la misma $Y$. El revisor obtuvo las dos cifras.

### Parte C: «partible» bajo inversión

*Qué recorre.* Toda palabra de rangos con $k\le 4$: 10 253 832 palabras.

*Qué comprueba.*

- Cada palabra $w$ tiene continuación si y solo si $w^R$ la tiene.
- En cada pareja y orden: $w_{uv}$ tiene continuación si y solo si $(w^R)_{vu}$ la tiene.
- «Partible», «sin parejas partibles» y «caso mínimo» valen igual en $w$ y en $w^R$.
- Con $k\le 3$ compara además las tuplas $(w_{uv})^R$ y $(w^R)_{vu}$, en un orden por pareja.
- Comprueba el hecho simple: una pareja partible implica continuación.

Cada decisión sale de la búsqueda. La hace por separado para $w$ y para $w^R$.

*Resultado.* Ninguna falla. Se miraron 15 628 212 parejas, cada una en sus dos órdenes. Con $k\le 3$ se compararon las tuplas de 918 612 parejas, en un orden por pareja. Las cifras coinciden con las publicadas.

| $k$ | Palabras | Con continuación | Una pareja, sin partible | Casos mínimos: sin parejas y con una |
|---|---|---|---|---|
| 0 | 52 | 48 | 0 | 20 y 0 |
| 1 | 1 860 | 1 760 | 64 | 8 y 64 |
| 2 | 40 020 | 38 612 | 1 692 | 28 y 256 |
| 3 | 668 000 | 653 192 | 26 040 | 16 y 208 |
| 4 | 9 543 900 | 9 412 864 | 303 496 | 0 y 16 |

Con $k=4$, las cuentas por cantidad de parejas coinciden con la decimotercera, §7. Son 936 176, 3 553 492, 3 687 796, 1 179 000 y 56 400. Con $k\le 4$, todo origen con continuación y dos parejas o más tiene una pareja partible. Con $k\le 4$ hay 616 casos mínimos: las palabras del Corolario U₀₁. La auditoría, §6, da la misma cifra con $k\le 6$. Esas cifras son datos. Confirman la búsqueda. No prueban nada nuevo.

*Tipo.* Los tres son controles. No son pruebas. La Parte A recorre casos finitos. §2 prueba el enunciado para todo $N$. Las Partes B y C contrastan §3 y §4 con la definición. Lo hacen hasta donde llega el recorrido.

*Procesador.* La corrida del registro usó 263 s. La Parte A usó 10 s. La B usó 36 s. La C usó 216 s. Con las pruebas previas y la corrida anterior, el total fue de unos 630 s. Un solo proceso a la vez.

## 8. Qué cierra y qué no

*Cierra, por escrito.*

- Hallazgo 1. Las cinco piezas tienen lugar exacto en la Proposición RW. El Lema de la palabra de rangos cubre el paso de pesos a rangos.
- Hallazgo 2. La inversión de formas y de esquemas tiene prueba completa: §2.
- Hallazgo 3. La tercera parte del Corolario R tiene prueba: §3.
- Hallazgo 4. El Lema de la cuenta K1 tiene prueba, en las dos direcciones. (R3) tiene prueba. El Teorema D usa solo la dirección «si».
- Hallazgo 5. La tabla de dependencias está completa para D, D1, D2, U₀ y U₁: §5.
- Hallazgo 6. La tabla de nombres está en §6.

*No cierra.*

- Las notas del repositorio no cambiaron. Faltan las correcciones en cada una:
  - décima, §7: citar la Proposición RW y el Lema de la palabra de rangos;
  - duodécima, §2: agregar la tercera parte al Corolario R;
  - decimotercera, §5, «Inversión»: citar la prueba de §2;
  - decimoquinta, §5, prueba de (R3): citar el Corolario de la cuenta K1;
  - decimosexta, §6: usar las tablas de §5;
  - cada cita: nombrar la nota.
- Esta nota tiene una revisión independiente de una IA: §11. No tiene revisión humana.
- U con $K=4$ sigue candidata. Depende de U₀ y U₁, asistidos por cómputo. Depende también de revisar toda la cadena.
- Las cuentas «Hueco KP» y «Esquema AI.W.AII» de la decimotercera, §8, siguen sin prueba. No están en la cadena.
- El «Criterio» y la «Bajada» de la decimotercera, §6, siguen sin prueba. Tampoco están en la cadena.

## 9. Qué no dice

- No prueba la Hipótesis U. No dice que U quede probada.
- No responde la Pregunta W sin U.
- No prueba la conjetura de Stanley ni la Conjetura A.
- Los controles de §7 no son pruebas.

## 10. Archivos

- [control_complementos_u.py](complementos_u/control_complementos_u.py): el control de §7.
- [complementos_u.log](complementos_u/complementos_u.log): su registro.
- La revisión y sus archivos: §11.

## 11. Revisión

*Informe.* [REVISION_COMPLEMENTOS_HIPOTESIS_U.md](REVISION_COMPLEMENTOS_HIPOTESIS_U.md). Programa y registro del revisor: [revision_complementos_hipotesis_u/](revision_complementos_hipotesis_u/).

*Quién.* Otra instancia de Claude Opus 5.5 (Anthropic). Ningún humano revisó la nota ni la revisión. El revisor escribió su propio programa. No abrió el de esta nota. Abrió el registro al final. Un límite: autor y revisor son el mismo modelo. Sus errores pueden coincidir.

*Veredicto.* Pruebas correctas; ningún hallazgo grave ni medio; ocho menores.

| Hallazgo | Qué pedía | Estado |
|---|---|---|
| M1 | §4: el Paso 5 del Teorema D usa (K1-I) si $z'$ tiene rango 0 | aplicado |
| M2 | §4: la decimocuarta, §7, nombra las cuentas del hueco KP y del centro K1 | aplicado |
| M3 | §1 y §5.4: contar el Teorema U₀ entre los asistidos | aplicado |
| M4 | §5: quitar (2) de la fila del Lema M; agregar el Corolario N a «Un candidato…» | aplicado |
| M5 | §6.1, «Especial»: agregar «salvo que una sea $p$» | aplicado |
| M6 | §6.2, fila K: nombrar la Proposición K y el Corolario K de otras notas | aplicado; suma también el Lema K |
| M7 | §6.4: (S1) a (S3) chocan con nombres de otras notas | aplicado: ahora son (Inv1) a (Inv3) |
| M8 | §7: nombrar las unidades de 477 227, 91 290 y 918 612 | aplicado |

*Nombres viejos.* El informe usa (S1) a (S3). Son los actuales (Inv1) a (Inv3).

*Observaciones sin corrección pedida.* Son tres. La fila «Hecho 3» suma ahora las citas que dio el revisor. La segunda respalda con datos la «Lectura» del Lema de la cuenta K1. La tercera muestra que el lema necesita la hipótesis «$Y$ continúa a $S$». Esas dos son datos del revisor, con $k\le 3$.

*Qué rehízo.* A mano, las pruebas nuevas y las citas de §1 a §4. Por cómputo, las Partes A y C enteras. También la Parte B entera con $k\le 3$. Esta nota llega a $k\le 2$.

*Qué no cubrió.* El Lema de la palabra de rangos con pesos literales. La Parte B entera con $k=4$: corrió una muestra. Las pruebas de los resultados citados. Miró por muestreo las filas de §5 y §6.

*El programa.* Por M8, el programa nombra ahora las unidades. Cuenta además dos cifras nuevas. Una: los datos con un solo modo por lugar, 80 490. Otra: los casos distintos del corolario, 76 760. Coinciden con las del revisor. El registro salió de esa versión. Las demás cifras no cambiaron. Ninguna comprobación falla.
