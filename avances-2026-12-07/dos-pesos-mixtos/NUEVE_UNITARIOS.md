# Dos caídas con nueve o más puntos unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ de rango tres sin lazos.
Los puntos de la simplificación tienen pesos uno y dos.
Sean $u,d$ sus cantidades respectivas, $n=u+2d$, $r=n-3$.
Escriba $h$ para el vector del complejo de independencia del dual.
Suponemos
$$
 u\ge9,\qquad d\ge3,\qquad
 h_{r-3}\le h_{r-2}\ge h_{r-1}.
$$
Cada recta debe dejar al menos seis puntos fuera.

**Teorema candidato asistido por cómputo.**
En estas condiciones $h$ es una O-sucesión pura.

Usamos [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md), §§2, 3 y 6.
El resultado de esa nota cubre $u\ge40$.
Si todas las rectas tienen masa a lo sumo cuatro se aplica [Cuadrados por rayos](CUADRADOS_RAYOS.md).
En adelante $9\le u\le39$ y hay alguna recta de masa mayor que cuatro.

El supuesto $d\ge3$ separa el caso ya tratado de [dos puntos de pesos propios](TRES_COLAS.md).
Para menos de seis exteriores se dispone del [resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Estos dos antecedentes no intervienen en la demostración del enunciado.

## 2. Los dos márgenes

Sea $w_R$ la masa de la recta $R$ y $f_p$ el número de rectas por $p$.
Defina
$$
 W=n-4,\quad c_R=(w_R-4)_+,\quad l=W-\sum_R c_R,\quad
 B=\max_R c_R,\quad T=W-B .
$$
Tenemos $l\ge0$ y $T\ge6$.
Para las dos caídas use
$$
 D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad
 g=J-2D,\quad F=\sum_{p\ \text{unitario}}(f_p-1).
$$
Por el §2 de Dos caídas con unitarios,
$$
 g=l+\#\{R:w_R=3\},\qquad F=3h_r-h_{r-1},\qquad
                         h_{r-2}-4D=(F+3g)/2 .                         \tag{1}
$$

Parta las $W$ posiciones en intervalos de longitudes $c_R>0$ y en $l$ posiciones libres.
Coloque a la derecha un intervalo elegido de longitud $B$.
Del triángulo $x,y\ge0$, $x+y<W$ en enteros, quite por cada intervalo $[b,b+c_R)$ las celdas con $x\ge b$, $y\ge W-b-c_R$.
Llame $E$ al resto.
Su ancho es a lo sumo $T$ y su altura a lo sumo $W$.
Contiene todas las celdas con $x+y<T$, así como el rectángulo $0\le x<T,\ 0\le y<B$.
En efecto, los demás intervalos terminan en $T$ o antes.
El tablero $E$ tiene $h_{r-2}$ celdas y sus cantidades por grado son las diferencias iniciales de $h$.

Sea $\partial S$ la unión de $S$ y sus traslaciones una celda abajo o una a la izquierda, sin coordenadas negativas.
Basta elegir $S\subseteq E$ tal que
$$
                    |S|=h_r,\quad |\partial S|=h_{r-1},
                          \quad\partial^2 S=E.
$$
En efecto, se usan los maximales $X^xY^yZ^{r-x-y}$ para $(x,y)\in S$ como en la nota citada.

Cuente los cuadrados de dos por dos completos en la cuadrícula con esquinas inferiores izquierdas pares en ambas coordenadas.
Sean $q$ su número y $L=|E|-4q$.
Elija la cantidad $P$ de zonas disponibles así.

- Siempre se puede tomar $P=0$.
- Se puede tomar $P=1$ si $T\ge11$ o si $T,B\ge8$.
- Se puede tomar $P=2$ si $T\ge17$.

**Criterio.** Bastan las desigualdades
$$
             F\ge W+T-2,\qquad F+3g+7+24P\ge2L .                      \tag{2}
$$

La segunda equivale a $D\le q+3P$ porque $2L-F-3g=8(D-q)$.
Si $D\le q$, elija $D$ cuadrados formando un ideal de orden en la cuadrícula.
Marque en cada uno su esquina superior derecha.
Cada pieza aporta una marca y tres celdas a la primera sombra.
La segunda sombra cubre las cuatro celdas.
La celda de edad dos está protegida.
Sus dos sucesoras pertenecen al mismo cuadrado.

Si $D>q$, tome $p=\lceil(D-q)/3\rceil\le P$.
Elija $D-3p$ cuadrados formando un ideal que contenga las zonas y las protecciones descritas a continuación.
Cada zona de seis por seis reemplaza nueve cuadrados por cuatro piezas de tres por tres.
En cada pieza marque solo $(1,1)$ y $(2,2)$ en coordenadas locales desde cero.
La primera sombra tiene seis celdas.
Las otras tres son $(0,0),(0,2),(2,0)$ y entran en la segunda.
La zona aumenta de nueve a doce el número de celdas de edad dos.
Mantiene también la igualdad entre el tamaño de la primera sombra y el triple del número de marcas.

Con una zona use $[0,6)\times[0,6)$.
Agregue como protección dos rectángulos de cuadrados normales,
$[6,8)\times[0,4)$ y $[0,4)\times[6,8)$.
Son trece cuadrados contando la zona inicial.
Caben por las inclusiones indicadas para $E$.
Se tienen al menos quince cuadrados disponibles en el triángulo de lado once, o dieciséis en el rectángulo de ocho por ocho.
Por tanto $D-3\ge13$.

Con dos zonas use $[0,12)\times[0,6)$ dividido a la mitad.
Agregue $[12,14)\times[0,4)$ y $[0,10)\times[6,8)$.
Son veinticinco cuadrados contando ambas zonas.
Caben en el triángulo de lado diecisiete, con al menos treinta y seis cuadrados completos.
En este caso $D>q+3$, luego $D-6\ge25$.

Las uniones especificadas son ideales.
Se pueden completar al tamaño pedido agregando cuadrados mínimos disponibles.
Las sucesoras externas de una celda de edad dos de una pieza de tres por tres solo pueden estar en la primera fila o columna de otra pieza o de la protección.
En efecto, al salir por arriba la abscisa local en la pieza es cero y al salir a la derecha la ordenada local es cero.
No hay marcas en esas primeras filas y columnas.
Esto explica la necesidad de los rectángulos de protección.

En cualquiera de los casos sea $I$ el ideal ocupado y $M$ su número de marcas.
Tiene $3M+D$ celdas.
Sea $C=E\setminus I$.
La cobertura por $x+2y$ módulo tres del §3 de Dos caídas con unitarios permite cubrir $C$ con la primera sombra de a lo sumo
$$
            \left\lfloor\frac{|C|+W+T}{3}\right\rfloor\le h_r-M
$$
marcas en $C$.
En efecto, para cada color se marcan sus celdas y las celdas no cubiertas.
En la suma de las tres cantidades hay a lo sumo una adición por fila y por columna.
La desigualdad usa $|C|=h_{r-1}-3M$ y la primera condición de (2).
Se puede aumentar hasta el tamaño deseado porque
$$
          |C|-(h_r-M)=J-2M=g+2(D-M)\ge0 .
$$
Aquí $M\le D$ se verifica pieza a pieza.
No se altera ninguna de las edades dos del interior y se obtiene el criterio.

## 3. Cuánto se pierde al alinear cuadrados

La cota inmediata es $L\le W+T$ por las parejas de filas del §3 de Dos caídas con unitarios.
Obtenemos una segunda cota manteniendo a la derecha el intervalo elegido de tamaño máximo.
Sea $t$ la cantidad de intervalos de longitud impar entre los cortes, excluyendo los libres.
Si $t>0$ llame $\mu$ al mayor de esos tamaños impares.
Podemos conseguir
$$
 2L\le
 \begin{cases}
 2W+g,& W\ \text{par},\\
 2W,& W\ \text{impar},\ t=0,\\
 2W+t-2\mu-1,& W\ \text{impar},\ t>0 .
 \end{cases}                                                          \tag{3}
$$

Primero trate las $l$ posiciones libres como cortes de tamaño uno.
Así resulta la escalera de masas del §4 de [Cuadrados por rayos](CUADRADOS_RAYOS.md).
Escriba $p=t+l$ para la cantidad de masas impares y $e=\lfloor p/2\rfloor$.
Si $W$ es par, ponga juntas las impares y agrúpelas de dos en dos.
Puede poner las pares al principio o al final para respetar el intervalo elegido.
Entre grupos de tamaño par se cubre todo.
Cada pareja impar $b,c$ pierde $b+c-1$.
Reponer una posición libre añade una celda como máximo a la pérdida.
Así $L\le W-e+l$, lo que da la primera cota.

Si $W$ es impar, en las posiciones pares de la **lista de masas impares**, numeradas desde uno, ponga las $e$ menores.
Entre empates use primero las libres en esas posiciones.
Puede dejar el corte máximo al final, pues si es impar ocupa la última posición impar y si es par va después de todas las impares.
Sea $U$ la suma de las masas pares y $V$ la suma de las $e$ impares menores.
La pérdida antes de reponer las celdas libres es $U+2V+e$ por la fórmula (2) de la nota citada.
Cada libre en posición par de la lista resta tres a la pérdida y las demás añaden uno.
En efecto, su celda repuesta tiene ambas coordenadas impares desde cero en el primer caso.
Termina entonces un cuadrado completo porque el tablero es un ideal.
Resulta
$$
                         L=U+2V+e+l-4\min(l,e).
$$
Si $l\ge e$ queda $L=U+l-e$.
Si $l<e$, hay al menos un corte impar y $U+2V\le W-\mu$.
Ambas fórmulas dan (3), usando $2e=t+l-1$.

## 4. Retirar un doble

La inducción en $d$ construirá el tablero con **cualquier** intervalo máximo elegido a la derecha.
Elija una recta $A$ con la mayor cantidad $a$ de unitarios, que es al menos dos.
Sean $b$ sus dobles, $v=u-a$, $z=d-b$, $s=v+z$, $k=v+2z$ y $K=\min(W,k)$.
Si $v=0$ y $b>z$, o si $v\ge1$ y $b>k+\binom v2$, se puede retirar un doble de $A$.

En efecto, para $v=0$ cada recta por un doble de $A$ y al menos dos exteriores usa dos unidades o más del total de cortes fuera de $A$.
Ese total es a lo sumo $k=2z$, luego tales rectas afectan a lo sumo $z$ dobles de $A$.
Para $v\ge1$, las que no pagan al menos uno necesitan una pareja de exteriores unitarios.
Se obtiene la cota $k+\binom v2$ para el número de dobles afectados.
En ambos casos elija un doble cuyas otras rectas tienen exactamente dos puntos.

Antes y después de la retirada, el corte de $A$ es el único mayor.
En efecto, después mide $a+2b-6$, mayor que $k$ en ambas situaciones.
En la primera se usa $a=u\ge9$, y en la segunda $k\ge6$.
Las demás longitudes no suman más de $k$.
Se mantienen $d-1\ge3$ y el mínimo de seis exteriores, pues fuera de cada otra recta quedan al menos $a+b-2$ puntos de $A$.

Al retirar el doble, $W$ y el corte de $A$ bajan en dos.
Se conserva $l$ y se tiene $D'=D-z$.
Para $z>0$ las rectas distintas de $A$ por los $b-1$ dobles restantes en ella contribuyen al menos $(b-1)z$ a la suma de $(w'_R-3)_+$.
En efecto, una recta que contiene $i\ge1$ dobles exteriores aporta al menos $2i-1\ge i$.
Por tanto $D'\ge(b-1)z-k\ge0$.
Para $z=0$ se conserva $D$.
Aplique la inducción y reponga la franja inferior de ancho $k$ y altura dos del §6 de Dos caídas con unitarios.
Ese paso usa solo la posición del intervalo de $A$, la condición sobre las rectas por el punto retirado y las diferencias de las dos sombras.
Queda el caso
$$
      0\le b\le b_{\max}=
       \begin{cases} z & v=0,\\ k+\binom v2 & v>0. \end{cases}           \tag{4}
$$

## 5. Cotas por incidencias

En este apartado use cualquier recta con parámetros $a,b,v,z,s,k,K$ como en el §4.
Ahora $a$ puede ser cero.
Fije una cota $c$ para la cantidad de unitarios en cualquier otra recta.
Sea $R_0=v(2a+v-1)$.
Se tienen las cotas
$$
\begin{aligned}
 F&\ge v(b-1)+uz-\max(1,c/2)K,\\
 F&\ge as-\binom s2+v(a+b-1),\\
 F&\ge (a-2)z+v(a+b-2),\\
 F&\ge (a-1)k/3+v(a+b-1),\\
 3F&\ge uW-a(W-K)-cK,\\
 g&\ge F+v-K-R_0 .
\end{aligned}                                                          \tag{5}
$$

Para otra recta $R$ sean $i,j$ sus cantidades de unitarios y dobles.
El conteo de parejas de pesos distintos da
$$
                    F=v(b-1)+uz-\sum_{R\ne A}i(j-1).
$$
Para $i=1$ se tiene $j-1\le c_R$.
Para $i\ge2$, $i(j-1)\le i c_R/2$.
Como $\sum_{R\ne A} c_R\le K$, resulta la primera cota.
Además, para $i\ge3$ y $c_R>0$,
$$
           i(j-1)/c_R=i(c_R+2-i)/(2c_R)\le i(B+2-i)/(2B).
$$
En la primera cota podemos entonces sustituir $\max(1,c/2)$ por
$$
           \max\big(\{1\}\cup\{i(B+2-i)/(2B):3\le i\le c\}\big).        \tag{6}
$$

Cada unitario exterior está en al menos $a+b$ rectas.
Un unitario en $A$ aporta a $F$ la cantidad de grupos de exteriores en sus demás rectas.
Frente a $s$ grupos, el ahorro total para los $a$ unitarios es a lo sumo $\binom s2$, pues cada pareja exterior sirve una sola vez.
Esto prueba la segunda cota.
Un grupo de $i'$ unitarios y $j'$ dobles ahorra $i'+j'-1\le i'+c_R$.
En efecto si $j'\ge2$, $c_R\ge2j'-3$.
Así el ahorro total es a lo sumo $av+k$, dando la tercera cota.

Para cada unitario $p$ se cumple $3(f_p-1)=W-\sum_{R\ni p}(w_R-4)$.
Al sumar sobre los de $A$, mantenga $w_A-4$ con su signo.
La diferencia $W-(w_A-4)$ es $k$ y las demás rectas descuentan a lo sumo $K\le k$ en total.
Esto da la cuarta cota.
Para la quinta, sume sobre todos los unitarios acotando los descuentos por $c_R$ también en $A$.

Para la última, las incidencias de las otras rectas con unitarios suman $F+v$.
Las de tipo $(1,1)$ se cuentan en $g$.
Las restantes con un solo unitario cuestan al menos uno del total de cortes.
Las que tienen $i\ge2$ unitarios aportan a lo sumo $i(i-1)$ incidencias por recta.
La suma de estas últimas cotas no supera $R_0$, por las parejas ordenadas de unitarios no cubiertas por $A$.
Esto da (5).

## 6. Verificación entera

El [programa](control_nueve_unitarios.py) se ejecuta con Python 3.12 y aserciones activas.
Vea [el registro](nueve_unitarios.log).
La parte finita de la prueba se refiere a parámetros necesarios, sin enumerar las geometrías.

Vuelva a la recta $A$ que maximiza $a$.
Sirve $c=\min(a,v+1)$.
Se toma $2\le a\le u$ y se usa (4).

**Valores grandes de $z$.**
Sea $f=v(b-1)+uz-\max(1,c/2)k$.
Para $z\ge112$ el programa verifica
$$
 f\ge W+k-2,\qquad 4f+3(v-k-R_0)+7\ge2(W+k),
$$
exceptuando la primera desigualdad cuando $(u,a)=(9,5)$.
Basta comprobar en $b=0,b_{\max}$, pues ambas diferencias son afines en $b$.
En esos extremos son afines en $z$.
Se pide que en $112$ sean no negativas y que en $113$ no disminuyan.
Por (5) valen (2) con $P=0$ salvo la excepción indicada.

Para ella $v=4$, $c=5$ y $f=4b+4z-14$.
Si $B\ge22$, entonces $f\ge2W-B-2$.
Si $B<22$, en (6) la diferencia con $5/2$ es al menos $15/44$.
En efecto, para $i=3,4,5$ la diferencia es $(5-i)/2+i(i-2)/(2B)$.
Para $i=3,4$ la diferencia es al menos $1/2$ y para $i=5$ al menos $15/44$.
Así se gana más de $22$ al multiplicar por $k=K\ge228$.
Se obtiene en ambos casos la primera de (2).

**Valores menores de $z$.**
El programa recorre
$$
 9\le u\le39,\quad 2\le a\le u,\quad
 \max(0,6-v)\le z<112,\quad 0\le b\le b_{\max},\quad z+b\ge3 .
$$
En cada tupla se toma el mayor techo de las cinco cotas de (5) para $F$.
Para $g$ se usa el máximo entre cero y la sexta cota con el valor inferior disponible para $F$.
Primero se prueba (2) con $P=0$ y $W+K$ en lugar de $W+T$, también como cota para $L$.

Si no basta, se recorre $W-K\le B\le W-6$.
Se omite $B=0$ por el §1.
Cuando $B>W-K$, una recta de corte máximo difiere de $A$.
Tiene a lo sumo $c$ unitarios y $z+1$ dobles.
Se ensayan todas las cantidades $h',j$ de unitarios y dobles de una recta de masa $B+4$.
Se exige $0\le h'\le a$, $0\le j\le d$, $h'+2j=B+4$, $u+d-h'-j\ge6$ y las dos cotas anteriores cuando correspondan.
Para cada posibilidad se aplican las cinco cotas de (5) a esa recta con $\min(a,u-h'+1)$ como cota de unitarios sobre las demás.
El mínimo entre las respuestas es otra cota inferior para $F$.
Si no hay posibilidades, el parámetro $B$ es imposible.
Se incorporan esta mejora y (6) para la recta original, y se actualiza la cota de $g$.

Finalmente se verifica (2).
Para $2L$ se usa el mínimo entre $2(W+T)$ y la cota de (3).
Para $W$ par se pasa el sumando $g$ a la izquierda antes de usar la cota inferior.
Para $W$ impar, $t\le T+(B\bmod2)$, pues al retirar el corte máximo quedan $T$ posiciones.
Si $t>0$, el mayor impar es al menos uno y al menos cada valor impar entre $B$ y $W-K$.
Se toma también el máximo con $2W$ para admitir $t=0$.

El control trata $18\,964\,932$ tuplas iniciales.
Pasan directamente $18\,956\,883$.
En las $8049$ restantes se usa el refinamiento.
Dos comprobaciones refinadas necesitan las dos zonas con las cotas empleadas.
Se verifican todas las desigualdades, cerrando el paso inductivo. $\square$

El alcance de este argumento depende de la posición del máximo y de los pesos.
La prueba de los márgenes no se extiende aquí a menos de nueve unitarios.
