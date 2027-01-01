# Preparar una pareja de lados opuestos antes de cada fila de tres vecinos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado directo

Mantenemos la geometría y el orden de pesos de [TRES_CENTROS_CAMBIOS](TRES_CENTROS_CAMBIOS.md). Hay $m\ge3$ centros de peso entero positivo común $A$. La geometría entre ellos es arbitraria. Los demás puntos $q_1,\ldots,q_n$ tienen pesos enteros positivos $b_1\le\cdots\le b_n$. Toda recta de al menos tres puntos que toca uno de ellos es una terna con un centro y dos de esos puntos. Sea $N_i$ el conjunto de vecinos anteriores de $q_i$ en esas ternas. Ponemos $t_i=|N_i|$ y pedimos $t_i\le3$. Con tres centros es automático.

**Teorema.** Basta que para todo $i$ con $t_i=3$ se cumpla
$$
 |N_{i-1}\setminus N_i|\le1 .
 \tag{1}
$$
Entonces el vector $h$ del dual de la expansión se realiza por un ideal puro en tres variables.

En particular, se permiten filas de tres vecinos cualesquiera si inmediatamente antes de cada una hay una fila de a lo sumo un vecino. No se pide cota sobre la cantidad de vecinos posteriores. Tampoco se requiere bipartición del grafo de vecinos. En §3 damos una versión con intervalos, de la que sale el teorema. La prueba es a mano.

## 2. La masa de las dos listas

Usamos la composición de [TRES_CENTROS_BIPARTITO, §§3 y 4](TRES_CENTROS_BIPARTITO.md). Para $m>3$ anteponemos a cada fila $m-3$ letras fijas de peso $A$. La parte siguiente, antes de las fusiones en sus dos extremos, es
$$
 A,\ L,\ A+h,\ R,\ A .
$$
Los exteriores anteriores se distribuyen entre las dos listas $L,R$ y un posible vecino distinguido de $N_i$ cuya masa es $h$. Si no se distingue a nadie se toma $h=0$. Los otros vecinos se fusionan con los extremos de su lado. Se admite a lo sumo uno de ellos a cada lado. Las masas de las partes son las de la contracción real.

Basta que las masas de $L,R$ antes de fusionar no disminuyan al pasar de la fila $r-1$ a la fila $r$. En efecto, desde la izquierda, los cortes junto a $L$ van desde una posición a lo sumo a $b_{r-1}$ del separador izquierdo hasta el final de $L$, con saltos de a lo sumo $b_{r-1}$. Lo mismo vale desde la derecha junto a $R$. Es la ventana de la nota citada. La comparación no exige que cada letra individual mantenga su lado.

En cada paso entra el pivote anterior $q_{r-1}$. Si una letra deja una lista para ser distinguida, reponemos su masa poniendo el pivote en esa lista. Si el distinguido es el pivote mismo o ya lo era en la fila anterior, no se requiere tal reposición. Una letra que vuelve de la parte central puede ir a cualquiera de los dos lados. Si sobra el pivote también puede ir a cualquiera.

Hay otra operación cuando $t_r\le1$. En ese caso dejamos la parte central sin vecino. Podemos pasar una letra de una lista a la otra y reponerla con el pivote entrante. La eventual única fusión de la fila se hace en el extremo que corresponda después del cambio. Así podemos imponer lados opuestos a dos puntos cualesquiera de $q_1,\ldots,q_{r-1}$. Si alguno es el pivote entrante o acaba de salir del centro, se le asigna directamente el lado necesario. Si ambos ya estaban en listas y del mismo lado, cambiamos uno de ellos y el pivote entra en su lugar. Su peso basta en todos los casos.

## 3. Preparación por intervalos

**Criterio.** Para cada fila $i$ con $t_i=3$ elegimos un índice $r_i<i$ y una pareja $P_i\subseteq N_i$ cuyos dos puntos ya están entre $q_1,\ldots,q_{r_i-1}$. Según el tipo de la fila elegida se exige lo siguiente.

- Si $t_{r_i}\le1$ no hay condición adicional.
- Si $t_{r_i}=2$ se pide que $P_i$ tenga al menos un punto en $N_{r_i}$.
- Si $t_{r_i}=3$ se pide $P_i\subseteq N_{r_i}$.

Pedimos que los $r_i$ sean distintos. Si dos intervalos semiabiertos $[r_i,i)$ y $[r_j,j)$ se solapan, pedimos $P_i\cap P_j=\varnothing$. Con estas elecciones basta para la conclusión del teorema.

*Prueba.* En cada fila de tres vecinos se usarán los dos puntos de la pareja ya preparada como vecinos de los extremos. El tercero será el distinguido. Explicamos cómo preparar y conservar una pareja.

1. En $r_i$ con $t_{r_i}\le1$ usamos el cambio de lista de §2 para dejar los dos puntos en lados opuestos.
2. Si $t_{r_i}=2$ distinguimos a uno de los puntos comunes. El otro miembro de $P_i$ queda en una lista. Guardamos para el distinguido el lado opuesto, que tomará al salir del centro.
3. Si $t_{r_i}=3$ esa fila ya tenía su propia pareja preparada. Dos de sus vecinos quedan en lados opuestos y uno va al centro. Si $P_i$ son los dos de los lados, mantenemos sus posiciones de lado. Si incluye al distinguido, le guardamos el lado opuesto al otro punto de $P_i$.

Mientras la pareja esté vigente conservamos esos dos lados, incluso si uno de sus miembros pasa por la parte central. Al salir vuelve al lado guardado. Cuando no hay preparación nueva y $t_r\le1$ dejamos el centro sin vecino. Cuando no hay preparación nueva y $t_r=2$, se puede distinguir cualquiera de los dos. En ambos casos funciona §2. En una fila de tres, la pareja requerida no va al centro. Si un miembro estaba allí, se lo coloca en su lado guardado. Se respeta la masa porque el único retiro de una lista para ir al centro se cubre con el pivote.

Las parejas vigentes no interfieren entre sí. Los cambios de lado de una preparación nueva afectan solo a sus dos miembros y, si hace falta, al pivote que recién entra. Este último no puede pertenecer a una pareja preparada antes, por la condición sobre índices. Si termina un intervalo en el paso en que empieza otro, esa fila es de tres vecinos y se aplica la regla 3, que satisface la pareja de llegada antes de guardar los nuevos lados.

Así todas las filas se pueden construir en orden. La primera fila no tiene vecinos. Se parte de la restricción de los centros y se insertan los exteriores en las losas de sus contracciones. La base, la serie por borrado y contracción y la pureza quedan justificadas por [TRES_CENTROS_CAMBIOS, §2](TRES_CENTROS_CAMBIOS.md) y la ventana de §2. Esto prueba el criterio.

Para (1) basta $r_i=i-1$. Si $t_{i-1}\le1$, al menos dos vecinos de $q_i$ ya están antes de $q_{i-1}$. Si $t_{i-1}=2$, hay al menos un vecino común y podemos completar la pareja con otro de los presentes. Si $t_{i-1}=3$, hay dos vecinos comunes. Los intervalos son disjuntos. Esto prueba el teorema. $\square$

## 4. Ejemplos y límites

Se pueden elegir primero los puntos $x_1,\ldots,x_d$. Después se alternan puntos sin vecinos anteriores y puntos con tres vecinos entre los $x$. Para los de tres vecinos se permite cualquier lista de ternas en la que cada $x$ se use a lo sumo tres veces, con tres centros, siempre que sus incidencias hayan sido asignadas a centros sin repetir pares. Se permiten más usos con más centros. La condición (1) es inmediata. También se pueden formar aristas previas entre los $x$, incluso un ciclo impar, siempre que se conserven los límites de vecinos anteriores y la disjunción de pares.

El intento de reservar siempre una fila vacía justo antes de cada demanda puede fallar. Por ejemplo, con varias filas consecutivas de tres vecinos distintos y disjuntos entre filas, desde la segunda ya no se aplica (1). El criterio de §3 todavía las cubre si hay suficientes filas anteriores distintas con los puntos de cada pareja ya presentes. No se prueba aquí que exista una planificación para toda geometría.

[Revisión independiente](REVISION_TRES_CENTROS_PREPARACION.md).
