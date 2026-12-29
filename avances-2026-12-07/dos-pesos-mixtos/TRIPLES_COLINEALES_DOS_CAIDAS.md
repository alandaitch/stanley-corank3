# Dos caídas y puntos de peso tres colineales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado candidato a mano

Sea $N$ una matroide de rango tres sin lazos. Sus puntos son las clases paralelas. Tienen pesos uno, dos o tres. Un punto de peso tres se llamará triple. Sean $u,b,t$ las cantidades de puntos de cada peso, respectivamente. Supongamos que

- $u\ge 10^{15}$ y toda recta deja al menos ocho puntos fuera,
- los triples forman un conjunto no vacío de rango a lo sumo dos,
- para $n=u+2b+3t$, $r=n-3$ y el vector $h$ del dual se cumple $h_{r-2}\ge h_{r-3}$.

Entonces $h$ es una O-sucesión pura.

La cota es suficiente y se eligió para evitar optimizaciones. La prueba cubre los regímenes en que $t/u$ o $b/u$ no están acotados. Junto con [Tres pesos](TRES_PESOS_DOS_CAIDAS.md) y [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md) se obtiene, bajo las hipótesis de tamaño y exteriores del primer punto, la conclusión para cualquier conjunto de pesos en $\{1,2,3\}$ cuando $h_{r-3}\le h_{r-2}\ge h_{r-1}$.

## 2. Notación y criterios de colocación

Se usa [Tres pesos](TRES_PESOS_DOS_CAIDAS.md), que abreviamos TP. Sus §§2–3 valen sin hipótesis de rango sobre los triples. Las cantidades son
$$
 W=n-4,\quad T=h_r,\quad D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,
 \quad g=J-2D,\quad \Lambda=T-D.
$$
Una recta $L$ tiene $u_L,b_L,t_L$ puntos de cada peso, masa $w_L$ y $c_L=(w_L-4)_+$. Se incluyen las parejas que forman recta. Sean $f_p$ el número de rectas por $p$, $F_i=\sum_{a_p=i}(f_p-1)$ y $R$ la cantidad de rectas sin triples y de masa al menos tres. Tenemos
$$
 \delta=W-\sum_L c_L\ge0,\qquad g=\delta+\#\{L:w_L=3\}-F_3,\qquad
 2\Lambda=F_1+g,\qquad F_1=2T-J.
$$
Como $t\ge1$ y los triples son colineales,
$$
 D=\sum_{L\not\ni p}(w_L-3)_+\quad(p\text{ triple}),\qquad
 J-D=R.                                                         \tag{1}
$$
Para la primera identidad, las rectas por $p$ dan en total $n-3$ a $\sum_L(w_L-3)_+$. Para la segunda, en la identidad $J-D=\#\{L:w_L\ge3\}-1-F_3$ las rectas que contienen triples suman exactamente $1+F_3$ al conteo. Se obtiene $0\le D\le J$. Si $t\ge2$, escribamos $P$ para la recta de los triples. Las rectas distintas de $P$ por cada triple distinto de $p$ aportan en conjunto $n-w_P$ a la suma de (1), sin repetirse para dos triples. Así
$$
                    D\ge(t-1)(n-w_P).                           \tag{2}
$$

El tablero $B$ de TP tiene $|B|=T+D+J$. Se puede elegir el orden de los intervalos de anchuras $c_L>0$ y dejar huecos entre ellos. Las marcas deben dar $D$ celdas de edad dos, $J$ de edad uno y las demás de edad cero. Sea
$$
                    K=\min\{W,n-\max_L w_L\}.
$$
Se cumple $WK/2\le |B|\le WK$ para **cualquier** ubicación de los intervalos. La primera cota es la de TP. La segunda se obtiene quitando al menos el triángulo de ancho $W-K$ del triángulo inicial de ancho $W$. Si se deja el intervalo de una recta $A$ en el extremo derecho y $k=n-w_A<W$, el ancho es $k$ y están completas las primeras $W-k$ filas desde abajo. Por simetría se puede usar el extremo izquierdo intercambiando los ejes.

### 2.1. Criterios que respetan una posición extrema

Si $g\ge0$, basta que
$$
            F_1\ge W+k,\qquad F_1+3g\ge2(W+k)                  \tag{3}
$$
con el intervalo de $A$ a la derecha. En efecto, en el §3 de Dos caídas con unitarios se usa la segunda desigualdad para los cuadrados y la primera para los tres colores. Para posiciones arbitrarias basta usar $W$ en lugar de $k$ en (3).

Si $g<0$ escribamos $y=-g=D-R>0$. Con el intervalo de $A$ a la derecha y $k<W$ basta
$$
            3\lceil y/k\rceil\le W-k,\qquad \Lambda\ge W+4k.  \tag{4}
$$
En las filas inferiores de ancho $k$ coloquemos $y$ columnas de tres en franjas de borde de TP, §3. Se alcanza el borde derecho también en la última franja. Se gastan a lo sumo $3y+3k$ celdas, incluyendo sobrantes. Para el resto precisamos $R$ cuadrados de dos por dos. Arriba queda un tablero inferior trasladado. Al tomar los cuadrados alineados se pierden a lo sumo $W+k$ celdas. Esto alcanza porque $|B|-3y-4R=\Lambda$. Las celdas sobrantes se marcan.

Hay otra condición suficiente para $k<W$. Ponga $x=\min(D,R)$. Basta
$$
                       T-J+x/2\ge k^2+7k .                        \tag{5}
$$
Usamos $x$ cuadrados, $D-x$ columnas de tres en franjas de borde y $R-x$ dominós verticales. La cuenta de edades es exacta. Reservamos filas completas del rectángulo inferior para cada tipo. Para los cuadrados bastan $(9/2)x+2k$ celdas. En efecto, por cada par de filas hay $\lfloor k/2\rfloor$ lugares y $2k/\lfloor k/2\rfloor\le9/2$ porque $k\ge8$. Para el resto bastan $3(D-x)+3k+2(R-x)+2k$ celdas. Sumando se obtiene $D+2J-x/2+7k$. Las celdas por encima del rectángulo inferior son a lo sumo $k^2$. Esto prueba (5).

### 2.2. Mucha holgura

Si $K\ge200$ y $\Lambda\ge80W$, se resuelve el problema con **cualquier** ubicación de los intervalos.

En efecto, para $g\ge0$ basta $F_1\ge4W$ por (3). Cada recta de masa tres usa un unitario, de modo que $g\le W+F_1+u$ y $F_1\ge\Lambda-(W+u)/2\ge4W$. Aquí $u\le W+1$.

Si $g<0$ use el §3.1 de TP. En esa prueba se puede mantener $K$ en $L_0=\lceil4D/K\rceil$, aunque los intervalos estén en cualquier orden. La capacidad media por grupo de tres filas usa la cota $|B|\ge WK/2$. Todas las pérdidas por filas se pueden calcular usando $W$ como cota de ancho. Para precisar el cambio, la capacidad total multiplicada por tres es al menos $|B|-5W$, los grupos usados gastan a lo sumo $3y+3L_0+5W$, se pierden a lo sumo $18W$ celdas al empaquetar los cuadrados y $W$ con los dominós. En consecuencia basta
$$
              y\ge0,\qquad \Lambda\ge29p+4L_0+23W.              \tag{6}
$$
Aquí $p=(L_0-R)_+$, $x=(R-L_0)_+$ e $y=D-24p-x$. La cabida de los cuadrados usa $18W$ y la de los dominós usa $W$ en otra aplicación de la misma holgura disponible después de elegir solo los cuadrados necesarios. No se suman ambas pérdidas.

Para $t\ge2$, (2) implica $D\ge K$. Para $t=1$ y $D<K/4$, tenemos $L_0=1$ y $R\ge1$ por (1), luego $p=0$. En el resto de los casos $D\ge K/4$ y
$$
              24p\le24L_0\le96D/K+24\le192D/K<D .
$$
Cuando $p=0$ resulta $y=2D-J+L_0>0$ si $R\ge L_0$, como ocurre aquí. Cuando $p>0$ se tiene $x=0$. Finalmente $3D\le |B|$ pues $J\ge D$ y $T=D+\Lambda$. Así $L_0\le4W/3+1$ y $29p+4L_0+23W\le67W+33\le80W$. Esto da (6).

## 3. Uno o dos triples

Ahora $F_3\le2W$, ya que $f_p-1\le u+b+t-2\le W$ para cada triple. Fijamos una recta $A$ con el máximo de unitarios y escribimos $a=u_A$, $v=u-a$. Si $F_1<163W$ se tiene
$$
                   v\le488,\qquad k=n-w_A< W/10.                \tag{7}
$$
En efecto, para un unitario $p$ se cumple
$$
        3(f_p-1)\ge W-\sum_{L\ni p}c_L.
$$
Se obtiene al repartir los demás puntos entre sus rectas. Sumando sobre todos los unitarios da $3F_1\ge vW$. Como $w_A>4$, al sumar sobre los unitarios de $A$ se obtiene $3F_1\ge(a-1)k$ porque las demás rectas positivas descuentan en total a lo sumo $k$. Esto prueba (7).

Si $\Lambda\ge80W$ y $K\ge200$, usamos §2.2. Si $\Lambda\ge80W$ pero $K<200$, tomamos para la construcción una recta de masa máxima, con $k=K$. Se tiene $F_1\ge\Lambda-(W+u)/2\ge7W$. Si $\Lambda<80W$, entonces $F_1=2\Lambda-g\le2\Lambda+F_3<163W$. Así se puede usar (7).

Por lo tanto, salvo el caso ya resuelto por §2.2, tenemos $k\le W/10$ para la recta elegida. Si $F_1\ge7W$, basta dejar su intervalo en el extremo derecho. Para $g\ge0$ vale (3). Para $g<0$ se cumple $-g\le2W$ y $\Lambda\ge 5W/2$, de modo que vale (4). En efecto $3\lceil 2W/k\rceil\le 3W/4+3\le W-k$ por $k\ge8$.

Queda $F_1<7W$. Ahora $v\le20$ y $(a-1)k<21W$. Afirmamos que todos los triples están en $A$ y
$$
               b_A>k+\max(1,\tbinom v2).                          \tag{8}
$$
Si hay un triple exterior, las rectas que forma con los dobles de $A$ son distintas y tienen masa al menos cinco. Por el presupuesto $\sum c_L\le W$ se obtiene $b_A\le k$. Por tanto, en cualquier fallo de la afirmación, $b_A\le k+190$ y $W\le u+3k+382$. Al combinar con $(a-1)k<21W$ y $a\ge u-20$ resulta $k<22$. Si $s$ es el número de puntos exteriores, tenemos $8\le s\le k$. La cuenta de pares exteriores del §7 de TP da
$$
                   F_1\ge a s-\binom{s}{2}>7W,
$$
contradicción.

Podemos retirar un doble $q$ de $A$ cuyas demás rectas sean ordinarias. En efecto, cada recta restante por un doble de $A$ con al menos dos puntos exteriores consume una unidad de $\sum_{L\ne A}c_L$ o usa una pareja de unitarios exteriores. La cota (8) permite elegir $q$. El intervalo de $A$ y $W$ bajan en dos, sin alterar los demás intervalos. Se conserva el presupuesto, el conjunto de triples y el número de unitarios. Otras rectas dejan fuera al menos $a-1$ unitarios.

Procedemos por inducción en el número de dobles, como en Dos caídas con unitarios, §6. En toda retirada $A$ es la única recta de masa máxima y sigue siéndolo tras la retirada. En efecto $k<W/10$ y cada recta distinta de $A$ pesa a lo sumo $k+3$. También sigue siendo la única con el máximo de unitarios. Por ello en el caso reducido se puede exigir que su intervalo termine en el extremo derecho. Esto vale en todas las ramas directas y se conserva al restituir. Como no hay triple exterior, las rectas ordinarias de $q$ fuera de $A$ tienen masa tres o cuatro. Al restituirlo se agregan dos filas de ancho $k$ con un cuadrado por doble exterior y un dominó vertical por unitario exterior. Las cuentas de $D,J$ y la protección de las celdas de edad dos son exactamente las del §6 citado. Se termina la inducción.

## 4. Al menos tres triples en una recta

Supongamos $t\ge3$. Volvamos a usar $A$ con el máximo de unitarios, $a=u_A$ y $v=u-a$. Sean $P$ la recta de los triples, $c=u-u_P$ y $\alpha=b-b_P$. Se permite $A=P$. Queremos colocar el intervalo de $P$ en el extremo derecho. Si $A\ne P$ y se usa también su intervalo, lo colocaremos en el extremo izquierdo. El tablero se puede transponer para trabajar con cualquiera de los dos extremos.

Como en TP, pongamos
$$
 E=\sum_{t_L>0}(u_L-1)_+,\quad Q=\sum_{t_L=0} c_L,\quad I=\sum_{t_L>0} b_L.
$$
Fuera de $P$, cada recta con triple tiene $c_L\ge(u_L-1)_++b_L$. Cada doble exterior a $P$ se cuenta allí $t$ veces. Como $W-c_P=c+2\alpha$, se deduce
$$
          E+Q\le u-(t-2)\alpha,\qquad
          (t-2)\alpha\le\min(c,v+4).                              \tag{9}
$$
La cota con $c$ se obtiene antes de sumar $(u_P-1)_+$. La otra usa que $A$ aporta al menos $a-4$ a $E+Q$. En particular $\alpha\le c$ y $c\ge4$ porque $c+\alpha\ge8$.

La cuenta de pares unitarios del §5 de TP sigue valiendo con $\tau=0$. Usando $I=b_P+t\alpha$,
$$
 \Lambda\ge \frac{u(u-1)-(a+3)(E+Q)}6-(t-1)\alpha
          \ge \frac{u(v-16)}6 .                                   \tag{10}
$$
Para la última desigualdad se emplea $(t-1)\alpha\le2u$. También tenemos
$$
 F_1\ge c(|P|-1),\quad F_3\le t(c+\alpha),\quad
          \Lambda\ge c(b_P+u_P-4)/2.                             \tag{11}
$$
En efecto, cada unitario exterior ve todos los puntos de $P$ y cada triple agrupa los puntos exteriores. Se tiene $2\Lambda\ge F_1-F_3$ y $t\alpha\le3c$.

### 4.1. Retirar triples

Podemos suponer
$$
                          t\le3v+100 .                              \tag{12}
$$
Si no, por (9) se tiene $\alpha=0$. Toda recta fuera de $P$ que contenga un triple y al menos dos unitarios consume al menos una unidad del presupuesto de $c_L$. Si $A=P$, quedan a lo sumo $c=v$ unidades de presupuesto fuera de $P$. Si $A\ne P$, fuera de $P$ y $A$ quedan a lo sumo $c-c_A\le v+4$. Además $A$ contiene a lo sumo un triple. Así podemos retirar un triple de $P$ cuyas otras rectas sean ordinarias, evitando el de $A$ cuando $A\ne P$.

El ancho $c_P$ y $W$ bajan en tres. No desaparece ningún otro intervalo positivo y se conservan $\delta,u,v$ y $c$. Cada recta distinta de $P$ sigue dejando fuera al menos $t-2$ triples, y los exteriores de $P$ se mantienen. El número de triples sigue siendo al menos tres. El proceso termina.

Para restituir un triple, agrandamos en tres el intervalo de $P$ del extremo derecho, trasladando tres filas hacia arriba el tablero construido. Se agrega una franja de altura tres y ancho $c$. Se marca la fila superior completa y ninguna otra de la franja. Las $c$ celdas de abajo quedan protegidas porque es el ancho completo y las marcas trasladadas están tres filas más arriba. Así aumentan en $c$ tanto $D$ como $J$, como exige (1). Para $D$ puede fijarse otro triple de $P$ y para $J-D$ se observa que no cambia $R$. Esto justifica la reducción.

### 4.2. Muchos dobles en la recta de los triples

Si $b_P\ge100u$, de (12) y $\alpha\le c\le u$ se sigue
$$
              W\le 2b_P+13u,\qquad n-w_P\le3u.
$$
Las parejas de un doble de $P$ y un unitario exterior dan al menos $c b_P-2\binom{c+\alpha}{2}$ rectas ordinarias de masa tres. Para ver la pérdida máxima, una recta por el doble con $l\ge2$ puntos exteriores descarta a lo sumo $l\le2\binom l2$ parejas. Cada pareja exterior cuenta una sola vez. Como $c+\alpha\le2c$, se pierden a lo sumo $4cu$. Con (11) y (12) resulta
$$
      g\ge c(b_P-11u)>0,\qquad F_1\ge c b_P.
$$
Por $c\ge4$ y $b_P\ge100u$, se cumplen ambas desigualdades de (3) para $P$ en el extremo derecho.

### 4.3. Los demás casos

Queda $b_P<100u$, por lo que $W\le213u$. Si $v\ge120000$, de (10) se obtiene $\Lambda\ge80W$. También $K\ge v$ porque toda recta deja fuera al menos $v$ unitarios. Aplicamos §2.2.

En adelante $v<120000$. En particular $t<361000$ y $\alpha<121000$. Si $A=P$, los exteriores de $P$ son $s=v+\alpha\le2v$, con $v=c\ge4$ y $k=n-w_P\le3v$. Por la cuenta de parejas exteriores y (11),
$$
 F_1\ge a s-\binom s2+v(a+b_P+t-1)\ge11u+4b_P,\qquad
 F_3\le t s<10^{11}.
$$
La segunda desigualdad usa $s<240000$. La primera usa $a=u-v$, $s\ge8$, $v\ge4$ y $u\ge10^{15}$. Como $W\le u+2b_P+2\cdot10^6$, vale (3) si $g\ge0$. Si $g<0$, tenemos $-g\le F_3$, $2\Lambda\ge F_1-F_3$ y se cumple (4).

Resta $A\ne P$. Entonces $u_P\le v+1$ y $c\ge u-v-1$. Si $b_P\ge1000$, de (11) y $W\le u+2b_P+2\cdot10^6$ se obtiene $\Lambda\ge80W$. Toda recta deja fuera al menos $\min(c,b_P-1)$ puntos, contando para $P$ los unitarios exteriores y para las demás los dobles de $P$ que no contienen. Así $K\ge200$ y se aplica §2.2.

Si $b_P<1000$, sean $s$ los puntos exteriores a $A$, $d=v+b+t$ y $k=n-w_A$. Tenemos $s\le d<604000$, $k\le3d$ y $k<W$. Con $A$ en el extremo izquierdo y $P$ en el derecho, transpongamos el tablero. Usaremos la cota del §7 de TP
$$
                 T-J\ge v(u-d-1)-2d^2.                            \tag{13}
$$
Si $v\ge1$, alcanza para (5) incluso sin su sumando $x/2$.

Si $v=0$ y hay un doble exterior a $A$, también hay un triple exterior a $A$ porque $A\ne P$. Cada uno de esos dos puntos forma al menos $u-s$ rectas ordinarias con unitarios de $A$. En efecto, un grupo no ordinario usa algún otro punto exterior, distinto para cada grupo. Para contar $D$ por (1) elijamos un triple distinto del triple exterior fijado. Sus parejas ordinarias con unitarios de $A$ no contienen al triple elegido y aportan al menos $u-s$ a $D$. Las parejas ordinarias del doble exterior con unitarios de $A$ dan $R\ge u-s$. Así $x\ge u-s$ y (13) alcanza para (5).

### 4.4. Dos rectas y solo triples exteriores a la de los unitarios

Ahora todos los unitarios y todos los dobles están en $A$, y fuera de ella solo hay triples de $P$. Puede haber un doble en $A$ que no pertenezca a $P$. En ese caso, como $\alpha$ cuenta todos los dobles fuera de $P$, por (9) se tiene $(t-2)\alpha\le4$. Pero $t\ge s\ge8$. Es imposible. Por tanto los dobles, si existen, están en la intersección de $A$ y $P$. Como $u_P$ podría ser uno, también se permite que la intersección sea un unitario.

Escribamos $z=0$ si son disjuntas y, en otro caso, $z$ para el peso del punto común. Sea $U$ la cantidad de unitarios de $A$ fuera de $P$. Sean $s$ los triples de $P$ fuera de $A$ y $k=3s$. Toda otra recta consta de una pareja entre estos dos conjuntos. Por las fórmulas de los §§2–3,
$$
 T=Us-[z=0],\qquad D=Us+z-3,\qquad J=Us-2[z=0]-[z=1].
$$
En efecto, $F_1=Us+[z=1]$, y las masas de las dos rectas son $U+z$ y $k+z$. Después de la transposición, el tablero es el rectángulo de ancho $k$ y altura $U$, recortado por $x+y\le U+k+z-5$.

En las primeras $U-3$ filas se marcan todas las columnas con $x\equiv2\pmod3$. Para las últimas tres filas, ponga $l=k+z-3$. Las primeras $l$ columnas están completas. Se marca en ellas solo la celda superior. En el sobrante se marcan las siguientes celdas, usando índices horizontales desde cero.

- Si $z=0,1$, las sobrevivientes son las dos celdas inferior e intermedia de la columna $l$ y la inferior de la columna $l+1$. Se marcan la intermedia de $l$ y la inferior de $l+1$.
- Si $z=2$, sobreviven las celdas inferior e intermedia de la columna $l$. Solo se marca la intermedia.
- Si $z=3$, no hay sobrante.

El sobrante nunca tiene marca en la celda inferior de la columna $l$. Por ello quedan protegidas las $l$ celdas de edad dos de estas tres filas. En la inferior de las tres filas no se puso marca en columnas de índice múltiplo de tres, por lo que se protegen también las edades dos de la fila anterior. En las primeras $U-3$ filas cada edad aparece $(U-3)s$ veces. En las tres últimas la edad dos aparece $l$ veces, la uno aparece $l+[z<3]$ veces y las demás celdas tienen edad cero. Al sumar se obtienen $T,D,J$. Esto cierra la prueba candidata. $\square$

## 5. Control independiente de las cuentas de colocación

[Programa](control_triples_colineales_dos_caidas.py) y [registro](triples_colineales_dos_caidas.log). Para reproducirlo basta Python 3.10 o posterior con las aserciones activas y el archivo [control_tres_pesos_dos_caidas.py](control_tres_pesos_dos_caidas.py) en el mismo directorio.

~~~sh
python3 -B control_triples_colineales_dos_caidas.py
~~~

El programa verifica las cuatro posibilidades de intersección en el §4.4, las restituciones de triples y dobles y los criterios (3), (4) y (5) en 86 ejemplos en total. Las pruebas usan tamaños inferiores al umbral del enunciado. Se calculan las cantidades de subconjuntos generadores por cardinalidad, se transforma la serie y se compara cada coeficiente con las sombras de las marcas en tres variables. Hubo 4636 coeficientes y 21681 maximales. Los resultados numéricos no se usan en la prueba matemática.
