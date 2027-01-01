# Revisión independiente del salto en un extremo

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [SALTO_EXTREMO](SALTO_EXTREMO.md). La hipótesis $D_2<k$ basta con la elección de centro y recta máxima indicadas. No hace falta una cota separada sobre el rayo común. La prueba es matemática.

## 1. Las listas de rectas

Si $A<K$, el orden de los centros impide que una recta máxima de $Q$ esté en un rayo de cualquiera de los dos. Se excluye $L_0$ y se añade a $\mathcal D$ el rayo final de $p$ si tiene al menos dos puntos. Así los rayos de $P$ y la lista $\mathcal D$ contienen una vez cada recta de $Q$ distinta de $L_0$, omitiendo los rayos de tamaño uno. Si $A=K$, la recta excluida ya es el rayo final de $p$. Los empates se resuelven con la misma elección en ambos lugares.

Cada rayo de $q$ de tamaño al menos dos fuera de $pq$ evita a $p$. Si $L_0$ pasa por $p$ no puede ser uno de esos rayos. Si $A<K$, ya vimos que $L_0$ evita a $q$. Así se pueden retirar de $\mathcal D$ los miembros de $S$ por identidad de rectas, aun cuando se repitan tamaños. Esto justifica los dos balances de §2.

Cuando $A=K$, la suma de $P$ es $k$. En el otro caso los $K$ puntos de $L_0$ pertenecen a rayos distintos de $p$. Después de omitir el final, quedan al menos $K-1$ rayos. De ahí $z_2(P)\le z_1(P)\le n-A-(K-1)\le k$. Los tramos de $v$ ocupan en total $D_{b+1}<k$ pisos. Ninguna de las dos secuencias cae en más de una unidad en un paso. Esto incluye la junta de $S$ con $Y$, pues todo tramo no vacío termina en $a$.

## 2. Espacio y cortes

En un tramo no vacío de $v$, después de la posición $s$ quedan al menos $v_s-a$ valores del mismo tramo. Por eso $v_s\le D_{b+1}-s+a\le k-s+2$. En el relleno vale $v_s\le2$. Con $u_s\le K-2$ esto basta. Si $u_s=K-1$, hay al menos un grupo de tamaño $K$ en $P$ y $A=K$. La cantidad de esos grupos es a lo sumo $k-K+1$, pues cada uno usa $K$ de las $k$ posiciones. Así la masa del piso es al menos $2K-1$, mayor que la suma de los extremos.

Antes de las fusiones todos los enteros del intervalo $[u_s,n-s-v_s]$ son cortes propios. El extremo inferior del nuevo intervalo es al menos $u_s-1$. El superior no supera el extremo superior anterior. Si $v$ sube, ese extremo superior solo disminuye más. En particular, incluso con un único corte anterior, cada corte nuevo tiene un testigo.

Para $b=0$ los dos extremos cuentan todas las demandas desde el primer nivel. Para $b=1$ el segundo extremo aporta exactamente $k$ partes de al menos dos, una por piso. Para cada nivel $i\ge2$ los valores desde $i+1$ hasta $t-1$ de un grupo de tamaño $t$ se contaron una vez en su tramo. El único resto es $r=D_1-k\ge0$ del primer nivel.

## 3. Parejas y paredes

Cuando $b=1$, todas las unidades forman una sola corrida en cada piso. Incluye la unidad inicial cuando $u_s=1$. Como las partes ya formadas de tamaño al menos dos suman $2(R_1-r)+R_2+\dots$, la cuenta de pares deja $2r+E$ unidades. La cantidad de rectas distintas de $L_0$ satisface $E\ge n-1\ge k$. El redondeo pierde como máximo una unidad por fila antes de dividir por dos. Esto da capacidad para $r$ parejas, también cuando $r=0$.

Verifiqué el uso de [PAREJAS_TARDIAS, §2](PAREJAS_TARDIAS.md). Para cada corte del piso posterior los dos candidatos del anterior tienen índices interiores. Si se pierde uno al fusionar dos unidades, el otro era un corte vecino y no se puede perder simultáneamente. En el piso posterior solo se suprimen pedidos. Los extremos que debían coincidir con un tramo alto medían al menos dos, por lo que no cambian.

Las torres mixtas de [RY, §10](../../avances-2026-11-29/rayos/RESULTADO.md) coinciden en sus tramos altos con los extremos construidos. En el tramo bajo, cada valor positivo lo sigue su antecesor entero. No produce una esquina defectuosa. El valor bajo de cada torre está acotado por su parte extrema en el piso correspondiente. Sus longitudes formales $n-A$ y $n-d$ cubren los $k$ pisos. Para $d=0$ se omiten alturas finales nulas como en [DOS_BORDES, §3](DOS_BORDES.md). Si $d>0$ la pared de $q$ tiene altura terminal positiva y llega a toda la arista común. Se cumplen las condiciones de [CUBO](../h-salto/CUBO.md) después de dilatar.

El resultado no resuelve por este argumento el caso $D_2\ge k$. Una demanda pendiente de tamaño tres podría exigir eliminar dos cortes consecutivos, fuera del alcance del lema de parejas.
