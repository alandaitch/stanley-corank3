# Tres centros independientes y pocas rectas restantes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Hay tres centros independientes de pesos enteros positivos arbitrarios en un matroide simple de rango tres. Los otros $n$ puntos son ordinarios de peso común $w\ge1$. Una recta es restante si evita los tres centros. Llamamos $e$ a su cantidad.

**Teorema asintótico.** En toda sucesión con $n\to\infty$ y $e=o(n^2)$ vale Stanley para el dual de la expansión desde cierto índice. Se admiten ordinarios sobre cualquiera de las tres rectas entre centros. La conclusión es uniforme en los pesos. La prueba es a mano.

Trabajamos con una sucesión de fallos y pasamos a subsucesiones. Usamos el [lema del prefijo](PREFIJO_TRIANGULO.md) y el tablero de [TORRES_DISPERSAS](TORRES_DISPERSAS.md). La diferencia con ese tablero es que se retiró un tramo inicial de pisos junto con partes de muchos tamaños. La tercera pared controla ese tramo. Mostraremos que se puede completar con las otras dos paredes.

## 2. Escala, prefijo y torres

Sea $K$ el máximo número de ordinarios en una recta. Tenemos $K\to\infty$ porque las restantes y las a lo sumo $3n$ rectas por centros con ordinarios deben cubrir todos los pares ordinarios. Tomamos una recta de tamaño ordinario $K$ y ponemos $t=n-K$. El caso $t=0$ sale por [RECTA_LARGA](../h-salto/RECTA_LARGA.md), con esa recta como eje. En los otros casos la cuenta de TORRES_DISPERSAS, §2 da
$$
 (K-3)^2t\le e(t+K).
$$
En efecto, hay al menos $(K-3)t$ pares hacia el eje en restantes distintas de él. Al sumar los cuadrados de los números de exteriores de esas restantes que tocan el eje, se obtiene a lo sumo $t(t-1)+Kt$ por los pares de exteriores. Sirve Cauchy.

Si $K/\sqrt e\to\infty$ resulta $t=o(K)$. Se aplica RECTA_LARGA. Hay a lo sumo dos centros en el eje, con suma de máximos exteriores a lo sumo $2t$. Si quedan tres centros fuera son independientes. Esto excluye por subsucesiones toda razón no acotada. Así, con $x=\sqrt e$ tenemos
$$
 x\to\infty,\quad K=O(x),\quad x=o(n),\quad n=O(x^2).
 \tag{1}
$$
La última cota está en (3) del lema del prefijo.

Tomamos la orientación $p,q,r$ y el prefijo de ese lema, con su constante $\eta>0$. Usamos la notación de [TRIANGULO_COMPARABLE, §2](TRIANGULO_COMPARABLE.md). Por ahora el peso ordinario es uno. El tamaño ordinario del grupo en $pq$ es $d$. El centro $r$ da los grupos $R$ de máximo $H$ y los de $pr,qr$ miden $u,v$. Las listas $P,S$ son los grupos de $p,q$ que no pertenecen a esas tres rectas. Hay $T$ pisos iniciales y ponemos
$$
 k=n-d-T\sim n .
$$
Aquí $k$ designa solo las posiciones de torre **posteriores** al prefijo. Usamos un índice local $s$ en esa continuación. La masa correspondiente es $d+k-s$.

Para $P$ ponemos $z_i(P)=\sum_{g\in P}(g-i)^+$ y análogamente para $S$. Se cumple
$$
 k-z_2(P)\longrightarrow\infty,\qquad k-z_2(S)\longrightarrow\infty .
 \tag{2}
$$
En efecto, a cada grupo de $P$ le quitamos el posible punto sobre una recta máxima de $R$. Los tamaños reducidos $g'$ suman a lo sumo $n-d-H+1$. Aun si esa recta es $pr$, los grupos de $P$ son distintos de ella. Como $g'\le K$, se tiene
$$
 z_2(P)\le\sum_{g'}(g'-1)^+
 \le (n-d-H+1)(1-1/K).
$$
Basta $T=H+o(n/K)$ y $K=o(n)$.

Los primeros $(u-2)^+$ valores de la torre de $p$ se hicieron con la parte extrema de $pr$ en el prefijo. Para esperar hasta $T$ usamos las entradas bajas de §3 de TRIANGULO_COMPARABLE. Hay tantos ceros como grupos de $p$ fuera de $pq$ y a lo sumo otros tantos unos. La altura del grupo de $pr$ termina dentro del prefijo. Los otros valores de dos o más son exactamente $z_2(P)$. Por (2), sobran entradas bajas para reservar un par $1,0$ si siguen valores altos. En la espera hacemos pares $1,0$, eventualmente un uno sin pareja al final y completamos con ceros, tal como en aquella sección. El eventual uno sin pareja tiene coincidencia por la unidad extrema del piso $T$. Desde el piso local uno van los valores altos de $P$ en orden no creciente y después los pares $1,0$ y ceros restantes. Esto da la primera cadena extrema del tablero. La otra se obtiene con $S$ en el último lugar.

## 3. Filas y demandas después del prefijo

El tablero tiene $d$ filas de largo $k$ y una de cada largo positivo menor que $k$. Su área es $dk+\binom k2$. Para cada cadena extrema pedimos las longitudes positivas
$$
 z_2,z_2,z_3,z_4,\ldots .
$$
La primera longitud está duplicada porque una parte de dos ocupa dos unidades. Es la variante de [DOS_ASINTOTICO, §2](DOS_ASINTOTICO.md). El número de filas pedidas que alcanzan $s$ es la altura de la parte de extremo en ese piso, o cero si ya terminó.

Por las restantes escribimos
$$
 D_i=\sum_M(|M|-1-i)^+,\qquad
 \beta_i=D_i-D_{i+1}=\gamma_{i+1}\qquad(i\ge1).
$$
Aquí $\gamma_j$ cuenta las partes de tamaño exacto $j\ge2$ y el prefijo usó $c_j$ de ellas. Las demandas actuales y sus diferencias cumplen
$$
 E_i=D_i-\sum_{j>i}c_j,\qquad E_i-E_{i+1}\ge\eta\beta_i .
 \tag{3}
$$
El último nivel positivo $J$ satisface $J\le K-2$. Ponemos $J=0$ si no hay ninguno. Para el análisis de las diferencias originales, por cada restante activa quitamos hasta dos ordinarios que estén sobre $pq$ y el grupo máximo de $R$. Contando repeticiones por parejas de rectas, para $v=\beta_i$ resulta
$$
 D_i-k\le \binom v2-(i-1)v+1+T-H .
 \tag{4}
$$
En efecto, hay a lo sumo $n-d-H+1$ puntos fuera de las dos rectas.

**Margen.** Antes de desplazamientos, el área del tablero menos los pedidos extremos y la demanda ponderada $2E_1+\sum_{i\ge2} E_i$ es al menos $\eta e$. Para verlo, sumemos las masas de todos los pisos, incluido el prefijo, hasta el índice absoluto $n-d$. Si $d=0$ la última masa es cero. El total es $\binom n2-\binom d2$. En cada recta del núcleo distinta de la de tamaño $d$ se requieren partes no unitarias de masa $\binom g2-1$. Los grupos de $R$ se pagaron en el prefijo y los de $P,S$ con los pedidos extremos. Las restantes se pagan en ambos tramos según (3). Contamos al menos $R_2+e$ rectas en esta cuenta, donde $R_2$ son los grupos de $R$ de tamaño al menos dos. Quedan al menos $R_2+e-U\ge\eta e$ unidades, por (2) del lema del prefijo.

## 4. Resolver el tablero

Usamos las rondas de TORRES_DISPERSAS, §§3 y 4. Verificamos las hipótesis que cambiaron.

### El comienzo

Se asignan las menores filas suficientes a los pedidos de los extremos en orden creciente amplio. Las ocupaciones consecutivas en la zona superior de largo $O(x)$ tienen longitud acotada. En efecto, en cada lista hay una sola repetición y las otras separaciones allí tienden a infinito por $z_i-z_{i+1}\ge z_i/K$. Se asignan en total $O(K)$ filas. Si un bloque de filas consecutivas asignadas alcanza esa zona, todos los pedidos del bloque quedaron en él porque la posición anterior está libre. El bloque mide $O(x)$ y, si mide $l$, hay a lo sumo $4+o(l)$ pedidos allí por la separación. Por (2) no se alcanza $k$. Esto se puede comprobar primero en los enteros positivos sin truncar.

Sean $f_0,f_1,\ldots$ las filas libres en orden decreciente amplio. Hasta $i=J$ se tiene $k-f_i=O(i+1)$ y las diferencias sucesivas son $O(1)$. Tomamos $b$ igual al mayor $i$ entre uno y $J$ con $E_i\ge f_i$, o cero. Se pagan los $f_i$ hasta $b$ y se usa además $f_0$ si $b>0$. Los niveles posteriores pagan su resto $E_i$ en las menores filas libres suficientes, con el primer pago duplicado si $b=0$ y $J>0$. Vale el mismo argumento de factibilidad de TORRES_DISPERSAS. Hasta un $b$ positivo, las diferencias en (3) superan los saltos entre filas porque $\beta_b\ge f_b/K\to\infty$. En la cola sirven las ofertas por índice, usando las dos primeras filas para la duplicación cuando corresponde. La cadena formada tiene etiquetas decrecientes salvo posibles empates en $k$.

Sea $C$ el desplazamiento conjunto de los pedidos extremos y las salidas de esta primera ronda. Los pagos regulares se hacen con las mayores filas y no modifican ese coste. Se tiene $C=O(K^2)$ por el número de pedidos y el desplazamiento de cada uno. El coste regular de la ronda es $O(1)$ por $f_0-f_1$ cuando hay prefijo de pagos regulares. Pasamos a $C/e\to z\ge0$.

Si $z>0$ tenemos $K\ge\alpha x$ para cierto $\alpha>0$. Como en TORRES_DISPERSAS, §2, para todo $j$ fijo y desde cierto índice $\gamma_j\ge\alpha'e$, con una misma constante $\alpha'>0$. En efecto, en la cuenta hacia la recta de tamaño $K$ se pierden a lo sumo $je=o(Kn)$ pares en las restantes de tamaño hasta $j$. Para cada $i$ fijo resulta $E_i/e\to\infty$ por (3), sumando tantas diferencias fijas como queramos. Como $k=O(e)$, una rebaja de $O(e)$ en cada uno de una cantidad fija de niveles iniciales no cambia los primeros pagos ni $C$.

### Diferencias y crédito

Escribimos $\nu_i$ para $E_i$ después de posibles rebajas de ese tipo cuando $z>0$. Exigimos que las diferencias conserven al menos $(\eta/2)\beta_i$, y tomamos $\nu_i=E_i$ sin rebajas si $z=0$. Sea $B$ la suma ponderada de las rebajas. Si
$$
 \eta e-C+B-O(1)\ge\theta e
 \tag{5}
$$
para alguna constante $\theta>0$, se puede continuar.

En efecto, se usan los créditos $i-1$ de TORRES_DISPERSAS desde la segunda ronda. Sea $i\ge2$ un nivel que sigue positivo. Sea $l$ la cantidad de sus pagos posteriores a la primera ronda menores que $k$ hasta el examen actual, sin contar el examen. Como en la prueba de vida de aquel texto,
$$
 l+(i+1)\binom l2 <\nu_i-f_i .
$$
Si la frontera entre $i-1,i$ no perdió diferencia, el salto inicial era $\beta_{i-1}\ge v=\beta_i$. Tenemos $v\ge f_i/K\to\infty$ y $T-H=o(v)$. Por (4),
$$
 \nu_i-f_i\le v^2/2-iv+O(v+i+1).
$$
Por tanto $i\le v/2+O(1)$ y $l\le v/\sqrt{i+1}+O(1)$. La diferencia de restos antes del examen es al menos
$$
 v-O(1)-l-(i-1)+d_i
$$
con $d_i$ el crédito aún no gastado. Si $i$ queda acotado supera $1+d_i$ desde cierto índice. Si $i\to\infty$ es al menos $v/2-o(v)+d_i$.

Si la frontera perdió diferencia, por el lema del prefijo o por las rebajas adicionales se cumple $\beta_{i-1}\gg K$, en el sentido de cociente que tiende a infinito. En efecto, la pérdida del prefijo es exactamente $c_i$ y las otras pérdidas ocurren en índices fijos cuando $z>0$. Tenemos $D_i\le K\beta_{i-1}$, luego $l=O(\sqrt{K\beta_{i-1}})=o(\beta_{i-1})$. También $i\le K=o(\beta_{i-1})$. Basta iniciar la misma desigualdad con $(\eta/2)\beta_{i-1}$ en lugar de $v$. Así todas las fronteras cumplen la condición de vida. Para $i\ge\epsilon x$ las diferencias de restos son $\Omega_\epsilon(x)$.

### Coste de las rondas siguientes

Quedan $O(x)$ huecos, reservas y copias de la longitud máxima en total, y $\sqrt{D_1}=O(x^{3/2})$. Así el coste regular posterior es $O(x^{3/2})$ por el argumento de flujo de [DOS_ASINTOTICO, §3](DOS_ASINTOTICO.md). Para las salidas se aplica su §4 en la versión de TORRES_DISPERSAS. En detalle, una concentración de $\Omega(x)$ pedidos tardíos en un intervalo de longitud $O(x)$ conservaría $\Omega(x)$ de ellos en niveles $i\ge\epsilon x$ para cierto $\epsilon>0$. En estos niveles las demandas son las $D_i$ originales, porque el prefijo solo usó tamaños $o(x)$ y las rebajas adicionales afectan índices fijos. En una misma ronda, las diferencias probadas arriba permiten conservar uno por ronda y todavía tener $\Omega(x)$ pedidos.

Hay $O(x)$ rondas que retiran al menos $\epsilon x$ filas porque $k=O(x^2)$. La estimación
$$
 D_i=A_{m_i}-i m_i+w_i+O(x)
$$
de DOS_ASINTOTICO sigue valiendo. Aquí $m_i$ es la cantidad de rondas regulares del nivel, $A_m$ suma las filas máximas de las primeras $m$ rondas y $w_i$ es el resto de salida. La primera ronda también retiró juntas las filas de cero a $i$ con el pago $f_i$. Los errores de huecos, reservas y empates suman $O(x)$ por nivel. La contradicción por pares de índices a distancia fija y caída fija de $m_i$ se aplica sin cambios, pues $D_i$ es convexo en los índices considerados. Así las salidas cuestan $o(e)$.

En un primer fallo habría $O(x)$ filas de largo $O(x)$, de área $O(e)$. Si siguieran activos $\Omega(x)$ niveles, las diferencias ya demostradas darían demanda pendiente $\Omega(x^3)$, imposible. Con $o(x)$ niveles el área libre es $o(e)$, incompatible con (5) y los costes posteriores. Esto prueba la continuación.

## 5. Recuperar el desplazamiento

Si $z<\eta/2$ sirve (5) sin rebajas. Para $z\ge\eta/2$ fijamos un entero $a\ge2$ tan grande que
$$
 4(z+1)/a<\eta\alpha' .
$$
Ponemos $V=\lfloor\sqrt x\rfloor$ y usamos, como en TORRES_DISPERSAS, rectángulos de $a$ unidades de ancho por $V$ pisos. Un rectángulo hace una parte de $a$ durante $V-a+2$ pisos y después una de cada tamaño $a-1,\ldots,2$. Cuenta en el nivel $i<a$ exactamente $V-i+1$ veces. Su área cubierta es $W=aV-(a-1)(a-2)/2$.

Antes de resolver el tablero elegimos
$$
 m=\left\lfloor\frac{(z-\eta/4)e}{W}\right\rfloor,\qquad
 \delta_i=\begin{cases}m(V-i+1)&1\le i<a,\\0&i\ge a.\end{cases}
$$
Tomamos $\nu_i=E_i-\delta_i$. Las diferencias modificadas siguen siendo al menos $(\eta/2)\beta_i$, por (3), $\beta_i\ge\alpha'e$ en los índices afectados y la elección de $a$. Estas rebajas no cambian la primera ronda ni $C$. El ahorro ponderado $B=mW=(z-\eta/4+o(1))e$ da (5). Así se construyen las cadenas antes de reponer los pagos.

### La pila posterior

En cada piso local $s$ usamos las partes de las cadenas activas, con la primera y la última prescritas mientras estén activas sus cadenas. Para cada cadena ordinaria se usa una parte de uno más la cantidad de etiquetas de valor al menos $s$, si alguna alcanza $s$. La primera etiqueta se sostuvo en dos filas. El número total de filas originales que llegan a $s$ es $d+k-s$, suficiente por la asignación. Se completa con unidades. La regla de §3 de TRIANGULO_COMPARABLE conserva la ventana y los extremos. Las etiquetas solo tienen empates en $k$, por lo que cada parte baja a lo sumo de uno en uno hasta llegar a dos. Al desaparecer una parte de dos libera sus dos unidades antes de descontar la pérdida global. Desde el prefijo se entra por la propiedad de su último piso.

### Las unidades que persisten

Para reponer las rebajas tomamos como cadenas especiales las de los extremos y la primera ordinaria. Por cada una marcamos la corrida de unidades que libera, incluidas las dos del último pago de una cadena. Se puede conservar un separador de ancho cero al desaparecer. Procedemos como en TORRES_DISPERSAS, §§5 y 6. Las unidades que permanecen en una corrida se mueven juntas cero o una unidad a la izquierda. Se añaden a lo sumo dos en cada paso por corrida y se borra a lo sumo una, siempre por un extremo si hay que borrarla de las marcadas.

Si $r_s$ es el número de pedidos de valor $s$ en la cuenta de $C$, el atraso $b'_1=0$, $b'_{s+1}=(b'_s+r_s-1)^+$ para $1\le s<k$ cumple $\sum_{s=1}^k b'_s=C$. En efecto, hay una sola fila original de cada longitud antes de $k$. Los dos pedidos $z_2$ de una cadena de borde corresponden a sus dos unidades finales. Los demás pedidos también corresponden a pérdidas reales y los pagos regulares pueden agregar otras. Por inducción hay al menos $b'_s$ unidades marcadas en el piso $s$. Solo hay $O(x)$ índices con atraso positivo y el máximo es $O(x)$.

Partimos en bloques completos de $V$ pisos dentro de la continuación de masa al menos dos. Lo omitido al final son a lo sumo $V+2$ pisos. Al tomar por corrida las unidades persistentes de cada bloque y agruparlas de $a$ en $a$ perdemos $O(V+a)$ unidades por piso respecto de $b'_s$. Sumando solo donde $b'_s>0$ y descontando el final obtenemos rectángulos de área total al menos $C-o(e)$. Basta para los $m$ rectángulos, pues
$$
 maV=(z-\eta/4+o(1))e .
$$
Se aplican las fusiones y acortamientos del §6 de TORRES_DISPERSAS, cuya ventana permite terminar los bloques con partes de dos. La primera y la última parte se conservan donde son prescritas, porque los rectángulos solo usan unidades libres. Así se reponen todas las $\delta_i$. Como las torres en esta zona solo usan unos en pares $1,0$, no hay otra exigencia sobre partes de extremo.

## 6. Pegado de las paredes

Se han hecho los grupos de $R$, los de $P,S$ y las partes de todas las restantes, salvo las unidades determinadas por masa. Se omite $pq$ como recta final si $d\ge2$. En el balance de [RY, Lema 0](../../avances-2026-11-29/rayos/RESULTADO.md) se usan los pisos hasta el índice absoluto $n-\max(d,2)$. Si $d<2$, los índices posteriores de masa uno o cero no aportan ninguna parte de tamaño al menos dos.

Puede quedar algún piso con una sola parte. Como en [PARED_H, §1](PARED_H.md), su escalera es vacía y la fórmula de serie del Lema 0 vale con valor cero. La ventana obliga a que todas las escaleras posteriores sean vacías. Conservamos las composiciones de los pisos formales en la cuenta. La prueba de pureza por las esquinas se aplica a las escaleras no vacías. La serie obtenida es la del núcleo de rango tres. Para las paredes, una parte extrema prescrita de valor $j\ge2$ tiene altura proyectada igual a la de la pared, aun si esa altura es cero. Los pares $1,0$ no requieren igualdad. El único posible uno sin pareja estaba en el último piso del prefijo con una unidad extrema. Así se cumplen las condiciones de §2 de TRIANGULO_COMPARABLE sobre las tres paredes, incluidos los extremos de aristas.

Tras la dilatación por $w$ de los ordinarios se aplica [CUBO](../h-salto/CUBO.md) con los tres pesos libres. Resulta la contradicción. $\square$

## 7. Alcance

La fórmula (4) necesita descontar dos rectas. Con la cota anterior de una sola recta habría quedado un término de error de tamaño $T$, que puede superar la cantidad de restantes activas en un nivel. Descontar también la recta máxima del tercer centro deja el error $T-H=o(n/K)$. La diferencia entre ambos tableros no se reduce a quitar filas.

El resultado presupone tres centros independientes y $e=o(n^2)$. No da un umbral efectivo ni cubre una cuarta excepción de peso libre.

[Revisión independiente](REVISION_TRIANGULO_DISPERSO.md).
