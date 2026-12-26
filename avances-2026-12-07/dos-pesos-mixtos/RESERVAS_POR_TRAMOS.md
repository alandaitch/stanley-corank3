# Cualquier cantidad fija de colores y ternas con margen en los pares

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con rectas de hasta tres puntos. Hay $r$ clases de pesos enteros positivos, ordenadas por peso no decreciente. Se permiten empates. Los tamaños son $m_i$.

**Teorema.** Fijemos $r$ y $0<\delta<1$. Si $\min m_i$ es suficientemente grande en función de $r,\delta$, basta que en cada par de clases $i,j$ al menos una fracción $\delta$ de los pares de puntos de esas clases no esté en ternas. Para $i=j$ contamos los $\binom{m_i}2$ pares internos. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Todos los tipos de terna pueden coexistir. No se exigen proporciones comparables de tamaños ni cotas sobre los pesos. La prueba es a mano. En §2 se debilita la hipótesis y en §3 se da un test finito.

## 2. Lo que consume cada clase

Insertamos las clases en el orden indicado. Para la primera usamos el resultado unitario [D′](../../continuacion-2026-11-27/informe.md) dilatado. Para cada clase posterior $A$ de tamaño $a$ y peso $\alpha$ contamos solo las ternas en que $A$ es la clase de mayor índice. Escribimos
$$
 F=\#AAA,\qquad P_i=\#AAi,\qquad Z_{ij}=\#Aij\quad(i\le j<A).
$$
Para los subíndices de $Z$ usamos también notación simétrica. Ponemos $U_i=2Z_{ii}+\sum_{j<A,\ j\ne i} Z_{ij}$.

**Versión más amplia.** Basta en cada paso
$$
 2F+\sum_{i<A}P_i\le (1-\delta)a^2/2,\qquad
 U_i+2P_i\le(1-\delta)a m_i\quad(i<A). \tag{1}
$$
En efecto el número de pares internos usados por ternas es al menos $3F+\sum P_i$. El de pares entre $A$ e $i$ usados es al menos $U_i+2P_i$. Se deduce (1) de la hipótesis original. Los pares empleados en ternas de clases aún posteriores no se necesitan en las cuentas actuales.

## 3. Una reserva nueva en cada tramo

Partimos los $a$ puntos en tramos sucesivos de tamaños $p_j+1$, con $p_j\ge1$. El primer punto de cada tramo se usa para separar. En los otros $p_j$ pisos se mantienen reservas de parejas fijas que pueden activarse o no. Sea $s_j$ la cantidad de letras de $A$ ya insertadas inmediatamente después de la separación del tramo $j$. Ponemos
$$
 L=\sum_j p_j,\qquad T=\sum_j p_j s_j.
$$
En el tramo $j$ reservamos las siguientes cantidades de parejas de letras presentes.
$$
 f_j=\lceil F s_j/T\rceil\quad(AA),\qquad
 q_{ji}=\lceil P_i s_j/T\rceil\quad(Ai),\qquad
 z_{ih}=\lceil Z_{ih}/L\rceil\quad(ih,\ i\le h<A).
$$
Escribimos $z_{hi}=z_{ih}$. El test finito es
$$
 2f_j+\sum_{i<A}q_{ji}\le s_j,\qquad
 q_{ji}+2z_{ii}+\sum_{h<A,\ h\ne i}z_{ih}\le m_i \quad(i<A). \tag{2}
$$
Si pasa en cada clase, no se requiere (1) ni tamaño mínimo, salvo la existencia de las particiones usadas. Las desigualdades permiten tomar todas las parejas de un tramo disjuntas. Los $p_j$ pisos ofrecen en total al menos las frecuencias pedidas al sumar los tramos, por las definiciones de $T,L$. Para cada tipo elegimos exactamente el número de activaciones necesario, independientemente de los demás.

## 4. La palabra de cada tramo

Usamos la construcción de [SIETE_TIPOS_RESERVA, §3](SIETE_TIPOS_RESERVA.md) y damos la verificación sin depender de su núcleo de tres colores. Al entrar al tramo de una clase de peso $\alpha$ el ideal anterior, de masa de puntos $D$, satisface
$$
 y+z\le D-\alpha_{\rm ant}-1 ,
$$
donde $\alpha_{\rm ant}$ es el máximo peso de los puntos ya insertados. Para la primera clase esto vale por el grado unitario antes de dilatar. En rango menor que tres el ideal inicial es vacío.

Insertamos el punto de separación. Su lista tiene todas las letras anteriores sueltas, en cualquier orden. Para cada punto de la proyección anterior el primer corte mayor que $z$ es a lo sumo $z+\alpha_{\rm ant}\le D-y-1$. Sirve pues la escalera de esa lista. El orden se elige mirando la primera lista de reservas del tramo. Allí ponemos todas las parejas contiguas y las letras no reservadas en cualquier orden. Para la separación usamos esa misma palabra abierta sin la letra que se incorpora en la separación.

Para cada uno de los $p_j$ pisos insertamos el punto nuevo con la lista de los anteriores, fusionando solo las parejas activas en ese piso. En la primera transición se añade la letra de separación a la palabra abierta en el lugar previsto. En las siguientes se añade al final el punto insertado en el paso anterior. Un corte anterior tiene posición igual o aumentada en $\alpha$ en la palabra nueva abierta. Si la posición sin aumento parte una pareja, usamos su extremo final. Si la posición aumentada parte una pareja, usamos su inicio. Así hay un corte nuevo entre el anterior y el anterior más $\alpha$, porque cada letra pesa a lo sumo $\alpha$.

En cada inserción se pone primero la losa de espesor $\alpha$ con esa escalera y se traslada la pieza anterior en $\alpha$ por $x$. Las inclusiones dan cierre por divisores. Las esquinas al final de cada espesor tienen grado igual a la masa nueva menos tres. La proyección es la de la última escalera insertada. Si la masa tras la inserción es $D'$, la suma de las dos coordenadas en ella es a lo sumo $D'-\alpha-2$. Se restablece así la condición para la separación siguiente, incluso al cambiar de clase.

Para la serie partimos de todas las letras individuales, que darían el uniforme fuera de la primera clase. Por [la identidad de la corrección](../virtual-extension/APLICACION.md), en el polinomio de Tutte cada activación paga el producto de los tres factores de la terna con signo negativo. Las activaciones pueden repetir una misma pareja en pisos distintos porque solo se necesita la suma de los productos, como en [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md). La primera clase ya lleva sus correcciones internas. Con ello se paga exactamente la corrección de cada tipo. Esto prueba el test finito.

## 5. El primer tramo y los redondeos

Para obtener (2) de (1) hay que evitar que $s_1=1$ fuerce tantas reservas como tipos. Usamos primero un tramo inicial sin reservas de tamaño $\lceil\sqrt a\rceil$. En ese tramo insertamos solo individuales como en §4. **No lo contamos en las sumas $L,T$**. Para el resto tomamos $K$ tramos de tamaños lo más iguales posible, con $K$ fijo y $1/K<\delta/2$. Todas las letras del tramo inicial quedan disponibles para las reservas posteriores.

Al crecer $a$ tenemos $L/a\to1$ y
$$
 \frac{T}{a^2}\ \longrightarrow\
 \sum_{j=1}^K\frac1K\frac{j-1}K=\frac{1-1/K}{2}.
$$
En particular, para una constante $\eta>0$ que solo depende de $\delta,K$, desde cierto tamaño
$$
 (1-\delta)\max\{a/L,\ a^2/(2T)\}\le1-\eta .
$$
Antes de redondear, el primer miembro de la primera condición de (2) es $(2F+\sum P_i)s_j/T\le(1-\eta)s_j$. En la segunda es
$$
 P_i s_j/T + U_i/L\le(1-\eta)m_i
$$
por $s_j\le a$ y (1). Redondear añade a lo sumo $r+1$ a cada cantidad. Todos los $s_j$ son al menos $\lceil\sqrt a\rceil$ y todos los $m_i$ tienden a infinito. El margen absorbe esos errores de manera uniforme para las clases. Se obtiene (2) con el tramo inicial omitido de las demandas y el mismo argumento de §4. Esto prueba el teorema. $\square$

## 6. Límite

Sin el tramo inicial, si $F>0$ se pediría $2\lceil F/T\rceil\ge2$ letras de $A$ cuando solo hay una. Tampoco alcanza este diseño si un par de clases $A,i$ está saturado exclusivamente por ternas $Aii$. Entonces $2Z_{ii}=a m_i$ y, como $L<a$, el segundo consumo de (2) supera $m_i$. No se infiere un fallo de la conjetura. Falta usar los pisos de separación para pagar demandas saturadas o prescindir de ellos.

[Revisión independiente](REVISION_RESERVAS_POR_TRAMOS.md).
