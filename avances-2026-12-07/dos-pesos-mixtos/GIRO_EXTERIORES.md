# Giro con piezas exteriores y un primer piso libre

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Clases y criterio

Sean $U,V,Q$ tres clases no vacías de $m,n,d$ puntos de un matroide simple de rango tres. Sus pesos respectivos son $a,b,A$, enteros positivos con $a\le b$. Toda recta de al menos tres puntos que toca más de una clase debe ser una terna con un punto de cada clase. No imponemos condiciones sobre las rectas internas de $Q$. Ponemos $D=ma+nb$ y $c=a+b$.

Para una clase $X$ de rango tres usamos los datos de [D′](../../continuacion-2026-11-27/informe.md). Sean $K_X$ el tamaño de una recta máxima y $k_X=|X|-K_X$. Excluimos esa recta al definir
$$
 R_i(X)=\sum_{F\text{ secundaria}}\max(0,|F|-1-i).
$$
El índice $i$ empieza en uno. Usamos cero si supera todos los tamaños pertinentes.

**Teorema.** Cada una de las siguientes condiciones basta para que la serie del dual de la expansión se realice por un ideal puro en tres variables.

1. $V$ tiene rango tres y $R_1(V)<k_V$.
2. En $U$ se tiene rango menor que tres o $R_{\lceil b/a\rceil}(U)\ge k_U$. Además en $V$ se tiene rango menor que tres o $R_1(V)\ge k_V$.

Se deduce que si $U$ es colineal o cumple su condición del punto 2, se admite **cualquier** restricción en $V$. El peso $A$ no interviene en estas condiciones.

En ambas pruebas usamos la composición $P$ de $D$ con $\min(m,n)$ parejas de masa $c$ y todas las demás letras individuales, en un orden conveniente. Basta construir para $T=U\cup V$ un ideal puro cuya proyección en $(z,y)$ quepa en $E(P)$. Esta escalera es la unión de los rectángulos $[0,t)\times[0,D-t)$ sobre los cortes $t$ de $P$. La [prueba de las columnas anidadas](GIRO_DOS_RECTAS.md#3-las-ternas-arcoíris) agrega entonces $Q$ con cualquier número admisible de ternas arcoíris.

## 2. Una pila con el primer piso libre

Suponemos $R_1(V)<k_V$ y escribimos $K=K_V$, $k=k_V$. Construimos composiciones unitarias de masas $n-s$ para $1\le s\le n$ en la [pila intercalada](PILA_ARCOIRIS.md#2-la-pila-de-la-base). En $s=1$ ponemos solo unidades. En los pisos $s>k$ usamos la parte única $n-s$, con lista vacía al llegar a cero.

En $2\le s\le k$ usamos el tablero de D′ con $k-1$ pisos y $K$ filas de longitud máxima $k-1$. Si $R_1=0$, todas las partes son unidades. En otro caso basta una cadena con las etiquetas positivas
$$
 R_1(V),R_2(V),\ldots,R_J(V),
$$
donde $J$ es el máximo de $|F|-2$ en las rectas secundarias. Son estrictamente decrecientes porque cada nivel positivo supera al siguiente en la cantidad de rectas que aún contribuyen. Todas son a lo sumo $k-1$. Las $J+1$ filas necesarias caben en las $K$ filas máximas, pues $J\le K-2$. En el piso local $s-1$ la parte de la cadena mide uno más el número de etiquetas que llegan a $s-1$. Si ninguna llega, solo se usan unidades. Las demás partes completan la masa $n-s$ con unidades. Siempre hay al menos dos partes porque la mayor mide a lo sumo $K-1$.

Los pisos $s\ge2$ forman escaleras anidadas por las reglas de D′. En $s=k+1$ se pasa a la parte única y a partir de ahí la escalera es vacía. El primer piso de unidades admite cualquier composición en $s=2$. Si $k=1$, no hay pisos intermedios y la construcción también sirve.

La cuenta de D′ sigue siendo exacta para la clase original de $n$ puntos. En los primeros $k$ pisos cada tamaño al menos $i+1$ aparece en total $R_i$ veces, contando todas las partes que alcanzan ese tamaño. La masa total de esos pisos sigue siendo $\sum_{s=1}^k(n-s)$. Por diferencia se recuperan las multiplicidades de las partes de cada tamaño, incluidas las unidades. La [fórmula de serie de D′, §4](../../continuacion-2026-11-27/informe.md) suma las contribuciones de las partes con exponentes independientes del piso. Los términos que solo dependen del piso no cambian. No hace falta que exista una geometría sobre $n-1$ puntos con las mismas rectas largas.

Multiplicamos las partes por $b$. En la primera composición intercalamos las letras de $U$ de modo que cada pareja completa quede escrita $a,b$. Si $m\ge n$, usamos $n-1$ parejas y después las $m-n+1$ letras de peso $a$. En $P$ ponemos $n$ parejas seguidas de las $m-n$ letras restantes. Si $m<n$, usamos $m$ parejas y después las $n-1-m$ letras de peso $b$. En $P$ se añade una letra $b$ al final tras fusionar las parejas. Cada corte de la primera composición tiene un corte de $P$ a distancia entre cero y $b$ hacia adelante. En las parejas basta el extremo de la pareja. En las letras sobrantes de peso $a$ se suma $b$. Esto prueba la inclusión de esa escalera en $E(P)$.

En todos los pisos restantes agregamos las letras de $U$ al final de la lista. El primer piso admite el segundo porque todo salto suyo mide a lo sumo $b$. Después los cortes intermedios heredan los de D′, con desplazamiento cero o $b$. El paso a una parte única de $V$ conserva el extremo total de esa clase con desplazamiento $b$. Las letras de $U$ también llevan ese desplazamiento. Se puede aplicar la prueba de [PILA_ARCOIRIS, §2](PILA_ARCOIRIS.md#2-la-pila-de-la-base).

## 3. Una cara estrecha de D′

Sea $X$ de rango tres, con $t$ puntos y peso común $w$. Si $R_j(X)\ge k_X$ para $j\ge1$, podemos orientar el ideal dilatado de D′ para que todo punto cumpla
$$
 (y+1)+(z+1)\le (t-1-j)w.
 \tag{1}
$$
En la primera ronda todas las ofertas son $k_X$ porque las $K_X$ filas mayores alcanzan para todos los niveles y el retiro adicional. Los primeros $j$ pagos son $k_X$. Por ello la primera cadena conserva una parte de tamaño al menos $1+j$ en todos los pisos. La colocamos al principio de cada composición. El orden se conserva bajo las reglas de D′ y la parte nunca se convierte en unidad.

Usamos $z$ para los pisos y $y$ para la altura de la escalera. En el piso unitario $s$ la altura es a lo sumo $t-s-(1+j)$. Tras la dilatación, $z+1\le sw$ e $y+1\le(t-s-1-j)w$. Esto da (1). También se puede intercambiar $y,z$.

Bajo las hipótesis del punto 2, orientamos las piezas internas $G_U,G_V$ para satisfacer
$$
 (y+1)+(z+1)\le ma-c\quad\text{en }G_U,\qquad
 (y+1)+(z+1)\le nb-c\quad\text{en }G_V.
 \tag{2}
$$
En efecto, $(1+\lceil b/a\rceil)a\ge c$ y $2b\ge c$. Las piezas de rango menor son vacías. Un punto que satisfaga la cota $D-c$ después de los traslados tiene proyección en cualquier escalera de masa $D$ con partes de tamaño a lo sumo $c$. El intervalo $[z+1,D-y-1]$ tiene longitud al menos $c$ y contiene un corte.

## 4. Giro con las dos piezas

Recordamos la cuadrícula de [GIRO_DOS_RECTAS, §2](GIRO_DOS_RECTAS.md#2-una-cara-con-el-corte-en-la-posición-adecuada). En $ia\le z<(i+1)a$, $jb\le y<(j+1)b$, con $0\le i<m$, $0\le j<n$, usamos
$$
 0\le x<(m-1-i)a+(n-1-j)b.
$$
Añadimos $G_U+nb\,e_y$ y $G_V+ma\,e_z$. Se obtiene el ideal de dos clases sin ternas mixtas por [SERIE](SERIE.md).

Supongamos primero $a\le nb$ y $b\le ma$. Elegimos el orden de $P$ con la primera parte de masa al menos $b$ y la última de masa al menos $a$. Si sobran letras de $a$, van al final. Si sobran letras de $b$, van al principio. Hay un corte en $[ma-a,ma+b]$. Si está en $[ma-a,ma]$ ponemos $L=(m-1)a$ y hacemos en toda la región $z\ge L$ el giro
$$
 (x,y,L+z')\longmapsto(x,z',L+y).
$$
Si el corte cae en la otra mitad, intercambiamos $U,a,m,z$ con $V,b,n,y$ e invertimos $P$. Aplicamos el mismo argumento al corte reflejado. Las cotas (2) son simétricas bajo este intercambio.

La pieza $G_U+nb\,e_y$ no entra en la región girada, pues (2) asegura $z<L$. La pieza $G_V+ma\,e_z$ entra entera. El giro conserva la suma $y+z$. Así ambas piezas siguen cumpliendo la cota global $D-c$ y caben en la proyección. La cuadrícula fija cabe bajo el corte elegido y la última franja girada bajo el penúltimo corte, como en la prueba citada.

Falta revisar la junta en $z=L$. Si $m=1$ no hay junta. Si $a\le nb$, la parte de la cuadrícula en la junta se cierra por el cálculo de GIRO_DOS_RECTAS. Para un punto de la pieza girada en esa junta, escribimos $v$ para su coordenada $z$ original antes del traslado. Ahora $y=a+v$. Por (2) se tiene $y<nb$. Si $i=\lfloor v/b\rfloor$, el grado unitario de $G_V$ da
$$
 x<(n-2-i)b.
$$
En $z=L-1$ la altura es
$$
 a+(n-1-\lfloor (a+v)/b\rfloor)b
 \ \ge\ (n-2-i)b,
$$
pues $\lfloor(a+v)/b\rfloor\le i+\lceil a/b\rceil$. Esto verifica el descenso. Dentro de la región girada se conserva el cierre por descensos internos. Las piezas y las cajas de la cuadrícula conservan sus esquinas maximales de grado $D-3$ porque se giran completas. El giro preserva la serie.

Queda el caso de masas extremas. Con los nombres originales y $a\le b$ solo puede ocurrir $b>ma$. Entonces $G_U$ es vacío por (2). Ponemos la coordenada de extensión $ma$ de la cuadrícula sobre $z$, la de extensión $nb$ sobre $x$ y la altura sobre $y$. Hay que orientar $G_V$ en estas coordenadas antes de trasladarlo por $ma\,e_z$. La construcción de dos clases admite cualquier orientación de la pieza por el grado unitario. La proyección de esa pieza sigue cumpliendo la cota $D-c$ por (2). En la cuadrícula se tiene $z<c$, $y<D-c$. Basta poner una pareja de masa $c$ al principio de $P$. Esto termina el segundo caso.

## 5. Límites

Tomar un ideal monocromo arbitrario en las piezas exteriores y usar solo el grado total no justifica el giro. Por ejemplo, con $m=n=5$, $a=4$, $b=5$ y el uniforme en $U$, la dilatación de su símplice de grado dos contiene $(x,y,z)=(0,11,3)$. Tras el traslado en $y$ por $25$, la proyección necesita un corte entre $4$ y $8$. Las cinco parejas de masa nueve no tienen tal corte. La parte persistente de §3 evita este problema en las clases indicadas.

La condición de §2 puede fallar en una clase densa. En el plano de Fano se tiene $K=3$, $k=4$, $R_1=6$. Una sola cadena con primera etiqueta seis no cabe en tres pisos. El giro de §4 requiere una condición adicional sobre la otra clase. No se concluye aquí para las tres geometrías internas arbitrarias.
## 6. Comprobación

Ejecutamos por la cola `python3 -B control_giro_exteriores.py`. Pasaron 48 ejemplos, con 1 366 068 monomios finales y 592 712 en las bases. Fueron 20 casos del primer piso libre, 20 giros directos, cuatro giros reflejados y cuatro casos de masas extremas. Doce giros tenían las dos piezas exteriores no vacías. Dos ejemplos incluyeron una red latina completa.

El control construye los ideales de la base y del sistema completo. Verifica cierre, pureza, serie por las rectas reales y las caras de proyección. Es una comprobación finita del procedimiento.

[Revisión independiente](REVISION_GIRO_EXTERIORES.md).
