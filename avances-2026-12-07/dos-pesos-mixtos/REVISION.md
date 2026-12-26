# Revisión del argumento de dos pesos y rectas mixtas cortas

7 de diciembre de 2026. Codex, instancia distinta de la autora de la prueba. Ningún humano revisó este texto.

**Dictamen.** Pasa por lectura independiente. Basta limitar a tres el número de puntos de cada recta que usa ambos colores. Las rectas de un solo color pueden tener cualquier tamaño. Verifiqué la serie por soportes, la capacidad con ambas paridades, las dos uniones con los ideales dilatados y la pureza, incluido el caso de compartir una celda intacta. El resultado concierne a Stanley en rango original tres.

## Serie por soportes mixtos

Sean Q y T las clases de color con n y m puntos de pesos respectivos $w\ge a>0$. Tomamos $n,m\ge1$. Un solo color se resuelve por dilatación del caso unitario. Escribimos $W=nw$, $A=ma$, $D=W+A$ y $[b]=1+u+\dots+u^{b-1}$, con $[0]=0$.

Al soporte de un conjunto de copias le contamos puntos distintos de la simplificación. Las elecciones no vacías de un punto de peso b aportan $u^{-b}-1$ en la suma de generadores, cuyo factor global en rango tres es $u^D/(1-u)^3$. Los soportes de un solo color aportan $u^A H_Q+u^W H_T$, tomando serie cero para la restricción que no alcance rango tres.

Provisionalmente contemos como generadores todos los soportes mixtos con al menos tres puntos. Sean E y J las escaleras de clases individuales de Q y T. Hay dos familias disjuntas.

- Al menos dos puntos de T y al menos uno de Q dan $[W]H_J$. En T se cuentan los generadores de la truncación a rango dos y en Q cualquier elección no vacía.
- Un punto de T y al menos dos de Q dan $m u^{A-a}[a]H_E$ por la misma cuenta.

Si un color tiene un único punto su escalera es vacía, como requiere esta clasificación. Ambas familias juntas dan la serie de la cuadrícula sin rebajas. En efecto, en el tramo $ia\le z<(i+1)a$ la altura es la de E más $(m-1-i)a$. La parte rectangular suma $[W]H_J$ y cada copia elevada de E contribuye $u^{ia+(m-1-i)a}[a]H_E$.

Los únicos falsos generadores tienen como soporte exacto una terna mixta colineal. Ningún soporte mayor cabe en una recta mixta. Para pesos $w,a,b$ la contribución que se debe restar es
$$u^{D-w-a-b}[w][a][b].$$
En la celda de índices $0\le j<n$, $0\le i<m$, la altura inicial es $h=(n-1-j)w+(m-1-i)a$. Quitar las b capas superiores de y resta esa misma serie porque $jw+ia+h-b=D-w-a-b$. Se usa $b=w$ para las H ternas con dos puntos de Q y $b=a$ para las V con dos de T. Sólo cuentan las cantidades de ternas, sin ninguna condición de incidencia sobre las celdas elegidas.

## Capacidad

Pongamos $p=\lfloor n/2\rfloor$ y $t=\lfloor m/2\rfloor$. Las parejas de Q que completan una terna con un punto fijo de T son disjuntas. El argumento simétrico y la unicidad de la recta de cada par de distinto color dan
$$H\le mp,\qquad V\le nt,\qquad 2(H+V)\le nm.$$

Agrupamos las columnas de dos en dos, dejando una sola al final si n es impar. Distribuimos H entre los p grupos con cargas $0\le r\le m$, ocupando tantos grupos como sea posible. Quedan $\max(p-H,0)$ grupos vacíos. En cada grupo las r últimas celdas de la izquierda se rebajan en w y sus vecinas derechas quedan intactas.

Para $r>0$ llamemos $l=m-r$ al largo libre de cada columna. En la izquierda caben $\lfloor l/2\rfloor$ rebajas verticales en filas alternadas, cada una seguida de una celda intacta en el prefijo libre. En la derecha caben $\lceil l/2\rceil$ partiendo de la fila de índice cero y saltando de dos en dos mientras el índice sea menor que l. Si l es impar, la última usa como sucesora la primera celda intacta de las reservadas a la derecha de una rebaja horizontal. Cuando $l=0$ no se usa ninguna. El grupo admite en total $m-r$ rebajas verticales. Un grupo vacío admite $2t$ y la columna sin pareja admite t.

En consecuencia la capacidad vertical es
$$
C=\lfloor nm/2\rfloor-H
-\mathbf 1_{m\text{ impar}}\max(p-H,0)
=\min\{nt,\lfloor nm/2\rfloor-H\}.
$$
Si m es impar y $H<p$, el último descuento deja exactamente $nt$. En todos los demás casos el segundo término del mínimo es el menor o empata. Así $V\le C$. Podemos elegir cualquier subconjunto de V lugares de esta lista porque devolver una rebaja vertical a su altura original conserva los testigos previstos para las demás.

## Cierre, uniones y grado

La altura rebajada es $h-b$ con $b\in\{0,a,w\}$. Nunca es negativa porque cada rebaja tiene sucesora en la dirección correspondiente. Al avanzar una columna la altura inicial cae en w y toda rebaja es a lo sumo w. Al avanzar una fila cae en a, suficiente salvo que la celda actual sea horizontal. En ese caso la siguiente también es horizontal si existe. Esto prueba el cierre central y precisa el uso de $w\ge a$.

Para los bordes se usa la cota de grado **antes** de dilatar. En la columna j, la proyección de un ideal unitario de Q de grado $n-3$ tiene altura a lo sumo $\max(0,n-2-j)$. Tras dilatar por w, esa cota se multiplica por w. En $z=A-1$ no puede haber rebaja vertical. Aun con rebaja horizontal queda la altura requerida, y en $j=n-1$ no hay rebaja horizontal. En $x=W-1$ se razona con T, la fila i y la cota $a\max(0,m-2-i)$. Las restricciones de rango menor que tres tienen pieza vacía y no exigen nada. Así entran $G_Q+A e_z$ y $G_T+W e_x$. Estas piezas son disjuntas por sus cotas de grado.

Toda celda horizontal rebajada tiene exactamente la altura de la celda intacta a su derecha. Toda vertical rebajada tiene la de la intacta que sigue en z. Ninguna de las dos contiene un maximal, incluso cuando comparten sucesora. En una celda intacta no vacía sólo la esquina superior de los tres intervalos puede ser maximal. Su grado es
$$((j+1)w-1)+((i+1)a-1)+(h-1)=D-3.$$
Las piezas dilatadas y trasladadas también tienen grado puro $D-3$. Esto concluye el control sin restricciones adicionales de paridad ni de rango de los colores.

Además se conservan las dos caras para iterar el [pegado de subsistemas](../h-salto/SUBSISTEMA.md). En $x=0$ cabe la proyección en la escalera de T seguida por Q y en $z=0$ en la de Q seguida por T. Las alturas centrales sólo disminuyeron y las piezas trasladadas satisfacen las respectivas cotas por dilatación.
