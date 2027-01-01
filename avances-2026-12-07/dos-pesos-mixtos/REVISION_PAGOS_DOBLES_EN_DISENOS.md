# Revisión de pagos dobles en diseños

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisión independiente de [Pagos dobles](PAGOS_DOBLES_EN_DISENOS.md), en dos vueltas.
El criterio suficiente y la aplicación del §6 quedan conformes.
La prueba no requiere los cálculos de control.

## Primera vuelta

Volví a deducir las estimaciones con las capacidades retiradas ordenadas por fecha.
Antes de cada ronda, toda ausencia por debajo del máximo libre proviene de reserva.
Un nivel solo sale una vez y pide a lo sumo dos reservas, además de las dos copias para cada uno de los dos niveles iniciales.
Resultan a lo sumo $2(h-2)+4=2h$.
Para un par fijo de niveles todavía vivos, las distancias entre capacidades regulares de rondas anteriores suman a lo sumo el número de rondas regulares más $2h$.
Los intervalos de esas distancias son disjuntos.
Las primeras etiquetas regulares son enteros distintos positivos de suma acotada por $R_1^e$ en su color.
Esto da (2) y (3) y justifica que el prefijo de deudas altas sea consecutivo.

La cola con primera entrada $Q_*$ solo llega de una ronda con $F'\ge32h$.
Si el último nivel vivo pagó regularmente sobre una deuda $v$, entonces $v>2F'-18h$ y el nivel siguiente salió de una deuda a lo sumo $v-D$.
Por tanto $\nu_p-Q_*>D/2-11h$.
Además $Q_*\le F'-9h-1\le F-7h-1$, de modo que el último pago regular respeta la cola incluso si no hay salidas nuevas.
La nota ya precisa esta situación.

En el barrido descendente, los candidatos de la segunda parte de cada pago doble empiezan en
$\min(\lceil\nu_i/2\rceil-1,\nu_i-Q_*-1)$.
La separación de estos valores supera $5h$ y todos admiten restar $5h$ sin anularse.
Por ello, hasta el primer fracaso hipotético, ninguna reserva pudo provocar dos rechazos en la misma función.
Los rechazos totales suman a lo sumo $4h$.
Se pierden adicionalmente menos de $h$ unidades por imponer orden estricto de las primeras partes, incluso cuando sus cotas inferiores coinciden.
Las reservas tienen así los valores exactos, salvo los duplicados.

Para la etapa final usé la identidad (6) con los pagos de cola descontados desde su reserva.
En la entrada, la suma de las dos progresiones de diferencia $D$ da $D p_*(p_*-2)/4\le T$.
Por arriba $\sum f\le\binom{F+1}2+2hF<576h^2$ y $W\le R+10h\le b$.
Así $p_*\le P$.
Los pagos regulares de las dos etapas y los duplicados de las salidas tempranas quedan conjuntamente cubiertos por $R+10h$.
Solo se agregan las reservas tardías, con exceso hasta $2h(p_*+2)$.
En una primera falta de capacidad $\sum f\le\binom{p_*+1}2+2hp_*$, lo que contradice (6) y (1) al quedar deuda positiva.
Las etiquetas de salida tardía quedan por debajo de su capacidad de referencia y superan la cola anterior si existe.
La reserva mínima preserva las demás asignaciones posibles por intercambio.

En el plano proyectivo, $R<2q^{3/2}$ se obtiene de $n(q-1)=q^3-1$.
Para $q\ge2048$ se cumplen $D\ge q^2/4\ge40h$ y $P\le193$.
La constante del término lineal de (1) es $28+8\cdot193=1572$ y el término constante es $\binom{194}2=18721$.
Los dos colores de las rectas dan las cadenas requeridas por [Reparto global, §3](REPARTO_GLOBAL_DE_INCREMENTOS.md).

## Segunda vuelta y controles

El [programa independiente](revision_pagos_dobles_en_disenos/control.py) y el [registro](revision_pagos_dobles_en_disenos/control.log)
se prepararon antes de leer el programa del autor.
Uso el máximo libre y el conjunto de ausencias debajo de él, con suma y exceso actualizados a cada pago.
Contabilizo por separado las etiquetas al emitir la cadena y la deuda pendiente al reservar las capacidades.
Compruebo los intervalos, el orden de cada cadena con su cola y las sumas por nivel.

Probé una partición de las rectas de planos proyectivos en dos cantidades que difieren en uno.
Para $q=2048$ se cumplen las hipótesis y resultan 4.004 salidas dobles, desplazamiento máximo tres y desperdicio 11.512.
Como ensayos fuera de (1), también funcionaron $q=256,512$ con estos repartos.
No se extrae una conclusión para otras particiones de esos órdenes.

Releí todos los apartados tras las precisiones sobre la cola y el desperdicio, comprobé el programa del autor y reproduje ambos registros sin diferencias.
En particular, en el ejemplo afín recortado las $q/2$ bajas en una recta afectan $q^2/2$ rectas de otras direcciones y las $q-1$ paralelas restantes siguen completas.
Los programas prueban la etapa de cadenas, sin construir la tabla expandida.

## Ampliación del §8

Conforme en ambas vueltas.
Comprobé el caso de dos cantidades mayores o iguales a $100q$ con $D\ge80q$.
Para $x=\sqrt q>90$ se tiene $1+\sqrt{1+576x^2/5}\le54x/5$ y $(442/5)x+87<x^2$.
También $(54x/5)(54x/5+1)/2\le59x^2$.

Con $q\le B<100q$, un pago regular reduce en uno la diferencia de deudas vecinas y las demás deudas salen.
Así las deudas vivas en la ronda que sigue a $t$ rondas previas tienen diferencia $B-t$.
El límite de rondas se sigue de $11(q-11)>10q$ y $102(q-102)>100q$.
Las reservas se mueven a lo sumo $q$ lugares.
Por ello, para contar las que caen en un intervalo de longitud $2q$ basta contar las deudas en el intervalo ampliado $q$ lugares hacia la izquierda.
El espaciado permite cuatro o una por ronda según el tramo, más un único duplicado final.
Para los cargos regulares ese duplicado todavía no ocurrió.
Las cotas de (7) se siguen de $4\binom{11}2\le\binom{102}2=5151$ y $102+5151q+103q\le5255q$.
Si $B<q$ basta la reserva de la cadena entera con a lo sumo una unidad de exceso.

Para el color restante la igualdad de (6) descuenta $W_0$ de $b$.
Las retiradas regulares del primer color cubrieron segmentos iniciales del orden disponible y las reservas de ambos tramos juntas siguen dentro de $2h$.
Se mantienen las cotas de separación y desperdicio.
El paso $D\ge q^2/4$ resulta ya de $n-B>q^2-99q$, $2h=4q$ y $R<2q^{3/2}$.
El presupuesto adicional de $5255q$ cabe para $q\ge8192$.

El [control suplementario](revision_pagos_dobles_en_disenos/minoria.py) recorre diez cantidades minoritarias a orden 8192, usando la clase de capacidades del control principal.
Su [registro](revision_pagos_dobles_en_disenos/minoria.log) incluye 101 rondas y desperdicio 31.081 al tomar $B=100q-1$.
Se comprobaron las sumas de cadenas del color menor y las hipótesis para el mayor, sin generar las cadenas del color mayor.
Después revisé el código suplementario del autor y reproduje ambos registros suplementarios.

## Apartado de recortes

El §9 también queda conforme en ambas vueltas.
La diferencia de demandas iniciales de los niveles $i-1$ e $i$ cuenta tamaños al menos $i+1$.
Siempre que ambos niveles estén presentes se cuentan por tanto todas las rectas del color salvo a lo sumo una.
Solo el último nivel podría empezar por debajo de $12h$.
Aun al reservar ese nivel por separado, resta una capacidad suficiente porque quedan al menos $F-2h$ libres de entrada en la operación.
La cola de cobros dobles concluye en el nivel anterior al especial y se mantienen las comparaciones estrictas.
El sobrecoste conjunto es a lo sumo $4h$.

Para una minoría con $B\ge q$ se mantienen los espaciados usando $B-1-t$ tras $t$ rondas.
Las dos cotas de rondas siguen de $11(q-13)>10q$ y $102(q-104)>100q$.
Con esta modificación las cuentas de intervalos del §8 no cambian.
Verifiqué en particular que para $x=\sqrt q>90$ se tienen $(442/5)x+95<x^2$ y $2x+6835+18721/x^2<x^2$, suficientes para el presupuesto final.

El [control de recortes](revision_pagos_dobles_en_disenos/recortes.py) y su [registro](revision_pagos_dobles_en_disenos/recortes.log)
cubren cuatro recortes afines y cuatro proyectivos a orden 8192, todos con dos colores de al menos $100q$ rectas.
Se verificaron los parámetros, las cotas de entrada y la primera ronda de cada color por separado, arrancando cada color con las capacidades completas para estudiar la reserva especial.
En cuatro casos ambos colores activaron esta reserva.
A continuación revisé y reproduje el control en C++17 del autor, que encadena los dos colores hasta el final en dos perfiles propios.
Ambos registros de este apartado se reprodujeron sin diferencias.
