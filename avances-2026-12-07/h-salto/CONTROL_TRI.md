# Triángulo en diseños de bloques uniformes. Segunda cuenta y control

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

## Dictamen de lectura de STEINER

[STEINER](STEINER.md) pasa la revisión en las dos ramas. El caso colineal se revisó por lectura y el independiente además por las enumeraciones de abajo. Para $q=1$ las clases del simplificado son individuales en cada contracción. Fijar su orden y quitar la que desaparece en el paso siguiente conserva las ventanas ponderadas.

**Una recta completa.** Para $q\ge2$ el complemento tiene $W=(t-1)q\ge q^2>q+1$ puntos y rango tres. Toda recta original diferente de L deja q o $q+1$ puntos. Como se conservan al menos dos, da una recta del complemento y las rectas resultantes son distintas. Tras separar una máxima de tamaño K hay al menos $W-1$ secundarias. Para $1\le i\le q-2$ todas ellas aportan al menos uno a la demanda $R_i$. Por eso $\min(k,R_i)=k$ con $k=W-K$. El Lema 16 de RY da última parte de tamaño al menos $q-1$ en cada piso. Si $q=2$ el rango de índices es vacío y basta la positividad.

Tomando la coordenada de piso como primera coordenada de la pared, el rectángulo con primer lado $q\lceil s/q\rceil$ del [Teorema W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) contiene la sección de índice $s-1$. En efecto, ese lado cae entre s y $s+q-1$ y no supera $W-q$ porque $s\le W-K\le W-q$. La segunda dimensión disponible es entonces al menos $W-s-(q-1)$. Dilatar por w conserva esta inclusión. Tras el primer pegado, la cara nueva es la escalera íntegra que se acaba de agregar. Para los siguientes, todos los puntos ya insertados en L forman una sola clase paralela que se ordena al final. Cada corte anterior sigue disponible y la dimensión que depende de la masa total no disminuye. Se puede reiterar W1 en el mismo eje para toda la recta.

**Tres vértices independientes.** La regla general programada en la función de fusiones de [control_tri.py](control_tri.py) coincide exactamente con la tabla de STEINER, incluidos los tres bordes $q=2,3,4$. Si $m=t-2-a$ es el número de pares en el piso, antes de él hay $D-\binom{m+1}2$ pares del mismo residuo. Restar esa cantidad de $d_j$ y recortar entre cero y m reproduce la selección por bloque y de izquierda a derecha. Esto garantiza que el conjunto de cortes suprimidos sólo crezca dentro del bloque. Al pasar de un bloque al siguiente se exigen sólo extremos fijos que ya eran propios. La inserción del corte $q-2$ en el segundo piso tiene testigo en el primero, incluso con $q=3$ cuando la primera entrada de la fórmula se anula en el segundo piso. Las dos puntas laterales y los cortes de la primera composición dan las tres inclusiones del cubo. Los extremos simétricos de B alcanzan las tres aristas tras dilatar por w.

La cuenta que sigue reproduce el balance de STEINER agrupando por pares interiores, con una regla de fusiones adicional que tiene las mismas sumas complementarias que la tabla original. Se verificaron las dos reglas por separado.

## Otra regla de fusiones

Comprobé que la construcción de [TRI](TRI.md) se extiende a cualquier diseño $S(2,q+1,n)$ de rango tres con $q\ge2$. Esta nota da una elección alternativa de las fusiones y un control por enumeración de ideales. Sean $t=(n-1)/q$ las rectas por punto y $b=nt/(q+1)$ el número de rectas. Se tiene $t\ge q+1$ porque las rectas por un punto exterior a una recta dada separan sus $q+1$ puntos. Ponemos
$$A=t^2-b=\frac{t(t-1)}{q+1},\qquad D=\binom{t-1}2.$$
El fondo tiene $W=qt-2$ puntos. Cada escalera lateral tiene t clases, con tamaño $q-1$ en ambos extremos y tamaño q en sus $t-2$ clases interiores. Los cortes son $iq-1$ para $1\le i\le t-1$. El argumento de las ocho regiones de TRI se conserva porque cada lado del triángulo tiene $q-1$ puntos ordinarios.

En la pila de TRI, tomamos $k=W-(q+1)$ y, en el piso $s=b'q+j$, $0\le j<q$, usamos $m=t-2-b'$ en lugar de $n_t$. Para cada j positivo hay D pares interiores $(q-j,j)$ sumados sobre los bloques. Se ordenan por bloque creciente y dentro de cada bloque de izquierda a derecha. Se fusionan los primeros $d_j$. Basta una sucesión no decreciente con valores en $[0,D]$, pues un corte suprimido no debe volver en el mismo bloque. Los argumentos de ventanas y caras son entonces los de TRI.

Para $q\ge3$, dividimos además la entrada 2 del segundo piso como en TRI. Una regla de fusiones que incluye los bordes $q=3,4$ es
$$d_j=
\begin{cases}
\lfloor Aj/q\rfloor&2j\le q,\\
\lceil Aj/q\rceil&2j>q
\end{cases}
-[j=2],\qquad 1\le j<q.$$
Se tiene $q\le A\le D$. La primera desigualdad sale de $t\ge q+1$ y la segunda de $(q-1)t\ge2(q+1)$. Antes de la corrección los términos suben al menos uno, así que la sucesión corregida no decrece. Si q es par, $q+1$ es impar y A es par por $A(q+1)=t(t-1)$. De ahí
$$d_j+d_{q-j}=A-[j=2]-[j=q-2],\qquad
\sum_jd_j=(q-1)A/2-1.$$

La comprobación por cantidades de partes se resume en la tabla. La columna central suma los D pares en todos los bloques, las puntas y el tramo final sin pares. La última columna usa las $b-3t+3$ rectas de tamaño $q+1$, las $3(t-2)$ de tamaño q y las tres de tamaño $q-1$, descontando la recta final de tamaño $q+1$ en el balance de la pila.

| Tamaño $\mu$ | Sin ajustes | Requeridas |
|---|---|---|
| $2\le\mu\le q-2$ | $2D+3(t-2)+3-[\mu=q-2]=t^2-1-[\mu=q-2]$ | $b-1$ |
| $q-1$ | $2D+3(t-2)=t^2-4$ | $b-4$ |
| $q$ | $D-(t-2)$ | $b-3t+2$ |

Para $\mu<q$ se debe quitar $A-[\mu=q-2]$. La división de la entrada 2 y las fusiones quitan exactamente esa cantidad. Para q se debe agregar $b-2t-D=(q-1)A/2-1$, que es la suma de las fusiones.

Si $q=2$, se usa sólo $j=1$, se omite la división y se toma $d_1=A/2-1$. Es un entero no negativo y no supera D para $t\ge3$. El último piso tiene $b'=t-3,j=1,m=1$. Quedan al menos dos partes aun si se fusiona el último par. El único conteo requerido es para las partes de tamaño dos. Los pisos con $j=0$ dan $D-(t-2)$ de ellas y falta exactamente $A/2-1$. Los tres lados del triángulo se reducen a puntos y no cuentan como rectas del fondo. Esto cubre también los sistemas de Steiner de triples.

## Control por computadora

El [programa](control_tri.py) no importa los constructores de otras pruebas. Revisa tres reglas.

- La regla general por tramos, con $d_1=d_2=0$, términos centrales de tamaños $\lfloor A/2\rfloor$ y $\lceil A/2\rceil$, y los dos finales $A-1,A$ cuando $q\ge5$. Para $q=2,3,4$ usa respectivamente $(A/2-1)$, $(0,A-1)$ y $(0,A/2-1,A)$.
- La regla repartida de este documento.
- La regla de TRI para $t=q+1$, con $d_j=j-[j=2]$ cuando $q\ge3$ y sin fusiones para $q=2$.

Se recorrieron todos los parámetros $2\le q\le30$, $q+1\le t\le80$ para los que $A$ es entero. Son parámetros formales. El control no afirma que exista un diseño para cada uno. Pasaron 487 casos de la primera regla, 487 de la segunda y 29 de la tercera, con **496.443 pisos** en total. Se verificaron masas, ventanas, las tres caras y conteos de partes.

Para $qt\le36$ se enumeraron literalmente los ideales del fondo y los de las ocho regiones con las combinaciones siguientes.

| w | Pesos marcados |
|---|---|
| 1 | 1, 1, 1 |
| 1 | 2, 5, 3 |
| 2 | 1, 4, 7 |
| 3 | 4, 2, 1 |

Pasaron **44 ideales del fondo** con 77.874 monomios y **176 ideales completos** con 4.169.430 monomios, contando cada ejecución de una regla por separado. Para cada ideal se revisaron todos los divisores inmediatos, el grado de todos los maximales y la serie grado a grado.

En el control del ideal completo se calculó la serie esperada independientemente del pegado. Para cada tamaño de subconjunto se restaron los subconjuntos contenidos en una recta según sus masas ponderadas, se corrigieron las clases paralelas contadas t veces y el vacío, y se pasó a los independientes del dual por complementación. De este modo el contraste no presupone la identidad de las ocho regiones.

Para reproducirlo se ejecuta localmente el programa en un proceso de la cola compartida con 1 GB, sin escritura de bytecode. El código fija un tope de 105 segundos. Las comprobaciones son deterministas y no requieren archivos de entrada.
