# Una recta con exterior divergente de orden menor que el total

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y elección del punto

Quitamos los colazos de un matroide de corrango tres y tomamos
su dual $N$ sin lazos de rango tres. En la simplificación hay
$m$ puntos, con pesos $a_x$ dados por las multiplicidades.
La masa es la suma de los pesos. Las rectas incluyen las de
dos puntos. Sean $w_L$ sus masas y $f_x$ el número de rectas
por $x$. Sea $e$ la cantidad mínima de puntos fuera de una
recta. Sean $n$ la masa total, $r=n-3$ y $h$ el vector de
independencia de $N^*$.

**Teorema RCLA1.** Fijemos $k\ge1$. En toda sucesión con a lo
sumo $k$ caídas estrictas de $h$, $e\to\infty$ y $e=o(m)$,
desde cierto término $h$ es una O-sucesión pura.

Supondremos lo contrario y tomaremos una sucesión de
contraejemplos. Usaremos subsucesiones cuando haga falta.
Por [Diferencias](DIFERENCIAS.md), §§2 y 3, se cumple
$h_{r-k}\ge h_{r-k-1}$, pues las caídas estrictas, si las hay,
forman un segmento final. Aquí $r>k$ desde cierto término.
Pongamos $s=k+2$. Si algún peso alcanza $s$, por
[Transversales acotadas](TRANSVERSALES_ACOTADAS.md), TACT,
§2, todas las rectas que evitan ese punto pesan a lo sumo $s$.
TACT1 da la conclusión, aumentando la cota fija si hace falta.
Entonces todos los pesos son a lo sumo $s-1$. Por
[Exterior sin cota](EXTERIOR_SIN_COTA.md) la cantidad de
puntos de peso uno puede suponerse acotada.
Sea $a\ge2$ el menor peso cuya cantidad tiende a infinito,
quedando $O(1)$ puntos de pesos menores. Llamémoslos menores.

Por la fórmula de TACT, §2, ahora se cumple
$$
                        \sum_L(w_L-s)_+\le n-s .                    \tag{1}
$$
Tomemos una recta $A$ con $m-e$ puntos. Sea $Q$ el conjunto
de los $e$ puntos exteriores, de masa $K\asymp e$. Se tiene
$w_A=n-K>s$ y el presupuesto de (1) para todas las demás
rectas es a lo sumo $K$.

Tomemos $p\in A$ con el menor $f_p$ entre sus puntos.
Trabajamos en el tablero de TACT para $p$. Los puntos de
$A$ distintos de $p$ se llaman centros y forman el último
rayo. Los demás rayos están en $Q$. Llamamos transversales
a las rectas que evitan $p$. Cada centro $x$ está en al menos
$K/(2s)$ transversales. En efecto las rectas por $x$ o $p$
distintas de $A$ cubren dos veces la masa $K$, contando
ambas familias, y sus excesos suman a lo sumo $K$. Luego
$$
          2K\le s(f_x+f_p-2)+K,\qquad f_x-1\ge K/(2s).
$$
Cada punto de $Q$ está en una transversal distinta por cada
centro. Estas cotas seguirán valiendo con los centros que se
retengan y todos los puntos exteriores.

## 2. La parte acotada de las transversales

Sea $b=2a-2$. Fijemos $R_0,C$ como en
[Rectángulo con triángulos](RECTANGULO_CON_TRIANGULOS.md),
RTGE1, con el $s$ anterior. Llamemos grandes a las transversales
de masa $w>C$ y ordinarias a las demás. Cada grande tiene
$w\le K+s-1$ porque contiene a lo sumo un centro. La suma de
sus masas es $O(K)$ por (1), usando $w/(w-s)\le C/(C-s)$.
También sus incidencias son $O(K)$ en total. Para las grandes
usaremos los $R_i$ de RTGE1. Escribamos $J_w(j)=(w-1-j)_+$.

El objetivo completo del tablero de $p$ es $q=\sum_L T_L$,
sumado sobre las transversales, con
$$
 (T_L)_j=J_{w_L}(j)-\sum_{x\in L}J_{a_x}(j).
$$
Sea $V^0$ la suma solo sobre las ordinarias. Para una transversal
por el centro $x$ se tiene
$$
              T_L=[a_x][w(L\cap Q)]+T_{L\cap Q}
$$
por TACT, (2), con $T$ nulo en un solo punto.
Los primeros sumandos ordinarios por $x$ constituyen su perfil
ordinario. Conservaremos todos los centros que estén en alguna
transversal grande, a lo sumo $O(K)$ centros. Así cada centro
que se suprima tendrá perfil completo
$$
              P_x=[a_x]\sum_i [u_i],\qquad \sum_i u_i=K,\qquad
              a_x+u_i\le C .
$$

Para $0\le j\le C-1$ hagamos que $V^0_j/K$ tenga límite finito
o infinito. Los límites infinitos ocupan un prefijo $0\le j<f$
porque los rectángulos tienen soporte inicial y finitos tipos.
Se tiene $2a-1\le f\le C-1$. En efecto hay $m-o(m)$ centros
de peso al menos $a$ sin transversales grandes y cada uno
da al menos $(K-O(1))/C$ rectángulos de ambos lados al menos
$a$, descontando las partes formadas solo por menores.

## 3. Compresión de centros y recorte de edades grandes

Sean $n_a$ los puntos de peso $a$ fuera de $p$, contados por
su cantidad. Elijamos enteros $L\to\infty$ tan despacio que
$$
 L=o(K),\qquad L=o(n_a),\qquad M=LK=o(m),\qquad
 V^0_j/M\to\infty\quad(j<f).
$$
Se puede porque las cantidades que deben dominar a $L$ son
finitas en número y divergen.

Seguimos [Compresión por paridad](COMPRESION_POR_PARIDAD.md),
CPP, con los cambios que detallamos. Retengamos $p$, todos los
puntos de $Q$ y los siguientes centros.

* Todos los de peso menor que $a$ y todos los incidentes con
  transversales grandes.
* Los que aporten en $f$ por su perfil ordinario. Son $O(K)$.
* Para cada $j<f$ elijamos $M$ rectángulos que aporten en esa
  coordenada de $V^0$. Son posibles por la cota de sus lados.
  Retengamos el centro si el rectángulo pertenece a su perfil.
* Hasta $M$ centros de peso $a$ o todos si hay menos.
  Completemos hasta tener al menos $M$ centros en total.

Quedan entre $M$ y $O(M)$ centros y su masa $B_0$ tiene ese
mismo orden. Las transversales grandes siguen intactas. Cada
transversal ordinaria conserva su intersección si aún tiene
dos puntos, sin repeticiones. Denotemos por $V$ la suma de
$T_L$ de las ordinarias actuales. Por el §2 vale
$$
 V=V^0-\sum_{x\ \mathrm{suprimido}}P_x,\qquad
 V_j\ge M\ (j<f),\qquad V_j=V^0_j\ (j\ge f).                         \tag{2}
$$
El número de incidencias en transversales ordinarias de puntos
retenidos de peso $a$, sin contar a $p$, dividido por $M$ tiende
a infinito. En efecto quedan al menos $\min(n_a,M)$ puntos
de ese peso. Cada uno está en al menos $K/(2s)$ transversales
y las grandes solo consumen $O(K)$ incidencias en total.

En la parte inferior del tablero de $p$ hay un rectángulo de
ancho $K$ y alto igual a la masa original de los centros.
En la base pongamos las bandas de los centros suprimidos,
agrupadas por paridad y con el separador de alto $a(2a-1)$ de
CPP, §§3 y 4. Las hipótesis de esos dos apartados se cumplen.
Todos los perfiles usados son completos con suma de anchos $K$,
altura al menos $a$, cantidad acotada de partes menores y grado
menor que $f$. La constante que acota la suma de los lados es
ahora $C$. Si $\beta$ es el histograma de las bandas y del
separador, se sigue que
$$
 \begin{aligned}
 \beta-\sum_{x\ \mathrm{suprimido}}P_x&=O(K),\\
 \beta_j&=0 &&(j\ge f),\\
 d_j(\beta)&=\sum_{x\ \mathrm{suprimido}}d_j(P_x) &&(j<a),
 \end{aligned}                                                       \tag{3}
$$
con $d_j(v)=(j+1)v_0-v_j$. Estas cuentas se conservan si en
la parte superior las primeras $a-1$ filas están sin marcar.

Justo encima pongamos el rectángulo de RTGE1 para la lista de
masas grandes. Llamemos $H$ a su altura, $H=O(K)=o(M)$.
Sea $\gamma$ el histograma de sus celdas distinguidas. Tiene
$\gamma_j=0$ para $j\le b$ y
$$
                \gamma_j=\sum_i\big(J_{w_i}(j)-J_{R_i}(j)\big)
                         \quad(j>b).                                \tag{4}
$$
Encima de ese rectángulo queda el tablero de los rayos de la
restricción con el rayo final de centros ajustado a masa
$$
                 B_*=B_0-a(2a-1)-H\asymp M.
$$
En él construiremos un fondo cuyos triángulos iniciales
quedan dentro. Así se cumplen las condiciones de separación
que protegen (3) y (4).

La parte por resolver incluye este tablero superior y las
celdas no distinguidas de RTGE1. Se mide en todo el tablero
por encima del separador, descontando las distinguidas como
en RTGE2. Su objetivo es
$$
                              z=q-\beta-\gamma .
$$
Es entero y suma el área pendiente, pues cada $T_L$ tiene como
área la suma de los productos de los pesos de los pares en $L$.
Los pares de trabajo de rayos distintos se cuentan exactamente
una vez. Por (2) a (4),
$$
 \begin{aligned}
      z-V&=O(K),\qquad z_j=0 &&(j>C-2),\\
      d_j(z)&=d_j(V)+\sum_i d_j(T_{L_i}) &&(j<a),                    \tag{5}
 \end{aligned}
$$
donde $L_i$ son las grandes. La primera estimación vale en
todos los índices. En los bajos cada grande aporta $O_s(w_i)$
y $\sum_i w_i=O(K)$. En los altos (4) sustituye $J_{w_i}$ por
$J_{R_i}$ y los términos por incidencias siguen siendo $O(K)$
en total. Verificaremos la no negatividad al tratar las escalas.

## 4. Frecuencias iniciales

Pasemos a subsucesiones de modo que $d$ sea el primer índice con
$V_d=O(M)$ y $V_j/M\to\infty$ para $j<d$. Es posible por los
tipos finitos de las ordinarias. Se tiene $2a-1\le d\le C-1$ por
la divergencia de las incidencias de peso $a$ y porque solo
$O(M)$ ordinarias tocan puntos menores. Pongamos $D=d-1$.
En particular $D\ge b$.

Vamos a aplicar [Tablero de frecuencias](TABLERO_DE_FRECUENCIAS.md),
TDFR1, con la extensión RTGE2, parámetro $G=M$ y edad máxima
permitida $C-2$. Usamos
[Frecuencias por intervalos](FRECUENCIAS_POR_INTERVALOS.md), FPI.
Comprobaremos que
$$
               D_j(V)=(j+1)V_{j-1}-jV_j,\qquad
               D_j(V)/M\to\infty\quad(a\le j\le d).
$$
Para $j=d$ es inmediato. De lo contrario supongamos, para
algún $a\le j<d$, que $D_j(V)=O(M)$ en una subsucesión.

Llamemos ligeros a los puntos de trabajo de peso a lo sumo $j$
y pesados a los restantes. Tomando primero un ligero en (2) de
TACT vemos que toda ordinaria mixta aporta positivamente a
$D_j(V)$, al igual que toda ordinaria con un ligero que aporte
a $V_j$. La razón es que el primer rectángulo tiene lado menor
a lo sumo $j$ y grado al menos $j$. Las demás contribuciones
a $D_j$ son no negativas. Por tanto las dos colecciones son
de tamaño $O(M)$. Hay más que orden lineal en $M$ de parejas
ligeras en rayos distintos por las incidencias del peso $a$,
y también de parejas pesadas en rayos distintos por $V_j$.

Para obtener la contradicción basta contar las parejas mixtas
entre un centro y un exterior. En las ordinarias hay $O(M)$
por la cota de su masa. En las grandes hay $O(K)$ porque
cada una contiene a lo sumo un centro y sus masas suman $O(K)$.
La clase mayoritaria entre centros tiene al menos $M/2$ centros.
Por tanto hay $O(1)$ puntos de la otra clase en $Q$. Esta última
clase tendría $O(M)$ parejas en rayos distintos, pues dos
centros están siempre en el mismo rayo. Es la contradicción
buscada. No se usó que las grandes cubrieran pocas parejas
dentro de $Q$.

Como en FPI2, eliminemos las ordinarias que tocan pesos menores
que $a$ y las que aportan a $V_d$, con error $O(M)$. Elijamos
un orden para cada ordinaria y tomemos subsucesiones en que el
recuento de cada tipo de rectángulo dividido por $M$ tenga
límite finito o infinito. Los tipos de límite infinito cubren
con sus intervalos de positividad de $D_j$ todos los enteros de
$a$ a $d$. FPI1 asegura que la suma de una copia de cada uno
es interior en $E_{a,D}$ al cono $C_{a,D}$ de FPI. Como
coeficiente de esta suma podemos tomar el menor de los recuentos
de esos tipos. Se satisface (1) de TDFR1 para $V$ y por (5)
también para $z$. Todos sus índices hasta $D$ son positivos
desde cierto término.

## 5. Frecuencias posteriores

Para una transversal actual usemos la masa modificada
$$
              v_L=\begin{cases}w_L&\text{si es ordinaria},\\
                          R_i&\text{si es la grande }L_i.\end{cases}
$$
Para $d\le j\le C-2$ pongamos $t_j=\#\{L:v_L\ge j+2\}$.
Es una sucesión no creciente en el índice, con $t_d=O(M)$,
por la definición de $d$ y el número de grandes. Por (2) a (4)
$$
 z_j=\sum_L\left(J_{v_L}(j)-\sum_{x\in L}J_{a_x}(j)\right)+\eta_j,
 \qquad \eta_j=O(K),\qquad \eta_j=0\quad(j\ge f).                  \tag{6}
$$
Si $j<f$, por (2) al menos una constante positiva por $M$
ordinarias aportan en ese índice. Así $\eta_j=o(t_j)$ en ese
caso. Los términos dentro del paréntesis pueden ser negativos
para una grande, por lo que justificamos el uso de (6).

Formemos grupos consecutivos de $t_j$ divergentes del mismo
orden y al final una cola de $t_j$ acotados, pasando a
subsucesiones. Para cada grupo $[I,B]$ se tiene $t=t_I\to\infty$,
$t_B/t$ con límite positivo y $t_{B+1}=o(t)$, poniendo $t_{C-1}=0$.
Esto se obtiene tomando límites de los cocientes por la primera
cuenta restante hasta el último límite positivo. Las escalas
de grupos sucesivos son de orden estrictamente menor.

Sean $X$ los puntos de trabajo de peso al menos $I+1$.
Toda transversal por uno de ellos se cuenta en $t$ porque
$R_i>s$ y los pesos son menores que $s$. Hay $O(1)$ puntos
de $X$ en $Q$. Cada uno está en tantas transversales distintas
como centros al menos, y el total de las incidencias exteriores
en las transversales contadas por $t$ es $O(t+K)=O(M)$ por
la suma de masas grandes. Los centros de $X$ son $O(t/K)$,
pues cada uno tiene al menos $K/(2s)$ incidencias y sus
transversales son disjuntas como conjuntos de rectas.

En consecuencia las parejas de $X$ en rayos distintos son
$O(1+t/K)=o(t)$. Despreciemos las transversales que contengan
dos o más puntos de $X$. Su efecto sobre (6) dividido por $t$
tiende a cero. En efecto hay $o(t)$ de ellas y el número de
puntos de $X$ en cada una está acotado, aunque su masa original
pueda ser grande. Los pesos que no están en $X$ no aportan a
la resta en el grupo. Despreciemos además las transversales
con $v_L>B+2$, a lo sumo $t_{B+1}$, y las ordinarias que
contienen un solo punto de $X$ y masa restante menor que $a$.
Estas últimas se determinan por uno de los $O(1+t/K)$ puntos
de $X$ y un punto menor, por lo que son $o(t)$. Todo término
despreciado está acotado en esos índices por la misma razón.

En las restantes que aportan al grupo se pide $J_{v_L}$ o
$J_{v_L}-J_h$ con $h\ge I+1$ y $v_L-h\ge a$. Esta última
desigualdad en las grandes se cumple por la elección de $R_0$.
Se aplica el telescopaje de FPI2, §2. En el primer caso se resta
$a$ sucesivamente mientras la masa actual alcance $I+2$.
En el segundo se divide $v_L-h$ en sumandos entre $a$ y $2a-1$
y se restan en orden. Las proyecciones son así sumas de
proyecciones de rectángulos con ambos lados al menos $a$, lado
menor a lo sumo $I$ y grado a lo sumo $B$. Aquí usamos
$I\ge2a-1$.

Se pueden tomar límites de las cantidades por tipo divididas
por $t$, por ser finitos los tipos y acotados los cocientes.
Entre las $t_B$ rectas con $v_L\ge B+2$ solo se despreciaron
$o(t)$. En cada una de las demás con esa condición el primer
rectángulo tiene grado $B$ y aporta en todo el grupo.
Se obtiene un límite positivo en cada coordenada de
$z_{I,\ldots,B}/t$, interior a la proyección de $C_{a,B}$ por
FPI1, punto 2.

Si $t_I$ es acotado al empezar la cola, entonces $I\ge f$.
Ya no puede haber ningún punto de trabajo de peso al menos
$I+1$ porque todas sus transversales se contarían en $t_I$ y
su cantidad tiende a infinito. En (6) queda solo la suma de las
rampas $J_{v_L}$, convexa y acotada. En particular $z$ es no
negativo desde cierto término y la condición de frecuencias
posteriores de TDFR1 vale con $y_j=z_j$ para $j>D$.
Si no hay tales índices esta condición es vacía.

## 6. El fondo del tablero superior

En el tablero por encima de RTGE1 queremos edad máxima $D$,
triángulos iniciales interiores y déficits $d_j(z)$ para $j<a$.
Para cada lado fijo $P$ suficientemente grande múltiplo de $a$
queremos también cuadrados regulares de paso $P$ en una
cuadrícula común salvo en $O_P(M)$ celdas.

Observemos que solo $O(1)$ puntos de $Q$ pesan más que
$D+2-a$. En efecto, para cada uno, todas las rectas con los
centros de peso al menos $a$ tienen masa al menos $D+3$.
Hay al menos $M-O(1)$ de estas rectas distintas por punto.
Las grandes suman $O(K)$ incidencias y las ordinarias de
esta masa son a lo sumo $V_{D+1}=O(M)$ con tamaños acotados.
La afirmación se sigue al contar incidencias.
Llamemos cortos a los rayos de masa menor que $a$.
Son $O(1)$ y su masa es acotada porque solo contienen menores.

### Si $D=2a-2$

Solo $O(1)$ rayos de $Q$ contienen puntos distintos del peso
$a$. Por tanto hay $O(1)$ rayos excepcionales en el sentido de
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB, §4, admitiendo
también la excepción del rayo final. Se aplica la construcción
de [Déficit de pesos menores](DEFICIT_DE_PESOS_MENORES.md),
DPM, §3, directamente a las masas con el rayo final ya ajustado.
En efecto ese apartado requiere, después de separar los cortos,
dos o más grupos para las inserciones y una cantidad de rayos
excepcionales de orden menor que la masa exterior. Aquí
$B_*\asymp M$ es la masa mayor, $K-O(1)\to\infty$ es la masa
exterior sin los cortos y el número de excepciones está acotado.
El ajuste de $O(K)$ del último rayo no interviene en otro lugar
de la construcción geométrica. No se está aplicando el enunciado
de DPM1 con un ajuste mayor que el permitido.

Resulta un fondo con el rayo de centros último y todos los
triángulos interiores. Antes de ajustar los déficits, estos
proceden solo de la escalera acotada de los rayos cortos.
Los cuadrados libres cubren todo salvo $O_P(M)$ celdas.

### Si $D\ge2a-1$

Por [Diagramas en L](DIAGRAMAS_EN_L_FINITOS.md), §2, existe
$N'$ tal que cualquier rectángulo de ancho al menos $a$ y
alto al menos $N'$ admite una marcación con triángulos
iniciales interiores y disjuntos y edad a lo sumo $D$.
Aumentemos $N'$ para que $N'\ge a$.

Cuando hay rayos cortos de masas $t_1,\ldots,t_l$ pongámoslos
justo antes del de centros, en ese orden, con un rayo auxiliar
inmediatamente anterior a ellos. Escojamos el auxiliar de modo
que podamos usar una parte final de su ancho de longitud $c$
acotada y divisible en sumandos de $[a,D+2-a]$, dejando o bien
cero o bien un ancho al menos $a$. Si hay un rayo de $Q$ de masa al
menos $2a$, tomémoslo con $c=a$. Si todos miden menos de $2a$,
hay una cantidad divergente de rayos y solo $O(1)$ de ellos
contienen pesos fuera de $[a,D+2-a]$. En cualquiera de los otros
sirve el ancho completo por sus pesos.

En las últimas $c+\sum t_i$ columnas la parte por encima de
la altura $B_*-a$ es la escalera de la lista
$$
                          c,t_1,\ldots,t_l,a .
$$
Dividamos la primera longitud según lo indicado. En cada cruce
de partes de rayos distintos marquemos la esquina superior
derecha. Como en DPM, §3, la alineación da las edades internas
de los rectángulos y los triángulos iniciales están dentro.
Toda anchura es a lo sumo $D+2-a$ y toda altura a lo sumo $a$,
por lo que vale la cota $D$. Solo esta parte de área acotada
puede aportar déficits.

Quedan franjas de anchos al menos $a$ y alturas no crecientes,
terminando en un rectángulo de alto $B_*-a$ bajo la escalera
si hubo cortos. Sin cortos se toman directamente las franjas
originales antes del rayo final. En cada franja, de altura $Y$,
dejemos desde abajo la mayor altura múltiplo de $P$ que no
supere $Y-N'$. Arriba se aplica el resultado de ancho al
menos $a$, con coste total $O_P(K)$. Abajo quedan filas de
altura $P$ y ancho al menos $a$, alineadas a la izquierda.
En cada una usemos cuadrados de lado $P$ desde la izquierda.
Si el resto positivo mide menos de $a$ y hubo algún cuadrado,
incorporemos el último cuadrado al resto. Se aplica el mismo
resultado de rectángulos al resto no vacío, porque $P\ge N'$.
La pérdida total es $O_P(M)$. Se obtiene la cuadrícula común
requerida.

### Ajuste de los déficits

En ambos casos usamos DPM, §§2 y 4. Para $1\le u<a$ pongamos
$(R'_u)_j=(j+1-u)_+$ en $j<a$ y extendamos por cero para
$u\ge a$. Por (5) el déficit pedido es la suma, sobre todas
las transversales actuales, de
$$
                         \sum_{x\in L} R'_{a_x}-R'_{w_L}.
$$
Cada peso menor presente en los puntos de trabajo aporta
una cantidad divergente de términos positivos, por el §1,
y a lo sumo $O(M)$ por haber solo $O(1)$ puntos menores.
Las transversales con término negativo no nulo son $O(1)$
y su masa es una suma de pesos menores presentes.

El déficit ya impuesto en las escaleras cortas se descuenta
como en DPM, §4. En el caso con auxiliar también se usa la
misma regla, pues las partes de $c$ pesan al menos $a$.
Las restas necesarias son entonces una cantidad acotada de
términos $R'_u$ con $u$ suma de pesos menores presentes.
Las piezas de DPM, §2, las realizan pagando cantidades
acotadas en índices de pesos presentes. El resto positivo se
realiza en $O(M)$ cuadrados de lado $P$, con triángulos
interiores y edad máxima $b$. Hay lugar, pues solo el
rectángulo de base del tablero superior tiene área
$KB_*$, que dividida por $M$ tiende a infinito. Los cuadrados
restantes se marcan regularmente. Esto completa el fondo.

## 7. Conclusión

El tablero por encima del separador mide $O(M)$ en cada eje.
Al juntar el fondo del §6 y el de RTGE1 no salen triángulos
iniciales de una pieza a otra. Los déficits del §6 se mantienen,
pues RTGE1 tiene triángulos iniciales disjuntos y las celdas
excluidas no tienen edad menor que $a$. Las edades del fondo
en las celdas no excluidas son a lo sumo $D$. Tenemos dos
cuadrículas en partes separadas por un corte de longitud $K$.
Se pierden solo $O_P(M)$ celdas no excluidas y el perímetro
total de las regiones excluidas es $O(K)$ por el §2 de RTGE1
y la suma de masas grandes. Las elecciones geométricas del
fondo se hacen una vez fijado $P$. Los parámetros $R_i$, la
altura de las franjas de RTGE1, el vector $z$ y sus escalas
no dependen de $P$.

Se aplica TDFR1 con RTGE2 por los §§4 y 5 y este fondo.
Las sustituciones en los cuadrados mantienen los triángulos
en sus piezas y por tanto no alteran las edades de (4).
Se obtiene $z$ en las celdas no excluidas. Todas las marcas
del tablero por encima del separador tienen dentro sus
triángulos iniciales. Así también se conserva $\beta$ y el
histograma completo es $q$. Por TACT, §2, esto realiza $h$
como O-sucesión pura, la contradicción que prueba RCLA1.

## 8. Control

[Programa](control_recta_con_exterior_divergente.py) y
[registro](recta_con_exterior_divergente.log). Se ensayan
geometrías con transversales grandes, la contabilidad de las
restricciones y los vectores con masa recortada. La prueba
asintótica es a mano y no se explicita un umbral.
