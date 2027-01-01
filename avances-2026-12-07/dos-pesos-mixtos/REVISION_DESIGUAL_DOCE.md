# Revisión del caso de tres a doce sin permanentes

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** Reproduje las 38 804 soluciones ordinarias y las dos excepciones de [Desigual doce](DESIGUAL_DOCE.md) con un [programa propio](revision_desigual_doce.py) y su [registro](revision_desigual_doce.log). No consulté el código del autor. La cuenta independiente maximiza la oferta interna para cada tramo por cuatro categorías de filas. Las dos excepciones del calendario ordinario se resuelven por las construcciones manuales del borrador. No encontré una laguna en la reducción ni en el cierre del caso $3\le a\le12$.

## 1. Parámetros y geometría

La reducción por transferencia de dos mixtas conserva los cupos puros de ambos colores según [la revisión del caso grande](REVISION_DESIGUAL_SIN_PERMANENTES.md). Cuando $s=1$ solo hay dos niveles. Para $s\ge2$ se usa la misma primera opción de Entrada desigual y se distinguen dos mixtas. Los pagos ordinarios de cada color usan a lo sumo una letra de su tramo por fila. La letra se puede elegir en el extremo correspondiente a la pareja externa o a la letra liberada. Las demás siguen consecutivas. Un cambio de extremo de pago entre filas no altera el orden de las letras.

El límite conservador $m\le z+\lfloor y/2\rfloor$ permite tratar toda esa región como si no hubiera pareja exterior de $T$. En el complemento, la desigualdad $U_T+m\le ap_T+z+\lfloor y/2\rfloor$ prueba que la pareja existe. La suelta de $J$ siempre está disponible. Los mínimos gratuitos $g_T,g_J$ cubren exactamente la necesidad que resulta de los dos límites puros y los dos de pares entre clases. Se descuenta como máximo una activación pura por cada pago que no se declaró gratuito.

Con $a\ge4$ y $m=a-1$, la capacidad 1 se retira antes de distribuir las demás. Si $m\le z+\lfloor y/2\rfloor$ entonces $1\ge x+\lceil y/2\rceil$ fuerza $x=1,y=0,z=a-1$. El auxiliar interior llega después de la conversión y puede usar la otra letra liberada. Si no se cumple el límite, existe una pareja exterior para colocar el auxiliar por fuera. Aun con pago ordinario simultáneo, las dos letras inferiores usadas son distintas. La demanda gratuita ordinaria se mantiene en $g_T$ calculada sobre $m$ completo.

En la conversión directa importa a qué lado llega la letra de capacidad $z$. Para $B=T$ con llegada izquierda se obliga al pago ordinario sobre la primera $B$ liberada, incluso si llega allí el auxiliar exterior. Para $B=J$ con llegada izquierda y $n\le\lfloor a/2\rfloor$ se prohíbe el pago en esa fila y se conserva la pareja con la suelta. Si $n$ supera el límite, las desigualdades dan la unidad de margen para perder esa pareja cuando se paga. Los avances posibles del corte central viejo son $\alpha-\gamma$ a la izquierda y $\beta-\gamma$ a la derecha. Los demás cortes, incluso si se cierra una pareja a través de un borde del núcleo, se sirven por el orden maestro.

## 2. Comprobación independiente

Usé Python 3.10 o posterior y solo la biblioteca estándar. Se reproduce con la orden siguiente.

~~~sh
python -B revision_desigual_doce.py
~~~

Para $a\ge4$, el número de datos es
$$
 a^2\left(\binom{a+1}2+a-1\right).
$$
Hay $\binom{a+1}2$ ternas $x,y,z$ con $x>0$, y las $a-1$ de conversión directa se cuentan otra vez para el segundo color de $B$. Todas las parejas $m,n$ tienen suma a lo sumo $\binom a2$. Con $a=3$ se elimina únicamente $m=n=2$, así que hay $8\cdot8=64$ datos. No hace falta verificar realizabilidad geométrica de cada dato porque la enumeración contiene a todos los que sí pueden presentarse.

Para cada dato recorro las posibles cantidades de letras del tramo de $J$ y las combinaciones de capacidades de ese tamaño, tras apartar el eventual auxiliar. El complemento va a $T$. Cada capacidad $w$ incrementa las disponibilidades en las filas $1,\ldots,w$. En cada tramo, con $k_j$ letras en la fila $j$, la oferta inicial es $\sum_j\lfloor k_j/2\rfloor$. Si hay un pago forzado, compruebo que esté permitido y tenga letra, reduzco la demanda y la eventual cuota gratuita, y descuento una interna solo cuando $k_j$ es par. Esa fila se retira de la elección posterior. Las filas prohibidas para pagar conservan su capacidad interna.

Clasifico las filas aún elegibles en gratuitas y de pago con pérdida pura, cada una subdividida en impares y pares según $k_j$. Sean $G,P$ los tamaños totales de ambas clases y $G_o,P_o$ los correspondientes tamaños impares. Con demanda residual $r$ y mínimo gratuito $g$, los números posibles $u$ de pagos gratuitos son exactamente los enteros de
$$
 \max(g,r-P)\le u\le\min(r,G).
$$
Un intervalo vacío descarta esa división. Para cada entero del intervalo, la menor pérdida de cierres internos es
$$
 \max(0,u-G_o)+\max(0,r-u-P_o).
$$
En efecto, pagar una vez en fila impar mantiene todos los cierres internos posibles y pagar en una par cuesta uno. Ambas clases son disjuntas y todas las filas elegibles tienen alguna letra. Tomo el mínimo sobre $u$ y resto esa pérdida de la oferta. Las elecciones de ambos tramos no compiten por letras, así que se suman sus máximos. La división sirve si se llega a $\lfloor(\binom a2-m-n)/3\rfloor$. Esto verifica la existencia sin depender del desempate del programa original.

| $a$ | Datos | Éxitos ordinarios | Excepciones |
|---:|---:|---:|---:|
| 3 | 64 | 62 | 2 |
| 4 | 208 | 208 | 0 |
| 5 | 475 | 475 | 0 |
| 6 | 936 | 936 | 0 |
| 7 | 1 666 | 1 666 | 0 |
| 8 | 2 752 | 2 752 | 0 |
| 9 | 4 293 | 4 293 | 0 |
| 10 | 6 400 | 6 400 | 0 |
| 11 | 9 196 | 9 196 | 0 |
| 12 | 12 816 | 12 816 | 0 |
| Total | 38 806 | 38 804 | 2 |

## 3. Verificación de las excepciones

En ambos datos $a=3,x=2,m=2,n=1$. De $3F\le3-2-1$ sale $F=0$. La cota para $U_T+m$ obliga a $p_T\ge1$. Con un pago de cada lado por fila y sin auxiliar, la capacidad 2 tiene que ir a $T$ y la 1 a $J$.

Para $y=1,z=0$ la fila de índice 1 sería la única disponible para $J$ y caería en II, donde falta el pago gratuito requerido. Usar I, II, I mantiene los inventarios. El primer pago de $T$ usa la liberada, el segundo la pareja exterior. La letra de $J$ en II queda disponible para la pareja pura y el pago de $J$ se desplaza al último nivel I. En la vuelta se usa la orientación interna $CB$ de la mixta intermedia de $BXC$, de modo que el orden abierto es $BCBC$ en ambas filas. Para $s=1$ basta $BC$. Se verifica así el cierre de vuelta sin permutar letras.

Para $y=0,z=1$ y $J=B$, el ingreso de la capacidad 1 por la izquierda en la orientación inicial prohibiría el único cobro de $J$. La reflexión completa de la entrada da $CC\,XX\,B$. La capacidad 2 está a la izquierda de la pareja $CC$ previa y paga dos veces. La 1 llega por la derecha de la $B$ suelta y paga allí. En ese paso se conserva el orden de conversión $XX$ a $BBCC$, aun habiendo reflejado la entrada. La frontera nueva sirve con avance $\beta-\gamma$. Las parejas liberadas pueden cerrarse ambas y el coste de dos lugares de $T$ está cubierto por (1) del caso grande.

Los dos cambios conservan $Z$ y el número de filas de cada nivel. Las aperturas hasta alcanzar $U_i,F$ exactos y el empalme con la base usan las mismas reglas que el caso grande. Esta revisión no establece una extensión a pagos permanentes.
