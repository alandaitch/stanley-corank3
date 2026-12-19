# Revisión de rectas internas entre los centros exteriores

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen.** Favorable para [Rectas internas entre los puntos exteriores de dos colores](A_INTERNA.md), incluido el corolario con un peso libre. Revisé el argumento en papel sin consultar programas del autor. Esta lectura toma como antecedente la familia y la entrada de [Exteriores con pesos propios](EXTERIORES_PESOS.md), cuya redacción preparé. La revisión independiente de ese antecedente es separada. Aquí verifiqué que sus hipótesis bastan para el uso propuesto y revisé las partes nuevas.

## Ronda 1. Restricciones geométricas

Una recta que contenga dos puntos de $A$ no puede contener un punto de $Q$. Una recta de tres o más puntos contenida en $A$ no puede cruzar grupos. Por ello al sustituir todas esas rectas por pares se modifican únicamente los soportes contenidos en un grupo. Cada par sigue determinando una recta y ninguna base antigua se pierde. El espacio $N_0$ sigue siendo simple de rango tres. Las ternas que afectan al intervalo de $B,C$ por un mismo centro forman un emparejamiento de $Q$, incluso si ese centro interviene además en rectas internas largas.

Si se agrupan los centros por rectas interiores disjuntas, cada una tiene rango dos como restricción. Los puntos aislados forman grupos unitarios. Dos centros de una recta no pueden formar con un tercero externo otra recta de tres, por unicidad de la recta de ese par. No se exige que el propio conjunto $A$ tenga rango tres.

## Ronda 2. Ventanas, lados y pureza

Escribí el orden en un grupo izquierdo como $L,V_a,P_{s_a},R$ y en uno derecho como $L,P_{s_a},V_a,R$, con $L,R$ las listas terminadas y núcleo de masa fija. En el primer orden, el inicio de $V_a$ y las listas de la izquierda no cambian. El núcleo y $R$ se desplazan en $w_a$. En el segundo orden, el núcleo mantiene su inicio y solo $R$ aumenta su inicio en $w_a$. El inicio de $V_a$ queda fijo en ambos casos. Esto sigue siendo exacto en una transición de grupo porque la composición entrante es vacía y la saliente se sustituye por $U_G$ de masa $d_a+w_a$.

En particular, si $s_{a'}=s_a$ no es necesario que las ternas puras sean iguales. Con el signo positivo un corte perdido por cierre se cubre con el final de la pareja y con el negativo con su comienzo. Las diferencias locales de masa tienen valor absoluto a lo sumo $\beta$. El peso de un centro antiguo ya integrado en $L,R$ puede superar $w_a$, pues las listas se trasladan enteras. Las partes grandes de $V_a$ solo tienen que satisfacer las ventanas de §2.

Para comprobar el pegado, un rectángulo de corte $l$ de masa total $d$ cabe en el de corte $l'$ de masa $d+w$ cuando $0\le l'-l\le w$. Así la proyección anterior está contenida en la escalera nueva. En el tramo trasladado se suma $w$ al grado de los maximales anteriores y toda esquina nueva tiene grado $(w-1)+(l-1)+(d-l-1)=d+w-3$. El argumento de [Pares saturados por dobles, §2](PARES_SATURADOS_POR_DOBLES.md) usa estas inclusiones y no limita el tamaño de una parte. Las composiciones vacías y las de una parte tienen serie local cero, pero conservan sus fronteras al concatenarlas con las demás. No se deben suprimir sus filas globales. Tampoco hay dificultad si la restricción a $Q$ tiene rango menor que tres y su ideal inicial es vacío.

## Ronda 3. Verificación de los desplazamientos de la serie

Para un soporte de rango tres sobre puntos de pesos $w_p$, la contribución en masa total $D$ es
$$
 \frac{t^D}{(1-t)^3}\prod_{p\ \text{del soporte}}(t^{-w_p}-1).
$$
Esto se obtiene sumando las selecciones no vacías de copias en cada punto. Para un soporte que cambia de estado, al pasar de la cuenta local a la global aparece exactamente el factor $t^{D-D_G}$. Los soportes que cambian no se cuentan dos veces porque los grupos son disjuntos. En rango local inferior a tres se usa la suma vacía de generadores de rango tres. Así se justifica el signo y el exponente de (2).

En el modelo sin rectas internas, ordenar las sueltas anteriores según una lista fija e insertar el centro en su lugar mantiene las ventanas. Localmente un soporte genérico se clasifica por su último centro. Debe contener al menos dos puntos anteriores distintos, cuya serie de rango dos es la de la escalera de sueltas. El factor del centro es $[w_a]$ y las letras posteriores aportan $t^{D_G-d_a-w_a}$. Esto prueba (1) en el modelo genérico también con uno o dos puntos en un grupo.

Para $U,V$ de masas $u,v$, separando en la coordenada de los cortes el tramo inicial de longitud $u$, se obtiene el rectángulo de lados $u,v$, la escalera de $U$ elevada en $v$ y la de $V$ trasladada en $u$. El cambio de una subcomposición de masa fija afecta solamente a su serie multiplicada por $t$ elevado a la masa de las partes exteriores. El factor acumulado de una sustitución en la fila de $a$ es entonces
$$
 t^{D-e_a-d_a-w_a}t^{e_a}=t^{D-D_G}t^{D_G-d_a-w_a}.
$$
Esta cancelación es independiente del lado elegido y de la posición de los grupos terminados. Aplicar (1) en cada grupo da exactamente (2).

## Ronda 4. Composiciones internas, elección de orden y peso libre

Con rango a lo sumo dos bastan los extremos de cada composición. El paso desde la composición vacía y la salida a cualquier lista individual satisfacen la misma ventana. Con rango tres y peso común $w$, comprobé en [D′, §§4 y 6.1](../../continuacion-2026-11-27/informe.md) que cada corte interno nuevo en orden de borrado es uno antiguo o uno menos. Invertir el recorrido da la ventana de anchura uno y dilatar la lleva a $w$. La convención de ejes de D′ intercambia las coordenadas de la escalera, lo que conserva la serie. El piso de borrado de índice $s$ tiene masa unitaria $|G|-s$ y factor $t^{s-1}$. Tras la dilatación el factor de traslado es $t^{w(s-1)}$ y se incorporan dos factores $[w]$ de la escalera y uno de la losa. Resulta (1). Las masas iniciales faltantes en sentido de inserción se completan con una parte o la composición vacía. No hay problema al asignar a esas composiciones el orden de nombres que exijan los $s_a$, dado que todos los pesos de ese grupo son iguales.

En la elección alternada, un grupo izquierdo termina con el menor máximo entre los disponibles y el siguiente empieza por su propio máximo. Un grupo derecho termina con el mayor mínimo y el siguiente empieza por su propio mínimo. Se obtienen los signos necesarios en todas las fronteras, también en caso de empate. Para una recta con un punto excepcional de peso libre al final basta que su cantidad de mixtas sea extrema. Si el punto es exterior a la recta, la salida a individuales se puede hacer hacia su grupo unitario. En ambas variantes la última fila solo recibe una ventana y no da ninguna. Con ello no se usa una cota para el último peso.
