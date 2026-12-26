# La cota de traslados es exacta en las copias disjuntas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y orden intercalado

**Proposición.** En la unión disjunta de $n$ copias de [Tres bandas, §4](TRES_BANDAS.md), el mínimo de puntos que hay que suprimir de un orden con pila para recuperar el orden creciente de bandas es exactamente $\lceil n/2\rceil$. Se toma el mínimo sobre todos los órdenes con pila. El resultado vale también con los pesos distintos de esa nota. Tanto la cota inferior como las pilas explícitas de esta prueba son a mano.

Usamos un complemento del [Lema U de Dos núcleos](DOS_NUCLEOS.md). Sean $P,Q$ disjuntos, sin ninguna recta de tres o más puntos entre ambos. Supongamos que $P$ sin $f$ admite pila en un orden $\pi$, y que $Q$ admite pila en un orden que empieza por $z$. Denotemos por $D$ la masa de $P$ sin $f$. Si $w_z\ge D$, entonces hay pila en el orden
$$
 \pi,\quad z,\quad f,\quad Q\setminus\{z\}\text{ en su orden}.
$$
No se exige que $\pi,f$ tenga pila en $P$. Basta incluso que $w_z$ sea al menos el mayor peso de un bloque de la fila de $f$ sobre $P$ sin $f$.

*Prueba.* En la fila de $z$ se usan sueltas, abriendo la última disposición de $\pi$ y agregando al final el último centro de $\pi$. Así se conservan los cortes. En la fila de $f$ se ponen los bloques del resto de $P$ en cualquier orden y después la suelta $z$. Para cualquier corte de la fila de $z$, de masa entre cero y $D$, se usa el primer corte que lo alcanza dentro de los bloques de $P$. El exceso no supera el peso máximo de esos bloques.

En las siguientes filas se anteponen todos los puntos de $P$ como sueltas a cada disposición de la pila dada de $Q$. Se usa el orden de los bloques de la fila de $f$ abiertos, seguido de $f$. En el primer paso quedan todos los cortes hasta $D$ y el final gana $w_f$. En los posteriores se conservan los cortes de las sueltas iniciales y se aplican las ventanas de $Q$ con origen trasladado. No hay fusiones entre los dos conjuntos. Si alguna lista es vacía, solo se usan las partes no vacías de la construcción. $\square$

## 2. Dos pilas de una copia

Dividimos, si corresponde, los pesos de una copia por el factor de escala. Para el caso de pesos distintos dividimos además por dos. Así sirven en ambos casos los pesos de [Tres bandas, §1](TRES_BANDAS.md) con el del punto 0 aumentado en $\varepsilon=0$ o $\varepsilon=1/2$. Las ventanas se conservan al multiplicar todos los pesos por un mismo factor positivo.

La columna izquierda da la pila sin 4. La derecha da la pila de la copia entera, empezando por 4. Dentro de cada bloque se escriben juntos los nombres. En la columna izquierda se omite la primera fila.

| Centro | Sin 4 | Con 4 inicial |
|---|---|---|
| 4 | — | vacía |
| 5 | vacía | 4 |
| 3 | 5 | 45 |
| 0 | 3 5 | 3 5 4 |
| 1 | 0 3 5 | 0 3 5 4 |
| 2 | 01 3 5 | 01 3 5 4 |
| 6 | 03 15 2 | 03 15 24 |
| 7 | 05 6 1 23 | 05 6 23 14 |
| 8 | 13 0 25 67 | 13 25 67 04 |

Se leen los bloques en las doce ternas del ejemplo. Para los cortes extremos usamos los dos extremos, tomando el inicial si había un único corte. Para los interiores hasta la fila de 2 inclusive como destino, se conservan los prefijos agregando la letra del centro anterior. Para los tres pasos restantes, los índices de bloque y los avances son los siguientes, en el orden de los cortes interiores antiguos. Escribimos $T=M^2$.

| Paso | Sin 4 | Avances | Con 4 inicial | Avances |
|---|---|---|---|---|
| $2\to6$ | 2,2 | $2M+1,M$ | 2,2,2 | $2M+1,M,0$ |
| $6\to7$ | 2,3 | $T+3M-1,T+2M-1$ | 2,3 | $T+3M-1,T+M$ |
| $7\to8$ | 1,2,3 | $1-\varepsilon,4M+1,3M+1$ | 1,2,3 | $1-\varepsilon,3M+1-\varepsilon,T-\varepsilon$ |

Cada cantidad está entre cero y el peso del centro anterior para $M\ge100$.

## 3. Emparejar las copias

Agrupamos las copias consecutivas de dos en dos, en orden creciente de escala. En cada par la menor es $P$ y la mayor es $Q$. Tomamos $f$ y $z$ iguales al punto 4 de sus respectivas copias. El peso de $z$ supera incluso la masa de todo $P$. Usamos la pila izquierda en $P$ sin $f$ y la derecha en $Q$.

El orden de §1 queda por bandas crecientes al suprimir únicamente $z$. En efecto quedan $5,3,0,1,2,6,7,8,4$ en la primera copia y $5,3,0,1,2,6,7,8$ en la segunda. Si sobra una copia suelta usamos su pila derecha y suprimimos su punto 4 del orden. Por el Lema U se concatenan todas las pilas de pares y la eventual pila sobrante. En total se suprimen $\lceil n/2\rceil$ puntos. La cota contraria es la de Tres bandas, §4. $\square$

[Revisión independiente](REVISION_COTA_BANDAS.md).
