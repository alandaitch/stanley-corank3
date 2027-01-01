# Orugas con marcas libres e igualdad impar de tamaños

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

En el marco de [Orugas impares](ORUGAS_IMPARES.md), suponemos $b=c=2n+1$, con $n\ge0$. Así el matroide es simple de rango tres, toda recta de al menos cuatro puntos está en $C$, no hay ternas de tres centros y los pesos de los centros son al menos $\beta\ge\gamma$, pesos de $B,C$. El grafo de centros tiene por componentes aislados y orugas. Una oruga consiste en un camino con cualquier número de hojas adicionales unidas a vértices del camino. Se permite un camino con un solo vértice.

**Teorema.** Se admiten todas las marcas de la geometría en las aristas. En particular un mismo progenitor puede emitir a la vez las dos marcas en cualquier número de aristas. El vector $h$ del dual de la expansión es una O-sucesión pura.

La diferencia con Orugas impares es que allí todas las salidas de un vértice debían tener la misma marca. Conservamos la elección de una orientación del camino de cada oruga y dirigimos hacia fuera las aristas restantes. Llamamos hojas a los hijos sin hijos propios. Cada progenitor tendrá a lo sumo un hijo interior, es decir, uno con hijos propios. En principio recorremos la oruga como en la referencia, con las hojas de cada progenitor antes de su hijo interior cuando exista. En §5 se intercambia el orden en un caso concreto.

## 2. Comparar dos hijos con marcas distintas

Conservamos las ventanas y los signos de [Estrellas, §2](ESTRELLAS.md). Al llegar al primer hijo se inserta al progenitor en el borde de la reserva, a izquierda para signo $-$ y a derecha para signo $+$. El primer o último bloque antiguo, según el lado, debe pesar al menos la reserva. Para pasar de un hijo a otro mantenemos al progenitor en el mismo borde. Podemos insertar al centro de la fila vieja por el lado necesario, por fuera del progenitor si coinciden en lado.

Cuando ambas reservas están a izquierda, en el paso $C\to B$ basta una comparación local de signo $+$, y para $B\to C$ basta una de signo $-$. En efecto en las dos palabras se ha perdido el corte de origen de la parte inferior al fusionar al progenitor. Con signo $+$ ningún corte positivo lo necesita. Con signo $-$ un corte de masa $t$ que lo necesitara tendría $t\le\beta$. En el paso $B\to C$ ese corte tiene $t\ge\beta$ porque ya incluye la reserva antigua. Se puede usar la primera reserva nueva de masa $\gamma$, lo que da diferencia local en $[-\beta,0]$. Al insertar por la izquierda se agrega el peso del centro que pasa, de modo que la ventana global es válida. En ambos casos los cortes exteriores siguen disponibles, incluido el borde exterior de la pareja, con avance cero o el peso insertado. Si ambas reservas están a derecha rigen los signos opuestos por inversión.

## 3. Dos patrones y cuatro reservas

Usamos $X=[BC],L=[BB],S=[CC]$ y el exceso $z$ del número de letras $B$ sobre las $C$ en un corte de longitud $m$. El índice $j$ cuenta las ternas de la fila con una letra de cada color inferior. Para las reservas siempre $0\le j\le2n$. Ponemos
$$
 W=X^j,\qquad h=n-\lceil j/2\rceil,\qquad U=(LS)^h .
$$
Los patrones son los siguientes, con valor inicial 0.
$$
\begin{array}{c|rrrr}
m\bmod4&0&1&2&3\\\hline
f&0&-1&0&1\\
K&2&1&0&1
\end{array}
$$
Ambos dan valor 0 al final en longitud $4n+2$. Dentro de cada patrón se admiten ambos signos. De $f$ hacia $K$ se admite $+$ y de $K$ hacia $f$ se admite $-$. En efecto a igual longitud $K-f$ vale 0 o 2. Se tiene $|K(m+1)-f(m)|=1$ para $0\le m<4n+2$. Si falta un corte se usa el vecino en el sentido del signo, por [Marcas impares, §3](MARCAS_IMPARES.md).

La tabla indica el patrón, la letra de reserva y su lado. Las dos primeras filas son las de Marcas impares en igualdad de tamaños.

| Patrón, reserva y lado | $j$ par | $j$ impar |
|---|---|---|
| $f$, $C$ izquierda | $C U B W$ | $C U L C W$ |
| $f$, $B$ derecha | $W C U B$ | $W B S U B$ |
| $K$, $B$ izquierda | $B W C U$ | $B W B S U$ |
| $K$, $C$ derecha, solo interior $CC$ | $BC(LS)^{h-1}LC W C$ | $X U L C X^{j-1}C$ |

En la última fila $CC$ significa que hay una arista de entrada y otra de salida de marca $C$. Puede haber además salidas de marca $B$. Por las dos incidencias hay al menos dos letras $C$ libres, distintas por unicidad de la recta del centro con una marca. Para $j$ par hay al menos tres por paridad, y $h\ge1$. Así las palabras tienen el inventario correcto, incluso en esta fila. En las otras tres hay las máximas puras tras reservar una letra. En la última se tienen las máximas tras dejar disponibles las dos marcas incidentes de color $C$. Se abren todas las puras sobrantes para alcanzar las demandas reales. Para $n=0$ la última fila es imposible.

Para verificar $K$ en la tercera fila, la primera $B$ y $W$ dejan valor $1$ en longitudes impares. En índice par se continúa con $C$ hasta el residuo 2 con valor 0. En índice impar el tramo $BS$ recorre $2,1,0$ y termina en el mismo residuo 2. Desde allí $LS$ recorre $1,2,1,0$ en los residuos $3,0,1,2$. En la cuarta fila tras $BC$ o $X$ se está en longitud 2 con valor 0. Las copias de $LS$ y el segmento $LC$ siguen la misma regla. Las mixtas finales en longitudes impares vuelven a dar valor $1$ y la última $C$ cierra en 0.

## 4. Elección de los lados

Un emisor de patrón $f$ acaba en un bloque de peso al menos $\beta$. En la primera fila de la tabla acaba en $X$ o $B$, en la segunda en $B$. Un emisor de patrón $K$ empieza en un bloque de peso al menos $\beta$, que es $B$ o $X$. Consideramos abierta la pareja de entrada del emisor con su propio progenitor al preparar esta nueva comparación. Si todos los hijos se pagan a izquierda, usamos la primera y tercera filas de la tabla. Un hijo $C$ recibe con $-$ desde $f$ o $K$, un hijo $B$ recibe con $+$ desde $f$ y con cualquier signo desde $K$. En particular para cualquier cambio entre hermanos a izquierda están disponibles los signos del §2.

- Desde $K$ se paga siempre a izquierda. La entrada al primer hijo se hace con $-$ hacia cualquiera de sus dos patrones. Las hojas pueden ordenarse libremente.
- Desde $f$, si podemos poner primero a un hijo $C$, lo hacemos y pagamos toda la lista a izquierda. La entrada a ese hijo se hace con $-$. Se puede hacer cuando hay una hoja $C$ o cuando el único hijo es un interior de marca entrante $C$.
- Desde $f$, si todos los hijos reciben $B$, los pagamos a derecha con la segunda fila de la tabla. Se usa $+$.
- Solo resta que desde $f$ haya hojas $B$ y un único hijo de entrada $C$, el interior. Pagamos las hojas $B$ a derecha con $+$ y seguimos a derecha hacia el hijo interior. Si ese hijo tiene alguna salida $C$, usamos la última fila de la tabla y el signo $+$, autorizado para el cambio $B\to C$ por §2.

Queda por considerar en el último caso que el interior de entrada $C$ solo tenga salidas de marca $B$.

## 5. Un hijo que espera al otro lado

En este último caso llamemos $x$ al progenitor y $y$ a su único hijo interior. El centro $x$ debe pagar por $B$ con sus hojas y por $C$ con $y$. Todas las salidas de $y$ están marcadas por $B$. Cambiamos el orden de los hijos de $x$.

1. Primero emitimos a $y$. En su fila pagamos a $x$ con reserva $C$ a izquierda y patrón $f$. Se llega con $-$.
2. A continuación emitimos todas las hojas de $x$. Pagamos a $x$ con reserva $B$ a izquierda y patrón $K$. Para entrar a la primera hoja usamos $+$, por lo que la letra de $y$ se coloca a **derecha**, inmediatamente junto a la parte activa. La comparación es válida por §§2–3. Entre las hojas siguientes usamos $-$, insertando a izquierda por fuera de $x$. Por tanto $y$ sigue tocando el borde derecho de la parte activa y queda individual.
3. Al pasar de la última hoja de $x$ al primer hijo de $y$ abrimos el pago anterior por $x$. El peso $w$ que se inserta es el de esa última hoja. La insertamos a izquierda y se usa el signo $-$ de $K$ a $f$. Pagamos a $y$ con reserva $B$ **a derecha**.

Verifiquemos este tercer paso con el cierre. Sea $M$ la masa de la parte activa. El único corte de la llegada que el cierre elimina es $M$ en coordenadas locales. Si un corte antiguo $t$ lo usaba en la comparación de signo $-$, se tenía $M\le t\le M$, luego $t=M$. En ese caso usamos $M-\beta$, disponible al principio de la reserva nueva, con avance global $w-\beta\in[0,w]$. El corte exterior tras la letra de $y$ se sirve tras la pareja nueva, sumando $w$. Los cortes en las listas de centros se conservan o avanzan en $w$. Por tanto no se exige ninguna relación entre el peso de $y$ y el de la última hoja.

Todos los demás hijos de $y$ siguen con la reserva $B$ a derecha y el patrón $f$. Si uno de ellos es interior se ubica al final como en el recorrido habitual. No se produce un segundo caso pendiente durante esta modificación, pues solo se adelanta a $y$ y las filas que median entre él y su primer hijo son hojas de $x$. Ninguna hoja de $x$ es vecina de $y$. Así cada pago de la modificación sigue correspondiendo a su única arista con un centro anterior.

## 6. Enlaces y conclusión

Comenzamos con los aislados que carezcan de sueltas por la regla del grupo 2 de Orugas impares, §3. Las demás raíces, incluidos los otros aislados, toman una palabra de patrón $f$ con reserva de cualquier color disponible. La reserva no se paga. Cada raíz con aristas dispone al menos de una de esas letras por la unicidad de la recta que le corresponde.

La última fila inferior entra a la primera raíz de patrón $f$ o a la lista inicial de aislados sin sueltas tal como en la referencia. De una componente con aristas a la siguiente raíz se usa $-$ desde $K$ o cualquier signo desde $f$. Al no pagar arista en la raíz se abre el cierre anterior.

Todos los pasos son ventanas para la pila de rayos reales. Al cambiar de marca dentro de una lista se usa la pareja que prescribe la geometría de cada nueva fila. La lista solo exige que el mismo progenitor permanezca en el borde. La modificación del §5 tampoco cambia el número de aristas pagadas, y las ternas con un solo centro conservan sus masas mediante los inventarios de la tabla. La entrada, la proyección y la cuenta de serie y pureza de Orugas impares dan la conclusión. $\square$

[Revisión independiente](REVISION_ORUGAS_MARCAS_LIBRES.md).
