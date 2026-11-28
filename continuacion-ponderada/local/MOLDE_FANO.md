# Un molde afín universal falla en Fano

Un molde fija finitamente muchas cajas de tres dimensiones.
Cada ancho depende afínmente de los siete pesos.
Para cada vector entero positivo, el molde debe producir un ideal puro correcto.
Los anchos son enteros positivos y cada caja representa un generador máximo.
En particular sus tres anchos suman el peso total.

**Proposición.** Ningún molde de esta forma funciona para todos los pesos del plano de Fano.

**Demostración.** Las pendientes son enteras, tomando diferencias en cada coordenada entera.
Son no negativas, pues cada peso puede crecer individualmente.
Para cada peso, sus tres pendientes suman uno.
Entonces los tres lados definen una partición del soporte por sus pendientes.
Una parte puede estar vacía.

Fijemos una recta y asignemos peso entero $t$ a sus puntos.
Los restantes puntos pesan uno.
El número de bases ponderadas crece como $O(t^2)$.
En efecto, ninguna base toma tres puntos de esa recta.
Este número coincide con el volumen total del ideal buscado.
Una caja con los tres colores sobre esa recta tendría volumen de orden $t^3$.
Por tanto cada recta usa a lo sumo dos colores.

Consideremos una fila que usa tres colores.
Sin colores de tamaño uno, las partes medirían $2,2,3$.
Los cuatro pares entre las dos partes dobles exigirían terceros puntos entre esos cuatro.
Cada recta cubre como máximo dos de estos pares.
Dos rectas distintas de Fano ocupan cinco puntos.
Esto descarta los tamaños propuestos.
Para un color unitario $p$, los tres pares restantes por $p$ deben ser monocromos.
Las otras dos partes tienen tamaños positivos pares, sumando seis.
Por tanto los únicos tamaños posibles son las permutaciones de $(1,2,4)$.

Finalmente, demos peso $t$ a todos los puntos.
Para el numerador normalizado del ideal usamos inclusión-exclusión sobre las cajas.
Una intersección con anchos $b_1,b_2,b_3$ aporta, salvo signo, $\prod_i(1-u^{b_i})$.
Sustituimos $u=s^{1/t}$, con $0<s<1$, y tomamos $t\to\infty$.
Cada ancho normalizado $b_i/t$ converge al mínimo de las pendientes totales correspondientes.
El resultado es el numerador de la unión de las cajas de pendientes.
Una caja degenerada desaparece.

El numerador matroidal, con pesos uniformes $t$, sustituye exactamente $u^t$ por $s$.
Esto sigue directamente de la expansión por soportes generadores.
Luego las cajas de pendientes deben realizar el polinomio del dual simple.
Para Fano este polinomio tiene último coeficiente ocho, en grado cuatro.
Puede calcularse por $1+3s+6s^2+10s^3+8s^4$.
Cada caja no degenerada tiene grado máximo $1+2+4-3=4$.
Sólo hay seis cajas distintas, una por permutación.
Así su contribución en grado cuatro es a lo sumo seis. ∎

Esta obstrucción permite constantes afines y cualquier cantidad finita de cajas.
Se refiere a un único molde válido en todo el ortante positivo.
La selección de moldes distintos según desigualdades entre pesos queda abierta.
