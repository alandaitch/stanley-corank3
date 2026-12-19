# Orugas con dos clases del mismo tamaño par

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Resultado

Usamos las hipótesis de [Orugas impares](ORUGAS_IMPARES.md) salvo la paridad de las dos clases. En particular los centros pesan al menos $\beta\ge\gamma$, no hay ternas entre tres centros y las rectas de cuatro o más puntos están en $C$. En cada componente del grafo de centros se permite un camino dirigido con hojas adicionales salientes. Las aristas que salen de un mismo vértice tienen una marca común. Se admiten aislados. Escribimos $s$ para la cantidad de ternas $aBC$ en el centro $a$.

**Teorema.** Si $b=c=2n>0$, el vector $h$ del dual de la expansión es una O-sucesión pura. Para $b,c$ positivos pares distintos también basta que $s<2n=\min(b,c)$ en cada centro incidente en alguna arista. En los aislados se permite $s=2n$.

El caso de estrellas con dos tamaños pares ya está en [Marcas pares](MARCAS_PARES.md). Aquí se permiten cambios de marca a lo largo del camino. Para tamaños desiguales con una fila no aislada saturada se necesitaría otra justificación.

## 2. Palabras para la parte de tamaños iguales

Tomamos $2n=\min(b,c)$. Se separan **todas** las parejas del exceso en una cola fija, a la derecha y por fuera de los centros. La parte activa de las filas superiores tiene entonces $2n$ letras de cada color. Si hay alguna mixta superior se tiene $k<2n$ para el índice inferior calculado con los tamaños originales, por [EC, §5](MATCHING_EXTERIORES.md). Para $b=c$ se tiene esta misma cota sin la hipótesis sobre las mixtas. Se tratará aparte la posibilidad $k=2n$ con exceso de $B$.

Usamos $X=[BC]$, $L=[BB]$, $S=[CC]$. Para $0\le j<2n$ sea $t=n-1-\lfloor j/2\rfloor$ y pongamos

$$
\begin{aligned}
 R_j &=(SL)^t
 \begin{cases} SB & j\text{ par},\\ C & j\text{ impar}\end{cases}
 X^j,\\
 A_j &=C X^j
 \begin{cases} CL & j\text{ par},\\ B & j\text{ impar}\end{cases}
 (SL)^t .
\end{aligned}
$$

Sea $D_j$ la palabra que se obtiene de $A_j$ invirtiendo los bloques e intercambiando $B,C$ y $L,S$. Para $j$ par entre cero y $2n$ sea

$$N_j=X^j(SL)^{n-j/2}.$$

Usamos $R_k$ en la última fila de $B$. Tiene $2n-1,2n$ letras activas de $B,C$, las $k$ mixtas y las máximas puras restantes. Si queda una $C$ suelta con $k>0$ es la que precede a $X^k$ con $k$ impar. Los centros con reserva inicial $C$ usan $A_s$ y los de reserva final $B$ usan $D_s$. Al descontar la reserva y las mixtas resta exactamente una individual en cada palabra antes de las aperturas de puras. En $A_s$ es $C$ para $s$ par y $B$ para $s$ impar. En $D_s$ se invierten. Por tanto se alcanzan las máximas puras. Las palabras $N_s$ no reservan letra y usan solo parejas.

En un centro no aislado, el punto de la marca reservado no está disponible para sus ternas con dos puntos de base. Con tamaños iguales esto obliga a $s<2n$. Con tamaños distintos se ha pedido explícitamente. Un aislado con $s$ par puede usar $N_s$, incluso si hay letras sueltas en su perfil real, abriendo las puras sobrantes. Si $s$ es impar los dos tamaños dejan al menos una suelta por color y se le puede dar cualquiera de las dos reservas. El exceso separado consta de pares puros y no interviene en las mixtas. Al recuperar la cola se conservan las capacidades por paridad.

## 3. Un solo patrón de prefijos para las dos marcas

Como en [Marcas impares](MARCAS_IMPARES.md), medimos en un prefijo la longitud $m$ y el exceso $z$ del número de $B$ sobre el de $C$. El signo positivo permite a igual longitud un incremento de $z$ de 0 o 2, y con una letra más un cambio de $z$ de cualquiera de los dos signos y valor absoluto uno. En el signo negativo se admite a igual longitud 0 o $-2$ y se usa una letra menos en la otra opción. Las puras están abiertas en la partida y cerradas en la llegada.

En $R_j,A_j,D_j$ todos los cortes, abriendo las puras, siguen el patrón

$$
\begin{array}{c|rrrr}
 m\bmod 4&0&1&2&3\\ \hline
 f(m)&0&-1&-2&-1
\end{array}
$$

En efecto, $SL$ desde un múltiplo de cuatro recorre $-1,-2,-1,0$. Las $X$ se leen a partir de una longitud impar de valor $-1$ y dejan ese mismo valor en todas sus fronteras. En $A_j$ con $j$ par la última $X$ o la $C$ inicial termina en longitud $1\bmod4$, desde donde $CL$ recorre $-2,-1,0$. Con $j$ impar termina en $3\bmod4$ y $B$ devuelve el valor cero. En $R_j$ las letras tras los $SL$ dan el arranque impar señalado. Al invertir y permutar colores en $A_j$, el exceso de cada prefijo pasa a ser el exceso original en la longitud complementaria, y $f(4n-m)=f(m)$.

Como cada bloque tiene a lo sumo dos letras, al faltar en la llegada una longitud interior están disponibles las dos vecinas. El patrón varía de a una unidad. Se admiten así ambos signos entre cualesquiera palabras $A_j,D_j$, y el signo positivo de $R_k$ a cualquier palabra con reserva.

## 4. Aislados, camino y cierres

Empezamos con los aislados de índice par en orden no decreciente usando $N_s$. En estas palabras las fronteras cerradas son todas las longitudes pares. En los múltiplos de cuatro $z$ vale cero y en las congruentes con dos vale cero o $-2$. Las aperturas solo agregan valores $-1$ en longitudes impares. Para entrar desde $R_k$ con signo positivo se copian las longitudes pares y se aumenta en una cada impar. Para salir hacia cualquier $A_s,D_s$ con signo negativo se conserva la longitud si existe y si falta se usa la anterior. La diferencia a igual longitud es cero o $-2$, y al retroceder uno es $\pm1$. Al aumentar el índice entre dos $N$ se reemplazan una o más copias de $SL$ por $XX$, todas con signo positivo. Las copias iguales admiten ambos signos.

Siguen los demás aislados y las orugas con el orden de [Orugas impares, §§3 y 4](ORUGAS_IMPARES.md). Una raíz usa la reserva de sus salidas. Los demás vértices usan la de la arista entrante. Se insertan tras cada vértice del camino sus hojas y luego el siguiente vértice del camino, si lo hay. La primera inserción como progenitor se hace por la izquierda con signo negativo para $C$ y por la derecha con signo positivo para $B$. En las filas de los demás hijos se conserva la posición del progenitor, con las inserciones adicionales por fuera de él.

Cuando cambia la marca, el borde izquierdo siempre empieza con una masa al menos $\gamma$. En el borde derecho todas las palabras $A_j$ terminan en $L$ o $B$ y todas las $D_j$ en $B$. Aun abiertas las puras, el último bloque pesa al menos $\beta$. Por tanto se aplican los dos cierres de borde de la referencia. Liberar al progenitor anterior solo agrega cortes en la llegada. Los cortes de la cola fija se sirven con el avance completo de la ventana o por el comienzo de una pareja cerrada. El descenso y la proyección de [Exteriores con pesos propios, §5](EXTERIORES_PESOS.md) y la cuenta de Orugas impares dan la serie y pureza.

## 5. Excepción inferior sin mixtas superiores

Puede quedar $k=2n$ solo si $b>c$ y no hay ninguna mixta superior. En efecto $k\le b-1$ y EC da la otra cota en presencia de una mixta superior. Para $b\ge c+2$ y $c\ge4$, $k=c$ exigiría $H=\#BBC>(c-1)(b-c/2)$, imposible por

$$bc/2-(c-1)(b-c/2)\le (4-c)/2\le0.$$

Queda $c=2$ y $b\ge4$. Usamos cuatro $B$ y dos $C$ activas y dejamos el resto de las $B$ en parejas a la derecha. En la última fila inferior ponemos $XXB$ debajo de $LSL$. Al abrir las puras arriba se conserva el signo positivo. Ya con $LSL$ cerrado los cortes interiores inferiores, de masas $\beta+\gamma$ y $2\beta+2\gamma$, alcanzan $2\beta$ y $2\beta+2\gamma$. El final avanza $\beta$.

Los centros se insertan en la frontera entre $S$ y el último $L$. Un progenitor que paga por $C$ queda tocando la última $C$ a la izquierda del intervalo de centros y uno que paga por $B$ toca la primera $B$ a la derecha. Durante sus hijos se insertan los puntos adicionales fuera de esa pareja. Al cambiar de progenitor se libera el anterior y se inserta el nuevo en el extremo solicitado. El progenitor puede usar cualquiera de los dos extremos, pues su marca es constante durante sus hijos. La pareja pura del lado empleado se abre cuando se precisa la reserva, sin perder capacidad requerida por el centro de esa fila.

Para precisar las ventanas, se mantiene el orden de las letras antiguas. Un corte antiguo anterior al punto de inserción que quede tapado por una pareja nueva se sirve por el final de esa pareja. El corte posterior trasladado por el peso entrante se sirve, si queda tapado, por el comienzo de la pareja. En ambos casos la letra que se atraviesa es de la base o es el propio punto entrante. Un cierre que conserva al mismo progenitor ya existía, de modo que no tapa un corte antiguo. En la frontera de inserción se puede usar el extremo exterior de la pareja nueva. Es la regla del orden maestro de EC, §7 para una frontera fija. Así se pagan todas las aristas y se concluye también en este caso.


[Revisión independiente](REVISION_ORUGAS_PARES.md) con [registro de 700 comparaciones](rev_orugas_pares.log).
