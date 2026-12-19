# Revisión de Centros de pesos propios sobre una clase y aristas sin restricción de grafo

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md) por argumentos a mano y sin leer programas de los autores.

## Ronda 1. Alcance y zonas

Tomo $Q,T$ como una partición de los puntos, con los pesos y las restricciones sobre rectas del enunciado. El grafo de centros es simple. Un centro y un punto de $Q$ no pueden usarse juntos en dos aristas diferentes porque determinarían una recta mixta con al menos cuatro puntos. Tampoco puede usar ese par una terna de un solo centro. Se deducen los límites $h,d\le n$ y la disponibilidad de los bloques en cada fila. Que una marca vuelva a aparecer en una arista no incidente es irrelevante porque sus letras tienen el mismo peso y no es preciso conservar su orden entre filas.

Para un corte antiguo de masa $u$, si $u$ ya es corte de destino, sirve directamente. En otro caso queda dentro de un bloque nuevo de extremos $s,t$ y falla exactamente si $s<u<t-W$. Los extremos de la ventana son válidos. El argumento sirve para pesos normalizados no enteros. En la fila nueva toda letra de centro pesa a lo sumo $W$ por el orden y porque el último centro nunca entra en una palabra. Las parejas de unidades no superan $W$ y los únicos bloques que necesitan atención tienen masa $b+1$ con $b\le W$. La zona es abierta y de longitud a lo sumo uno.

## Ronda 2. La posición de la letra entrante

Señalé en la primera versión un caso que requería separar $p=g$. Si $g$ ocupa en el orden auxiliar una posición anterior a otro centro ya presente, un corte antiguo puede superar en masa de centros el prefijo $P$ anterior a $p=g$ sin incluir a $p$. Incluso el primer centro que hace superar $P$ puede ser más liviano que $p$. Revisé la corrección del §2 y el cambio correspondiente del §3.

Supuesto que $g$ no precede a $p$, todo centro de ese prefijo de masa $P$ estaba en la palabra vieja. Los prefijos de centros son comparables por inclusión. Si $P'=P$, la distancia del corte al comienzo nuevo es un entero y no entra en un intervalo abierto de longitud a lo sumo uno que parte de ahí. Si $P'<P$, falta un centro de peso al menos $L$ y $c'-c\le L$ basta para quedar antes o en el comienzo. Para $P'>P$ hay dos casos.

- Si $p\ne g$, se incluye a $p$ y $P'-P\ge b$. De $c+1-c'\le W$ resulta $P'+c'\ge P+c+b+1-W$.
- Si $p=g$, se incluye algún centro posterior a su posición, con $P'-P\ge L$. Como $b=W$, la desigualdad necesaria la da $c+1-c'\le L$.

En orden cronológico el segundo caso es imposible porque el centro entrante es el último. Si $P'<P$ aún no se alcanzó la cola de unidades no adheridas y $c'\le h$. Si $P'>P$, se tiene $c+1\le h$ por la adherencia del propio bloque en destino. Esto verifica la primera cota, también en el empate $L=h$.

Para $g$ antes de $p$ se puede invertir solo a efectos de analizar ese bloque. Si las masas totales son $T,T+W$, la distancia entre los cortes invertidos es $W$ menos la distancia anterior. Con ello una zona prohibida se refleja en la zona prohibida correspondiente. No se requiere una orientación común a las distintas comprobaciones.

## Ronda 3. Discrepancia de una fila y de sus complementos

La desigualdad uniforme para $U_a(x)$ vale también en el límite izquierdo. Tras invertir, la cuenta en $1-x$ es $n-U_a(x^-)$, lo que mantiene la misma cota. La unidad del bloque de $p$ da exactamente un salto en $x$ en el destino. Así $c\ge nx-E$ y $c+1\le nx+E$. Cuando $P'<P$ el prefijo antiguo acaba antes de $x$ y cuando $P'>P$ lo ha rebasado, también con $p=g$ en la versión corregida. Se obtienen $c'-c\le2E$ y $c+1-c'\le2E$ en los respectivos casos. Esto basta en todas las ramas.

Las unidades no adheridas se pueden colocar por puntos medios. En la escala de masa $n-k$ la cuenta acumulada difiere de la abscisa a lo sumo en la mitad del bloque en curso. En un punto medio sirven ambos límites y cada bloque pesa a lo sumo dos. La cota uno incluye todo el intervalo, aun si hay un único bloque. Si $k=n$ el error de esta parte es cero y no se divide por cero.

## Ronda 4. Probabilidades y conjuntos de dependencia

Con $h\ge1$ se tiene $d\ge1$. Los sucesos de la malla solo dependen de las posiciones de los elementos de $F_a$, sin incluir posiciones de centros sueltos. Los sucesos de filas disjuntas de $F_a$ son conjuntamente independientes del de $a$ por depender de variables ajenas a él. Para $k=|F_a|$ hay a lo sumo $k(d-1)\le D$ vecinos, incluso si se repiten conjuntos completos en filas distintas. Las coincidencias con puntos medios o entre centros tienen probabilidad cero y se excluyen después de obtener una probabilidad positiva.

Para una indicadora de media $x$, la derivada segunda del logaritmo generador centrado es la varianza de una Bernoulli bajo el cambio exponencial de probabilidades. La cota $1/4$ integrada dos veces da $\lambda^2/8$ para ambos signos de $\lambda$. Con $k>0$, la elección $4t/k$ da exponente $-2t^2/k$ en ambas colas. Sumando las $h+1$ posiciones, la cota es $2(h+1)e^{-2t^2/h}=1/(4(D+1))$. Para $k=0$ el suceso es imposible.

La inducción del lema local multiplica a lo sumo $D$ probabilidades de evitar vecinos con condicionamientos más cortos. Su producto es al menos $1-D/(2(D+1))\ge1/2$. Si no hay vecinos la independencia da directamente la cota, caso que incluye $D=0$. La inducción asegura positividad de cada denominador. Entre puntos consecutivos de la malla el error adicional no supera $k/h\le1$. Con los puntos medios, $E=t+2$, luego $2E=4+\sqrt{2h\log(8(h+1)(1+h(d-1)))}$.

## Ronda 5. Entrada y extremos

Con $h=0$ no hay bloque pesado y basta $W\ge2$ para cada transición. Si hay un solo centro no hay transición. Una base de rango menor que tres usa el ideal vacío. En la de rango tres, para $i+j\le n-3$ el primer corte estrictamente mayor que $i$ está a lo sumo en $i+2\le n-j-1$, de modo que cubre la coordenada $j$. La dilatación por $w$ mantiene estas inclusiones y las ventanas se interpretan de nuevo en los pesos enteros originales. Las masas de rayos en cada fila son exactamente las de la geometría dada.

**Dictamen favorable tras la corrección de $g=p$.** No encontré otra objeción ni una dependencia oculta del número de centros.
