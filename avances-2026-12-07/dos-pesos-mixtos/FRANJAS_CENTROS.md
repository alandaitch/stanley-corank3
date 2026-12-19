# Dos franjas de pesos con todas las ternas mixtas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

El matroide simple de rango tres tiene pesos enteros positivos y se particiona en $Q,T$ no vacíos. Ninguna recta contiene tres puntos de $Q$ ni tres de $T$. Las rectas mixtas de al menos tres puntos son ternas. Sea $n=|Q|$. Los pesos de $Q$ están entre $w$ y $a=w+\delta$, con $w$ el mínimo y $a$ el máximo. Sea $\Delta$ la máxima diferencia de sumas de dos subconjuntos de $Q$ de igual cardinal.

Los puntos de $T$ se llaman centros. Prescribimos el último, de peso libre. Sean $B$ el mínimo peso de los otros centros y $D$ la máxima diferencia de sumas entre dos subconjuntos de esos otros centros de igual cardinal a lo sumo $n$. Ponemos $E=D+\Delta$.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura si
$$
 E+\delta\le w,\qquad B\ge 4a+E.                                  \tag{1}
$$
Para un solo centro no hacen falta condiciones.

Por ejemplo sirven los intervalos
$$
 [w,w+w/(3n)], \qquad [6w,6w+w/(3n)]
$$
para la base y los centros salvo el último respectivamente. En efecto, $\Delta\le w/3$, $D\le w/3$ y $\delta\le w/3$. El número de centros, el de pesos distintos y los dos tipos de ternas mixtas no tienen otras restricciones.

La referencia es [Dos órdenes de centros](DOS_ORDENES_CENTROS.md), que para una sola masa en $Q$ permite también rectas internas y pide un umbral menor. Usaremos su alternancia final. Para las primeras filas se trabaja desde ambos extremos. Con pesos distintos en $Q$ una mixta inicial ya puede tener un corte prohibido en la primera letra vieja. Al llegar a $n$ letras de centros se usará un orden por promedios.

## 2. Comparaciones

Insertamos $Q$ y luego los centros por peso no decreciente salvo el último. La fila con índice $m$ es la del centro que tiene $m$ centros anteriores. Su palabra contiene esos $m$ centros y los $n$ puntos de $Q$, llamados ordinarios. Las ternas cerradas por el centro de la fila indican las parejas indivisibles. Escribimos $X$ para una pareja de un centro y un ordinario, $Y$ para una de dos ordinarios, $U$ para un centro solo y $q$ para un ordinario solo. Los símbolos repetidos indican cantidades, con las parejas reales de la fila. Hay $h$ mixtas $X$ y $p$ parejas $Y$, donde $h\le m$ y $h+2p\le n$. Las letras $U$ y los bloques $q,Y$ pueden ordenarse libremente.

En el paso a la fila siguiente se agrega la letra $g$, el centro de la fila anterior, de peso $W\ge B$. Es máxima entre las letras nuevas y viejas. Por el [lema de zonas](G2_CON_PESOS.md) solo resta evitar cortes antiguos en
$$
 (s,s+|X|-W)\subseteq (s,s+a)
$$
para cada $X$ nueva de masa $|X|$ e inicio $s$. El resto de los bloques pesa a lo sumo $W$. Podemos leer ambas palabras desde cualquiera de los dos extremos por complementos.

Para un corte contamos $k$ centros y $c$ ordinarios. Con el mismo $k\le n$ las masas de centros difieren a lo sumo en $D$. Con un centro más se gana al menos $B-D$ si el menor de los recuentos es a lo sumo $n$, como se ve quitando un centro al conjunto mayor. Con $j\ge0$ ordinarios más se gana entre $jw-\Delta$ y $ja+\Delta$.

En el inicio de una mixta nueva con recuentos $(k,c)$, $k\le n$, usaremos cualquiera de las dos pruebas siguientes.

- **I.** Los cortes viejos de $k$ centros tienen al menos $c+2$ ordinarios y los de $k-1$ tienen a lo sumo $c+4$. Los primeros miden por lo menos $s+2w-E\ge s+a$ y los segundos a lo sumo $s+4a-B+E\le s$.
- **II.** Los cortes viejos de $k$ centros tienen a lo sumo $c-1$ ordinarios y los de $k+1$ tienen al menos $c-3$. Los primeros miden a lo sumo $s-w+E\le s$ y los segundos por lo menos $s+B-3a-E\ge s+a$.

Los demás cortes quedan del lado correspondiente por monotonía, pues no hay bloques con dos centros. Aplicaremos estas pruebas con ambos recuentos viejos presentes. Para una mixta inicial basta que el primer bloque viejo tenga masa al menos $|X|-W$. En particular sirve un bloque $Y,U,X$. Si $g$ está en una mixta con el ordinario $v$, la fila vieja tiene $v$ como letra suelta por unicidad de la recta determinada por $g,v$.

## 3. Entrada sobre la base

Se puede prescribir cualquier orden de los bloques de la fila $m=0$. Tomamos como último punto insertado de $Q$ uno de peso máximo $a$. Para su propia fila abrimos todas las parejas de la palabra prescrita y retiramos ese punto. La base es uniforme, de modo que hasta allí bastan individuales en órdenes compatibles por restricción sucesiva.

Para la ventana de tamaño $a$ hacia la fila $m=0$, pensemos en la lista prescrita abierta, con el punto máximo todavía presente. Si un corte de la fila anterior se lee antes del lugar de esa letra, lo atendemos en el corte de bloques inmediatamente superior o igual. Basta adelantar a lo sumo una letra. Si se lee después, su valor en la lista completa sube en $a$ y tomamos el corte de bloques inmediatamente inferior o igual. Basta retroceder a lo sumo una letra. Funciona incluso si se retiró una letra de una pareja y en el límite se puede usar cualquiera de las lecturas que represente el corte. Esto da la entrada y resuelve el caso de un único centro.

Si $n=1$ sirve directamente [Dos órdenes de centros](DOS_ORDENES_CENTROS.md). En adelante $n\ge2$. Las construcciones se interrumpen en la última fila existente. Las elecciones que preparan un paso posterior solo se piden si ese paso existe.

## 4. Hasta $m=n-2$ desde los dos extremos

En cada fila se construye un tramo alto desde un extremo y uno bajo desde el otro. Asignamos cero centros a ambos en $m=0$. En cada paso intercambiamos alto y bajo, conservamos la cantidad de centros del extremo que pasa a alto y aumentamos en uno la del que pasa a bajo. Elegimos el extremo inicial para que en $m=n-2$ el alto se lea desde la izquierda. Son cantidades prefijadas aunque la pila se detenga antes.

Escribamos $r,\ell$ para las cantidades actuales de centros del alto y del bajo, con $r+\ell=m$. Los tramos se describen leyendo desde su extremo hacia el centro de la palabra. Se distribuyen las $X$ y los $U$ entre ellos respetando esos cupos. Si $\ell>0$ y hay un $U$, se da al menos uno al bajo.

**Alto.** Empezamos por un $Y$ si existe y por $qq$ en otro caso. Es posible porque $n-h\ge2$. Escribimos sus $X$ y después consumimos sus $U$ en grupos $YUU$ o $qU$. Si el último $Y$ solo necesita un $U$, se hace $YU$. Se pueden usar los bloques ordinarios en cualquier orden hasta cubrir los $U$ de este tramo. Tras el comienzo de dos ordinarios,
$$
 2\le c-k\le4.                                                     \tag{2}
$$
En particular todos los cortes de la palabra con $1\le k\le r$ tienen $c-k\ge2$ en esta lectura y con $0\le k<r$ tienen $c-k\le4$. Con $k=r$ cualquier avance fuera del tramo que conserve el recuento solo agrega ordinarios.

**Bajo.** Sin $U$ se escriben solo sus $X$. Si tiene algún $U$, escribimos un $U$, todas sus $X$ y los demás $U$ en grupos $UYU$ o $Uq$, con un último $U$ solo si se necesita. Durante el tramo
$$
 -2\le c-k\le0.                                                     \tag{3}
$$
En toda la palabra leída por este lado vale la cota superior para $0\le k<\ell$ y la inferior para $0\le k\le\ell$.

**Disponibilidad.** Si los tramos tienen $u_r,u_\ell$ individuales, hay al menos $u_r+u_\ell$ ordinarios después de separar los dos del comienzo alto y las mixtas. El alto gasta a lo sumo $u_r+1$ de esos ordinarios. Si $u_\ell>0$, quedan al menos $u_\ell-1$. Para consumir los $u_\ell-1$ centros después del $U$ inicial bajo, se usan grupos completos mientras quepan, dejando a lo sumo un $U$ individual final si solo quedan parejas. Todos los bloques ordinarios sobrantes se escriben en el medio, sin partir ninguno.

**Paso de bajo a alto.** Una mixta empieza en $(k,k+2)$ con $0\le k<r$. El tramo anterior de ese extremo era bajo con $r$ centros. Por (3) sus cortes con $k$ centros tienen $c_{\rm viejo}\le k$ y los de $k+1$ al menos $k-1$. Sirve II.

**Paso de alto a bajo.** Cada mixta no inicial comienza en $(k,k)$ o $(k,k-1)$ con $1\le k\le\ell-1$. El alto anterior tenía $\ell-1$ centros. Por (2) sus cortes de $k$ centros tienen al menos $k+2$ ordinarios y los de $k-1$ a lo sumo $k+3$. Sirve I.

Solo se comienza por $X$ en el bajo si todos los centros de la fila están en mixtas. Ponemos primera en ese lado la de $g$, con ordinario $v$. El alto viejo comienza por $Y$ o por $qq$. En el segundo caso elegimos de antemano $v$ como la primera de esas dos sueltas. Así el primer corte viejo positivo tiene masa al menos $|X|-W$. La elección no modifica ninguna de las cuentas anteriores.

**Salida por la izquierda.** En $m=n-2$ la diferencia global $n-m$ vale dos. Por tanto al leer desde la izquierda un corte del tramo bajo, (3) se transforma en (2). En el medio la diferencia crece entre las de las dos fronteras. En toda la fila desde la izquierda tenemos así
$$
 c-k\ge2\quad(1\le k\le n-2),\qquad
 c-k\le4\quad(0\le k\le n-2).                                      \tag{4}
$$
El comienzo es $Y$ o $qq$, también si $n=2$.

## 5. La fila $m=n-1$

Pondremos
$$
 c-k\ge-3\quad\text{siempre},\qquad c-k\le0\quad(k<m).
$$
Si en la fila siguiente $m=n$ todas las letras de centros están en mixtas, llamaremos a ese paso *saturado*. En ese caso reservamos como último bloque de la fila actual el $q_*$ que se unirá a su centro en esa mixta siguiente. Es suelto por §2.

Si no hay $U$, la palabra es $X^{n-1}q$. En un paso saturado $q=q_*$. Ordenamos esas $X$ por masa creciente. Para la primera, su masa no supera la de la mixta de $g$ que entra en esta fila $m=n-1$. Si el alto anterior empieza por dos sueltas elegimos primera la del ordinario de esa mixta de $g$. Esa suelta alcanza para la zona inicial, como también alcanzaría un $Y$.

Si hay $U$, escribimos $U X^h$. Quedan $j=m-h-1$ letras $U$.

- Sin paso saturado, las escribimos con los bloques ordinarios en grupos $UYU,Uq$, dejando a lo sumo un $U$ sin acompañante al final de los grupos. Después van los ordinarios restantes. En esta variante $c-k\ge-2$ siempre.
- Con paso saturado, las escribimos en grupos $UUY,Uq$, de nuevo con un posible último $U$ sin acompañante. Ponemos luego los ordinarios restantes, terminando por $q_*$. Así $-3\le c-k\le-1$ tras el $U$ inicial y hasta terminar los grupos. Con $k=m$ solo se puede alcanzar $c=k$ inmediatamente antes de $q_*$.

En efecto, descontado el posible $q_*$ quedan al menos $j+1$ ordinarios para esos grupos. Basta consumir parejas mientras haya dos $U$ y usar sueltas de una en una cuando hagan falta o se agoten las parejas. Las cotas se leen dentro de cada grupo y en el tramo final. Para cada mixta no inicial, su comienzo es $(k,k)$ o $(k,k-1)$ con $1\le k\le n-2$. La prueba I se aplica por (4), igual que en la llegada a un tramo bajo.

## 6. La fila $m=n$

**Sin saturación.** Tenemos $h<n$. Se inicia con $Y$ si hay alguna pareja ordinaria y con $q$ si no. Llamamos $t=2$ o $1$ a la cantidad de ordinarios de ese bloque. Siguen $X^h$, después los grupos $YUU,qU$ de todos los ordinarios restantes y por último $U^t$. Al comienzo $(k,k+t)$ de cada mixta se tiene $k\le n-2$. En la fila anterior con $k$ centros se contaron a lo sumo $k$ ordinarios y con $k+1$ al menos $k-1$. Sirve II. En la nueva palabra
$$
 c-k\le4,\qquad c-k\ge1\ \text{si }1\le k<n.                            \tag{5}
$$

**Con saturación.** La fila es $X^n$ en orden de masa decreciente. Sea $M$ la masa de la palabra vieja sin el $q_*$ final. También es la masa de las $n-1$ mixtas nuevas distintas de la que agrega al centro anterior.

El inicio $s$ después de $k$ mixtas nuevas mide al menos $kM/(n-1)$ para $0\le k\le n-1$, pues son las $k$ mayores. Consideremos los cortes viejos propios de $k$ centros. Si tienen menos de $k$ ordinarios, su masa no supera $s$ por $E\le w$. Si tienen $k$ ordinarios y había $U$, solo son posibles el inicial y el de antes de $q_*$. Sus valores son $0,M$. Si no había $U$, la masa de los primeros $k$ bloques viejos es a lo sumo $kM/(n-1)$ por el orden creciente. En todos los casos quedan a lo sumo en $s$.

El corte viejo final es la masa nueva menos $W$ y está en el extremo derecho de la última zona o después de las demás. Por otra parte, para $k<n-1$ todo corte viejo con $k+1$ centros tiene al menos $k-2$ ordinarios, luego mide al menos $s+B-2a-E\ge s+a$. Esto descarta todas las zonas.

## 7. La fila $m=n+1$

Empezamos con un $U$, siempre disponible. Reunimos todo el resto en grupos completos $X,UUY,Uq$, cada uno con el mismo número de centros y de ordinarios. Se tiene
$$
 -3\le c-k\le-1\qquad(1\le k\le n).                                \tag{6}
$$

Si $m=n$ no estaba saturada, ponemos todas las $X$ inmediatamente tras el $U$ inicial. En el comienzo $(k,k-1)$ de cada una con $k<n$, la vieja tiene por (5) al menos $k+1$ ordinarios con $k$ centros y a lo sumo $k+3$ con $k-1$. Sirve I. La eventual mixta con $k=n$ es la última letra de la palabra y el último bloque anterior era un $U$, que alcanza por reflexión.

Si $m=n$ estaba saturada, escribimos los grupos por promedio creciente de masa por centro, con las $X$ mezcladas entre ellos según ese orden. Sea $P$ la masa de la fila vieja y $b$ el peso del $U$ inicial. En el comienzo $s$ de una mixta nueva hay $k$ centros y $k-1$ ordinarios, $1\le k\le n$. Hasta el final de esa mixta, sin el $U$ inicial, hemos completado grupos con exactamente $k$ centros. Por promedios
$$
 s+|X|-W\le b+\frac{k}{n}(P+W-b)-W
          \le \frac{k}{n}P,
$$
pues $b\le W$. El corte viejo con $k$ centros mide al menos $kP/n$ por el orden decreciente. El de $k-1$ centros tiene $k-1$ ordinarios y queda a lo sumo en $s$ por $B\ge E$. Así se atienden todas las zonas.

## 8. Desde $m=n+2$

Usamos las formas H y L de [Dos órdenes de centros, §4](DOS_ORDENES_CENTROS.md), ahora empezando H en $n+2$. La forma H vale en $m=n+2,n+4,\ldots$ y es
$$
 X^h (YUU)^p(qU)^{n-h-2p}U^{m-n}.
$$
La forma L en las filas alternas es
$$
 UU X^h (UYU)^p(Uq)^{n-h-2p}U^{m-n-2}
$$
si $h<n$, y $UU X^{n-1} U^{m-n-2}X$ si $h=n$. Para H vale $0\le c-k\le2$ con $k\le n$. Para L se cumple (6). Ambas afirmaciones se verifican dentro de cada grupo, incluido el prefijo especial en saturación.

En la llegada a H la inicial, si es mixta, tiene delante en la vieja un primer bloque $U$ suficiente. Las demás empiezan en $(k,k)$ con $1\le k<n$. Por (6) hay a lo sumo $k-1$ ordinarios viejos con $k$ centros y al menos $k-2$ con $k+1$, lo que da II. En la llegada a L las mixtas tras $UU$ salvo la separada al final empiezan en $(k,k-2)$ con $2\le k\le n$. En H hay al menos $k$ ordinarios con $k$ centros y a lo sumo $k+1$ con $k-1$, lo que da I. La separada al final tiene como bloque anterior por la derecha un $U$, suficiente por reflexión.

Quedan cubiertas todas las transiciones. Cada fila emplea los bloques de la contracción real. El [Teorema 1 de la raíz](../../RESULTADO.md) da la serie y la pureza. $\square$

[Revisión independiente](REVISION_FRANJAS_CENTROS.md). Véase la [mejora de la cota](FRANJAS_TRES.md).
