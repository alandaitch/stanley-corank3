# Tres pesos con clase superior fija. Reducción a tablas pequeñas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. La reducción es a mano. No se afirma que todas las tablas propuestas tengan solución.

## 1. Enunciado

Retomo [Dos primeras](DOS_PRIMERAS.md), §1, y [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md), §§3–5, en adelante SC. Hay $a,b,c$ puntos de colores $A,B,C$, de pesos $\alpha\ge\beta\ge\gamma>0$. Trabajamos en un matroide simple de rango tres con pesos enteros positivos y tres clases no vacías. Todas las rectas tienen a lo sumo tres puntos. El problema de las tres clases con $a$ fijado se reduce a una condición suficiente finita, con a lo sumo $2a+2$ letras de cada uno de los otros colores en la tabla. No se requieren cotas sobre sus tamaños originales. La tabla solo usa las $a$ filas de $A$ y **una frontera** de la clase $B$. No se verifican aquí todas sus entradas. Es una condición suficiente, no una caracterización.

La idea es que los bloques superiores constantes de $BC$ se pueden retirar incluso si su cantidad excede lo que pide la frontera de $B$. En el exceso retiramos dos de esos bloques frente a cuatro sueltas $BBCC$ de la frontera. El desplazamiento global de $\beta$ es decisivo.

## 2. La frontera inferior

Insertamos los colores $C,B,A$ en ese orden. Escribimos $X$ para un bloque mixto $BC$ y $L,S$ para los bloques puros $BB,CC$. Reservamos los símbolos $B,C$ sin agrupar para letras individuales.

Sea $H$ el número de ternas $BBC$ y sea $k$ el menor entero con $bk-k(k+1)/2\ge H$. Si $H=0$, tomamos $k=0$. Por las cotas de [Dos primeras](DOS_PRIMERAS.md) se tiene $0\le k\le\min(b-1,c)$. La palabra de la última $B$ antes de entrar en $A$ tiene $b-1$ letras $B$, $c$ letras $C$. En la comparación con la primera $A$ dejamos abiertas sus parejas puras.

Una frontera admisible $R$ tiene un prefijo $X^k$ y una cola de sueltas donde se puedan marcar parejas consecutivas de cada color dejando a lo sumo una letra sobrante de cada color. Si sobra una $C$, debe estar al inicio de la cola. Se permite asimismo, para $k\ge1$, mover esa $C$ sobrante al lugar inmediatamente anterior a la última $X$. No se impone orden relativo entre las parejas marcadas de la cola ni que la $B$ sobrante esté al final.

Esta forma da las capacidades de los pisos de $B$ por SC, §5. Si al borrar una $B$ no baja el número mixto retiramos la $B$ suelta o una de una pareja. Si baja, retiramos la $B$ de la última $X$. En la primera bajada la $C$ liberada puede emparejarse con la $C$ sobrante si existía, incluso en la variante anterior a la última $X$. Desde la segunda bajada todas las $C$ quedan juntas, pues ya no hay $B$ fuera del prefijo. El reparto de las cantidades mixtas de [Cinco tipos en tres colores](CINCO_TIPOS_TRES_COLORES.md), §2, garantiza las dos capacidades puras, exactamente como en [Dos primeras](DOS_PRIMERAS.md), §1. Se cierran las parejas puras necesarias en cada piso. En particular cerrar algunas en la frontera solo quita cortes que se debían servir en la primera $A$.

## 3. Tabla suficiente para $a$ fijo

Para cada $1\le b'\le 2a+2$, $0\le c'\le2a+2$ y $0\le k'\le\min(b'-1,c',2a)$ consideramos el problema siguiente. Ahora $b',c'$ son inventarios formales y $k'$ un dato de frontera. No se calculan cantidades de ternas de la base reducida.

En la fila $j=0,\ldots,a-1$ hay $b'$ letras $B$, $c'$ letras $C$ y $j$ letras $A$. Buscamos las cantidades **totales** de parejas de cada tipo $L,X,S,AB,AC,AA$. Incluimos solo totales obtenibles mediante emparejamientos abstractos en estas filas. Se puede pedir además $3\#AA+\#AB+\#AC\le\binom a2$. Se permite redistribuir los pagos entre filas, sin mantener la asignación particular que acreditó su factibilidad. La condición suficiente es que cada entrada admita

- una frontera admisible sobre $b'-1,c'$ con $k'$ parejas $X$,
- disposiciones de las $a$ filas que realicen los totales,
- ventanas desde la frontera a la primera fila de ancho $\beta$ y dentro de $A$ de ancho $\alpha$.

Basta pedir el criterio uniforme sobre toda la región de los pesos. Si un servidor nuevo menos un corte viejo tiene diferencias de multiplicidades $i,j,l$ en orden $A,B,C$, alcanza que $i,i+j,i+j+l$ pertenezcan a $\{0,1\}$, y en la frontera además $i=0$. Esto sale escribiendo la diferencia sobre $\alpha-\beta,\beta-\gamma,\gamma$. También sirve una tabla por regiones de los pesos. Hay finitos órdenes de bloques y por tanto finitas comparaciones lineales para cada entrada. Una entrada fallida en el test uniforme no refuta una tabla por regiones.

## 4. Balanceo de las filas superiores

Partimos del emparejamiento real en las $a$ filas, con un orden cualquiera dentro de $A$. Sean $p_j,q_j$ las cantidades de parejas $AB,AC$ en la fila $j$, y $r_j$ la de $BC$. Conservamos las cantidades $p_j,q_j$ y $AA$ de cada fila durante el balanceo. Las capacidades puras disponibles en ella son
$$
 \left\lfloor\frac{b-r_j-p_j}{2}\right\rfloor,\qquad
 \left\lfloor\frac{c-r_j-q_j}{2}\right\rfloor.
$$
Si $r_u-r_v\ge a+1$, trasladamos dos parejas $BC$ de la fila $u$ a la $v$. En efecto $p_v,q_v\le a-1$, $b,c\ge r_u$, así que en la segunda fila hay al menos dos letras de cada color antes de elegir las puras. Las capacidades puras totales se conservan individualmente porque cambian en $+1,-1$ salvo el caso $a=1$, donde no se necesitan traslados. Para $a\ge2$ disminuye estrictamente la suma de cuadrados de las $r_j$. Así quedan $x=\min r_j$ y $x\le r_j\le x+a$.

Se dispone de $x$ bloques $X$ comunes a todas las filas. También de $l$ lugares para $L$ y $s$ lugares para $S$ comunes, con
$$
 l=\min_j\left\lfloor\frac{b-r_j-p_j}{2}\right\rfloor,
 \qquad s=\min_j\left\lfloor\frac{c-r_j-q_j}{2}\right\rfloor.
$$
Cada lugar puro podrá usarse abierto o cerrado en cada fila. Escribimos
$$
 b=x+2l+i,\qquad c=x+2s+j_0.
$$
Entonces $0\le i,j_0\le2a$. Por ejemplo $i$ es el máximo de $r_j-x+p_j$ redondeado hacia arriba, si hace falta, para que tenga la paridad de $b-x$.

## 5. Cinco operaciones para restaurar bloques

En la tabla siguiente se muestran aumentos. La operación de prefijo va antes de todos los bloques y la de cola va después. Una $L$ o $S$ de la tabla de aumentos puede abrirse en cualquier fila de $A$. La cola inferior se escribe abierta.

| Posición | Aumento de $R$ | Aumento de todas las filas de $A$ | Aumento de $k$ |
|---|---|---|---:|
| Prefijo | $X$ | $X$ | 1 |
| Prefijo | $XX$ | $LS$ | 2 |
| Cola | $BB$ | $L$ | 0 |
| Cola | $CC$ | $S$ | 0 |
| Cola | $BBCC$ | $XX$ | 0 |

Los aumentos conservan la forma de la frontera. En cada prefijo las masas añadidas coinciden. El único corte interior de $XX$ en la segunda operación usa el final de $L$, con diferencia $\beta-\gamma$. En una cola el comienzo superior está adelantado $\beta$ respecto del inferior. Por ello el corte interior de $BB$ o de $CC$ usa el comienzo superior. Para $BBCC$, los cuatro cortes después de cada letra usan el comienzo, el final de la primera $X$, ese mismo final y el final de la segunda $X$. Las diferencias respectivas son $0,\gamma,0,\beta$.

Entre filas superiores un prefijo tiene desplazamiento cero y una cola tiene desplazamiento $\alpha$. En el prefijo un corte perdido por cierre de pareja pura usa el final de esa pareja. En la cola usa el comienzo. Son diferencias admisibles porque cada letra pesa a lo sumo $\alpha$. Todos los cortes de la parte no tocada conservan sus servidores.

## 6. Tamaño después de retirar bloques

Quitamos solo los $X,L,S$ comunes del §4 mediante las operaciones inversas del §5. Basta respetar los inventarios y la exigencia $0\le k'\le\min(b'-1,c')$ de la frontera restante. Los criterios de ventanas solo se aplican al restaurar los bloques.

**Si $k\ge x$**, quitamos $x$ prefijos de la primera especie. Quedan $b_1=2l+i$, $c_1=2s+j_0$, $k_1=k-x$. Quitamos
$$
 h=\min(\lfloor k_1/2\rfloor,l,s)
$$
prefijos de la segunda especie. Queda $k'=k_1-2h$. Si limita el primer término, $k'\le1$. Si limita $l$ o $s$, obtenemos respectivamente $k'\le i-1$ o $k'\le j_0$. Siempre $k'\le2a$. Quitamos después tantos lugares puros restantes de cada color como sea posible por la cola, dejando $b'\ge k'+1$ y $c'\ge k'$. Entonces
$$
 b'\le\max(i,k'+2)\le2a+2,\qquad c'\le\max(j_0,k'+1)\le2a+1.
$$

**Si $k<x$**, quitamos $k$ prefijos de la primera especie. El remanente de $X$ es positivo. Por la última operación de cola lo reducimos a uno o dos bloques, según paridad. Quitamos por la cola todos los puros comunes. Queda $k'=0$ y los inventarios $b',c'$ son $i,j_0$ más ese remanente de uno o dos. Se respetan las cotas.

En ambas ramas, cada $X$ retirado descuenta una pareja mixta en cada fila superior. Los lugares puros retirados admiten todos los números de pagos entre cero y su capacidad total. Para cada tipo puro descontamos el mínimo entre la demanda y la capacidad retirada. El saldo tiene emparejamientos abstractos en la tabla reducida. En efecto, cada capacidad de fila del §4 disminuye exactamente en los lugares puros retirados de su propio tipo. Quitar $X$ disminuye en uno el inventario y la cantidad mixta a la vez. Las parejas con $A$ mantienen sus capacidades. Las restricciones conservadas en §3 siguen válidas.

Si se resuelve la entrada resultante de la tabla, restauramos primero las colas y después los prefijos. La frontera completa admite por §2 la base real de dos colores con todas sus frecuencias. Las filas superiores realizan todos sus pagos por construcción. Se concluye por la identidad de fusión y las ventanas de [Paquetes](PAQUETES.md). $\square$

## 7. Alcance

El teorema de [Dos primeras](DOS_PRIMERAS.md) resuelve $a$ por encima de un umbral absoluto cuando hay tres clases. Por tanto basta resolver una familia finita de condiciones suficientes para los tres colores. No determina un umbral práctico. La tabla exige empalmes y permite perfiles abstractos que podrían ser más exigentes que las geometrías reales. Deben distinguirse las entradas innecesarias o alcanzarlas por una construcción general.

La [revisión independiente por IA](REVISION_TRES_PESOS_TABLA.md) comprobó los aumentos y las cotas. En su §7 resuelve todas las entradas con $\#AB+\#AC\le1$ bajo la cota de pares internos, incluso sin suponer una realización geométrica de esas entradas. En particular cubre el total de las tablas para $a\le2$. El caso geométrico de una sola terna que contiene exactamente dos puntos de la clase superior ya se trató en [Una terna](UNA_AAT.md).
