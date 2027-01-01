# Un límite de la programación con dos registros

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Modelo

Consideramos una abstracción de los dos extremos de [Bosques ponderados](BOSQUES_PONDERADOS.md). Se elige libremente una raíz de un árbol ponderado y se emiten los vértices en un orden $v_1,\ldots,v_N$ en que cada progenitor precede a sus hijos. No hace falta que el orden sea en profundidad. Se permiten dos registros, sin precisar lado, marcas, ni condiciones de ventanas. Después de la primera emisión se puede guardar la raíz. En el paso $i\ge2$, ponemos $W=w(v_{i-1})$ y llamamos $L_{i-1}$ al conjunto de vértices guardados. Definimos
$$
 A_i=L_{i-1}\cup\{v_j:j<i,\ w(v_j)\le W\}.
$$
Se permite emitir $v_i$ si su progenitor está en $A_i$. Después del paso se elige como $L_i$ cualquier subconjunto de $A_i\cup\{v_i\}$ de tamaño a lo sumo dos. Así, incluso se puede guardar un progenitor recuperable que no se haya usado en ese paso. Se pueden cambiar los lados de cualquier par guardado sin coste.

Este es un modelo para recorridos que acceden a cada progenitor por conservación en uno de dos lugares o por recuperación con el peso anterior. No pretende ser condición necesaria para una pila de ventanas. Por ejemplo, aquí no se permite recuperar un progenitor pesado desplazando un obstáculo más liviano ni repartir la base en varios intervalos.

**Observación.** Si en varios pasos consecutivos el peso anterior es siempre menor que $H$, un vértice de peso al menos $H$ ya emitido antes del tramo y usado como progenitor en su último paso debe estar guardado desde antes del primer paso y hasta antes del último. En efecto, si falta una vez, no lo devuelve el peso anterior ni puede emitirse de nuevo. En particular, durante un tramo en que también todos los emitidos pesan menos que $H$, el conjunto guardado por encima o a la altura de ese umbral solo puede decrecer.

## 2. Obstrucción

**Proposición.** Hay árboles ponderados que no admiten ningún orden en el modelo, incluso con elección libre de la raíz. Basta usar cuatro pesos distintos.

**Prueba.** Tomemos $d\ge10$. Hay un vértice $R$, con $d$ vecinos de tipo $C$. Cada $C$ lleva $d$ vértices de tipo $G$, y cada $G$ lleva cuatro hojas de tipo $S$. Pedimos estrictamente
$$
 w(R)>w(C)>w(G)>w(S)
$$
para cualesquiera elecciones de los vértices de los tipos indicados. Las letras nombran los tipos con referencia al dibujo desde $R$, aun si la raíz del recorrido es otra.

Tras la emisión de $R$ quedan intactas por lo menos $d-1$ de sus ramas. En efecto, a lo sumo una contiene la raíz elegida. Además toda emisión posterior a $R$ tiene por progenitor a su vecino de nivel anterior en el dibujo. Las únicas aristas de dirección contraria están en el camino de la raíz elegida a $R$, ya emitido. En particular queda un último $C$ posterior a $R$, cuyo progenitor es $R$.

**Entre $R$ y el último $C$.** Consideremos los tramos de letras $G,S$ entre emisiones consecutivas de tipo $R,C$, contando desde $R$. Hay a lo sumo $d$ tramos, incluso si contamos los vacíos. Desde después de cualquiera de sus letras hasta el último $C$ se necesita conservar a $R$, pues su peso es estrictamente mayor que todos los pesos anteriores que quedarán para esos pasos. En el primer paso inmediatamente después de $R$ se permite todavía su propio peso como peso anterior.

Antes de la última $G$ de un tramo no hay dos $S$ consecutivas. De haberlas, justo antes de la segunda $S$ se necesita guardar a $R$, al progenitor $C$ de la última $G$ del tramo y al progenitor $G$ de la segunda $S$. En efecto, ese $C$ ya está emitido y todos los pesos anteriores desde la segunda $S$ hasta la última $G$ son de tipo $G,S$. El paso de la segunda $S$ tiene peso anterior de tipo $S$. Harían falta tres lugares. Por tanto hasta la última $G$ hay a lo sumo tantas $S$ como $G$, asociando cada $S$ a la $G$ inmediatamente siguiente.

La cola de $S$ que resta en el tramo, o el tramo entero si no hay $G$, tiene longitud a lo sumo cinco. Tras la primera $S$ solo queda un lugar junto a $R$ para un progenitor $G$, y los pesos anteriores de tipo $S$ ya no permiten recuperarlo ni cambiarlo por otro. Cada $G$ tiene a lo sumo cuatro hojas. De este modo entre $R$ y el último $C$ aparecen a lo sumo $d^2+5d$ hojas.

**Después del último $C$.** Quedan únicamente letras $G,S$. El primer paso puede usar como peso anterior el del último $C$. Después, los únicos $C$ disponibles son a lo sumo dos guardados en ese paso. Por tanto quedan en total a lo sumo $1+2d$ letras $G$. En cada racha de $S$ se permite la primera sin condición adicional y para las demás hay a lo sumo dos $G$ guardados, con cuatro hojas cada uno. Hay a lo sumo $2d+2$ rachas de longitud a lo sumo nueve.

Comparando el número de hojas en las ramas intactas con los dos recuentos obtenemos
$$
 4d(d-1)\le d^2+5d+9(2d+2).
$$
La diferencia del miembro izquierdo menos el derecho es $3d^2-27d-18>0$ para $d\ge10$. Contradicción. $\square$

## 3. Alcance

Se puede marcar cada arista del árbol con un punto distinto de una base uniforme y tomar únicamente las ternas correspondientes como rectas no ordinarias. La unicidad de la recta de cada par da un matroide simple de rango tres. Se puede escoger todo peso de centro tan grande como se quiera respecto de las marcas, sin cambiar las desigualdades de §2. El obstáculo es del modelo de acceso a progenitores, independientemente de los pesos de las marcas. La proposición no descarta un orden que use otras transformaciones de palabras, ni da un contraejemplo a la O-sucesión pura.

[Revisión independiente](REVISION_PAQUETES_MOVILES.md).
