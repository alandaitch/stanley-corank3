# Revisión de Tres pesos y dos clases inferiores de igual paridad

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Revisé el argumento en papel, sin leer código del autor. El examen se refiere a cómo se reúnen los calendarios y a la cuenta de parejas puras. Contribuí al calendario de cinco capacidades, por lo que su revisión independiente por otra instancia sigue siendo pertinente. Observé una salvedad en la elección del extremo de pago en la fila $h$ de ese caso. La compensación ya figuraba en el párrafo del auxiliar.

**Ronda 2.** Comprobé la rectificación de §4. La salvedad se enuncia ahora también al fijar la regla ordinaria. No quedan objeciones al argumento de integración.

## 1. Hipótesis y entrada

La desigualdad de pares de clases distintas cuenta dos pares $Ai$ por terna $Aii$ o $AAi$, y uno por cada $ABC$. La de pares internos de $A$ cuenta uno por $AAi$ y tres por $AAA$. Se conservan aun con rectas largas dentro de $C$. La paridad común hace admisible la cota superior $\min(b,c)$ al minimizar $s$. Así $\Delta<2a$. Un $R_i$ negativo sería a lo sumo $-2$ e implicaría $U_i+m_i<0$. Los $R_i$ son por tanto pares no negativos. En $\Delta=0$ los calendarios no necesitan letras liberadas. Si $Z=0$ cada centro admite a lo sumo $\lfloor b_i/2\rfloor$ parejas puras del color, como pide la referencia.

Al recibir la palabra de Dos lados se puede elegir una pareja que toca las mixtas para la tarea que corresponda, reservando las demás por conteo. Cuando $R_i=0$ y no hay ni siquiera una permanente, el tramo puede comenzar junto a las mixtas, sin contacto temprano. Un choque de inserciones en un mismo hueco exterior se evita colocando cada una junto a la letra a la que sirve. La prueba usa solo pesos ordenados y positivos, también con empates.

## 2. Una mixta y recuperación simultánea

Si $G_i\le m_i$, la oferta pura es al menos $aR_i/2-m_i+G_i\ge U_i$. Con $R_i=0$ esto implica $G_i=m_i$ y $U_i=0$ en esta rama. El color que usa auxiliar exige al menos $a/2$ pagos y por $d<a$ no puede tener $R_i=0$.

Si $G_i>m_i$, que $b_i=1+2q_i+R_i$ da $U_i\le aq_i+aR_i/2$, luego hay una permanente. Para ponerla junto al tramo no hace falta contacto temprano con otra pareja, pues $g_i=m_i$. En numeración inversa la letra de capacidad $w$ falta en $a-w=v$ filas. Ahí se puede cerrar la pareja pura de esa permanente. Entre $v+1$ y $\min(w,d)$ se la puede cerrar además siempre que no se use un pago residual. Al mover el pago de $A_w$ al extremo liberado se pasa de un tramo de $k$ letras a otro de $k+1$ del que se retira una letra exterior. Quedan $k$ consecutivas, incluso si $k=0$. Se preserva cada cupo interno. La oferta recuperada es al menos
$$
 \max(v,\min(w,d))-m_i\ge\lfloor d/2\rfloor-m_i\ge G_i-m_i.
$$
Esto vale también si ambas permanentes se ajustan en una misma fila. Usan las dos letras distintas de la mixta abierta.

## 3. Conversión y permanente de C

Para $\epsilon=1$, en la primera transición el orden es $B,C,B,C$ y se cierra el par central $CB$. En la segunda se lee esa pareja como $BC$ y el orden es $B,B,C,C$. Cada paso conserva todos los cortes necesarios por la regla de orden maestro. Hay una fila intermedia disponible aun con $\Delta=2a-3$. No se usa en ella ningún contacto liberado.

En la transición directa los cortes fuera de $XX$, incluidos ambos extremos, se trasladan igual que en el orden maestro porque la masa del tramo se conserva. Si el ingreso es por la derecha, el corte tras $BB$ se mantiene incluso con un pago en la primera $B$ y otro en la última $C$. Si es por la izquierda basta que quede el corte tras la primera $B$. Las diferencias respectivas son $\beta-\gamma$ y $\alpha-\gamma$. Una llegada del tramo $B$ puede pagar sobre la primera $B$ en la fila $d$. Una llegada de permanente de $B$ permite abrir el $BB$ y recuperar una pareja en la fila $a$ del propio permanente, que estaba excluida del presupuesto.

**Permanente de $C$.** La elección se hace antes de construir la pila. Se asigna la pareja contigua al tramo $C$ al par de capacidades que contiene $d$. La letra $C_1$ más próxima al tramo no se usa para la permanente en ninguna fila de índice mayor que $d$. Si $a-d>d$, la otra capacidad ya puede estar presente, pero cobra contra $C_2$. Si $a-d<d$, ambas están ausentes hasta el cambio. En ambos casos los cobros tempranos del tramo se pueden hacer contra $C_1$. En $[1,d]$ todos los pagos ordinarios de ese lado se han reservado contra la letra de la pareja liberada. En particular $C_1$ queda libre para $A_d$ desde su llegada. El conteo de $a$ cobros de la permanente no cambia. Esta pareja no se contaba en los $aR_C/2$ lugares puros. Si antes la pareja contigua estaba entre las no elegidas, queda otra no elegida por el intercambio y se mantiene la misma cantidad de lugares puros. Si $R_C=0$, no hay cobros tempranos y tampoco auxiliar exterior.

El eventual auxiliar exterior de $C$ usa un borde de una pareja no elegida. Cada pago suyo cuesta a lo sumo una pareja pura. Aunque quede a la izquierda de las mixtas, ninguna capacidad de ese auxiliar es $d$, que ya pertenece a la permanente. Por ello no afecta el corte especial. Un auxiliar del lado de $B$ nunca necesita este traslado.

## 4. Auxiliares y última unidad de déficit

Para $D=5$ y llegada auxiliar de $B$ en la conversión directa hay dos tamaños posibles. Si llega $v<h$, el tramo central de tamaño uno ya puede cobrar contra la letra liberada. Si llega $H>h$, abrir $BB$ cuesta una activación adicional. En $h$ se hacen dos cobros contra los dos lados de una sola pareja exterior y se ahorra exactamente la unidad necesaria. Es aquí donde se cambia la regla ordinaria. Con $R_i=0$ el auxiliar entra después de la liberación, pues $H<n\le d$. Aun perdiendo todas las parejas puras desde esa llegada quedan $d-H\ge d-n$.

Con dos máximos y $D\ge6$ la capacidad 2 queda libre para situarla a la derecha. Si $d\le a-2$ ambos $R_i$ son positivos. Para $d=1$ coincide la llegada auxiliar con la conversión, pero la capacidad $a-2$ ya ofrece el pago de $B$ por dentro. Para $d=a-1$ la llegada en el cambio es la de $C$ y el auxiliar posterior puede ir entre las parejas liberadas.

En $\Delta=2a-1$ se tiene $s\ge2$ y el lema de entrada con $s-2$ mixtas acepta también cero. En cada color hay dos letras puras adicionales. Las dos parejas elegidas aportan $a-1$ cupos cada una antes de las pérdidas por pagos. En la fila 1 se cierra $X$ con las dos letras interiores. Al introducir el auxiliar de cinco capacidades dentro del propio par, la letra interior sigue tocando la del otro color. El auxiliar usa $AA$ en la última fila y puede cobrar los pagos anteriores mirando hacia la letra interior. Con dos máximos, la capacidad 2 cobra con la segunda $B$ en la fila 2 y queda suelta en la 1. No se pierde otro cupo por esa inserción, pues la primera $B$ ya estaba dedicada a un pago en ambas filas.

Así, en todos los casos se cubren simultáneamente las demandas virtuales de los dos colores y las parejas internas. El alcance depende de los lemas de entrada, de los calendarios numéricos citados y de la pila virtual previa. La nota impone la paridad común y $D\ge5$.
