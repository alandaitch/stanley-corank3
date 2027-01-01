# Revisión del crédito y del desperdicio regular del tablero de rayos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** El argumento usa la última frontera que puede pagar su fila completa. Así los huecos de una ronda regular quedan entre filas retiradas en esa misma ronda. Las reservas se pueden cobrar aparte. La cota convexa del desperdicio regular usa solo los $h$ huecos originales. La prueba es a mano.

## 1. Criterio revisado

Uso el tablero, las demandas y los índices de [RY, §§6 a 8](../../avances-2026-11-29/rayos/RESULTADO.md). El rayo final es uno de los mayores. Hay $r$ filas de largo $k$ y una de cada largo en $[1,k-1]$ salvo el conjunto $Z$ de $h$ huecos. El número de exteriores es $e$. Las demandas son $E_1,\ldots,E_J$ y el nivel uno pesa doble. El caso $J=0$ no pide pagos.

Sea $Z(j)$ la cantidad máxima de huecos en un intervalo entero contenido en $[1,k-1]$ con a lo sumo $j$ longitudes fuera de $Z$. Admitimos el intervalo vacío. Definimos
$$
 \kappa=\min\left(\lfloor k/2\rfloor,\lfloor\sqrt{E_1}\rfloor\right),\qquad
 \Phi_b(h)=\max_{1\le t\le b}\left(th-\frac{2(t^3-t)}3\right).
$$

Sea $q_1$ la cantidad de niveles regulares de la primera ronda descrita en la §2. Si $q_1=0$ el algoritmo termina en ella. Si $q_1>0$, basta
$$
 e\ \ge\ \kappa+\Phi_{q_1}(h)+\binom J2+J+\sum_{j=0}^{J-1}Z(j). \tag{F}
$$
También se puede reemplazar el sumando $J$ fuera del binomio por $q_1-1$, como se ve en la §5. Usar $\Phi_J(h)$ en vez de $\Phi_{q_1}(h)$ también basta porque $q_1\le J$. El criterio produce las cadenas de RY, Lema 4, para su torre no creciente. No implica que (F) se cumpla en toda geometría.

## 2. Elección del prefijo y créditos disponibles

Se empieza cada ronda con $p$ niveles activos, restos $\nu_i$ y filas libres $f_0\ge f_1\ge\cdots$. Se termina si la demanda es nula. El fallo hipotético es la falta de $f_p$. En las rondas con filas suficientes ponemos
$$
 q=\max\big(\{0\}\cup\{i:1\le i\le p,\ \nu_i\ge f_i\}\big).
$$
Si $q>0$, las ofertas del prefijo regular se calculan mediante
$$
 u_q=f_q,\qquad
 u_{i-1}=\min(f_{i-1},u_i+1+d_i)\quad (q\ge i\ge2).
$$
Aquí $d_i$ es el crédito restante entre los niveles $i-1$ e $i$. Para la primera ronda tomamos créditos cero. Después asignamos una sola vez $D_i=2i-2$ a cada frontera que sigue activa. Cada ronda posterior descuenta $(u_{i-1}-u_i-1)^+$ de la frontera $i$ si $i\le q$.

El prefijo paga $u_i$ y retira $f_0,\ldots,f_q$. Si $q=0$ no hay retiro regular. El sufijo paga sus restos positivos con las menores filas suficientes, dos para el primer nivel si sale. Estas filas son las reservas. Se sigue con el prefijo hasta $q$, quitando los ceros finales como en la [revisión del crédito entre niveles](REVISION_CREDITO_VIDA.md). Esto solo puede disminuir el número de activos.

**Primera ronda.** Hay filas por RY, Lema 5(a). Si hay huecos, el mayor es $z_1=k-(t_0-1)$, donde $t_0$ es la cantidad de rayos. Por el Lema 5(d) y $J\le t_0-2$ se tiene $f_J\ge k-J>z_1$. Por tanto no hay longitudes faltantes entre las primeras $J+1$ filas. Todas las ofertas del prefijo son $f_i$. El primer salto entre dos regulares es a lo sumo uno.

**Diferencias.** Al comenzar cualquier ronda posterior, si $i\ge2$ y $\nu_i>0$, se tiene
$$
 \nu_{i-1}-\nu_i\ge 1+d_i. \tag{1}
$$
La prueba solo usa rondas anteriores correctas. En particular vale antes de examinar si existe la fila $f_p$ actual.

Sea $v=\beta_i$ en la notación del Lema 5(c). Sea $c$ el número de pagos anteriores del nivel $i$ menores que $k$, sin contar la primera ronda. En una ronda regular con $u_i<k$, la recurrencia da $u_i\ge f_q+q-i$. En efecto, hacia atrás siempre se alcanza al menos $\min(k,f_q+q-i)$ porque las filas menores que $k$ tienen longitudes distintas. Así $f_q<k$ y quedan a lo sumo $q+f_q\le i+u_i$ filas al comienzo de esa ronda.

Si faltaban $b$ de los pagos contados, incluido el actual, sus rondas requieren al menos $(i+1)b$ filas. Por tanto $u_i\ge1+(i+1)(b-1)$. El pago inicial fue $f_i\ge k-i$. El resto positivo y el Lema 5(c) dan
$$
 c+(i+1)\binom c2 < E_i-(k-i)
 \le \binom v2-i(v-1)=\frac{(v-1)(v-2i)}2.
$$
Luego $v>2i$. Escribamos $a=v-2i$. Al poner $c=a+1$, el miembro izquierdo excede al último en $[ia(a-1)+4a+2]/2$. Así $c\le v-2i$. La diferencia inicial entre los restos era $\beta_{i-1}\ge v$. Perdió a lo sumo uno en la primera ronda y, después, $c$ más los créditos usados $D_i-d_i$. Esto prueba (1).

En la primera ronda la desigualdad equivalente con crédito cero es inmediata. Por inducción hacia atrás desde $q$, (1) da $\nu_i\ge u_i$ en el prefijo. El sufijo cumple $\nu_i<f_i$ por la elección de $q$. Sus restos positivos decrecen y preceden a los ceros. El primero queda debajo de $f_q=u_q$ si hay prefijo. Las filas originales del sufijo alcanzan para las salidas, y la asignación a la menor suficiente conserva esa factibilidad por intercambio. Las ofertas regulares decrecen estrictamente salvo empates en $k$. Al pagar, cada diferencia vecina del prefijo sigue siendo no negativa porque el salto de ofertas es a lo sumo $1+d_i$. Así los ceros aparecen al final. Por eso basta excluir el fallo por falta de filas.

## 3. Desperdicio regular y costo de los huecos

En una ronda con $q>0$ escribimos $v_i=f_i-u_i$ para $1\le i\le q$. En particular $v_q=0$. El desperdicio regular es
$$
 (f_0-f_1)+2v_1+\sum_{i=2}^{q}v_i .
$$
Separamos $f_0-f_1=[f_0>f_1]+(f_0-f_1-1)^+$. La suma de indicadores no supera $\kappa$. Desde el primer salto estricto hay a lo sumo $k$ filas porque $f_1<k$. Además, en cada ronda con ese salto se cumple $u_1<k$. Si quedan $b$ rondas de ese tipo, incluida la actual, se tiene $u_1+1\ge2b$ por el conteo de filas de la §2. La suma de los primeros $b$ impares es $b^2$.

Sumamos sobre las rondas posteriores a la primera con $q\ge i$ y definimos
$$
 G_i=\sum(f_{i-1}-f_i-1)^+,\qquad V_i=\sum v_i.
$$
Cada unidad de $G_i$ es una longitud estrictamente intermedia entre dos filas libres consecutivas. Solo puede ser un hueco o una reserva anterior. Como se retiran ambas filas, no se vuelve a contar esa longitud en otro salto regular. Esto incluye $i=q$ aun cuando $q<p$.

Sea $b=q_1$. Se tiene $V_b=0$. Para $2\le i\le b$,
$$
 V_{i-1}\le (V_i+G_i-D_i)^+. \tag{2}
$$
En efecto, en cada ronda con $q\ge i$, el desperdicio $v_{i-1}$ más el débito de esa frontera es $(f_{i-1}-u_i-1)^+\le v_i+(f_{i-1}-f_i-1)^+$. Si $V_{i-1}>0$, en alguna ronda se agotó el crédito, así que la suma de débitos es $D_i$. Las rondas con $q=i-1$ solo aportan $v_{i-1}=0$. Si $V_{i-1}=0$, la cota es automática.

Tomamos la envolvente $U_b=0$, $U_{i-1}=(U_i+G_i-D_i)^+$. El costo regular, aparte de $\kappa$, queda acotado por
$$
 F(G)=G_1+2U_1+\sum_{i=2}^b U_i.
$$
Para $b=1$ se entiende $U_1=0$. Agregar una unidad en la frontera $i$ incrementa $F$ en a lo sumo $i$. Para $i=1$ es directo. Para $i\ge2$ cada $U_{i-1},\ldots,U_1$ sube a lo sumo uno y $U_1$ se cuenta dos veces. Así podemos retirar todas las reservas de $G$ y cargarles individualmente ese incremento máximo. La §4 contabiliza estas cargas junto con las demás de cada reserva.

**Solo huecos.** Queda un vector no negativo de suma a lo sumo $h$. La función $F$ es convexa y no decreciente en cada entrada, por la recurrencia. Basta evaluar los vectores que ponen los $h$ huecos en una sola frontera $t$. Para $t=1$ resulta $h$. Para $t\ge2$, los únicos términos posibles son
$$
 U_s=(h-t(t-1)+s(s-1))^+\quad(1\le s<t).
$$
Si todos son positivos, la suma con $U_1$ duplicado da $th-2(t^3-t)/3$. Si solo los últimos $m<t-1$ son positivos, se obtiene una cota superior poniéndolos desde la frontera $m+1$. En efecto, para $1\le j\le m$ el costo acumulado hasta $U_{t-j}$ es $j(2t-j-1)$. Disminuye al sustituir $t$ por $m+1$, y en el nuevo caso se duplica además el último término positivo. Si $m=0$ basta el costo de la frontera uno. Recíprocamente, reemplazar cada parte positiva $a^+$ por $a$ en la fórmula de $U_s$ no aumenta la suma. Por tanto el máximo de la envolvente es exactamente $\Phi_b(h)$.

La diferencia entre los valores consecutivos de la expresión que se maximiza es $h-2t(t+1)$. Así $\Phi_b(h)=O(h^{3/2})$ uniformemente en $b$. Para $h\ge16$ vale incluso $\Phi_b(h)\le h^2/8$. Si $t\ge4$, usamos $th\le h^2/8+2t^2$ y $2t^2\le2(t^3-t)/3$. Para $t=1,2,3$ se verifica directamente.

## 4. Reservas, salidas y filas libres

Supongamos un primer fallo con $p$ niveles activos, $m\le p$ filas libres y $z\le J-p$ reservas. El nivel uno sigue activo, así que todas las reservas previas fueron simples. Ninguna fila libre mide $k$. De lo contrario quedarían al menos $k-h-z\ge p+1$ filas por RY, Lema 5(a).

Sea $X$ la cantidad de pares de una longitud faltante y una fila libre más larga. Una longitud inferior a una fila libre solo puede estar libre, ser hueco o ser reserva, pues todo retiro regular tomó las filas mayores. Las longitudes libres son distintas. Así el área libre vale $\binom{m+1}2+X$.

**Reservas.** Numeramos las reservas por orden de creación. La número $\ell$ recibe como máximo $J-\ell$ en total por el costo regular de la §3, las salidas posteriores y los pares de $X$.

- Si fue una longitud intermedia en una frontera regular $i$, sean $z'$ las reservas al empezar esa ronda y $p'$ los niveles activos. Antes pudo cobrar a lo sumo $z'-\ell$ por salidas, incluso las posteriores de su propia ronda de creación. Ahora se le cargan a lo sumo $i$ unidades. Después del retiro no queda fila libre mayor que ella, así que no puede recibir otro cargo, ni siquiera de las salidas de esa ronda. El total es a lo sumo $z'-\ell+i\le J-\ell$ porque $i\le q\le p'$.
- Si nunca estuvo en un salto regular, recibe a lo sumo $z-\ell$ por salidas y $m$ por $X$. También suman a lo sumo $J-\ell$.

Estas cuentas incluyen las reservas creadas en la primera ronda. La suma es a lo sumo $\binom J2-\binom p2$.

**Huecos en salidas y en el área libre.** Si la reserva número $\ell$ paga $\rho$ con longitud $w$, cada longitud de $[\rho,w)$ es hueco o reserva anterior. La elección de la menor suficiente excluye filas libres y el orden de los retiros excluye filas regulares. Así hay a lo sumo $Z(\ell-1)$ huecos en ese intervalo. Su parte de reservas ya se contó arriba.

Ordenemos las $m$ filas libres de menor a mayor. Por debajo de la de posición $j$ hay $j-1$ filas libres y a lo sumo $z$ reservas. Esa fila recibe por huecos a lo sumo $Z(z+j-1)$ en $X$. Por tanto la contribución de los huecos a las salidas y a $X$ juntas no supera
$$
 \sum_{j=0}^{z-1}Z(j)+\sum_{j=z}^{z+m-1}Z(j)
 \le\sum_{j=0}^{J-1}Z(j).
$$
Esto acota los cargos efectivos de huecos en esas dos partidas. El costo regular por esos mismos huecos ya tiene su presupuesto separado en la §3.

## 5. Cierre

Sea $D$ el desperdicio acumulado. Por la identidad (I) de RY, la demanda ponderada pendiente en el fallo sería
$$
 \binom{m+1}2+X+D-e
 \le \kappa+\Phi_{q_1}(h)+\binom J2+p+\sum_{j=0}^{J-1}Z(j)-e .
$$
El sumando $p$ viene de restar $\binom p2$ a $\binom{p+1}2$. Como $p\le J$, (F) contradice la demanda positiva. Más aún, $p\le q_1$ y toda demanda positiva pesa al menos dos por (1), pues el primer nivel tiene resto positivo y pesa doble. Por eso basta $q_1-1$ en vez de $J$ en (F).

Cada ronda regular retira al menos dos filas. Una ronda con $q=0$ termina el algoritmo. Las etiquetas satisfacen las dos condiciones de RY, §6, y el Lema 4 da la pared requerida.

## 6. Mejora tras recortar los ceros

Con el recorte de todos los ceros terminales de [la revisión de vida](REVISION_CREDITO_VIDA.md), se puede eliminar el sumando $J$ fuera del binomio. En efecto, la desigualdad (1) solo usa rondas anteriores y es válida al comenzar el primer fallo. La última demanda es positiva, luego $\nu_i\ge p+1-i$. La demanda ponderada es al menos $\binom{p+1}2+p>p$. Esto basta en la desigualdad de §5 con $\binom J2$ y sin el sumando adicional.
