# Tres bandas estrechas y separadas no bastan para ordenar la inserción

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Qué falla

Usamos el lenguaje de [Último punto libre, §2](ULTIMO_PUNTO_LIBRE.md). Al insertar un punto $p$, su fila tiene por letras los puntos anteriores. Se agrupan en parejas cuando forman una terna con $p$. Las demás letras quedan sueltas. Se ordenan los bloques libremente. Cada corte, es decir, cada masa de prefijo de bloques, debe tener un testigo en la fila siguiente entre su valor y ese valor más el peso de $p$. Se incluyen ambos extremos. Invertir simultáneamente las filas conserva la condición porque la masa total crece en el ancho de la ventana. Podemos usarla también para sufijos.

El fallo de FC, con un punto final prescrito, se conocía para el plano afín de nueve puntos. Véanse la [revisión de noviembre, §2](../../revision/continuacion/t3-29/INFORME.md) y la [corrección de diciembre, §8](ULTIMO_PUNTO_LIBRE.md). El peso de ese punto se puede subir sin alterar la respuesta. Aquí damos pesos para los que, además, los otros ocho pertenecen a dos bandas tan estrechas y separadas como se quiera. La imposibilidad se prueba a mano y afecta solo a las tres filas finales.

**Proposición.** Sean $M\ge100$ entero y $T=M^2$. En el sistema de ternas
$$
012,036,048,057,138,147,156,237,246,258,345,678
$$
damos, del punto 0 al 8, los pesos
$$
 (T+7M,T+7M,T+5M,M+1,M^3,M,T+3M,T,T+M).
$$
Ninguna pila termina en el punto 4. En particular falla insertar por orden creciente de bandas aun con libertad total dentro de ellas.

Las bandas son $[M,M+1]$, $[T,T+7M]$ y $\{M^3\}$. La mayor razón interna tiende a uno y las razones mínimas de separación tienden a infinito. La afirmación es sobre el orden de inserción. El sistema sí admite pila por [STS9](STS9_PRIMER_PUNTO.md).

## 2. La penúltima fila

Supongamos que las tres últimas filas son $q,p,4$. Escribimos $a_i$ para el peso de $i$ y separamos
$$
 U=\{0,1,2\},\qquad V=\{6,7,8\},\qquad J=\{3,5\}.
$$
Al comparar masas distinguimos primero el coeficiente de $T$. Todas las sumas residuales de las ocho letras, sin el 4, están por debajo de $T$. La fila final tiene un bloque de masa $D=2M+1$ y tres bloques de masas $2T+yM$ con $y=7,8,8$.

**Caso $p\in V$.** Hay un bloque con los otros dos puntos de $V$. Junto con $a_p$ suma $3T+4M$. Cada uno de los otros tres bloques contiene un punto de $U$ y pesa a lo sumo $T+8M+1$. Por inversión colocamos el bloque doble de $V$ entre los dos primeros. El corte tras los dos primeros tiene coeficiente 3 en $T$ y aun sumando $a_p$ llega a lo sumo a $4T+12M+1$. Para servirlo hacen falta dos bloques grandes de la fila final, que suman al menos $4T+15M$. Imposible.

**Caso $p\in J$.** La fila de $p$ tiene una suelta de masa $u$ y tres bloques grandes de masas $2T+xM$. La tabla se obtiene leyendo las ternas.

| $p$ | $u$ | $v=a_p$ | valores de $x$ |
|---|---|---|---|
| 3 | $M$ | $M+1$ | 5, 8, 10 |
| 5 | $M+1$ | $M$ | 6, 7, 10 |

Vale $u+v=D$. Por inversión la suelta está entre los dos primeros bloques. Denotemos por $x$ el valor del grande de esos dos y por $y$ el del primer grande de la fila final.

- Si la suelta va primera, la fila final empieza por $D$. El segundo corte viejo necesita $0\le (y-x)M+v\le v$. Esto fuerza $x=8$ para $p=3$ y $x=y=7$ para $p=5$.
- Si la suelta va segunda, los dos primeros cortes viejos necesitan cortes con un solo bloque grande. Los únicos posibles son $2T+yM$ y $2T+yM+D$. Si se usan los dos, la distancia $D=u+v$ obliga a usar primero el menor y a tener $x=y$. Si basta uno, se requiere $u\le v$, luego $p=3$. El corte común debe superar $2T+xM$ en $M$ o $M+1$. Con $x\in\{5,8,10\}$ e $y\in\{7,8\}$ solo sirve $x=8,y=7$ usando también $D$.

En ambos casos la fila final ya usó $D$ junto al primer grande. Su último bloque es grande. Para $p=3$ el último valor viejo es 5 o 10, ninguno alcanza un valor 7 u 8 con ventana $M+1$. Para $p=5$ queda 6 o 10 frente a 8, sin testigo con ventana $M$. Esto aplica la condición a sufijos.

**Caso $p\in U$.** Queda un bloque de masa $R$ con los otros dos puntos de $U$. Los otros tres tienen masas $T+d$ con $d$ en la lista $E_p$.

| $p$ | $R$ | $E_p$ |
|---|---|---|
| 0 | $2T+12M$ | $4M+1,M,M$ |
| 1 | $2T+12M$ | $2M+1,4M,0$ |
| 2 | $2T+14M$ | $M+1,2M,3M$ |

El bloque $R$ no puede estar en un extremo. Supera cualquier corte con un solo grande de la fila final, incluso añadiendo $D$, y $R+a_p$ no llega a dos grandes. Por inversión la fila de $p$ empieza con $A,R$, donde $A=T+d$ para algún $d\in E_p$. Su último bloque también tiene coeficiente 1 en $T$.

## 3. La antepenúltima fila

Nos queda el caso $p\in U$ de la tabla. Ahora examinamos la ventana $a_q$ desde la fila de $q$ a la de $p$.

**Si $q\in J$.** La ventana no supera $M+1$. La fila de $q$ contiene dos bloques de masas $2T+xM$, una suelta de masa $T+tM$ y la otra letra de $J$. La suelta de $J$ no puede empezar la fila pues no alcanza $A$ con la ventana. Ningún bloque grande puede empezarla, pues supera $A$ y no alcanza $A+R$. Por tanto empieza con $T+tM$ y se requiere $d\ge tM$.

Los dos bloques finales de la fila de $p$ suman $2T+6M+1-d$. Esta cantidad es menor que los dos bloques grandes de la fila de $q$, como se ve en la tabla. Para la cota de la última columna tomamos el menor $d\in E_p$ con $d\ge tM$.

| $p$ | $q$ | $t$ | valores de $x$ | cota de $6M+1-d$ |
|---|---|---|---|---|
| 0 | 3 | 3 | 8, 5 | $2M$ |
| 0 | 5 | 0 | 10, 6 | $5M+1$ |
| 1 | 3 | 1 | 10, 5 | $4M$ |
| 1 | 5 | 3 | 7, 6 | $2M+1$ |
| 2 | 3 | 0 | 10, 8 | $5M$ |
| 2 | 5 | 1 | 7, 10 | $5M$ |

Al mirar desde el otro extremo, la suelta de $J$ tampoco alcanza el último bloque de la fila de $p$. Cada grande supera la suma de los dos últimos y no alcanza el tercer corte desde ese extremo, que tiene coeficiente 4 en $T$. Imposible.

**Si $q\in V$.** Los otros dos puntos de $V$ forman un bloque. Los otros bloques contienen cada uno un punto de $U$ con posible compañero de $J$, o bien una única suelta de $J$. Cualquier bloque con punto de $U$ ya supera $A\le T+4M+1$ y no alcanza $A+R$ con la ventana. El de los dos puntos de $V$ tampoco alcanza $A+R$, pues con $a_q$ suma $3T+4M$. Por tanto el primer bloque tendría que ser la suelta de $J$. Incluso sumándola a cualquiera de los demás sigue siendo imposible alcanzar $A+R\ge3T+12M$ con la ventana. El segundo corte tampoco sirve.

**Si $q\in U$.** Los tres bloques de masas $T+e$, $e\in E_q$, siguen intactos. El cuarto bloque es la suelta del tercer punto de $U$, de masa $R-a_q$. Este es el mayor. El primer bloque de masa $z$ necesita $z\le A$, pues no puede alcanzar $A+R$ con la ventana. La igualdad se excluye porque las tres listas $E_i$ son disjuntas entre sí y la suelta supera $A$. Si el segundo bloque pesa $z'$, se tiene $z+z'>A$ pero $z+z'+a_q\le z+R<A+R$. Falta un testigo.

Esto agota las posibilidades de $q,p$. Queda probada la proposición. $\square$

**Pesos distintos.** También se pueden duplicar todos los pesos y después sumar uno al del punto 0. Una comparación que fallaba sigue fallando. En efecto, alguno de sus dos límites se violaba por al menos una unidad, luego por al menos dos tras duplicar. En cada desigualdad el peso del punto rotulado 0 tiene coeficiente entre $-1$ y 1 porque el centro aún no aparece en su propia fila. Así ninguna elección de órdenes de bloques antes imposible puede pasar a ser posible.

## 4. Cuántos puntos hay que mover

La [Proposición N de Dos núcleos](DOS_NUCLEOS.md) usa copias a escalas separadas para excluir el orden creciente con un punto final libre. Consideramos ahora suprimir puntos del orden en cualquier posición, permitiendo permutaciones arbitrarias dentro de cada banda.

**Lema de proyección.** Supongamos que todos los pesos de un conjunto $A$ son múltiplos de $N$ y los del resto suman menos que $N$. En una pila, cualquier tramo consecutivo de centros del resto induce una pila en la restricción a esos centros si todos los puntos previos al tramo pertenecen a $A$.

*Prueba.* En las filas del tramo borramos las letras de $A$ y los bloques vacíos. Los bloques resultantes son los de la restricción, pues una pareja se conserva exactamente si se conservan sus dos letras. Cada corte proyectado proviene de algún corte original. Si un corte $hN+u$ tiene testigo $h'N+u'$ y el centro corriente pesa $w$, se tiene $0\le u\le u+w<N$ y $0\le u'<N$. Por tanto $h'=h$ y $u\le u'\le u+w$. $\square$

**Corolario.** Para todo $n\ge1$ existen sistemas con $9n$ puntos y $3n$ bandas tan estrechas y separadas como se quiera, con todos los pesos distintos y con pila, tales que de todo orden con pila hay que suprimir al menos $\lceil n/2\rceil$ puntos para obtener orden creciente de bandas. La supresión se refiere al orden, sin pedir ninguna condición de pila al orden restante.

*Prueba.* Tomamos $n$ copias disjuntas del ejemplo de pesos distintos. Multiplicamos los pesos de la copia $i$ por un entero $N_i$, con $N_1=1$ y $N_{i+1}$ múltiplo de $N_i$ mayor que la suma de todos los pesos ya usados. Podemos aumentar estos factores cuanto haga falta para separar bandas. Existe pila concatenando las individuales por el [Lema U](DOS_NUCLEOS.md).

Consideremos cualquier pila y una copia $i$. Borramos las copias de índice menor por el [Lema H′](PEGADOS_Y_DOMINANCIA.md), con módulo $N_i$. Las copias de índice mayor pesan múltiplos de $N_{i+1}$ y la copia $i$ suma menos que $N_{i+1}$. Para $i=n$ elegimos también ese módulo, aunque no hay copias posteriores. Si las nueve letras de $i$ quedan consecutivas, por el lema de proyección su orden inducido admite pila. Entonces el punto 4 de esa copia no es su último.

Supongamos que al suprimir $k$ puntos del orden original quedan las bandas ordenadas. A lo sumo $k$ copias pierden algún punto. En cada una de las demás, el punto 4 era el último de su copia. Por el párrafo anterior, algún punto de una copia de índice mayor tuvo que aparecer entre el primero y el último de esos nueve puntos. Ese punto intermedio debió suprimirse. Los intervalos de las copias intactas son disjuntos, pues sus extremos se conservaron en orden de bandas. Por tanto hay a lo sumo $k$ copias intactas. Se obtiene $n\le2k$. $\square$

La cota necesaria vale también si se agregan ternas transversales que respeten la unicidad de pares y las restricciones a las copias. El argumento de existencia por concatenación se refiere a la unión disjunta.

La obstrucción deja abierta una estrategia que permita decidir intercalaciones entre bandas según las ternas de cada subconjunto. Muestra que ni una separación arbitrariamente grande ni una cantidad acotada de traslados globales pueden reemplazar esa decisión.

[Revisión independiente](REVISION_TRES_BANDAS.md).

[La cota es exacta en la unión disjunta](COTA_BANDAS.md). Allí se da también la pila explícita de una copia, sin acudir al resultado asistido STS9.
