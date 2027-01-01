# Tres pesos en un triángulo de un plano proyectivo

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** En cualquier plano proyectivo finito de orden $q\ge2$, sean $p_1,p_2,p_3$ tres puntos no colineales. Para cualesquiera pesos enteros positivos $a_1,a_2,a_3$ en esos puntos y peso entero positivo común w en todos los demás, el vector h del dual es una O-sucesión pura.

No se exige representabilidad ni relación entre los cuatro pesos. La idea es hacer que cada una de las tres caras del ideal del complemento del triángulo quepa en la misma escalera. Dentro de la pila, una parte de tamaño q se divide en $(q-j,j)$. El corte interior se mueve una unidad hacia la izquierda por piso y puede desaparecer en cualquier momento. Eso permite ajustar el conteo de todos los tamaños a la vez.

## 1. Pegado en las tres coordenadas

Escribimos $Q=N-\{p_1,p_2,p_3\}$, $W=|Q|=q^2+q-2$. Primero tratamos el fondo unitario. Sea $H_X$ la serie del vector h del dual de X.

La contracción de un marcado restringida a Q tiene rango dos, con dos clases de tamaño $q-1$ en los lados del triángulo y $q-1$ de tamaño q en las otras direcciones. Ordenamos esas clases como
$$(q-1,\underbrace{q,\ldots,q}_{q-1},q-1).$$
Sus cortes son $L_i=iq-1$, $1\le i\le q$. Ponemos
$$B=\bigcup_{i=1}^{q}[0,W-L_i)\times[0,L_i).$$
Todos los intervalos se toman en enteros. Es una escalera pura de grado $W-2$ e invariante por intercambio de coordenadas, ya que $W-L_i=L_{q+1-i}$. Realiza la serie de esa contracción. En efecto, multiplicar su serie por $(1-y)^2$ da $1-\sum_g y^{W-g}+qy^W$, con g recorriendo las $q+1$ clases con multiplicidad. Es el numerador de rango dos, obtenido al restar los conjuntos contenidos en una clase y corregir el vacío.

La contracción de dos marcados restringida a Q tiene $q-1$ lazos en su lado y $m=W-q+1=q^2-1$ puntos no lazos de rango uno. La realiza el intervalo $I=[0,m)$. La contracción de los tres tiene rango cero y serie uno. Se tiene $B\subset I^2$.

**Criterio del cubo.** Basta construir un ideal puro G de grado $W-3$, con serie $H_Q$, cuyas tres caras coordenadas quepan en B.

En efecto, para $S\subseteq\{1,2,3\}$ escribimos $D_S=G,B,I,\{()\}$ según $|S|=0,1,2,3$, sobre las coordenadas no incluidas en S. Para el fondo w multiplicamos cada celda e de $D_S$ por bloques, reemplazándola por todos los $we+v$ con $0\le v_j<w$. Denotamos el resultado por $D_{S,w}$. Si $X_S$ es la contracción de los marcados de S restringida a Q, su rango es $3-|S|$. La serie de $D_{S,w}$ es $[w]_y^{3-|S|}H_{X_S}(y^w)$, la de la expansión uniforme de $X_S$ por w, por la [identidad de dilatación](ASINTOTICO.md). Para $|S|=3$ se mantiene la única celda sin coordenadas.

En la región de $\mathbb N^3$ con $x_i<a_i$ exactamente para $i\in S$, usamos todas las coordenadas bajas $0\le x_i<a_i$ y exigimos
$$(x_j-a_j)_{j\notin S}\in D_{S,w}.$$
La unión es un ideal de orden. Al cruzar hacia abajo una de las fronteras $x_i=a_i$ se usa la inclusión de la cara correspondiente, preservada por la dilatación. En la transición desde I al bloque central basta que la cara cero de I sea la celda sin coordenadas.

En todo bloque con $|S|\le2$ cada maximal interno tiene grado
$$\sum_{i\in S}(a_i-1)+\sum_{j\notin S}a_j+
w\big(W-\tbinom{|S|}{2}(q-1)\big)-(3-|S|).$$
Para $|S|=0,1$ esto da $wW+\sum a_i-3$. Para $|S|=2$ faltan $w(q-1)$ unidades. Por eso necesitamos que el extremo superior del intervalo dilatado esté en la cara de al menos una escalera contigua. Aquí ambas caras de B son exactamente I. El maximal de cada bloque con dos coordenadas bajas se puede aumentar en una de ellas, y lo mismo ocurre para el bloque central porque I no es vacío. Así todos los maximales de la unión tienen el grado requerido.

La serie es la correcta. En la fórmula
$$H_X(y)=\frac{y^n}{(1-y)^3}\sum_{A\ {\rm genera}\ X}(1/y-1)^{|A|}$$
para la expansión X de masa n, agrupamos por el conjunto S de marcados con alguna copia elegida. Una clase elegida aporta el factor $y^{-a_i}-1$. Las copias ordinarias elegidas deben generar la expansión uniforme de $X_S$. La contribución total de S es
$$
\left(\prod_{i\in S}[a_i]_y\right)
y^{\sum_{j\notin S}a_j}\,[w]_y^{3-|S|}H_{X_S}(y^w),
$$
precisamente la serie de su bloque. Esto prueba el criterio.

## 2. Una pila para Q

Usamos la [pila fina de RY, §2](../../avances-2026-11-29/rayos/RESULTADO.md). En el piso s la composición $\pi_s$ suma $W-s$. Un corte l coloca el rectángulo $[0,W-s-l)\times[0,l)$ en la coordenada $z=s-1$. Si todo corte del piso siguiente tiene un testigo igual o una unidad mayor en el anterior, la unión es un ideal puro de grado $W-3$.

Tomamos $k=q^2-3$ pisos. El tamaño final es $W-k=q+1$. Si $q=2$, Q consta de una recta de tres puntos y un punto exterior. Sirve el único piso $\pi_1=(1,1,1)$, con serie $1+2y$. Sus tres caras caben en B, que tiene cortes 1 y 3.

Sea ahora $q\ge3$. Escribimos $s=tq+j$, $0\le j\le q-1$, y $n_t=q-1-t$. Se usan sólo $1\le s\le k$. En particular el último bloque tiene $t=q-1$ y $0\le j\le q-3$. En las fórmulas una potencia denota repetición de partes. Se omiten las partes cero.

- Si $j=0$, tomamos $\pi_s=(q-1,q^{n_t},q-1)$.
- Si $j>0$, partimos de
$$
\pi_s=(q-1-j,\ j,\ (q-j,j)^{n_t},\ q-1-j).
$$
Aplicamos dos ajustes sólo en el bloque $t=0$. Fusionamos en una parte q cada uno de los primeros $d_j=j-[j=2]$ pares interiores $(q-j,j)$. Además, en $s=2$, partimos la segunda entrada j de la fórmula original en $(1,1)$.

La suma es $(n_t+2)q-2-j=W-s$. Siempre hay al menos dos partes. Para $j<q-1$ ambas puntas son positivas, y para $j=q-1$ queda el tramo inicial de masa $q-1$ y al menos un par interior, posiblemente fusionado.

**Ventanas.** Dentro de un bloque quedan fijos los cortes al final de los tramos de tamaños $q-1,q,\dots,q$ anteriores a la punta derecha, siempre que sean propios. Cada corte interior de esos tramos es su extremo derecho menos j. Al pasar de cero a uno usa ese extremo como testigo. En los pasos siguientes usa su posición anterior, una unidad mayor. Los $d_j$ no decrecen, así que un corte suprimido no vuelve a aparecer en el mismo bloque. El corte adicional en $s=2$ está en $q-2$, donde ya había uno en $s=1$. En el paso de $j=q-1$ al siguiente $j=0$ desaparece el último tramo interior y se reemplaza por una punta $q-1$. Los nuevos cortes son extremos fijos anteriores. Esto verifica las ventanas.

## 3. Las tres caras de G

Para $s=1$ los cortes de $\pi_1$ son un subconjunto de los $L_i-1,L_i$. Si $l$ es uno de ellos, $l\le L_i\le l+1$, luego el rectángulo correspondiente cabe en el de $L_i$ en B. Esto controla la cara $z=0$.

Para el piso $s=tq+j$, el menor $L_i\ge s$ es $(t+1)q-1$. La diferencia es $q-1-j$. Las dos partes extremas de $\pi_s$ son al menos esa diferencia, incluso en el ajuste de $s=2$ y cuando $j=q-1$. En la cara $x=0$ el alto de ese piso es $W-s$ menos la última parte. En la cara $y=0$ el ancho es $W-s$ menos la primera. Ambos son a lo sumo $W-L_i$, suficiente para caber en B en la coordenada $s-1$. Esto controla las dos caras restantes.

## 4. Conteo de las partes

Para $q\ge3$, las rectas de Q son las $(q-1)^2$ rectas de tamaño $q+1$ que evitan los tres vértices, las $3(q-1)$ de tamaño q que pasan por un solo vértice y los tres lados de tamaño $q-1$. Por RY, Lema 0, fórmula (C), el conteo requerido para las partes de tamaño $\mu\ge2$ es la cantidad de rectas de tamaño mayor que $\mu$ menos $[q+1>\mu]$. Es decir,
$$
c_\mu=\begin{cases}
q^2+q&2\le\mu\le q-2,\\
q^2+q-3&\mu=q-1,\\
q^2-2q&\mu=q,\\
0&\mu>q.
\end{cases}
$$

Primero contamos sin los dos ajustes. Hay $q-1$ bloques completos con $t=0,\ldots,q-2$ si contamos en cada uno $j=1,\ldots,q-1$ y el piso $j=0$ del bloque que sigue.

* Cada par interior que recorre $j=1,\ldots,q-1$ aporta dos veces cada tamaño $1,\ldots,q-1$. Al sumar $n_t=1,\ldots,q-1$ se obtienen $q(q-1)$ copias de cada tamaño.
* En los tres lugares exteriores al conjunto de pares, los dos $q-1-j$ y el j aportan tres veces cada tamaño $1,\ldots,q-2$ y una vez $q-1$ por bloque. El piso siguiente de índice cero agrega dos partes $q-1$ y $n_t-1$ partes q.
* Queda el tramo final $1\le j\le q-3$ sin pares interiores. Aporta dos copias de cada tamaño $2,\ldots,q-2$ y una copia adicional de cada tamaño $2,\ldots,q-3$.

Por tanto el excedente sobre el conteo requerido para $2\le\mu\le q-1$ es
$$q-[\mu=q-2].$$
Para $\mu=q$ se tienen $(q-1)(q-2)/2$ copias y faltan $q(q-1)/2-1$. La división de la entrada 2 elimina una copia de ese tamaño. Las fusiones eliminan para cada $\mu$ exactamente
$$d_\mu+d_{q-\mu}=q-[\mu=2]-[\mu=q-2]$$
copias, contando dos veces un par simétrico cuando sus dos entradas coinciden. Agregan $\sum_{j=1}^{q-1}d_j=q(q-1)/2-1$ partes q. El conteo es exacto también para $q=3$ y $q=4$, con los intervalos vacíos omitidos. La pila da la serie de Q y el criterio del apartado 1 concluye. $\square$

[Control de la construcción y extensión a diseños por una segunda regla de fusiones](CONTROL_TRI.md).
