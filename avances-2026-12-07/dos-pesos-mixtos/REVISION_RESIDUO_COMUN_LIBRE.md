# Revisión independiente del residuo común sin cota de amplitud

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [RESIDUO_COMUN_LIBRE](RESIDUO_COMUN_LIBRE.md). Revisé a mano el orden con prioridades, los dos ajustes, los cambios al prefijo y la capacidad. El caso de una marca y el de residuo nulo se remiten a los resultados indicados en la nota.

## 1. Reservas y posiciones

Para $r\ge2$ se tiene $2T+r=(2D+9)r+4$. Si $f_i\ge T-1$, la disjunción de rayos deja al menos $2(T-1)-T=W$ unidades sueltas. Si no, se usa $n-T-d'\ge T+1$. Se pueden reservar $W$ unidades contando las adheridas y poner todas las parejas ordinarias después. El ajuste de un bloque modifica su posición nominal y no la referencia del siguiente.

El bloque incompleto es el último de los que empiezan con una sola marca porque está formado por la de menor peso individual y va detrás en los empates. Los bloques prioritarios también van antes. Después del incompleto solo puede haber parejas indivisas que pesen a lo sumo el máximo individual. La pérdida de una marca en el recuento anterior cambia el residuo de $S_j$ precisamente en $-c$. Los otros cambios de inicio son enteros. El hueco mínimo entre bloques es mayor o igual que $2M+8-3-2(M+1)=3$. El inicio negativo es imposible en el primer bloque.

El final máximo se acota por $S_l+1+2(M+1)=2Ml+8l-4$. Con $m$ impar y el incompleto al final se descuenta $M+1$ de la cota. Con el incompleto antes del final se cumple $2B\le M$, luego $B\le D$. Al restar $mB$ queda en todos los casos a lo sumo $W$ de masa ordinaria. La diferencia para completar el segmento es entera por la congruencia de los inicios.

## 2. Prioridad y ajustes

Si sobreviven $2j-1$ marcas de peso al menos $t$, ocupan al menos $j$ bloques. Los prioritarios tienen valor al menos $t$ porque el máximo individual nuevo alcanza $t$. El resto está en orden no creciente. Si el de índice $j$ quedó detrás del incompleto, al menos una de esas marcas está en una pareja de índice $j$ o posterior. El valor del bloque $j$ es entonces al menos $t+B$.

Para una pareja previa de peso $h>b$ hay dos marcas de peso al menos $h-b$ en cada uno de los $j$ primeros bloques anteriores. Esto incluye las prioridades y obliga a que los demás sean parejas. La pareja que prohíbe cortes no estaba tras el incompleto. Si estaba en $S_j$, la primera parte nueva cubre el abierto completo. El retroceso $c$ tras un incompleto queda absorbido por el término adicional $B$. Si estaba en $S_j+1$, venía de dos marcas máximas en el bloque prioritario del piso precedente. Tras aquel borrado sobrevivió una marca de ese mismo peso. El máximo sigue siendo $b$ y la masa de la pareja ajustada es $b+c$. El intervalo termina en $S_j+1+c$, alcanzado también si el comienzo nuevo es $S_j-c$ por $2B-c\ge1+c$.

Una primera parte individual prohibitiva deja el abierto $(S_j-1,S_j)$. Antes del nuevo bloque las posiciones próximas son congruentes a $S_j$ si no se pasó el incompleto. Si ya se pasó, el ajuste a la izquierda cubre el abierto con una pareja desde $S_j-1-c$. Si desapareció el bloque, los $2j-2$ pesos restantes dan la congruencia correcta hasta el final.

Para una segunda parte prohibitiva, los empates entre individuales ponen en primer lugar las que llevan unidad. El bloque anterior era prioritario y todos los precedentes también. Así sobreviven $2j-1$ marcas de peso $b$. El bloque nuevo de índice $j$ no puede ir después del incompleto, porque debería pesar por lo menos $b+B$ allí. Esto descarta el solapamiento de ajustes. Si empieza por una individual, el primer corte queda en $S_j+b$ y el siguiente, si existe, dista al menos uno. Una pareja indivisa de masa mayor o igual que $b+1$ cubre el abierto desde $S_j$. Si pesa menos, la congruencia impide la igualdad con $b$ y se usa $S_j+1$. Como $b>1$, el ajuste conserva ambos extremos necesarios.

## 3. Pisos ordinarios

Detrás del segmento reservado, las posiciones nuevas posteriores al comienzo $x$ de una pareja antigua están en $x-b+\mathbb Z$. El abierto prohibido exigiría un entero entre $b$ y dos, imposible. En la entrada desde el prefijo, el último piso deja todas las marcas abiertas y al menos $W$ unidades sin fusionar detrás de sus intervalos. Si una pareja empieza en $x$, el segmento nuevo ya terminó antes de $x$ y se aplica la misma cuenta con $M$.

Los espacios libres del prefijo y sufijo suman $\binom n2-rT-W-1$ antes de las paridades. Se pierde a lo sumo una unidad en cada fila ordinaria y la única pareja del piso de masa dos. Con $r\le n/9$, $T\le n/2$ y $W\le n/2$, la comparación de capacidad se reduce a $n^2-15n-9\ge0$, válida para $n\ge22$. El balance por ternas se aplica con los pesos originales. La conclusión conserva la hipótesis de residuo común.

En el ejemplo de §6 el final nominal de la pareja nueva es $S_1+2{,}6$. El ajuste lo lleva a $S_1+3{,}6$ y el nuevo comienzo $S_1+1$ queda por debajo del abierto. La incompatibilidad inicial y su corrección son efectivas.
