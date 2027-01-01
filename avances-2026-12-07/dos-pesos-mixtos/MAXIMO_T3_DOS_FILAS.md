# Un límite de la exposición de un bloque máximo en dos filas de ternas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general de la conjetura.

En una geometría de rectas de a lo sumo tres puntos, las últimas dos palabras se pueden ordenar de manera compatible cuando el penúltimo centro tiene peso máximo entre todos los puntos anteriores al último. Es el Lema T de R3, §4, identificado en [Concordancia](CONCORDANCIA_NOV_DIC.md), A2, con el corolario de transición aislada de [Último punto libre](ULTIMO_PUNTO_LIBRE.md), §3.

No siempre se puede exigir al mismo tiempo que la última palabra tenga un bloque de masa máxima en un extremo. Tomemos nueve puntos $0,\dots,8$ con pesos
$$
 (16,4,17,6,6,18,17,19,100).
$$
Las únicas ternas colineales son
$$
 762,\quad750,\quad743,\quad864,\quad817,\quad802,\quad835.
$$
No se repite un par, por lo que las ternas y los restantes pares forman las rectas de un matroide simple de rango tres. Fijamos el último centro $8$ y exigimos que el penúltimo tenga peso máximo entre los demás. Es forzosamente el $7$. Sus masas de bloques son $34,34,12,4$. En la palabra del $8$ son $23,23,33,24$.

Si el bloque de masa $33$ estuviese en un extremo, leamos desde allí. El primer corte interno antiguo es de masa $4,12$ o $34$. Los dos primeros valores no llegan a $33$ con avance máximo de $19$. El tercero ya sobrepasa $33$ y solo llega hasta $53$, antes del segundo corte nuevo de masa al menos $56$. Esto impide la ventana, incluso con total libertad para ordenar ambas palabras.

No hay aquí una obstrucción al orden libre de los centros ni al teorema de separación por ternas. En particular las ternas por $7$ tienen pesos comparables. El caso con $L\min\le\max$ en cada terna, para una constante grande $L$, queda abierto por este ejemplo.

[Revisión independiente y ejemplo de compatibilidad con máximo interior](REVISION_MAXIMO_T3_DOS_FILAS.md).
