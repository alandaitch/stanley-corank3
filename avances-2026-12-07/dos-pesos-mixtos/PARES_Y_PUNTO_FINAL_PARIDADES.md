# Ternas arbitrarias por el punto final

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y reducción

Usamos la notación y las hipótesis sobre el rango, los pesos y las rectas de [Pares y punto final](PARES_Y_PUNTO_FINAL.md). Llamamos P a esa nota y E a [la extensión sin cota en BBC](PARES_Y_PUNTO_FINAL_SIN_COTA.md).

**Proposición.** Sea $a\ge2$. Si $b,c$ son pares, $Z=as$ con $s$ par y $P_B,P_C$ son múltiplos de $a$, se puede añadir un punto final $f$ de peso entero positivo arbitrario con cualquier emparejamiento de los demás puntos. Se obtiene una O-sucesión pura para el vector $h$ del dual de la expansión.

No se pide paridad a las seis frecuencias de la fila de $f$. Tampoco se exige cota adicional en las ternas de $B,C$. El enunciado trata los datos procedentes de un matroide simple de rango tres, como en P. La comparación de las últimas filas solo utiliza las frecuencias del emparejamiento por colores.

Podemos cerrar provisionalmente pares adicionales de sueltas en la fila de $f$. Cada uno se abre al final sin quitar cortes. Distinguimos dos casos.

1. Si $a$ es par, completamos el emparejamiento hasta cubrir todas las letras. Si $a$ es impar y el número de letras $A$ que participan en parejas es par, se deja una $A$ suelta para $g$ y se completa sobre las restantes letras. En ambos casos, tras apartar la posible suelta, hay cantidades pares de cada color. Por tanto las tres frecuencias de mixtas son pares o las tres impares. En el primer caso sirve E. Para el segundo se usa §2.
2. Si $a$ es impar y hay un número impar de $A$ en parejas, se emparejan las $A$ sueltas entre sí. Exactamente uno de los dos colores inferiores tiene un número impar de sueltas. Lo llamamos $i$, y $j$ al otro. Dejamos una $i$ suelta y cerramos las demás sueltas en parejas de su propio color. Para el reparto añadimos una pareja ficticia entre esa $i$ y una letra formal $A'$ de color $A$. Tenemos otra vez números pares de letras de cada color y frecuencias de mixtas todas pares o todas impares. Las letras $g,A'$ forman juntas un vértice sin arista roja. Ambas faltan en la fila anterior. La letra $A'$ tampoco se usa en la fila de $f$, donde en vez de la pareja ficticia se deja $i$ suelta. Los §§3 y 4 verifican las ventanas reales.

Como en P, usamos vértices que representan dos letras de un mismo color. Cada arista roja representa una pareja de bloques mixtos iguales en la fila anterior. En el objetivo cada dos bloques mixtos iguales dan una arista azul. En caso de tres frecuencias impares se separa además un triángulo azul, un bloque de cada tipo mixto. Consume exactamente un vértice de cada color. Las parejas puras de la fila anterior pueden estar abiertas en todos los controles siguientes.

## 2. Triángulo sin letra ficticia

Quitamos las aristas comunes ordinarias como en P. En cada color reservamos suficientes vértices para el triángulo. Aún podemos escoger cuáles son, porque solo se han repartido los tipos. Damos primero la componente del triángulo. El resto se trata con P, §§4 y 5.

- Si no hay rojas, se usan tres vértices puros. En la fila anterior sirven $x\,x\,y\,y\,A\,A$, para $x,y$ los dos colores inferiores en cualquier orden. En la última usamos $[Ax][xy][Ay]$. Los avances interiores son $\alpha,\alpha-x,\alpha,\alpha-y,\alpha$.
- Si hay una roja $xz$ y un vértice del tercer color $y$ sin roja, se toman esos tres vértices. Para $y=A$ usamos $[xz][xz]\,y\,y$ y $[xy][xz][yz]$. Los avances interiores son $y-z,y-z,y$. Para $y$ inferior, elegimos $x=A$ y usamos $y\,y[xz][xz]$ y $[xy][yz][xz]$, con avances $x,x-y,0$. Si $y=B$ también se admite el primer orden, tomando $z=C$.
- En otro caso hay dos rojas $xy,xz$ con $y,z$ distintos. Usamos ambas. Se ocupan dos vértices de $x$. El que sobra tras el triángulo debe recibir una pareja pura, pues por cancelación de aristas comunes no queda azul ordinaria incidente en $x$. Con $z\le y$ elegimos la fila anterior $[xz][xz][xy][xy]$. Sean $M,N$ los bloques $[xx],[yz]$ en orden de masa decreciente. La fila objetivo es $[xz]MN[xy]$. Los avances interiores son $0,\max(2x,y+z)-x-z,0$. El segundo es $\max(x-z,y-x)$ y está en $[0,\alpha]$.

En particular, si el par de $A$ que contiene a $g$ debe intervenir aquí, se trata del primer caso o de $y=A$ en el segundo. Su par está al final y se quita $g$ como en P. En el tercer caso no se usa un vértice de $A$ sin roja. Si el vértice de $g$ no participa en el triángulo se trata en las componentes ordinarias.

## 3. Letra ficticia y cantidades mixtas pares

En los §§3 y 4 escribimos $M=[Ai],N=[Aj],X=[ij],D_0=[AA],I=[ii]$. Los símbolos $i,j$ sin corchetes indican sueltas. En las tablas se escriben los índices de los cortes de la fila objetivo que sirven a los sucesivos cortes de la anterior, incluido el final y omitiendo el inicial. Una letra o una pareja cuenta como un bloque. Los testigos se verifican por sumas de masas, con $0<i,j\le\alpha$ en notación de pesos. La diferencia total en cada fila de las tablas es $\alpha$.

Se marca una arista azul $Ai$ que incluye la pareja ficticia. Si tras cancelar las aristas comunes queda al menos una azul $Ai$, se usa una de esas como marcada, con el vértice de $g,A'$ en su extremo $A$. Su componente en P es de una arista, de dos con $z=A$ o de tres con $y=A$. El par abierto de $A$ está al final de la fila anterior provisional de la componente. La última pareja de la fila objetivo se puede tomar de tipo $Ai$ y contiene la letra ficticia. Para el camino de dos aristas esto se ve en las dos últimas filas de la primera tabla de P, §5. Para el de tres, se elige en el segundo grupo $[BC]AA$ el orden objetivo $[Aj][Ai]$, cuyas dos ventanas interiores tienen avances $\alpha-i,\alpha$.

En esta comparación provisional sea $W$ la masa común. En la fila anterior se retiran ambas $A$ finales, quedando solo cortes hasta $W-2\alpha$. En la fila objetivo se retira $A'$ de la última pareja. Solo cambia el corte $W$, que no pudo ser testigo de ningún corte hasta $W-2\alpha$. Esto da la comparación real.

Supongamos en cambio que el número de rojas $Ai$ alcanza para todas las azules de ese tipo. Dejamos fuera de la cancelación una de cada una para marcar. Las otras se cancelan en la cantidad máxima posible. La roja reservada forma $MM$ y el vértice $i$ va a la azul marcada junto con el vértice de $g,A'$. El vértice $A$ de la roja debe ahora recibir $D_0$ o una azul ordinaria $Aj$. En el último caso no queda roja $Aj$. El vértice $j$ para dicha azul se toma libre si es posible, y en caso contrario pertenece a una roja $ij$. El vértice $i$ de esta última queda para $I$, porque no hay otra azul $Ai$ ni azul $ij$ tras las cancelaciones. La tabla cubre todas las alternativas.

| Anterior | Objetivo | Testigos |
|---|---|---|
| $MM$ | $D_0 M i$ | 12 |
| $MMj j$ | $M N i N$ | 1334 |
| $j j MM$ | $N N M i$ | 1123 |
| $MMXX$ | $M N i I N$ | 1345 |
| $XXMM$ | $N I M i N$ | 1235 |

Las últimas dos filas ofrecen el mismo inventario y cualquiera de los dos órdenes. En la tercera fila, por ejemplo, las diferencias son $\alpha,\alpha-j,\alpha-i,\alpha-i$ para los cuatro testigos. Una vez resuelta la componente marcada quedan aristas ordinarias sin tipos comunes. Las tratamos según P.

## 4. Letra ficticia y cantidades mixtas impares

La pareja ficticia se coloca en el triángulo. En lugar de los tres bloques del triángulo se requieren $N,X,i$. Se cancelan las aristas comunes ordinarias. Si queda una roja $ij$, usamos esa y el vértice de $g,A'$. Si no, se usa un vértice libre por color inferior en cuanto sea posible. Cuando haya uno o dos colores inferiores sin vértice libre se toman sus vértices en rojas $Ai$ o $Aj$.

Si solo se emplea una roja $Ai$, queda a su extremo $A$ una demanda $D_0$ o una azul $Aj$. En el último caso el segundo vértice requerido de $j$ está libre, porque no quedan rojas $ij$ ni $Aj$. Vale lo simétrico si la roja tomada es $Aj$. Si se toman ambas rojas, sus extremos de $A$ deben recibir dos $D_0$. En efecto, no puede quedar una azul ordinaria de un tipo que todavía tiene rojas. En todos estos recuentos el vértice que consume el triángulo por el lado de $A$ es siempre el de $g,A'$.

| Anterior | Objetivo | Testigos |
|---|---|---|
| $XX$ | $X N i$ | 12 |
| $i i j j$ | $X i N$ | 1223 |
| $j j i i$ | $N X i$ | 1122 |
| $MM j j$ | $D_0 X i N$ | 1334 |
| $j j MM$ | $N X D_0 i$ | 1123 |
| $NN i i$ | $D_0 N X i$ | 1233 |
| $i i NN$ | $X i D_0 N$ | 1234 |
| $j j MM j j$ | $N X N i N$ | 112445 |
| $i i NN i i$ | $X i M N M$ | 123445 |
| $MMNN$ | $D_0 X i D_0 N$ | 1345 |
| $NNMM$ | $D_0 N X D_0 i$ | 1234 |

Así se absorben las dos letras formalmente ausentes en la fila anterior. Por ejemplo en la octava fila las diferencias son $\alpha,\alpha-j,0,j,0,\alpha$. La comprobación general de la tabla puede hacerse solo en los cuatro valores $(i,j)=(0,0),(\alpha,0),(0,\alpha),(\alpha,\alpha)$, porque todas las diferencias indicadas son lineales.

## 5. Orden de la entrada y préstamo

Falta verificar la libertad de orden requerida por [E](PARES_Y_PUNTO_FINAL_SIN_COTA.md). Volvemos a escribir $L=[BB],S=[CC],Y=XX$ y usamos las cantidades $l,z,u,\lambda$ de E. Nos referimos a la palabra que queda al retirar las letras de $A$ para la primera fila de esa clase.

En §2, sin letra ficticia, la palabra adicional es $LS$ o $SL$ en el caso de tres vértices libres, $Y$ o $LS$ o $SL$ con una arista roja, y $SL,YL$ o $YS$ con dos rojas. La palabra $YL$ con dos rojas exige rojas $AB,BC$ después de la cancelación y no puede coexistir con una componente ordinaria $YS$, pues esta última emplea una azul $AB$. Para $YS$ vale lo simétrico. Si la componente del triángulo lleva $g$, su palabra es $Y$ o bien admite tanto $LS$ como $SL$.

En §§3 y 4 la componente marcada se distingue para el paso a la fila de $f$. En las filas de $A$ se usan permanentemente los dos bloques $MM$ o $NN$ indicados en las tablas cuando ya llegaron las letras respectivas. No se requiere separar las dos mitades de esos permanentes. Los demás vértices puros de la fila anterior son los de P. La posición de la componente marcada puede escogerse libremente junto con la reflexión de todas las componentes posteriores, porque las tablas ya tienen aumento de masa $\alpha$ en esa componente y las demás conservan la masa.

La lista de posibilidades adicionales para la componente de $g$ queda así.

1. Las palabras vacía, $Y,L,S$ se trataron en E. La alternativa $YL$ o $LY$, o la alternativa $YS$ o $SY$, se trata como la letra $L$ o $S$ correspondiente. Se echa la $Y$ al extremo de la componente que no usa la adyacencia con otro grupo. Solo se necesita, a lo sumo, una de esas adyacencias.
2. Si su palabra puede elegirse $LS$ o $SL$, se toma $SL$ al final. Ya se tiene una pareja negativa elegible. Se aplican los paquetes de E a las otras componentes, con $l-1,z-1$, de modo que las oportunidades en total son $\min(l,z)$. Es válido elegir como especial esa pareja final si es la primera negativa y no hay positiva elegida. Si se requiere una $L$ especial, se usa primero una $L$ sobrante como en E. Solo cuando no hay ninguna sobrante y este es el único paquete negativo con pareja se descarta esa pareja para usar su $L$ especial. En tal caso $l\le z$ y $l-1\ge u$. En el caso de §3 con la arista marcada tras la cancelación, la componente tiene palabra $L$ o $S$ para una sola arista, $Y$ para dos o para tres. No se añade otro orden.
3. Si su palabra es $LSL$, la ponemos al final con un $SL$ elegible y una $L$ inicial. Cuando $l-1\ge u+\lambda$, podemos prescindir de la $L$ inicial y aplicar la regla de paquete negativo final del punto 2. La $L$ de la que prescindimos se copia en la fila inferior, sin cruzar ningún otro par elegido. Si $l=u+\lambda$ y $z\ge l$, entre las otras componentes queda una con exceso de $S$. La colocamos antes de $LSL$, formando un paquete negativo completo como en E. Solo queda $l=t+1,z=t$ con $\delta=0$. Por el argumento de E resulta $l=2,z=1$. Usamos el $LS$ de $LSL$ y la $L$ final como especial.
4. Si su palabra es $SLS$ y $z-1\ge u$, se pone al final como $SL$ y una $S$ sin uso. Si $z=u$, entre las demás componentes queda una con exceso de $L$. Se coloca al comienzo, seguida de la componente $SLS$. Forman un paquete positivo entero que termina en $LSLS$. Se reflejan las demás componentes y se aplica la regla del paquete positivo inicial de E. Estos casos de tres grupos solo se originan en las dos filas de seis bloques de §4.

En la excepción $l=2,z=1$ de E, con la componente distinguida $L$ o $LY$, se tiene $c=k=2,b=4,s=0,H=4$. No hay ninguna $Y$. Las parejas **reales** $BC$ de $f$ siguen siendo imposibles. Completar la fila de $f$ de §1 puede hacerse cerrando todas las parejas puras posibles antes de agregar a lo sumo una mixta. Así, aun con la terminación provisional, no hay dos mixtas $BC$. La posible nueva componente $SL$ delante de la $L$ distinguida en §2 admite también el orden $LS$ si no contiene una roja $AB$. En efecto, solo hay una $C$ doble disponible, y con una roja $AC$ y un vértice libre de $B$ se pueden usar los dos órdenes por $y=B$ en §2. En los casos de orden $SL$ forzado se conserva por tanto la apertura inicial de la primera $L$ de E, que corresponde a un permanente.

Finalmente no se cambian las cuentas de capacidades ni las letras de reserva. El préstamo de P, §6, solo aparece para $a$ par, en ausencia de la letra ficticia. En cuanto haya rojo $Ai$ en el triángulo no se separan sus mitades y se puede prestar allí. De otro modo se conservan íntegramente las opciones de E, §5. El orden de cada componente se decide antes de asignar capacidades. Tras la comprobación de las ventanas, se deshacen las fusiones provisionales en la fila de $f$ y se obtienen exactamente los pagos prescritos. La serie y la pureza se siguen de P. $\square$

[Revisión independiente](REVISION_PARES_Y_PUNTO_FINAL_PARIDADES.md).
