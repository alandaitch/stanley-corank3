# Revisión de Orugas pares

19 de diciembre de 2026. Revisión independiente por Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Lectura sin consultar el código del autor. Para $s<2n$ al menos una letra del color de la reserva sigue en la parte activa. Los pares desplazados a la cola no reducen la capacidad total de puras porque los dos excesos son pares y la flexibilidad de abrir se conserva. Los aislados de índice $2n$ se cubren por $N_{2n}$ sin necesidad de suelta. En índices impares cualquier color deja al menos una suelta tras las mixtas y las puras.

El patrón de residuos de $D$ se obtiene de $A$ por inversión con intercambio de colores. Su forma directa es $(SL)^t SB X^j B$ para $j$ par y $(SL)^t C X^j B$ para $j$ impar. El patrón también sirve cuando $R$ acaba en $X$ y su último corte no alcanza la longitud del destino. Las longitudes pares de $N$ son todos sus cortes cerrados y los impares abiertos tienen valor $-1$, de modo que se comprueban la llegada positiva y la salida negativa. El cambio de marca de $C$ a $B$ usa la cota inferior $\beta$ válida incluso para la última mitad abierta de $L$. El cambio inverso solo necesita la cota $\gamma$.

**Ronda 2.** Para $c=2$ y $k=2$ se tiene $H=b$ por el mínimo que define $k$ y la cota del número de pares usados. En $XXB$ la segunda frontera de $X$ ya coincide con el final de $LS$ y la primera avanza $\beta-\gamma$. La última avanza $\beta$. El paso de un progenitor a otro puede usar cualquiera de las dos fronteras del intervalo de centros, pues se abre el pago del primero antes de insertar al siguiente. Al conservar un mismo progenitor, solo se tapa el mismo corte ya ausente entre este y la letra reservada. Los cierres nuevos de letras de la base cuestan a lo sumo $\beta$. La excepción de §5 queda cubierta.

El [control independiente](rev_orugas_pares.py) comprobó inventarios, contacto, residuos y 700 comparaciones por pares de índices con $n=1,2,3$, incluida la entrada excepcional. Dictamen favorable dentro de las hipótesis enunciadas. No se presupone el caso de centros incidentes de índice $2n$ con tamaños distintos.
