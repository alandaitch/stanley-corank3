# Tres parejas por piso y apertura en los dos extremos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con rectas de hasta tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge2$ marcas. Todos los pesos son enteros positivos. Dividimos por $w$ y numeramos las marcas en orden de pesos
$$
 M=a_1\ge\ldots\ge a_r=B,\qquad D=M-B.
$$
Como en [BLOQUES_MOVILES](BLOQUES_MOVILES.md), abreviado BM, sea $F_i$ el conjunto de parejas de marcas posteriores que forman una terna con la marca $i$. Es un emparejamiento. Escribimos $k_i=|F_i|$.

**Teorema.** Supongamos
$$
 B\ge D+5,\qquad n\ge\max(22,r(D+2r+2)),\qquad k_i\le3\quad(1\le i\le r).
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. No se exige separación ni residuo común. La prueba es a mano.

En [BLOQUES_INTERCALADOS](BLOQUES_INTERCALADOS.md), abreviado BI, se obtuvo el caso de dos parejas con otro presupuesto. Para pasar de tres parejas a una conviene abrir una pareja en cada extremo de la lista. Fijamos las posiciones de la tercera pareja de antemano mirando hasta cuándo se mantienen tres parejas. Eso permite llegar al extremo derecho en el momento en que se lo necesita.

## 2. Una partición de las posiciones

Tomamos los pisos de BM, §3, con $T=r+2$ pivotes ordinarios de preparación. En el piso de la marca $i$ quedan $m=r-i$ marcas. Escribimos una lista de esas marcas con posiciones de $1$ a $m$. Cada pareja de $F_i$ ocupará dos posiciones consecutivas y se usará como una parte fusionada. Las demás marcas se usan como partes individuales, con su posible unidad ordinaria adherida según las ternas con $i$. En cada piso las demás partes son unidades y parejas ordinarias.

Partimos una sola vez las posiciones $1,\ldots,r-1$ en bloques de uno o dos lugares consecutivos. En cada piso usamos el prefijo de longitud $m$, truncando el último bloque si hace falta. En particular ninguna pareja fusionada puede usar un bloque truncado.

- Reservamos como bloques las posiciones $1,2$ y $3,4$ en cuanto existan completas.
- Para cada intervalo maximal de índices consecutivos con $k_i=3$, sea $m_*$ el número de marcas restantes en el último de sus pisos. Reservamos también el bloque $m_*-1,m_*$.
- Las demás posiciones forman bloques de una marca.

En efecto $m_*\ge6$. Entre los últimos índices de dos intervalos distintos hay una diferencia de al menos dos, pues entre los intervalos hay un piso con menos de tres parejas. Los valores de $m_*$ difieren entonces en al menos dos. Los bloques prescritos son disjuntos, incluso si cambia la paridad de $m_*$.

## 3. La condición de ventana

Para dos pisos consecutivos de marca llamamos $P$ al anterior y $R$ al nuevo. Se borra la marca de peso $b=a_{i+1}$. Para cada bloque $j$ presente en ambos pisos sean $p_j,q_j$ las sumas de pesos de marcas que preceden al bloque en $P,R$, sin contar unidades ordinarias. Para cada pareja fusionada de masa $h_j$ en $P$ pedimos
$$
 H_j\ \ge\ h_j-b+\{p_j-q_j\},\tag{1}
$$
donde $H_j$ es la masa de la primera parte del mismo bloque en $R$, con su posible unidad ordinaria. Las llaves denotan la parte fraccionaria. Ese bloque aún existe porque solo se pierde una posición al final de la lista.

Confirmamos en §5 la adaptación de BM a la partición de §2. Para conseguir (1) usamos las reglas de BI, §2.

1. Si en ambas filas el bloque lleva una pareja fusionada, $H_j\ge2B$ y $h_j-b\le b\le M$. La condición es automática.
2. Si la pareja de $P$ abre la lista y un miembro suyo es la primera individual de $R$, los prefijos son nulos. Esa marca pesa al menos $h_j-b$.
3. Si la pareja de $P$ cierra la lista y un miembro suyo es la última individual de $R$, sea $x$ el peso de esa marca. El bloque de $R$ queda truncado a esa posición. Tenemos $p_j-q_j=x-(h_j-b)\ge0$, de modo que vale (1).
4. Si $R$ carece de parejas fusionadas, repetimos la lista de $P$ omitiendo la marca que se borra. Ante una pareja de $P$ de pesos $u,v$, si la marca borrada no la precedía, los prefijos coinciden y el bloque nuevo empieza con un miembro de esa pareja. Si la marca borrada la precedía, el nuevo bloque empieza con $v$ y $p_j-q_j=b-u\ge0$. En ambos casos se cumple (1). Esto solo usa las posiciones de la lista y no la paridad de los bloques.

## 4. Orden de las marcas

Cuando hay dos parejas se ponen en los bloques $1,2$ y $3,4$ de posiciones. Cuando hay una se usa uno de esos dos bloques completos, según el paso de entrada. Cuando hay tres se usan ambos y el bloque $m_*-1,m_*$ del intervalo correspondiente. Este último está disponible durante todo el intervalo y cierra la lista en el piso en que se baja de tres parejas. La identidad de cada pareja en estos bloques se puede elegir mirando el paso de salida. Veremos que las reglas de entrada no fijan esa identidad.

**Pasos sin descenso.** Desde cero se usa cualquier orden admisible. Si la fila nueva tiene dos o tres parejas y no hay descenso de cantidad, todas las parejas anteriores se enfrentan a parejas fusionadas. Esto incluye el paso de tres a tres, pues no cambia $m_*$. Para pasar de una a una conservamos el bloque si se puede. Si deja de caber, la pareja anterior estaba en $3,4$ y había exactamente cuatro marcas en $P$. La pareja nueva va al principio. La individual nueva pertenece a la pareja anterior. En efecto, si se borró un miembro de esa pareja, su compañero no puede formar otra terna con él. Si se borró una marca distinta, los dos miembros tampoco pueden volver a estar juntos. Se aplica la apertura al final de §3.

**Pasos a cero.** Se usa la cuarta regla de §3, sin condición sobre las parejas anteriores.

**De dos a una.** Como en BI, §3, se tienen al menos cinco marcas en $P$. Si solo hubiera cuatro, al borrar una de ellas, ni su compañero podría formar otra terna con ella ni las otras dos podrían repetir pareja. Al menos una de las cuatro marcas emparejadas en $P$ queda individual en $R$, porque se pierde una sola y la pareja nueva usa dos. Ponemos su pareja anterior al principio de $P$ y a esa individual al principio de $R$. La pareja nueva cabe en $3,4$.

**De tres a dos.** Entre las seis marcas de las parejas anteriores queda al menos una individual en $R$. Ponemos su pareja anterior al final de $P$ y a esa individual al final de $R$. Sirve la tercera regla de §3. Las dos parejas nuevas ocupan los dos primeros bloques de siempre.

**De tres a una.** De las seis marcas emparejadas en $P$ quedan al menos tres individuales en $R$. Dos de ellas pertenecen a parejas anteriores distintas. Ponemos una de estas parejas al principio de $P$ y la otra al final. Sus respectivas individuales elegidas van al principio y al final de $R$. Se aplican simultáneamente las reglas segunda y tercera de §3. La pareja nueva ocupa el bloque $3,4$. Esto funciona incluso con $m_*=6$, pues entonces $R$ tiene cinco marcas y la última posición es la quinta.

Completamos cada lista con las demás individuales en cualquier orden salvo en la llegada a cero. Para el primer piso se elige directamente una distribución con las posiciones prescritas. En cada paso únicamente se impone la ubicación de bloques fusionados y, cuando hace falta, de algunas individuales de la fila de llegada. El orden de las parejas de esa fila sigue libre para el paso siguiente. Así se consigue (1) en toda la sucesión.

## 5. Espacio y ventanas para bloques de longitudes distintas

Sea $e_j$ la cantidad de posiciones del bloque $j$ en la partición inicial, antes de cualquier truncamiento. En el primer piso de marca hacemos empezar el primer bloque en $2r$. Dado el inicio de un bloque $j$, elegimos el siguiente en el primer sitio congruente módulo uno con la suma de pesos de marcas anteriores al bloque siguiente y a distancia al menos
$$
 e_j(M+2)+2r
$$
hacia la derecha del inicio de $j$. Entre $P$ y $R$ cada inicio que se conserva retrocede
$$
 \{p_j-q_j\}+\mathbf1_{\text{el bloque }j\text{ de }P\text{ no es una pareja fusionada}}.
$$
Los residuos se conservan en el sentido requerido. Cada retroceso es inferior a dos. Los inicios siguen siendo no negativos y las distancias entre ellos son al menos $e_j(M+2)$.

En los bloques con dos individuales elegimos el segundo inicio dejando el menor hueco entero no negativo que haga que la distancia al primero sea al menos $M+1$. Así la distancia está en $[M+1,M+2)$. Una sola individual mide a lo sumo $M+1$, un bloque doble mide menos de $2M+3$. Por tanto todos los huecos son no negativos, y son enteros por los residuos de los inicios.

### Presupuesto

El último inicio usado nunca supera al de su bloque en el primer piso. Si antes de ese bloque hay $q$ posiciones, la masa de sus marcas es al menos $qB$. El coste en unidades ordinarias hasta dicho inicio es por tanto a lo sumo
$$
 2r+q(D+3+2r).
$$
En efecto, por bloque anterior el redondeo cuesta menos de uno y la reserva de retroceso cuesta $2r$. Hay a lo sumo $q$ bloques anteriores. Dentro del último bloque se gastan a lo sumo $D+3$ unidades ordinarias. Si tiene dos individuales, hasta el segundo inicio se gastan menos de $M+2-B=D+2$, contando la posible unidad adherida a la primera.

Como $q\le r-2$, el coste total es a lo sumo
$$
 (r-1)(D+3+2r)\le n-T .
$$
Se tienen $n\ge2T+r$ y al menos $r$ unidades ordinarias sueltas por la preparación de BM, §3. Cada hueco precede a una parte marcada distinta, de modo que hay a lo sumo $r-1$. Los rellenamos con las parejas ordinarias que quepan y después con unidades. Si se agotan las parejas basta el presupuesto total. Si sobran se necesita a lo sumo una unidad por hueco. Ponemos al final lo que reste.

### Ventanas

La parte anterior de masa $h>b$ e inicio $x$ impide cortes en $(x,x+h-b)$. Si es una pareja fusionada, cubre ese intervalo la primera parte nueva del mismo índice por (1) y el retroceso elegido. Las partes ordinarias miden a lo sumo dos y no impiden nada. Para una individual con unidad adherida el intervalo mide a lo sumo uno.

- Si es primera y se conserva el bloque, la primera parte nueva del bloque retrocede menos de dos y mide al menos $B$.
- Si es segunda y el nuevo bloque lleva una pareja fusionada, esta comienza antes de la individual y termina a distancia al menos $2B-2\ge M+3$ desde el inicio anterior del bloque. La individual comenzaba a distancia menor que $M+2$.
- Si es segunda y hay dos individuales nuevas, el nuevo segundo inicio retrocede estrictamente entre cero y tres. En efecto, el primer inicio retrocede entre uno y dos, y las dos distancias internas difieren en menos de uno. La individual nueva mide al menos $B\ge5$.
- Si desaparece la posición de la individual, era la última de la lista de $P$. Si desaparece su bloque entero, todos los bloques nuevos terminan antes de $x$ por las distancias anteriores y los retrocesos. Si se trunca su bloque, la única individual nueva de ese bloque empieza antes de $x$. En cualquiera de los dos casos todo corte nuevo posterior a $x$ es congruente módulo uno con la masa total de $R$. También lo es $x+h-b$, porque después de la individual anterior solo quedaban partes ordinarias. Ningún corte cae en el intervalo abierto de largo a lo sumo uno.

Así se verifican las ventanas entre marcas. Las del prefijo y del sufijo son las de BM, §§3 y 4. Hay espacio para pagar todas las ternas de ordinarios por la cuenta de [POSICIONES_FIJAS, §4](POSICIONES_FIJAS.md), ya que
$$
 rT+n+1\le2n+1\le n(n-1)/6 .
$$
Todos los pisos tienen al menos dos partes. El balance por ternas de BM da la serie requerida. Al volver a los pesos originales las esquinas máximas tienen grado igual al peso total menos tres. Esto prueba el teorema. $\square$

## 6. Límite de las posiciones fijas

Poner siempre la tercera pareja en las posiciones $5,6$ no da la apertura al final si $P$ conserva más de seis marcas. En ese caso el cambio de suma de las marcas posteriores entra en el residuo de (1). Reservar de antemano $m_*-1,m_*$ evita ese término en el paso de descenso.

Con cuatro parejas todavía puede ocurrir un descenso a una. Se abren entonces tres parejas distintas. Solo dos pueden estar en los extremos. El argumento anterior no controla el residuo de la apertura interior.

[Revisión independiente](REVISION_BLOQUES_TRES.md).
