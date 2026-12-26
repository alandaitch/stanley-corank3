# Una terna con dos puntos de la clase superior, sin cota de tamaños

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Proposición.** Sea $N$ un matroide simple de rango tres con tres clases no vacías $C,B,A$ de pesos enteros positivos $\gamma\le\beta\le\alpha$ y tamaños $c,b,a$, con rectas arbitrarias contenidas en $C$ y todas las otras rectas de tamaño a lo sumo tres. Supongamos que hay a lo sumo una terna con exactamente dos puntos en $A$. Se concluye que el vector $h$ del dual de la expansión es una O-sucesión pura. Esto incluye el caso $a=2$.

El caso cero ya está en [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) (SC). En el otro caso sea $T$ el color del tercer punto de esa terna y $U$ el color inferior restante. Escribimos $t,u$ para sus pesos, $m_T,m_U$ para sus tamaños. Denotamos $X=[TU]$.

## 1. Columnas superiores

Para cada punto de $A$, contamos las $s_i$ parejas $X$ de su emparejamiento real sobre los puntos inferiores. Equilibramos por transferencias de dos de la mayor a la menor cuando difieren en tres o más, como en [Tres colores con dos puntos del color inferior](TRES_COLORES_PARES_INFERIORES.md) (PI), §2. La amplitud final es a lo sumo dos. Se conservan las paridades y los totales de cupos puros $\sum_i\lfloor(m_V-s_i)/2\rfloor$ para $V=T,U$.

En las dos filas de los extremos reales de la terna distinguida, una letra $T$ no estaba disponible. Si alguna de las dos cantidades originales $m_T-s_i$ era par, la demanda real de $TT$ es al menos una unidad menor que el cupo total. Podemos reservar para el final una fila de $s_i$ mínimo. Tiene $m_T-s_i\ge1$ porque el promedio de los $s_i$ es estrictamente menor que $m_T$. Si ambas cantidades eran impares, reservamos la menor de las dos $s_i$ de esas mismas filas tras equilibrar. Conserva paridad impar de $m_T-s_i$. En ambos casos queda alguna otra fila con $s_j\ge s_i$ y el cupo puro sigue alcanzando al restar una letra $T$ solo en la última.

En las $a-1$ filas iniciales usamos los números restantes en orden creciente. Aquí se aplica SC en sentido de inserción, usando para el lema de entrada el mínimo de estas filas. Las transiciones entre palabras inferiores son las de SC si el prefijo que hay que pagar en $B$ excede ese mínimo, y las de PI y [Cinco tipos en tres colores](CINCO_TIPOS_TRES_COLORES.md) en otro caso. Solo importan las cantidades de cada columna y la amplitud a lo sumo dos. Se usan los cupos puros máximos y se pueden abrir libremente parejas puras.

A cada palabra inferior de la fila $j$, desde $j=0$, le añadimos $j$ letras de $A$ en una cola. En las primeras $a-1$ filas se pueden agrupar libremente en unos y doses. Los cortes de la cola vieja se sirven por el siguiente corte de la nueva, a distancia a lo sumo $\alpha$.

## 2. Última transición

La cantidad de $X$ baja cero, una o dos unidades. Hay que añadir una $A$, hacer una pareja $AT$ y mantener los máximos de parejas puras sobre las letras restantes. Partimos de los cupos máximos anteriores. Ninguna regla presupone el orden de los bloques viejos.

- **Cero.** Alargamos una suelta $T$ a $AT$. Si no había suelta, sustituimos $TT$ por $AT$ y una suelta $T$. El aumento es $\alpha$.
- **Una.** Cambiamos una $X$ por $AT$, aumento $\alpha-u$. Si había una suelta $U$, la sustituimos por $UU$, aumento $u$. Si no, añadimos una suelta $U$ junto al $AT$. La cantidad de letras puras $T$ queda igual y la de $U$ gana uno.
- **Dos.** La cuenta pura de $U$ aumenta en dos y la de $T$ en uno. Si no había suelta $T$, sustituimos las dos $X$ por $AT,UU,T$ en los dos lugares antiguos, repartiendo los tres bloques como sigue. En el primer lugar ponemos $AT$ y en el segundo $UU,T$. Los aumentos son $\alpha-u$ y $u$.
- **Dos con suelta $T$.** Sustituimos las dos $X$ y la suelta por $AT,UU,TT$. Si la suelta está antes o después de ambas $X$, cambiamos la suelta por $TT$, la $X$ más cercana a ella por $UU$ y la otra por $AT$. En el orden desde la suelta los aumentos son $t,u-t,\alpha-u$. Las sumas parciales son $t,u,\alpha$. En sentido inverso siguen entre cero y $\alpha$. Si la suelta está entre ambas $X$, ponemos en orden $AT,UU,TT$. Las sumas parciales de los aumentos son $\alpha-u,\alpha+u-t,\alpha$. Esta última disposición sirve cuando $u\le t$. Si $u>t$ basta la primera regla de este caso, con cualquier elección de las dos $X$, pues entonces todos los aumentos son no negativos.

Así los extremos de los bloques viejos tienen servidores. En los bloques no tocados mantenemos cerrada en la penúltima fila toda pareja pura que se conserve cerrada en la última. Esta prioridad no reduce el total realizable. Por cada pareja que se repite se pueden realizar cero, una o dos activaciones usando primero la anterior. Las demás parejas son independientes. Al abrir la pareja vieja que se reemplaza en el caso cero, se mantiene el orden maestro en ese lugar, con la nueva $A$ junto a una $T$. Abrir parejas nuevas nunca perjudica. La cola de $A$ se desplaza en $\alpha$ y conserva $a-2$ letras. Sirve el corte anterior o igual en unidades de $\alpha$.

## 3. Parejas internas

Si $F$ cuenta las ternas $AAA$, se tiene $3F+1\le\binom a2$. La capacidad de las colas suma
$$
 \sum_{j=0}^{a-2}\lfloor j/2\rfloor+\lfloor(a-2)/2\rfloor
 =\lfloor(a-1)^2/4\rfloor-\mathbf 1_{a\text{ impar}}.
$$
Para $a=2k$ vale $k(k-1)$, suficiente por la cota de $F$. Para $a=2k+1$ vale $k^2-1$ y basta por integralidad, pues $3k^2-3\ge k(2k+1)-3$. Se activan exactamente las necesarias. Las ventanas y la serie concluyen como en [Dos primeras](DOS_PRIMERAS.md). $\square$

[Revisión independiente por IA](REVISION_UNA_AAT.md). El [caso de dos puntos arriba](DOS_ARRIBA.md) tiene también una prueba directa que da más libertad para situar sueltas en la primera fila.
