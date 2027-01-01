# Revisión de la reducción a tablas pequeñas para tres pesos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** La reducción de [Tres pesos con clase superior fija](TRES_PESOS_TABLA.md) funciona como condición suficiente. Verifiqué el inventario, las fronteras, las cinco restauraciones y las dos ramas de la cota de tamaño. La condición exige más que la comprobación de perfiles reales. No concluí que todas las entradas tengan solución. En el §7 pruebo directamente una subfamilia de entradas abstractas, que incluye la tabla completa para $a\le2$. Hice la revisión en papel, sin leer código del autor ni ejecutar búsquedas numéricas.

## 1. Frontera en las dos clases inferiores

Se suponen clases no vacías, pesos enteros positivos $\alpha\ge\beta\ge\gamma$ y matroide simple de rango tres. Uso $b,c$ para los inventarios originales y $b',c'$ para los formales. Un bloque $X$ es una pareja $BC$. Las parejas puras de $B,C$ son $L,S$.

Para el inventario original, si $H$ cuenta las ternas $BBC$, se tiene $H\le\binom b2$ y $H\le c\lfloor b/2\rfloor$. Luego el mínimo $k$ con $bk-k(k+1)/2\ge H$ está entre cero y $\min(b-1,c)$. La comprobación de [Dos primeras](DOS_PRIMERAS.md) permite construir las filas de $B$ partiendo de cualquier frontera admisible en el sentido de la reducción.

En efecto, en orden de borrado, las cantidades de mixtas de [CT, §2](CINCO_TIPOS_TRES_COLORES.md) empiezan en $k$ y descienden de a lo sumo una unidad. Si no hay descenso, siempre hay una $B$ ajena a las mixtas. Se retira la que sobra en la partición en parejas o un miembro de una pareja si todas estaban emparejadas. Se conservan todos los pares consecutivos restantes. Si hay descenso se retira la $B$ de la última $X$. La primera vez que esto ocurre, la $C$ liberada toca a la sobrante anterior si existía, tanto delante como detrás de la última $X$. Las supresiones intermedias de $B$ no rompen esa adyacencia. Desde la segunda bajada ya no hay $B$ fuera de las mixtas al producirse el descenso. La eventual posición de una $B$ sobrante no impide ninguna de esas operaciones.

Los cálculos de capacidad de CT dependen de los tamaños y frecuencias **originales**. No se invoca la existencia de un $H'$ real que genere $k'$ para una tabla reducida. Al reconstruir la frontera verdadera se cierran las parejas puras necesarias. Esto solo disminuye el conjunto de cortes que requieren testigos en la primera fila de $A$. Los pasos internos de $B$ tienen la ventana por el orden de letras salvo la supresión y las fusiones consecutivas.

## 2. Alcance exacto del problema finito

Cada emparejamiento real sobre las letras anteriores a un centro de $A$ usa puntos distintos en cada pareja y dentro de cada fila. Al contar una terna en el último de sus puntos insertados se obtiene una factibilidad abstracta de los seis totales solicitados. Las ternas internas de $A$ ocupan tres pares internos cada una y las que tienen exactamente dos puntos de $A$ ocupan uno. Se puede imponer en la tabla
$$
 3\#AA+\#AB+\#AC\le\binom a2
$$
sin perder ningún dato real. Esta condición se conserva en la reducción.

El servidor de un corte puede comprobarse con tres coordenadas. Si la diferencia de cantidades de letras es $(i,j,l)$, la diferencia de masas es
$$
 i(\alpha-\beta)+(i+j)(\beta-\gamma)+(i+j+l)\gamma.
$$
La regla uniforme de la tabla la deja entre cero y $\alpha$. Con $i=0$ se obtiene la ventana $\beta$ del primer paso. Las igualdades de pesos están permitidas. Para un inventario fijo hay finitas palabras y finitos pares de cortes. Los signos de las formas lineales que expresan ambos extremos de cada ventana determinan finitas regiones, incluidas las caras de igualdad. Verificar todas las regiones también es suficiente. Que falle un certificado con los mismos servidores para todos los pesos no prueba que falle la versión por regiones.

## 3. Balanceo y reservas comunes

En la fila $j$ hay $j$ letras de $A$. De ahí $p_j+q_j+2\#AA_j\le j\le a-1$. Si $r_u-r_v\ge a+1$, la cantidad disponible en $v$ para $B$ antes de las parejas puras es
$$
 b-r_v-p_v\ge r_u-r_v-(a-1)\ge2.
$$
La misma cuenta vale para $C$. El traslado de dos mixtas aumenta en uno ambos cupos puros de $u$ y disminuye en uno ambos de $v$. Se pueden reasignar las puras por separado. La suma de cuadrados de las mixtas disminuye en $4(r_u-r_v)-8>0$ para $a\ge2$. Para $a=1$ no hay dos filas distintas. Al terminar, $x=\min r_j$ y $0\le r_j-x\le a$.

Pongo $D_B=\max_j(r_j-x+p_j)$. Se tiene $D_B\le2a-1$ y
$$
 l=\left\lfloor\frac{b-x-D_B}2\right\rfloor,\qquad
 i=b-x-2l\in\{D_B,D_B+1\}.
$$
Por tanto $0\le i\le2a$. La misma prueba da $0\le j_0\le2a$ para $C$. La descomposición en $x$ mixtas y $l,s$ lugares puros comunes es simultánea, pues después de retirarlos quedan en cada fila al menos $r_j-x+p_j$ letras de $B$ y $r_j-x+q_j$ de $C$. No presupone que los lugares puramente formales sean parejas activas en todas las filas.

## 4. Las cinco restauraciones

En la tabla se parte de una frontera y una primera fila con diferencia de masas $\beta$. Entre filas sucesivas de $A$ la diferencia es $\alpha$. Los bloques añadidos en cada restauración tienen la misma masa en todas las palabras involucradas. Por tanto los testigos viejos se conservan, con el mismo desplazamiento en las dos palabras si se añadió un prefijo.

| Frontera añadida | Fila de $A$ añadida | Comprobación del paso de entrada |
|---|---|---|
| Prefijo $X$ | $X$ | Coinciden ambos extremos. |
| Prefijo $XX$ | $LS$ | El corte en $\beta+\gamma$ alcanza $2\beta$, incluso con $L$ abierta. |
| Cola $BB$ | $L$ | El corte interior coincide con el inicio superior. |
| Cola $CC$ | $S$ | El corte interior alcanza el inicio superior con diferencia $\beta-\gamma$. |
| Cola $BBCC$ | $XX$ | Los cortes a partir de la primera letra tienen diferencias $0,\gamma,0,\beta$. |

En la última fila de la tabla de esta revisión, respecto del origen inferior, los tres testigos superiores son $\beta,2\beta+\gamma,3\beta+2\gamma$. El testigo intermedio sirve dos veces. Ignorar el desplazamiento de $\beta$ invalidaría la prueba.

Entre filas de $A$, un corte interior perdido al cerrar una pareja pura en un prefijo usa su final. En una cola, ya desplazada en $\alpha$, usa su comienzo. Son respectivamente diferencias de una letra y de $\alpha$ menos una letra. Todo otro corte coincide localmente. Se permiten por tanto aperturas independientes en todas las filas, incluso al restaurar varios tramos. Las nuevas mixtas de la frontera se anteponen y las letras sueltas de la cola se agregan por pares consecutivos. La posible $C$ sobrante mantiene su posición válida. Estos argumentos comprenden la frontera vacía $b'=1,c'=0$.

## 5. Límites de los inventarios reducidos

**Si $k\ge x$.** Restar $x$ mixtas comunes al comienzo conserva $k_1=k-x\le\min(b_1-1,c_1)$, con $b_1=2l+i$ y $c_1=2s+j_0$. Quitar $h=\min(\lfloor k_1/2\rfloor,l,s)$ veces el prefijo doble disminuye en $2h$ los tres datos y conserva las dos desigualdades y la no negatividad. Si el mínimo se alcanza en el primer argumento queda $k'\le1$. Si se alcanza en $l$, entonces $k'\le i-1$. Si se alcanza en $s$, entonces $k'\le j_0$. Cualquier empate admite cualquiera de las cotas correspondientes.

Al retirar los lugares puros restantes por pares se detiene cada color por agotamiento o por la condición de frontera. Para $B$, en el primer caso queda $i$ y en el segundo $k'+1$ o $k'+2$. Para $C$ los valores respectivos son $j_0$ o uno de $k',k'+1$. Así $1\le b'\le2a+2$, $0\le c'\le2a+1$ y $0\le k'\le\min(b'-1,c',2a)$.

**Si $k<x$.** Se retiran $k$ prefijos mixtos simples y quedan $x-k>0$ lugares mixtos comunes. Con la cola $BBCC$ se quitan de a dos hasta dejar $v=1$ o $2$ según paridad. Mantener dos en el caso par evita que pueda quedar $b'=0$. Al retirar los puros comunes se tiene $k'=0$, $b'=i+v$ y $c'=j_0+v$. Ambas cantidades están entre uno y $2a+2$.

## 6. Demanda residual y restauración global

Si se retiran $z$ lugares puros de un tipo en cada fila, la suma de capacidades de ese tipo disminuye exactamente en $az$. Para demanda $D$ se reservan $\min(D,az)$ activaciones fuera de la tabla. El resto, $\max(0,D-az)$, cabe en las capacidades reducidas. La resta de una mixta común disminuye en uno los dos inventarios y en uno las mixtas de cada fila, por lo que no cambia ninguno de los cupos puros. Las $AB,AC,AA$ se pueden mantener por fila para acreditar que la entrada reducida es factible.

Una solución de la entrada puede tener otro reparto de pagos entre filas. Esto no crea una incompatibilidad, ya que se restauran lugares nuevos disjuntos de todos los usados por la solución. Se activan las cantidades reservadas en cualquier subconjunto de esos lugares. Reponer primero las colas y luego los prefijos da la frontera requerida para la base original. La cuenta por correcciones y la inclusión de las escaleras se aplican como en Dos primeras. La reducción tolera también rectas largas íntegramente contenidas en $C$ si se usa su base dilatada y se mantiene la restricción de tres puntos en las demás rectas.

## 7. Subfamilia resuelta aun para datos abstractos

Bajo la cota adicional de pares internos del §2, toda entrada con $\#AB+\#AC\le1$ admite el criterio uniforme. En particular, para $a\le2$ todas las entradas tienen esa propiedad por la propia factibilidad de cada fila.

Uso en este apartado los inventarios reducidos. Para cualquier $k'$ formal admisible se pueden usar los órdenes de [SC](CINCO_TIPOS_SIN_COTA.md) o [PI](TRES_COLORES_PARES_INFERIORES.md) y la entrada de CT. Solo hace falta producir la frontera, sin calcular un $H'$ ni prolongarla a los pisos inferiores. La comprobación de [Una AAT](UNA_AAT.md) usa estas disposiciones para una sucesión creciente de cantidades mixtas con amplitud a lo sumo dos. Las ventanas de SC y PI se verifican con las coordenadas del §2 de esta revisión, como se detalla en la [revisión de Una AAT](REVISION_UNA_AAT.md). Si $c'=0$, se tiene $k'=0$ y no hay mixtas. Se usa directamente la cola monocroma de $B$, con una $B$ menos en la frontera.

**Ninguna pareja con una sola $A$.** Se equilibran las cantidades de $BC$ transfiriendo dos entre extremos que difieren en tres o más, conservando la suma de los dos cupos puros por separado. Se ordenan de menor a mayor, se usan las palabras inferiores citadas y se agrega en cada fila una cola de $j$ letras $A$. La capacidad interna suma $k(k-1)$ para $a=2k$ y $k^2$ para $a=2k+1$. Alcanza para $3\#AA\le\binom a2$, incluyendo $a=1,2$. Las aperturas puras son independientes.

**Una sola pareja $AT$.** Llamo $T$ al color inferior de esa pareja y $U$ al otro. En una realización abstracta de los totales sea $s_j$ la cantidad de mixtas $TU$ en cada fila y $m_T$ el tamaño del color $T$. La fila que contiene $AT$ tiene $m_T-s_j\ge1$. Si allí esa cantidad es par, hay holgura de al menos un cupo respecto de $\sum_j\lfloor(m_T-s_j)/2\rfloor$. Si es impar, existe por lo menos una fila con esa paridad. Al equilibrar los $s_j$ por transferencias de dos se conservan las paridades, las sumas de capacidades y el promedio, que es estrictamente menor que $m_T$.

Con holgura se escoge para el final una fila de mínimo global. Sin holgura se escoge la menor de las de $m_T-s_j$ impar. Si queda otra fila con valor mixto mayor o igual al de la reservada, se aplica la prueba de Una AAT. En efecto, desde aquí solo necesita la capacidad para una letra $T$ en la última fila, el descenso final de cero, una o dos mixtas, y la cota de ternas internas. No necesita una segunda fila real con una letra $T$ excluida.

**Caso adicional de la tabla abstracta.** Si no hay tal otra fila, la reservada es la máxima estricta y la única con $m_T-s_j$ impar. Todas las demás tienen el valor inferior en exactamente una unidad, por la amplitud dos y la paridad. Se repite en esas $a-1$ filas una misma disposición inferior con ese valor menor. Se usa la frontera de [Dos arriba](DOS_ARRIBA.md), que permite colocar la suelta de $U$ en contacto con el otro color si la cantidad pura de $U$ es impar. Repetir la misma disposición con cualquier apertura es válido porque un corte perdido al cerrar una pareja pura avanza una letra.

En la penúltima fila el número $n$ de letras puras de $T$ es par y al menos dos. La cantidad pura de $U$ es al menos uno. El contacto de $T$ se hace con una pareja $TT$, que puede permanecer cerrada en esa fila. Una mitad forma la mixta adicional con la letra que toca de $U$ y la otra forma $AT$ al insertar una $A$ entre las dos mitades. El cupo de $T$ baja de $n/2$ a $(n-2)/2$, exactamente lo requerido. El de $U$ no baja si se usa una suelta impar y baja en uno si se usa la mitad de una pareja. El orden de letras conservado da la ventana con aperturas libres. La cola de $A$ se desplaza en $\alpha$ y conserva $a-2$ letras, como en Una AAT. La capacidad para $AA$ alcanza por $3\#AA+1\le\binom a2$.

Todos los servidores de esta construcción son uniformes. En particular las sumas parciales del último paso de Una AAT son expresiones entre cero y $\alpha$ para el cono ordenado completo, usando que $T,U$ tienen colores fijados. Una diferencia entera lineal entre esos límites en todo el cono tiene sus tres coeficientes en la base de incrementos en $\{0,1\}$, por evaluación sobre los tres rayos del cono cerrado. Para la frontera inferior se usa la misma observación en dos colores.

## 8. Qué queda abierto

La cota de [Dos primeras](DOS_PRIMERAS.md) para la clase superior permite restringir la búsqueda a finitos valores de $a$ si se busca un criterio suficiente para todas las geometrías de tres colores. No se ha dado una cifra práctica de ese umbral. Una respuesta negativa para un perfil abstracto tampoco implicaría una respuesta negativa para la geometría original. Esta revisión no decide todas las entradas con dos o más parejas de tipos $AB,AC$ en conjunto.
