# Tres puntos de pesos propios sobre una base de dos pesos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema asistido por cómputo

Sean $B,C$ clases no vacías, de tamaños $b,c$, con pesos $\beta\ge\gamma$. Agregamos tres puntos $a,d,f$, de pesos $\alpha,\delta,\varphi$, con
$$
 \delta\ge\alpha\ge\beta\ge\gamma>0,\qquad \varphi>0.
$$
Los pesos son enteros.

**Teorema.** En cualquier matroide simple de rango tres formado por esos puntos, con todas las rectas de cuatro o más puntos contenidas en $C$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Se permiten hasta cinco pesos distintos y todas las ternas. Los dos puntos $a,d$ pueden elegirse como los dos de mayor peso tras apartar $f$, siempre que los demás formen las dos clases indicadas. No hay cotas de tamaño ni en las razones de pesos. El cálculo verifica una tabla de **perfiles de cuatro filas**. No recorre los matroides ni los valores de los pesos.

Usamos la [pila virtual](TODOS_LOS_TIPOS.md) con la base de [Extremos](EXTREMOS_TIPOS.md). Las filas por orden de inserción son las de $B$, luego $a,d,f$, sobre la clase inicial $C$. Como en [Dos sobre dos](DOS_SOBRE_DOS.md), trabajamos con la última fila $R$ de $B$ y las filas superiores. Ahora son tres, que llamamos $P,Q,T$ respectivamente. Podemos asignar las letras dentro de cada clase por separado en cada fila. Las ternas con dos o tres puntos superiores sí determinan qué puntos superiores aparecen en cada pareja.

## 2. Cuatro palabras y unas sueltas obligatorias

Escribimos $L=[BB], S=[CC], X=[BC]$. Las letras superiores en las palabras se representan así.

- $A$ es una superior suelta. $Y,Z$ son una superior emparejada con una $B,C$ respectivamente.
- $Q$ contiene exactamente un símbolo $q\in\{A,Y,Z\}$, que corresponde a $a$.
- En $T$ están $a,d$. O bien forman $E=[ad]$, y necesariamente $q=A$, o bien hay un par de símbolos $r_1,r_2\in\{A,Y,Z\}$, el primero por $a$ y el segundo por $d$. Estos índices identifican la letra, sin fijar el orden de los dos símbolos en la palabra. Escribimos $r=E$ o $r=r_1r_2$.

Sea $x=(x_0,x_1,x_2,x_3)$ el número de $X$ en $R,P,Q,T$ respectivamente. Contamos las $Z$ aparte. Las últimas tres cuentas de $x$ vienen de los emparejamientos reales de las ternas con los puntos anteriores. La primera es el entero $k$ mínimo con $bk-\binom{k+1}2\ge\#BBC$ de [Dos sobre dos, §5](DOS_SOBRE_DOS.md). Tenemos $0\le k\le\min(b-1,c)$. La propiedad requerida de $R$ fuera de las $X$ es que se puedan emparejar por adyacencia todas las letras de cada color salvo una por color a lo sumo. Si hay una $C$ suelta y $k>0$, debe tocar una $X$.

Para cada fila especificamos sus símbolos superiores y, además, un inventario de sueltas inferiores que han de reservarse.

| Fila | Letras de base antes de reservar | Símbolos superiores | Sueltas reservadas |
|---|---|---|---|
| $R$ | $b-1,c$ | ninguno | ninguna |
| $P$ | $b,c$ | ninguno | las de $q,r_1$ |
| $Q$ | $b,c$ | $q$ | las de $r_2$ |
| $T$ | $b,c$ | $r$ | ninguna |

En la última columna cada $Y$ reserva una suelta $B$, cada $Z$ una $C$. Los demás símbolos no reservan nada. Con $E$ no hay $r_1,r_2$ y se omiten sus reservas.

En efecto, si $\{a,d,v\}$ es una terna con $v$ de la base, en $P$ la letra $v$ no puede participar en una pareja, pues el par $\{a,v\}$ ya está usado. Ocurre lo mismo si $\{a,f,v\}$ es terna. De existir las dos reservas de $P$, corresponden a letras distintas por unicidad de la recta. Si $\{d,f,v\}$ es terna, se exige la suelta correspondiente en $Q$. Esta suelta no puede ser la pareja de $a$ en $Q$. Tampoco puede pertenecer a ninguna $X$ en esa fila. Estas observaciones permiten reservar incluso dos letras del mismo color sin perder los cupos reales.

En la fila $i$ llamamos $p_i$ al número de $B$ consumidas por símbolos superiores y reservas, agregando uno solo en $R$ por la letra ausente. Análogamente $z_i$ cuenta las $C$ consumidas sin ese agregado. Siempre $0\le p_i,z_i\le2$. Los mínimos son
$$
 b_0(x)=\max_i(x_i+p_i),\qquad c_0(x)=\max_i(x_i+z_i).
$$
Por lo anterior $b\ge b_0(x)$ y $c\ge c_0(x)$. En cada fila, tras los $x_i$ bloques $X$, las reservas y los símbolos superiores, agrupamos las letras restantes en tantos $L,S$ como quepan y dejamos los restos individuales. Al final se pueden abrir independientemente las puras sobrantes.

## 3. Comparación y excepción colineal

Para un corte contamos en su prefijo
$$
 (n,m,e)=(\text{total de letras},\ \text{letras fuera de } C,\ \text{letras superiores}).
$$
En particular $Y$ cuenta $(2,2,1)$, $Z$ cuenta $(2,1,1)$ y $E$ cuenta $(2,2,2)$. Por cada corte de la fila vieja, incluidas sus puras abiertas, exigimos un corte de la nueva con sus puras cerradas tal que
$$
 (\Delta n,\Delta m,\Delta e)\in\{0,1\}^3. \tag{1}
$$
Las diferencias se toman de nuevo menos viejo. El aumento de masa es
$$
 \gamma\Delta n+(\beta-\gamma)\Delta m+(\alpha-\beta)\Delta e
       +(\delta-\alpha)\Delta\mathbf1_d .
$$
Solo $T$ contiene a $d$. Su indicador de prefijo aumenta en cero o uno. En el primer paso tampoco hay superiores y en el segundo no hay $d$. Así los avances quedan entre cero y $\beta,\alpha,\delta$ respectivamente. Las aperturas reales de puras son válidas por monotonía en los dos extremos de cada comparación.

**Excepción.** Con $r=E$ y $x_3$ extremo entre $x_1,x_2,x_3$ se aplica directamente [Exteriores, §§3–4](EXTERIORES_PESOS.md). Ordenamos los tres centros para que el número de $X$ sea monótono y $f$ quede al final. Si ese número no crece, insertamos los centros anteriores en un bloque a la derecha de la palabra de base. Si no decrece, usamos la izquierda. En la segunda fila superior el bloque tiene una sola letra y en la última agrupa las dos, como pide la terna $\{a,d,f\}$. Los extremos de ese bloque sirven a los de la fila anterior y no hay cortes interiores. La entrada sirve para cualquier perfil inicial y cada paso solo necesita que el centro saliente pese al menos $\beta$. Se puede intercambiar $a,d$. No hay otra terna que contenga a dos de estos tres puntos. Esto justifica el caso aun si la restricción a ellos tiene rango dos.

En adelante usamos el orden $a,d,f$ y (1).

## 4. Reducción a cantidades pequeñas

Restamos $\min_i x_i$ de las cuatro cantidades y de $b,c$. Cada unidad se repone con un $X$ común al principio. Al menos una cuenta queda en cero. Mientras sea posible, hacemos un paso
$$
 x_i\longmapsto x'_i=\begin{cases}x_i-2&x_i\ge2,\\x_i&x_i<2,\end{cases}
 \qquad b\longmapsto b-2,\qquad c\longmapsto c-2.
$$
Se exige que cambie alguna cuenta y que $b-2\ge b_0(x'),c-2\ge c_0(x')$. Registramos la palabra binaria de cuatro cifras que vale uno donde se restó dos. Cada paso quita en cada fila dos letras de cada color, como $XX$ donde hay un uno y como $L,S$ donde hay un cero. Conserva la paridad de los restos y todas las reservas.

Si $\max_i x_i\ge5$ siempre se puede dar el paso. En efecto los términos sin cambio de cada máximo son a lo sumo tres y los demás bajan dos. Por tanto al acabar tenemos $0\le x_i\le4$. Llamamos $x$ desde ahora a este vector reducido. Quitamos por último pares puros comunes de cada color hasta dejar
$$
 b=b_0(x)+u_1,\quad c=c_0(x)+u_2,\qquad u_1,u_2\in\{0,1\}.
$$
No se habilita ningún paso que hubiera sido imposible antes. Estos son inventarios formales, incluso con $c=0$. Esas parejas puras se reponen al final. La propiedad de $R$ para comenzar la bajada solo se exige al concluir todas las reposiciones. No calculamos las frecuencias de la base en inventarios reducidos.

**Las listas que hay que revisar.** Los soportes de las palabras binarias registradas decrecen por inclusión, admitiendo repeticiones. Sean $h_i$ las cantidades de pasos que restaron dos en la fila $i$. Si hubo $H$ pasos, $\max h_i=H$. Alguna fila tiene $h_i=x_i=0$. Si $h_i<H$ entonces $x_i\le1$. Ordenamos los valores distintos de $h_i$ y los reemplazamos por $0,\ldots,l$ en ese orden, obteniendo $j_i$. Se tiene $l\le3$. Las palabras binarias distintas son precisamente
$$
 v^t_i=\mathbf1_{j_i\ge t},\qquad 1\le t\le l .
$$
Cada una tiene multiplicidad positiva arbitraria. Si no hubo pasos, $l=0$ y la lista es vacía.

El orden entre los números de mixtas originales es el de $x_i+2j_i$. En efecto si $j_i>j_r$, entonces $x_r\le1$ y la diferencia entre los números de pasos es al menos uno. Si ambos niveles coinciden basta comparar los restos. Las mixtas comunes no alteran ese orden. Esto permite reconocer la excepción del §3 antes del control finito.

## 5. Reposición de las palabras binarias

Para una palabra binaria donde los unos forman un intervalo damos una regla de borde.

- Si comienza en uno, va al principio de la pila de cuatro palabras. Cada uno se repone con $XX$, cada cero con $LS$.
- Si comienza en cero, va al final. Los ceros anteriores a los unos usan $LS$ y los posteriores $SL$. Los unos usan $XX$.

En el prefijo las ventajas iniciales en $(n,m)$ son $(0,0)$ y en el sufijo $(1,1)$. Así sirven las comparaciones de [Dos sobre dos, §3](DOS_SOBRE_DOS.md). Los tres pasos cambian en cero o uno en la coordenada $e$ del comienzo y la conservan durante el añadido. En $R$ los prefijos son mixtos y los sufijos son puros.

**Quedan cinco palabras.** Las volveremos a poner en un lugar interior indicado por una marca en cada fila. Las marcas pueden ser también cortes de borde. Para dos filas sucesivas exigimos que las diferencias entre sus marcas satisfagan (1). Denotamos por $d_i$ la diferencia en $m$ entre las marcas de la fila $i-1$ y la $i$, y por $n_i$ la correspondiente en $n$, para $i=1,2,3$. Las marcas son fronteras de bloques, sin partir ninguna pareja.

La tabla siguiente determina cuándo se puede insertar la misma cantidad de letras de cada color en las dos marcas. Las condiciones son suficientes. Se verifican por (1) sumando los bloques, con todas las puras del origen abiertas y las del destino cerradas.

| Origen | Destino | Condición en la marca |
|---|---|---|
| $XX$ | $XX$ | cualquiera |
| $XX$ | $LS$ | $d_i=0$ |
| $XX$ | $SL$ | $d_i=1$ |
| $LS$ | $XX$ | $d_i=1$ |
| $SL$ | $XX$ | $d_i=0$ |
| $LS$ | $LS$ | $d_i=n_i$ |
| $SL$ | $SL$ | $d_i=n_i$ |

Por ejemplo, en $LS$ abierto hacia $XX$ con $d_i=1$, tras cada $B$ usamos el inicio o el final de la primera $X$ según la diferencia de longitudes. En el tercer corte, tras $BBC$, se puede usar la primera o la segunda $X$. Los incrementos de número de letras y de letras fuera de $C$ quedan en cero o uno.

Por tanto las condiciones adicionales siguientes permiten insertar las cinco palabras indicadas.

| Palabras presentes | Requisito |
|---|---|
| $1010$ o $1011$ | $d_1\ne d_2$ |
| $0101$ o $1101$ | $d_2\ne d_3$ |
| $1001$ | $d_1\ne d_3$ y $d_2=n_2$ |

En las dos primeras líneas la fila entre dos unos usa $LS$ si la transición entrante tiene $d_i=0$, y $SL$ en otro caso. Una fila extrema con cero solo tiene una transición que atender. Para $1001$ se usa el mismo orden de las puras en las dos filas centrales. Todas las condiciones de las líneas aplicables se piden a la vez. Cada pieza agregada aumenta las cuatro marcas en $(4,2,0)$. Esto permite concatenar todas las copias, conservando las comparaciones.

Para los cortes de las palabras iniciales a ambos lados de la marca, basta la comprobación antes de insertar y (1) entre marcas. En efecto, un corte anterior estricto tiene longitud a lo sumo la de la marca vieja menos uno. Su testigo tiene longitud a lo sumo la de la marca nueva. Un corte posterior estricto admite su testigo a partir de la marca nueva por la misma cuenta. Las marcas mismas se sirven mutuamente en el sentido de la transición. Así no se pierde ninguna ventana.

**Contacto de la $C$ en $R$.** Si existe suelta, con $k$ reducido positivo se exige que toque una $X$. Si la lista incluye $0101$, exigimos además que siga tocando una $X$ al separar por la marca los bloques a sus dos lados. Esta es la única pieza interior que agrega puras a $R$. Las demás agregan $XX$, que no destruye el contacto. Si $R$ no tiene mixtas y hay suelta $C$, la ponemos primera y la marca inmediatamente después. En caso de agregar $XX$ en el interior ponemos esas copias antes de las puras añadidas allí. Al agregar mixtas solo por delante, la suelta inicialmente primera queda junto a ellas. Los sufijos no alteran la condición.

## 6. Tabla finita

El [programa adjunto](control_tres_sobre_dos.py) recorre los casos siguientes.

1. Los 28 pares de datos $q,r$ del §2. Los $x$ de cuatro cifras entre cero y cuatro con algún cero. Los dos sobrantes $u_1,u_2$ del §4, descartando los casos en que todavía se puede dar un paso.
2. Las listas $j$ de cuatro cifras con valores distintos exactamente $0,\ldots,l$, con $j_i=x_i=0$ para algún $i$ y $x_i\le1$ cuando $j_i<l$. Se separa la excepción de §3 y se obtienen las palabras binarias distintas del §4.
3. Se intentan las cuatro palabras del núcleo con las marcas de §5. Si no se consigue, se devuelve **una copia** de alguna palabra binaria presente, antes de ordenar el núcleo. Se busca entonces sobre este inventario mayor, manteniendo todas las exigencias sobre las marcas, aunque la copia devuelta pueda ser la única de su tipo. Las demás reposiciones no cambian.

La prueba solo usa los éxitos. Cada resultado se comprueba por las letras en los bloques, los tres recuentos de prefijos, el contacto de $C$ y los requisitos entre marcas. La longitud de cada núcleo que se comprueba es acotada aun en el último intento, pues como máximo se agregan dos letras de cada color a los residuos del §4. Las aperturas puras se eligen tras restituir todas las piezas. No hace falta mantener las identidades de las letras ordinarias de fila a fila.

El [registro](control_tres_sobre_dos.log) da 7130 núcleos y 143 054 listas. De ellas 3448 cumplen la excepción colineal. Se obtuvieron testigos directos en 139 023 listas y fue suficiente devolver una copia en las otras 583. El programa prueba por separado 128 cortes de la tabla local. Se ejecuta con Python 3.10 o posterior.

Un primer ensayo imponía mantener el contacto de la suelta incluso al intercalar puras en $R$ cuando figuraba $1101$ sin $0101$. Daba 590 segundas búsquedas. Como $1101$ inserta mixtas en $R$, retiramos esa exigencia innecesaria y obtuvimos las mismas 583 que en el control independiente. El ensayo más restrictivo también daba testigos en todas las listas.

Con la entrada a $R$ obtenida, la bajada y las capacidades de la base de $B$ valen por [Dos sobre dos, §5](DOS_SOBRE_DOS.md). La primera fila de $B$ recibe la base de $C$ por el argumento de proyección de [Extremos](EXTREMOS_TIPOS.md), incluso en rango bajo. Las tres filas superiores realizan los emparejamientos reales por tipos, asignando a cada símbolo el punto superior correspondiente. El peso de $f$ solo entra en el espesor final. Cada terna exterior a $C$ se descuenta con sus tres pesos por la [pila virtual](TODOS_LOS_TIPOS.md). Esto prueba el teorema. $\square$

[Revisión independiente](REVISION_TRES_SOBRE_DOS.md) con [otra implementación](rev_tres_sobre_dos.py) y su [registro](rev_tres_sobre_dos.log). La [segunda revisión](REVISION_TRES_SOBRE_DOS_B.md) coteja la reducción y las reposiciones sin cota e incluye un [recuento por inclusión y exclusión](rev_tres_sobre_dos_b.py) y su [registro](rev_tres_sobre_dos_b.log).
