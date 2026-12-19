# Ternas arcoíris sobre dos rectas de pesos arbitrarios

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

En un matroide simple de rango tres con pesos, sean $U,V,Q$ tres clases no vacías de $m,n,d$ puntos y pesos enteros positivos $a,b,A$. No se exige ningún orden de estos pesos. Sean $U$ y $V$ colineales por separado. Esto incluye clases de uno o dos puntos. Se admite cualquier restricción sobre $Q$. Pedimos que toda recta de al menos tres puntos que toca más de una clase sea una terna con un punto de cada una.

**Teorema.** La serie del dual de la expansión se realiza por un ideal puro en tres variables. En particular se admiten tres rectas de igual tamaño con todas las ternas de un cuadrado latino, para cualquier elección de los pesos.

El caso en que una de las clases colineales aporta un punto también queda cubierto por la misma construcción. Los dos pesos de las rectas no necesitan dividirse entre sí. La tercera clase puede tener el peso menor.

## 2. Una cara con el corte en la posición adecuada

Escribimos $D=ma+nb$ y $c=a+b$. Para una composición $P$ de $D$ llamamos cortes a las sumas parciales, incluidos $0,D$. La escalera $E(P)$ en coordenadas $(z,y)$ contiene el rectángulo $[0,l)\times[0,D-l)$ por cada corte $l$. Es la unión de esos rectángulos.

**Lema.** Supongamos $a\le nb$ y $b\le ma$. Si la primera parte de $P$ es de masa al menos $b$, la última de masa al menos $a$ y ninguna supera $c$, existe un ideal puro de grado $D-3$ para $T=U\cup V$ cuya proyección en $(z,y)$ está contenida en $E(P)$. Usamos el ideal vacío si $m=n=1$.

En efecto, hay un corte en
$$
 [ma-a,ma+b].
$$
El intervalo tiene longitud $c$ y esa es la mayor separación permitida entre dos cortes consecutivos. Si el corte está en $[ma-a,ma]$ hacemos la construcción que sigue. En el otro caso, se intercambian $a,m,z$ con $b,n,y$ y se invierte la composición. Entonces el corte reflejado queda en $[nb-b,nb]$. La escalera reflejada intercambia las dos coordenadas y las condiciones sobre las partes se conservan con sus nuevos nombres.

En la cuadrícula usual de dos pesos usamos $x$ como altura. Para $0\le i<m$ y $0\le j<n$ ponemos
$$
 ia\le z<(i+1)a,\qquad jb\le y<(j+1)b,\qquad
 0\le x<(m-1-i)a+(n-1-j)b.
$$
Las dos piezas exteriores son vacías por colinealidad. La cuadrícula tiene la serie buscada por [SERIE](SERIE.md). Cada celda de altura positiva es una caja cuya esquina superior tiene grado $D-3$.

Dejamos fijas las columnas con $i<m-1$. En la última, con $L=(m-1)a$, hacemos el cambio
$$
 (x,y,L+z')\longmapsto (x,z',L+y).
$$
Es el intercambio de las dos coordenadas locales de la franja. Las dos regiones siguen separadas por $z=L$. El cambio conserva grados y la serie. En la franja, las alturas nuevas son
$$
 0\le y<a,\quad L+jb\le z<L+(j+1)b,\quad 0\le x<(n-1-j)b.
$$
Cada región está cerrada por descensos internos. Si $m>1$, en $z=L-1$ y $0\le y<a$ la altura anterior es
$$
 a+(n-1-\lfloor y/b\rfloor)b\ \ge\ (n-1)b
$$
porque $y<a\le nb$ y $\lfloor y/b\rfloor b<a$. Esto verifica el descenso en la junta. Para $m=1$ no hay junta. Cada caja de altura positiva conserva su esquina de grado $D-3$. Así se obtiene un ideal puro o el vacío en rango menor.

La región fija tiene $z<L$ e $y<nb$. Cabe bajo el corte elegido entre $L$ y $ma$. La franja nueva cumple $y<a$ y $z<L+(n-1)b=D-c$. Cabe bajo el penúltimo corte porque la última parte de $P$ está entre $a$ y $c$. Esto prueba el lema.

**Caso de masas desiguales.** Si $\min(ma,nb)\le c$ y una de las partes extremas de $P$ es $c$, se llega a la misma conclusión sin las hipótesis del lema. En la cuadrícula inicial orientamos la coordenada de extensión menor sobre $z$ y ponemos la altura sobre $y$. La proyección tiene $z<c$ e $y<D-c$. Basta el primer corte $c$. Si la parte $c$ está al final se intercambian $z,y$. Este caso cubre en particular $a>nb$ o $b>ma$ cuando se dispone de la parte extrema indicada.

## 3. Las ternas arcoíris

Sea $R$ su cantidad total y $k=\min(m,n)$. Por cada punto de $Q$ las ternas inducen un emparejamiento entre $U$ y $V$. Por tanto $R\le dk$. Tomamos $0\le r_1\le\cdots\le r_d\le k$ con suma $R$. Basta usar ceros, a lo sumo un resto y copias de $k$.

Supongamos $R>0$. Preparamos una composición $P$ con $r_d$ partes de masa $c$, $m-r_d$ de masa $a$ y $n-r_d$ de masa $b$. Cada parte $c$ representa una pareja mixta. Podemos ordenar $P$ con la primera parte de masa al menos $b$, la última de masa al menos $a$ y alguna parte extrema de masa $c$. Si hay una letra $a$ libre ponemos $c$ al principio y $a$ al final. Si solo quedan libres letras $b$ ponemos $b$ al principio y $c$ al final. Sin letras libres todas las partes son $c$.

Por §2 existe una base $G_T$ con proyección en $E(P)$. Para cada columna $i$ de $Q$ dejamos fusionadas las primeras $r_i$ parejas de $P$ y abrimos las demás en el mismo orden. Sean $P_i$ las composiciones resultantes. Cada corte de $P_{i+1}$ es corte de $P_i$. Por tanto $E(P_i)\supseteq E(P_{i+1})$, y $P_d=P$. Si $R=0$, usamos siempre las letras individuales de pesos $b$ seguidas por las de pesos $a$. El corte $nb$ recibe la cuadrícula inicial con $z<nb$, $y<ma$.

Aplicamos el [paso común de REDUCCION_PESOS, §2](REDUCCION_PESOS.md). La inclusión de escaleras implica la condición de transición incluso con descuento cero. La proyección de la base cumple la condición final. La cuenta por soportes solo requiere conservar $R$ porque todas las fusiones tienen pesos $a,b$. El argumento de cierre, pureza y serie de ese paso vale para cualquier $A\ge1$ una vez verificadas ambas condiciones. No usa la comparación entre $A$ y los pesos de $T$. Se obtiene el ideal puro de grado $D+dA-3$. Si $A$ es el peso mayor, también se conserva el invariante de proyección respecto de ese máximo.

## 4. Intentos y límites

Proyectar directamente la cuadrícula inicial con $z<ma$, $y<nb$ puede fallar. Para $m=n=5$, $a=4$, $b=5$ y las cinco parejas fusionadas, los cortes son múltiplos de $9$. La celda de $i=4$, $j=3$ llega a $z=19$, $y=19$ con altura positiva. Haría falta un corte entre $20$ y $25$. El giro de la última columna funciona con el corte $18$.

Tampoco se puede omitir la condición de masa en la prueba de la junta. Si $a>nb$, $m,n\ge2$, el giro de la última columna crearía puntos con $y=nb$ en $z=L$ y ninguno debajo en $z=L-1$. Por eso se usa la otra orientación de la cuadrícula en ese caso.

Si las dos clases inferiores tienen rango tres, aparecen dos piezas exteriores. La cota para la proyección de las dos regiones del giro no incluye esas piezas. Queda abierto extender este argumento a restricciones internas arbitrarias en dos o tres clases a la vez.

## 5. Comprobación

Ejecutamos por la cola `python3 -B control_giro_dos_rectas.py`. Se verificaron 59 ideales con 831 980 monomios finales y 207 363 monomios en las bases. Hubo 16 giros de la franja de peso $a$ y 15 de la de peso $b$. Otros 16 ejemplos usaron el caso de masas desiguales y 12 no tenían ternas arcoíris. Diez casos tenían red latina completa. En 19 el peso $A$ era estrictamente menor que los otros dos.

El control verifica cierre, pureza, serie por las rectas reales, proyección, transiciones y el invariante respecto de $A$. En el primer armado se intentó agregar dos ternas sobre el mismo par de dos clases unitarias. El control de pares lo rechazó. Se restringió el generador a $R\le mn$, como exige la geometría. El control finito complementa la prueba de §§2 y 3.

[Revisión independiente del giro](REVISION_GIRO_DOS_RECTAS.md).
