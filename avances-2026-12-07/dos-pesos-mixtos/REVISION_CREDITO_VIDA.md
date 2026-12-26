# Revisión independiente del crédito entre niveles de T

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** El crédito inicial $2i-2$ desde la segunda ronda es válido para un rayo mayor. El test que define $q$ puede mirar cada índice por separado. Siempre que haya filas al comienzo de cada ronda, la variante produce las cadenas pedidas. Con el presupuesto (B) de [RY, §8](../../avances-2026-11-29/rayos/RESULTADO.md) se garantiza también esa disponibilidad. Esta revisión no prueba la disponibilidad de filas para toda geometría.

## 1. Convenciones

Usamos el tablero con huecos de [RY, §§6–7](../../avances-2026-11-29/rayos/RESULTADO.md), para un rayo mayor $L$. Sean $k$ el número de pisos, $J=H-2$, $E_i$ la demanda inicial y $\beta_i=E_i-E_{i+1}$. Si $J=0$, la familia vacía de cadenas alcanza.

Al comienzo de una ronda los niveles activos son $1,\ldots,p$ y sus demandas positivas son $\nu_1,\ldots,\nu_p$. Las $m$ filas libres tienen longitudes $f_0\ge\cdots\ge f_{m-1}$. Las longitudes menores que $k$ no se repiten. Si no queda demanda, terminamos. Si $m\le p$, la ronda carece de filas.

Entre los índices $1\le i\le p$ que cumplen $\nu_i\ge f_i$, sea $q$ el mayor, o cero si no hay ninguno. Para $q>0$ fijamos
$$
 u_q=f_q,\qquad
 u_{i-1}=\min(f_{i-1},u_i+1+d_i)\quad(i=q,\ldots,2).
$$
Usamos en esta fórmula el crédito $d_i$ al comenzar la ronda. Los niveles $1,\ldots,q$ pagan sus ofertas. Retiramos $f_0,\ldots,f_q$ si $q>0$. El nivel uno usa dos filas, ambas para la misma etiqueta $u_1$.
Descontamos del crédito de cada $2\le i\le q$ la cantidad $(u_{i-1}-u_i-1)^+$.
Los índices mayores que $q$ salen con sus demandas completas y eligen filas como en T. Al final recortamos los ceros terminales del prefijo pagado.

En la primera ronda $d_i=0$. Los saltos de ofertas consecutivas miden a lo sumo uno, aunque haya huecos en el tablero. Al comenzar la segunda ronda, damos $D_i=2i-2$ a cada $i\ge2$ todavía positivo. A partir de entonces $d_i$ es el saldo. No se repone.

## 2. Cota de las rondas anteriores

Para cada $1\le i\le q$ se cumple
$$
 f_i\ge u_i\ge\min(k,f_q+q-i).
$$
En efecto, $f_i$ alcanza esa cota por la distinción de longitudes menores que $k$. La recurrencia la conserva hacia atrás porque $d_i\ge0$. Además $u_{i-1}>u_i$ si $i\ge2$ y $u_i<k$. Si $u_i=k$, ambas valen $k$.

En la primera ronda, el Lema 5 de RY da $f_q\ge k-q$. Así cada pago regular satisface $u_i\ge k-i$. En cualquier ronda con $u_i<k$ también $f_q<k$. Desde la fila $q$ quedan a lo sumo $f_q$ filas. Por tanto
$$
 m\le q+f_q\le i+u_i. \tag{1}
$$

Consideremos un nivel $i\ge2$ con demanda positiva al comenzar una ronda posterior a la primera. En todas las rondas anteriores fue regular, pues de haber salido no seguiría activo.
En particular $E_i>k-i$.
Sea $c$ la cantidad de rondas anteriores **después de la primera** en las que pagó menos de $k$.
En una de ellas, si quedan $a$ de esas rondas contándola, hacen falta al menos $(i+1)a$ filas. Cada una retira las filas de índices $0,\ldots,i$ como mínimo.
Por (1) el pago es al menos $1+(i+1)(a-1)$. Como todavía queda demanda positiva,
$$
 P_i(c):=c+(i+1)\binom c2 < E_i-(k-i).
$$

Sea $B=\beta_i\ge1$. Por el Lema 5(c) de RY,
$$
 0<E_i-(k-i)\le\binom B2-i(B-1)=\frac{(B-1)(B-2i)}2 .
$$
Luego $B=2i+j$ con $j\ge1$. Tenemos
$$
 P_i(j+1)-\frac{(2i+j-1)j}{2}
 =j+1+\frac{j\big(i(j-1)+2\big)}2>0.
$$
Como $P_i$ es estrictamente creciente en los enteros no negativos, $c\le j$.

## 3. Vida y suficiencia del prefijo

Al comenzar cualquier ronda afirmamos que para $2\le i\le p$
$$
 \Delta_i:=\nu_{i-1}-\nu_i\ge1+d_i. \tag{2}
$$
Inicialmente $\Delta_i=\beta_{i-1}\ge1$ y el crédito es cero.
Supongamos correctas las rondas anteriores y fijemos un índice todavía positivo. Su diferencia bajó en cada ronda anterior en $u_{i-1}-u_i$.
Esa baja es cero si $u_i=k$. Si $u_i<k$, es uno más el crédito gastado.
El primer pago aporta a lo sumo una unidad de baja. Las rondas posteriores aportan $c$ unidades más el gasto $D_i-d_i$.
Como $\beta_{i-1}\ge\beta_i=2i+j$,
$$
 \Delta_i\ge \beta_{i-1}-1-c-(D_i-d_i)
 \ge 2i+j-1-j-(2i-2)+d_i=1+d_i .
$$

Si $q>0$, por definición $\nu_q\ge f_q=u_q$.
Para $i=q,\ldots,2$, de $\nu_i\ge u_i$ y (2) obtenemos
$$
 \nu_{i-1}\ge\nu_i+1+d_i\ge u_i+1+d_i\ge u_{i-1}.
$$
Todos los pagos del prefijo caben aunque el test inicial no haya exigido $\nu_i\ge f_i$ en ese prefijo.
El débito nunca excede $d_i$.
Además la diferencia entre dos restos consecutivos del prefijo vale $\Delta_i-(u_{i-1}-u_i)\ge0$.
Así los restos positivos preceden a los ceros. Recortar solo los ceros terminales alcanza.
Al recomenzar, el cálculo de (2) se aplica a todos los niveles aún positivos. Esto cierra la inducción.

## 4. Salidas, filas y pared

Para todo $i>q$ se tiene $\nu_i<f_i$ por maximalidad de $q$. Sus etiquetas positivas decrecen estrictamente por (2).
Si $0<q<p$, la unión con el prefijo es estricta porque $\nu_{q+1}<f_{q+1}\le f_q=u_q$.
Dentro del prefijo solo hay empates en $k$. La ronda da una cadena válida.

Para las salidas sirven las filas de los mismos índices, que están libres. Si $q=0$, el nivel uno dispone además de $f_0$. Elegir sucesivamente la menor fila suficiente conserva una asignación. Si la fila elegida ya estaba destinada a otro pedido, ese pedido recibe la fila prevista para el actual, de longitud al menos igual. Para el primer nivel se aplica dos veces.

Si siempre hay filas para empezar, cada ronda con $q>0$ retira al menos dos filas. Una ronda con $q=0$ termina el proceso.
Cada demanda inicial se paga exactamente. Esto da (C1) de RY. Las filas distintas asignadas a las etiquetas, dos por cada etiqueta de nivel uno, dan (C2).
El Lema 4 de RY solo requiere esas condiciones y las desigualdades de la cadena. Por tanto construye la pared de un lado para la torre no creciente. El Teorema 1 de RY da la realización pura para todo peso entero positivo del punto distinguido.

## 5. Presupuesto original y crédito opcional

Para reutilizar el Lema 7 de RY, en cada ronda regular introducimos únicamente para la cuenta
$$
 v_i=\min(k,f_p+p-i)\qquad(0\le i\le q).
$$
Se cumple $u_i\ge v_i$ para $1\le i\le q$. Si $f_q=k$, todos los pagos del prefijo valen $k$. En otro caso $f_q\ge f_p+p-q$.
Por tanto el desperdicio de la parte regular se acota por
$$
 \sum_{i=0}^q f_i-2u_1-\sum_{i=2}^q u_i
 \le (v_0-v_1)+\sum_{i=0}^q(f_i-v_i).
$$
Esto usa las filas reales de la ronda, sin suponer que el T original retire el mismo prefijo.
Los cargos de los Lemas 6 y 7 siguen válidos con las ofertas auxiliares. Las reservas siguen siendo mínimas y cada salida anterior reduce la cantidad de niveles activos. Recortar ceros finales solo disminuye esa cantidad.
En particular, (B) continúa siendo suficiente. No se puede estimar sin más $f_0-u_1$ por uno.

Para aumentar el crédito después de la primera ronda, si $i$ sigue positivo, se puede definir $c_{\max}$ como el mayor entero no negativo con
$$
 P_i(c_{\max})\le E_i-(k-i)-1 .
$$
También se puede sustituir $k-i$ por el pago real inicial del nivel.
En ambos casos $c\le c_{\max}\le j$.
Entonces $D_i=\beta_{i-1}-2-c_{\max}$ es al menos $2i-2$ y la misma prueba de (2) sigue vigente.

## 6. Comprobación algebraica del corolario para muchos exteriores

Revisé además la deducción del corolario suponiendo el nuevo presupuesto
$$
 \kappa+\Phi(h)+\sum_{j=0}^{J-1}Z(j)+\binom{J+1}2\le e,
 \qquad \kappa\le\sqrt{eJ},\quad \Phi(h)\le h+\tfrac23 h^{3/2}.
$$
Esta cuenta no verifica por separado la demostración de ese presupuesto.

Sea $v=\sqrt e\ge144$. Tenemos $h=g_2-1\le v$ por $e\ge g_1g_2$.
Supongamos $H\le v+1$ y $a=g_2-g_4\le v/12$, con $g_4=1$ si falta.
Tras quitar los $a$ huecos menores quedan $z_1,\ldots,z_{g_4-1}$.
Dos consecutivos difieren en al menos tres porque intervienen los rayos 2, 3 y 4. Entre ellos hay al menos dos posiciones que no son huecos.
Por eso un intervalo con a lo sumo $j$ posiciones sin hueco contiene a lo sumo $Z(j)\le a+1+j/2$ huecos.
Como $J\le v-1$,
$$
 \sum_{j=0}^{J-1}Z(j)+\binom{J+1}2
 \le Ja+\tfrac34J^2+\tfrac54J\le e/12+3e/4 .
$$
Además $\kappa/e\le 1/\sqrt v\le1/12$ y $\Phi(h)/e\le1/v+2/(3\sqrt v)\le1/16$. Basta sumar.

En $\mathrm{PG}(2,q)$ se tiene $e=k=q^2$, $g_i=q$ y $H=q+1$. La cuenta sirve para $q\ge144$.
En T original la primera ronda paga $k$ en los $q-1$ niveles, con desperdicio cero.
Los presupuestos (B), (B′) y [(B″)](../../avances-2026-11-29/algoritmo-t/RESULTADO.md) piden al menos $\binom{q-1}2+q(q-1)-1>q^2$ en ese rango.
La mejora se refiere a esos criterios de T. El Corolario 19 de RY ya cubre los planos proyectivos, como se indica allí para los diseños transversales con $t=g+1$.
