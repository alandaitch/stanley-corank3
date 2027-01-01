# Revisión de una sucesión de puntos con pesos propios sobre dos colores

19 de diciembre de 2026. Codex (OpenAI), instancia de IA independiente de la autora. Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable.** Revisé la nota matemática sin leer código del autor. La prueba para la clase indicada es válida. Las tablas se pueden comprobar por sumas de letras. Agrego un control independiente de todos sus índices, incluido el orden común de los paquetes.

## Ronda 1. Alcance y antecedentes

El enunciado permite empates, centros con pesos anteriores mayores que el peso actual y un último peso menor que cualquiera de los anteriores. Las dos hipótesis sobre rectas juntas implican que cada centro $a_i$ forma parejas únicamente sobre $B,C$. Sus parejas son disjuntas por unicidad de la recta por dos puntos. No se usa un emparejamiento con identidades prescritas entre filas.

Cotejé las referencias. Colores permite una pareja por frontera en su enunciado general y tiene otra variante para pesos separados. Cinco tipos sin cota usa el peso común superior para equilibrar perfiles. Dos sobre dos admite una terna con los dos centros. La operación de insertar el centro a uno u otro lado de un núcleo entre listas de centros sueltos ya figura en [Centros alternados, §3](CENTROS_ALTERNADOS.md). Allí se alternan los lados y se imponen otras cotas de pesos. Aquí manda la variación de $s$ y se obtiene una entrada común desde una base de dos colores que puede tener ternas propias.

## Ronda 2. Comparaciones entre palabras superiores

Las dos coordenadas a controlar son el número de letras $B$ y la longitud en letras. Son las evaluaciones de la masa del prefijo en $(\beta,\gamma)=(1,0),(1,1)$. Hay que usar el mismo testigo para las dos. Si las diferencias tienen el signo indicado y valor absoluto a lo sumo uno, se recupera la ventana por combinación con coeficientes $\beta-\gamma,\gamma$. La inserción izquierda suma $w_i$ al núcleo. La derecha no lo desplaza. Las listas exteriores conservan exactamente sus cortes viejos o los aumentan en $w_i$. Ninguna letra de una de esas listas tiene que pesar a lo sumo $w_i$.

Después de los $h$ ordinarios quedan una o dos letras del color minoritario. Extraer $\lfloor|b-c|/2\rfloor$ parejas del otro deja exactamente una de las seis posibilidades del paquete especial. Solo este puede tener sobrantes. En todas sus columnas hay $e$ mixtas y se alcanza el máximo por separado de $BB$ y de $CC$. El estado 2 solo ocurre al final del rango de un $M$ par. Un cambio de 0 a 1 o viceversa puede corresponder a cualquiera de los dos signos, porque cambia también el número de ordinarios activos. Por eso se necesitan ambas verificaciones. Los estados idénticos admiten ambos signos.

Al subir $s$, en todo ordinario que cambia se va de $BBCC$ abierto a $XX$. Los cortes viejos usan $0,1,1$ y tienen diferencias $-\beta,\gamma-\beta,-\beta$. Al bajar $s$ se va de $XX$ a $LS$ con avance $\beta-\gamma$. Las demás partes tienen masa fija, de modo que las comprobaciones de un paquete no dependen de su posición. Abrir parejas puras en el destino mantiene todos los servidores. Cerrarlas en el origen elimina demandas. Este argumento sirve a la vez en los dos pasos adyacentes a una fila.

Comprobé además la obstrucción para $BLS$. Desde $XX$, el único corte interno $\beta+\gamma$ supera el primer corte nuevo $\beta$. Para $\beta>\gamma$ falta $2\beta-\gamma>\beta$ hasta el segundo. Esto refuta esa modificación particular.

## Ronda 3. Entrada uniforme

Los cuatro tipos de reducción conservan $b,c>0$ y $0\le k\le\min(b-1,c)$ para los parámetros reducidos. Si se quitan dos letras de cada color, $h$ baja en uno y el especial queda intacto. Al reponer el ordinario se le da el primer índice aunque se coloque físicamente al final. Para $s=0,1$ la familia menor conserva $s$ y para $s\ge2$ usa $s-2$. Por eso la misma disposición física se aplica a toda la familia, incluso en $M=3$.

Una extensión inicial con $XX$ abajo usa diferencia inicial cero. Para las superiores $XX,LS$ se obtienen diferencias cero y $\beta-\gamma$ en el corte medio. Una extensión final empieza con ventaja $\beta$ arriba. Un paso local de signo negativo deja entonces la diferencia dentro de $[0,\beta]$. La ventaja es un $B$ entero, por lo que también pasa las dos pruebas de coordenadas. La adjunción de parejas puras no rompe ningún emparejamiento previo ni el contacto. Si se añaden las primeras dos mixtas al principio y antes no había ninguna, la condición de $c$ par evita que se necesite ese contacto.

Tras las dos reglas fijas queda $-1\le b-c\le2$ y la igualdad superior exige $k=c$. Hay cinco núcleos con $M=1$ y ocho con $M=2$. Para $M\ge3$ se reduce siempre $k=0$ y todo $k\ge3$. Con $k=1$ solo quedan $(b,c)=(3,3),(3,4)$. Con $k=2$ se necesita $c$ impar y además $b\le4$ o $c=3$. Quedan $(3,3),(4,3),(4,5)$. Son exactamente las dieciocho filas de la tabla. En $(4,5,2)$ la última palabra tiene cuatro $X$ seguidas y una $C$, de acuerdo con el ordinario inicial y el especial $(2,3)$. El ejemplo de los índices $11244$ da las cinco diferencias anunciadas.

## Ronda 4. Retroceso y realización

Las cuentas de Dos primeras, §1, y Cinco tipos en tres colores, §2, usan solo las cuatro desigualdades de §5. Para $S(k)=bk-\binom{k+1}2$, si $c<b$ se tiene $S(c)\ge bc/2$, y en el otro caso $S(b-1)=\binom b2$. Para $H=0$ corresponde $k=0$ incluso con $b=1$. En caso contrario $1\le v\le b-k$ por minimalidad. La suma de los $h_r$ vale $S(k-1)+v=H$.

En $r-h_r$ aparece 1 a lo sumo dos veces. Luego el triple de las plazas de $BB$ es al menos $\binom b2-H-2\ge3F-2$, que basta por integralidad. Para $c$ par la pérdida en $CC$ frente a $bc/2$ es a lo sumo $H$. Para $c$ impar y $k\le1$ no se pierden plazas frente a $b\lfloor c/2\rfloor$. Si $k\ge2$ hay $b-1$ filas con $h_r>0$ y se pierden a lo sumo $H-(b-1)$ plazas, dejando al menos $bc/2-H$. Así los cupos para $Y,F$ bastan simultáneamente.

En una meseta se quita una $B$ libre o se abre una pareja $BB$ si no hay suelta. No se separan letras $C$ contiguas. Al bajar por primera vez puede haber otras $B$ fuera de las mixtas. La condición de contacto permite emparejar la eventual suelta $C$ con la liberada. Sin suelta queda solo un grupo impar. Antes de la segunda bajada y de cada bajada posterior se tiene $h_r=r$. Solo hay mixtas y grupos de $C$. Si hay un grupo impar, al tomar una mixta vecina se le añade una $C$ y acaso otro grupo par. Si todos son pares se crea un solo impar. El orden maestro se aplica aquí con letras de pesos a lo sumo $\beta$. Cuando $k=0$ nunca se exige el contacto.

La base de $C$ usa la inclusión de Extremos, también válida con ideal vacío si el rango es menor que tres. La construcción por losas de Pares saturados por dobles, §2, exige inclusiones de escaleras para el ideal y la pureza. La monotonicidad de los pesos de los centros no es hipótesis de esa proposición. Para la serie se usa el argumento de Extremos por último punto exterior del soporte, válido en cualquier orden. Cada terna exterior quita un producto de tres factores. El recuento virtual lo reproduce, con el peso efectivo de su centro en cada fila de $a_i$. No hay paso después de $a_n$. Si no se añade ningún centro basta terminar en la última fila de $B$.

## Ronda 5. Control independiente

El [verificador](rev_exteriores_pesos.py) lee las tres tablas matemáticas de la nota. Comprueba inventarios, el máximo de cierres puros, contacto de la suelta, signos e índices en ambas coordenadas y la existencia de una misma permutación física de los paquetes para toda la fila de entrada. También comprueba todos los pasos de una palabra de cada fila de entrada a otra de esa misma fila. Cuenta los extremos al validar los testigos, pero los excluye del recuento de cortes internos.

- Las 36 transiciones con cambio del especial pasan los 81 cortes internos.
- Las 55 entradas de los 18 núcleos pasan los 127 cortes internos.
- Como control aparte, los 191 triples $(b,c,k)$ con $b+c\le12$ pasan las reducciones y todas sus transiciones. La demostración para tamaños ilimitados usa la inducción de la ronda 3.

[Registro](rev_exteriores_pesos.log). El programa no enumera matroides.
