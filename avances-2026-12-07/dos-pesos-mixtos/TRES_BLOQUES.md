# Tres bloques pesados y el orden de los extremos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Intento

Usamos la [regla R1 y el Teorema B](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md). Cada recta contiene a lo sumo tres puntos. Se elige el primer pivote. Los siguientes tienen peso máximo entre los puntos restantes. Cada fila ordena las clases que resultan al contraer el pivote tras los borrados anteriores. Una clase es pesada si su masa supera en al menos dos el peso del próximo pivote.

Con a lo sumo dos bloques pesados por fila se pueden poner todos en los extremos. El intento era pasar a tres manteniendo dos extremos pesados cuando los haya. Fracasa incluso si cada punto está en a lo sumo tres ternas y el primer pivote elegido es el de mayor peso.

## 2. Obstrucción

Fijemos un entero $d\ge1$. Dos puntos $p,q$ pesan $14d,13d$. Los demás son $a_1,a_2$ de peso $12d$, $b_1,b_2$ de peso $11d$, $c_1,c_2$ de peso $9d$ y $d-1$ libres de peso uno. Las ternas son
$$
 p a_1 c_1,\quad p a_2 c_2,\quad p b_1 b_2,\qquad
 q a_1 b_1,\quad q a_2 b_2 .
$$
No repiten pares. Completamos con las rectas ordinarias.

Si empezamos con $p$, sigue $q$. Las masas pesadas de la primera fila son $21d,21d,22d$. Las de la segunda son $23d,23d$. Supongamos que ambas filas tienen bloques pesados en los dos extremos.

A cada lado del bloque pesado interior de la primera fila hay otro bloque pesado. Uno de los lados no contiene la letra $q$. Leemos ambas filas desde ese lado. Es lícito invertirlas juntas porque la diferencia de masas totales es $13d$. Sea $P$ la masa anterior al bloque pesado interior en ese sentido. Entonces
$$
 21d\le P\le22d+d-1<23d.
$$
El corte inicial de la segunda fila es $23d$. Exige un corte de la primera en $[23d,36d]$. El corte siguiente a $P$ vale al menos $P+21d\ge42d$. Por tanto la ventana está vacía. Ningún orden con esos extremos funciona.

## 3. Qué sí funciona

Se puede mantener R1 y empezar con $p$. Multiplicamos las masas escritas por $d$. El símbolo $U$ representa en cambio $d-1$ letras individuales de peso uno. No se multiplica por $d$. Tomamos en los tres primeros pisos
$$
 \begin{aligned}
 p &: (21,13,U,22,21),\\
 q &: (23,9,U,23,9),\\
 a_1 &: (11,12,9,U,11,9).
 \end{aligned}
$$
En la primera transición, los cortes $23d$ y $32d+i$ para $0\le i\le d-1$ alcanzan $34d$ o $34d+i$, respectivamente. El corte $55d+d-1$ alcanza $56d+d-1$. En la segunda, $11d$ y $23d$ alcanzan $23d$. Los cortes $32d+i$ coinciden y $43d+d-1$ alcanza $55d+d-1$. Los aumentos son como máximo $13d$ y $12d$ respectivamente. Desde la tercera fila todo es individual y basta borrar cada nuevo pivote en la palabra.

Con primer pivote libre también se puede empezar por $a_1$. Quedan a lo sumo dos ternas por punto tras ese borrado y el Teorema B basta. Esta familia descarta solo la prescripción conjunta de los extremos y del primer pivote. No refuta [T3](../../avances-2026-11-29/t3/RESULTADO.md) ni R1.

Otra instancia de Codex revisó la obstrucción y aportó los órdenes de §3. Ningún humano revisó este texto.
