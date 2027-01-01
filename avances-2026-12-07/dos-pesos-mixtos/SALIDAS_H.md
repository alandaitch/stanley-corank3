# H si la exterior mayor no supera en más de uno al segundo rayo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con punto distinguido $p$. Escribimos $Q=N-p$, $W=|Q|$. Las rectas por $p$, quitándoles $p$, se llaman rayos. Sus tamaños son $g_1\ge g_2\ge\cdots\ge g_t$. Las rectas que evitan $p$ son las exteriores, incluidos los pares. Hay $e$ de ellas, de tamaño máximo $H$.

**Teorema.** Si $H\le g_2+1$, vale Stanley para el dual de la expansión de $N$ con un peso propio en $p$ y peso común en $Q$. Ambos pesos son enteros positivos arbitrarios. La prueba es a mano. No hay umbral para $W$ ni restricción sobre el prefijo regular de la primera ronda.

Si $Q$ es colineal basta [ASINTOTICO, §1](../h-salto/ASINTOTICO.md). Si $H\le3$ basta el Corolario 20 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md). En adelante $Q$ tiene rango tres y $H\ge4$. Ponemos
$$
 J=H-2,\quad A=g_1,\quad B=g_2,\quad C=g_3,\qquad
 E_i=\sum_{M\text{ exterior}}(|M|-1-i)^+,\qquad \beta_i=E_i-E_{i+1}.
$$
Cada exterior corta a cada rayo en a lo sumo un punto. Luego $t\ge H\ge4$. Usamos peso uno en $Q$ y al final aplicamos la dilatación de [ASINTOTICO, §2](../h-salto/ASINTOTICO.md).

## 2. El cuarto rayo y el tercer tamaño

Aplicamos [FINAL_RAYOS, §1](FINAL_RAYOS.md) con final $f=4$. Sean $k=W-g_4$ y $h=A-1$. La fila inicial de índice $i$ tiene largo $f_i=W-\max(g_4,i+1)$ para $0\le i\le J$. El prefijo de la primera ronda termina en el mayor $b$ con $E_b\ge f_b$, o en cero si no existe. Como las demandas caen al menos uno por nivel y los largos a lo sumo uno, $E_i\ge f_i$ para $1\le i\le b$. Si $b=0$, la primera ronda termina el algoritmo.

**Reducción.** A menos que el pegado de RY ya pruebe H, tenemos
$$
 1\le b\le J-2,\qquad C\ge b+3. \tag{1}
$$
Esta reducción vale incluso si $H>B+1$.

En efecto, para el pegado de RY probamos el primer rayo como final. Ésta es otra construcción, independiente del tablero de cuarto rayo. Si $A\ge H$, usamos el Corolario 18. Si $A<H$, tomamos una exterior de tamaño $H$ y el Corolario 19 con $\theta=H-1$. Los dos tests alcanzan hasta $i=H-3=J-1$. Si hay a lo sumo un rayo de tamaño al menos $i+2$ entre los rayos distintos del primero, la primera opción del test vale automáticamente.

Si hay dos, entonces $C\ge i+2$. Si además $i\le b$, tenemos $E_i\ge f_i\ge W-A$. Esto basta para la segunda opción del Corolario 18. En el Corolario 19 quitamos la contribución $H-1-i$ de la exterior mayor y agregamos $A-1-i$, que es positivo. Así la demanda con el rayo repuesto es al menos $W-H$, suficiente. Por tanto un índice que impida el pegado debe cumplir $b<i\le J-1$ y $C\ge i+2$. Esto prueba (1).

También vale
$$
 e\ge AB+C(A-B)=B^2+(B+C)(A-B). \tag{2}
$$
Los pares entre los dos rayos mayores dan $AB$ exteriores distintas. Cada punto del tercero determina $A$ exteriores hacia el primero y a lo sumo $B$ de ellas tocan el segundo. Las que no lo tocan son distintas entre los puntos del tercero.

## 3. Presupuesto con la primera ronda separada

Seguimos el algoritmo de [CREDITO_RAYOS](CREDITO_RAYOS.md). Sus huecos son las longitudes
$$
 z_i=\sum_{j\ne4}(g_j-i)^+,\qquad 1\le i\le h.
$$
Sea $Z(j)$ la cantidad máxima de huecos en un intervalo de longitudes de $1$ a $k-1$ con a lo sumo $j$ longitudes no huecas. Sean $n=J-b$ y $V$ el desperdicio de las $n$ salidas de la primera ronda, sin contar el pago duplicado del primer nivel. Definimos
$$
 \Phi_b(y)=\max_{1\le s\le b}\left(sy-\frac{2(s^3-s)}3\right),
 \qquad Y=B-1 .
$$

**Lema.** Basta
$$
 e\ge \kappa_*+P+V+nb+\binom b2+\sum_{j=n}^{J-1} Z(j), \qquad
 \kappa_*=\lceil\sqrt{b\beta_1}\rceil. \tag{3}
$$
Podemos usar $P=\Phi_b(Y)$. Si $\beta_1\ge3B$, podemos usar
$$
 P=\max\big(Y,\Phi_b(Y)-Y\big).
$$
El lema usa la reducción (1), pero aún no necesita $J\le B-1$.

*Demostración.* Rehacemos los cargos de [la revisión del flujo, §§3 a 6](REVISION_CREDITO_FLUJO.md). Su extensión a un final cualquiera se justifica en FINAL_RAYOS. Si se llega a un primer fallo, quedan $p'$ niveles positivos y $m\le p'$ filas. Las siguientes cuentas valen hasta ese instante.

**Saltos estrictos de la primera frontera.** El pago inicial de nivel uno fue $f_1$. Como $E_{b+1}<f_1$, se cumple
$$
 E_1-f_1\le b\beta_1-1 .
$$
Después de la primera ronda, $c$ rondas regulares con $f_0>f_1$ piden al menos $c^2$ al primer nivel, por la suma de impares de la revisión. Contamos aparte el posible salto inicial. En total basta $1+\lfloor\sqrt{b\beta_1-1}\rfloor=\kappa_*$.

**Reservas y salidas.** La primera ronda no contiene huecos en el prefijo regular. Sus $n$ salidas se pagan a costo real $V$. Cada una de las $n$ reservas que dejan puede cobrar a lo sumo $b$ más. En efecto, desde la ronda siguiente hay a lo sumo $b$ niveles y cada salida posterior quita uno. Si una reserva queda en una frontera regular $i$, cobra ahí a lo sumo $i$ y luego ya no hay filas libres mayores. Si llega al fallo sin haber quedado en una frontera regular, puede cobrar a lo sumo $m$ por las filas libres mayores. La reserva posterior número $\ell$, sin contar las iniciales, cobra por el mismo argumento a lo sumo $b-\ell$. Así el costo conjunto adicional por reservas es a lo sumo
$$
 nb+\binom b2-\binom{p'}2 .
$$
Los huecos para las salidas posteriores y las filas finales se acotan por $\sum_{j=n}^{J-1}Z(j)$, pues después de crear $j$ reservas hay a lo sumo $j$ longitudes no huecas saltadas en la salida siguiente. Se continúa numerando con las filas libres finales de menor a mayor como en la revisión.

Al área libre se agrega aún $\binom{m+1}2$. Con el término $-\binom{p'}2$ de las reservas quedan a lo sumo $p'$. La demanda pendiente es estrictamente mayor que $p'$ por el descenso de los restos positivos y el peso doble del primer nivel. Basta por tanto justificar la partida $P$ para obtener la contradicción de (3).

**Huecos en fronteras regulares.** Los $A-B$ huecos inferiores son precisamente $1,\ldots,A-B$. Ninguno queda entre dos filas libres. Quedan a lo sumo $Y=B-1$ huecos que puedan cobrarse en fronteras regulares. La cota convexa de la revisión permite $\Phi_b(Y)$.

**Crédito adicional.** Supongamos $\beta_1\ge3B$. Si el nivel dos sobrevive a la primera ronda le damos crédito $D_2=Y$ en vez de dos. Los demás créditos no cambian. Para la validez usamos [la revisión de vida, §§2, 3 y 5](REVISION_CREDITO_VIDA.md). El número $c$ de pagos del nivel dos menores que $k$ después de la primera ronda, antes de una ronda con ese nivel positivo, satisface
$$
 c+3\binom c2 < \binom{\beta_2}2-2(\beta_2-1)<\beta_1^2/2.
$$
Por tanto $c<2\beta_1/3$, pues en $2\beta_1/3$ el polinomio de la izquierda supera $\beta_1^2/2$ y es creciente desde allí. Así $c\le\beta_1-B-1$. Queda crédito admisible $\beta_1-2-c\ge B-1$.

En la cota convexa retiramos primero los aportes de reservas como en la revisión. Se cobran por separado en la partida anterior. Para los huecos quedan números $G_i\ge0$ de suma a lo sumo $Y$. La recurrencia superior para la pérdida es
$$
 U_b=0,\qquad U_{i-1}=(U_i+G_i-D_i)^+\quad(2\le i\le b).
$$
El costo es a lo sumo $G_1+2U_1+\sum_{i=2}^b U_i$. Si $b=1$, basta $Y$. Si $b\ge2$, el nuevo crédito da siempre $U_1=0$. Si el nivel dos no sobrevivió a la primera ronda, nunca se necesita su crédito y basta también $Y$.

La función es convexa y no decreciente. Concentramos $Y$ en una sola frontera $s$. Para $s=1$ resulta $Y$. Para $s\ge2$ quedan a lo sumo $s-2$ términos positivos, de la forma
$$
 Y-j(2s-j-1),\qquad 1\le j\le l\le s-2.
$$
Acotamos la suma sustituyendo $s$ por $l+2$. Resulta
$$
 lY-\frac{2l(l+1)(l+2)}3\le\Phi_b(Y)-Y
$$
por el término de índice $l+1$. Esto demuestra el lema. $\square$

## 4. Concentración de huecos y costo de las primeras salidas

El ahorro decisivo frente a cobrar todas las salidas una por una es
$$
 V\le\sum_{j=0}^{n-1} Z(j). \tag{4}
$$
No se agrega aquí ningún cargo entre las reservas iniciales.

En efecto, como en [RALO_GENERAL, §1](../h-salto/RALO_GENERAL.md), ordenamos los pedidos de salida de menor a mayor y asignamos a cada uno la menor fila suficiente. La suma de largos elegidos es mínima en cualquier orden por intercambio. Los pedidos son distintos porque las demandas iniciales decrecen estrictamente.

Sea $\rho$ el pedido de índice $j$, contando desde cero, y $w$ el largo que recibe. Tomemos el intervalo máximo $[x,w)$ sin longitudes libres, de extremo derecho $w$. Vale $x\le\rho$. Todas sus longitudes son huecos o reservas anteriores. Los retiros regulares tomaron las filas superiores. Si $x>1$, la longitud $x-1$ sigue libre, por lo que los pedidos que tomaron esas reservas eran de al menos $x$. Para $x=1$ esto también es cierto. Como eran distintos y menores que $\rho$, hay a lo sumo $\rho-x$ reservas allí. Hay también a lo sumo $j$ reservas. Así $w-\rho$ es a lo sumo la cantidad de huecos del intervalo, que no supera $Z(j)$. Esto prueba (4).

Las longitudes $z_i$ leídas de menor a mayor tienen diferencias no decrecientes. El primer tramo consta de $A-B$ huecos consecutivos. Entre los siguientes, a lo sumo $B-C$ separaciones pueden medir dos. Las demás miden al menos tres. En un intervalo con a lo sumo $j$ longitudes no huecas podemos contar los $A-B$ huecos iniciales y luego, entre los restantes, a lo sumo $j$ separaciones y a lo sumo $(j+B-C)/2$ separaciones. Por tanto
$$
 Z(j)\le A-B+1+j-\left\lceil\frac{(j-B+C)^+}2\right\rceil . \tag{5}
$$

## 5. Cierre para $J\le B-1$

Al combinar (3) y (4) basta
$$
 e\ge \kappa_*+P+\binom J2-\binom{J-b}2+\sum_{j=0}^{J-1} Z(j).
$$
A $b$ fijo los dos últimos términos combinados no decrecen con $J$. Los acotamos en $J=B-1$ usando (5). La suma de techos en (5) para $0\le j\le B-2$ es $\lfloor(C-1)^2/4\rfloor$, al menos $\lfloor(b+2)^2/4\rfloor$ por (1). Resulta suficiente
$$
 \kappa_*+P\le S + (e-B^2)-(B-1)(A-B), \tag{6}
$$
donde
$$
 S=2B-1+\binom{B-1-b}2+\left\lfloor\frac{(b+2)^2}4\right\rfloor
 \ \ge\ \frac{B^2}2+\frac B2-Bb+\frac{3b^2}4+\frac{5b}2+\frac34 .
$$
En lo que sigue $B\ge b+3\ge4$. Como $S$ y el incremento de (6) son enteros, podemos trabajar sin redondear $\sqrt{b\beta_1}$ hacia arriba. La cota elemental
$$
 \Phi_b(Y)\le \max_{s\ge0}\left(Bs-\frac{2s^3}3\right)
 = \frac{2B^{3/2}}{3\sqrt2}\le B^{3/2}/2
$$
usa $Y=B-1$.

**Caso $\beta_1<3B$.** El incremento de (6) es no negativo por (2). Como $\sqrt{b\beta_1}\le (B+3b)/2$, basta observar
$$
 S-(B+3b)/2\ge B^2/6+2B/3+5/12\ge 2B^{3/2}/3 .
$$
La primera desigualdad minimiza el cuadrático en $b$. La segunda usa $(\sqrt B-2)^2\ge0$. Esto alcanza para la cota original de $P$.

**Caso $\beta_1\ge3B$.** Por (2),
$$
 \sqrt{b\beta_1}\le \sqrt{be}\le B\sqrt b+\frac{\sqrt b}{2B}(e-B^2)
 \le B\sqrt b+(e-B^2)-(B-1)(A-B).
$$
Para la última desigualdad usamos $(B+C)\sqrt b/(2B)\le\sqrt b\le C+1$. Falta $B\sqrt b+\max(Y,\Phi_b(Y)-Y)\le S$.

Para el primer término, poniendo $x=\sqrt b$ y minimizando el cuadrático en $B$ de la cota de $S$,
$$
 S-Y-B\sqrt b\ge x^2(x-2)^2/4+x(x-1)/2+13/8\ge0 .
$$
Para el segundo, usamos $B\sqrt b\le B^{3/2}/2+b\sqrt B/2$. Al minimizar el cuadrático en $b$ y restar la cota de $\Phi_b(Y)$ resulta
$$
 S+Y-B\sqrt b-\Phi_b(Y)
 \ge B(\sqrt B-4)^2/6+5B/12+5\sqrt B/6-7/3>0 .
$$
La última desigualdad usa $B\ge4$. Se cumple (6) y el criterio prueba el teorema. $\square$

## 6. Qué no se puede suprimir

- Cobrar a todas las reservas iniciales las restantes de su propia ronda pierde $\binom{J-b}2$. La ordenación de los pedidos solo se usa para el costo de esa ronda. Los restos de rondas distintas pueden repetirse.
- La cota $P=\Phi_b(Y)$ sin distinguir $\beta_1$ no cierra la última desigualdad por sí sola. Con $A=B=9$, $C=8$, $b=5$, $J=8$ y $e=81$, se obtiene $S=32$ y $\Phi_5(8)=12$. Si se usa $\lceil\sqrt{be}\rceil=21$, se pediría $33$. Es una limitación de esa comparación numérica. No afirmamos que tales datos sean realizables.
- Para $H>g_2+1$ dejan de valer el reemplazo de $J$ por $B-1$ y la cuenta (6). Las §§2 a 4 siguen disponibles. En particular se puede utilizar $V$ exacto en (3).

[Revisión independiente de las salidas, los créditos y el cierre](REVISION_SALIDAS_H.md).
