# El resto terminal no siempre puede ser una recta prescrita

**Proposición.** Tomemos cualquier recta $L$ de Fano y cuatro clases exteriores.
Las clases de $L$ tienen pesos $U,2U,4U$.
Supongamos que $U$ supera la suma de los cuatro pesos exteriores.
Existe una pila ordinaria que borra primero los cuatro exteriores exactamente cuando dos de sus pesos coinciden.
En particular, con pesos exteriores $1,2,3,4$ y $U=11$, fallan los 24 órdenes de exteriores.

**Prueba.** Cada contracción exterior tiene tres grupos, uno por ancla de $L$.
Para filas consecutivas, un corte superior $v$ requiere un inferior $u$ con
$$0\le u-v\le w,$$
donde $w$ pesa el centro de la fila superior.
Las sumas de anclas de $u,v$ difieren en valor absoluto menos que $U$.
En efecto, la masa exterior de la fila inferior es $w$ más la de la superior.
Por tanto la mayor diferencia compatible es a lo sumo aquella masa exterior inferior.
Los subconjuntos de anclas tienen masas distintas, todas múltiplos de $U$.
Así los dos cortes emparejados deben contener exactamente las mismas anclas.
Ambos cortes propios de cada composición superior reaparecen en la inferior.
Consecuentemente todas las filas mantienen el mismo orden de anclas.

Sean $1,2,3,4$ los centros en su orden efectivo, con pesos $a,b,c,d$.
Llamemos $A$ al ancla de las secantes $12,34$.
Análogamente, $B$ recibe $13,24$, y $C$ recibe $14,23$.
En orden $A,B,C$, las contribuciones exteriores a los tres grupos son:

| Centro | A | B | C |
|---|---:|---:|---:|
| 1 | $b$ | $c$ | $d$ |
| 2 | $0$ | $d$ | $c$ |
| 3 | $d$ | $0$ | $0$ |
| 4 | $0$ | $0$ | $0$ |

En dos filas consecutivas las tres diferencias de grupo suman $w$.
Para los grupos primero y último, sus diferencias deben quedar entre cero y $w$.
Esto se lee en el primer corte y en el complemento del segundo corte.

En la transición $2\to3$, el grupo $A$ tiene diferencia $-d<0$.
Por tanto $A$ ocupa la posición intermedia.
En la transición $1\to2$, los grupos extremos $B,C$ tienen diferencias $c-d,d-c$.
Ambas deben ser no negativas, obligando $c=d$.

Recíprocamente, si existen dos pesos iguales, los ubicamos al final.
Elegimos el orden de anclas $B,A,C$ en todas las filas.
La primera transición tiene diferencias de prefijo cero y $b$.
La segunda tiene $d$ y cero, dentro de $[0,c]$ porque $c=d$.
La tercera tiene cero y $d$, dentro de $[0,d]$.
Los grupos con anclas iguales quedan exactamente en las ventanas.
La última fila es un prisma sobre la recta $L$.
Esto construye la pila ordinaria buscada. ∎

El resultado se limita a la estrategia de prescribir la recta terminal y borrar sus exteriores.
Fano sí admite otras pilas ordinarias para cualquier ponderación.
