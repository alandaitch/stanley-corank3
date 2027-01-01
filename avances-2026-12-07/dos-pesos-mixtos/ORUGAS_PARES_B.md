# Orugas con tamaños pares y exceso de la clase pesada

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Alcance

**Teorema.** En [Orugas pares](ORUGAS_PARES.md), si $b>c$ son pares positivos se admiten todos los perfiles, incluidas las filas saturadas. Se mantienen las hipótesis sobre pesos, rectas y componentes.

Tomamos $c=2n$ y separamos $(b-c-2)/2$ parejas $L$ en la cola fija a la derecha, exterior a los centros. Quedan $2n+2,2n$ letras activas. El índice inferior $k$ se calcula con los tamaños originales. Si $k=2n$ ya se probó el resultado por [Orugas pares, §5](ORUGAS_PARES.md). Suponemos en adelante $k<2n$.

## 2. Listas

Tomamos las palabras $R_j,A_j,N_j$ de Orugas pares, §2. En la última fila inferior se usa $R_k L$. Los aislados de índice par usan $N_j L$. Para una reserva inicial de marca $C$ se usa $A_j L$, donde $j\le2n-1$ porque queda una $C$ fuera de las mixtas. Para la marca $B$ la reserva es final y se usa

$$
 D_j=X^j\begin{cases}
 B(SL)^vB & j\text{ par},\\
 C(LS)^vLB & j\text{ impar},
 \end{cases}
 \qquad v=n-\lceil j/2\rceil,\qquad 0\le j\le2n .
$$

Si $j$ es par, en $D_j$ las $2n+2-j$ letras $B$ fuera de las mixtas dan una reserva, una individual y $v$ parejas. Las $2n-j$ letras $C$ dan $v$ parejas. Si $j$ es impar, las letras $B$ restantes dan la reserva y $v+1$ parejas, y las $C$ una individual y $v$ parejas. Se consiguen todas las puras permitidas. Se incluyen $D_{2n}=X^{2n}BB$ y $D_{2n-1}=X^{2n-1}CLB$. Las otras listas conservan sus inventarios al añadir $L$. El contacto de la eventual $C$ suelta de $R_k$ con $X$ para $k>0$ también se conserva.

## 3. Dos patrones

Usamos la longitud $m$ y el exceso $z$ de letras $B$ sobre letras $C$ como en Orugas pares, §3. Sea $d=4n$. Hasta la longitud $d$ inclusive tomamos estos valores por residuos.

$$
\begin{array}{c|rrrr}
 m\bmod 4&0&1&2&3\\\hline
 f(m)&0&-1&-2&-1\\
 g(m)&0&1&0&-1
\end{array}
$$

En $d+1,d+2$ ambas filas dan 1 y 2, respectivamente. Las palabras $R_j L,A_j L$ siguen $f$ hasta su final. Las $D_j$ siguen $g$. En efecto las $X$ dejan valor cero en cada longitud par. Si $j$ es par, la $B$ siguiente deja 1 en longitud $1\bmod4$ y desde allí cada copia de $SL$ recorre $0,-1,0,1$. Si $j$ es impar, la $C$ deja $-1$ en longitud $3\bmod4$ y cada copia de $LS$ recorre $0,1,0,-1$. El $L$ antes de la reserva vuelve a 1 en longitud $d+1$. En ambos casos la $B$ final da 2.

Entre palabras del mismo patrón de igual longitud se admiten los dos signos porque cada patrón tiene pasos de valor absoluto uno. Para el cambio de patrón se tiene

$$g(m)-f(m)\in\{0,2\},\qquad |g(m+1)-f(m)|=1.$$

Por tanto vale signo positivo de $f$ hacia $g$ y negativo al volver. Se usa la misma longitud si existe y en su defecto la vecina en el sentido del signo. La entrada desde $R_k L$, que tiene una letra menos, admite positivo hacia ambos.

Los aislados de índice par reciben la entrada y se ordenan por índice creciente con empates admitidos, como en Orugas pares. Se copia la última $L$, en la entrada con ventaja $\beta$ y entre aislados con signo positivo. La salida desde $N_j L$ hacia $A_i L$ acepta negativo por la misma referencia. Para salir hacia $D_i$ con positivo, hasta $d$ se tiene exceso cero en los múltiplos de cuatro, cero o $-2$ en las otras longitudes pares y $-1$ en las impares abiertas. En longitudes $d+1,d+2$ se tiene 1 y 2. A igual longitud el valor de $g$ es idéntico o dos unidades mayor. En la longitud siguiente difiere en uno del exceso original. Así se cumple el signo pedido.

## 4. Aplicación a las orugas

Los aislados impares disponen de ambas marcas y se colocan después de los pares. Se recorren luego las componentes con la regla de [Orugas impares, §§3 y 4](ORUGAS_IMPARES.md). Cada raíz elige la reserva de sus salidas y cada hijo la de la arista entrante. Se inserta a la izquierda para pagar por $C$ y a la derecha para pagar por $B$. La ventana negativa o positiva respectiva está disponible desde cualquiera de las dos reservas anteriores. Durante las filas de los restantes hijos se mantiene el progenitor junto a la reserva y se hacen las inserciones por fuera de él.

En el cambio de progenitor, a la izquierda basta que la masa inicial sea al menos $\gamma$. A la derecha el último bloque antiguo es $B$ o $L$ y pesa al menos $\beta$ incluso tras las aperturas. Se conservan así los cierres cuando cambia la marca. El descenso de la base, las aperturas de la cola, los pagos y la realización de la serie y pureza son los de Orugas pares. $\square$

El [control complementario](control_orugas_pares_b.py) y su [registro](control_orugas_pares_b.log) comprueban 268 comparaciones locales para $n=1,2$. El argumento por residuos no tiene cota de tamaño.


[Revisión independiente](REVISION_ORUGAS_DESIGUALES.md).
