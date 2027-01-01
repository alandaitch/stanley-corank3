# Sitios de dos colores con un centro activo y pesos desde el mayor de la base

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Tomamos el marco de [Emparejamientos de centros](MATCHING_EXTERIORES.md). En un matroide simple de rango tres hay dos clases no vacías $B,C$ de tamaños $b,c$ y pesos respectivos $\beta\ge\gamma$ y centros $a_1,\ldots,a_N$ de pesos propios, todos enteros positivos. Las rectas de al menos cuatro puntos están en $C$. No hay ternas de tres centros. Una terna con dos centros da una arista entre ellos marcada por el color de su tercer punto. El grafo de centros podrá ser arbitrario.

Ordenamos los centros por peso no decreciente salvo el último, de peso libre. Para cada centro $a_i$ sean $s_i$ el número de ternas $a_iBC$ y $u_{iB},u_{iC}$ los números de ternas $a_iBB,a_iCC$. Sean
$$
 F_i=\{a_j:j<i,\ a_ja_i\text{ es arista}\},\qquad
 H=\min_i\min\{b-s_i-2u_{iB},\ c-s_i-2u_{iC}\}.
$$
Así $H$ mide las sueltas de cada color disponibles fuera de las parejas ordinarias, **incluidas** las letras que se van a usar para las aristas.

Asignamos cada centro $a_i$ con $i<N$ a izquierda o derecha según estas reglas.

- Si $s_{i+1}>s_i$, a izquierda.
- Si $s_{i+1}<s_i$, a derecha.
- En caso de igualdad a cualquiera de los lados.

El último centro puede asignarse a cualquier lado. En cada lado coloreamos los centros de modo que los miembros de cada $F_i$ situados en ese lado tengan colores distintos. Usamos $m_-$ colores a izquierda y $m_+$ a derecha, permitiendo colores vacíos. Para el enunciado principal ambos números son pares, con el cero permitido. Ponemos $m=m_-+m_+$.

**Teorema.** Si $m\le H$ y los pesos de todos los centros salvo el último son al menos $\beta$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Hay una variante sin paridades ni lados prescritos. Si se puede colorear en conjunto con $1\le m\le H$ colores y $\min(b,c)-m\le1$, basta que los miembros de cada $F_i$ tengan colores distintos. Se mantiene la conclusión.

El número total de centros no interviene en la condición. Por ejemplo, si $h=\max_i |F_i|\ge1$ y $d$ es la máxima frecuencia en los conjuntos $F_i$, se puede tomar en cada lado el menor par mayor o igual que $1+d(h-1)$, pues el grafo que completa cada $F_i$ a una clique tiene grado a lo sumo $d(h-1)$. Si algún lado queda vacío no usa colores.

[Componentes futuras, §4](COMPONENTES_FUTURAS.md) ya permite una pareja pesada por grupo fijo con las parejas internas al grupo. [Sitios compartidos](SITIOS_COMPARTIDOS.md) usa coloraciones en una clase monocroma. Aquí se reservan sitios de dos letras de colores distintos. El centro que toma una letra de un sitio puede cambiar de color de marca entre filas y los puntos inferiores pueden cambiar de identidad. La misma pareja de pesos en un sitio se puede repetir aun en filas consecutivas. Las demás parejas ordinarias permanecen en una zona donde puede haber muchas parejas pesadas por fila, gobernada por [Exteriores con pesos propios](EXTERIORES_PESOS.md), en adelante EP. Al combinar estas reglas no hace falta que un centro alcance el peso de dos letras de la base.

## 2. Partición de la palabra

Ponemos $b_0=b-m$, $c_0=c-m$. Cada color de la coloración recibe un sitio con una $B$, una $C$ y los centros anteriores de ese color. Los sitios de la izquierda van antes del núcleo de $b_0,c_0$ letras inferiores y los de la derecha después. El orden físico de los sitios se conserva, pero su orden interno se elegirá en cada fila.

En la fila de $a_i$ se usa una pareja por cada $p\in F_i$, formada por $p$ y la letra del sitio que tiene el color de la marca. A lo sumo una de estas parejas se forma en cada sitio. Todas las otras letras del sitio quedan individuales. La desigualdad $m\le H$ garantiza que en el núcleo se pueden formar las $s_i$ parejas mixtas y las $u_{iB},u_{iC}$ puras. Estos son los bloques de rayos reales de la fila con sus pesos. La identidad de los puntos de $B,C$ no se fija de fila a fila. Basta que cada fila tenga las cantidades indicadas por las ternas y las letras de centro adecuadas en sus parejas.

Usamos la terminología de EP. Una ventana de longitud $W$ requiere para cada corte de la palabra vieja uno de la nueva con avance entre cero y $W$. En el paso de la fila $i$ a la siguiente, el nuevo centro incorporado a la palabra es $g=a_i$, de peso $W\ge\beta$. Por el orden elegido todos los centros ya incluidos pesan entre $\beta$ y $W$.

Si $b_0,c_0\ge1$ usamos en el núcleo las palabras de EP, §§3–4, abriendo las puras sobrantes. Si $s_{i+1}\le s_i$ sirven los avances locales en $[0,\beta]$ y si $s_{i+1}\ge s_i$ sirven los avances en $[-\beta,0]$. En el primer caso la inserción a derecha no desplaza el comienzo del núcleo. En el segundo la inserción a izquierda lo desplaza en $W$. Por tanto la regla de los lados asegura la ventana. Si uno de $b_0,c_0$ es cero, solo hay sueltas y parejas puras del mismo peso y se admiten ambos signos. También cuando $\min(b_0,c_0)=1$ se admiten ambos signos, como se verifica en §5. En esos casos podemos poner todos los sitios a la izquierda sin restricciones de paridad.

## 3. Una pareja por sitio

Para un sitio no afectado por la inserción, si $g$ se agrega a su derecha medimos distancias desde su extremo izquierdo, cuyo comienzo global permanece fijo. Si $g$ se agrega a su izquierda invertimos las dos palabras y usamos el extremo derecho, que conserva su distancia al final. Un avance $v$ se reemplaza por $W-v$ al invertir. Si $g$ entra en el propio sitio, cualquiera de sus extremos sirve para comparar en el sentido correspondiente.

En esa orientación, basta poner la pareja de destino junto al extremo utilizado, siempre que la primera parte antigua desde ese extremo pese al menos lo que la letra inferior de la pareja. En efecto, si el centro emparejado pesa $P$ y la marca pesa $u$, la zona prohibida es el intervalo abierto $(0,P+u-W)$ en coordenadas locales, contenido en $(0,u)$. Los demás bloques pesan a lo sumo $W$. La masa del sitio se conserva o aumenta en $W$, de modo que cada corte viejo tiene un testigo dentro del sitio mismo. Es el argumento de [Componentes futuras, §2](COMPONENTES_FUTURAS.md) en el sentido de inserción.

Usamos esta regla manteniendo las siguientes elecciones.

1. Sin centros presentes usamos $BC$ o $CB$ libremente. Ambos extremos pesan al menos $\gamma$ y uno pesa $\beta$.
2. Con al menos dos centros presentes hacemos que ambos extremos pesen al menos $\beta$. Con pareja en destino se pone en el extremo indicado para la comparación y se deja otro centro al opuesto. Sin pareja bastan dos centros en los extremos. Si $g$ no entra en este sitio ya había al menos dos centros en el origen. Si entra en él, se puede escoger el extremo que pesaba al menos $\beta$ antes de incorporarlo.
3. Con un solo centro $p$ y sin pareja se ponen $B,p$ en los extremos. Con la pareja de $p$ y $C$ se usa el extremo indicado y se pone $B$ en el otro. Se dispone así en ambos casos de dos extremos de peso al menos $\beta$ para la fila siguiente.
4. Con un solo centro $p$ y pareja de $p$ con $B$, queda la $C$ al otro extremo. Si $p=g$ elegimos el extremo que antes tenía la $B$. Si $p$ ya estaba y en la fila anterior no llevaba la $B$ se dispone de ambos extremos de masa suficiente por 3. Si ya llevaba la $B$, **se repite el orden idéntico**. En este último caso $g$ está en otro sitio y todos los cortes se desplazan o bien en cero o bien en $W$, aunque el extremo favorable haya cambiado de lado.

Estas elecciones son compatibles por inducción. En particular, al abandonar la última situación de 4 con una nueva pareja de marca $C$ solo se necesita masa $\gamma$, y si entra un segundo centro en el mismo sitio se puede elegir el extremo de la pareja antigua. No se supuso un testigo individual de peso $\beta$ cuando precisamente faltaba. La comparación en el núcleo y en cada sitio prueba todas las ventanas entre centros.

## 4. Entrada si $b_0,c_0\ge2$

Hay que realizar también la entrada desde las filas de $B$. Escribimos $L=[BB]$, $S=[CC]$, $X=[BC]$. Por EP, §5, basta una última palabra inferior $R$ de $b-1,c$ letras con su índice $k$ de mixtas, $0\le k\le\min(b-1,c)$, los máximos de puras y, si $k>0$ y hay una $C$ suelta, contacto de ésta con una $X$. Debe llegar a la primera palabra superior con avances de cero a $\beta$. La primera fila no tiene centros presentes. Su núcleo es la palabra de EP correspondiente a $s_1$.

Agrupamos los sitios de cada lado de dos en dos. Ponemos $BCBC$ arriba en cada par de sitios. La parte inferior correspondiente puede ser $XX$ o $LS$. Con todas las puras inferiores abiertas, los cortes de $XX$ están presentes arriba, y desde $BBCC$ los tres avances internos pueden ser $0,\gamma,0$. También se pueden usar avances en $[-\beta,0]$ desde ambos, pues desde $BBCC$ sirven $0,\gamma-\beta,0$. Por tanto, sirven a izquierda y derecha del núcleo, con ventaja inicial cero o $\beta$, respectivamente.

Ponemos $q=\min(b_0-1,c_0)\ge1$. Si $k=0$ tomamos $k_0=0$. Si $k>0$ y $q\ge2$ elegimos $k_0$ positivo de igual paridad que $k$ con $k_0\le q$ y $0\le k-k_0\le m$. Existe porque $k\le m+q$ y $m$ es par. Si $q=1$ tomamos $k_0=1$ para $k$ impar y cero para $k$ par. En todos esos casos distribuimos $(k-k_0)/2$ paquetes $XX$ y los demás $LS$ debajo de los pares de sitios. En el núcleo usamos el lema de entrada de EP, §4, con $b_0,c_0,k_0$. Las capacidades se suman pues todos los paquetes exteriores tienen saldo par de cada color fuera de las mixtas.

Solo queda asegurar el contacto si $q=1$, $k>0$ par y $c_0$ impar. En este caso $b_0=2$ y hay al menos un paquete $XX$. Cambiamos uno a $BXC$ y ahora tomamos $k_0=1$. Los cortes de $BXC$ son cortes de $BCBC$. Fuera del núcleo hay una suelta de cada color, con la $C$ junto a una $X$. En el núcleo inferior queda una $B$ y $c_0$ letras $C$ antes de tomar la mixta. Tras tomarla, ambos saldos son pares. Así se mantienen los dos máximos y la cantidad total de mixtas.

## 5. Entrada con núcleo pequeño

Ahora $\min(b_0,c_0)\le1$. Se ponen todos los sitios antes del núcleo. Esto justifica también la variante del enunciado. Usaremos filas de sitios sin centros de la forma $BC$ o $CB$ con cortes internos libres. Donde aparezcan en el origen $X$ o $LS$ bajo uno o dos sitios $BC$, valen las comparaciones del §4. Las potencias puras del origen se agrupan en el máximo de parejas que admiten, y las del destino en la cantidad indicada por su perfil.

### Si $b_0=1$

Las dos formas posibles del núcleo por índice son $B C^{c_0}$ y $X C^{c_0-1}$, omitiendo exponentes negativos. Entre ambas se admiten los dos signos. El primer corte tras $B$ usa el origen de $X$ o su final, con avances $-\beta,\gamma$. Los demás coinciden en las letras abiertas y se redondean al comienzo o al fin si se cierra una pura.

Con $r=m-k\ge0$, escribimos debajo de los sitios $(LS)^{\lfloor r/2\rfloor}$ y $X^k$ en ese orden, dejando un sitio pendiente si $r$ es impar. Si $r$ es par, el núcleo inferior es $C^{c_0}$. Para $r$ impar dejamos al final de $R$, después de los $X$, la lista $B C^{c_0+1}$ debajo de un sitio $BC$ y del núcleo. Se comparan primero $B,C$ consigo mismas y sigue en ambos casos la comparación de $C^{c_0}$ con el núcleo. Tras la $j$-ésima $C$ se usa la posición de masa $\beta+j\gamma$ o el corte anterior a distancia $\gamma$ si se cerró una pura. Esta verificación con todas las puras inferiores abiertas permite que se emparejen entre sí dos $C$ del sitio y del núcleo.

Si $r$ es impar, $c_0$ par y $k>0$, hacemos una modificación para el contacto. Escribimos $BC$ debajo del sitio pendiente **antes** de $X^k$, quedando detrás de las mixtas el núcleo inferior $C^{c_0}$. Hay una suelta de cada color, la $C$ toca una $X$ y el núcleo ahora tiene saldo par.

### Si $c_0=1$ y $b_0\ge2$

Los núcleos $C B^{b_0}$ y $X B^{b_0-1}$ admiten ambos signos por la misma comprobación, intercambiando el papel de las dos letras.

Si $k=m+1$, ponemos una $X$ bajo cada sitio $BC$ y el núcleo inferior $X B^{b_0-2}$. Sus cortes tras $X B^i$ alcanzan $C B^{i+1}$ o $X B^i$ en el núcleo superior, o el corte siguiente si se cerró una pareja.

Para $k\le m$ ponemos $r=m-k$ y colocamos abajo $(LS)^{\lfloor r/2\rfloor}X^k$ bajo los sitios correspondientes. Si $r$ es par completamos con $C B^{b_0-1}$ debajo del núcleo. La primera $C$ toca una $X$ si $k>0$. Conservamos los cortes en la primera forma del núcleo superior y en la segunda llegamos desde la primera $C$ a $X$, y desde $C B^i$ con $i\ge1$ a $X B^{i-1}$, usando el corte siguiente si se cerró una pura.

Si $r$ es impar completamos abajo con $S B^{b_0}$ y arriba con el sitio $CB$ seguido del núcleo. Desde $C$ se llega a $C$ y desde $CC$ a $CB$ con avance $\beta-\gamma$. Tras $CC B^i$ con $i\ge1$ se llega en la primera forma a $CB\,C B^{i-1}$. En la segunda se llega a $CB\,X$ para $i=1$ y a $CB\,X B^{i-2}$ para $i\ge2$. Los cortes a igual masa que caen en una pareja de $B$ se redondean a su final. No queda una $C$ suelta.

### Si $b_0=0$

Hay $m=b\ge1$ sitios y $k\le m-1$. Ponemos $r=m-1-k$ y comenzamos abajo por $(LS)^{\lfloor r/2\rfloor} X^k$ bajo los sitios correspondientes. Si $r$ es par completamos con $C^{c_0+1}$ debajo de un sitio $BC$ seguido del núcleo $C^{c_0}$. Si $r$ es impar ponemos abajo $B C^{c_0+2}$, lo que añade al principio de esta parte final un sitio $BC$ que se compara consigo mismo. Tras la $j$-ésima $C$ del tramo $C^{c_0+1}$ se alcanza la masa $\beta+(j-1)\gamma$ en el destino o el corte siguiente si se cerró una pura. Los avances son $\beta-\gamma$ o $\beta$.

Si $r$ es impar, $c_0$ impar y $k>0$, para conservar el contacto colocamos el sitio adicional $BC$ antes de $X^k$ en ambas listas, usando arriba los sitios correspondientes a las mixtas. El saldo inferior tras las mixtas queda $C^{c_0+1}$ de tamaño par. La suelta anterior a las mixtas toca una de ellas.

### Si $c_0=0$ y $b_0\ge2$

Ponemos $r=m-k$ y el comienzo inferior $(LS)^{\lfloor r/2\rfloor} X^k$. Con $r$ par se completa con $B^{b_0-1}$ bajo $B^{b_0}$. Con $r$ impar usamos $C B^{b_0}$ bajo el sitio $CB$ seguido del núcleo $B^{b_0}$. La suelta de $C$ toca una mixta si $k>0$. En cada comparación se puede conservar la masa al abrir las puras del destino, o pasar al corte siguiente al cerrarlas.

En las cuatro ramas se han usado exactamente $b-1,c$ letras en el origen, $k$ mixtas y las máximas puras. Cuando la lista superior no tiene núcleo, las comparaciones terminan al acabar los sitios. Con los contactos verificados, el descenso y la proyección de EP, §5, funcionan sin cambio y dan la entrada desde las clases inferiores. El argumento de serie y pureza de esa referencia con las filas de centros de §§2–3 concluye la prueba. $\square$

[Revisión independiente](REVISION_SITIOS_BICOLORES.md). [Control](rev_sitios_bicolores.py) y [registro](rev_sitios_bicolores.log).
