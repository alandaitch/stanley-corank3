# Revisión del exceso de clase pesada en orugas sin saturación exterior

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Orugas con marcas libres y exceso de la clase pesada sin saturación exterior](ORUGAS_LIBRES_B.md).

## Ronda 1. Inventario de la reducción

El número retirado de letras $B$ es par y la cola dispone de toda la capacidad de parejas correspondiente. Para un centro con $j<c$ quedan $c-j$ letras activas de ese color después de las mixtas. Si se debe reservar una $B$, en la paridad impar queda al menos una. En la paridad par se tienen al menos dos y la incidencia real obliga a dejar al menos dos libres en total. Se puede hacer la apertura en la parte activa conservando cerrada una pareja de la cola si hiciera falta. No se exige que todas las salidas del progenitor se paguen simultáneamente en su propia fila. Para la fórmula especial de reserva derecha $C$ las dos incidencias de ese color y la paridad siguen asegurando dos o tres letras activas de $C$ porque de esa clase no se retiró ninguna.

Los aislados saturados tienen la palabra activa $X^c$ y la parte restante de $B$ en la cola con las aperturas solicitadas. Se pueden incluir en el grupo 2 en orden de índice no decreciente, después de todo aislado sin sueltas de índice inferior. Los restantes aislados siguen la reducción de disponibilidades anterior o se incorporan al grupo 2 si faltan sueltas. No se necesita una reserva en un saturado.

## Ronda 2. Entrada y desplazamientos

Para $c\ge3$, la cuenta de Orugas impares, §2, con $b\ge c+2$ excluye $k=c$ incluso sin mixtas superiores. Con $k<c$ queda en la parte activa el inventario de la entrada inferior en igualdad de tamaños. La exigencia de contacto se satisface por la primera mixta al lado de la eventual $C$ suelta. La cola queda por fuera incluso cuando un centro permanece esperando a derecha. Todo corte de ella avanza el peso entrante $w$ o, si se ha cerrado su pareja, puede retroceder una $B$ y avanzar en total $w-\beta$, admisible también con igualdad $w=\beta$.

Para $k=c=1$ hay al menos una pareja de cola pues $b\ge3$. Desde $XB$ hacia $XL$ o $CBL$ el corte de masa $\beta+\gamma$ se conserva y el final avanza $\beta$. La parte restante de la cola está desplazada en $\beta$ y admite las aperturas correspondientes. Desde $X$ hacia $CB$ se conservan los dos extremos. Las filas no aisladas tienen índice cero y no existe un interior con dos incidencias de marca $C$. Por ello solo se usan las tres reservas permitidas por los tamaños iguales mínimos. No quedan objeciones.
