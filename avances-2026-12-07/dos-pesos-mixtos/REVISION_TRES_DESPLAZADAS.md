# Revisión independiente del paso doble para tres parejas grandes

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** Revisé [Un paso doble para tres parejas grandes](TRES_PAREJAS_DESPLAZADAS.md), su uso de [Tres parejas](TRES_PAREJAS.md) y las incidencias y ventanas del ejemplo. No encontré un fallo en la proposición. El argumento conserva el orden prescrito de los borrados y usa contracciones reales. La revisión es matemática, sin leer código del autor ni emplear búsquedas numéricas.

## 1. En qué consiste la inducción

Si $P$ suma $W$ y $R$ suma $W-b$, cada corte propio $l$ de $R$ necesita un corte de $P$ en $[l,l+b]$. Cualquier corte que sirva es propio. La ventana falla exactamente cuando queda dentro del interior de un bloque de $P$, lo que equivale a que $l$ pertenezca al intervalo abierto $(s,s+h-b)$ de un bloque de masa $h>b$ y comienzo $s$. Las igualdades con los extremos están permitidas.

Al reflejar ambas listas, $l$ pasa a $W-b-l$ y el intervalo de testigos pasa a $[W-b-l,W-l]$. Se puede reflejar toda la pila ya construida. Esto permite decidir de qué lado queda la dupla sin alterar ninguna inclusión anterior.

Para aplicar la inducción hacen falta dos disposiciones posibles cuando hay tres grandes. En una, los dos mayores están en los extremos. En la otra, se intercambian el segundo y el tercero, que son vecinos en el extremo opuesto al mayor. Basta que ambas disposiciones tengan una historia válida. La comprobación siguiente permite incluso cambiar entre ellas dejando fija la fila inmediatamente anterior, salvo la posible reflexión global.

En cada índice hay a lo sumo tres grandes. Bajo A una pareja que evite al punto $b$ y a los dos siguientes pesa a lo sumo $z+t\le y+t\le b$. Bajo B la misma conclusión se sigue de $z+t\le b$. A lo sumo dos parejas disjuntas tocan a $x$ o $y$, y a lo sumo una más toca a $b$. La cuenta se aplica de nuevo en el índice de $R$ y, para un paso doble, en el de $S$. Si se llega a un resto colineal se termina. Los ceros de prolongación solo intervienen en las cotas, nunca como letras.

## 2. Comprobación de los pasos heredados

Con hasta dos grandes en $P$ se puede enfrentar $R_1$ a $P_1$ y $R_2$ a $P_2$. Si $P_1>b$, un miembro sobreviviente de la pareja mayor pesa al menos $P_1-b$. Si ambas parejas son grandes sobreviven al menos tres miembros de peso al menos $P_2-b$, repartidos en al menos dos bloques. Cada exceso es a lo sumo $x$ porque los dos mayores pesos individuales son $b,x$. Si $R$ tiene tres grandes, $R_3>x$ sirve también en el extremo de $R_2$. Esto cubre las dos opciones A y B.

Para tres grandes bajo A, normalizo $b=1$. Las masas tienen la forma $1+u,x+v,y+z$, con $u,v\le t<z$. El punto $u$ queda suelto en $R$ y la pareja $y,z$ está prohibida. Se tiene $P_1-1\le z\le R_2$, luego sirven ambas orientaciones. Para $L=P_2$ y $U=P_2+P_3-1$ se obtiene $U\le x+z$ y $U\le y+z+u$.

Si $R_1\ge U$, se empieza por $R_1$ y la otra punta queda disponible para la dupla. Cuando $R_1<U$, los tres puntos $x,y,z$ están separados y $R_2\le1$. Si $R_2+R_3\ge U$, cualquiera de los dos órdenes de esa dupla evita el intervalo central, pues ambos primeros cortes posibles son menores que $L$. Si $R_2+R_3<U$, se tiene $R_3<x$ y basta conservar los dos mayores en las puntas. Para $R_1\le L$ sirve el prefijo $R_1,R_3$ por $R_1+R_3\ge x+z$. Para $R_1>L$ sirve $R_2,u,R_3$. En efecto, $R_2+u\le L$ es inmediato si $1+u\le L$. En el otro caso, $P_1=1+u$, $U=y+z+(x+v-1)$ y $R_2<y+(x+v-1)$. Como $y+u\le1$, resulta $R_2+u<x+v\le L$. El prefijo completo alcanza $U$. Así la transición antigua solo usa A en el índice actual y permite que el índice siguiente satisfaga únicamente B.

## 3. Tres parejas bajo B con fallo de A

Mantengo $b=1$. De $y+t>1\ge x+f$ se sigue $t>f$. Una pareja grande ajena al punto $b$ no puede usar ningún peso posterior a $t$, por $x+f\le1$. Dos de esas parejas han de usar exactamente $x,y,z,t$, con una de $x,y$ en cada una, por $z+t\le1$. Se obtienen las tres masas $1+u,x+v,y+w$ con $\{v,w\}=\{z,t\}$ y $0<u\le f$. Los nombres designan puntos aunque se empaten sus pesos.

Por unicidad de la recta de dos puntos, $u$ queda suelto en $R$ y no pueden reaparecer $x,v$ ni $y,w$. Se tiene $P_1-1\le z\le R_2$. La suma de las dos menores de las tres masas es el mínimo de las tres sumas posibles. En particular
$$
 U=\min(x+v+u,y+w+u,x+y+z+t-1)\le x+y,
 \qquad U-L=P_3-1\le u.
$$
Si $R_1\ge U$ la primera parte resuelve el intervalo central. En otro caso $x,y$ están separados y junto con la suelta $u$ aseguran tres bloques. Si $R_2\le L$ y $R_2+R_3\ge U$, la dupla admite ambos órdenes. Si $R_2+R_3<U$, entonces $R_3<x$ pues $U\le2x$. Con $R_1\le L$ y $R_1+R_3\ge U$ sirve $R_1,R_3$ dejando $R_2$ al final.

Quedan dos posibles dificultades. Si $R_1+R_3<U$, se aplica el caso del apartado siguiente. En todos los casos aún sin resolver después de él se tiene $L<R_1<U$. En efecto, con $R_1\le L$ también $R_2\le L$, y ya se probó cualquiera de las dos alternativas para la suma de $R_2,R_3$.

## 4. Cuando $R_1+R_3<U$

Como $R_3\ge u$, el bloque $x+w$ daría $R_1+R_3\ge x+w+u\ge U$. Descartado ese bloque, si hubiera $y+v$, los puntos $x,y,w$ estarían separados y $R_3\ge w$. Se obtendría $R_1+R_3\ge y+v+w\ge y+w+u\ge U$. Si hubiera $z+t$, los bloques de $x,y,z+t$ serían distintos. Para $z+t\ge y$ se tendría $R_1+R_3\ge z+t+y\ge U$. Para $z+t<y$ se tendría $R_1+R_3\ge x+z+t\ge U$.

Se han excluido las seis parejas internas de $x,y,z,t$. Por tanto $R_1\le1$, $R_2\ge y$, $R_3\ge z>u$. La suelta $u$ es distinta de las tres partes. El inicio $R_2,u,R_3$ alcanza $U$ porque $R_2+u+R_3\ge y+u+w$. Para los dos cortes intermedios basta $R_2+u\le L$. Si $1+u>L$, necesariamente $P_1=1+u$ y $P_3\le y+w$. Luego
$$
 R_2<U-R_3\le L+y-1,\qquad y+u\le1.
$$
Si $1+u\le L$ basta $R_2\le1$. Al terminar con $R_1$ se recupera la regla, pues $R_3<x$.

## 5. Comprobación del paso doble

En el caso pendiente $L<R_1<U$ los únicos bloques que pueden superar uno son $x+w$ e $y+v$. Si $x-y\ge f$, entonces $x+w\ge y+w+u\ge U$. Queda como única posibilidad $R_1=y+v$, con $x,w$ separados y $R_2\le1$. Pero entonces $R_2+R_3\ge x+w\ge U$ y el caso ya estaba resuelto.

Por B se puede suponer ahora $y-z\ge f$. Fuera de los bloques de $x,y$ queda a lo sumo uno de $z,t$, así que todo bloque restante mide a lo sumo $z+f$. Se sigue $R_3\le z+f\le y\le x$. Al usar la variante $P_3,P_2,\ldots,P_1$ los intervalos inicial y central pasan a ser $(0,P_3-1)$ y $(P_3,U)$. Con el prefijo $u,R_1$ en $R$ se tiene
$$
 P_3-1\le u\le P_3,\qquad u+R_1>U.
$$
El extremo final queda cubierto por $R_2\ge z\ge P_1-1$. La suelta inicial es distinta de $R_1,R_2$ por $u<z$.

La etapa siguiente existe. Después de borrar $b$ quedan al menos los cinco puntos $x,y,z,t,u$ y después de borrar $x$ quedan al menos cuatro. Ninguno de esos restos puede ser colineal. En el paso a $S$ solo $R_1,R_2$ pueden exceder $x$. El intervalo interior termina en $u+R_1-x\le f+z\le y\le S_1$. Para el extremo final se necesita $S_2\ge R_2-x$. Si ese exceso es a lo sumo $t$, bastan los tres puntos $y,z,t$. Si es mayor que $t$, el bloque $R_2$ debe contener $z$ junto con $x$ o $y$. Si contiene $y,z$, esa pareja está prohibida en $S$ por haber aparecido en $R$. Si contiene $x,z$, la pareja de $x$ en $P$ usaba $t$, de modo que $P$ ya usaba $y,z$. En ambos casos $y,z$ están separados en $S$ y $S_2\ge z\ge R_2-x$. Si hay tres grandes, $S_3>y$ permite intercambiar la dupla final. Se recupera exactamente el estado requerido para la inducción.

## 6. Datos del ejemplo

Las cinco ternas usan quince pares distintos. En particular los dos centros comparten como recta la que contiene al punto de peso 15. Los pares restantes que se cierran en los dos centros son $80,42$ y $69,47$ para el primero, y $80,47$ y $69,42$ para el segundo. Completar con rectas de dos puntos da una geometría simple de rango tres.

En el primer índice $69+42=111>100$, mientras que $47+42=89$, $80+15=95$ y $15\le\max(11,22)$. Las sumas que exige A desde el segundo índice son $62,42,15,0,0$. Son admisibles. Las masas de la primera fila son $115,116,122$ y en la segunda quedan la suelta $15$ y las parejas $127,111$. Se tiene $L=116$, $U=131$, $111+15=126<U$ y $L<127<U$. El ejemplo entra en la rama doble.

Con los órdenes propuestos, $115\in[15,115]$ y $231\in[142,242]$. En el paso siguiente $142$ pertenece a los tres intervalos $[69,149]$, $[111,191]$ y $[126,206]$. Las cuatro letras de $S$ son efectivamente sueltas. Si $127$ estuviera en una punta, por reflexión se podría tomar como primer corte. Ninguna suma propia de las partes de $P$ pertenece a $[127,227]$. Las sumas de una parte llegan a $122$ y las de dos comienzan en $231$. Por tanto el desplazamiento es indispensable en este ejemplo.

El paso doble amplía la condición de [Tres parejas](TRES_PAREJAS.md) sin resolver el caso de $z+t\le b$ por sí solo. Al mantenerse las contracciones reales y todas las ventanas, el [Teorema 1](../../RESULTADO.md) da la conclusión sobre el vector $h$ para pesos enteros positivos.
