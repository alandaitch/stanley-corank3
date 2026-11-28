# Intentos fallidos y por qué fallaron

Fecha: 28 de noviembre de 2026. Notación de `RESULTADO.md` de esta carpeta.
`G` es el bloque del piso que contiene al centro siguiente.

## 1. Demostrar T3 con un invariante de órdenes

| Intento | Resultado | Causa |
|---|---|---|
| `G` siempre primero | Falla en 10 % de los casos con primer centro fijo. | El muro `x_0` exige un primer bloque superior de masa `≥ a(x_0)` y `≤ a(x_0) + τ`. Un par pesado no cabe. |
| `G` siempre en una punta | Con Pa falla en 44 de 1.500 pesos sobre AG(2,3) y en 68 de 1.500 sobre STS(15). | Algunas soluciones necesitan `G` en el medio. |
| Bloques por masa decreciente o creciente | Sin pila en 12 de 300 instancias, aun con primer centro libre. | Los pares de dos pisos seguidos son emparejamientos distintos. Sus sumas parciales no se dominan. |
| Valle (pesados en las puntas) y monte | Con Pa fallan en 9 y 24 de 300 pesos sobre AG(2,3). | Igual que arriba. |
| `G` en una punta y el resto ordenado por masa | Con Pa falla en 31 % a 52 % de los pesos sobre STS(13). | El orden creciente del piso inferior no sobrevive al piso siguiente. |
| Tipo de pila que depende solo del orden de los pesos | Falso. Testigos en Fano. | Los órdenes válidos con pesos dispares y con pesos casi iguales no se cruzan. |
| Receta de H5: inferior creciente y superior decreciente | Falla en 45 % a 52 % de las transiciones aisladas casi iguales. | Mezcla de bloques de uno y dos puntos. Vale si todos los bloques son pares. |
| Encadenar el Lema T | No encadena. | El piso `s+1` debe seguir los caminos de dos grafos distintos. |
| Regla voraz sin retroceso, cuatro prioridades | Con Pa falla en 1 % a 50 % de los pesos (`registros/voraz_1.json`). | El orden de un piso condiciona el piso siguiente. La regla no mira adelante. |
| Extender el Teorema B a tres bloques pesados | Sin resultado. | El bloque pesado del medio exige alinear un prefijo superior con un prefijo inferior. |

Detalle del muro. Suponé `G = {q, x_0}` en la posición `j_0` del piso inferior. Quitá `q`.
La zona de `G` es el intervalo abierto que ocupa `x_0`. Ningún corte superior puede caer ahí.
A la izquierda del muro, cada bloque pesado prohíbe su parte izquierda.
A la derecha del muro, cada bloque pesado prohíbe su parte derecha, medido sin `q`.
Es el Lema Z reescrito. No dio un invariante que encadene.

## 2. Fijar el primer centro por rango de peso

- Cada rango falla en Fano en 2 % a 3 % de los pesos (`registros/primero_libre_1.json`).
- Con la forma "`G` primero", el éxito depende de `x_0` (`exp_gprimero.py`). `x_0` es el compañero del punto más pesado.
- Suponé que `x_0` es el segundo más pesado de `Q_3`. Entonces "`G` primero" no falló en Fano ni en AG(2,3). Falló una vez en STS(13).
- La regla Pa no falló con órdenes libres. Pa usa el tercer punto de la recta por los dos más pesados. No tengo prueba.

## 3. Rectas de 4 puntos

- R1 falla: 10 puntos, tres rectas de 4 puntos, masa 145. Ver `RESULTADO.md`, sección 8.
- La prueba del Teorema B pide bloques pesados finos. Con pesos unitarios un bloque de 3 puntos no es fino.
- No busqué una regla nueva para rectas de 4 puntos.

## 4. Límites de los programas

- `bloques.py` enumera permutaciones de bloques. Es lento con 9 bloques o más. Sirve hasta 13 puntos.
- `heavyfirst.py` agotó 3 millones de nodos en el contraejemplo de la sección 3. Con 200 millones decidió los diez primeros centros.
- Dos corridas del ascenso de colinas (familias `cat` y `sub`, semilla 2) quedaron parciales. Terminaron 281 y 86 arranques de 300.
- El buscador completo tarda en algunos casos grandes. Prueba las partes en orden de masa decreciente.
- Caso medido: STS(25), instancia 158 de `exp_grandes.py`, primeros centros 7 y 19. La corrida se detuvo ahí.
- `azar_dfs.py` halló pila para esos dos primeros centros con 3 y 13 reinicios (`registros/caso_sts25_azar.json`).
- La búsqueda aleatoria solo confirma existencia. No sirve para probar una falla.
- La corrida del catálogo con rectas de 4 puntos quedó parcial.
- No verifiqué el Lema G con una búsqueda de PVE. La prueba es corta y no usa cómputo.

## 5. Qué no intenté

- Una prueba de T3a en el régimen de pesos casi iguales.
- Un invariante con posiciones prescritas para tres o más bloques pesados.
- STS mayores que 19 puntos.
