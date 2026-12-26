# Tres pesos y un punto final con emparejamiento prescrito por colores

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ un matroide simple de rango tres con clases no vacías $A,B,C$ de pesos enteros positivos $\alpha\ge\beta\ge\gamma$ y un punto adicional $f$ de cualquier peso entero positivo. Toda recta de cuatro o más puntos está contenida en $C$. Denotamos los tamaños por $a,b,c$. Suponemos $a\ge2$. Usamos las frecuencias sin $f$
$$
 Z=\#ABC,\quad P_i=\#AAi,\quad U_i=\#Aii,\quad F=\#AAA,\quad H=\#BBC
$$
para $i=B,C$. Sea $V_{ij}=\#fij$ para $i,j\in\{A,B,C\}$ sin distinguir el orden de $i,j$. Estas parejas sobre las letras de las tres clases forman un emparejamiento parcial. Expandimos los puntos por sus pesos.

**Proposición.** El vector $h$ del dual de la expansión es una O-sucesión pura bajo las hipótesis siguientes.

1. $b,c$ son pares, $Z=as$ con $s$ par no negativo y $P_i=aq_i$ para enteros $q_i$.
2. $H\le bs-s(s+1)/2$.
3. Las tres cantidades $V_{AB},V_{AC},V_{BC}$ son pares.

En particular no hay restricción adicional en $V_{AA},V_{BB},V_{CC}$, en el peso de $f$ o en las ternas internas de $A$. Las ternas por $f$ se realizan en su propia fila. No presuponemos que la restricción sin $f$ genere rango tres. Usamos la cuenta por último punto exterior de [Extremos](EXTREMOS_TIPOS.md), las ventanas de [Todos los tipos, §2](TODOS_LOS_TIPOS.md) y la regla del orden maestro de [Mixtas constantes, §2](MIXTAS_CONSTANTES.md). El ancho del último paso es $\alpha$.

Contando pares entre clases y en $A$, tenemos
$$
 0\le s\le\min(b,c),\quad R_i=b_i-s-2q_i\ge0,\quad
 U_i\le aR_i/2,\quad D=a-1-2(q_B+q_C)\ge0,\quad 3F\le Da/2 .
$$
Aquí $b_B=b$, $b_C=c$. Los dos $R_i$ son pares.

## 2. Entrada con cualquier orden de los pares de bloques

Escribimos $X=[BC]$, donde los corchetes significan fusión. En la primera fila de $A$ se puede exigir **cualquier permutación** de
$$
 s/2\text{ copias de } XX,\qquad (b-s)/2\text{ de } [BB],\qquad
 (c-s)/2\text{ de }[CC],
$$
con aperturas arbitrarias de las parejas puras. Probamos esta libertad porque el lema de entrada usual solo asegura algún orden.

Sea $k$ mínimo no negativo con $bk-k(k+1)/2\ge H$. Como $k\le b-1$ y por la segunda hipótesis, $k\le s$. La fila precedente, última de $B$, debe tener $k$ copias de $X$ y se compara con todas sus parejas puras abiertas. Las letras que faltan en ella respecto de la primera de $A$ son exactamente una $B$. Llamamos especial al grupo donde falta. La ventaja de la primera fila de $A$ vale cero antes de ese grupo y $\beta$ después.

- Si $k$ es par, debajo de $k/2$ grupos $XX$ copiamos $XX$. Elegimos como especial cualquier otro grupo que tenga letras $B$. Existe porque $b-k>0$. Debajo de $[BB]$ especial ponemos $B$ y debajo de $XX$ especial ponemos $CCB$.
- Si $k$ es impar, copiamos $(k-1)/2$ grupos $XX$ y elegimos otro $XX$ como especial. Debajo de él ponemos $CX$.
- En los demás grupos puros copiamos las letras abiertas. Debajo de cada $XX$ todavía sin usar ponemos $CCBB$ antes del grupo especial y $BBCC$ después.

La ventana tiene ancho $\beta$. En $XX/CCBB$ los cortes interiores inferiores usan $X,X,XX$ con avances $\beta,\beta-\gamma,\beta$. Al invertir el orden con ventaja $\beta$ se obtienen los avances complementarios. En $XX/CCB$ sirven los mismos tres testigos. En $XX/CX$ los dos avances valen $\beta$. En una pareja pura cerrada se usa el final cuando la ventaja es cero y el comienzo para el corte interior cuando la ventaja es $\beta$. Todos los otros extremos se verifican por las masas. Al abrir parejas puras superiores solo se añaden cortes.

Para continuar con las filas inferiores usamos las cantidades y los cupos de [Cinco tipos en tres colores, §2](CINCO_TIPOS_TRES_COLORES.md). En orden de borrado, si quedan $r$ letras de $B$ se piden $h_r=\min(r,k-1)+\mathbf1_{r\ge b-u}$ mixtas para $k>0$, con $u=H-b(k-1)+\binom{k}{2}$. Para $k=0$ todas son cero. Si el número de mixtas se mantiene, retiramos una $B$ pura, tomando primero la suelta si existe o creando una suelta al deshacer una pareja. No se rompe ninguna pareja de $C$. Cuando bajan las mixtas se borra la $B$ de una de ellas. En la primera bajada, si $k$ es impar, elegimos la del grupo $CX$ junto a la única $C$ suelta. Si $k$ es par todas las $C$ puras estaban emparejadas y se puede elegir cualquiera. Desde la segunda bajada ya no quedan $B$ puras. Siempre que haya una suelta de $C$, su grupo impar se prolonga hasta una mixta por algún lado, salvo si ya no hay mixtas. Esa es la siguiente a deshacer.

Así, aun con mixtas separadas, se ofrecen en cada fila $\lfloor(r-h_r)/2\rfloor$ lugares de $BB$ y $\lfloor(c-h_r)/2\rfloor$ de $CC$. Por el recuento de la referencia alcanzan para $\#BBB,\#BCC$. Las ventanas de estos pasos son de orden maestro, con la orientación de cada mixta escogida al abrirla. La primera fila de $B$ recibe la base de $C$ como en Extremos.

## 3. Reparto de las capacidades y la última letra

En cada fila de $A$ se conservan las $s$ mixtas. De las parejas puras de la entrada, $q_i$ de cada color se destinan a permanentes. El resto ofrece $aR_i/2$ lugares independientes por color. La capacidad $w$ corresponde a la llegada de una $A$ presente en las últimas $w$ filas. En la última fila de $A$ hay $a-1$ letras $A$, con capacidades $1,\ldots,a-1$. Una letra adicional $g$ completa la clase en la fila de $f$.

Normalmente cada permanente usa dos capacidades complementarias distintas $w>v$ con $w+v=a$. Se dan todos los cobros en los extremos, por ejemplo con el orden $i,A_w,A_v,i$. De este modo la última fila tiene dos bloques $[Ai]$ consecutivos por cada permanente. En §5 se explica la única variación de orden que los separa.

Usamos para las $D$ capacidades restantes las $D$ consecutivas centradas en $a/2$. Las exteriores a ellas se agrupan por complemento.

- Si $D=2r$, entonces $a=2h+1$. Agrupamos las capacidades centrales en pares consecutivos en orden decreciente. La suma de las menores es $rh$, suficiente para $F\le\lfloor ra/3\rfloor$. Esto incluye $D=0$.
- Si $D=2r+1\ge3$, entonces $a=2h$. Agrupamos las primeras $2r$ en orden decreciente, dejando aparte la menor. La suma de las capacidades menores de las parejas es $rh\ge(2r+1)h/3$.
- Si $D=1$, dejamos aparte la central para $F=0$. Cuando $F>0$ aplicamos el préstamo de §6.

Cada par central va junto a un lugar libre de nuestra elección, sin intercalar sus dos letras en ningún otro bloque. Puede hacer un $AA$ en todas las filas comunes. Elegimos exactamente $F$ entre las oportunidades. En particular se pueden **separar entre sí** las distintas parejas centrales y usar toda esta oferta. La letra suelta apartada, si existe, se pone al final de todo.

En la fila de $f$ pedimos las mixtas prescritas $V_{ij}$ y cerramos provisionalmente todas las parejas puras posibles. Las sobrantes se abrirán. Como las tres frecuencias mixtas son pares, si $a$ es impar queda una $A$ suelta que tomamos como $g$. Si $a$ es par, consideramos la letra apartada junto con $g$ como un par de letras $A$ más. Incluso si todas las letras de $A$ están comprometidas en mixtas de $f$, en §5 haremos que ese par quede al final de la disposición anterior a $f$, omitiendo $g$ todavía ausente.

## 4. Los dos emparejamientos

Para comparar la última fila de $A$ con la de $f$, completamos primero la anterior agregando al final $g$ provisionalmente. Si $a$ es impar dejamos fuera de la comparación esa última suelta común. Si es par incluimos el par final abierto de §3, que puede intervenir en las mixtas.

Consideramos un vértice por cada dos letras de un mismo color. En la primera disposición un permanente de $i$ consume un vértice de $A$ y uno de $i$ formando dos $[Ai]$. Representamos esto con una arista roja. También cada grupo $XX$ es una arista roja entre un vértice de $B$ y uno de $C$. Todos los demás vértices son pares del mismo color, que admitiremos abiertos. Para la disposición de $f$, cada dos mixtas iguales son una arista azul que une dos vértices de los colores correspondientes. En ausencia de arista azul se pide una pareja pura. Los inventarios coinciden.

Damos primero los mismos vértices a las aristas de iguales tipos en ambos repartos tantas veces como se pueda. Son componentes que se copian sin cambios. Después cada tipo de arista pertenece a un solo reparto. Cada color de letras lleva tantos vértices como exige su inventario y en cada reparto pueden distribuirse arbitrariamente. Las aristas rojas son disjuntas entre sí y también las azules. Por tanto las componentes restantes son vértices aislados o caminos alternados con a lo sumo tres aristas. En efecto, si hay aristas de los dos repartos, alguno usa solo uno de los tres tipos, digamos $xz$. Desde un extremo de esa arista se puede continuar únicamente hacia el tercer color $y$, donde no hay nueva arista de tipo $xz$. Esto excluye ciclos y caminos más largos.

## 5. Transiciones locales

Para cada componente damos un orden anterior y otro posterior con la misma masa y con testigos hacia delante de amplitud $\alpha$. Se pueden concatenar porque los extremos corresponden exactamente. Usamos $x,y,z$ tanto para colores como para sus pesos al compararlos. Los corchetes indican parejas cerradas. Cuando en la fila anterior se escribe $y\,y$, se comprueban los dos cortes de las letras abiertas. Ello basta también si se cerraron.

- Un vértice aislado $x\,x$ pasa a $[xx]$. Sirve su final con avance $x$. Una arista común se copia cerrada.
- Para una sola arista roja, $[xy][xy]$ pasa a $[xx][yy]$ con $x\ge y$. El avance interior es $x-y$. Para una sola azul, $y\,y\,x\,x$ pasa a $[xy][xy]$ con $x\ge y$. Los avances interiores son $x,x-y,x$.
- Para una roja $xy$ y una azul $xz$ usamos la tabla. En los empates con $z=A$ usamos una de las dos últimas filas y con $x=A$ una de las dos primeras.

| Condición | Anterior | Posterior | Avances interiores |
|---|---|---|---|
| $x\ge z,\ x\ge y$ | $z\,z[xy][xy]$ | $[xz][xz][yy]$ | $x,\ x-z,\ x-y$ |
| $y\ge x\ge z$ | $z\,z[xy][xy]$ | $[xz][yy][xz]$ | $x,\ x-z,\ y-z$ |
| $z\ge x,\ y\ge x$ | $[xy][xy]z\,z$ | $[yy][xz][xz]$ | $y-x,\ z-x,\ z$ |
| $z\ge x\ge y$ | $[xy][xy]z\,z$ | $[xz][yy][xz]$ | $z-y,\ z-x,\ z$ |

- Para el camino con dos rojas $xy,yz$ y una azul $xz$, elegimos $x\le z$. La fila anterior es $[xy][xy][yz][yz]$. Sean $M,N$ los bloques $[xz],[yy]$ en orden de masa decreciente. Usamos $MNMN$. Los avances interiores son $|z-y|$ o $|y-x|$ en el primer y tercer corte, según cuál de los dos bloques es $M$, y $z-x$ en el segundo. En efecto el avance repetido es $\max(x+z,2y)-x-y$.
- Para el camino con una roja $xz$ y dos azules $xy,yz$, distinguimos el color central de las demandas azules. Las filas son las siguientes.

| Color $y$ | Anterior | Posterior | Avances interiores |
|---|---|---|---|
| $A$ | $[BC]A\,A[BC]A\,A$ | $[AB][AC][AB][AC]$ | $\alpha-\gamma,\ \alpha,\ 0,\ \alpha-\gamma,\ \alpha$ |
| $B$ | $B\,B[AC][AC]B\,B$ | $[AB][AB][BC][BC]$ | $\alpha,\ \alpha-\beta,\ \alpha-\gamma,\ \beta-\gamma,\ \beta$ |
| $C$ | $C\,C[AB]C\,C[AB]$ | $[AC][BC][AC][BC]$ | $\alpha,\ \alpha-\gamma,\ 0,\ \alpha,\ \alpha-\gamma$ |

En la primera fila las dos $A$ de cada par se insertan juntas al lado de una sola $X$. Al borrar esas llegadas para la entrada de §2 aparecen las dos $X$ consecutivas. Esto no requiere abrirlas. En la última fila hay que separar las dos mitades de un permanente. La entrada se hace con $[CC][BB][CC]$, sin contar el $BB$ para la oferta pura. Cuando llega su primera $A$ de capacidad $w$, usamos
$$
 C\,C\,B\,B\,C\,C\quad\longrightarrow\quad C\,C[AB]C\,C\,B
$$
permitiendo cerrar los $CC$. Los cortes antiguos tras una y dos $B$ alcanzan el final de $[AB]$ con avances $\alpha$ y $\alpha-\beta$. El siguiente corte interior alcanza el final del segundo $CC$ con avance $\alpha-\beta+\gamma$. Los cortes de las primeras $C$ y el final cumplen la ventana. Los demás grupos se mantienen con orden maestro, sin desplazamiento a la izquierda de este cambio y con desplazamiento $\alpha$ a la derecha. La segunda $A$ del permanente se inserta junto a la $B$ final. Todos los pagos y todas las oportunidades de $CC$ quedan intactos.

Así, al quitar las $A$ del orden deseado y deshacer la única variación indicada para cada permanente separado, los grupos restantes son exactamente los de la entrada libre de §2. Las llegadas destinadas a parejas internas se insertan en su propio par, sin partir jamás un bloque fijo del resto.

**La letra $g$.** Si $a$ es impar, se añade al final como suelta de $f$. Si $a$ es par, el par que incluye a $g$ carece de arista roja. Puede ser un vértice aislado o un extremo de camino. En el caso aislado lo colocamos al final. Si interviene en una arista azul única de su componente, es el par más pesado en la regla de una arista o el par $z\,z$ final de la tabla de dos aristas. Si interviene en un camino de tres aristas, corresponde a $y=A$ y se puede elegir el segundo par de $A$. En todos los casos colocamos su componente al final. En empates puede tratarse $A$ como el más pesado. Al retirar $g$ de la fila anterior todos los cortes que quedan ya tenían testigo en el cálculo hecho con las dos $A$ abiertas. Se obtiene exactamente el aumento exigido de masa $\alpha$.

## 6. Préstamo con $D=1$ y cierre

Sea $a=2h$ y $F>0$. Tenemos $3F\le h$, de modo que hay $h-1\ge2$ permanentes disponibles. Como en Mixtas constantes, damos a uno las capacidades $h+2F,h$ y reservamos $h-2F$ para la suelta que precede a $g$. El resto son pares complementarios. En $F$ de las últimas $h$ filas se hace un $AA$ en lugar de dos cobros. Así se mantienen los $a$ cobros.

Si hay un permanente que no se separa en §5, usamos ese. Hacemos los $F$ cierres internos antes de la última fila, posible por $F\le h-1$. La transición a $f$ queda intacta.

Si todos se separan, son de color $B$ en la última fila de la segunda tabla de §5. Ponemos la componente elegida al principio de todo. No es la componente de $g$ porque todos sus vértices de $A$ están en aristas rojas. En este permanente conservamos el orden
$$
 C\,C\,B\,A_w\,A_v\,B\,C\,C
$$
hasta la penúltima fila de $A$, omitiendo las ausentes. Elegimos los $F$ cierres internos en las últimas $F$ filas. En particular en la última fila usamos $[AA]$, con las dos $B$ libres. El objetivo sigue siendo $[AC][BC][AC][BC]$.

Si $2\gamma\le\alpha$, en esa fila basta $C\,C\,B[AA]B\,C\,C$. Los avances interiores hacia el objetivo son
$$
 \alpha,\quad\alpha-\gamma,\quad\alpha,\quad\gamma,\quad 2\gamma,\quad\gamma .
$$

Si $2\gamma>\alpha$, en la última fila pasamos a $C\,C\,B[AA]C\,C\,B$. Respecto del objetivo los avances son
$$
 \alpha,\quad\alpha-\gamma,\quad\alpha,\quad\gamma,\quad0,\quad\beta .
$$
Se puede hacer el cambio desde la penúltima fila porque la capacidad uno llega fuera de este grupo, a su derecha. Los cortes viejos hasta la segunda $A$ se sirven en el mismo orden con el cierre de $AA$. El corte tras la segunda $B$ usa el final de $CC$ con avance $2\gamma-\beta\in[0,\alpha]$. El siguiente alcanza el final del grupo con avance $\gamma$. Por tanto este paso también admite todos los cierres puros elegidos.

Cada oportunidad pura contabilizada puede elegirse de modo independiente. Se alcanzan exactamente las cifras sin $f$. Al abrir en la fila de $f$ las parejas puras que sobran no se elimina ningún corte usado como testigo. La cuenta de la pila virtual y la pureza de Extremos concluyen la prueba. $\square$

[Revisión independiente](REVISION_PARES_Y_PUNTO_FINAL.md).

[Extensión sin la segunda hipótesis](PARES_Y_PUNTO_FINAL_SIN_COTA.md).
