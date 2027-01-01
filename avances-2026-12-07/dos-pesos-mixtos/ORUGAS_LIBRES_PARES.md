# Marcas libres en orugas de tamaños pares con parte activa igual

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** En [Marcas libres](ORUGAS_MARCAS_LIBRES.md), en adelante ML, admitimos $b,c$ pares positivos. Basta que cada centro no aislado tenga menos de $2n=\min(b,c)$ mixtas con un punto de cada clase inferior. En particular, con $b=c$ no hay restricción adicional, ni sobre los perfiles ni sobre las marcas.

Se mantienen los pesos de centro al menos $\beta\ge\gamma$, pesos de $B,C$, las rectas de cuatro o más puntos solo en $C$, la ausencia de ternas con tres centros y las componentes de orugas o aislados. Se concluye que el vector $h$ del dual de la expansión es una O-sucesión pura.

Trabajamos con [Orugas pares](ORUGAS_PARES.md), en adelante OP. Se retira todo el exceso por parejas a la cola derecha exterior a los centros. Para cada fila no aislada queda al menos una letra de cada color después de las mixtas en la parte activa. Si se pide una reserva de cierto color, su disponibilidad se deduce de la correspondiente arista y se conserva en la parte activa por paridad. Como en OP se empieza con los aislados de índice par en orden no decreciente, usando las palabras $N_j$ que admiten incluso el índice $2n$. La excepción de entrada de OP, §5, se trata en §4.

## 2. Dos palabras adicionales

Con las letras $X=[BC], L=[BB], S=[CC]$, tomamos $0\le j<2n$ y $t=n-1-\lfloor j/2\rfloor$. Para reserva $B$ a izquierda y a derecha respectivamente usamos
$$
 U_j=B(SL)^t\begin{cases}SB&j\text{ par},\\ C&j\text{ impar}\end{cases} X^j,\qquad
 V_j=X^j\begin{cases}B(SL)^t SB&j\text{ par},\\ C(LS)^t B&j\text{ impar}.\end{cases}
$$
Con índice par, además de la reserva, las mixtas y $t$ parejas de cada color hay una $S$ y una $B$ individual. Con índice impar solo queda una $C$ individual. Por tanto se alcanzan las máximas puras compatibles con la reserva. Se abren las sobrantes.

El exceso $z$ del número de letras $B$ sobre $C$ sigue los patrones de la tabla según la longitud $m$ del prefijo.

| Palabras | Patrón | 0 módulo 4 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| $A_j,D_j$ de OP | $f$ | 0 | $-1$ | $-2$ | $-1$ |
| $U_j,V_j$ | $g$ | 0 | 1 | 0 | $-1$ |
| Inversas de $A_j,D_j$ | $r$ | 0 | 1 | 2 | 1 |

Para $g$ las copias de $SL$ tras $B$ recorren $0,-1,0,1$ desde el residuo 1. El final $SB$ vuelve a cero en residuo 0 y la $C$ en $U_j$ impar devuelve cero en residuo 2. En $V_j$ impar la $C$ llega al valor $-1$ en residuo 3 y las copias $LS$ recorren $0,1,0,-1$. Las mixtas que se agregan al extremo inicial o final conservan el cero en longitudes pares. La fórmula de $r$ es $r(m)=-f(4n-m)$.

Entre dos palabras del mismo patrón se admiten ambos signos de OP, §3. Se admite signo positivo en los cambios $f\to g$ y $g\to r$, y negativo en los inversos. En efecto para cada uno de esos cambios ascendentes $p\to q$ se cumple
$$
 q(m)-p(m)\in\{0,2\},\qquad |q(m+1)-p(m)|=1
$$
en los índices definidos. Si falta la longitud en la llegada se toma la vecina en el sentido del signo. Estas reglas siguen valiendo con aperturas arbitrarias de las puras. En particular se pueden invertir todas las comparaciones a la vez intercambiando los signos.

## 3. Recorrido

Después de los aislados pares, los demás aislados y las raíces toman un patrón $f$ con reserva disponible sin cerrar. La entrada desde la palabra inferior $R_k$ de OP cuando $k<2n$ o desde la última $N_j$ es la de OP. A cada hijo se le da la reserva de su arista entrante. Procesamos siempre las hojas antes del hijo interior. En la orientación de lectura vigente el progenitor tiene patrón $f$ o $g$.

- Desde $g$ se emiten todos los hijos a izquierda, con $A_j$ para $C$ y $U_j$ para $B$. La entrada al primero usa signo negativo. El primer bloque de $U_j,V_j$ es $B$ o $X$ y pesa al menos $\beta$.
- Desde $f$ se hace lo mismo si se puede empezar por un hijo de marca $C$, colocándolo primero. La palabra $A_j$ empieza por la reserva $C$ y basta en el origen cualquier bloque inicial. Se entra con signo negativo.
- En las listas a izquierda, para cambiar de $C$ a $B$ entre hermanos sirve el signo positivo de $f$ a $g$, y de $B$ a $C$ sirve el negativo en sentido inverso, por ML, §2. Dentro de una misma marca hay ambos signos.
- En los restantes casos desde $f$ se empieza por $B$ a derecha. Todas las hojas reciben $B$, y solo el eventual último hijo, el interior, podría recibir $C$. Las entradas por $B$ usan $V_j$ con signo positivo. La primera está permitida porque $A_j,D_j$ terminan en $B$ o $L$, incluso con masa suficiente al abrir la pareja. Si el último recibe $C$, se usa la inversa de $A_j$ y signo positivo, permitido a derecha para $B\to C$ por ML, §2. Al terminar ese paso se invierte la orientación y se vuelve a estar en $f$.

La inversión es solo de lectura y no desplaza la cola ni los centros ya insertados. Cada cambio de componente libera el pago anterior y se llega a $f$ desde $f$ o $g$ con signo negativo en la orientación vigente. Valen los cierres y las aperturas de ML y OP. Esto realiza todas las aristas sin aplazar ningún hijo.

## 4. Entrada excepcional

El argumento de OP, §5, muestra que $k=2n$ solo puede producirse para $c=2$, $b\ge4$ y sin mixtas superiores. Usamos $XXB$ en la última fila inferior con la cola restante de parejas $L$. En la primera fila superior se usa desde el inicio la orientación **invertida** en las cuatro letras de la parte activa igual y a continuación se coloca una pareja $L$ adicional en la cola, como en OP. Las opciones $N_0,A_0,D_0$ invertidas son $LS,LCC,BBS$, respectivamente. Todas tienen corte de masa $2\beta$ y corte final de masa $2\beta+2\gamma$ antes de la cola. Son justamente los dos testigos de los cortes interiores de $XXB$ en OP. El final de $XXB$ avanza $\beta$ hasta el final de la nueva pareja de la cola. Las aperturas solo añaden cortes. El resto de la cola se compara como allí.

Se procede ya en la orientación invertida por las reglas de §3 y de OP para los aislados. Así la excepción no requiere cambiar de lado durante una misma lista de pagos. En todos los casos se conserva el descenso desde la base de OP, con sus proyecciones y los rayos reales, y se obtiene la serie y la pureza. $\square$

[Revisión independiente](REVISION_ORUGAS_LIBRES_PARES.md).
