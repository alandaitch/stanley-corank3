# Revisión independiente de Un pago por fila y Doce calendarios

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Revisé las reglas matemáticas y reconstruí los dos cálculos a partir de las definiciones. No consulté los programas de control del autor. Mi programa [revision_un_pago.cc](revision_un_pago.cc) reproduce los 18 valores de las dos tablas, con cero fallos en los diez tamaños de Doce. El [registro](revision_un_pago.log) corresponde a calendarios abstractos, sin enumeración de matroides. La comprobación de 12 a 21 depende del cálculo finito y, como en el borrador, se aplica a $2\le M\le a-1$. Las citas de resultados anteriores se usan como lemas.

## 1. Disponibilidad de pagos y parejas puras

En [Un pago por fila](UN_PAGO_POR_FILA.md), §2, las dos restricciones tienen distinto origen. Para $L_T\ge0$ hacen falta los emparejamientos reales de las filas iniciales. Para $D_T\le\lfloor o_T/2\rfloor$ basta sustituir $2\sum\lfloor n_T/2\rfloor=\sum n_T-o_T$ en $2Z_T+2P_T\le\sum n_T$. Esta última desigualdad cuenta cada terna $AAT$ en sus dos centros de $A$. Su validez no cambia al redistribuir las mixtas. Dada una distribución con $L_T\ge0$, pagar en una fila positiva de residuo par cuesta una pareja y en una impar ninguna. Por tanto la cuota de $D_T$ pagos impares es suficiente.

Verifiqué las modificaciones de §3 en el orden indicado.

- Un traslado de dos entre extremos a distancia al menos tres preserva la paridad de cada fila y la suma de los pisos para cada color. No sale de los límites de $x$ y disminuye estrictamente la suma de cuadrados.
- Frente a dos niveles con hueco, sustituir una copia de cada uno por el promedio cuesta una unidad solo al color cuyos residuos eran todos pares. En ese caso $o_T=0$ y $L_T\ge P_T$. Se hace el ajuste cuando ambos $P_T$ son positivos.
- Para tamaños iguales con mínimo cero, $M\le2k+o$ implica $h=M-k-o\le k$. Por $M\le a-1$ se conserva un cero. El límite $Z_T\le 2k+o-M$ se obtiene de $Z_T\le(2k+o)/2-P_T$ y $P_U\le(2k+o)/2$ para el otro color $U$. Al final hay al menos $M$ filas positivas.
- Si el primer nivel es impar y las dos cuotas impares agotan todas las filas impares comunes, su cantidad es positiva y par. Hay alguna fila par por $M<a$, necesariamente en el nivel siguiente. Cuando el mínimo es único, tiene que haber otra fila impar a distancia dos. Cuando el mínimo se repite, el nivel nuevo por debajo es lícito y tiene una sola fila. En ambos casos desaparecen dos residuos impares de cada color y se gana una pareja pura por color. Solo esta última operación puede producir cuatro niveles y entonces el primero es unitario.

En §4, con paridades coincidentes se reservan filas impares comunes. Si la primera es impar se necesitó justamente el último ajuste para evitar la igualdad crítica. Con paridades opuestas las reservas impares son disjuntas y retirar una primera fila impar deja al menos la mitad redondeada hacia abajo. Si hay varios ceros con tamaños iguales ya se garantizó la cantidad de filas positivas. Si los tamaños son diferentes, los ceros posteriores a la primera fila solo sirven al color grande. Con paridades coincidentes dejar $D_J$ unos al mayor conserva al menos $\lceil o/2\rceil$ unos para el menor, suficientes junto con los $k$ doses. Con paridades opuestas, o se agotan los unos y todas las filas disponibles para el mayor son impares, o solo se le ha retirado la primera fila impar. El total de pagos cabe en las filas posteriores a la primera.

El orden dentro de cada nivel es libre a efectos del consumo. Si un salto de dos no sale de la primera fila, solo pueden quedar dos niveles y a lo sumo un color con pagos. Se pueden mover al sufijo porque la disponibilidad crece y la paridad se conserva. Así un salto de dos nunca obliga a retirar un pago ni a cambiarlo por el otro.

## 2. Reemplazos, cortes e inventarios

Para verificar §5 usé $r_T=n_T-\mathbf1_{\text{etiqueta }T}$ como cantidad pura, descontando el pago actual. Conviene explicitar esa convención en el cambio de $C$ a $B$ a nivel constante. El residuo del color de salida es allí $n_T-1$. En particular si $n_T=1$ no se busca una suelta de ese color.

Si $x$ baja en $d$ unidades, el incremento de $r_T$ es $d+\mathbf1_{\text{antes }T}-\mathbf1_{\text{después }T}$, y análogamente para $U$. Verifiqué los cupos máximos usando esta cuenta.

- Sin bajada, comenzar un pago consume una suelta o una mitad de pareja. Cambiar de $T=C$ a $U=B$ libera una $T$ y consume una $U$. La primera completa una pareja si $r_T$ era impar, y en otro caso queda suelta. La segunda se toma de una suelta o de una pareja. En ambas ramas el aumento $u-t$ es no negativo y los demás incrementos completan $\alpha$ sin descensos.
- Con bajada de uno y pago conservado, incluidos dos ceros, cada color gana una letra pura. El caso de dos sueltas gana una pareja de cada color y los incrementos $\beta-\gamma,\alpha-\beta,\gamma$ sirven en cualquier orden. Iniciar el pago deja un único color con una letra pura nueva. Cambiar de color libera dos letras puras del anterior. Terminar el pago agrega dos puras del color anterior y una del otro. La rama con suelta de este último y $t>u$ da $\alpha-t,t-u,u$ y admite dos $A$ libres en vez de $AA$, simplemente abriendo la pareja al nacer.
- Con bajada de dos y pago conservado se agrega una pareja pura de cada color. Al iniciar un pago de $T$, $U$ gana dos letras puras y $T$ gana una. Sin suelta de $T$ los aumentos son $\alpha-u,u$. Con suelta y $u\ge t$ son $t,u-t,\alpha-u$. Si $u<t$ y la suelta es exterior, las sumas parciales desde ella son $t,u,\alpha$. En sentido inverso dan $\alpha-u,\alpha-t,\alpha$. Si la suelta queda entre ambas mixtas, las sumas $\alpha-u,\alpha+u-t,\alpha$ también están en la ventana.

En los dos casos de desplazamiento parcial con posible descenso local, los lugares antiguos modificados son mixtas cerradas o una suelta. No tienen cortes interiores adicionales. Los lugares intactos reciben un desplazamiento admisible incluso si contienen parejas abiertas. Los únicos lugares sustituidos que pudieron abrirse antes son los tres indicados en §5, y el corte tras la primera letra persiste con el desplazamiento de entrada. Para una pareja que debe durar varias filas, cerrar durante un prefijo y abrir en el sufijo evita perder un corte antiguo en una ocasión intermedia. La suma de intervalos enteros de cero a cada duración realiza todos los totales hasta el cupo. Las parejas internas contabilizadas se conservan al pasar de fila. Las aperturas posteriores se pueden decidir sobre el esquema ya construido.

## 3. Calendario largo

En una repetición de símbolo se agrega exactamente una $A$ libre. Si la cuenta exige una pareja nueva, antes de la llegada ya había al menos una libre sin pareja. Situarla junto a esa letra o convertir la suelta en pareja aumenta la masa en $\alpha$ y conserva los cortes. El paso a la fila de índice uno no admite creación de pareja interna bajo ninguna etiqueta. Esto justifica unir el primer nivel unitario al siguiente solo para la estimación en el caso de cuatro niveles.

Para un bloque de un mismo símbolo que empieza en el índice $i$, sea $h$ su indicador de pago y $g$ el número anterior de parejas. La primera fila del bloque conserva $g$. A distancia $j$ dentro del bloque el número de parejas es
$$
 \min\{g+j,\lfloor(i+j-h)/2\rfloor\}.
$$
El segundo límite ya es al menos $g$ al comienzo y crece en cero o uno por fila. Mientras el primer límite sea menor se puede agregar una pareja, y una vez alcanzado el segundo se lo puede seguir. Así se obtiene la fórmula sin recorrer elecciones de símbolo de una fila a la siguiente.

Mi cálculo largo agrega los nueve bloques por orden, el primero de longitud positiva y los demás de cualquier longitud no negativa. Para cada longitud acumulada y cantidad actual de parejas se retiene el mínimo costo $3\sum f_i+\sum h_i$. La fórmula anterior calcula el costo de añadir un bloque. Así se recorren todas las listas no decrecientes admisibles, incluso con símbolos ausentes. Para las longitudes 22 a 29 los excesos mínimos sobre $\binom a2$ fueron $3,12,23,33,45,56,69,81$.

Para extender el resultado, si hubo $d$ cambios hasta $i$, la cota $\lfloor(i-d-1)/2\rfloor$ se mantiene en un cambio. En una repetición solo puede aumentar en una unidad y el doble de su nuevo valor es a lo sumo $i-1\le i-h_i$. Por inducción se la alcanza. Con $d\le8$ queda $3f_i\ge3\lfloor(i-9)/2\rfloor\ge i$ desde $i=29$. Basta verificar 29 y 30, pues al avanzar dos índices el lado izquierdo de esta última comparación crece tres. Esto conserva la desigualdad para toda longitud posterior.

## 4. Reducción a tres niveles en Doce

En [Doce calendarios](DOCE_CALENDARIOS.md) el valor $N$ solo fija la suma de los niveles. Con paridades opuestas no se usan las correcciones que exigían igualdad de tamaños o paridades. Con paridades iguales maximizar los cupos equivale a minimizar el número de niveles impares contado con multiplicidad. Si $p+2\le m$, basta cero o uno por la paridad de $N$. En el otro caso, si $m=p+1$, cada nivel impar aporta a lo sumo uno por encima de $p$ y ningún par supera $p$. Por eso hacen falta al menos $R$ impares. El caso $m=p$ es constante.

El ajuste por falta de niveles positivos es el ya revisado. El segundo ajuste se entiende para exactamente dos niveles ocupados separados por dos unidades, sin fila en el medio. Conviene decirlo así para distinguirlo del tercero. En el segundo, ambos colores pueden perder una unidad de cupo porque $L_T\ge P_T\ge1$. En el tercero, por $o_T=2$ y $P_T\ge2$ queda $L_T\ge P_T-1\ge1$. En ninguno de los dos se agota el primer nivel par. Si el mínimo inicial resultó impar, o toda la lista es constante o se agotó el nivel $p$ con $R=2a-1$ en la primera rama. En este último caso hay una sola fila impar. En el constante la primera fila deja $a-1\ge M$ filas utilizables.

De este modo existe un reparto sujeto a las reglas del calendario. Esto justifica verificar solo estados realizables por algún calendario. No hace falta que cada estado enumerado venga de una geometría.

## 5. Verificación independiente de 12 a 21

Enumeré las tres longitudes $i,j,k$ desde el mínimo y las dos categorías iniciales entre cero, impar y par positivo. Usé la siguiente lista de descartes de forma para hacer reproducibles los conteos.

- Con ambas paridades iniciales impares se excluye $i>1$ si hay más de un nivel. Se admite $i=1$ aun con $k>0$. Esos casos adicionales no son necesarios por §4 y su inclusión reproduce la tabla.
- Si $i>1$, $j=0$, $k>0$, se descartan los estados con ambos pagos positivos. Si hubo un pago en el primer nivel, después del salto ya no hay ceros.
- Si ambas paridades iniciales son pares, $i>1$, $j=2$, $k>0$ y se piden al menos dos pagos de cada color, se descarta el estado por el tercer ajuste.

Por nivel enumeré las tres longitudes de los bloques sin pago, de pago $C$ y de pago $B$, respetando la primera fila sin pago, las prohibiciones y $M\ge2$. La fórmula de §3 da la oferta completa. Para cada estado de forma y cada par de totales, un calendario produce un rectángulo de exigencias simultáneas
$$
 0\le D_C\le\min(r_C,\lfloor o_C/2\rfloor),\qquad
 0\le D_B\le\min(r_B,\lfloor o_B/2\rfloor).
$$
Para cada valor fijo de $D_B$ se comparan dos intervalos iniciales de $D_C$. El primero es la unión que dan todos los calendarios. El segundo usa solo aquellos con oferta $G$ tal que
$$
 3G+2\ge\min\{\tbinom a2-M,\ a\lfloor(a-1)/2\rfloor\}.
$$
Esta desigualdad equivale al objetivo entero de Doce. Su segunda cota se obtiene sumando los límites de emparejamiento internos por punto y dividiendo por tres. Comparar los extremos de los intervalos verifica la existencia de un calendario suficiente para cada exigencia realizable. No hace falta calcular el máximo de la oferta en cada punto de la cuadrícula.

| Filas | Estados comprobados | Fallos |
|---:|---:|---:|
| 12 | 254936 | 0 |
| 13 | 391224 | 0 |
| 14 | 585295 | 0 |
| 15 | 850741 | 0 |
| 16 | 1212898 | 0 |
| 17 | 1690500 | 0 |
| 18 | 2320672 | 0 |
| 19 | 3128068 | 0 |
| 20 | 4165130 | 0 |
| 21 | 5463088 | 0 |

Reproducción en un solo proceso con C++17.

~~~sh
c++ -std=c++17 -O2 revision_un_pago.cc -o revision
./revision
~~~

## 6. Alcance

La primera fila admite la entrada de Dos primeras con las aperturas elegidas, y las reglas posteriores admiten cualquier orden inicial de bloques. Los únicos pagos superiores son los de los seis tipos enumerados en Un pago por fila. Con la cuenta de la pila virtual citada allí, las hipótesis sobre el rango, las rectas exteriores a $C$ y los pesos permiten usar la entrada y concluir la pureza. No se infiere de esta revisión ningún resultado para calendarios fuera de las condiciones enunciadas, en particular para $M>a-1$.
