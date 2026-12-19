# Una palabra sin parejas y dos palabras sin parejas

Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. [Revisión independiente por IA](REVISION_DOS_SUELTAS.md).

Trabajamos con rectas de hasta tres puntos y orden por peso puro. Usamos la dominancia de un lado de [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §3. Todos los argumentos son a mano. No hay prueba general.

Si el centro anterior es $c$, todo prefijo viejo $P$ de tamaño $k$ pide un prefijo nuevo $V$ con

- $|V|=k$ y $P\preceq V$, o
- $|V|=k+1$ y $V\preceq P\cup\{c\}$.

Como $c$ es la letra de mayor rótulo en la palabra nueva, la segunda desigualdad equivale a $\operatorname{sh}(V)\preceq P$. Aquí $\operatorname{sh}$ borra la mayor letra. Escribimos $D_k$ para el conjunto de las primeras $k$ letras de una disposición $D$, solo si hay un corte en $k$.

## Una palabra sin parejas no alcanza en el modelo de un lado

**Ejemplo.** Los puntos son $0,\ldots,17$. Las únicas ternas son $\{i,15-i,17\}$ con $0\le i\le 7$. Es un sistema de ternas porque esas ocho parejas son disjuntas. Los tres últimos centros son $g=15$, $z=16$ y $t=17$. El punto $z$ está aislado.

La palabra de $g$ tiene solo letras sueltas. Elegimos una disposición $B$ que empiece por

$$13,3,4,5,6,7,14.$$

Las demás letras van en cualquier orden. Esta disposición termina una pila del prefijo hasta $g$. Basta restringir $B$ a las letras de cada palabra anterior. Al insertar una letra en cualquier posición, cada prefijo se conserva o se agranda con esa letra.

**Afirmación.** No hay disposiciones $S$ de la palabra de $z$ y $A$ de la palabra de $t$ que den $B\to S\to A$ de un lado.

*Prueba.* La palabra de $z$ tiene solo letras sueltas. En $A$ están las ocho parejas y la letra suelta $z$. Sea $Q_j$ la unión de las primeras $j$ parejas de $A$, sin contar $z$. Tiene $j$ letras de rótulo al menos 8. Además tiene tantas letras de rótulo al menos 13 como de rótulo a lo sumo 2.

Si hay al menos cuatro parejas antes de $z$, tenemos $A_6=Q_3$, falta el corte 7 y $A_8=Q_4$. Para servir $S_6$ y $S_7$ se requiere

$$S_6\preceq Q_3,\qquad \operatorname{sh}(Q_4)\preceq S_7.$$

No puede ser $B_6\preceq S_6$. El conjunto $Q_3$ debería tener al menos una letra de rótulo al menos 13 y ninguna de rótulo a lo sumo 2. Tampoco puede ser $S_7\preceq B_6\cup\{g\}$. A la izquierda hay por lo menos tres letras de rótulo al menos 8. A la derecha hay dos.

Si hay a lo sumo tres parejas antes de $z$, tenemos $A_7=Q_3\cup\{z\}$, falta el corte 8 y $A_9=Q_4\cup\{z\}$. Para servir $S_7$ y $S_8$ se requiere

$$S_7\preceq Q_3\cup\{z\},\qquad Q_4\preceq S_8.$$

No puede ser $B_7\preceq S_7$. El conjunto $Q_3\cup\{z\}$ debería tener al menos dos letras de rótulo al menos 13 y ninguna de rótulo a lo sumo 2. Tampoco puede ser $S_8\preceq B_7\cup\{g\}$. A la izquierda hay por lo menos cuatro letras de rótulo al menos 8. A la derecha hay tres. $\square$

Queda descartada también la regla que pide juntar en $S$ cada pareja de $A$. En efecto, si existiera tal $S$ con $B\to S$, podríamos poner primero $z$ en $A$ y después las parejas en el orden de $S$. Cada prefijo par $S_k$ se serviría con $A_{k+1}=S_k\cup\{z\}$. Cada prefijo impar $S_k$ se serviría con $A_k=S_{k-1}\cup\{z\}$.

El ejemplo refuta la extensión de **toda** pila previa. No refuta D2 ni G1. De hecho, el sistema admite una pila de un lado, según el resultado siguiente aplicado a las palabras de 15 y 16.

## Dos palabras seguidas sin parejas alcanzan

**Proposición.** Sean $g,u,v,t$ centros seguidos. Si las palabras de $u$ y $v$ tienen solo letras sueltas, se puede pasar de cualquier disposición $B$ de la palabra de $g$ a cualquier disposición $A$ de la palabra de $t$ en tres transiciones de un lado.

*Prueba.* En $u$ tomamos $D$ con las letras en orden decreciente. Para cada prefijo de $B$ de tamaño $k$ se cumple $B_k\preceq D_k$, pues $D_k$ toma las $k$ mayores letras disponibles. En $v$ sirve cualquier orden $E$. Para cada $k$ se cumple $\operatorname{sh}(E_{k+1})\preceq D_k$, pues al quitar la mayor letra quedan $k$ letras de la palabra de $u$.

Para pasar a $A$ elegimos $E$ abriendo sus parejas y borrando $v$. Si $E_k$ llega al borde de un bloque de $A$ leído sin $v$, el prefijo correspondiente de $A$ es $E_k$ o $E_k\cup\{v\}$. Si $E_k$ termina dentro de una pareja $[x,y]$ distinta del bloque de $v$, con $x$ ya leído e $y$ pendiente, hay dos posibilidades.

- Antes del bloque de $v$ sirve $A_{k+1}=E_k\cup\{y\}$, porque $y<v$.
- Después sirve $A_k=(E_k\setminus\{x\})\cup\{v\}$, porque $x<v$.

El bloque de $v$ queda vacío o con una letra tras borrarlo, de modo que no hay otro caso. $\square$

**Consecuencia.** En todo primer prefijo malo con al menos cuatro puntos, al menos uno de los dos centros inmediatamente anteriores a la cima cierra alguna terna.

**Otros criterios.** La última transición de la prueba satisface incluso ambas desigualdades $E_k\preceq V\preceq E_k\cup\{v\}$. Para la pila D y para pesos fijos en orden no decreciente basta una sola palabra intermedia sin parejas. En efecto, la transición hacia ella es automática. La pila D solo pide condiciones para parejas nuevas. Con pesos fijos, los saltos de masa entre cortes nuevos no superan el peso del centro anterior. Ver [T3 del 29 de noviembre](../../avances-2026-11-29/t3/RESULTADO.md), frase «Una transición sin pares inferiores anida siempre» y §5.4.

## Control de las construcciones

El ejemplo de 18 puntos se trata solo a mano. El [control](control_dos_sueltas.py) prueba las construcciones positivas en palabras locales de hasta doce puntos. Para la proposición recorre las disposiciones de ambos extremos sin exigir que provengan de un mismo sistema. Comprueba las tres transiciones y las dos desigualdades de la última. El [registro](control_dos_sueltas.log) separa la enumeración de la muestra.
