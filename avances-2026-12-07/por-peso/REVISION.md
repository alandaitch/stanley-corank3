# Revisión independiente de la separación por tipos de pesos

7 de diciembre de 2026. Codex (OpenAI), por pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

## Dictamen sobre la prueba

La prueba de [RESULTADO](RESULTADO.md) es válida bajo sus hipótesis. No encontré un hueco en la separación de tipos, la intercalación, las cargas BB ni la conservación de Tutte. La construcción da Stanley mediante filas virtuales. La cota por cantidades puede admitir repartos que no provienen de contracciones reales.

Para el enunciado inicial, cada anfitrión tiene un único tipo. Sus parejas forman un matching de exteriores: las cargas AB son a lo sumo m_A y las BB a lo sumo ⌊m_B/2⌋. Por eso, agrupando por g y tipo, la reserva de §1 no supera la cantidad de columnas reales disponibles. La reserva BB con denominador ⌈m_B/2⌉ también es suficiente: permite una redistribución virtual más concentrada que el matching original.

La desigualdad de flujo de §2 es exactamente la de Gale para filas `m−1,…,1,0`: la suma de las t mayores cargas de columna debe ser a lo sumo `Σ_i min(t,m−i)`. Para `1≤t≤m−1` esa suma es `t(2m−1−t)/2`; después basta el total. La cota individual ⌈m/2⌉ satisface las desigualdades hasta m−2, pues `⌈m/2⌉≤(m+1)/2`. En t=m−1 sirve directamente el total. Los casos m=1 y m=2 no requieren esa estimación intermedia. La condición debe incluir conjuntamente todas las columnas BB del bloque, de cualquier masa de base y también las nulas.

En AB, la palabra periódica no se reinicia al cambiar de columna. Como una carga es a lo sumo a=m_A, una misma fila no recibe dos fichas en una columna. Como la suma es am_B, cada fila recibe exactamente m_B. En cualquier prefijo, los contadores de filas son vueltas completas más un segmento inicial: las diferencias entre filas consecutivas son cero o uno, incluso cuando una columna cruza el final de la palabra periódica.

La intercalación de grupos es posible porque sus columnas son disjuntas. Se alternan las posiciones activas de la última fila nueva y la primera fila previa, y las columnas sin ficha pueden viajar con sus respectivas listas. El procedimiento respeta los órdenes internos completos. Por tanto conserva todas las comparaciones ya obtenidas, no solamente la comparación de las dos filas empleadas para intercalar. Para m=1, la primera fila del grupo B está vacía y la única posición X se inserta sin petición Y.

## Prefijos, extremos y filas completas

Para dos filas consecutivas y D igual al peso del segundo pivote, cada bloque B<D termina con diferencia cero. Por eso sus diferencias interiores no se acumulan entre bloques. El bloque D termina con diferencia D. Todos los bloques mayores son vacíos en ambas filas: en un cambio de grupo, la fila anterior es la **última** de su peso, que ya agotó las fichas de ese propio bloque. Dentro de un mismo grupo sucede lo mismo en los bloques mayores. Esto justifica el intervalo global [0,D].

Las masas de base de cada columna son las mismas en ambas filas y se cancelan en el prefijo correspondiente. Si el corte inferior es positivo y propio, el prefijo superior está entre ese corte y ese corte más D. Es positivo. También es propio porque la masa total superior es la inferior más D. Omitir clases de peso cero puede repetir un prefijo, pero no elimina este testigo.

Una recta L tiene al menos dos puntos positivos y se conserva una columna de base por cada uno, incluso si queda sin cuotas. Así cada fila tiene al menos dos clases positivas, incluida la última fila, que sólo contiene L. Las losas tienen las masas y alturas necesarias para pureza en grado total menos tres. Esto incluye un único exterior y dos exteriores; no exige que R por sí solo tenga rango tres.

Por último, la corrección de una fusión es simétrica en los dos pesos exteriores: `−[A][B][g]`. Conservar las cantidades por tipo y g conserva Tutte aunque las nuevas cuotas ya no definan secantes reales. Las columnas nulas de parejas libres aportan fichas y masa de fila, pero corrección cero. No se necesita un desplazamiento según el índice del pivote.

## Control por otra arquitectura de tablas

El [programa independiente](control_indep.py) no implementa el reparto cíclico, la intercalación constructiva ni el suavizado. Para cada bloque B, Z3 elige simultáneamente el orden de columnas y **todas** las filas binarias. Se imponen sólo las cuotas, el tipo de pivote que puede usar cada columna, las longitudes de las filas y las desigualdades de prefijos cero/uno. La solución se relee para controlar sus márgenes antes de formar las composiciones.

Se ensayaron 84 geometrías de uno a ocho exteriores y uno a cuatro pesos distintos. Hay perfiles con todos los pesos iguales y con todos distintos. Cada geometría sin mezclas se controló con sus cargas reales y con las dos redistribuciones por cuotas. Las geometrías mezcladas se controlaron sólo bajo el criterio agregado, agregando puntos libres cuando hacían falta columnas de una masa dada. El modo `flujo` enumera particiones de cuotas BB y acepta cargas mayores que ⌈m/2⌉ cuando cumplen todas las desigualdades de Gale.

La corrida terminó en **10,036 s**, con **630 verificaciones de ideales completos**, **4.011.906 monomios** y cero fallas. Los casos se superponen:

| Condición | Verificaciones |
|---|---:|
| Reparto virtual de cuotas | 504 |
| Reparto BB por flujo | 252 |
| Geometría original con mezcla de tipos | 252 |
| Carga BB mayor que el matching real permite | 222 |
| Carga BB mayor que ⌈m_B/2⌉ | 51 |
| Carga AB mayor que el matching real permite | 126 |

Por ejemplo, el registro i=15, semilla 91221, usa cuatro exteriores de peso 2 y cargas BB `3,2,1`: cumplen flujo y superan la cota individual suficiente 2. No son cargas de anfitriones reales de cuatro ordinarios.

Se enumeran las escaleras y los monomios de la unión de losas. Se exige inclusión literal entre escaleras, cierre por divisores y grado común de todos los monomios máximos. El histograma se compara con h calculado desde el retículo de rectas de la geometría original: se comprueba que cada pareja esté en una única recta, se cuentan las elecciones de clones que generan rango tres y se realiza la transformación de Tutte. Ese cómputo no usa la identidad por parejas de la construcción.

El total de 630 cuenta verificaciones: si un bloque agotó sus modelos SMT, se reutilizó su última tabla al combinarlo con los otros bloques. El [resumen](control_indep.json) da también el número de testigos distintos y las huellas. El control es finito; la justificación para tamaños y pesos arbitrarios sigue siendo la prueba anterior y los lemas de flujo y suavizado citados en la nota.

## Reproducción y límites de consumo

Con R, W y COLA definidos fuera del repositorio:

```sh
cd "$R"
python3 "$COLA" --gb 1 --nombre ternas -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B avances-2026-12-07/por-peso/control_indep.py --salida "$W/por-peso/control_flujo.json" --tope-total 90 --consulta-ms 2500 --modelos 3 --repeticiones 3 > "$W/por-peso/control_flujo.log" 2>&1
```

Un único núcleo, consultas de hasta 2,5 segundos y tope global de 90 segundos. Se guarda un checkpoint atómico por caso. El registro completo queda fuera del repositorio e incluye el primer testigo de cada caso, las huellas de los demás y las semillas. La versión de Z3 y las huellas de la nota y del código están en el resumen.
