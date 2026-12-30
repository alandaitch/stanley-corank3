# Revisión independiente de Períodos con dobles

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a PCD1 de
[Períodos con dobles](PERIODOS_CON_DOBLES.md), con la interpretación
de interior relativo en el espacio indicado. El §3 de esta revisión
contiene una observación adicional, separada de la prueba revisada.

## 1. Lectura de la prueba

El funcional normalizado del §2 es nulo en los dos ciclos cuya
semisuma da el objetivo. La diferencia de los ciclos controla la
última coordenada aun para $b=2$. Para $b\ge3$, al borrar la marca
del origen hay que contar una vez el origen y dos veces cada
distancia de uno a $b-1$. La edad nueva sube dos unidades hasta
la distancia $b-2$ inclusive. Las dos últimas distancias positivas
terminan en $b$. Se recupera íntegramente la variación indicada,
incluido el solapamiento de las cuentas para $b=3$.
El ciclo de índice dos y el borrado fuerzan $w_0=w_2=0$ con los
sentidos de las dos desigualdades escritos en la nota. En la suma
por partes todos los sumandos son no negativos sobre la combinación
de crecimiento estricto. El valor del funcional es no positivo,
de modo que se anulan todas las sumas parciales correspondientes.

La aplicación $(x,y)\mapsto(x,-x-y)$ es unimodular. Por eso se
puede contar sin multiplicidad en el rectángulo de residuos del §3.
El salto crítico del segundo patrón es de la fila $b-3$ a $b-2$.
Las posiciones $0,3$ de la primera dejan disponibles las dos
sucesoras de la marca en $1$. Si la primera fila útil en la cota
de edad es $b-2$, necesariamente $u-b=b-2$. En este caso la
segunda marca final cubre exactamente el intervalo restante.

En el §4 la fila de origen de una celda de edad $j$ es única módulo
$h+b$, aun si hay varias marcas más próximas. Al restar las filas
posteriores conviene distinguir las filas intermedias ordinarias y
la fila excepcional. En el segundo patrón, desde $b-3$ la siguiente
proyección tiene extremos $2-j,1$, que son los pedidos. Desde las
filas ordinarias anteriores la distancia de al menos dos para la
proyección siguiente salva el hueco entre las posiciones cero y
tres. Desde la fila cero sucede lo mismo para $j\ge4$. Para el
segundo patrón de $b=5$ en edad tres el hueco lo llena la propia
marca en tiempo tres. Las cuentas concuerdan con (2) en los rangos
de uso. En particular, la igualdad del último paso del primer
patrón impar requiere el segundo patrón.

## 2. Control aparte

Preparé el [control independiente](revision_periodos_con_dobles/prueba.py)
y obtuve su [registro](revision_periodos_con_dobles/prueba.log) antes
de leer el programa y las salidas de la nota. La búsqueda en anchura
empieza en todas las marcas a la vez y recorre los arcos inversos de
un toro finito. El recuento por fila se hace al final, atribuyendo
cada celda de edad $j$ y tiempo $u$ a la fila $u-j$. Para el borrado
aislado basta un período de lado $2(2b-1)$, mayor que $2b$. Fuera de
la zona de influencia del origen los primeros caminos conservan su
destino. Se comprueban $126$ borrados y $186$ triángulos.

El control construye además certificados enteros de pertenencia
estricta para $2\le b\le128$. Usa la base $C_1,\ldots,C_b$ de $E_b$.
El doble de las coordenadas de $q$ en ella es
$$
 \beta(q)=(2q_0-q_2,\ q_2-q_3,\ldots,\ q_{b-1}-q_b,\ q_b).
$$
La fórmula se verifica sumando las colas de coordenadas.
Se incluye una combinación $P$ de los patrones auxiliares.
Para cierto entero $a>0$, todos los coeficientes de
$2aR_b-2P$ en la base son enteros positivos.
Esto también da interioridad en los ejemplos ensayados.

En la segunda lectura verifiqué que el programa de la nota
cierra el ciclo de la recurrencia en la fila de partida y que su
cálculo local del borrado tiene margen suficiente. Los dos programas
reproducen sus registros. Después agregué al control verificaciones
del §3, sin modificar el registro. Con Python 3.12 y aserciones activas
se reproduce mediante

~~~sh
cd revision_periodos_con_dobles
python3 -B prueba.py | diff - prueba.log
~~~

## 3. Observación adicional para explorar

Esta variante no hace falta para PCD1. Sugiere una cota explícita
para el radio de interioridad si se permite un patrón auxiliar
distinto. El argumento adicional no tuvo otra revisión independiente.

Para $b\ge3$ y $m=2b-1$, en el ciclo $C_{b-1}$ borre las marcas con
$x-y=0\pmod{2m}$ y $x$ par. Las diagonales vecinas quedan intactas
y la marca siguiente en la propia diagonal también. Una primera
marca alcanzable tiene desplazamiento axial, pues de otro modo
una marca anterior de su diagonal quedaba más cerca en el ciclo
original. En cada eje solo importan distancias $d\le b-1$, con
un único destino inicial por ser $m$ impar. Así las zonas afectadas
no se superponen y se conservan ambas alternativas
$d+2, m-d$ del borrado aislado. Las traslaciones $(2,2),(0,2m)$
dan un dominio de área $4m$ con un borrado. Su histograma es
$$
 D=4C_{b-1}-e_0-2e_1-e_2+4e_b.
$$
En $\beta(D)$ las posiciones hasta $b-2$ son $-1$ en los dos
primeros índices que estén en ese rango y cero en los demás.
Las últimas dos entradas no superan seis.

Para $b\ge5$ sean $F,G$ los dos histogramas del §3 de la nota,
con $G$ definido solo para $b$ impar. En ese caso $G_3=(7b+3)/2$.
Para $b=5$ ya se contó. Para $b\ge7$ la fila cero aporta $b+1$
porque la fila dos deja un hueco en la posición uno. La fila final
aporta ocho. Las filas pares de dos a $b-5$ aportan cinco cada una,
salvo la última de ellas que aporta cuatro. En efecto, la fila
siguiente a distancia uno deja ese mismo hueco, pero en el último
caso la marca de $b-2$ lo llena. Las dos filas $b-3,b-2$ aportan
cuatro y dos respectivamente. La suma es la anunciada.

Ponga $P=0$ para $b<5$, $P=F$ para $b\ge6$ par, $P=F+G$ para
$b=5$ y $P=(b-5)F/2+G$ para los restantes impares. En todos los
casos su área no supera $2b^3$. Por (2) de la nota y la cuenta
de $G_3$, las entradas desde tres hasta $b-2$ de $\beta(P)$ son
a lo sumo $-1$ cuando existen.

Con $A=15b^3$, ponga $S=P+(2b^3+1)D$ para $b\ge3$ y $S=0$ para
$b=2$. Las primeras $b-2$ entradas de $\beta(S)$ son a lo sumo
$-1$. En la primera se usa $2P_0=P_1$ para acotarla por el área
de $P$. Las dos últimas son a lo sumo $14b^3+6<A$. Como
$\beta(R_b)$ termina en dos unos precedidos solo por ceros,
$\beta(AR_b-S)$ tiene todas sus entradas enteras positivas.
Para $x\in E_b$ con $\|x-R_b\|_\infty\le1/(45b^3)$,
cada entrada de $\beta(Ax-AR_b)$ tiene valor absoluto a lo sumo
uno. Luego $Ax-S$ es combinación no negativa de los ciclos.
Esto sugiere usar la bola de ese radio en el cono ampliado.
Quedan pendientes los problemas de borde y de correcciones
enteras de la nota.
