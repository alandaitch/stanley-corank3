# Intentos que no salieron y motivo

Ninguna falla de esta tabla es un contraejemplo a la conjetura de Stanley.
En todos los pares $(N,p)$ probados existe un ideal puro.

| Intento | Qué pasó | Motivo | Contraejemplo mínimo o registro |
|---|---|---|---|
| Masa final igual a la recta máxima de $Q$ en I1 | Falla en 165 perfiles hasta 10 puntos. | El rayo largo es la recta final y no puede pagar su propia cadena. Con masa final menor sí. | 5 puntos, recta $\{1,2,3,4\}$, $p=1$: rayos $(3,1)$. `registros/hipotesis_i1.log` |
| C1 y C2 juntos: encogimiento, orden decreciente y masa final 2 | Falla en un perfil hasta 10 puntos. Cada una sola no falla. | El encogimiento gasta el único par libre que necesita la masa final 2. | 8 puntos, rectas $\{0,5,6,7\}$, $\{1,2,7\}$, $\{1,3,6\}$, $\{1,4,5\}$, $\{2,3,5\}$, $\{2,4,6\}$, $\{3,4,7\}$, $p=0$: rayos $(3,1,1,1,1)$. `registros/canonica_enc_fin2.log` |
| Encogimiento de todos los rayos de tamaño $\ge2$, con orden decreciente y masa final 2 | Falla en 1 de 8 perfiles hasta 5 puntos y en 21 de 1.013 hasta 10. | Un rayo de tamaño 2 conservado gasta una parte de tamaño 2. Partirlo en $(1,1)$ lo arregla. | 5 puntos, rectas $\{0,3,4\}$, $\{1,2,4\}$, $p=0$. Versión corregida en `hipotesis_i1.py`. |
| Pila de $Q$ por D′ sin cambios, con su primer piso acomodado en la pared | Imposible en PG(2,q) para $q\in\{3,4,5,7\}$. | Cada rayo pide una parte de tamaño $\ge q-1$ en el primer piso. Hay $q+1$ rayos. El primer piso de D′ trae solo 3 ladrillos así. Un ladrillo que cubra dos rayos mediría $\ge2q-1$. | `dprima_pared.py`, `registros/dprima_pared.log`. La programación entera sí halla pila. |
| Disolver todos los rayos y después correr una pila libre | Imposible para rayos iguales con $t\ge2$. | La pila libre empieza en masa $W-g$. Su área $\approx(W-g)^2/2$ no alcanza los pares exteriores $\approx(W^2-tg^2)/2$. Hace falta construir exteriores durante la disolución. | Cuenta: $tg^2+g^2<2Wg$ para $t\ge2$. |
| Búsqueda exacta por profundidad en espacios grandes | Agota 300.000 nodos en PG(2,4) y PG(2,5). | Las fusiones de partes son libres. El árbol crece exponencialmente. | La programación entera resuelve esos casos en menos de un segundo. |
| Poda por arrastre (una parte $v$ obliga $v-1,v-2,\dots$ arriba) | Correcta pero más lenta. | Calcula una suma por umbral en cada nodo. No corta ramas en los casos difíciles. | `nucleo.py`, opción `PODA`. |
| Búsqueda exacta de I2 con primer piso libre | Lenta desde 8 puntos. Agota nodos en el casi lápiz de 8 puntos con $a=9$. | Hay $2^{n-2}$ primeros pisos. | `registros/i2.log`. El casi lápiz se resuelve aparte con un solo piso. |
| Torres flexibles (teorema T) en el catálogo | Falla en 316 de 608 perfiles de 10 puntos. Todas tienen a lo sumo dos rayos de 3 o más puntos. | Las torres tienen ancho $g_j$. Rayos cortos no alojan segmentos anchos. | Por ejemplo, $p$ genérico: todos los rayos de tamaño 1. `registros/torres_flex.log` |
| Torres flexibles en espacios grandes con tres o más rayos grandes | Falla en 3.271 de 3.623 perfiles. | Las exteriores largas piden segmentos más anchos que los rayos. Cada torre angosta aloja una sola ranura. | AG(2,4) más un punto del infinito, punto afín: rayos $(4,3,3,3,3)$. `registros/torres_grandes.log` |
| Programación entera para I1 en grillas | No decidió un perfil de la grilla $3\times7$ en 10 minutos. | El modelo de celdas crece con el cubo de $W$. | Rayos $(6,2,1^{12})$. La búsqueda exacta lo resolvió en 0,1 s. `registros/i1_grandes_resto.log` |
| Perfiles con exteriores de tamaño mayor que $t$ | I1 falla. | Una exterior cortaría un rayo dos veces. No es geométrico. | Rayos $(6,1)$ y una exterior de 4 puntos. `registros/perfiles_libres_modos.log` |
| Perfiles con más pares exteriores que los disponibles | I1 falla en 321 de 430. | Viola la cuenta de pares. No es geométrico. | Rayos $(3,1)$ y exteriores $(3,3)$. `registros/perfiles_libres_modos.log` |
| Error propio corregido: tope del objetivo de I2 | El primer programa aceptó una pila falsa en el casi lápiz de 8 puntos. | El diccionario de objetivos no llegaba a la exterior de 7 puntos. El verificador lo detectó. | Corregido en `i2.py`: el tope es $W+a+2$. |

## Tercera ronda

| Intento | Qué pasó | Motivo | Contraejemplo mínimo o registro |
|---|---|---|---|
| Teorema TX solo con ranuras compuestas (unidades, $\kappa$, segmento) | Falla en AG(2,q) más un punto del infinito, punto afín, con $q\in\{6,8,9\}$ (perfil numérico). | Solo fusiona hacia arriba. No mueve cortes. El criterio M alineado sí resuelve esos casos. | `registros/tx_familias.log` (columna TX), `marcas_milp.py` con `alinear=True` |
| Toda variante alineada con torres (T, TX, TX′) | Imposible si una exterior tiene más puntos que todo rayo más uno. | Un segmento de ancho $w$ solo cabe en una torre de ancho $\ge w$. | Grilla $5\times7$ con un punto del infinito, $p$ en las rectas de 5: rayos $(5^7)$, exteriores de 7. |
| Teorema 10.1′ solo | Falla en 75 de 4.139 perfiles grandes. | Rayos largos y exteriores cortas: el exceso $R_{\gamma-2}$ no alcanza (lema 10.5). | $TD(3,5)$ con su centro: rayos $(5,5,5)$, exteriores de 3. `registros/fuera_101.log` |
| Puentes simples (TP) | Imposible si el ancho pedido supera $g_j+g_{j+1}$. | El puente cruza un solo borde. | Grillas $9\times20$, $9\times21$ y $10\times22$ a $10\times26$ (con $p$ en las rectas cortas), donde también falla (★). `registros/grillas_escaneo*.log` |
| Criterio M (marcas generales) en espacios de hasta 60 puntos | 24 certificados y 15 indecisos en 60 s; 0 negativos. | El programa tiene del orden de $W^2m$ variables. | `registros/marcas_1.log` (corrida cortada para liberar la cola) |
| Programación entera de I1 en planos de orden 7 | Entre 124 y 300 s por perfil. | El modelo de celdas crece como $W^3$. | Innecesaria: todos esos planos caen en 10.1′ (`registros/planos_teoremas.log`). |
| Generador "solo $t$ rayos" (`frontera.py`) | Sus perfiles caen todos en 10.1′ o T. | Sin transversales cortas el exceso de (★) alcanza, o los rayos son anchos. | 40 perfiles en `registros/frontera_0.json`. Las corridas largas se cancelaron: la cola estaba llena y el generador no daba casos duros. |
| TL completo ($s\le3$, todo $a$) en la grilla $9\times20$ | No decidió en 1.200 s. | El programa tiene miles de tipos de puente. | `registros/grillas_hueco_1200s.log`. Con $a\le2$, $s\le2$ se resolvió en 198 s. |
| TL restringido ($a\le2$, $s\le2$) en $10\times24$ y $10\times26$ | Infactible en un segundo. | Un puente así cubre a lo sumo $a+g+c\le22$ columnas. Esas grillas piden 23 y 25. | `registros/grillas_hueco_10x24_a2s2.log`, `registros/grillas_hueco_10x26_a2s2.log`. Se reintenta con $s\le3$. |
| TL restringido ($a\le1$, $s\le3$) en $11\times27$ y $11\times31$ | Sin decidir en 1.800 s. | El programa crece con $W\approx300$ y miles de tipos de puente. | `registros/grillas_hueco_11x27_1800s.log`, `registros/grillas_hueco_11x31_1800s.log`. Con 3.000 s los dos salieron: `registros/grillas_hueco_11x27.log` y `registros/grillas_hueco_11x31.log`. |
| Registro propio pisado y rehecho | Al renombrar archivos se borró el registro exitoso de $11\times24$. | Error de manejo de archivos. | Se repitió la corrida: mismo certificado, verificado (`registros/grillas_hueco_11x24_a1s3.log`). |
