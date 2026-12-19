# Marcas libres con exceso impar del lado liviano en orugas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** En [Orugas con marcas libres](ORUGAS_MARCAS_LIBRES.md), en adelante ML, se admite también $b<c$ si ambos tamaños son impares. No se restringen las ternas por centro ni las marcas de cada progenitor.

Ponemos $b=2n+1$ y retiramos $(c-b-2)/2$ parejas $S$ en la cola derecha, por fuera de los centros. Usamos la entrada y los aislados de [Orugas impares](ORUGAS_IMPARES.md) para este exceso. Las clases activas tienen $2n+1,2n+3$ letras. Basta adaptar los dos patrones y las cuatro filas de ML, §3.

## 2. Palabras

Escribimos $W=X^j$ y $U=(LS)^h$ con $h=n-\lceil j/2\rceil$ para $0\le j\le 2n$. El índice $2n+1$ solo permite reserva $C$. Usamos los patrones siguientes en longitud $m>0$.
$$
\begin{array}{c|rrrr}
m\bmod4&0&1&2&3\\\hline
G&-2&-1&-2&-3\\
K&-2&-1&0&-1
\end{array}
$$
Hacemos una excepción en $K$, con $K(1)=1$. Ambos patrones empiezan en 0 para longitud cero y terminan en $-2$ en longitud $4n+4$. Tienen pasos de tamaño uno. Se tiene $K(m)-G(m)\in\{0,2\}$ y $|K(m+1)-G(m)|=1$ cuando están definidos. Así $G$ cumple el papel de $f$ en ML.

Con $j\le 2n$ usamos la tabla siguiente.

| Patrón, reserva y lado | $j$ par | $j$ impar |
|---|---|---|
| $G$, $C$ izquierda | $C S U B W$ | $C S U L C W$ |
| $G$, $B$ derecha | $S W C U B$ | $S W B S U B$ |
| $K$, $B$ izquierda | $B S W C U$ | $B S W B S U$ |
| $K$, $C$ derecha, solo interior $CC$ | $B C S (LS)^{h-1} L C W C$ si $h>0$, $BCC W C$ si $h=0$ | $X(SL)^{h+1} C X^{j-1} C$ |

Para $j=2n+1$ se usa $CC X^j$ en la primera fila y $XC X^{j-1}C$ en la última. En la última, como en ML, el interior $CC$ tiene al menos una entrada y una salida de marca $C$. No se excluyen otras salidas de marca $B$.

Las primeras dos filas son las de Orugas impares. En la tercera se parte de $BS$ y se llega a $-1$ en longitud 3. Las mixtas mantienen $-1$ en longitudes impares. Con índice par, $C$ termina en residuo 0 y valor $-2$. Con impar, $BS$ recorre $0,-1,-2$ desde residuo 1. Las copias finales de $LS$ recorren $-1,0,-1,-2$. En la cuarta fila para $j$ par y $h>0$, $BCS$ llega a $-2$ en longitud 4. Tras las copias de $LS$, el bloque $LC$ llega a $-1$ en residuo 3, como también ocurre tras $BCC$ para $h=0$. En índice impar, tras $X$ y las copias de $SL$ se tiene 0 en residuo 2. La primera $C$ individual lleva a $-1$ en residuo 3. En todos los casos las mixtas que quedan conservan $-1$ y la última $C$ da $-2$.

Los inventarios se verifican por suma. Además de la reserva y de las mixtas, las tres primeras filas tienen las máximas puras. La cuarta usa tres $C$ individuales con índice par y dos con impar, que existen por las dos incidencias y la paridad. La disponibilidad se conserva aunque originalmente se hubiese previsto abrir una pareja en la cola, pues podemos dejar cerrada una más allí y abrirla en la parte activa. Se abren todas las puras sobrantes.

## 3. Cierres

En las filas $G$ el último bloque es $B$ o $X$, y en las filas $K$ el primero es $B$ o $X$. Así se aplican los mismos cierres de ML, §§2–5, incluso cuando se adelanta a un hijo interior y se lo deja esperando a la derecha mientras se pagan otras aristas a izquierda. En ese caso la letra que espera queda tocando la parte activa, por dentro de la cola.

Las filas iniciales de aislados sin sueltas y la entrada inferior son las de Orugas impares. Tras ellas se empieza cada componente con una raíz de patrón $G$. Al pasar de una componente a la siguiente se abre el pago anterior y se usa el signo negativo desde $K$ o cualquiera desde $G$. La cola tiene masa fija. Sus cortes internos mantienen la ventana por apertura o cierre de puras como en la referencia. No hay cambio en la proyección ni en la cuenta de serie y pureza. $\square$

[Revisión independiente](REVISION_ORUGAS_LIBRES_C.md).
