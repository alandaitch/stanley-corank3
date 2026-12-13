# Tres clases y ternas arcoíris con una pila intercalada

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean $U,V,Q$ tres clases no vacías de $m,n,d$ puntos en un matroide simple de rango tres. Sus pesos enteros positivos son $a,b,A$ con $a\le b$. El peso $A$ puede ser cualquiera. Toda recta de al menos tres puntos que toca más de una clase debe ser una terna con un punto de cada clase. Las restricciones internas de $U$ y $Q$ son arbitrarias.

**Teorema.** Si ninguna recta interna de $V$ tiene más de $2+\lfloor b/a\rfloor$ puntos, la serie del dual de la expansión se realiza por un ideal puro en tres variables.

En particular basta que una de las clases de peso medio o mayor solo tenga ternas como rectas internas largas. Se puede tomar esa clase como $V$. También se admite una recta interna de $V$ de tamaño arbitrario si $V$ tiene rango tres y todas sus demás rectas son pares. En §5 damos un criterio más amplio.

La idea es conservar las letras de $U$ durante todos los pisos de la construcción para $V$. Algunas letras de $V$ forman bloques que no se pueden separar. Se reservan también juntas las letras de los bloques que llegan con al menos dos unidades al último piso de D′.

## 2. La pila de la base

Escribimos $T=U\cup V$, $L=ma$, $W=nb$, $D=L+W$. Para una composición $C$ de masa $F$ usamos la escalera $E(C)$, unión de los rectángulos $[0,t)\times[0,F-t)$ en $(z,y)$ para cada corte $t$. Los cortes son las sumas parciales, incluidos $0,F$. Si la masa disminuye en $b$ de un piso al siguiente, basta que para cada corte nuevo $t$ haya un corte viejo en $[t,t+b]$. Esto asegura la inclusión de las escaleras.

Sea $K$ el tamaño de una recta máxima en $V$, con $K=1$ si $n=1$. Ponemos $k=n-K$. Para $1\le s\le k$ tomamos las composiciones de [D′, §4](../../continuacion-2026-11-27/informe.md) en $V$. La del piso $s$ tiene masa unitaria $n-s$. Para $k<s\le n$ usamos una sola parte $n-s$, o la composición vacía si $s=n$. Las escaleras de estos últimos pisos son vacías. Multiplicamos las partes por $b$ y llamamos $B_s$ a las composiciones obtenidas.

En cada $B_s$ intercalamos las $m$ letras de peso $a$ sin abrir ninguna parte de $B_s$. Llamamos $C_s$ a las nuevas composiciones. Suponemos por ahora que las escaleras quedan anidadas. En $(s-1)b\le x<sb$ tomamos $E(C_s)$. Al final agregamos $G_U+W e_x$, donde $G_U$ es el ideal unitario de D′ en $U$ dilatado por $a$, o el vacío en rango menor. La última escalera es la de las $m$ letras de $U$. Recibe la proyección de $G_U$ por el grado unitario $m-3$. Se obtiene un ideal puro de grado $D-3$ o vacío en rango menor. Cada vértice maximal de escalera tiene grado $D-sb-2$ en su plano y el extremo del piso en $x$ es $sb-1$.

Para la serie usamos $[t]=1+u+\dots+u^{t-1}$, con $[0]=0$, y $E_a,E_b$ para las escaleras de las letras individuales de $U,V$. La serie de una escalera no depende del orden de las partes por D′. Para la cuenta escribimos primero $B_s$ y después todas las letras de $U$. Con $F_s=(n-s)b$ resulta
$$
 H_{E(C_s)}=[L][F_s]+u^L H_{E(B_s)}+u^{F_s}H_{E_a}.
$$
En efecto, bajo la parte inicial hay un rectángulo de altura $L$ y la escalera trasladada en $y$. Lo que sigue es la escalera de $U$ trasladada en $z$. Al sumar los pisos con factor $u^{(s-1)b}[b]$ y la última pieza queda
$$
 [L]H_{E_b}+n u^{W-b}[b]H_{E_a}+u^L H_{G_V}+u^W H_{G_U}.
$$
Aquí $G_V$ es la dilatación del ideal de D′ en $V$, vacío si $k=0$. Los primeros dos términos cuentan los soportes que tocan ambas clases, según usen al menos dos puntos distintos de $V$ o solo uno. Los otros dos son los soportes internos. Es la [cuenta por soportes de dos clases](SERIE.md). No hay ternas mixtas en $T$.

## 3. Los bloques que no se separan

Supongamos primero $k>0$. En el piso inicial cada cadena de D′ da una parte de tamaño unitario uno más la cantidad de etiquetas de la cadena. Las demás partes son unidades. Llamamos persistente a una cadena con alguna etiqueta $k$. Ponemos juntas, en el orden inicial, todas las partes de las cadenas persistentes. Forman un solo bloque si hay alguna. Cada parte restante forma un bloque aparte. Dentro de un bloque no se intercalarán letras de $U$ en la primera composición.

Sea $J$ el máximo del tamaño de una recta secundaria menos dos. Cada parte inicial tiene tamaño a lo sumo $J+1\le K-1$. Si hay cadenas persistentes, el tamaño inicial total de sus partes es a lo sumo
$$
 K+J-1.
 \tag{1}
$$
Para verlo, al comenzar la última ronda con una cadena persistente, sean $p$ sus niveles activos. Todavía hay al menos dos filas de longitud $k$. En efecto, la primera etiqueta de la ronda es $k$ y su pago utiliza dos filas suficientes. En cada ronda anterior que produjo una cadena persistente se pagó regularmente un prefijo de longitud $q\ge1$. Se retiraron para él las $q+1$ filas más largas. Todas medían $k$, pues de lo contrario no quedaría ninguna fila de esa longitud. En total esas rondas retiraron regularmente a lo sumo $K-2$ filas. Los pagos de salida en las mismas rondas suman a lo sumo $J-p$ etiquetas, pues cada salida retira un nivel. Así las partes iniciales correspondientes miden en total a lo sumo $K-2+J-p$. La parte de la última ronda mide a lo sumo $p+1$. Esto da (1).

Insertadas las letras de $U$ entre bloques, pasamos de un piso al siguiente hasta el piso $k$ con las mismas reglas de D′ aplicadas solo a $V$. Cada parte afectada de tamaño $w$ se cambia por $(w-1,1)$ en unidades de $b$, salvo la última afectada, de la que se deja solo $w-1$. Si ninguna parte pierde tamaño, se borra una letra suelta de $V$. Los nuevos cortes ya existían o son un corte anterior menos $b$. Las letras intercaladas no interfieren. Así las escaleras quedan anidadas.

En el piso $k$ todas las partes de $V$ de tamaño mayor que uno proceden de cadenas persistentes. Siguen dentro de un mismo tramo sin letras de $U$. Si no hay ninguna, toda la composición es de partes de masa a lo sumo $b$ y admite detrás cualquier composición de masa menor en $b$. En otro caso sean $r$ las letras de $U$ anteriores a ese tramo. Usamos para $C_{k+1}$ la palabra
$$
 a^r,\quad (K-1)b,\quad a^{m-r},
$$
donde una potencia de letra indica repetición. Los cortes nuevos del prefijo llegan a lo sumo a $ra$. Quedan antes del tramo, donde todas las partes viejas miden a lo sumo $b$. Para un corte nuevo $t$ desde el fin de la parte grande, $t+b\ge ra+Kb$ alcanza o supera el fin del tramo. Si $t$ aún está dentro o antes del tramo basta ese fin. Si ya pasó, las partes posteriores miden a lo sumo $b$. En todos los casos hay un corte viejo en $[t,t+b]$. En los pisos restantes se acorta la parte grande en $b$ por paso hasta quitarla. Cada corte nuevo tiene el mismo respaldo.

Si $k=0$ usamos directamente la parte inicial $(n-1)b$ como un único bloque si $n>1$. Intercalamos las letras de $U$ solo a sus lados. Después acortamos esa parte del mismo modo. Si $n=1$ la primera composición solo tiene las letras de $U$.

## 4. La cara que recibe las ternas arcoíris

Pongamos
$$
 h=1+\lfloor b/a\rfloor,\qquad c=a+b.
$$
Supongamos que cada bloque de §3 mide a lo sumo $2h-1$ en unidades de $b$. Se cumple bajo la hipótesis del teorema. En efecto, $K\le h+1$ y $J\le K-2$ si $k>0$. Así (1) da $K+J-1\le2h-1$. Las demás partes miden a lo sumo $K-1\le h$. Si $k=0$, tenemos $n-1\le h$.

Buscamos una composición $P$ de $D$ con todas las parejas mixtas posibles entre $U$ y $V$. Tiene $\min(m,n)$ partes de masa $c$ y las demás letras individuales. Bastará que para cada corte $t$ de $C_1$ haya un corte de $P$ en $[t,t+b]$, pues la masa de $C_1$ es $D-b$. Esto hace que la proyección de toda la pila quepa en $E(P)$.

Asignamos $\min(m,n-1)$ letras de $U$ entre los bloques iniciales. Un bloque de tamaño $l$ recibe $u\le l$ letras, con $u\le 2h-1$. Escribimos $p=\min(u,h)$, $q=u-p$, $v=l-u$. Usamos estas dos listas locales de la misma masa
$$
 C_1:\quad a^p,\quad \text{bloque de }l\text{ unidades},\quad a^q,
 \qquad
 P:\quad c^p,\quad b^v,\quad c^q.
$$
En la lista de $C_1$ el bloque mantiene sus partes iniciales. Para controlar sus cortes podemos abrirlo ficticiamente en todas sus unidades de peso $b$.

En el primer tramo de $C_1$, de forma $a^p,b^p$, se compara con $c^p$. Tras al menos una letra y hasta completar las $p$ letras iniciales de peso $a$, el corte está entre $a$ y $pa\le c$. Alcanza el primer corte $c$ con aumento a lo sumo $b$. Después de $j<p$ letras de peso $b$ el corte vale $jc+(p-j)a$ y alcanza $(j+1)c$ con el mismo límite. Al final los cortes coinciden. Las $v$ letras centrales de peso $b$ son comunes a ambas listas. En el tramo final $b^q,a^q$ los cortes tras $j$ letras de peso $b$ alcanzan $jc$ con aumento $ja\le qa\le b$. Durante las últimas letras de peso $a$ basta el corte final $qc$. Todos estos cálculos son locales a cada tramo. Los tramos vacíos no imponen condiciones.

Si $m<n$, a $P$ se le agrega una última letra $b$. Si $m\ge n$, quedan $f=m-n+1\ge1$ letras de $U$. Ponemos $a^f$ al final de $C_1$ y $c,a^{f-1}$ al final de $P$. Cada corte positivo de ese tramo final aparece en $P$ aumentado en $b$. Así se obtiene la proyección pedida.

El [argumento de las columnas anidadas](GIRO_DOS_RECTAS.md#3-las-ternas-arcoíris) completa la prueba. Explicitamos el paso. La cantidad total $R$ de ternas arcoíris es a lo sumo $d\min(m,n)$. Elegimos $0\le r_1\le\dots\le r_d\le\min(m,n)$ con suma $R$. En cada columna $i$ dejamos fusionadas las primeras $r_i$ parejas de $P$ y abrimos las demás en el mismo orden. Cada escalera contiene la posterior y todas contienen $E(P)$. El [paso común](REDUCCION_PESOS.md#2-el-paso-común) admite por tanto la base de §2 y da el ideal puro de grado $D+dA-3$. Solo se requiere $A\ge1$. Si $A$ es el máximo, queda además el invariante de proyección respecto de ese máximo.

## 5. Criterio más amplio y límites

Sean $l_i$ los tamaños iniciales de los bloques de §3. El argumento de §4 solo necesita
$$
 \sum_i \min(l_i,2h-1)\ \ge\ \min(m,n-1).
$$
En efecto, esta desigualdad permite repartir las letras con las condiciones allí indicadas. Por ejemplo, si $V$ tiene rango tres y todas sus rectas secundarias son pares, no hay cadenas. Todos los bloques son individuales, aunque la recta máxima sea muy larga.

**Intento fallido.** Intercalar letras de $U$ entre todas las partes de D′ sin reunir las cadenas persistentes puede impedir la transición a una sola parte de masa $(K-1)b$. El argumento de §3 necesita que las partes mayores que $b$ queden juntas, con letras de $V$ permitidas entre ellas. Fuera de ese tramo usa que todo salto mide a lo sumo $b$.

El criterio de los bloques no es universal. Si $V$ es colineal y $m=n=5$, con $a=4$, $b=5$, aparece un bloque único de tamaño cuatro y $2h-1=3$. No se pueden repartir las cuatro letras exigidas. Si $U$ es también colineal, [el giro](GIRO_DOS_RECTAS.md) resuelve el ejemplo por otro método.

## 6. Comprobación

Ejecutamos por la cola `python3 -B control_pila_arcoiris.py`. Pasaron 60 ejemplos. Se contaron 1 388 436 monomios finales y 508 344 en las bases. Se verificaron las transiciones, la proyección, el cierre, la pureza y la serie contra las rectas reales. En 28 ejemplos hubo cadenas persistentes y en cuatro hubo más de una. Cinco casos tenían red latina completa. En 28 el peso $A$ era menor que $a$.

Se incluyeron planos proyectivos de órdenes dos y tres, el plano afín de orden tres, clases colineales, una recta larga con un punto exterior, dos rectas largas secantes y un sistema cíclico de ternas sobre trece puntos modificado con una recta de cinco. Son controles finitos del procedimiento.

[Revisión independiente de la pila](REVISION_PILA_ARCOIRIS.md).
