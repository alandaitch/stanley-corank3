# Bosques de centros con marcas en paquetes móviles

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Dos casos de un mismo criterio

Sea $N$ simple de rango tres sobre dos conjuntos no vacíos $Q,T$, con pesos enteros positivos. Supongamos que ninguna recta contiene tres centros, que la restricción a $Q$ es uniforme y que toda recta mixta de al menos tres puntos es una terna. Llamemos centros a los puntos de $T$. El grafo en $T$ tiene por aristas las parejas de centros de ternas mixtas. La **marca** de una arista es el tercer punto de la terna, en $Q$. La lista local de un centro sobre $Q$ consta de las parejas de las ternas de un solo centro y las sueltas restantes. El peso de un bloque es la suma de sus pesos. Sea $K$ el mayor peso de bloque en todas las listas locales.

Supongamos que el grafo de centros es un bosque. Fijemos una raíz y un orden de hijos en cada componente y leamos el bosque en preorden en profundidad, componente por componente. Sea un **retorno** el paso que conduce a un hijo que no sea el primero de su progenitor. El centro inmediatamente anterior es entonces una hoja, última en el subárbol del hermano precedente. En todos los pasos $W$ designa el peso del centro inmediatamente anterior.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura en los dos casos siguientes.

1. Si no hay ternas de un solo centro, en cada retorno basta pedir $W$ al menos igual al menor de dos pesos, el del progenitor del nuevo hijo y el de la marca de llegada. No se exige ninguna otra cota de pesos.
2. En general, fijemos una partición de $Q$ que contenga cada bloque local en una de sus partes. En cada paso pidamos $W\ge K-1$ y en cada retorno pidamos además $W$ al menos igual al mínimo entre el peso del progenitor del nuevo hijo y la masa de la parte que contiene la marca de llegada.

La partición más fina de 2 es la de componentes del grafo sobre $Q$ con las parejas de las listas locales como aristas. En particular $W\ge w(Q)$ en los retornos basta para la segunda cota. Si ninguna marca aparece en una terna de un solo centro, todas las partes de las marcas pueden tomarse individuales. Si una parte consta de un punto, no hace falta contar su peso para la cota de redondeo $K-1$. En el caso 1 elegimos todas las partes individuales y no hace falta redondear.

Los dos extremos de [Bosques ponderados](BOSQUES_PONDERADOS.md) permiten mantener la base junta en varios casos. La [obstrucción de dos registros](OBSTRUCCION_REGISTROS.md) limita una programación basada solo en guardar o recuperar progenitores. Aquí se lleva hasta el progenitor la parte de la base que corresponde, aunque haya centros interpuestos. No se necesitan marcas globalmente distintas.

## 2. Palabras y redondeo

En la fila de cada centro usamos los centros anteriores como letras individuales y las partes de $Q$ como paquetes, intercalados libremente. Dentro de cada paquete ordenamos los bloques de la lista local de esa fila. Cuando el centro tiene progenitor $p$, la marca $q$ de llegada es una suelta local, por unicidad de la recta del par. Se pone en un extremo de su paquete, junto a $p$, y se fusionan $p,q$. La misma marca es suelta en la lista de $p$. Como solo el progenitor es vecino anterior, estas palabras dan exactamente las listas de rayos sobre los puntos anteriores.

Buscamos para cada corte de la palabra vieja, incluidos sus extremos, un corte nuevo con avance entre cero y $W$. Al comparar podemos abrir en el origen la fusión de la fila vieja, pues solo agregamos cortes que comprobar. Reflejar ambas palabras reemplaza un avance $v$ por $W-v$.

Si un paquete de masa $M$ se desplaza en $\delta\in[0,W]$ sin nuevo cierre en su frontera, un corte local $t$ necesita un nuevo corte local en
$$
 [t-\delta,t+W-\delta].
$$
Los extremos locales $0,M$ están presentes. Si $W\ge K-1$, ese intervalo entero de $W+1$ posiciones que contiene a $t$ no cabe estrictamente entre dos cortes consecutivos. Se cumple la ventana. Para una parte individual se conserva exactamente cada corte local y no se necesita cota. Lo mismo vale para las letras de centros que no intervienen en el cierre. En particular se pueden omitir de la cota de redondeo todos los paquetes formados por una sola letra individual permanente.

## 3. Los pasos

**Primer hijo.** La fila vieja es la de su progenitor de peso $W$. Se preparó la marca $q$ de este hijo en un extremo de su paquete en esa fila. Supongamos por reflexión que es el izquierdo. Insertamos el progenitor justo antes de ese paquete y cerramos con $q$, colocada de nuevo al comienzo. El antiguo comienzo del paquete lo sirve el comienzo de la pareja, sin avance. Cada corte local antiguo positivo $t$ es al menos $w(q)$. Se usa el último corte local nuevo no mayor que $t$, que es positivo y por tanto está disponible. La pérdida local es a lo sumo $K-1$ o cero para una parte individual. El desplazamiento exterior es $W$. El resto conserva su posición o avanza en $W$, con el redondeo de §2.

**Retorno.** Llamemos $P$ al peso del progenitor $p$ y $M$ a la masa del paquete $H$ de la marca de llegada $q$. En la palabra vieja abierta, supongamos por reflexión que $H$ está a la derecha de $p$. Sean $L,I,R$ los tramos exteriores e intermedio, cada uno posiblemente vacío.

*Si $M\le W$*, hacemos el cambio de orden siguiente, permitiendo a cada paquete su nueva lista local.
$$
 L\ p\ I\ H\ R\quad\longrightarrow\quad L\ p\ H\ I\ R\ W.
$$
Aquí $W$ al final representa el centro anterior que pasa a la lista. En la nueva fila se pone $q$ al principio de $H$ y se fusiona con $p$. El final antiguo de $p$ usa el final nuevo de $H$, con avance $M$. Los paquetes y centros de $I$ avanzan en $M$, y los de $L,R$ en cero, con el redondeo de §2. Para todo corte antiguo del propio $H$, de coordenada local $t$, usamos el final de $H\ I$ en la palabra nueva. El avance es $M-t$, también si $I$ es vacío. El comienzo de $p$ no cambia. Esto verifica incluso los casos de extremo o de dos usos sucesivos del mismo paquete.

*Si $P\le W$*, podemos llevar $p$ a $H$. En el paquete viejo se ha llevado a un extremo el bloque que contiene $q$, de masa al menos $u=w(q)$. Elegimos, según sea el extremo izquierdo o derecho, el primero o el segundo de los cambios
$$
 L\ p\ I\ H\ R\quad\longrightarrow\quad
 W\ L\ I\ p\ H\ R
 \qquad\text{o}\qquad W\ L\ I\ H\ p\ R.
$$
En la nueva palabra $q$ se coloca del lado indicado de $H$ y se fusiona con $p$. Los tramos $L,R$ avanzan en $W$ y el tramo $I$ en $W-P$, aplicando §2 dentro de sus paquetes. El comienzo de $p$ viejo usa el final de $W\ L$ y el final de $p$ viejo ese mismo corte, incluso si $I$ es vacío.

En el primer cambio la antigua entrada a $H$ usa el final nuevo de $W\ L\ I$, con avance $W-P$. Todo corte local anterior $t>0$ en $H$ cumple $t\ge u$. El último corte local nuevo no mayor es positivo y el avance exterior de $W$ cubre la pérdida como en el primer hijo. En el segundo cambio los cortes locales antiguos $t<M$ cumplen $t\le M-u$. El redondeo de §2 en el intervalo local $[0,M-u]$, con desplazamiento $W-P$, usa solo cortes disponibles, pues $M-u$ es el comienzo de $q$. El final antiguo de $H$ usa el final de la pareja con avance $W$.

**Nueva raíz.** Se inserta el centro anterior al final y se aplica §2 sin desplazamiento. No hay cierre.

**Preparación.** Si sigue un primer hijo o un retorno por movimiento de progenitor, reservamos en un extremo de su paquete el bloque que contiene la marca de ese paso siguiente. Para el primer hijo es una suelta. Si el bloque reservado ya sirve al pago entrante, usamos ese mismo extremo. Si es otro bloque del mismo paquete, usamos el extremo opuesto al pago. Cuando son paquetes distintos, o la fila es raíz, se puede elegir el extremo libremente. Los retornos por movimiento del paquete no requieren preparación. Estas reglas fijan simultáneamente las listas usadas en todas las comparaciones.

## 4. Entrada y conclusión

En la primera fila la palabra es un orden de bloques de la primera lista local. Con $Q$ uniforme se dispone de la proyección para ese orden por las cajas de tres segmentos de [Reducción de pesos, §5](REDUCCION_PESOS.md), abriendo las parejas de la lista. En rango menor que tres se usa el ideal vacío. Por [el Teorema 1 de la raíz](../../RESULTADO.md), las ventanas de §§2 y 3 permiten agregar las losas correspondientes y dan la pureza y la serie pedidas. Esto prueba el teorema.

También basta para $Q$ la existencia de un ideal puro de su serie y grado $w(Q)-3$ con la proyección en la escalera de la primera lista ordenada usada. Se permiten en esta variante rectas mixtas de un solo centro con más de dos puntos de $Q$ tomando los bloques completos en las listas, la partición y el cálculo de $K$.

[Revisión independiente](REVISION_PAQUETES_MOVILES.md). En el caso 1 ya se puede suprimir la cota de retorno por [postorden](POSTORDEN_BOSQUES.md).
