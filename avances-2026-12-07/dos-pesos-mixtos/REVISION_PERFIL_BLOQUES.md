# Revisión del criterio por cantidades de parejas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [PERFIL_BLOQUES](PERFIL_BLOQUES.md), incluidas la prueba por emparejamiento y la variante de posiciones separadas.

## 1. Miembros disponibles

Al bajar de $k$ a $k-d$ parejas, se pierde una sola marca y las parejas de llegada involucran $2(k-d)$ marcas. Quedan al menos $2d-1$ individuales procedentes de parejas de partida. Con un extremo usado se reservan $d-1$ parejas enteras, por lo que queda al menos un miembro elegible. Con los dos se reservan $d-2$, por lo que quedan al menos tres miembros en al menos dos parejas. Esas reservas requieren precisamente la cota pedida sobre $z_i$.

La liberación izquierda comienza en la primera posición. Los prefijos de las reservas y del bloque siguiente coinciden. Ese bloque siguiente no se trunca, pues aún lo sigue un bloque activo de llegada. A la derecha el primer bloque liberado tiene diferencia de prefijos $x-(h-b)$ al comparar las dos colas. Es no negativa. En los siguientes el cambio de una posición hace que la comparación sea entre $u,v,L$ y $v,L$, con diferencia $b-u\ge0$. Las partes fraccionarias caben en los dos casos.

Las prescripciones individuales no se superponen. Todos los bloques activos de llegada quedan libres para elegir sus parejas con vistas al paso siguiente. La estimación $2B\ge M+5$ basta para que esos bloques no impongan otra condición. Al saltar a cero se usa el orden con una letra borrada. Estas son las únicas ventanas adicionales a las de [BLOQUES_TRES](BLOQUES_TRES.md).

## 2. Reconstrucción de los bloques

Un destino obligatorio representa la última fila en que permanece activo un bloque antes de liberarlo. Para asignar dos fichas al mismo bloque, la segunda debe entrar estrictamente después del destino de la primera. Esto excluye duplicados incluso si hay varias liberaciones de un mismo bloque en un intervalo positivo. Las fechas de ingreso no posteriores al destino y la disminución de $m_i$ garantizan que el bloque esté completo durante toda la actividad. Las entradas y salidas reconstruyen el número exacto de activos por fila. Las fichas de relleno no pueden cubrir un destino obligatorio.

Para las caídas unitarias no consecutivas, los bloques terminales reservados son disjuntos. Al retroceder, el bloque que se agrega no estaba completo en la fila posterior. La partición fija impide que se solape con un bloque activo de esa fila. Para un prefijo que contiene $c$ pares completos, los huecos dejan a lo sumo una posición libre por tramo, más una al truncar el último par. De allí $m_v\le3c+2$. Si solo hay un intervalo positivo, la única reserva que podría cortar las primeras $2k_v$ posiciones terminaría en $m_v+1$ con $m_v=2k_v$. La fila correspondiente no tiene espacio para $k_v+1$ parejas. Esta exclusión funciona también por separado en cada intervalo para la variante sin partición fija.

## 3. Variante

La posición ficticia de la segunda letra de una pareja conserva el residuo del prefijo de marcas. No exige trazar un corte. Los retrocesos menores que uno en cada posición dejan distancias entre $M+2$ y $M+2r+3$. Al omitir un inicio ficticio, dos distancias bastan para alojar la pareja fusionada. El coste previo al último inicio real usa la cota inicial porque los inicios solo retroceden. La diferencia entre $r(D+2r+2)-(r+2)$ y $r+(r-2)(D+r+3)+1$ es $2D+r^2-r+3>0$.

Si una individual pasa a segunda letra de una pareja, la nueva pareja empieza a distancia menor que $M+2r+4$ a la izquierda de su inicio anterior y mide al menos $2B\ge M+2r+5$. Cubre por completo la posible prohibición de largo uno. Si una individual desaparece, era la posición final. Todo inicio real nuevo está a su izquierda. Los cortes posteriores en ese piso tienen el residuo de su masa total. El extremo derecho de la prohibición tiene el mismo residuo. En las demás posiciones sirven directamente el retroceso inferior a uno y la condición sobre las parejas.

El criterio no asegura una elección para todo perfil. En particular, liberar dos veces seguidas solo el bloque final requeriría solapamiento en la primera fila. No hice una búsqueda de perfiles.
