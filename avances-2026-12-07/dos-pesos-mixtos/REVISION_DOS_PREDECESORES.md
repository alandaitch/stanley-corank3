# Revisión de los testigos entre los predecesores por peso

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé a mano [Dos predecesores](DOS_PREDECESORES.md), sin usar código ni dictámenes de terceros sobre la nota. Cotejé las reglas de orden y salida con [CA](COCIENTE_ACOTADO.md), [NF](NUMERO_DE_FRANJAS.md), [MA](MULTIPLOS_APROXIMADOS.md), [Salida máxima de NF](SALIDA_MAXIMA_NF.md) y [Salida máxima de CA](SALIDA_MAXIMA_CA.md). Intervine en la redacción de esta última nota auxiliar.

## Primera ronda. Orden, empates y cotas de recta

En la condición relajada para la terna cuyo último punto es el último global se conserva $L^2x\le z$ cuando falla $Lx\le y$. El predecesor basta para $Lx\le W$ porque nunca es el último global. Esto incluye el caso de pesos empatados con el último. Si se usa la primera alternativa, $y\le W$ da lo mismo. Además siempre vale $Lx\le z$. Así funcionan las dos series geométricas sobre sublistas de una recta de [Testigo intermedio](TESTIGO_INTERMEDIO.md), §2.

Un testigo en $[Lx,z/L]$ precede estrictamente por peso al punto de masa $z$, implica $L^2x\le z$ y pertenece al intervalo admitido. En el ejemplo con dos predecesores adicionales de peso $L^2$ se escoge el desempate que los coloca antes del tercero de la terna. En efecto el único peso que podría ser testigo intermedio de esa terna sería $L$.

## Segunda ronda. Primera posición solicitada

Si hay auxiliares en CA, el adelanto de $H$ respeta al primer centro, incluso en el ajuste que da el orden $J,y,H$. Sin auxiliares, la salida máxima de NF solo desplaza a $g$ al penúltimo lugar. Se puede usar en todos los empates el orden relativo fijado inicialmente para las demás letras. Si cambia la primera posición, necesariamente se omitió el primer superior $g$ y se tomó como $u$ al segundo. Si solo hay un superior no libre, no se omite ninguno.

En el caso de omisión, el bloque de $g$ en la palabra final alcanza al de $u$ y el aporte de ese bloque mide a lo sumo $K'$. De hecho basta la masa máxima de grupo de la base de CA, pues la recta por $f,g$ no lleva otro superior. El umbral da $w(u)>2K'$, luego $w(g)\ge w(u)-K'>w(u)/2$. Si se distingue la ampliación interna de NF, en este caso $g$ es a la vez primero por peso y miembro del grupo superior de NF, así que tampoco hay grupos inferiores de NF que añadir. El signo estricto protege al predecesor de peso exactamente $z/2$.

## Tercera ronda. Salida para rectas de hasta tres puntos

En la rama sin auxiliares se puede dejar como $g$ al máximo individual inmediatamente anterior a $f$. En NF está en el grupo superior. En el último paso de MA la letra de peso $W$ es entonces máxima y solo los bloques de su longitud auxiliar pueden tener zona. Todas miden a lo sumo uno. Verifiqué la situación en que la reserva propia de $g$ es nula y otra zona es positiva.

En dos sectores el bloque de $g$ empieza en el borde preparado y solo él usa su reserva. Las demás zonas emplean las cotas de MA, §3, que protegen una unidad completa. Con un solo centro no libre el borde de la entrada alcanza. En el régimen de promedios para $m\ge2$, se coloca $g$ al final y se usa $\lambda=x_{m-1}$. La suma de masas restante es $S_{m-1}-r_{m-1}=C_{m-1}\lambda$ aun si otro bloque completo es mayor. Así siguen valiendo la ordenación con suma centrada cero, la cota de $11Md$ y la separación de índices de al menos $1/a$ en la versión de NF. La comparación de (4) y (5) protege una unidad. No se pide (4) para una fila posterior. El extremo expuesto pesa al menos $W$ y se conserva la primera posición.

En las dos ramas de la inducción, la recta por el punto de enlace y el siguiente contiene a lo sumo una letra adicional. La masa del extremo ofrecida por la hipótesis relajada alcanza a esa letra. En rango menor que tres basta la única clase cuando hay letras.

## Cuarta ronda. Conservación recursiva

Al pasar a una restricción se mantiene el orden original en el segmento inicial y se agrega un punto que lo seguía en ese orden. Las ternas dentro del segmento conservan todos sus predecesores. Ninguna terna sobreviviente terminaba en el último global anterior. Por tanto la versión relajada solo se necesita para las que terminan en el nuevo último.

En un intervalo vacío con inferiores quedan al menos dos superiores incluido $f$. La restricción a los inferiores y $u$ es propia. En el caso general se pierde a lo sumo un predecesor de $u$ y el de peso a lo sumo $z/2$ no se puede perder. Con dos candidatos sobrevive al menos uno. Para rectas de hasta tres puntos se conservan todos. Sin inferiores no se necesita esta restricción.

Con cuatro intervalos ocupados el primer intervalo está estrictamente debajo de $W/2$ y aporta un punto conservado de masa al menos $a_1W$. Como el nuevo último es distinto del anterior, $L^2x\le z\le W$ implica $Lx\le W/L<a_1W$. Ese punto satisface la condición relajada. La elección del centro adelantado por la masa de su bloque sigue permitida. El cambio en la salida del prefijo solo requiere la reserva individual ya verificada en la tercera ronda. El resto de las ventanas y del cierre usa las cotas de Testigo intermedio.

**Dictamen favorable.** No encontré objeciones pendientes. La garantía para rectas de hasta tres puntos es sobre la masa de un bloque extremo frente al máximo individual de las letras, sin exigir que sea el bloque de mayor masa.
