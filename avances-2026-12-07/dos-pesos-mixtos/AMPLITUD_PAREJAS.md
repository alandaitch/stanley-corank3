# Oscilaciones de amplitud dos con cualquier número de parejas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea un matroide simple de rango tres con rectas de hasta tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge2$ marcas. Los pesos son enteros positivos. En unidades de $w$ numeramos las marcas en orden
$$
 M=a_1\ge a_2\ge\cdots\ge a_r=B,\qquad D=M-B.
$$
En la fila $i$ quedan $m_i=r-i$ marcas. Sea $F_i$ el emparejamiento que reúne las marcas posteriores que forman una terna con $i$. Sea $k_i=|F_i|$. Una racha es un intervalo maximal de filas con $k_i>0$.

**Teorema.** Supongamos
$$
 B\ge D+2r+5,\qquad n\ge\max(22,r(3D+4r+8)).
$$
Si en cada racha la diferencia entre el mayor y el menor $k_i$ es a lo sumo dos, el vector $h$ del dual de la expansión es una O-sucesión pura.

El mínimo de cada racha puede ser distinto y arbitrariamente grande. Admitimos caídas consecutivas y cambios de paridad en la cantidad de marcas. La prueba es a mano.

Usaremos [PERFIL_BLOQUES](PERFIL_BLOQUES.md), abreviado PB, y [BLOQUES_TRES](BLOQUES_TRES.md), abreviado BT. La dificultad al trasladar BT a $g,g+1,g+2$ parejas está en una fila con $2g+2$ marcas, dos individuales al principio y $g$ parejas después. En §3 resolvemos ese paso desplazando el conjunto de los inicios en una cantidad entera.

## 2. Posiciones

Seguimos PB, §5. Cada marca ocupa una posición. Una pareja fusionada ocupa dos consecutivas. Cada individual puede llevar una unidad ordinaria adherida, como allí. Entre las partes marcadas se intercalan ordinarios. En una fila $P$ y la siguiente $R$ desaparece una marca de peso $b=a_{i+1}$. Para cada índice de posición $j$ que subsiste, $p_j$ y $q_j$ denotan las sumas de pesos de las marcas anteriores a esa posición en $P$ y $R$, sin las unidades adheridas. Se elige un orden dentro de cada pareja aunque se suprima el corte.

Definimos los inicios auxiliares $t_{i,j}$ como en PB. Incluimos el inicio ficticio de una segunda marca de pareja. En la primera fila $t_{1,1}=r$. Cada inicio siguiente es el primero a distancia al menos $M+r+2$ del anterior que tenga el residuo módulo uno del prefijo de marcas. En cada paso
$$
 t_{i+1,j}=t_{i,j}-\{p_j-q_j\},
$$
con llaves para la parte fraccionaria. Los inicios son no negativos. Entre vecinos hay distancias en $[M+2,M+2r+3)$. Además $t_{i,1}=r$.

Los inicios reales de la retícula serán
$$
 s_{i,j}=t_{i,j}+E_i,\qquad E_1=0,\qquad
 E_{i+1}-E_i\in\{0,C\},\qquad C=\lceil2D+2r+5\rceil.
$$
Si no se indica una traslación, se deja $E$ igual. Cada parte marcada empieza en la posición de su primera marca. La segunda de una pareja fusionada no introduce un inicio real.

### Pasos sin traslación

Cuando $E$ se mantiene se usan las reglas de PB, §§2 y 5. En una posición $j$ donde empieza una pareja anterior de masa $h$ basta que empiece una parte nueva de masa
$$
 H\ge h-b+\{p_j-q_j\}. \tag{1}
$$
Si también hay pareja nueva, vale para cualquier elección de parejas. Si se abre al principio o al final de la lista anterior basta que un miembro de esa pareja sea individual en el extremo correspondiente de la lista nueva. Al principio los prefijos valen cero. Al final se tiene $p_j-q_j=x-(h-b)\ge0$ si $x$ es la masa de la marca que queda en ese extremo.

Si $k_{i+1}=0$ se copia el orden anterior sin la marca borrada, abriendo las parejas. Esto satisface (1) en cada inicio de pareja por BT, §3, regla 4. Si $k_i=0$, cualquier orden de llegada sirve. En ambos casos y en los pasos restantes las prohibiciones de las individuales anteriores se cubren por PB, §5. Sumar el mismo entero a todos los inicios en ambas filas preserva esos argumentos.

## 3. Retirar una posición inicial

Cuando se aumenta $E$ en $C$, en vez de enfrentar posiciones iguales se compara la antigua $j+1$ con la nueva $j$. Para cada $j\le m_i-1$ la distancia de retroceso es
$$
 d=s_{i,j+1}-s_{i+1,j}
  =t_{i,j+1}-t_{i,j}+\{p_j-q_j\}-C.
$$
Por las cotas de §2,
$$
 d\ge M+2-C>B-D-2r-4\ge1,
 \qquad d<M+2r+4-C\le B-D-1.
 \tag{2}
$$
Una pareja anterior de masa $h$ e inicio $s$ prohíbe cortes nuevos en $(s,s+h-b)$ si $h>b$. Como $h-b\le M$ y $2B=M+B-D$, una pareja nueva que empieza en la posición desplazada cubre toda esa prohibición. También una individual nueva en la posición desplazada cubriría la prohibición de una individual anterior, pues esta tiene largo a lo sumo uno y $B-d>1$.

Usaremos dos casos. Las listas son listas de marcas, sin escribir las unidades.

1. La lista anterior empieza con una individual y sigue con $g$ parejas. La nueva tiene $g$ parejas.
2. La lista anterior empieza con dos individuales y sigue con $g$ parejas. La nueva empieza con una individual y sigue con $g$ parejas.

En ambos casos todas las parejas anteriores están cubiertas por (2). En el caso 2 la primera individual nueva cubre la prohibición de la segunda individual anterior por $B-d>1$. Para la primera individual anterior observamos que su inicio es entero y la primera parte marcada nueva empieza $C$ más adelante. Antes de esa parte todos los cortes son enteros. Esto deja libre de cortes la posible prohibición inicial de largo a lo sumo uno. Las identidades de las partes nuevas son libres.

## 4. Construir cada racha

Sea $g$ el mínimo positivo de la racha. En la lista de marcas llamamos $L_j$ a las posiciones $2j-1,2j$. Definimos las ubicaciones siguientes.

- Con $g+1$ parejas usamos $L_1,\ldots,L_{g+1}$.
- En cada intervalo maximal de $g+2$ parejas usamos esos mismos bloques y las posiciones $m_*-1,m_*$, donde $m_*$ es el número de marcas que quedan en la última fila del intervalo. Son posiciones disponibles y disjuntas porque $m_*\ge2g+4$.
- Con $g$ parejas usamos normalmente $L_1,\ldots,L_g$. A veces usaremos $L_2,\ldots,L_{g+1}$. Llamamos a esta segunda disposición la desplazada. Habrá un caso especial con $2g+1$ marcas y parejas en las posiciones $2,3$ hasta $2g,2g+1$.

Al comenzar la racha se usan las ubicaciones normales. Cada vez que un bloque de pareja anterior se mantiene, la pareja nueva que lo ocupa puede elegirse con vistas a la salida. Verificamos todos los cambios.

### Descensos

Si se pasa de $k$ a $k-d$ parejas, al menos $2d-1$ miembros de parejas anteriores quedan como individuales. Es el conteo de PB, §2.

- De $g+2$ a $g+1$ se abre la pareja final. Se elige para ese lugar una pareja anterior que deje un miembro individual. Se lo pone al final de la fila nueva.
- De $g+2$ a $g$ se abre la primera y la última. Hay al menos tres miembros disponibles, por lo que se pueden elegir dos de parejas distintas. Van a los extremos de la fila nueva. Las $g$ parejas nuevas van en la disposición desplazada. Aun con $m_*=2g+4$ queda sitio para la individual final.
- De $g+1$ a $g$ se abre la primera pareja y se pasa a la disposición desplazada cuando $m_i\ge2g+3$. Si $m_i=2g+2$, se abre la última pareja y se usan las ubicaciones normales. En ambos casos se elige para abrir una pareja que deje una individual en ese extremo.

Solo se usó (1). Cada apertura fija una individual de la fila nueva y deja libres las identidades de sus parejas.

### Pasos sin descenso

Al subir a $g+1$ o $g+2$ parejas se conservan todos los bloques activos de la fila anterior. En dos filas seguidas con $g+1$ o con $g+2$ parejas tampoco hay pérdida de bloques. Entre filas con $g$ parejas, se mantiene la disposición normal o la desplazada mientras quepa. La única dificultad de esta regla aparece con una disposición desplazada en $m_i=2g+2$.

La fila nueva tiene entonces una sola individual. Aplicamos el caso 2 de §3. Queda la disposición especial de $2g+1$ marcas.

Desde esa disposición especial solo se puede saltar a cero o pasar a $g$ parejas entre las $2g$ marcas restantes. Al saltar a cero copiamos la lista sin la marca que se borra, como en §2. Para $g$ parejas se aplica el caso 1 de §3. La fila nueva usa las ubicaciones normales. La disposición especial no puede aparecer con otra cantidad de marcas.

Esto permite concatenar los pasos. Al saltar a cero termina la racha y se podrá iniciar cualquier otra con su propio mínimo.

## 5. Coste y conclusión

Los residuos y las distancias entre inicios dentro de cada fila siguen siendo los de PB, §5. El presupuesto de esa prueba hasta la última parte marcada, incluidas las unidades adheridas, era
$$
 r+(r-2)(D+r+3)+1.
$$
Se agregan a lo sumo $rC$ unidades al hueco inicial de cualquier fila. Se tiene
$$
 r+(r-2)(D+r+3)+1+rC
 \le r(D+2r+2)-(r+2)+rC
 \le n-(r+2)
$$
porque $C<2D+2r+6$. Si no quedan marcas no se necesita ese gasto.

Se usa el prefijo de $T=r+2$ ordinarios, el relleno de huecos y el sufijo de BT, §5. Las partes ordinarias tienen una o dos unidades. Hay a lo sumo $r-1$ huecos antes de partes marcadas y al menos $r$ unidades sueltas por la preparación. Los inicios desplazados no exigen ningún hueco adicional. Con las cotas del teorema se siguen cumpliendo las cuentas de capacidad de BT. Todas las ventanas quedaron verificadas. El balance de cada terna da la serie y las esquinas alcanzan grado total igual a la masa original menos tres al volver a la escala original. Esto prueba el teorema. $\square$

## 6. Límite

El intento sin traslaciones puede quedarse sin miembro elegible para abrir al final en la fila de $2g+2$ marcas. Por ejemplo con $g=2$ se pueden tener dos individuales $b,x$ y cuatro marcas $u,v,y,z$ emparejadas primero como $uv,yz$ y después como $uy,vz$. La única individual nueva es $x$. Si pesa menos que las otras cuatro y $b$ tiene el mismo peso que ellas, ninguna pareja anterior de masa $h$ cumple $x\ge h-b$. Las dos parejas nuevas se realizan con ternas por el pivote $b$. Las anteriores se realizan por otro pivote. No hay repetición de pares.

La prueba no ofrece una regla para toda racha de amplitud tres. Al abrir parejas fuera de los extremos puede volver a intervenir una parte fraccionaria sin margen suficiente en (1).

[Revisión independiente](REVISION_AMPLITUD_PAREJAS.md).
