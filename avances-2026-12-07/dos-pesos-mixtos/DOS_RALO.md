# Dos centros cuando el número de rectas crece más rápido que el de puntos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema asintótico.** Sea una sucesión de matroides simples de rango tres con dos puntos marcados $p,q$ y otros $n$ puntos. Sean $e$ las rectas que evitan ambos marcados. Supongamos $e\to\infty$ y $n=o(e)$. A partir de cierto índice vale Stanley para el dual de la expansión con dos pesos propios arbitrarios en $p,q$ y peso común arbitrario fuera de ellos. Los pesos son enteros positivos. El índice no depende de ellos.

Es equivalente usar el número total de rectas en vez de $e$, pues al marcar dos puntos se apartan a lo sumo $2n+1$ rectas. No se da un umbral efectivo. La prueba es a mano. Se retira la restricción sobre los tamaños de los rayos y las rectas de [MT_RALO](../h-salto/MT_RALO.md) en este régimen.

Usamos [PAREJAS_TARDIAS](PAREJAS_TARDIAS.md), abreviada PT, y [RY](../../avances-2026-11-29/rayos/RESULTADO.md). Suponemos una subsucesión de fallos y pasamos a subsucesiones tantas veces como haga falta. Sean $x=\sqrt e$ y $H$ el tamaño máximo de una recta restante, es decir, que evita ambos marcados. Por PT podemos suponer $H>x/100$. Se trabaja primero con peso uno en $Q=N-\{p,q\}$. Es de rango tres desde cierto índice.

## 2. Tres listas de pedidos

Elegimos la recta final $L_0$ de tamaño máximo $K$, las familias $F,G$ y la lista ordinaria de PT, §4. Ponemos $k=n-K$. Las familias no son vacías porque una restante de tamaño $H$ corta cada rayo a lo sumo una vez. La lista ordinaria comprende $e'=e+O(1)$ rectas de $Q$. Llamamos $h+1,j+1$ a los máximos de $F,G$ y $J+2$ al máximo de la lista ordinaria. Si este último es dos, $J=0$. Las demandas ordinarias son
$$
 D_i=\sum_{M\text{ ordinaria}}(|M|-1-i)^+,\qquad
 \beta_i=D_i-D_{i+1}.
$$
La suma ponderada es $2D_1+D_2+\cdots+D_J$.

Denotamos por $M_*$ el segundo tamaño de recta de $Q$, contando repeticiones. Los pares entre las dos rectas mayores, tras quitar su posible intersección, dan rectas distintas. Por cada centro se pierden a lo sumo $M_*$ pares. Si una de las dos rectas pasa por ese centro no se pierde ninguno. Así
$$
 e\ge(K-1)(M_*-1)-2M_*,\qquad M_*\le x+O(1).
$$
En particular $h,j,J\le x+O(1)$. Pasamos a límites
$$
 h/x\to a,\qquad j/x\to b,\qquad J/x\to c,\qquad
 \sigma=ab+ac+bc\le3 .
$$
Contando la unión de $L_0$ y los grupos máximos de $F,G$ obtenemos $k\ge h+j-1$. Si $J>0$, se añade una ordinaria máxima y se obtiene $k\ge h+j+J-2$. Si un grupo es unitario contamos su punto, con pérdida de a lo sumo uno por intersección.

Las dos primeras listas son los pedidos $z_i(F),z_i(G)$ de PT, **sin cambiar $z_1$**. Están en $[1,k]$. Reservamos las menores filas suficientes, primero para estas dos listas. Se precisan a lo sumo dos copias de $k$. En efecto, en [DOS_BORDES, §4](DOS_BORDES.md) la prueba sigue funcionando con $h+j\le k+1$. En la rama que contiene $1,\ldots,u-1$ se cuentan a lo sumo $k-u+2$ pedidos desde $u$. La otra rama no cambia.

La tercera lista proviene de la primera cadena ordinaria. Sea
$$
 t=\max\big(\{0\}\cup\{i:D_i\ge k\}\big).
$$
Se paga $k$ en los niveles $1,\ldots,t$. Si $t>0$ esto ocupa $t+1$ copias de $k$. Para los niveles $i>t$ hasta $J$ pedimos las longitudes $D_i$, duplicando $D_1$ si $t=0$ y $J>0$. Esta es la tercera lista. Los pedidos de las tres listas se pagan en las menores filas suficientes. Los pagos de $k$ del prefijo de la cadena usan copias separadas.

## 3. La primera ronda cabe

Para todo $\epsilon>0$ hay $o(x)$ ordinarias de tamaño al menos $\epsilon x$. En efecto, si son $f$ y suman $I$ incidencias,
$$
 I^2\le n(f^2+I),\qquad I\ge\epsilon x f .
$$
La primera cuenta intersecciones de pares y aplica Cauchy. Como $n=o(x^2)$, queda $I\le2n$ desde cierto índice y $f=O_\epsilon(n/x)=o(x)$. Cada ordinaria corta $L_0$ en a lo sumo un punto. Así
$$
 D_i-k\le\binom{\beta_i}2-i\beta_i . \tag{1}
$$
Para $i\ge\epsilon x$ y $\beta_i>0$ el lado derecho es negativo desde cierto índice. En particular $t=o(x)$.

Disponemos de $K-2$ o más copias de $k$ después de las dos primeras listas. Si $K\ge J+3$ alcanzan para todos los pagos ordinarios de la primera ronda. Si $K=J+2$, queda garantizada una copia menos de las $J+1$ que bastarían. En ese caso $J\ge x/100-2$ y $t<J$ para índices grandes. El menor pedido de salida es $D_J=\beta_J=o(x)$. Hay al menos $k-1-h-j\ge J-3$ filas disponibles menores que $k$. Una de ellas basta para $D_J$. La asignación en las menores filas suficientes preserva la factibilidad por intercambio. Esto demuestra la afirmación aun cuando $t=0$.

Sea $C$ la suma de las longitudes reservadas para las tres listas menos la suma de sus pedidos. Quedan fuera de $C$ las copias de $k$ pagadas completas. El conjunto de filas usadas por los pedidos es el de la asignación creciente en los enteros positivos truncada en $k$. En efecto, intercambiar el orden de dos pedidos consecutivos no cambia las filas ocupadas en conjunto. Si ambos elegirían la misma fila, se ocupan esa y la siguiente disponible. Si no, se ocupan sus dos elecciones. Este argumento se aplica a las copias idénticas y a la truncación porque ya sabemos que alcanzan.

Se tiene
$$
 C\le hj+J(h+j)+O(x),\qquad C/e\to z\le\sigma \tag{2}
$$
tras pasar a una subsucesión. En los enteros positivos fijamos la primera lista. Para un pedido de la segunda usamos el entero libre de ese índice. Para la tercera repetimos el procedimiento. Cada desplazamiento en ésta es a lo sumo $h+j$ excepto por la posible duplicación, que se coloca con un desplazamiento adicional de a lo sumo uno para el pedido duplicado, que es el mayor. La asignación creciente minimiza la suma por intercambio y la truncación solo la reduce.

## 4. Resto del algoritmo

Permitiremos rebajas no negativas $\delta_1,\delta_2$ en $D_1,D_2$. Solo se rebajarán niveles que tras la rebaja aún paguen $k$ en la primera ronda. Así no cambian $t$, los pedidos ni $C$. Escribimos $\nu_i$ para las demandas iniciales modificadas. En cada uso comprobaremos que conservan el descenso estricto de las positivas y los testigos de (N3) del Lema 23 de RY.

**Criterio.** Si para una constante $\eta>0$ se cumple
$$
 e'-C+2\delta_1+\delta_2\ge\eta e, \tag{3}
$$
se pueden pagar todas las demandas modificadas con cadenas.

*Prueba.* Después de la primera ronda seguimos con el algoritmo T de RY en las filas restantes. Para la prueba de vida del Lema 8 el primer pago de un nivel que sigue activo fue $k$. Esto es al menos $k-i$ y las diferencias entre niveles que siguen vivos no bajaron en esa ronda. Por tanto el mismo argumento con (N3) y la Proposición 9 de RY justifican cada paso con filas suficientes.

Si hay un primer fallo, los niveles activos después de la primera ronda nunca superaron $t=o(x)$. Hay $O(x)$ largos ausentes por los pedidos de las tres listas. Son huecos iniciales para la continuación. Las filas menores que $k$ no se repiten. Por los cargos de RY, Lema 7, cada hueco y cada nueva reserva cobra a lo sumo $t$ veces. El coste de esas partidas es $o(e)$. Los términos $u_0-u_1$ cuestan a lo sumo $\sqrt{D_1}=O(x^{3/2})$ por el argumento de los impares de PT, §3. Usamos $D_1\le e' M_*$. El área libre al fallar es también $o(e)$. En efecto hay a lo sumo $t$ filas y su largo máximo es $O(x)+t$ por la cuenta final de PT, §3, incluso si quedan copias de $k$. La identidad de área de PT, §4, da para la continuación el margen del lado izquierdo de (3). No cabe un primer fallo. $\square$

Si $z<1$, tomamos ambas rebajas nulas. Para (N3) basta (1). Las cadenas de las dos paredes y las ordinarias producen la pila y el pegado de PT. En adelante $1\le z\le3$.

## 5. Unidades recuperables de los desplazamientos

Consideramos la pila de las cadenas de §4 antes de corregir las rebajas. Son especiales las cadenas de los dos extremos y la primera ordinaria. Omitimos las vacías. Usamos la transición de [DOS_BORDES, §2](DOS_BORDES.md). Al perder, una parte especial se acorta en uno. Si no es la última afectada deja una unidad a su derecha. Si llega a tamaño uno también su parte residual se hace unidad.

**Lema.** Se pueden distinguir en cada piso hasta tres corridas disjuntas de unidades, una por cadena especial, que en total sobre todos los pisos tienen longitud al menos $C-o(e)$. Una corrida puede estar vacía. Las unidades que persisten de un piso al siguiente se mueven cero o un lugar a la izquierda. Las altas y bajas dentro de cada corrida son por los extremos.

*Prueba.* Marcamos con el nombre de su cadena cada unidad creada por las pérdidas que acabamos de describir. Una cadena viva tiene las unidades marcadas con su nombre inmediatamente a la derecha. Cuando muere, su residuo engrosa la misma corrida. Un paso sin partes afectadas elimina una unidad, que elegimos en un extremo de alguna corrida si no quedan unidades sin marcar. En los demás pasos no se parte una corrida anterior. La regla de transición da el desplazamiento indicado para toda unidad que persiste.

Para $s<k$ sea $r_s$ el número de pedidos de las tres listas de valor $s$. Sea $b_1=0$ y $b_{s+1}=(b_s+r_s-1)^+$. Al asignar las filas en orden creciente, $b_{s+1}$ cuenta los pedidos de hasta $s$ que terminan en filas de longitud mayor que $s$. Esto incluye las asignaciones truncadas en $k$. Por tanto
$$
 \sum_{s=1}^k b_s=C.
$$
Los descensos en longitud ocupada por las cadenas especiales entre $s$ y $s+1$ tienen multiplicidades dadas por las etiquetas, contando dos veces la primera de cada cadena por su desaparición. En la primera cadena ordinaria esto da exactamente los pedidos menores que $k$ de su lista. En cada cadena de pared se reemplaza $z_1$ por otra copia de $z_2$, o se suprime $z_1$ si la cadena es vacía. Así hasta cualquier instante faltan a lo sumo dos supresiones individuales de pedidos originales, una por pared. Los cambios adicionales solo suman.

Si la longitud liberada es $r'_s$, el número de unidades marcadas aumenta en al menos $r'_s-1$ y siempre es no negativo. Se pierde a lo sumo una unidad por la transición global. Comparando las dos recurrencias desde cero, en el piso $s$ tenemos al menos $b_s-2$ unidades marcadas. Sumamos y usamos $k\le n=o(e)$. $\square$

Por PT, §2, podemos formar independientemente parejas en esas corridas. Se pierden por paridad a lo sumo tres unidades por piso. La capacidad total en parejas es por tanto al menos $C/2-o(e)$.

## 6. Las incidencias dan el tamaño de la primera rebaja

Tenemos $1\le z\le\sigma$. En particular al menos dos de $a,b,c$ son positivos y $K=O(x)$ por la cota de §2 para las secantes. Consideramos $L_0$ y los tres grupos de tamaños $h+1,j+1,J+2$, uno de cada lista. Omitimos los grupos de tamaño $o(x)$, que no afectan las estimaciones. Los demás son rectas distintas de $Q$. Quitamos sus intersecciones mutuas. Cada uno pierde a lo sumo tres puntos.

Las parejas entre grupos diferentes suman al menos $(2\sigma-o(1))e$. En efecto, entre los tres grupos secundarios el coeficiente es $\sigma$. Los cruces con el primero aportan al menos $\max(a,b,c)(a+b+c)\ge\sigma$. Al excluir las uniones que pasan por $p$ o $q$ perdemos solo $O(x)$ pares, como en §2, ahora para cada par de grupos. Cada recta restante que aporta alguno de los pares es distinta de las usadas y toca a lo sumo un punto de cada grupo. Cuenta a lo sumo seis pares. Si mide dos cuenta a lo sumo uno. Obtenemos
$$
 \beta_1/e\ge (2\sigma-1)/5-o(1). \tag{4}
$$
Cuando $z=3$, también $\sigma=3$. Entonces las restantes cubren al menos $(6-o(1))e$ pares y todas salvo $o(e)$ de ellas deben cubrir seis. En particular $\beta_2/e\to1$.

**Caso $1\le z<3$.** Elegimos una constante $\lambda$ con
$$
 (z-1)/2<\lambda<\min\{z/2,(2z-1)/5\}.
$$
El intervalo es no vacío porque $z<3$. Tomamos $\delta_1=\lfloor\lambda e\rfloor$ y $\delta_2=0$. El primer salto modificado es al menos una fracción positiva fija de $e$ por (4). Así se mantiene el pago inicial $k=o(e)$ del nivel uno. Para (N3) en el nivel dos podemos usar $v_2=\lceil\sqrt{2D_2}\rceil+6$ si existe ese nivel. Es $O(x^{3/2})=o(e)$ y $\binom{v_2}2-2v_2\ge D_2$. Los demás testigos son los de (1). Por la primera desigualdad para $\lambda$ se cumple (3) con algún $\eta>0$. Por la segunda caben las $\delta_1$ parejas en las corridas de §5. Recuperamos las demandas originales.

## 7. Tres desplazamientos máximos

Si $z=3$ no hay holgura estricta en la elección anterior. Usamos también partes de tamaño tres. Sean
$$
 r=\lfloor x/100\rfloor,\qquad \delta_2=r^2,\qquad
 \delta_1=e-\lfloor r^2/4\rfloor .
$$
Los dos primeros saltos modificados son $\beta_1-\delta_1+\delta_2$ y $\beta_2-\delta_2$. Ambos quedan por encima de una fracción positiva fija de $e$. Los dos pagos iniciales se mantienen en $k$. Los testigos de (N3) para los niveles $i=2,3$ presentes pueden tomarse iguales a $\lceil\sqrt{2D_i}\rceil+8$. Para los demás sirve (1). La ganancia $2\delta_1+\delta_2$ supera $2e$ en al menos $r^2/2$. Como $C/e\to3$, se cumple (3).

**Una corrida ancha.** Las posiciones con $b_s>0$ de §5 están entre las filas ocupadas por la asignación de los tres grupos de pedidos. Si hay pedidos en espera al llegar al largo $s$, se ocupa una fila de ese largo. Hay a lo sumo $h+j+J+1\le(3+o(1))x$ posiciones así. Como la suma de los $b_s$ es $C$, en un piso hay al menos $(1-o(1))x$ unidades marcadas. Alguna corrida mide al menos $x/4$. En un paso una corrida gana a lo sumo dos unidades. Por tanto hay al menos $r$ pisos anteriores. En los últimos $r$ pasos se han añadido a lo sumo $2r$ de las unidades presentes. Queda un tramo consecutivo de al menos $3r$ unidades que ya estaban y persistieron durante esos pasos. En efecto las adiciones y eliminaciones se hacen por los extremos.

**Partes de tres.** Sea $s$ el piso de esa corrida. Seleccionamos las mismas $3r$ unidades persistentes en los pisos $s-r,\ldots,s$. En cada uno de los primeros $r$ pisos unimos las unidades en $r$ ternas consecutivas. En el último, dentro de cada terna unimos solo dos unidades. Elegimos cuáles según el desplazamiento del tramo.

Para justificar la ventana, una terna que ocupa $(a,a+3]$ en la numeración de unidades quita los cortes $a+1,a+2$. Al pasar al piso siguiente solo el corte $a+1$ podría perder sus dos testigos. En efecto los testigos posibles de cualquier otro corte que pierda uno de ellos incluyen un extremo de la terna. Si está en el borde de la composición, ese extremo no puede ser uno de los dos índices interiores posibles. Entre ternas consecutivas se conservan sus extremos comunes. El tramo de unidades persiste con traslación cero o menos uno. Si sigue otra terna, sus dos cortes omitidos incluyen $a+1$. Si toca terminar, unimos las dos primeras unidades en caso de traslación cero y las dos últimas en caso de traslación menos uno. Se omite precisamente $a+1$. Los cortes que se quitan solo en parejas no pueden causar otra pérdida por PT, §2. Al comenzar el tramo solo se reducen exigencias.

Hemos realizado $\delta_2$ pagos del nivel dos y $\delta_2+r$ del nivel uno. En las demás unidades marcadas formamos $\delta_1-\delta_2-r$ parejas por PT. Hay capacidad. Al excluir el tramo seleccionado en los $r+1$ pisos quedan al menos
$$
 C-3r(r+1)-o(e)>2e
$$
unidades marcadas y la pérdida de paridad por dividirlas en corridas es $O(k)=o(e)$. Esto cubre el caso extremo.

## 8. Pegado y alcance

Las cadenas de ambos extremos se mantuvieron mientras vivieron. Todo cambio posterior reemplaza unidades por partes de tamaño dos o tres. Las caras solo se achican y sus coincidencias con las esquinas defectuosas persisten por PT, §2. La masa de cada piso es al menos $K\to\infty$. Las partes originales miden a lo sumo $K-1$. Hay al menos dos partes por piso también tras las fusiones. El balance de RY, Lema 0, da la serie de $Q$ por haberse restituido todas las demandas. Las dos paredes y la arista son las de PT. Dilatamos por $w$ y usamos [CUBO](../h-salto/CUBO.md). Esto contradice la subsucesión de fallos. $\square$

**Límites.** El primer intento usaba solo parejas. En $z=3$ eso exige $\lambda>1$ para (3) mientras (4) solo garantiza una fracción que tiende a uno. La segunda rebaja permite una desigualdad estricta en el margen. Si $n$ es comparable a $e$, ya no se obtiene $t=o(x)$ por §3. Tampoco se pueden absorber sin más las pérdidas de paridad por piso. No se deduce un resultado para esa densidad.

[Revisión del tablero](REVISION_DOS_RALO_TABLERO.md). [Revisión de las corridas](REVISION_DOS_RALO_CORRIDAS.md).
