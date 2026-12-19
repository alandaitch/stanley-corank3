# Revisión de Orugas con marcas libres e igualdad impar de tamaños

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Orugas con marcas libres](ORUGAS_MARCAS_LIBRES.md), bajo la geometría indicada y con $b=c=2n+1$.

## Ronda 1. Inventarios y signos

Cada incidencia aporta una suelta del color respectivo en la fila del centro, antes de cerrar el pago. Las dos incidencias $C$ que requiere la última fila de la tabla aportan dos sueltas distintas. Si $j$ es par quedan al menos tres por paridad, luego $h\ge1$. En esa palabra par, además de las $j$ mixtas, hay una $B$ y tres $C$ individuales, $h$ parejas $L$ y $h-1$ parejas $S$. En la impar hay dos $C$ individuales, $h+1$ parejas $L$ y $h$ parejas $S$ además de las $j$ mixtas. Son los máximos compatibles con las incidencias exigidas. Las otras tres palabras tienen las máximas puras tras la reserva única. Las demás incidencias se respetan abriendo las puras que sobran respecto del perfil real. Cuando $n=0$ las palabras disponibles son $CB$ y $BC$. El caso de dos incidencias $C$ es imposible.

Las dos primeras palabras tienen el patrón $f$ de [Marcas impares](MARCAS_IMPARES.md). En la tercera $BW$ deja exceso uno en todos sus cortes impares. Para $j$ par, $C$ devuelve a cero en residuo dos. Para $j$ impar, $BS$ da $2,1,0$ en residuos $0,1,2$. Las copias de $LS$ desde residuo dos siguen $K$ incluso al abrir. En la última fila $BC$ o $X$ llevan al mismo residuo dos con exceso cero. Tras las parejas y $LC$ queda uno en residuo uno. Las mixtas restantes recorren solo los impares y la $C$ final cierra con cero. Se mantienen los bordes necesarios tras toda apertura.

La diferencia $K-f$ es cero o dos en cada longitud, tomando cero en el origen para ambos. Cada paso de $f(m)$ a $K(m+1)$ cambia una unidad. Esto permite los signos indicados aun si falta el corte de la misma longitud, pues el destino sin fusionar no salta más de dos. Dentro de cada patrón se dispone de ambos signos. El argumento usa solo $\beta\ge\gamma$.

## Ronda 2. Hermanos y cambio de progenitor

Con el progenitor ya fijado a izquierda, el origen local falta por la vieja fusión. Un positivo antiguo no usa el origen con signo positivo. Para signo negativo en $B\to C$, el único posible positivo que use el origen verifica simultáneamente $t\ge\beta$ y $t\le\beta$. Lo sirve la primera $C$, con diferencia $\gamma-\beta$. A derecha se invierten los signos por reflexión. Si no cambia el color vale el mismo razonamiento con la reserva inicial de igual peso. Los cortes exteriores se conservan o avanzan el peso entero que se inserta por fuera del progenitor.

En el primer hijo, la salida por izquierda hacia $C$ basta desde ambos patrones porque cualquier primer bloque pesa al menos $\gamma$. Para una $B$ izquierda se usa el borde inicial de $K$, que pesa al menos $\beta$. Para una $B$ derecha sirve el final de $f$, siempre $B$ o $X$. Con hijos de ambos colores se puede comenzar por una hoja $C$ antes que por las $B$ si el progenitor está en $f$. Si la única llegada $C$ es interior y tiene una salida $C$, el paso desde $B$ derecha de patrón $f$ a $C$ derecha de patrón $K$ usa el signo positivo disponible. Las demás elecciones de §4 respetan el último lugar del hijo interior. La tabla se aplica de nuevo tras abrir el pago de entrada del progenitor.

## Ronda 3. El interior adelantado

En el caso de §5 el centro $x$ entra por izquierda con una $C$ en la fila de $y$. Al pasar a la primera hoja de $x$ se mantiene $x$ a izquierda y se inserta $y$ a derecha, justo entre la base y cualesquiera centros ya exteriores. Esto usa $f\to K$ con signo positivo y cambio $C\to B$ a izquierda. El centro $y$ no es vecino de ninguna hoja de $x$, por lo que está individual. Las restantes hojas de $x$ se insertan a izquierda por fuera de $x$. No cambian la posición de $y$. Con una sola hoja interpuesta se obtiene exactamente la misma posición.

En el paso siguiente se abre el pago por $x$, lo que solo agrega exigencias antiguas. Se inserta la última hoja de peso $w$ a izquierda y se usa $K\to f$ con signo negativo. En el borde derecho, la nueva fusión de $y$ con $B$ elimina el corte local $M$. Un corte antiguo de la base que lo usara debe ser $M$, por el signo. El corte local $M-\beta$ existe porque la $B$ reservada era individual. El avance global queda en $w-\beta\in[0,w]$. El corte tras $y$ sigue disponible con avance $w$, y los demás cortes exteriores tienen avance cero o $w$. No interviene una comparación de los pesos de $y$ y de la última hoja. Todos los hijos de $y$ reciben $B$ por derecha y pueden seguir en $f$, dejando el interior al final. El único adelanto pendiente ya se consumió. La modificación admite repetición posterior.

Los aislados iniciales sin sueltas usan el grupo 2 de Marcas impares en orden de índice no decreciente. La entrada inferior $P_k$ de esa nota para igualdad admite el grupo 2 o la primera raíz de tipo $f$. El parámetro $k\le b-1$ también cuando faltan mixtas superiores. Se sale del grupo 2 con signo negativo. Los enlaces entre componentes admiten abrir la reserva anterior pues en la raíz no se cierra una arista. Se han mantenido las hipótesis de la proyección inferior y de la cuenta de la pila. No quedan objeciones.
