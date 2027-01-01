# Revisión de Caminos con la clase liviana impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Caminos CB](CAMINOS_CB.md) a mano, sin leer código del autor. En particular tomé todos los pesos de los centros al menos $\beta$.

## Primera ronda. Margen en la cola e inventarios

Puse $t=(c-b-1)/2$. Antes de reservar quedan $2n-j$ letras $B$ y $2n+1-j$ letras $C$ activas. Conté las sueltas de los interiores de índice menor que $2n$, con resultados independientes del patrón en cada tipo.

| Marcas | $j$ par | $j$ impar |
|---|---|---|
| $BB$ | $(2,1)$ | $(3,0)$ |
| $BC,CB$ | $(2,1)$ | $(1,2)$ |
| $CC$ | $(0,3)$ | $(1,2)$ |

Se alcanza la oferta máxima de puras tras restar las dos letras de incidencia. Las ternas incidentes en aristas distintas de la misma marca no pueden tocar el mismo punto inferior, porque compartirían dos puntos y forzarían una recta de cuatro o más con centros. La misma razón impide usar ese punto en las parejas inferiores del centro. En $BB$ impar hacen falta tres $B$ activas, luego $j\le2n-3$ y $h-1\ge0$. Las raíces tienen la suelta de paridad. En las puntas finales $B$ quedan $(2,1)$ o $(1,0)$ sueltas y en las $C$ quedan $(0,1)$ o $(1,2)$ según el índice sea par o impar.

Con $j=2n$ se agotan las $B$. Si hay dos aristas deben ser $CC$ y se tiene $2t+1\ge2$, de modo que $t\ge1$. Se requieren a lo sumo $t-1$ parejas $S$ en el perfil que acompaña a estas dos aristas. En efecto $\lfloor(2t+1-2)/2\rfloor=t-1$. Se puede abrir por lo menos una pura de la cola y pagar la entrada con la $C$ de la parte activa. La salida se paga en otra fila. La cola de [Marcas pares, §1](MARCAS_PARES.md) queda por fuera de las listas anteriores de centros y admite estos cambios. No se requiere una segunda $C$ de contacto en la parte activa.

## Segunda ronda. Patrones y cortes

Verifiqué por separado las comparaciones $f,H$ y $H,g$. Para longitudes positivas la segunda altura menos la primera vale 0 o 2, mientras la segunda en la longitud siguiente menos la primera en la actual vale una unidad en valor absoluto. La comparación inicial también funciona por $f(0)=H(0)=g(0)=0$ y el valor común $-1$ en longitud uno. La regla es local incluso con cortes en dos patrones alternados, siempre que el origen o el destino tenga el patrón común adecuado.

Recalculé las tablas abriendo las puras. En $f$ las rachas de $X$ ocupan longitudes pares con exceso $-2$. Las copias de $SL$ y $LS$ se inician respectivamente en residuos 1 y 3, desde $-1$ y $-3$. En $H$ las rachas de $X$ de la tabla son impares en longitud de prefijo y valor $-1$. Sus $LS$ empiezan en un múltiplo positivo de cuatro de altura $-2$. En $g$ las $X$ de las raíces e interiores son iniciales y las copias de $LS$ y $SL$ parten de los residuos 1 y 3 con alturas $-1$ y 1. Las dos formas saturadas dan respectivamente $H$ y $g$.

Verifiqué las excepciones de las últimas puntas. En la llegada de marca $B$ con índice impar, el tramo $XS$ sigue $H$, las siguientes mixtas se mantienen en $-2$ y $U$ reinicia $H$. En las llegadas de marca $C$ de salida baja desde $H$, el final $W$ de la forma par solo ocupa alturas $-1$ en longitudes impares. En la forma par desde $f$ el valor $-3$ en residuo 1 puede quedar debajo de ambos patrones. En ese corte se entra con signo negativo y se sale con signo positivo, pues el patrón de origen o destino tiene $-1$ en igual longitud y $-2$ en la siguiente. En las dos salidas altas no saturadas la primera parte $CW$ admite alturas de $H$ o $g$ y la continuación tiene las de $g$. Esto permite recibir desde $g$ con signo negativo y salir con el signo que pida la raíz siguiente.

## Tercera ronda. Modos y orden

Comprobé que ningún cambio exige un salto directo entre $f$ y $g$.

1. Una arista de marca $B$ sale de una raíz de patrón $f$ o de un interior $BB$ o $CB$, ambos de patrón $f$. Si después empieza un tramo de $C$, el interior $BC$ puede subir a $H$ con signo positivo. En los demás interiores de llegada $B$ no se cambia el patrón.
2. En un tramo de $C$ con último interior saturado elegido para bajar, los anteriores $CC$ son de patrón $g$. El elegido recibe en $E$ con signo negativo desde $g$ o $H$, incluso si es el primer interior. Los siguientes reciben en $f$ con signo negativo desde $H$ o $f$. Si el tramo desemboca en un $CB$ ya se está en $H$ o $f$ antes de ese $CB$. Cuando no hay interior saturado y se empieza el camino en raíz saturada, se baja directamente de $H$ a $f$.
3. En un tramo terminal que deba salir alto o acabe en punta saturada, se empieza en $H$ o $g$ y se prolonga con $g$ en los $CC$. La llegada a una punta saturada es a $E$ desde cualquiera de esos dos patrones. Una punta de salida alta no saturada necesariamente va precedida por un $CC$ de patrón $g$. El único posible fallo de esa afirmación, un camino enteramente de marca $C$ con una única punta saturada y sin interior saturado, se evita por la orientación expresa del §1.
4. La última componente del conjunto inicial puede salir baja. En particular, si su punta final es alta por tener un saturado interior, pero no es saturada ella misma, se usa la bajada en el último de esos interiores. Si acaba en $E$, la bajada se hace al pasar a la raíz ordinaria. Los aislados saturados usan el mismo enlace con $E$. En las demás componentes el comienzo en punta baja fuerza una raíz $f$ y se admite la salida baja. Los casos sin alguno de estos dos conjuntos no requieren ningún enlace adicional.

## Cuarta ronda. Entrada y pagos

Como $b<c$, el índice inferior cumple $k\le b-1$ y no se necesitan excepciones de tamaño uno. Las palabras inferiores tienen las $2n-1,2n+1$ letras previstas, con una suelta por color para $k$ par y ninguna para $k$ impar. En el primer caso con $k>0$ la $C$ libre es vecina de $X$. En la entrada a $f$, los únicos cortes que bajan dos del patrón tienen alturas $-3,-4$ en residuos 1 y 2, respectivamente. En ambos casos la longitud siguiente de $f$ sube una unidad sobre esa altura. Ante $E$ la entrada conserva los cortes impares de valor $-1$ y pasa de cada par a la longitud impar siguiente. El último corte inferior también tiene ese vecino. Ante $g$ alcanza la comparación de $H$ o $g$ hacia $g$.

En [EC, §2](MATCHING_EXTERIORES.md), el borde antiguo basta para cerrar el pago entrante. En cualquier llegada de marca $C$ pesa al menos $\gamma$. En las de marca $B$ se usa el borde derecho de una raíz o de un interior con salida $B$, siempre con una $B$ en el extremo aun después de abrir las puras. Los cierres no exigen desplazar ningún centro anterior en función del peso de otro. Para ausencia de mixtas en centros sirve el caso citado de Caminos con dos colores.

**Dictamen favorable.** No encontré objeciones pendientes, incluidos los interiores saturados y los tramos que reúnen cambios de marca y de modo.
