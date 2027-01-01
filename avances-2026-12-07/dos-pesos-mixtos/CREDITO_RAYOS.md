# Un crédito para los saltos del tablero de rayos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Resultado.** Una variante del algoritmo T permite saltos de más de uno entre ofertas contiguas. El costo regular debido a los huecos se puede acotar por $O(h^{3/2})$, con $h$ huecos. Para las salidas hay una cuenta separada que depende de la distancia entre huecos. Se obtiene un criterio para H y un régimen en que no hace falta correr el algoritmo. La prueba es a mano. Sigue pendiente H sin hipótesis.

## 1. Parámetros y teorema

Trabajamos en un matroide simple de rango tres con punto distinguido. Los demás puntos tienen peso común $w$. El distinguido tiene peso $a$. Los dos pesos son enteros positivos arbitrarios. Los rayos son las rectas por el punto distinguido sin ese punto. Sus tamaños son $g_1\ge g_2\ge\cdots\ge g_t$. Sea $W=\sum g_i$ y $k=W-g_1$. Llamamos exteriores a las $e$ rectas que evitan al punto distinguido, incluidas las de tamaño dos. Sea $H$ su tamaño máximo y $J=H-2$.

Elegimos el primer rayo como final. En el tablero de [RY, §§6 a 8](../../avances-2026-11-29/rayos/RESULTADO.md) hay $g_1$ filas de longitud $k$ y una de cada longitud de $1$ a $k-1$, salvo por los $h=g_2-1$ huecos
$$
 z_i=\sum_{j=2}^t(g_j-i)^+,\qquad 1\le i\le h .
$$
Las demandas son $E_i=\sum_{M\text{ exterior}}(|M|-1-i)^+$ para $1\le i\le J$. El nivel uno pesa doble. El área menos la demanda ponderada es $e$ por el Lema 5 de RY.

Sea $Z(j)$ la cantidad máxima de huecos en un intervalo de longitudes de $1$ a $k-1$ que contenga a lo sumo $j$ longitudes no huecas. Permitimos el intervalo vacío. Para $J\ge1$ ponemos
$$
 \kappa=\min(\lfloor k/2\rfloor,\lfloor\sqrt{E_1}\rfloor),\qquad
 \Phi_b(h)=\max_{1\le t'\le b}\left(t'h-\frac{2((t')^3-t')}{3}\right).
$$

**Teorema.** El vector $h$ del dual de la expansión ponderada es una O-sucesión pura si $J=0$ o si
$$
 e\ge \kappa+\Phi_J(h)+\binom{J+1}2+\sum_{j=0}^{J-1}Z(j). \tag{F}
$$
Si la primera ronda de §2 tiene prefijo regular de longitud $b=0$, basta esa ronda. Con $b>0$ en (F) se puede usar $\Phi_b$ y cambiar $\binom{J+1}2$ por $\binom J2$.

**Corolario.** Sea $v=\sqrt e\ge144$. Si $H\le v+1$ y $g_2-g_4\le v/12$, siempre se cumple el criterio. Si falta el cuarto rayo, usamos $g_4=1$.

## 2. Cómo se pagan las demandas

Con $p$ niveles positivos y filas libres $f_0\ge f_1\ge\cdots$, se necesita $f_p$. Si falta, declaramos fallo. Sean $\nu_i$ las demandas pendientes. Tomamos
$$
 q=\max\big(\{0\}\cup\{i:1\le i\le p,\ \nu_i\ge f_i\}\big).
$$
El test mira índices individuales. Para $q>0$ ponemos $u_q=f_q$ y calculamos hacia atrás
$$
 u_{i-1}=\min(f_{i-1},u_i+1+d_i)\quad(i=q,\ldots,2).
$$
Cada nivel $i\le q$ paga $u_i$. Se retiran $f_0,\ldots,f_q$. El nivel uno consume dos filas. Si $q=0$, omitimos ese retiro. Los niveles posteriores salen con sus restos, cada uno en la menor fila libre suficiente, dos filas si sale el nivel uno. Esas filas son las reservas. Descartamos los niveles terminales agotados.

En la primera ronda $d_i=0$. Antes de la segunda damos una sola vez $D_i=2i-2$ a cada frontera $i\ge2$ aún activa. De ahí en más $d_i$ es el saldo. En cada ronda regular descontamos $(u_{i-1}-u_i-1)^+$ para $2\le i\le q$.

**Por qué alcanza el crédito.** La [primera revisión, §§2 a 4](REVISION_CREDITO_VIDA.md) desarrolla la prueba. Si $i\ge2$ sigue positivo, su primer pago fue al menos $k-i$. Sea $c$ la cantidad de pagos posteriores menores que $k$ ya hechos en ese nivel. Con $B=E_i-E_{i+1}$, completando con cero, se tiene
$$
 c+(i+1)\binom c2<E_i-(k-i)\le(B-1)(B-2i)/2.
$$
La primera cota cuenta las filas de las rondas que aún debían pagarse. La segunda es la de incidencias del Lema 5(c) de RY. Resulta $B>2i$ y $c\le B-2i$. La diferencia inicial $E_{i-1}-E_i$ era al menos $B$. Bajó a lo sumo uno en la primera ronda y después a lo sumo $c+D_i-d_i$. Queda al menos $1+d_i$.

Por tanto todos los niveles del prefijo pueden pagar sus ofertas, por inducción desde $q$. Los restantes tienen $\nu_i<f_i$ y salen en orden estrictamente decreciente. La menor fila suficiente mantiene la factibilidad por intercambio. Las etiquetas resultantes decrecen estrictamente salvo empates en $k$. Solo resta justificar que siempre haya filas.

## 3. Costo de los huecos y de las reservas

La [segunda revisión, §§3 a 5](REVISION_CREDITO_FLUJO.md) da las cuentas completas. Resumimos el argumento. En una ronda regular el desperdicio es
$$
 f_0-f_1+2(f_1-u_1)+\sum_{i=2}^q(f_i-u_i).
$$
La cantidad de rondas con $f_0>f_1$ es a lo sumo $\kappa$, por el conteo de filas y la suma de impares del [Lema 27 de T](../../avances-2026-11-29/algoritmo-t/RESULTADO.md). La primera ronda no tiene huecos en las primeras $J+1$ filas. En efecto, de haber huecos, $z_1=k-t+1< k-J\le f_J$.

Sea $b$ el primer $q$. A partir de la segunda ronda sumamos $G_i=\sum(f_{i-1}-f_i-1)^+$ y $V_i=\sum(f_i-u_i)$ sobre las rondas con $q\ge i$. Cada longitud que contribuye a $G_i$ está entre dos filas que se retiran juntas. Se la cuenta una sola vez en todos los $G_i$. Es un hueco o una reserva. Se tiene $V_b=0$ y
$$
 V_{i-1}\le (V_i+G_i-D_i)^+\quad(2\le i\le b).
$$
En efecto, si se perdió algo en $i-1$, el crédito de esa frontera se agotó. En caso contrario la cota es inmediata.

Iteramos la cota con igualdad desde cero. El costo adicional $G_1+2V_1+\sum_{i=2}^b V_i$ queda acotado por una función convexa de los $G_i$. Una reserva en la frontera $i$ agrega a lo sumo $i$. Retiradas esas contribuciones, los huecos suman a lo sumo $h$. Por convexidad basta concentrarlos en una sola frontera. La cuenta da $\Phi_b(h)$, incluida la posibilidad de que los términos positivos se corten antes de la primera frontera.

Supongamos que faltan filas por primera vez con $p$ niveles y $m\le p$ filas libres. No queda una fila de largo $k$ por el Lema 5(a) de RY. El área libre es $\binom{m+1}2$ más los pares de una longitud faltante y una fila libre mayor.

- La reserva número $\ell$ paga a lo sumo $J-\ell$ entre los saltos regulares, las salidas posteriores y los pares del área libre. Si entra en un salto regular, después de ese retiro no queda ninguna fila libre mayor. En total se pagan a lo sumo $\binom J2-\binom p2$ por reservas.
- Al crear la reserva $\ell$, entre el pedido y la fila asignada solo hay huecos y a lo sumo $\ell-1$ reservas. Hay a lo sumo $Z(\ell-1)$ huecos. Seguimos numerando las filas libres de menor a mayor tras las reservas. Debajo de la de número $\ell$ hay también a lo sumo $\ell-1$ longitudes no huecas. La cuenta conjunta usa a lo sumo $J$ términos.

Así el área libre más el desperdicio, menos $e$, es a lo sumo
$$
 \kappa+\Phi_b(h)+\binom J2+p+\sum_{j=0}^{J-1}Z(j)-e.
$$
Eso es la demanda ponderada pendiente. Debe ser positiva. Esto ya contradice (F).

**Mejora del último término.** Recortamos los ceros terminales en cada ronda. La cota de las diferencias de §2 solo usa rondas anteriores. Vale en el primer fallo antes de pedir la fila $f_p$. Por eso $\nu_i\ge p+1-i$ para todos los $i\le p$. La demanda ponderada pendiente es al menos $\binom{p+1}2+p>p$. Esto contradice también la versión con $\Phi_b$ y $\binom J2$.

Las cadenas dan la pared de RY por su Lema 4 y la pila por su Teorema 1. Para $J=0$ sirven cadenas vacías. Para pasar del fondo unitario al peso común $w$ usamos [ASINTOTICO, §2](../h-salto/ASINTOTICO.md). $\square$

## 4. Deducción del corolario

Para $J=0$ ya terminamos. Supongamos $J\ge1$. Se tiene $g_2^2\le g_1g_2\le e$ y $E_1\le eJ$. La diferencia entre dos términos contiguos de la definición de $\Phi_b$ es $h-2t'(t'+1)$. Por tanto
$$
 \Phi_b(h)\le h+\sum_{j\ge1}(h-j^2)^+\le h+\int_0^{\sqrt h}(h-x^2)\,dx=h+\tfrac23 h^{3/2}.
$$
Así $\kappa\le e/12$ y $\Phi_J(h)\le e/12$.

Descartamos los $g_2-g_4$ huecos más chicos. Los restantes distan al menos tres entre sí por los rayos segundo, tercero y cuarto. Entonces $Z(j)\le g_2-g_4+1+j/2$. Como $J\le v-1$,
$$
 \binom{J+1}2+\sum_{j=0}^{J-1} Z(j)
 \le J(g_2-g_4)+\tfrac34 J^2+\tfrac54 J
 \le e/12+3e/4.
$$
Al sumar se obtiene (F). $\square$

En un plano proyectivo de orden $s\ge144$, $e=k=s^2$, $H=s+1$ y todos los rayos miden $s$. El corolario se aplica. Los presupuestos (B), (B′) y (B″) del tablero anterior con rayo mayor piden al menos $\binom{s-1}2+s(s-1)-1>s^2$. Para esos planos H ya se obtenía por RY, Corolario 19.

## 5. Intentos y comprobación

- Si se calculan las ofertas desde $p$ y solo se retira un prefijo más corto, un hueco entre filas que siguen libres podría cargarse de nuevo. Elegir $q$ antes de calcular las ofertas evita ese paso inválido.
- Descontar solo uno por ronda por el nivel duplicado tampoco basta. Puede ocurrir $f_0-u_1>1$. En §3 se separa el salto $f_0-f_1$ y se cobra dos veces $f_1-u_1$.
- La condición (F) de la primera fórmula no es necesaria. En el plano de orden siete pide 52 y hay 49 exteriores. La forma mejorada pide 46. La construcción directa termina y usa dos unidades de crédito.
- Sigue pendiente controlar simultáneamente las salidas y el costo de los huecos cuando los rayos segundo y cuarto tienen tamaños muy distintos o hay una exterior muy larga. El teorema solo da una condición suficiente.

**Comprobado.** Ejecutá [credito_rayos.py](credito_rayos.py) por la cola con Python 3 y la opción `-B`. Estos controles informan la cota de la primera fórmula, sin la mejora. El bloque adicional de [FINAL_RAYOS](FINAL_RAYOS.md) usa la cota mejorada y se cuenta aparte. Usa las rutinas de [algT.py](../../avances-2026-11-29/algoritmo-t/algT.py) para controlar las cadenas y contrastar el histograma con la cuenta por conjuntos generadores. En 72 restricciones del plano afín con un centro añadido se verificaron 216 ideales con pesos 1, 2 y 5 en el centro. No se gastó crédito en ellas. En los planos proyectivos de órdenes 7 y 11 sí hubo débitos, 2 y 6 respectivamente. Se verificaron otros seis ideales. En total se controlaron 1.536.107 monomios, con repeticiones entre ideales. También se controlaron las cadenas de 13 perfiles de planos hasta orden 173. En esos perfiles grandes no se enumeraron los ideales.
