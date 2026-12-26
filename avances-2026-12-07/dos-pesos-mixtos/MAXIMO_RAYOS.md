# El orden por máximos puede impedir el giro en diez puntos

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Ejemplo y alcance

En un sistema de ternas sin pares repetidos, fíjese un punto $f$. Consideremos el giro de [Giro en nueve puntos, §2](GIRO_NUEVE.md) con $x$ para espesores e $y$ para prefijos. La pila sobre $Q=N\setminus f$ es libre. Para cada desigualdad se requiere un mismo testigo por dominancia que sirva en todo el orden de pesos.

**Proposición asistida por cómputo.** Hay un ejemplo en diez puntos donde ordenar los rayos por máximo creciente en el eje $y$ impide ese giro, aun permitiendo intercambiar los primeros dos rayos. Un intercambio de los rayos segundo y tercero basta para habilitarlo.

Sean $Q=\{0,\ldots,8\}$, con pesos positivos no decrecientes por rótulo, y $f=9$, de peso libre. Las únicas rectas de tres puntos son

~~~
235 567 145 079 478 289 026 349 368 018 169 127
~~~

Ningún par se repite. El orden de máximos crecientes de los rayos por $f$ es

$$34,\ 5,\ 16,\ 07,\ 28.$$

El resultado se refiere a testigos uniformes para todo el orden de pesos. Para un vector concreto las desigualdades numéricas pueden permitir más opciones. No se excluyen otros métodos de inserción de $f$.

## 2. Certificado de imposibilidad

Para $A,B\subseteq Q$ escribamos $A\preceq B$ si $|A\cap[i,8]|\le |B\cap[i,8]|$ para todo $i$. Este criterio equivale a la comparación de masas en todo el orden de pesos por descomposición en incrementos sobre colas. Si falla en una cola se puede usar allí un incremento suficientemente grande.

En la fila del punto $p$ los anteriores $T$ se agrupan en bloques según las rectas por $p$. Los cortes propios son los prefijos de bloques, sin el vacío ni el total, vistos como conjuntos de letras. Para cada corte propio $A$ se pide en la fila siguiente de $Q$ un corte $B$ con

$$A\preceq B\preceq A\cup\{p\}.\tag{1}$$

Un testigo de un corte propio es propio por las cardinalidades extremas. Si la fila tiene último corte propio $P$ se requiere además en la palabra de rayos un corte $S$ con

$$P\preceq S\preceq T.\tag{2}$$

En efecto, con $D$ la masa de $Q$, la caja proyectada de esa fila alcanza simultáneamente las anchuras $D-w(T), w(P)$ en los ejes $x,y$. La escalera de rayos es unión de rectángulos de anchuras $D-w(S),w(S)$. Se exige elegir un mismo rectángulo para la fila en todo el orden de pesos.

Construimos la pila de atrás hacia delante. Cada estado $(M,L)$ retiene los centros aún pendientes y la lista de cortes de la fila que les sigue. Se empieza en $(Q,*)$ sin transición exigida en (1). Para cada $p\in M$ se pone $T=M\setminus\{p\}$. Se prueban todos los últimos bloques $b$ de la fila de $p$ sobre $T$. Si hay más de un bloque, (2) se prueba con $P=T\setminus b$. Cada permutación de los bloques restantes prefijada a $b$ da la lista $K$ de cortes. Si todos pasan (1) hacia $L$, o si $L=*$, se conserva $(T,K)$. Se fusionan duplicados porque las filas anteriores solo necesitan $T,K$. Esta recurrencia conserva por inducción todos los finales de pila admisibles.

Para ambos órdenes iniciales $34,5$ y $5,34$ se obtienen estos recuentos. La columna de soportes cuenta los $M$ distintos.

| Tamaño de $M$ | Estados | Soportes |
|---:|---:|---:|
| 9 | 1 | 1 |
| 8 | 432 | 7 |
| 7 | 177 | 12 |
| 6 | 125 | 8 |
| 5 | 48 | 9 |
| 4 | 0 | 0 |

Así ya fallan las cinco últimas filas de $Q$, aun sin exigir ninguna compatibilidad con las cuatro primeras. [Verificador](control_maximo_rayos.py) y [registro](control_maximo_rayos.log). Basta ejecutar `python3 control_maximo_rayos.py` con Python 3.10 o posterior.

## 3. Reparación local

Para los rayos $34,\ 16,\ 5,\ 07,\ 28$ sirve esta pila. Los índices de cortes propios empiezan en 1. La última columna da los testigos de (1) en la fila indicada para los cortes de la fila anterior, en orden. La penúltima da el testigo de (2).

| Centro | Palabra | Giro | Paso entrante |
|---:|---|---:|---|
| 1 | vacía | — | — |
| 4 | 1 | — | — |
| 5 | 14 | — | — |
| 6 | 1 4 5 | 1 | — |
| 0 | 1 6 4 5 | 2 | 1 2 |
| 3 | 0 1 6 4 5 | 2 | 2 3 4 |
| 8 | 01 36 4 5 | 3 | 1 1 2 3 |
| 7 | 3 0 56 1 48 | 3 | 2 3 4 |
| 2 | 35 4 06 17 8 | 4 | 1 1 3 3 |

## 4. Persistencia al agregar puntos livianos

**Lema.** Si existe una pila con (1) y (2), subsiste tras eliminar de $Q$ un segmento inicial del orden de pesos, reteniendo $f$ y restringiendo el orden de rayos. Si se ordenaban por máximo creciente, eventualmente intercambiando los dos primeros, la misma regla sigue valiendo.

En efecto, sea $H$ la cola de puntos conservados. La proyección $A\mapsto A\cap H$ preserva la dominancia porque las colas de $H$ son colas originales. En la fila de un centro conservado se borran las letras eliminadas y los bloques vacíos. Esto da precisamente los bloques de la restricción y cada nuevo corte propio proviene de un corte propio original.

Entre dos centros consecutivos conservados, partamos de un corte propio de la primera fila restringida y levantémoslo a la primera fila original. Sigamos testigos de (1) hasta la segunda fila original. Todos siguen siendo propios. Al restringir, el primer paso satisface (1) con el centro conservado. Cada paso intermedio con centro eliminado se proyecta en una igualdad por antisimetría de $\preceq$. De este modo vale (1) entre las dos filas restringidas. Para (2), el último corte propio restringido está contenido en la imagen del último original. La imagen de su testigo $S$ lo domina y sigue dominada por $T\cap H$. Es un corte propio pues es no vacío y $T\cap H$ excluye al centro conservado.

Los rayos que sobreviven retienen su máximo. Los eliminados tenían máximos menores que todos los supervivientes. El intercambio inicial, de haberlo, o desaparece o sigue afectando solo a los dos primeros rayos.

**Consecuencia.** Todo sistema de ternas en $n\ge10$ que induce el ejemplo sobre $f$ y los nueve puntos de mayor rótulo de $Q$ conserva la obstrucción. Pueden agregarse, por ejemplo, tantos puntos más livianos como se quiera sin nuevas ternas.


[Revisión independiente](REVISION_MAXIMO_RAYOS.md). También se obtiene una pila por dominancia con cualquiera de los otros dos intercambios adyacentes que no tocan el primer rayo.
