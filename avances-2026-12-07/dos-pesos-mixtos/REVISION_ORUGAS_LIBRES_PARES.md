# Revisión de marcas libres en orugas con parte activa par e igual

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Marcas libres en orugas de tamaños pares](ORUGAS_LIBRES_PARES.md) bajo la condición de índice menor que el mínimo de los tamaños en todo centro no aislado.

## Ronda 1. Inventarios y patrones

Las dos fórmulas con reserva $B$ contienen $j$ mixtas. Para $j$ par sobran además una $B$, una $S$ y $t$ parejas de cada color. Para $j$ impar sobran una $C$ y $t$ parejas de cada color. En $U_j$ el inicio es $B$. En $V_j$ es $B$ si $j=0$ y $X$ en los demás casos. Ambos satisfacen la masa requerida para cerrar a izquierda. En las dos fórmulas las rachas de mixtas iniciales o finales se leen en pares con exceso cero. Desde la $B$ de residuo uno, $SL$ produce $0,-1,0,1$. Desde la $C$ de residuo tres en $V_j$ impar, $LS$ produce $0,1,0,-1$. De aquí sale el patrón $g$, incluso en $j=2n-1$.

En el orden $f,g,r$ las diferencias a longitud fija entre patrones consecutivos son cero o dos. El valor del siguiente patrón en la longitud siguiente difiere en uno del anterior en la longitud actual. Los patrones individuales también tienen pasos de tamaño uno. Así la ausencia de un corte por pareja se sirve por el vecino según el signo. La condición de no saturación deja suficientes letras para reservar en el núcleo después de extraer la cola. Si la cantidad restante en una clase es par y hay una incidencia, se pueden dejar dos individuales abriendo una pareja en el núcleo y conservando en la cola una pareja cerrada si hace falta.

## Ronda 2. Reservas y cambios de orientación

Desde $g$ se entra a la izquierda por signo negativo hacia $f$ o $g$. Desde $f$ se puede comenzar a izquierda por una hoja $C$ o por el interior de entrada $C$ si es hijo único. Entre hermanos a izquierda los signos $f\to g$ y $g\to f$ coinciden con los de los dos cambios de marca. Si se empieza a derecha por hojas $B$, el origen en $f$ termina en $B$ o $L$ aun tras las aperturas. En el posible cambio final $B\to C$ a derecha la llegada usa el signo positivo hacia $r$ desde $g$. La lectura reflejada vuelve a dar $f$ para el cambio de progenitor sin trasladar la cola o los centros exteriores. Al terminar una componente se abre el pago anterior y la nueva raíz carece de pago entrante.

## Ronda 3. Entrada excepcional

Con $k=2n$, por [Orugas pares](ORUGAS_PARES.md), §5, solo se presenta $c=2$, $b\ge4$, sin mixtas superiores. En los tres inicios posibles de la parte activa reflejada $LS,LCC,BBS$, están los cortes $2\beta$ y $2\beta+2\gamma$. Desde los dos primeros cortes de $XXB$ las diferencias son $\beta-\gamma$ y cero. La pareja adicional de la cola tiene masa $2\beta$, por lo que el final de $XXB$ avanza $\beta$ y no quedan cortes internos por servir en la parte inferior activa. El resto de la cola se compara conservando el desplazamiento completo o restando $\beta$ si se tapa un corte. Las aperturas superiores iniciales conservan los cortes utilizados. La misma orientación continúa desde esa primera palabra y no se exige cambiar de lado mientras se paga en una lista de hijos. No quedan objeciones.
