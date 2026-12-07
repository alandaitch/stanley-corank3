# Revisión de la refutación de RLω

7 de diciembre de 2026. Revisión por otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** El argumento da un contraejemplo de existencia a [RLω, §6.14](../../avances-2026-12-04/w2-fichas/RESULTADO.md) con pesos 2 en la recta y 3 afuera. No encontré un error lógico. Revisé las dos versiones del lema de bloque. La corta permite decidir todo el suceso auxiliar dentro del bloque.

## Distribución y cuantificadores

Cada arista está en una sola fila, la del extremo anterior según el orden de vértices. Compartir vértices no crea dependencias en el modelo sin condicionar. En cambio, imponer de entrada que el coloreo sea propio sí las crearía. La prueba evita esa trampa. Para acotar por arriba, exige únicamente la ausencia de repeticiones dentro de cada fila de las parejas usadas y un control necesario entre las dos filas. Esos sucesos dependen de conjuntos disjuntos de aristas.

Dentro de una pareja, condicionado a que no haya repeticiones en cada fila, se tienen dos subconjuntos uniformes independientes. Sus colores comunes están permitidos. Dos sucesiones de Bernoulli independientes condicionadas a sus respectivos totales dan esa ley. Para `p=m/q`, el cociente entre probabilidades binomiales consecutivas cambia de lado de 1 al alcanzar `m`. La masa en `m` es al menos `1/(q+1)`. Lo mismo vale para `m−1`. Por eso el costo de quitar ambos condicionamientos es a lo sumo `(q+1)²`. No hace falta pagar por la ausencia de repeticiones al volver al modelo inicial, pues su probabilidad es a lo sumo uno.

## Lema de bloque

Al cruzar `x` por primera vez, cada recorrido llega a una posición de `[x,x+4]`. Condicionar a los dos prefijos exactos hasta esos cruces deja independientes y con la misma ley ambas colas. Si la posición del segundo recorrido tiene la paridad incorrecta, un solo paso de 5 antes del objetivo la corrige. Los pasos de 2 preservan la paridad. El objetivo es la coordenada `b+1`, interior al paso de 5 que empieza en `b` en el primer recorrido.

- **Versión corta.** Se inspeccionan `3C/4` pasos desde cada cruce. El único largo del primero tiene índice en `[C/4,C/2)`. El segundo tiene todos cortos o un único largo en `[0,C/8)`. La paridad del segundo queda ajustada a más tardar en `x+C/4+7` y alcanza al menos `x+3C/2`. El objetivo está en `[x+C/2+1,x+C+3]`. Incluso con todos los pasos largos, el máximo alcanzable es `x+4+15C/4 < x+4C` para el valor de `C` usado. La probabilidad condicional es al menos `(1/8)(1/16)(1/4)² = 1/2048`.
- **Versión inicial.** Con `2C` pasos, índice del primero en `[C,3C/2)` y el eventual largo del segundo en `[0,C/2)`, se ajusta la paridad a más tardar en `x+C+7`. Se llega al menos a `x+4C`, y el objetivo está en `[x+2C+1,x+3C+3]`. La cota es `(1/4)² (1/4)^4 = 1/4096`. El suceso auxiliar puede mirar después del bloque. Para iterar hay que registrar solo la falla interior, observable al cruzar el borde derecho.

En ambas versiones se puede usar `1/4096`. La desigualdad `(1−1/C)^C ≥ 1/4` vale por monotonía desde `C=2`, por ejemplo derivando el logaritmo y usando `log(1+t) ≤ t`. El objetivo es positivo y estrictamente menor que `2q`. Como los primeros `q` pasos alcanzan al menos `2q`, el corte es propio aun sin condicionar a los totales. La ventana `[b+1,b+4]` no contiene extremo de paso del primer recorrido.

## Cuentas finales y alcance

Hay `n/2` bloques y `n/4` parejas. La última fila usada tiene `n/2` aristas. Para cada pareja sale `(q+1)² exp(−n/8192)`. Tras la unión sobre `n! q!` órdenes, el exponente dividido por `n` es a lo sumo `61(2^18+3/2)−2^27 < −2^25`. La fracción de propios es al menos `exp(−2n²/C)` por exposición secuencial, con exponente dividido por `n` igual a `−2^25`. La comparación es estricta.

Los colores no usados son puntos libres de la recta. Se incluyen en el orden y en el peso de cada fila. No se necesitan lugares virtuales. La construcción da un espacio lineal de rango tres, con cada clase de peso 2 o 5 y ventana 3. El orden de los vértices y el de los colores se eligen libremente dentro de la unión. La implicación de HI hacia una recta fija también se comprueba directamente comparando cortes del mismo índice. Con HI, sus diferencias son 0 o 3. Insertar colores vacíos no las altera. El Teorema LU de la misma nota, §6.3, permite variar el orden de las clases y se aplica aquí. Por eso el fallo de RLω deja abierta RL.
