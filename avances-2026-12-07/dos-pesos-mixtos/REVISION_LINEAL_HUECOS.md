# Revisión independiente del umbral lineal

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [LINEAL_HUECOS](LINEAL_HUECOS.md). Revisé a mano los cambios frente a [ESCALAS_HUECOS](ESCALAS_HUECOS.md), incluidas las dos reservas nuevas y la elección de costes después de conocer el ancho. La constante sigue siendo existencial.

## 1. Selección y ternas escasas

Hay una cantidad acotada de celdas en cada escala. La suma de los cortes $10^8 nS$ sobre todas las clases es $O(nL)=o(n^2)$. Las clases de coste relevante anteriores o iguales a la escala elegida superan en conjunto $n^2/4$, pues ya se descontó menos de $n^2/8$ de los $\binom n2$ pares. Con coste al menos $10^8nS$, alguna cadena de $t$ fijo cuesta al menos $5\cdot10^7 n$. Cada centro cuesta menos de $6S$. Quedan muchos más de $10^7 S$ centros tras retirar del orden de $n$ de coste y reservar del orden de $S$ centros, porque $S=o(n)$.

En la clase 2, si ningún intervalo de potencias de dos llegara a sus $25T_0$ centros, la serie geométrica limitaría la clase a $O(S)$ centros. La misma cuenta controla todos los intervalos superiores al elegido. Apartar los $25T_0$ centros y diferir los de intervalos mayores cuesta $O(S^2)=o(nS)$. Sigue sobrando una cadena de $t$ fijo del coste pedido. Su $t_*$ es menor que $2T_0$, luego $1\le g<6T_0$.

Como $25T_0<S/4$, cualquier prefijo considerado contiene la reserva entera. Si $b\le7T_0-1$, se tendría $\binom{b+1}2\le\binom{7T_0}2<25T_0^2$, menor que el aporte de la reserva. Así $b\ge7T_0>g$. Con $v=\sqrt{2q\bar t}\ge7T_0$, el entero $\lceil v+1\rceil$ ya cubre $q\bar t+g$. El siguiente $t$ es menor que $2T_0$, inferior al incremento de la suma triangular al subir $b$ en uno. Se conservan la variación acotada de $b$, la separación entre intervalos y el límite $t\le b/3$ de ESCALAS_HUECOS, §4. El estado de entrada de la tabla baja conserva $g$.

## 2. Un coste con vecinos a ambos lados

Los intervalos elegidos para fallos a la derecha son disjuntos incluso en sus extremos, porque cada centro siguiente se elige después del extremo derecho anterior. Al medir el segmento completo $[0,7S]$ se tiene $\sum r\le7S$. Contando multiplicidades quedan cubiertos menos de $7\cdot10^4S$ términos. Para fallos a la izquierda se usa $[-S,6S]$ y el mismo límite. No se cubren los $10^7S$ términos. El valor que queda satisface las dos desigualdades para todos los radios enteros simultáneamente.

Al retirar los dos extremos de $3S$ centros para el primer grupo, el resto sigue por encima del umbral de este lema. El valor $Y$ seleccionado está entre ambos extremos. Por eso se pueden equilibrar las desviaciones de los costes en el primer grupo. Hasta el momento de parar no se agota ninguno de los extremos. El error de su coste medio es menor que uno. Con $10\le\bar s-q\le12$ se mantiene $|p_0+m_0+1-Y|<2$ y se obtiene $5000<p_0\le\bar s/2+6$. Si $p_0^2\le n$, el gasto $p_0(p_0+1)/2$ cabe en $n$ y las demás correcciones cuestan $o(n)$.

## 3. Emparejamiento y cierre

Si $p_0^2>n$, tenemos $c=p_0-O(1)$ y $S=o(c^2)$. El radio $r=\lfloor c/100\rfloor$ satisface $1\le r\le S$. Aun si todas las posiciones que sirven en los dos lados coinciden en $Y$, con al menos $20c$ en cada lado se pueden elegir dos conjuntos disjuntos de $10c$. Al formar parejas por intervalos de $t$ se pierden a lo sumo $O(S/r+1)=o(c)$ centros de cada lado. Ambos lados alcanzan para los $c/2$ pasos. El signo de la elección mantiene el error acumulado en valor absoluto a lo sumo $2r$. Por tanto $|Y'-Y|<1$ y se conserva la elección de $m$ y la longitud omitida de ESCALAS_HUECOS.

En cada pareja basta $|t_j-t_k|\le r$ para acotar $|t_j+x_k-Y'|$ por $2r+1$. La carga equilibrada de la tabla baja agrega a lo sumo uno a la desviación respecto de la media de la tabla alta. El resultado es menor que $c/4$. Para la zona media, $t_j>p$ por el control de la primera media. Cada $s$ difiere de $\bar s(q)$ en a lo sumo $S/1000$ y cada $t$ difiere de la media del segundo grupo en esa misma cantidad a lo sumo. Con $l_j+l_k\le c+6$ resulta una zona de unos de longitud al menos $\bar s(q)-3S/1000-c-6>0$. Las identidades de complementación y la reposición de la longitud omitida no usan comparaciones de $t$ entre parejas distintas.

El extremo superará al mayor $x$ de la clase por más de cinco, ya que $t>S/2$ y la variación de $y$ es a lo sumo $3S/1000$. Las longitudes altas de la primera columna no se tocan. Los dos recorridos de ESCALAS_HUECOS, §8, solo usan el coste libre, la abundancia de centros restantes, la suma de costes hasta la escala elegida y $L=o(n)$. Todas esas condiciones se conservan.
