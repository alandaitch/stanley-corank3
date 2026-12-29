# Revisión de Tableros de dos triples o de uno con nueve unitarios o más

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Reducciones y construcciones

Revisé [Tableros de dos triples o de uno con nueve unitarios o más](TABLEROS_DE_DOS_TRIPLES.md), en adelante TD. Repito el tramo finito y sus verificaciones geométricas. Para la reducción y los tamaños grandes uso [Uno o dos triples](UNO_O_DOS_TRIPLES.md), en adelante UT.

La ausencia de rectas con exterior de peso constante implica las dos condiciones de rango del §1. Un doble con un triple y dos triples entre sí dan cortes al menos uno y dos, respectivamente. Los seis exteriores dan masa exterior al menos siete y $u\ge9$ con $d+t\ge3$ da $W\ge12$. Por UT se tienen las identidades (1) de TD, con $y=-g$.

Para $R=0$ cada doble ve a los demás puntos únicamente en direcciones de triples. Con dos dobles, si su recta contiene los dos triples no queda ninguna dirección libre. Si solo contiene uno, la recta de cada doble con un punto exterior debe pasar por el otro triple. Los dos rayos hacia ese triple son distintos y se cortan en él. Así solo puede haber un doble. Las dos rectas de este hacia los triples dividen los unitarios en tamaños $a,b$ y el mínimo de exteriores obliga a $a,b\ge5$. Cualquier recta diferente de las dos puede cortar cada una en a lo sumo un punto, de donde se recuperan los tres cortes y $D=J=a+b+2$. La capacidad indicada alcanza por $(a-1)(b+3)-3(a+b+2)=b(a-4)-9\ge1$ cuando $a\ge6$. El caso $a=b=5$ da capacidad 16 y requiere 12. Para $R>0$ el reparto por un doble da el mínimo $R_0$ del §1.

En el §3 la construcción de cuadrados con cero zonas usa $F+y\ge\sigma$, y el criterio de [Nueve unitarios](NUEVE_UNITARIOS.md) usa $F\ge W+T-2$ y $D\le q+3P$. Las dos construcciones requieren $y\le0$. Para la otra construcción de UT, con $p$ zonas y $b'=q+3p-D$, se necesitan $15p+b'$ cuadrados y están disponibles porque $D\ge18p$. Tanto $b'\ge0$ como $8p-y\ge0$ se siguen de la elección de $p$.

En las franjas del borde, las columnas de cuadrados que toca un tramo de longitud $v$ desde la derecha son $\lfloor T/2\rfloor-\lfloor(T-v)/2\rfloor$. Para dos franjas basta contar el tramo de longitud $\lceil v/2\rceil$, pues los extremos derechos coinciden. Para las interiores el área reservada en cuadrados se obtiene redondeando ambas dimensiones hacia arriba tras dividir por dos. Sus edades dos quedan protegidas por las sucesoras interiores aun si se intercambian ambas coordenadas de la pieza. Aportan $S-1$ edades dos y $S$ edades uno, por lo que los $R-1$ cuadrados completan $D$ y $J$.

## 2. Interpolación

En el lema del §2 los miembros retenidos impiden marcar su unión con las sucesoras inmediatas. Por el orden, una ausencia posterior a la posición $D$ nunca es sucesora de una de las primeras $D$. La misma seguridad vale para un centro que agrupe dos o más ausencias posteriores. Si es una ausencia pertenece al grupo. Si no lo es, las únicas dos ausencias posibles son sus dos vecinas precedentes y ambas deben estar en el grupo. Por tanto en ambos casos es lícito marcar el centro. El hecho de que una nueva marca pueda cubrir alguna ausencia adicional después de la posición $D$ no impide añadir todas las marcas propuestas. Son distintas por disjunción de los grupos y por la condición sobre el centro. Se mantienen las primeras $D$ ausencias y el resto del tablero queda cubierto en un paso. Esto prueba los extremos y los valores intermedios de (2), de donde sale (3).

La revisión implementa la cobertura procesando edades. Una celda inicialmente propuesta como marca tiene edad cero. Para cualquier otra se toma uno más el mínimo de las edades ya decididas a la derecha y arriba. Si se supera dos se añade la marca en la propia celda. Para cada ausencia resultante se obtiene el tamaño acumulado de la unión prohibida. Para cada grupo de tamaño $b$ cuyo primer miembro tiene índice $j$ contando desde uno, se suman $b-1$ en el intervalo $1\le D<j$. Así el control comprueba directamente la pertenencia de $H-3D+y$ al intervalo (2). Se probaron las familias de marcas y órdenes de TD.

## 3. Incidencias y filtro de parejas

La no colinealidad de los puntos de peso impar da diagonal estrictamente positiva al restar la matriz de unos en la prueba de (4). Al separar las incidencias según la paridad de $k$ se restan una vez las rectas de masa tres, quedando los cortes impares. Verifiqué las cuatro cotas iniciales sobre $F$ con UT. El término truncado corresponde al piso para $a\ge1$ y al techo para $a=0$, permitido en este último caso por integridad. La penalización en (5) se deduce de $c(2j+3h)$ con $h=0,1,2$. Para un triple y $j\ge1$ la diferencia mínima respecto de $5j$ es $(2j-1)(2j+3)-5j=(j-1)(4j+3)$. Para dos triples la diferencia mínima respecto de $10j+12$ es $4j^2+6j$. El otro límite sobre $V$ del §5 también es válido porque $2j\le d+j\le d+\lfloor(c+1)/2\rfloor$ con dos triples.

Implementé los mínimos del §4 en la variable $y+l$ enumerando primero los puntos exteriores de una recta máxima. Se cuentan $H,q,\sigma$ por las alturas de columnas del tablero AS y se verifica el valor de $\sigma$ por la fórmula de TD. Para el §5 se recorren las líneas de corte positivo sin utilizar el filtro de $V$ que lleva $dA$. Se usa la condición $V+2A\le\sum c$ sobre los cortes restantes. Al terminar estos cortes se prueban directamente los pares $(D,y)$ aún abiertos. Para evitar un recorrido triple escribí
$$
 r_0=Y_0-y-Z,\qquad s_0=D-m_c+l+1-Y-G .
$$
Las cuentas del §5 exigen entonces
$$
 r=r_0+2p,\quad s=s_0-p,\quad b=Z-2p,\quad a=X-3r_0-6s_0-p .
$$
Basta y es necesario para esos saldos que
$$
 \max(0,\lceil-r_0/2\rceil)\le
 \min(\lfloor Z/2\rfloor,s_0,X-3r_0-6s_0).
$$
Para el menor $p$ posible el programa comprueba también $3F=P+4a+3r+b$. Este filtro solo decide si existe la distribución de saldos indicada. Puede admitir distribuciones ajenas a una matroide.

## 4. Segunda lectura y registros

Escribí el [control independiente](revision_tableros_de_dos_triples/prueba.cpp) antes de leer el código del artículo. Luego contrasté los dos programas y repetí la lectura de TD. En la última versión se explicitan el truncado hacia cero del §4 y el uso de grupos recortados en el §2. Esta última posibilidad aparece efectivamente en el recorrido.

Para verificar cada certificado se leen maximales distintos del grado final y se desciende por grados tomando todas las divisiones por una variable en cada paso. Para construir el vector que exige el recorrido se acumulan los tamaños de las diagonales del tablero y se usan los dos coeficientes de (1). La tabla y el conjunto de vectores exigidos se comparan en ambas direcciones.

| Etapa | Cantidad |
|---|---:|
| Listas de cortes | 2 124 860 |
| Ternas tras aplicar los criterios del §3 y el filtro del §4 | 11 239 287 |
| Ternas tras la primera interpolación | 787 942 |
| Ternas tras el filtro del §5 | 6 883 |
| Ternas tras la segunda interpolación | 93 |
| Vectores distintos de la tabla | 93 |
| Coeficientes de la tabla | 1 666 |

El [registro independiente](revision_tableros_de_dos_triples/prueba.log) da las cantidades acumuladas por $W$. Se reproduce desde su carpeta, con las aserciones activas, mediante

~~~sh
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba ../maximales_de_dos_triples.txt | diff - prueba.log
~~~

También compilé y ejecuté el control de TD. Su salida coincidió con su registro, y coincidieron entre los dos recorridos las cantidades de listas, las de ternas que superan el primer filtro y los vectores finales exigidos. Las dos lecturas no dejaron objeciones pendientes al tramo finito.
