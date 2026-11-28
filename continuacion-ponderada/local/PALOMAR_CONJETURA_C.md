# Cuatro filas necesitan ejes distintos

**Teorema.** La conjetura C del repositorio falla para un espacio lineal racional con nueve clases.
Su orden de borrado exige cuatro filas cuyas escaleras no pueden compartir eje.

Más generalmente, el mismo impedimento excluye compartir eje entre cualesquiera dos de $m$ filas.
La construcción funciona para cada $m\ge2$.

**Construcción.** En el plano racional, tomemos
$$ z=(0,0),\quad x_i=(i,1),\quad a_i=(2i,2),\qquad 1\le i\le m.$$
Se entiende el matroide afín de estos puntos, de rango tres.
Las anclas $a_i$ y los puntos $x_i$ forman dos rectas horizontales.
Cada rayo desde $z$ contiene $x_i$ y $a_i$.
Las demás rectas son ordinarias, pues dos puntos de cualquier horizontal determinan esa horizontal.

Prescribimos borrar primero $x_1,\ldots,x_m$.
Cada $x_i$ pesa uno, $z$ pesa $m$ y $a_i$ pesa $2m\,2^{i-1}$.
Para $m=4$ estos pesos suman 128.

**Cortes de una fila.** Numeremos las posiciones del borrado desde cero.
La fila $s$ tiene centro $x_{s+1}$.
Cada ancla determina un grupo, y $z$ pertenece al de $a_{s+1}$.
Los $m-1-s$ puntos restantes del tipo $x$ forman otro grupo, cuando existen.
Todo corte interior pesa una suma de anclas más una contribución exterior.
Esta última pertenece a $[0,2m-1-s]$.
Los distintos subconjuntos de anclas tienen sumas distintas, múltiplos de $2m$.

**Obstrucción.** Supongamos que dos filas $s<t$ eligen el mismo eje.
Entonces la escalera superior, incluso sin desplazamientos, debe caber bajo la inferior.
En efecto, los desplazamientos intermedios son no negativos sobre los otros ejes.
Cada esquina superior debe estar dominada después de proyectar sobre esos dos ejes.

Los totales de los grupos de ambas filas difieren en $D=t-s$.
Un corte superior $b$ requiere un corte inferior $c$ con $0\le c-b\le D$.
Esto resulta comparando las esquinas $(V_t-b-1,b-1)$ y $(V_s-c-1,c-1)$.

Denotemos por $U_t,U_s$ las contribuciones de anclas en esos cortes.
Los límites de las contribuciones exteriores dan
$$-(2m-1-s)\le U_s-U_t\le D+2m-1-t=2m-1-s.$$
Como $U_s-U_t$ es múltiplo de $2m$, resulta $U_s=U_t$.
La unicidad binaria obliga conservar exactamente el subconjunto de anclas.

En la fila superior, tomemos el corte inmediatamente posterior a la primera de $a_{s+1},a_{t+1}$.
Es interior porque la otra ancla sigue pendiente.
Ambas filas incluyen las mismas anclas, y exactamente una de esas dos.
Por tanto únicamente uno de sus cortes incluye al punto $z$.
Si está arriba, resulta $c-b\le (m-1-s)-m<0$.
Si está abajo, resulta $c-b\ge m-(m-1-t)=1+t>D$.
Ambas posibilidades violan la ventana.
Así ninguna pareja de estas filas puede compartir eje. ∎

Para $m=4$, cuatro filas no caben en tres ejes.
Este argumento refuta C sin enumeración.
El soporte tiene nueve clases y queda cubierto por la realización ponderada del repositorio.
La elección de otro orden de borrado sigue disponible.

**Control.** palomar_c.py reconstruye las rectas por determinantes enteros.
Enumera incluso cortes relajados, permitiendo elegir cualquier cantidad entre los futuros $x$.
Verifica la incompatibilidad de todas las parejas para $m$ de dos a doce.
La revisión independiente de geometría examinó todas las escaleras en el caso de cuatro filas.
