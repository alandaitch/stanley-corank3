# Una pareja en el origen: la cota es 4

*23 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Forma normal de una continuación y finitud de los casos mínimos](FORMA_NORMAL.md). Usa su marco y sus lemas. Trata un paso abstracto, con un destino de dos parejas y la letra nueva suelta.

*Alcance del título.* La nota da la lista completa de los casos mínimos con exactamente una pareja en el origen. Todos tienen a lo sumo cuatro letras de más. La nota no trata los orígenes con dos parejas o más. No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.

## Resumen

- **Lema de inversión (§2; a mano).** Leer $S$ e $Y$ al revés conserva «$Y$ continúa a $S$». Cambia la regla (i) por la regla (ii).
- **Proposición N₁ (§3; a mano).** Sea $S$ un origen con exactamente una pareja. Toda continuación se lleva a una de ocho formas. En la forma 0, $S$ con la pareja partida tiene continuación. Las formas 1 a 7 son *esquemas*. Los esquemas 2, 4 y 6 son los inversos de los esquemas 1, 3 y 5.
- **Lema del criterio (§4; a mano).** En cada esquema, «tiene continuación» sale de una cadena de conjuntos con condiciones de Gale.
- **Lema de bajada (§5; a mano).** La estructura de un caso mínimo es mínima entre las estructuras con datos.
- **Lemas de tope (§6; a mano).** En los esquemas 1 y 3, una estructura mínima tiene cada clase a lo sumo dos veces en el segmento anterior a la pareja alineada. Los esquemas 5 y 7 tienen cajas finitas.
- **Teorema U₁ (§7; asistido por cómputo).** Todo caso mínimo con exactamente una pareja tiene a lo sumo cuatro letras de más. Las palabras de rangos son 544: 64, 256, 208 y 16, con una, dos, tres y cuatro letras de más. Todas están en el régimen. Con $a$ anterior a $b$ son 272: las mismas 272 de la décima nota.
- **Corolario A (§7).** En un caso mínimo con una pareja, la pareja de $S$ comparte un lugar con una pareja de $Y$, en toda continuación.
- **Con el Teorema U₀.** Todo caso mínimo con a lo sumo una pareja tiene a lo sumo cuatro letras de más. Son 616 palabras de rangos.
- **Lo que queda (§9).** Los orígenes con dos parejas o más. Los datos no muestran ningún caso mínimo así. La nota no lo prueba.

## 1. Marco

Las definiciones son las de la [undécima nota](FORMA_NORMAL.md), §1: origen, destino, parejas, prefijo, servir, continuación, reducción, caso mínimo, rangos, cuentas $L_t$, lugares, frontera, modos $\mathrm{I}(m)$ y $\mathrm{II}(m)$, continuación por clases y Principio de borde. «Continuación» quiere decir continuación por clases.

*Notación.* Para un conjunto $X$, $L(X)$ es el vector $(L_t(X))_{t=1..9}$. Para una letra $c$, $\mathbf 1_c$ es el vector $([c<t])_{t=1..9}$. Las desigualdades entre vectores valen en cada coordenada. Un rango es *especial* si es 1, 3, 5 o 7. Es *de más* si es 0, 2, 4, 6 u 8. El rango 9 es el de la letra nueva.

*Vectores de diferencias.* $F(v)=L(S_v)-L(Y_v)$ y $E(v)=L(Y_{v+1})-L(S_v)$. $\mathrm{I}(v)$ dice $F(v)\ge 0$. $\mathrm{II}(v)$ dice $E(v)\ge 0$.

**Modos de las puntas.** Valen siempre $\mathrm{I}(0)$, $\mathrm{II}(0)$, $\mathrm{I}(N)$ e $\mathrm{II}(N)$.

*Prueba.* $\mathrm{I}(0)$: los dos conjuntos son vacíos. $\mathrm{II}(0)$: $L_t(Y_1)\ge 0$. $\mathrm{I}(N)$: $Y_N\subset L\cup\{g\}$ y $g$ tiene rango 9, entonces $L_t(Y_N)\le L_t(L)=L_t(S_N)$. $\mathrm{II}(N)$: $Y_{N+1}=L\cup\{g\}$ y $L_t(Y_{N+1})=L_t(L)$. $\blacksquare$

*La pareja de $S$.* En toda la nota, $S$ tiene exactamente una pareja. Ocupa los lugares $j$ y $j+1$, con $1\le j\le N-1$. Entonces $\partial S=\{0,\dots,N\}\setminus\{j\}$. El conjunto $S_m$ con $m\ne j$ no depende del orden dentro de la pareja. $S_j$ sí depende. Los *huecos* de $Y$ son $h_1<h_2$: la pareja $i$ de $Y$ ocupa los lugares $h_i$ y $h_i+1$. Vale $h_2\ge h_1+2$.

## 2. Inversión

*Definición.* Para una disposición $X$, la *inversa* $X^R$ tiene los mismos bloques en el orden inverso. $S^R$ es un origen. $Y^R$ es un destino, con las mismas parejas y con $g$ suelta.

**Lema de inversión.** $Y$ continúa a $S$ si y solo si $Y^R$ continúa a $S^R$. Con más detalle, para $0\le m\le N$:

- $\mathrm{I}(m)$ en $(S^R,Y^R)$ equivale a $\mathrm{II}(N-m)$ en $(S,Y)$;
- $\mathrm{II}(m)$ en $(S^R,Y^R)$ equivale a $\mathrm{I}(N-m)$ en $(S,Y)$;
- $m\in\partial S^R$ equivale a $N-m\in\partial S$, y $m\in\partial Y^R$ equivale a $N+1-m\in\partial Y$.

*Prueba.* $S^R_m=L\setminus S_{N-m}$ e $Y^R_m=(L\cup\{g\})\setminus Y_{N+1-m}$. La letra $g$ no cuenta en ningún $L_t$. Entonces $L_t(S^R_m)=L_t(L)-L_t(S_{N-m})$ y $L_t(Y^R_m)=L_t(L)-L_t(Y_{N+1-m})$.

- $\mathrm{I}(m)$ invertido dice $L_t(Y^R_m)\le L_t(S^R_m)$. Equivale a $L_t(Y_{N+1-m})\ge L_t(S_{N-m})$: es $\mathrm{II}(N-m)$.
- $\mathrm{II}(m)$ invertido dice $L_t(Y^R_{m+1})\ge L_t(S^R_m)$. Equivale a $L_t(Y_{N-m})\le L_t(S_{N-m})$: es $\mathrm{I}(N-m)$.

Las fronteras salen de la definición. Sea $m\in\partial S^R$ con $1\le m\le N-1$, y sea $m'=N-m$. Entonces $m'\in\partial S$ y $1\le m'\le N-1$. La regla (i) para $m$ en el par invertido pide $m\in\partial Y^R$ e $\mathrm{I}(m)$ invertido. Es $m'+1\in\partial Y$ e $\mathrm{II}(m')$: la regla (ii) para $m'$. La regla (ii) para $m$ pide $m+1\in\partial Y^R$ e $\mathrm{II}(m)$ invertido. Es $m'\in\partial Y$ e $\mathrm{I}(m')$: la regla (i) para $m'$. $\blacksquare$

**Corolario R.** $S$ tiene continuación si y solo si $S^R$ la tiene. $S$ es un caso mínimo si y solo si $S^R$ lo es.

*Prueba.* La primera parte es el lema. Las reducciones conmutan con la inversión: partir una pareja en los dos órdenes, y quitar una letra suelta de más. $\blacksquare$

*Lectura.* El régimen de la décima nota es simétrico: la inversión lo conserva. La inversión cambia «$a$ anterior a $b$» por «$b$ anterior a $a$». Eso explica los pares de cifras del Teorema U₀: 26 y 26.

## 3. Forma normal con una pareja

**Lema de la pareja interior.** Sea $Y$ una continuación de $S$. Supongamos (a) o (b).

- (a) Valen $\mathrm{I}(j-1)$ e $\mathrm{I}(j+1)$, y los lugares $j$ y $j+1$ de $Y$ son de letras sueltas.
- (b) Valen $\mathrm{II}(j-1)$ e $\mathrm{II}(j+1)$, y los lugares $j+1$ y $j+2$ de $Y$ son de letras sueltas.

Entonces $S$ con la pareja partida tiene continuación, en cada uno de los dos órdenes.

*Prueba.* Sea $S^\circ$ el origen con la pareja partida, en un orden. Tiene los mismos conjuntos $S_m$ con $m\ne j$, y además el lugar $j$ en su frontera. (a) Sea $Y'$ igual a $Y$, con las letras de los lugares $j$ y $j+1$ en orden de la más pesada a la más liviana. La cuenta del Lema del puente I, con $p_0=j-1$ y $p=j+1$, da $\mathrm{I}(j)$ para $S^\circ$ e $Y'$. Cambia solo el conjunto $Y_j$. Los lugares $j-1$, $j$ y $j+1$ están en $\partial Y'$. El lugar $j$ queda servido por (i). El lugar $j-1$, si usaba $Y_j$, queda servido por (i). Los demás lugares usan conjuntos que no cambiaron. (b) Igual, con el Lema del puente II: $Y'$ ordena los lugares $j+1$ y $j+2$ de la más liviana a la más pesada. Vale $\mathrm{II}(j)$. Cambia solo $Y_{j+1}$. El lugar $j$ queda servido por (ii). El lugar $j+1$, si usaba $Y_{j+1}$, queda servido por (ii) con $Y_{j+2}$. $\blacksquare$

*Modos forzados.* Sea $Y$ una continuación de $S$ y sea $h$ un hueco.

- (F1) Si $h\ne j$, vale $\mathrm{II}(h)$. Con $h=N$ vale siempre. Con $h\le N-1$, el lugar $h$ está en $\partial S$ y no en $\partial Y$: lo sirve (ii).
- (F2) Si $h-1\ne j$, vale $\mathrm{I}(h-1)$. Con $h=1$ vale siempre. Con $h\ge 2$, el lugar $h-1$ está en $\partial S$, y $h\notin\partial Y$: lo sirve (i).

**Proposición N₁.** Sea $S$ un origen con exactamente una pareja, en los lugares $j$ y $j+1$. Sea $Y$ una continuación de $S$. Entonces vale la forma 0, o existe una continuación $Y^*$ de $S$, con las parejas en los mismos lugares que $Y$, en una de las formas 1 a 7.

- **Forma 0.** $S$ con la pareja partida tiene continuación, en los dos órdenes.
- **Forma 1.** $j=h_1$. Vale $\mathrm{I}$ en $[0,h_1-1]$ y en $[h_1+1,h_2-1]$. Vale $\mathrm{II}$ en $[h_2,N]$.
- **Forma 2.** $j=h_2-1$. Vale $\mathrm{I}$ en $[0,h_1-1]$. Vale $\mathrm{II}$ en $[h_1,h_2-2]$ y en $[h_2,N]$.
- **Forma 3.** $j=h_2$. Hay $p$ con $h_1<p<h_2$. Vale $\mathrm{I}$ en $[0,h_1-1]$, en $[p,h_2-1]$ y en $[h_2+1,N]$. Vale $\mathrm{II}$ en $[h_1,p-1]$.
- **Forma 4.** $j=h_1-1$. Hay $p$ con $h_1<p<h_2$. Vale $\mathrm{II}$ en $[0,h_1-2]$, en $[h_1,p-1]$ y en $[h_2,N]$. Vale $\mathrm{I}$ en $[p,h_2-1]$.
- **Forma 5.** Sea $u=j-1$. Los lugares $u+1$, $u+2$ y $u+3$ de $Y^*$ tienen la primera pareja y una letra suelta, en algún orden. Hay $p$ con $u+3\le p<h_2$. Vale $\mathrm{I}$ en $[0,u]$ y en $[p,h_2-1]$. Vale $\mathrm{II}$ en $[u+2,p-1]$ y en $[h_2,N]$.
- **Forma 6.** Sea $u=j-1$. Los lugares $u+1$, $u+2$ y $u+3$ de $Y^*$ tienen la segunda pareja y una letra suelta, en algún orden. Hay $p$ con $h_1<p\le u$. Vale $\mathrm{I}$ en $[0,h_1-1]$ y en $[p,u]$. Vale $\mathrm{II}$ en $[h_1,p-1]$ y en $[u+2,N]$.
- **Forma 7.** $h_1<j<h_2-1$. Vale $\mathrm{I}$ en $[0,h_1-1]$ y en $[j+1,h_2-1]$. Vale $\mathrm{II}$ en $[h_1,j-1]$ y en $[h_2,N]$.

«Vale $\mathrm{I}$ en $[x,y]$» dice $\mathrm{I}(m)$ para todo $x\le m\le y$. Un intervalo con $x>y$ es vacío.

*Prueba.* Usamos (F1), (F2), los modos de las puntas y los lemas del puente. Cada puente reordena un trecho de letras sueltas de $Y$. Conserva la continuación y los conjuntos $Y_n$ de las puntas del trecho. Los trechos que usamos en cada caso son disjuntos. Un puente de $x$ a $x$ no hace nada: alcanza el modo de la punta. Un lugar $m\ne j$ con $1\le m\le N-1$ *pide*: está en $\partial S$.

*Caso A: $j\notin\{h_1-1,h_1,h_2-1,h_2\}$.* Valen $\mathrm{I}(h_1-1)$, $\mathrm{II}(h_1)$, $\mathrm{I}(h_2-1)$ e $\mathrm{II}(h_2)$.

- *A1: $j\le h_1-2$.* El puente I de $0$ a $h_1-1$ da $\mathrm{I}$ en $[0,h_1-1]$. Los lugares $j$ y $j+1$ son sueltos. Vale (a) del Lema de la pareja interior: forma 0.
- *A2: $j\ge h_2+1$.* El puente II de $h_2$ a $N$ da $\mathrm{II}$ en $[h_2,N]$. Los lugares $j+1$ y $j+2$ son sueltos. Vale (b): forma 0.
- *A3: $h_1+1\le j\le h_2-2$.* Si $j\ge h_1+2$ y vale $\mathrm{I}(j-1)$: el puente I de $j-1$ a $h_2-1$ da $\mathrm{I}(j+1)$. Los lugares $j$ y $j+1$ son sueltos. Vale (a): forma 0. Si $j\le h_2-3$ y vale $\mathrm{II}(j+1)$: el puente II de $h_1$ a $j+1$ da $\mathrm{II}(j-1)$. Los lugares $j+1$ y $j+2$ son sueltos. Vale (b): forma 0. Si no vale ninguna de las dos: vale $\mathrm{II}(j-1)$, porque $j-1=h_1$ o porque $j-1$ pide y no lo sirve (i). Vale $\mathrm{I}(j+1)$, porque $j+1=h_2-1$ o porque $j+1$ pide y no lo sirve (ii). El puente I de $0$ a $h_1-1$, el puente II de $h_1$ a $j-1$, el puente I de $j+1$ a $h_2-1$ y el puente II de $h_2$ a $N$ dan la forma 7.

*Caso B: $j=h_1$.* Valen $\mathrm{I}(h_1-1)$, $\mathrm{I}(h_2-1)$ e $\mathrm{II}(h_2)$. Los puentes dan $\mathrm{I}$ en $[0,h_1-1]$ e $\mathrm{II}$ en $[h_2,N]$.

- Si vale $\mathrm{I}(h_1+1)$: el puente I de $h_1+1$ a $h_2-1$ da la forma 1.
- Si no: $h_1+1\le h_2-2$. El lugar $h_1+1$ pide y no lo sirve (i): vale $\mathrm{II}(h_1+1)$. Sea $p$ el menor $m>h_1+1$ con $\mathrm{I}(m)$. Existe y $p\le h_2-1$. Todo $m$ con $h_1+1\le m<p$ pide y no lo sirve (i): vale $\mathrm{II}(m)$. El puente I de $p$ a $h_2-1$ da la forma 5, con $u=h_1-1$. La letra suelta ocupa el lugar $u+3$.

*Caso C: $j=h_2$.* Valen $\mathrm{I}(h_1-1)$, $\mathrm{II}(h_1)$ e $\mathrm{I}(h_2-1)$. Sea $p$ el menor $m$ con $h_1<m<h_2$ e $\mathrm{I}(m)$. Todo $m$ con $h_1\le m<p$ pide y no lo sirve (i): vale $\mathrm{II}(m)$. Los puentes dan $\mathrm{I}$ en $[0,h_1-1]$ y en $[p,h_2-1]$.

- Si vale $\mathrm{II}(h_2+1)$: el puente II de $h_2+1$ a $N$ da la forma 6, con $u=h_2-1$. La letra suelta ocupa el lugar $u+3$.
- Si no: $h_2+1\le N-1$. El lugar $h_2+1$ pide y no lo sirve (ii): vale $\mathrm{I}(h_2+1)$. Vale $\mathrm{I}(N)$. El puente I de $h_2+1$ a $N$ da la forma 3.

*Caso D: $j=h_1-1$.* Valen $\mathrm{II}(h_1)$, $\mathrm{I}(h_2-1)$ e $\mathrm{II}(h_2)$. Sea $p$ como en el caso C. Vale $\mathrm{II}$ en $[h_1,p-1]$. Los puentes dan $\mathrm{I}$ en $[p,h_2-1]$ e $\mathrm{II}$ en $[h_2,N]$.

- Si vale $\mathrm{II}(h_1-2)$: vale $\mathrm{II}(0)$. El puente II de $0$ a $h_1-2$ da la forma 4.
- Si no: $h_1-2\ge 1$. El lugar $h_1-2$ pide y no lo sirve (ii): vale $\mathrm{I}(h_1-2)$. El puente I de $0$ a $h_1-2$ da la forma 5, con $u=h_1-2$. La letra suelta ocupa el lugar $u+1$.

*Caso E: $j=h_2-1$.* Valen $\mathrm{I}(h_1-1)$, $\mathrm{II}(h_1)$ e $\mathrm{II}(h_2)$. Los puentes dan $\mathrm{I}$ en $[0,h_1-1]$ e $\mathrm{II}$ en $[h_2,N]$.

- Si vale $\mathrm{II}(h_2-2)$: el puente II de $h_1$ a $h_2-2$ da la forma 2.
- Si no: $h_2-2>h_1$. El lugar $h_2-2$ pide y no lo sirve (ii): vale $\mathrm{I}(h_2-2)$. Sea $p$ el menor $m>h_1$ con $\mathrm{I}(m)$. Vale $p\le h_2-2$, y vale $\mathrm{II}$ en $[h_1,p-1]$. El puente I de $p$ a $h_2-2$ da la forma 6, con $u=h_2-2$. La letra suelta ocupa el lugar $u+1$.

Los cinco casos cubren todo $j$: no puede ser $j=h_1$ y $j=h_2-1$ a la vez. $\blacksquare$

**Inversión de las formas.** Sea $Y^*$ una continuación de $S$ en la forma 2, 4 o 6. Entonces $(Y^*)^R$ es una continuación de $S^R$ en la forma 1, 3 o 5.

*Prueba.* Por el Lema de inversión. Los huecos de $Y^R$ son $N+1-h_2$ y $N+1-h_1$. La pareja de $S^R$ empieza en el lugar $N-j$. $\mathrm{I}$ en $[x,y]$ pasa a $\mathrm{II}$ en $[N-y,N-x]$, y al revés. Forma 2: $j=h_2-1$ pasa a $N-j=N+1-h_2$, el primer hueco. Los tres intervalos pasan a los de la forma 1. Forma 4: $j=h_1-1$ pasa al segundo hueco, y $p$ pasa a $N+1-p$. Forma 6: $u$ pasa a $N-u-2$, y los tres lugares pasan a los lugares $N-u-1$, $N-u$ y $N-u+1$. $\blacksquare$

## 4. Esquemas y criterio

Desde aquí miramos los esquemas 1, 3, 5 y 7. Los otros tres salen por inversión.

*Segmentos y juntas.* Un esquema parte a $S$ en $K$ *segmentos* $B_1,\dots,B_K$, separados por *cortes de $S$*. Parte a $Y$ en $K$ segmentos $T_1,\dots,T_K$, separados por *cortes de $Y$*. Un segmento es un conjunto de letras en lugares seguidos. Puede ser vacío. Los segmentos de $Y$ tienen solo letras sueltas. La *junta* $k$ sigue al segmento $k$: tiene un corte de $S$ y un corte de $Y$. $Q$ es la pareja de $S$. $P$ y $P'$ son las dos parejas de $Y$, en el orden de $Y$. $c$, $c_1$, $c_2$, $c_3$ son letras de $S$. $x$ e $y$ son letras sueltas de $Y$.

| Esquema | $S$ | $Y$ |
|---|---|---|
| 1 | $B_1\ Q\ B_2\ c\ B_3$ | $T_1\ P\ T_2\ P'\ T_3$ |
| 3 | $B_1\ c_1\ B_2\ c_2\ B_3\ Q\ B_4$ | $T_1\ P\ T_2\ \ T_3\ P'\ T_4\ y$ |
| 5 | $B_1\ Q\ B_2\ c_2\ B_3\ c_3\ B_4$ | $T_1\ \{P,x\}\ T_2\ \ T_3\ P'\ T_4$ |
| 7 | $B_1\ c_1\ B_2\ Q\ B_3\ c_3\ B_4$ | $T_1\ P\ T_2\ x\ T_3\ P'\ T_4$ |

En el esquema 3, la junta 2 no tiene corte de $Y$, y la junta 4 es la letra final $y$. En el esquema 5 pasa lo mismo con la junta 2. En el esquema 5, la junta 1 de $Y$ tiene la pareja $P$ y la letra $x$, en cualquier orden.

*Vectores.* Sea $\Psi_0=0$. Para $k=1,\dots,K$:

$$\Phi_k=\Psi_{k-1}+L(B_k)-L(T_k),\qquad \Psi_k=\Phi_k+L(\text{corte de }S\text{ de la junta }k)-L(\text{corte de }Y\text{ de la junta }k).$$

$\Phi_k$ compara las partes de $S$ y de $Y$ anteriores a la junta $k$. $\Psi_k$ compara las partes que incluyen la junta.

*Condiciones.*

| Esquema | Condiciones |
|---|---|
| 1 | $\Phi_1\ge 0$, $\Psi_1\ge 0$, $\Phi_2\ge 0$, $\Psi_2\le 0$ |
| 3 | $\Phi_1\ge 0$, $\Psi_1\le 0$, $\Phi_2\le 0$, $\Psi_2\ge 0$, $\Phi_3\ge 0$, $\Psi_3\ge 0$ |
| 5 | $\Phi_1\ge 0$, $\Psi_1\le 0$, $\Phi_2\le 0$, $\Psi_2\ge 0$, $\Phi_3\ge 0$, $\Psi_3\le 0$ |
| 7 | $\Phi_1\ge 0$, $\Psi_1\le 0$, $\Phi_2\le 0$, $\Psi_2\ge 0$, $\Phi_3\ge 0$, $\Psi_3\le 0$ |

*Dato.* Un *dato* del esquema $e$ para $S$ es: una partición de $S$ como en la tabla; un orden $(P,P')$ de las parejas de $Y$; las letras sueltas de los cortes de $Y$; y conjuntos $T_1,\dots,T_K$ de letras sueltas. Pedimos $|T_k|=|B_k|$. Pedimos que los $T_k$, las parejas y las letras sueltas de los cortes partan a $L\cup\{g\}$. Pedimos las condiciones de la tabla.

*Identidad final.* En todo dato, $\Psi_K=0$: las partes completas de $S$ y de $Y$ tienen las mismas letras de rango menor que 9. En el esquema 3 eso dice $\Phi_4=\mathbf 1_y$.

**Lema del criterio.**

- (a) Si $S$ tiene un dato del esquema 1, 3, 5 o 7, entonces $S$ tiene continuación.
- (b) Sea $Y^*$ una continuación de $S$ en la forma 1, 3, 5 o 7 de la Proposición N₁. Entonces $S$ tiene un dato de ese esquema.

*Prueba.* (b) Cada condición es un modo en una punta de intervalo. Sea $n_k$ la cantidad de letras de $S$ anteriores a la junta $k$, y $n'_k$ la cantidad que incluye la junta. Del lado de $Y$, las cantidades son las mismas, o una más. Si son las mismas, $\Phi_k=F(n_k)$, o $\Psi_k=F(n'_k)$: el modo I pide $\ge 0$. Si $Y$ tiene una más, $\Phi_k=-E(n_k)$, o $\Psi_k=-E(n'_k)$: el modo II pide $\le 0$. La lista por esquema:

- Esquema 1, con $n_1=h_1-1$ y $n_2=h_2-1$: $\Phi_1=F(h_1-1)$, $\Psi_1=F(h_1+1)$, $\Phi_2=F(h_2-1)$, $\Psi_2=-E(h_2)$.
- Esquema 3: $\Phi_1=F(h_1-1)$, $\Psi_1=-E(h_1)$, $\Phi_2=-E(p-1)$, $\Psi_2=F(p)$, $\Phi_3=F(h_2-1)$, $\Psi_3=F(h_2+1)$. El corte $c_2$ es $\sigma_p$.
- Esquema 5: $\Phi_1=F(u)$, $\Psi_1=-E(u+2)$, $\Phi_2=-E(p-1)$, $\Psi_2=F(p)$, $\Phi_3=F(h_2-1)$, $\Psi_3=-E(h_2)$.
- Esquema 7: $\Phi_1=F(h_1-1)$, $\Psi_1=-E(h_1)$, $\Phi_2=-E(j-1)$, $\Psi_2=F(j+1)$, $\Phi_3=F(h_2-1)$, $\Psi_3=-E(h_2)$. La letra $x$ es $\eta_{j+1}$.

Los tamaños coinciden: cada segmento de $Y$ ocupa tantos lugares como el de $S$. Las formas dan todos esos modos.

(a) Armamos $Y$ con los bloques en el orden de la tabla. Dentro de un segmento, las letras van de la más pesada a la más liviana si el segmento está entre dos condiciones $\ge 0$. Van de la más liviana a la más pesada si está entre dos condiciones $\le 0$. El primer segmento usa $\mathrm{I}(0)$. El último usa $\mathrm{II}(N)$, o $\mathrm{I}(N)$ en el esquema 3. Las cuentas de los lemas del puente usan solo los modos de las dos puntas. Dan el modo en todo el intervalo. Las fronteras alcanzan: un intervalo de modo I usa prefijos $Y_m$ que terminan dentro del segmento o en su borde; un intervalo de modo II usa prefijos $Y_{m+1}$ del mismo tipo. El único lugar sin servir es el lugar $j$, que no está en $\partial S$. En el esquema 5 ponemos $P$ y después $x$. $\blacksquare$

**Corolario del criterio.** Sea $S$ un caso mínimo con exactamente una pareja. Entonces $S$ o $S^R$ tiene un dato del esquema 1, 3, 5 o 7.

*Prueba.* $S$ tiene una continuación. La forma 0 no vale: una reducción de $S$ tendría continuación. Entonces hay $Y^*$ en una forma de 1 a 7. Si es 1, 3, 5 o 7, vale (b). Si es 2, 4 o 6, $(Y^*)^R$ está en la forma 1, 3 o 5 para $S^R$, y vale (b) para $S^R$. $\blacksquare$

## 5. Estructuras

*Estructura.* Una *estructura* del esquema $e$ es una lista de cortes de $S$ y de segmentos $B_1,\dots,B_K$, por rangos: cada corte es un rango, o dos para $Q$, y cada segmento es un multiconjunto de rangos de 0 a 8. Pedimos cada rango especial exactamente una vez. Pedimos que $Q$ no sea $\{1,3\}$ ni $\{5,7\}$. La *estructura de $S$* en una partición es la lista de sus cortes y segmentos, por rangos.

*Datos de una estructura.* Un *dato* de una estructura es: un orden $(P,P')$; los rangos de las letras sueltas de los cortes de $Y$; y multiconjuntos $T_1,\dots,T_K$ de rangos sueltos (0, 2, 4, 6, 8 o 9). Pedimos $|T_k|=|B_k|$, un solo rango 9 en el lado de $Y$, cada rango de más tantas veces en el lado de $Y$ como en la estructura, y las condiciones del esquema. $\mathcal C_e$ es el conjunto de las estructuras con algún dato.

*Orden.* Una estructura es *menor o igual* que otra si tienen los mismos cortes y cada segmento de la primera está contenido en el de la segunda, por rangos.

Tres hechos, por cuentas directas.

- (E1) *$\mathcal C_e$ es cerrado hacia arriba.* Agregar una letra de rango de más a $B_k$ y a $T_k$ no cambia ningún vector.
- (E2) *Una estructura mínima separa los rangos.* Sea $\sigma$ mínima en $\mathcal C_e$, con un dato. Entonces $B_k$ y $T_k$ no comparten rangos, para todo $k$. Si compartieran uno, quitarlo de los dos daría una estructura menor con un dato.
- (E3) *Realizable.* Sea $\Delta_k=\Phi_k-\Psi_{k-1}=L(B_k)-L(T_k)$. Si $B_k$ y $T_k$ no comparten rangos, $\Delta_k$ los define: el salto de $\Delta_k$ en el rango $r$ es la cantidad de letras de rango $r$ de $B_k$, menos la de $T_k$. Ponemos $\Delta_{k,0}=\Delta_{k,10}=0$. El salto en el rango $r$ es $\Delta_{k,r+1}-\Delta_{k,r}$, para $r=0,\dots,9$.

**Lema de bajada.** Sea $S$ un caso mínimo con una pareja. Supongamos que $S$ tiene un dato del esquema $e$. Entonces la estructura de $S$ en esa partición es mínima en $\mathcal C_e$.

*Prueba.* La estructura $\sigma$ de $S$ está en $\mathcal C_e$. Sea $\sigma'\in\mathcal C_e$ estrictamente menor. Las dos tienen cada especial una vez y los mismos cortes. Entonces las especiales están en los mismos segmentos, y algún segmento de $\sigma$ tiene una letra de más $z$ que sobra. La letra $z$ es suelta: la pareja de $S$ es un corte. La estructura de $S-z$, con los mismos cortes, es mayor o igual que $\sigma'$. Por (E1) está en $\mathcal C_e$: $S-z$ tiene un dato. Por el Lema del criterio, $S-z$ tiene continuación. $S$ no sería un caso mínimo. $\blacksquare$

## 6. Topes

En los esquemas 1 y 3, las condiciones no acotan todos los vectores. Dos lemas dan la cota que falta.

**Lema de tope 1.** Sea $\sigma$ mínima en $\mathcal C_1$. Entonces $B_1$ tiene a lo sumo dos letras de cada rango de más.

*Prueba.* Sea un dato de $\sigma$. Por (E2), los segmentos separan los rangos. Sea $\rho$ un rango de más con tres o más letras en $B_1$. Entonces $T_1$ no tiene letras de rango $\rho$, y $|T_1|=|B_1|\ge 3$.

*Si $T_2$ tiene una letra $w$ de rango $\rho$.* Sea $z$ una letra de rango $\rho$ de $B_1$. Sea $x'$ una letra de rango mínimo de $T_1$, de rango $s\ne\rho$. Quitamos $z$ de $B_1$ y $w$ de $T_2$, y pasamos $x'$ de $T_1$ a $T_2$. Los tamaños valen. Los vectores nuevos son $\Phi_1'=\Phi_1-\mathbf 1_\rho+\mathbf 1_{x'}$, $\Psi_1'=\Psi_1-\mathbf 1_\rho+\mathbf 1_{x'}$, $\Phi_2'=\Phi_2$ y $\Psi_2'=\Psi_2$. Si $s<\rho$, los dos primeros no bajan. Si $s>\rho$, bajan en uno solo con $\rho<t\le s$. Para ese $t$, ninguna letra de $T_1$ tiene rango menor que $t$: $\Phi_{1,t}=L_t(B_1)\ge 3$. Y $\Psi_{1,t}=\Phi_{1,t}+L_t(Q)-L_t(P)\ge 3-2$. Entonces $\Phi_1'\ge 0$ y $\Psi_1'\ge 0$. La estructura sin $z$ tiene un dato. Contradice que $\sigma$ es mínima.

*Si $T_2$ no tiene letras de rango $\rho$.* Vale $\Phi_2=\Phi_1+L(Q)-L(P)+L(B_2)-L(T_2)$. El salto de $\Phi_2$ en el rango $\rho$ es al menos la cantidad de letras de rango $\rho$ de $B_1$: los otros términos no bajan en $\rho$. Es al menos 3. Pero $0\le\Phi_2\le L(P')-\mathbf 1_c\le 2$: el salto es a lo sumo 2. Contradicción. $\blacksquare$

**Lema de tope 3.** Sea $\sigma$ mínima en $\mathcal C_3$. Entonces $B_3$ tiene a lo sumo dos letras de cada rango de más.

*Prueba.* Igual. Sea $\rho$ con tres o más letras en $B_3$. $T_3$ no tiene letras de rango $\rho$. Sea $x'$ una letra de rango mínimo de $T_3$.

*Si $T_4$ tiene una letra $w$ de rango $\rho$.* Quitamos $z$ de $B_3$ y $w$ de $T_4$, y pasamos $x'$ de $T_3$ a $T_4$. Cambian solo $\Phi_3$ y $\Psi_3$, en $-\mathbf 1_\rho+\mathbf 1_{x'}$. Con $\rho<t\le s$: $\Phi_{3,t}=\Psi_{2,t}+L_t(B_3)\ge 3$, porque $\Psi_2\ge 0$. Y $\Psi_{3,t}\ge 3-2$. Las condiciones valen.

*Si la letra final $y$ tiene rango $\rho$.* Quitamos $z$ de $B_3$, sacamos $y$, y ponemos $x'$ como letra final. Cambian $\Phi_3$ y $\Psi_3$ como antes. La identidad final da $\Phi_4'=\mathbf 1_{x'}$.

*Si ni $T_4$ ni $y$ tienen rango $\rho$.* La identidad final dice $\Phi_4=\mathbf 1_y$: su salto en $\rho$ es 0. Y $\Phi_4=\Psi_2+L(B_3)-L(T_3)+L(Q)-L(P')+L(B_4)-L(T_4)$. El salto de $\Psi_2$ en $\rho$ es al menos $-1$, porque $0\le\Psi_2\le\mathbf 1_{c_2}$. Los otros términos no bajan en $\rho$. Entonces $B_3$ tiene a lo sumo una letra de rango $\rho$. Contradicción. $\blacksquare$

*Finitud.* Con (E2), (E3) y los topes, las estructuras mínimas salen de una lista finita de vectores.

- Esquema 1: $\Phi_1\ge 0$ con saltos de a lo sumo 2 en los rangos de más, y $0\le\Phi_2\le L(P')-\mathbf 1_c$.
- Esquema 3: $0\le\Phi_1\le L(P)-\mathbf 1_{c_1}$, $-\mathbf 1_{c_2}\le\Phi_2\le 0$, y $\Phi_3-\Psi_2$ con saltos de a lo sumo 2 en los rangos de más.
- Esquema 5: $0\le\Phi_1\le L(P)+\mathbf 1_x-L(Q)$, $-\mathbf 1_{c_2}\le\Phi_2\le 0$ y $0\le\Phi_3\le L(P')-\mathbf 1_{c_3}$.
- Esquema 7: $0\le\Phi_1\le L(P)-\mathbf 1_{c_1}$, $\mathbf 1_x-L(Q)\le\Phi_2\le 0$ y $0\le\Phi_3\le L(P')-\mathbf 1_{c_3}$.

Un vector $\Phi_k$ sin cota superior queda acotado por el tope: sus saltos positivos son letras de $B_k$.

*De los vectores a un dato.* Sean cortes de $S$, un orden de las parejas, letras sueltas de los cortes de $Y$ y vectores $\Phi_1,\dots,\Phi_K$ que cumplen las condiciones del esquema, con $\Psi_K=0$. Sea $\Delta_k=\Phi_k-\Psi_{k-1}$. Supongamos que cada $\Delta_k$ tiene saltos 0 o 1 en los rangos especiales, y 0 o $-1$ en el rango 9. Por (E3), cada $\Delta_k$ define $B_k$ y $T_k$ sin rangos comunes, con $|B_k|=|T_k|$ y con $T_k$ sin especiales. Sumamos las fórmulas: la suma de los $\Delta_k$, más la suma de $L(\text{corte de }S)-L(\text{corte de }Y)$ en las juntas, vale $\Psi_K=0$. Miramos el salto de esa suma en cada rango $r\le 8$. En un rango de más, los $B_k$ y los cortes de $S$ tienen tantas letras como los $T_k$ y los cortes de $Y$. En un rango especial, los cortes de $Y$ tienen una letra, la de su pareja: los $B_k$ y los cortes de $S$ tienen esa especial una sola vez. En cada esquema, los cortes de $Y$ tienen una letra más que los cortes de $S$. Entonces el lado de $Y$ tiene una letra más que el lado de $S$, y los rangos menores que 9 coinciden: el lado de $Y$ tiene una sola letra de rango 9. La lista de cortes y segmentos es una estructura, y tiene un dato. El revisor señaló que faltaba esta cuenta.

## 7. El teorema

**Teorema U₁ (asistido por cómputo).** Todo caso mínimo con exactamente una pareja tiene a lo sumo cuatro letras de más. Las palabras de rangos con exactamente una pareja que son casos mínimos son 544: 64, 256, 208 y 16, con una, dos, tres y cuatro letras de más. Las 544 están en el régimen: 272 con $a$ anterior a $b$ y 272 con $b$ anterior a $a$.

*Prueba.* Sea $S$ un caso mínimo con una pareja. Por el Corolario del criterio, $S$ o $S^R$ tiene un dato de un esquema $e\in\{1,3,5,7\}$. Por el Corolario R, $S^R$ también es un caso mínimo. Por el Lema de bajada, la estructura de esa palabra es mínima en $\mathcal C_e$.

El programa [`estructuras_minimas.cpp`](estructuras_minimas.cpp) calcula las estructuras mínimas de $\mathcal C_e$. Recorre los cortes, el orden de las parejas y las letras sueltas de los cortes de $Y$. Recorre los vectores de §6 rango por rango, con los saltos que pide (E3): 0 o 1 en un rango especial, y 0 o $-1$ en el rango 9. Guarda las estructuras de los datos que separan los rangos. Se queda con las mínimas. Por (E2) y los lemas de tope, toda estructura mínima de $\mathcal C_e$ está en esa lista. La lista está contenida en $\mathcal C_e$, por la cuenta «De los vectores a un dato» de §6. Entonces las mínimas de la lista son las estructuras mínimas de $\mathcal C_e$.

El programa [`casos_por_estructura.cpp`](casos_por_estructura.cpp) arma las palabras de cada estructura mínima: los cortes en su lugar y cada segmento en todos sus órdenes. Decide cada palabra con una búsqueda directa: arma $Y$ bloque por bloque y comprueba (i) y (ii) en los nueve umbrales de borde. Decide «caso mínimo» con la misma búsqueda sobre cada reducción.

| Esquema | Estructuras mínimas | Letras de más, máximo | Palabras | Casos mínimos |
|---|---|---|---|---|
| 1 | 17 043 | 7 | 86 104 | 334 |
| 3 | 112 364 | 7 | 356 185 | 14 |
| 5 | 62 773 | 6 | 167 929 | 0 |
| 7 | 54 824 | 6 | 150 030 | 0 |

La columna «Palabras» cuenta las palabras distintas de cada esquema. Su suma es 760 248. Una palabra puede salir en dos esquemas: sin repetir son 723 444.

Todo caso mínimo con una pareja es una de esas 348 palabras, o la inversa de una. Las 348 son distintas. Con sus inversas son 544 palabras distintas. Por el Corolario R, las 544 son casos mínimos. Ninguna tiene más de cuatro letras de más. El programa [`une_casos_una_pareja.py`](une_casos_una_pareja.py) arma la lista y mira el régimen en cada palabra: las 544 están en el régimen, 272 con $a$ anterior a $b$. $\blacksquare$

*Por esquema.* Las 334 palabras del esquema 1 tienen 46, 178, 102 y 8 con una, dos, tres y cuatro letras de más. Las 14 del esquema 3 tienen tres letras de más. Su pareja tiene dos letras de la clase 0. Los esquemas 5 y 7 no dan casos mínimos.

*Alineada.* La pareja de $S$ está *alineada* con una pareja de $Y$ si comparten un lugar: $j\in\{h_1-1,h_1,h_2-1,h_2\}$.

**Corolario A.** Sea $S$ un caso mínimo con exactamente una pareja y sea $Y$ una continuación de $S$. Entonces la forma de la Proposición N₁ es 1, 2, 3 o 4. La pareja de $S$ está alineada con una pareja de $Y$. Los modos de los dos lados de la pareja de $S$ son iguales.

*Prueba.* La forma 0 no vale. Supongamos la forma 5, 6 o 7. Entonces $S$ o $S^R$ tiene un dato del esquema 5 o 7. Por el Lema de bajada, su estructura es mínima en $\mathcal C_5$ o en $\mathcal C_7$. Esa palabra está en la tabla de su esquema, y es un caso mínimo. La tabla no tiene ninguno. En las formas 1 a 4, $j$ es $h_1$, $h_2-1$, $h_2$ o $h_1-1$. Valen $\mathrm{I}(j-1)$ e $\mathrm{I}(j+1)$ en las formas 1 y 3, y $\mathrm{II}(j-1)$ e $\mathrm{II}(j+1)$ en las formas 2 y 4. $\blacksquare$

El Corolario A explica el dato de exploración de la undécima nota, §9. Sale del hallazgo 4 del revisor.

*Qué dice.* El teorema vale para toda palabra de rangos con una pareja, dentro y fuera del régimen. En el régimen con $a$ anterior a $b$ da los mismos 272 casos mínimos con una pareja que la tabla de la décima nota. Allí eran un dato hasta siete letras de más. Aquí son la lista completa.

**Corolario U₀₁.** Todo caso mínimo con a lo sumo una pareja tiene a lo sumo cuatro letras de más. Son 616 palabras de rangos: las 72 del Teorema U₀ y las 544 del Teorema U₁.

## 8. Controles

- *El Teorema U₀ otra vez.* El programa tiene el esquema «N»: el origen sin parejas, con las condiciones del Corolario N. Da 14 138 estructuras mínimas y 38 584 palabras, con 72 casos mínimos: 20, 8, 28 y 16. Son las cifras de la undécima nota, que salieron de otro programa.
- *El criterio.* Todas las palabras de la tabla de §7 tienen continuación, por la búsqueda directa. Es lo que dice el Lema del criterio, parte (a).
- *Los topes.* Con tope 3 en lugar de 2, el programa da las mismas estructuras mínimas en el esquema 1. En el esquema 3 lo comprobamos en una parte de las instancias: una de cada cuarenta. Allí da el mismo archivo. El recorrido completo del esquema 3 con tope 3 pide horas de procesador: no lo hicimos con este programa. El revisor lo hizo con el suyo: da las mismas listas en los dos esquemas.
- *Fuerza bruta.* La orden `bruto K` recorre toda palabra de rangos con una pareja y $K$ letras de más. Decide cada una con la búsqueda directa. Con $K$ de 0 a 4 son 3 884 784 palabras. Da los mismos 544 casos mínimos. No usa esquemas ni estructuras.
- *La definición literal.* [`control_forma_normal.py`](control_forma_normal.py), orden `minimos`, lee las 544 palabras. Les pone pesos. Comprueba con la definición literal que cada una tiene continuación y que ninguna reducción la tiene.
- *La décima nota.* Las 272 palabras con $a$ anterior a $b$ son las 272 de [`paso_por_clases.log`](paso_por_clases.log).

Los registros están en [`una_pareja.log`](una_pareja.log). La lista de las 544 palabras está en [`casos_minimos_una_pareja.txt`](casos_minimos_una_pareja.txt).

*Qué no cubren.* La fuerza bruta llega a cuatro letras de más. Con cinco o más, el teorema depende de la Proposición N₁, de los lemas de §4 a §6 y de los dos programas. La décima nota recorrió el régimen hasta siete letras de más: no hay casos mínimos con cinco, seis o siete.

## 9. Lo que queda

*Dos parejas o más.* La Hipótesis U pide una cota para todo origen. Faltan los orígenes con dos parejas o más. Dos datos, sin prueba.

- La décima nota recorrió el régimen con hasta tres parejas y hasta siete letras de más. No halló casos mínimos con dos parejas o más.
- El revisor de la undécima nota recorrió todas las palabras con hasta cuatro letras de más, sin tope de parejas. No halló casos mínimos con dos parejas o más. Nadie revisó ese dato.

Si ningún caso mínimo tiene dos parejas o más, vale la Hipótesis U con $K=4$. La nota no lo prueba.

*Camino.* El método de esta nota puede extenderse. Con dos parejas en $S$ hay dos lugares sin pedido, y los modos forzados (F1) y (F2) fallan en más casos. La prueba del Lema de la pareja interior no usa que la pareja sea única: nadie revisó esa observación. Una pareja de $S$ puede quedar alineada con una pareja de $Y$, o en un cambio de modo, como en la forma 7. Falta la forma normal con dos parejas, la lista de sus esquemas, sus topes y su cómputo. Con tres parejas o más hay solo dos huecos: alguna pareja no está alineada. Falta ver si eso alcanza.

*Para la Pregunta W.* La décima nota, §7, reduce W a un cómputo finito si vale U. W pide los casos mínimos con una y con dos parejas. Esta nota da los de una pareja.

## 10. Qué no dice

- No prueba la Hipótesis U. No acota los casos mínimos con dos parejas o más.
- No responde la Pregunta W. No descarta el cuadro.
- No dice que todo origen con continuación tenga un dato de un esquema: la forma 0 queda aparte.
- Trata un paso. No dice nada de cadenas de dos pasos.
- No extrapola: los datos sobre dos parejas o más son datos.

## 11. Programas

- [`estructuras_minimas.cpp`](estructuras_minimas.cpp). Estructuras mínimas de un esquema. Se compila con `c++ -O2 -std=c++17`. La orden `./estructuras_minimas E SALIDA` recorre el esquema `E`: `N`, `1`, `3`, `5` o `7`. Un tercer argumento cambia el tope. Dos argumentos más recorren una parte de las instancias. La orden `une` junta las partes. El esquema 3 tarda decenas de minutos de procesador: el registro lo recorre en seis partes.
- [`casos_por_estructura.cpp`](casos_por_estructura.cpp). Búsqueda directa. La orden `lista` lee estructuras y prueba sus palabras. La orden `bruto K` recorre toda palabra con una pareja y $K$ letras de más.
- [`une_casos_una_pareja.py`](une_casos_una_pareja.py). Une los casos mínimos de los esquemas, agrega las inversas y compara con la décima nota.
- [`una_pareja.log`](una_pareja.log). Registros de las corridas.
- [`casos_minimos_una_pareja.txt`](casos_minimos_una_pareja.txt). Las 544 palabras. Los corchetes marcan la pareja. Las letras de más llevan el número de su clase.

## 12. Revisión

Un revisor independiente leyó §1 a §9. Fue Claude Opus 5.6. No leyó los programas ni los registros del autor. Rehízo las pruebas y escribió sus programas desde el texto. Abrió la lista de casos del autor solo al final. Su informe está en [REVISION_UNA_PAREJA.md](REVISION_UNA_PAREJA.md). Sus programas y registros están en [revision_una_pareja](revision_una_pareja/).

- *Veredicto.* Los enunciados de §1 a §7 son correctos. No halló contraejemplos.
- *Hallazgos.* Ninguno grave, ninguno medio y siete menores. Esta versión los corrige: la cuenta «De los vectores a un dato» de §6; la convención de (E3); los puentes de largo cero; la definición de «alineada» y el Corolario A; el alcance de §9; qué cuenta la columna «Palabras»; y el régimen en la prueba del teorema.
- *Qué rehízo.* La fuerza bruta con hasta cuatro letras de más: 544 casos mínimos, la misma lista. La Proposición N₁, sobre toda continuación de los 314 784 orígenes con $N\le 7$, y por muestras con $N=8$. El Lema del criterio, exhaustivo con $N\le 7$ y por muestras con $N=8$ y 9. El Lema de inversión, en 2 000 000 de pares. Las estructuras mínimas de los cuatro esquemas, con otro método: las mismas cifras, por letras de más. Los topes: con tope 3, las mismas listas en los esquemas 1 y 3. Las palabras y los casos mínimos de la tabla de §7.
- *Datos del revisor.* Con cinco letras de más recorrió 37 800 000 palabras con una pareja: ningún caso mínimo. En las 5332 continuaciones de los 544 casos, la pareja de $S$ queda alineada. Con $N=7$, de 26 040 palabras sin forma 0, 19 392 necesitan solo el esquema 1 y 28 solo el esquema 3.
- *Qué no cubrió.* La comparación con las 272 palabras de la décima nota. El Teorema U₀ completo: rehízo solo sus 14 138 estructuras mínimas. La Proposición N₁ y el criterio, en forma exhaustiva, con $N\ge 8$. Los datos de §9. Topes mayores que 4 en el esquema 1 y mayores que 3 en el esquema 3. §10, §11 y esta sección. Los textos agregados después de su informe: entre ellos, la prueba del Corolario A y la cuenta nueva de §6.
