# Revisión independiente de los dos bordes

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [DOS_BORDES](DOS_BORDES.md) y a su [control de particiones](control_dos_bordes.py). La prueba es asistida por computadora. Se limita a las geometrías en que las rectas que evitan ambos centros tienen a lo sumo tres puntos.

## 1. Cadenas y proyecciones

Cuando se elige la primera fila de $P$ como recta final de la pila, la clase de $pq$ aparece en la familia de $p$ y se excluye de la de $q$. Así la clase común aparece una sola vez, incluso si es mayor que la segunda de $P$. Si se elige la propia recta común, se la excluye de ambas familias. Las clases vacías y unitarias no alteran las demandas. Las mismas cuentas valen después de intercambiar las listas si $d\le B$. En particular la nueva recta final puede ser menor que la mayor recta del núcleo.

Para cada extremo el primer pago es $z_2$, con apoyo en dos filas que alcanzan respectivamente $z_1,z_2$. En nivel $i$ se paga $z_{i+1}$. Si $z_2=0$ no hay parte forzada en ese extremo. La longitud local en $s\le z_2$ es uno más la cantidad de índices $i\ge2$ con $z_i\ge s$. Coincide con la cantidad de índices $i\ge1$ que cumplen esa condición. Es exactamente el valor de la torre en el tramo alto, ya que la cantidad de entradas de valor al menos $i$ es $z_i$.

Una parte forzada de longitud $l\ge2$ satisface $s\le z_l\le n-f-l$. Para $f=0$ hay otro grupo positivo además de uno mayor que $l$. Entonces $\sum\min(t,l)>l$ y la segunda desigualdad es estricta. Esto excluye una parte única aun en la orientación intercambiada. Los ladrillos de pago simple tienen tamaño dos y $K\ge3$.

Ponemos la cadena de $F$ al principio y la de $G$ al final, con la arena y las demás partes en el medio. Si un extremo no tiene cadena, no hay restricción de ese lado. Una pérdida en el extremo izquierdo deja la unidad nueva a la derecha del ladrillo, o la borra si es la última afectada. En el extremo derecho, si hay pérdida es la última afectada y se borra la unidad final. Las dos reglas conservan simultáneamente los extremos mientras cada cadena vive. El paso sin pérdida solo borra una unidad. Por eso, con rectángulos de lados $l,n-s-l$, la primera parte controla la cara $y,z$ y la última la cara $x,z$.

En cada pared una columna con valor uno seguida por cero tiene igual altura que la siguiente. Las esquinas deficientes solo pueden tener valor al menos dos, dentro del tramo de igualdad. En el caso $f=0$ la torre termina en cero y tiene altura final cero. Las columnas vacías contribuyen cero. El numerador de su serie es $1-\sum_t u^{n-t}+(\#\text{grupos}-1)u^n$. Con $d>0$ la pared de final $d$ alcanza la arista, pues su última columna mide $d$. La dilatación conserva estas inclusiones y cubre los maximales deficientes.

## 2. Filas y umbral

En la asignación creciente infinita, los pedidos destinados a $k$ o más pertenecen al mismo bloque consecutivo que $k$, pues todos pedían como máximo $k$. Si el bloque empieza en $x$, los pedidos en él pedían al menos $x$ y se restan sus $k-x$ lugares inferiores a $k$. El argumento de separación de §4 limita el exceso a dos copias de $k$. Truncar no aumenta el coste y deja filas válidas.

La suma alternada de las longitudes libres decrecientes es el número de niveles de altura con una cantidad impar de filas que llegan a ellos. Es a lo sumo $k$. Si queda una fila inferior a $k$, la contribución de las longitudes menores es estrictamente positiva y menor que $k$, pues son distintas. Se ahorra una unidad, cualquiera sea la paridad del número de copias máximas. El área libre es $e+2r-c$ por disjunción de pares. Así $e\ge c+T$ permite pagar exactamente las $r$ ternas.

Comprobé las desigualdades de §5. Para $d\ge a$ y $d\ge3$, $t=1$ da $k=h+j+2$, por lo que sí hay una fila inferior. Desde $t=2$ alcanza $d(t-1)\ge2t-1$. Para $X\ge8$, (2) obliga a $U,Y\ge X-3$. Si $d>B$, entonces $d\ge X-1$ y contradice (2) la cota $2X^2/(3X-1)\le X-2$. Si $d\le B$ se pueden combinar los fallos. En la segunda orientación $k$ aumenta en $X-Y$, mientras la cota inferior de $e$ de la primera sigue vigente. De ahí el sumando $2(X-Y)$. Al sumar y aplicar $U+V\le k-Y+1$ se obtiene $X(Y-2)+Y<2k$. El extremo opuesto de §5 es incompatible para $X\ge8$ y $Y\ge X-3$. El descarte por $n\ge4A+8$ usa $d\le A$, ya vigente en esa rama.

## 3. Comprobación finita

Leí y ejecuté el programa por la cola de cómputo. Terminó con código cero. Reproduje los seis pares de recuentos publicados.

| $A$ | Grupos | Pares de listas |
|---:|---:|---:|
| 3 | 19 | 517 |
| 4 | 46 | 3252 |
| 5 | 87 | 21532 |
| 6 | 121 | 54196 |
| 7 | 166 | 135858 |
| 8 | 223 | 311253 |

La recursión de colas enumera en orden no creciente y solo excluye el total inferior al número de partes que faltan. Los máximos se agregan aparte. El entero denominado `pares2` duplica la cantidad de pares restantes, de modo que redondear su sexta parte hacia arriba corresponde a dividir los pares por tres. Las filas están en orden ascendente. Tras pagar los pedidos, invertirlas y tomar índices $1,3,5,\ldots$ calcula exactamente la suma de las menores de cada pareja. La segunda orientación solo se prueba si $d\le B$. No se supuso realizabilidad de las particiones.
