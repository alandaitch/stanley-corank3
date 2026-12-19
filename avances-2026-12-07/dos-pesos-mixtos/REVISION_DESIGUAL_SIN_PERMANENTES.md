# Revisión de las paridades distintas sin pagos permanentes

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una falla en [Desigual sin permanentes](DESIGUAL_SIN_PERMANENTES.md), con $a\ge13$, $P_B,P_C<a$ y las hipótesis de rectas allí fijadas. Revisé el argumento en papel, sin consultar código del autor. La primera opción de [Entrada desigual](ENTRADA_DESIGUAL.md) basta. Al final doy una variante independiente del recuento que baja la cota a diez sin enumeración.

## 1. Equilibrado e inventarios

En una fila real con centro en $A$ las mixtas usan letras inferiores por parejas disjuntas. Por tanto el número de puras del color $i$ no supera $\lfloor(b_i-s_j)/2\rfloor$. Al reemplazar $u,v$ con $u-v\ge3$ por $u-2,v+2$, ambas cantidades siguen en el intervalo original y la suma de cuadrados disminuye en $4(u-v-2)>0$. El cambio de los dos cupos puros es $+1,-1$ para cada color. La suma y las paridades se conservan. No hace falta que cada fila equilibrada sea un emparejamiento de la geometría real, pues solo se transportan los cupos totales. El máximo final es positivo por $Z>0$ y la amplitud es a lo sumo dos. Si es uno no hay filas de cantidad negativa.

Con $b_T=s+2p_T$ y $b_J=s+2p_J+1$, las tres posibilidades por fila dan los cupos puros
$$
 (p_T,p_T,p_T+1),\qquad(p_J,p_J+1,p_J+1).
$$
Por otra parte $2U_i+2m_i+Z\le ab_i$. Tras descontar $ap_i$, las cotas enteras resultan $z+\lfloor y/2\rfloor$ y $y+z+\lfloor(x+z)/2\rfloor$. Así obtuve las cuatro desigualdades de (1) por separado. El conteo de pares de $A$ da $m_T+m_J+3F\le\binom a2$.

## 2. Disponibilidad y prioridades simultáneas

La distinción $T,J$ viene de la paridad y no de los pesos. Comprobé los dos órdenes. Si $T=B$ la suelta $C$ queda a la derecha de la mixta o de las dos mixtas. Si $J=B$ la suelta $B$ queda a la izquierda. En ambos casos el tramo de $J$ toca la suelta por fuera. La suelta se puede usar al principio sin abrir una pareja pura. En la fase central puede emparejarse con la otra letra de $J$ que queda libre junto a ella. En la fase final, entre tres letras seguidas queda una pareja si la suelta paga. La modificación puntual al convertir directamente se cuenta en §3.

En $T$, la fase central ofrece una suelta recién liberada y por tanto un pago gratuito. En las demás fases un pago gasta a lo sumo una pareja. Si una demanda es menor que la reserva de pagos gratuitos indicada por (1), se la puede ejecutar íntegramente gratis. De lo contrario quedan al menos tantos lugares puros como $U_i$ al descontar la diferencia. Esta comprobación usa ambas desigualdades de cada color, en particular cuando la demanda es cero.

La primera letra de $J$ permite hasta $x-1+z$ pagos gratuitos, suficientes porque $x+z\ge1$. Para $T$, a partir de la tercera fila quedan al menos $\max(0,y-1)$ intermedias y todas las finales cuando $y>0$. Esta oferta central alcanza $\lfloor y/2\rfloor$. Si $p_T=0$ y $y>0$ el máximo de $m_T$ es $z+\lfloor y/2\rfloor$, y si $y=0$ hay $\min(z,a-2)$ finales para la demanda ordinaria. La prioridad por las filas centrales no impide usar las finales necesarias.

Cuando $m_T=a-1$, con $p_T>0$ el auxiliar puede usar la otra mitad de la pareja temprana, incluso si el tramo ordinario toca esa pareja en la misma fila. El gasto es a lo sumo uno por pago, con posibles coincidencias que solo ahorran lugares. Con $p_T=0$, $z+\lfloor y/2\rfloor=a-x-\lceil y/2\rceil$ obliga a $x=1,y=0$. El auxiliar llega en la última fila, cuando ya es posible insertarlo entre las dos parejas liberadas. Las dos letras de $T$ están disponibles para los dos pagos simultáneos. No se usa ninguna de las tres letras de $J$.

## 3. Ventanas

El paso con una sola mixta distinguida consiste en abrirla. Con dos mixtas y fase central no vacía se pueden cotejar los pasos sobre $BCBC$ y $BBCC$. La reorientación de la mixta cerrada central no altera sus cortes. En ambos pasos la llegada adicional de $A$ ocurre por inserción, manteniendo el orden de las letras ya presentes.

Si hay conversión directa, los únicos cortes internos viejos del bloque de dos mixtas que requieren atención se reducen al punto medio. Para llegada a la derecha siempre queda la frontera de los dos colores liberados, con avance $\beta-\gamma$. Para llegada a la izquierda el corte tras la primera $B$ liberada tiene avance $\alpha-\gamma$. Ambos se hallan en $[0,\alpha]$. Los cortes de los bordes pueden usar la regla ordinaria de inserción y cierre de parejas, aun cuando la nueva pareja atraviese el borde.

Si $T=B$ se puede exigir el pago ordinario allí. Si $m_T=0$ se coloca el tramo sin demanda en la cola derecha, tal como permite el texto. No hay prioridad de pagos gratuitos para $T$ con $y=0$. Si $p_T=0$ la fila de conversión ya está en el intervalo de disponibilidad pertinente cuando llega una letra de ese tramo. La llegada del auxiliar exterior ocurre cuando el tramo está presente. Si $J=B$, el pago puede omitirse en la conversión para $m_J\le\lfloor a/2\rfloor$, dejando el corte tras la primera liberada mediante la pareja con la suelta previa. Los demás pagos caben en las otras $a-2$ filas. Si $m_J>\lfloor a/2\rfloor$, la cota $U_J+m_J\le ap_J+z+\lfloor a/2\rfloor$ permite abrir una pareja pura. Es importante descontar solo esta excepción, pues en las demás filas finales basta la pareja entre las dos letras liberadas.

## 4. Parejas internas y cierre

La suma disponible $S_0$ tiene la misma paridad que la cantidad final de sueltas $L_0$. Si $S_0=3u+r$, $0\le r\le2$, se necesita $L_0\le u+r$. La condición $3L_0\le S_0+4$ basta, pues para $r=0$ la eventual unidad adicional tiene paridad imposible. Las cotas sobre ambos tramos dan
$$
 3L_0+m_T+m_J\le6a-9+m_T-2m_J\le7a-10.
$$
La desigualdad $\binom a2\ge7a-14$ empieza a valer en 13 y la diferencia crece desde allí. Así se pueden elegir los $F$ cierres internos necesarios y abrir el exceso sin restituir pagos. Las aperturas de los cierres puros sobrantes mantienen los testigos. La comprobación de la entrada, el pegado de la base y la cuenta de la serie son los de las referencias del borrador. Para $Z=0$ vale la remisión a Mixtas constantes porque $U_i\le a\lfloor b_i/2\rfloor$ por centro.

## 5. Variante para $a\ge10$

Esta sección es adicional a la revisión. Para $N=a-2$, $e=\lfloor N/2\rfloor$ y $m_T\le N$, el tramo ordinario de $T$ tiene longitudes sucesivas $1,\ldots,N$. Exactamente $e$ son pares. Al retirar un extremo en $m_T$ filas quedan a lo sumo $N-|m_T-e|$ longitudes impares, pues para volverlas todas impares habría que pagar precisamente en las $e$ filas pares. En consecuencia $3L_T+m_T\le3N+e$. Si $m_T=a-1$, hay auxiliar y todas las filas del tramo ordinario tienen pago. La última longitud se reduce en una unidad por el auxiliar. Se tiene $L_T\le e+1$, que sigue dando $3L_T+m_T\le3N+e$ para $a\ge10$. Así basta
$$
 \binom a2\ge6a-13+e-2m_J.
$$
Esto cubre $a\ge12$, también $a=11,m_J\ge1$ y $a=10,m_J\ge3$.

Para $a=10,11$ y $m_J\le2$ asignamos a $J$ las capacidades $a-1,a-3$. El tramo de $T$ conserva la capacidad $a-2$, por lo que no pierde ninguna fila disponible ni el auxiliar de capacidad uno si es necesario. La prioridad de pagos de $J$ sigue siendo realizable. Con $y=0$ y $J=B$ puede llegar ahora por la izquierda la primera o la segunda letra del tramo. En ambos casos se omite el pago de esa fila y se usan las demás, suficientes para $m_J\le2$. Si el tramo se deja sin demanda y se traslada a la cola no hay tal llegada. Las demás ventanas conservan sus testigos.

El tramo de $J$ tiene una sola letra en dos filas y dos en las demás donde está presente. Quedan a lo sumo $2+m_J$ sueltas. Así
$$
 3L_0+m_T+m_J\le3(N+2+m_J)+a-1+m_J
 =4a-1+4m_J\le\binom a2+4.
$$
Esto concluye la variante sin enumeración.
