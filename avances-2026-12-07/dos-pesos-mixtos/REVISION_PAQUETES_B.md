# Segunda revisión independiente de la construcción por paquetes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [PAQUETES](PAQUETES.md) y las identidades de la raíz, APLICACION en virtual-extension y PARES_SATURADOS_POR_DOBLES. No leí código del autor ni usé enumeraciones. No encontré un contraejemplo. La conclusión se limita al caso del máximo de índice único en toda terna mixta, con un número fijo de clases y todas sus cardinalidades suficientemente grandes.

## 1. Rectas, pesos y serie

La simplicidad y el rango tres implican que un conjunto que genera en la expansión del uniforme y deja de generar en la expansión dada tiene como soporte exactamente una terna de puntos de una recta. Aquí es esencial la cota tres. En la suma de subconjuntos para $T(1,x)$ desaparece por esa terna el producto $[b]_x[u]_x[v]_x$. Una fusión en la escalera resta un rectángulo de lados $u,v$. Si la fila tiene masa previa $D$, la esquina mínima del rectángulo tiene grado $D-u-v$. El espesor $b$ y la traslación por las filas siguientes dan el término
$$
 y^{n-b-u-v}[b]_y[u]_y[v]_y.
$$
Coincide con el producto anterior al invertir la variable y multiplicar por $y^{n-3}$. Los rectángulos de fusiones disjuntas no se superponen. Solo importan los conteos por pesos y basta igualar los conteos por índices incluso con empates.

La ventana de ancho igual al peso del centro anterior es la de la inclusión de escaleras. Un corte propio no puede usar un extremo global porque las masas totales difieren exactamente en el ancho. Se admiten los extremos al verificar tramos locales. Las primeras filas vacías no producen maximales prematuros. En toda fila no vacía los vértices superiores al final del espesor, después de las traslaciones, tienen grado $n-3$. Esto usa la Proposición 1 de PARES_SATURADOS_POR_DOBLES.

## 2. Perfiles y paquetes

Sin ternas $AAi$, las parejas con letras de índice inferior a $A$ se calculan sobre un inventario constante en toda la clase. Los emparejamientos geométricos lo demuestran antes de hacer cambios virtuales. Para realizar un perfil asignamos por color sus letras a las incidencias de parejas y a las plazas de sueltas. En una pareja del mismo color hay dos incidencias distintas.

La dimensión de cada perfil es $(A-1)A/2+A-1$, a lo sumo $r(r+1)/2$. Si dos perfiles distintos coinciden en paridad, sustituir ambos por su promedio reduce la suma de cuadrados en la mitad de la norma al cuadrado de su diferencia, sin cambiar totales ni inventarios. Hay un mínimo porque los perfiles posibles con inventarios fijos son finitos. Vale la cota $q$, incluso para $A=1$ con su perfil vacío.

En el cuadro basta registrar una vez cada perfil tras el reemplazo. Las multiplicidades se conservan aparte. Las restricciones de una fila son homogéneas al incluir los tamaños de los colores. Restar una solución mínima dominada deja coordenadas no negativas y las mismas igualdades. Si quedan cero letras, cada componente de cada perfil es cero al contar incidencias. El argumento de Dickson se aplica en dimensión fija y hay solo finitas listas de dimensiones para $r$ fijo. Juntar dos copias de cada mínimo idéntico duplica a lo sumo la cota de tamaño y deja como máximo un paquete impar por tipo de mínimo. El orden común de paquetes es legítimo porque nunca se pide simultaneidad de las parejas de distintos perfiles. Un color que no aparece en un perfil solo deja sus letras pendientes para su clase o para una posterior.

## 3. Ventanas locales

- En un camino alternado basta seguir el camino en ambas palabras. Si un corte de ida parte una pareja nueva, completar esa pareja cuesta el peso de una letra. En la vuelta, retroceder cuesta también a lo sumo $w$. Las aristas comunes son componentes completas. En el ciclo alternado la diferencia de prefijos en el índice $j$ es $w_{2j+1}-w_1$ porque se cancelan las letras $2$ a $2j$. Es no negativa al comenzar con un mínimo. En la vuelta se cambia el signo. Si las repeticiones alargan las colas de los paquetes, al volver se comparan dos filas con las mismas colas ya alargadas. El único incremento global es la nueva letra a la izquierda.
- Para una transposición $u,v$ hay tres posibilidades. Si $v\le w$, en el paso derecho sirve el total $v+u$. Si $u\le w$, en el izquierdo sirve el cero local. Cuando ambos superan $w$, su diferencia absoluta no supera $w$ y sirve $v$ con la orientación correspondiente. Una pausa es compatible con ambas orientaciones. En dos pasos se ejecuta una transposición adyacente por paquete en paralelo, y cada paquete tiene a lo sumo $K$ bloques. Sobran pasos con $D=2K^2$.
- En el cambio de clase el ancho sigue siendo $b_A$, aun si $b_{A+1}$ es arbitrariamente mayor. Las dos palabras comparadas solo contienen letras de peso a lo sumo $b_A$. En el paquete de $g$ se la pone como suelta virtual al final de un camino, lo que es posible por su grado a lo sumo uno. Quitarla en la fila antigua no cambia ninguno de los cortes antiguos restantes de ese paquete. En particular, si la pareja nueva termina en $g$, el viejo corte anterior a $g$ puede usar el final de esa pareja con incremento exactamente $w$. Si el camino es trivial, el corte ya estaba presente. Antes del paquete se usan diferencias locales en $[0,w]$ y después en $[-w,0]$ más el desplazamiento $w$. Esto incluye el caso en que el paquete de $g$ quedaba vacío antes.

## 4. Presupuesto y orden en una clase

Las zonas extremas se pueden elegir sucesivamente. Cada una retira a lo sumo $C$ letras en total, de modo que tras la segunda quedan más de $V+1$ por color. En particular se pueden reservar las $V$ letras centrales y $g$ independientemente de las elecciones de espera. La fila ficticia final solo prescribe un destino.

Una excursión a $R_j$ consume $D$ nuevas filas de $H$, luego $e_j$ filas de $R_j$ y otra fila de $H$. Funciona incluso para $e_j=1$. Restan $h-1-s(D+1)-D-V$ repeticiones ordinarias de $H$, cantidad no negativa por la cota indicada. En total hay
$$
 a-1-s(D+2)-D-V
$$
pasos ordinarios. Es exactamente el número de plazas ordinarias tras apartar $g$, las $V$ centrales y las $s(D+2)+D$ que esperan. Si $s=0$ se conserva este balance. Ningún nombre de letra está forzado por el orden original dentro de una clase del mismo peso.

Los últimos $D$ pasos permutan bloques del mismo perfil y sueltas ya presentes. Omitir del destino las sueltas pendientes conserva los bloques de las letras inferiores. En los $V$ pasos finales basta atender desde la espera izquierda primero a la suelta con destino más a la derecha y simétricamente desde la otra espera. Así ninguna pendiente debe cruzar otra. Para cruzar $w,u$ hacia la derecha, si $u\ge w$ la diferencia es $u-w\le w$ y si $u<w$ es $u$ usando el final. El movimiento derecho reflejado emplea la traslación $w$ que deja la inserción central. Los demás cortes se conservan o se desplazan en $w$. Las dos zonas son disjuntas y ningún cruce afecta a la inserción central. Incluso atender los dos lados en serie cuesta a lo sumo $2B(C+B)$ pasos. El margen en $V$ alcanza.

## 5. Activaciones y umbral

Los pasos no ordinarios tienen ambas filas sin parejas internas. En un paso ordinario se conserva el orden abierto de todas las letras anteriores. Si el corte antiguo trasladado en cero divide una pareja, su final queda a distancia a lo sumo $w$. Si se trasladó en $w$, su inicio retrocede a lo sumo $w$. En el lugar de inserción puede elegirse el traslado cero. Esto permite elegir las activaciones por fila independientemente.

La pérdida por paridad del inventario ordinario es a lo sumo $J+B+V+1$ paquetes. En cada prefijo se agrega a lo sumo otro paquete por estar a medio llenar. En las filas elegibles todavía no se hizo el reordenamiento final, así que todas las llegadas ordinarias siguen en las colas. A partir de $t-L$ llegadas se obtiene la cota del borrador al tomar partes enteras por paquete. Al sumar sobre $0\le t<a$ se pueden descontar $a/2$ por fila excluida incluso si alguna cota individual era negativa.

Una condición explícita suficiente para la oferta es
$$
 a-1\ge 6(L+J+B+V+2)+12L+12.
$$
Con ella la cota de oferta alcanza $a(a-1)/6$, que basta para los $F$ pedidos por disjunción de pares internos. Se puede pedir desigualdad estricta si se desea el verbo «supera». Junto con $a>2C+V+1$ y $a\ge q(1+B+V)$ da un umbral dependiente solo de $r$.

La prueba conserva validez con pesos iguales en clases distintas, con un único perfil, con mezclas totalmente saturadas y con la primera clase sin letras inferiores. El impedimento para $AAi$ es concreto. La llegada de letras de $A$ dejaría de ser siempre libre de obligaciones mixtas, y la construcción no reserva el inventario para esas parejas.
