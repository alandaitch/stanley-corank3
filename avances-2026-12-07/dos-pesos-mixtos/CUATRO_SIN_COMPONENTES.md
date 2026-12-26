# Cuatro centros con dos pesos libres y sin condiciones de componentes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $Q$ uniforme de rango tres con pesos enteros positivos arbitrarios. Sean $D$ su masa, $B$ su mayor peso y $l$ el menor. Agregamos cuatro puntos llamados centros, conservando el rango tres y la simplicidad. Las únicas rectas de tres o más puntos son ternas con un centro y dos puntos de $Q$. Cada centro induce un emparejamiento parcial de $Q$. Los pesos de los centros son enteros positivos.

**Teorema.** Basta que **dos** centros pesen al menos $B$ para que el vector $h$ del dual de la expansión sea una O-sucesión pura. Si los cuatro emparejamientos son perfectos, basta que dos centros pesen al menos $B-l$. Los otros dos pesos son libres.

La conclusión de [Cuatro centros, §§1 y 4](CUATRO_CENTROS_PONDERADOS.md) bajo la cota $B$ pedía condiciones adicionales en las componentes o en las listas. Aquella prueba exigía terminar dos primeras listas con el mismo punto y situar otra letra grande al comienzo de una de ellas. Aquí se elimina una de las dos condiciones finales y se puede invertir el signo de una comparación. El [resultado de tres centros](TRES_EMPAREJAMIENTOS.md) sigue siendo más fuerte en pesos para tres centros.

## 2. Dos escaleras ordenadas

La lista de un emparejamiento tiene un bloque por pareja y uno por cada letra suelta. Su escalera en las coordenadas indicadas, en ese orden, es la unión de rectángulos de anchuras $(s,D-s)$ sobre las masas $s$ de sus prefijos de bloques, incluidos el vacío y el total. Las anchuras cuentan exponentes enteros desde cero. Usamos $E(M)$ para la escalera de una lista ya ordenada $M$.

Sean $M,N$ dos de estas listas, $p$ una letra de peso $B$ y $q\ne p$ otra letra. Supongamos que

- la última parte de $M$ contiene a $p$,
- la primera parte de $N$ contiene a $q$,
- $w_q$ es al menos el peso de la letra menor de cada pareja de $M$.

**Lema.** Hay un ideal puro $G$ para $Q$ con proyecciones contenidas en $E(M)$ en $(z,y)$ y en $E(N)$ en $(x,z)$. La posición de $p$ en $N$ es libre.

**Prueba.** Abrimos $N$ en letras individuales, con $q$ primero. Borramos en ese orden **omitiendo** a $p$ y deteniéndonos cuando quedan dos letras. Apilamos en $x$. Para la primera fila abrimos $M$ y retiramos $q$. En las parejas antes de la parte de $q$ ponemos al menor al final. En las posteriores lo ponemos al principio. Así $p$ puede ir al final de la palabra incluso si estaba con $q$, usando los empates en su favor. En las siguientes filas retiramos de la palabra el punto que se borra. Se conservan anidadas las escaleras porque cada corte existía en la anterior con su mismo valor o aumentado por el peso de la letra borrada. La pila realiza el uniforme por [la raíz, Teorema 1](../../RESULTADO.md).

La primera escalera cabe en $E(M)$ como en [Cuatro centros, §2](CUATRO_CENTROS_PONDERADOS.md). En una frontera de bloques se recupera el corte original con aumento cero o $w_q$. Dentro de una pareja anterior se alcanza el final con aumento a lo sumo $w_q$. En una posterior se usa el comienzo con aumento $w_q$ menos el peso menor. La parte de $q$ no deja cortes interiores. Esto prueba la primera inclusión.

En una fila sea $s$ la masa ya borrada, incluido el centro de esa fila. Allí $x<s$ y $z<D-s-B$ porque $p$ sigue al final. Basta un corte de $N$ en $[s,s+B]$. En la lista abierta de $N$ consideremos un prefijo hasta el punto que acaba de borrarse.

- Si el prefijo no contiene a $p$, su masa es $s$. Usamos el final de su bloque, que añade a lo sumo una letra.
- Si ya contiene a $p$, su masa es $s+B$. Usamos ese corte si es frontera de bloques. Si parte una pareja usamos el comienzo del bloque, restando a lo sumo $B$.

Todos estos cortes son propios pues $s>0$ y además de $p$ queda al menos otra letra. Esto termina la prueba. $\square$

## 3. Qué extremos proporcionan dos colores

Agrupamos los cuatro centros en dos duplas, con un centro de peso suficiente primero en cada una. Para una dupla, llamemos $F,F'$ a los emparejamientos en ese orden. La unión es una colección de caminos y ciclos pares alternantes con los dos colores, incluidos puntos aislados. Cerramos los caminos con letras de peso cero como en Cuatro centros.

- En un camino con número impar de vértices faltan colores distintos. Unimos las dos puntas a una letra nula, cada una en su color faltante. Para un aislado se admite el ciclo de dos aristas.
- Con número par de vértices falta el mismo color. Unimos cada punta a una letra nula diferente en ese color y unimos las dos letras nulas por el otro color.

Los ciclos originales no se cambian. En cada componente consideramos por separado las dos clases de la bipartición del ciclo. Podemos elegir cualquier letra real que sea máxima **en su propia clase** y hacer que su parte quede al final de $F$ con una ventana positiva hacia $F'$. En efecto, ponemos esa componente al final y recorremos el ciclo con la letra elegida en $v_{2h}$ y las partes
$$
\begin{aligned}
 F &: (v_1,v_2),(v_3,v_4),\ldots,(v_{2h-1},v_{2h}),\\
 F' &: (v_{2h},v_1),(v_2,v_3),\ldots,(v_{2h-2},v_{2h-1}).
\end{aligned}
$$
El recorrido empieza por arista de $F$ desde $v_1$, vecino de $v_{2h}$ por $F'$. En cada corte tras $j$ partes, $1\le j\le h$, el adelanto de $F'$ respecto de $F$ vale
$$
 w(v_{2h})-w(v_{2j}).
$$
Está entre cero y la amplitud de pesos de esa clase, pues las dos letras están del mismo lado. En las demás componentes se toma un máximo cualquiera y se aplica la misma regla. Al concatenar componentes, el adelanto vuelve a cero al final de cada una. Omitir las letras nulas mantiene todos los valores de cortes. Se admiten los cortes de masa cero y total en estas comparaciones de listas. Un corte propio enviado a la masa total quedará antes de una letra añadida en §5. Tras invertir, su reflejo cero quedará después de la letra añadida. La última parte elegida no se pierde porque contiene una letra real.

Así, para todo corte $a$ de $F$ hay un corte $a'$ de $F'$ con $0\le a'-a\le B$. Para la dupla perfecta se puede usar $B-l$. Invirtiendo las dos listas se coloca la letra pedida al **comienzo** de $F$ y se obtiene $0\le a-a'\le B$ o la misma mejora. Se puede usar en cada dupla como cota la mayor amplitud de cualquiera de sus clases de bipartición, incluidas las letras nulas.

## 4. Asignación de papeles

Fijamos un máximo $p$ de $Q$. Para cada dupla $I$ sea $C_I$ el lado de la componente que contiene a $p$ donde está esa letra. Sea $b_I$ el mayor peso real fuera de $C_I$, con valor cero si no hay tal letra. Toda pareja real de cualquier color de la dupla tiene una letra fuera de $C_I$, luego el peso de su menor letra es a lo sumo $b_I$.

Llamamos $M,M'$ a la dupla con $b_I$ menor, y $N,N'$ a la otra. Ponemos la parte de $p$ al final de $M$ mediante §3. En la segunda dupla escogemos como $q$ una letra real de peso máximo fuera del lado de $p$. Existe, pues si en la componente de $p$ hay una arista real incidente en él, su vecino está al otro lado, y si es aislado hay otras componentes. La letra $q$ es máxima en su lado de su componente. Ponemos su parte al comienzo de $N$ mediante la variante invertida. Tenemos $p\ne q$ y $w_q\ge b_M$, donde $b_M$ designa el valor de la primera dupla. Las listas satisfacen todas las hipótesis del lema de §2.

## 5. Las inserciones

Denotemos los pesos de los centros correspondientes por $a,a',b,b'$, respectivamente. El orden de las dos coordenadas de la escalera importa. Insertamos primero los centros de $M,M'$ con espesor en $x$ y listas en $(z,y)$
$$
 M,\qquad (M',a).
$$
La primera inserción usa §2. La segunda usa los adelantos de $M'$ en $[0,a]$. Para los centros de $N,N'$ tomamos espesor en $y$ y listas en $(x,z)$
$$
 (a',a,N),\qquad (a',a,b,N').
$$
En las dos primeras franjas de anchuras $a',a$ la coordenada $z$ es menor que $D+a$ y que $D$, respectivamente. En el resto usamos la proyección de §2 trasladada en $x$. Esto prueba la inserción de $N$. La última transición conserva los cortes del comienzo. Sobre $Q$, la diferencia de cortes se vuelve $b+a_{N'}-a_N$ si $a_N,a_{N'}$ son los valores de cortes correspondientes. Está en $[0,b]$ por la variante invertida. Los centros anteriores se mantienen sueltos en todas estas listas por la hipótesis de ternas.

Cada paso agrega la losa de la escalera y traslada lo anterior en el espesor del centro. La serie y la pureza siguen de [la raíz, §6](../../RESULTADO.md). Así se demuestra el teorema. $\square$

[Revisión independiente](REVISION_CUATRO_SIN_COMPONENTES.md). Quedaron explícitos el rango, la simplicidad y el uso de cortes extremos.
