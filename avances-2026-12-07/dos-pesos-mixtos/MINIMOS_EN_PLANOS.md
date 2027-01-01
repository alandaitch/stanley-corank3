# La clausura por mínimo ante los planos proyectivos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Enunciados

Sea $N$ una matroide simple de rango tres sobre $E$.
Escriba $w_i>0$ para los pesos enteros, $w(U)=\sum_{i\in U}w_i$
y $n=w(E)$. Las rectas incluyen las de dos puntos.
Sea $f_i$ la cantidad de rectas por $i$ y ponga
$$
 h=1-|E|+\sum_L(|L|-1),\qquad
 B=4(h+1),\qquad K=B^{(h+2)^2}.
$$
Se tiene $|E|\le h+2$. En efecto, si se empieza con una base y se
agrega un punto, el incremento de $h$ es el número de rectas
del nuevo punto hacia los anteriores menos uno, al menos uno.
En esta nota basta la siguiente condición de genericidad.
Las sumas $\sum c_i w_i$ con $c_i$ enteros no negativos y
$\sum c_i\le K$ distinguen los vectores de coeficientes.
Solo se excluyen finitos hiperplanos. Por ejemplo sirven potencias
distintas de $K+1$ con exponentes enteros no negativos.

Un certificado es un ideal de orden puro en tres variables que realiza
el vector $h$ de los independientes del dual de la expansión paralela.
Llame sitios a las ternas de exponentes maximales aumentados en uno.
Tienen coordenadas positivas de suma $n$ y son $h$ en total.
Escriba $(x,y,z)$ para un sitio.
Nos interesa imponer que el conjunto $P$ de sus pares $(x,z)$ esté
cerrado por el mínimo coordenada a coordenada.
Se permite cualquier elección de las dos coordenadas.

**Teorema candidato MIPLX1.** En un plano proyectivo finito completo,
con pesos genéricos, ningún certificado tiene esta clausura.
En particular esto vale en Fano.

No se excluyen los certificados sin esa hipótesis.
No se supone de antemano que los sitios sean sumas de pesos
ni que una sola lista sirva con distintos pesos.

**Lema candidato MIPLX2.** Para cualquier $N$ como arriba, si hay
un certificado con esa clausura y pesos genéricos,
a cada $p=(x_p,z_p)\in P$ le corresponde una partición ordenada
$(X_p,Y_p,Z_p)$ de $E$ cuyas masas son $(x_p,y_p,z_p)$.
Además se cumplen estas propiedades.

1. Para $p\le q$ se tiene $Y_p\supseteq Y_q$.
   Si se conserva $z$, también $X_p\subseteq X_q$ y $Z_p=Z_q$.
   Si se conserva $x$, se obtiene la afirmación simétrica.
2. Para cada $e\in E$ tome los maximales de
   $D_e=\{p\in P:e\in Y_p\}$.
   Por cada uno de esos maximales tome todas las ternas
   $\{a,e,b\}$ con $a\in X_p,b\in Z_p$.
   Quite repeticiones para ese $e$.
   Las familias resultantes para los distintos $e$ son disjuntas
   y juntas dan exactamente las bases de $N$.

El lema no afirma el anidamiento de $X,Z$ al crecer estrictamente
las dos coordenadas de una proyección.

## 2. Numerador y regiones de una proyección

Sea $H$ la serie del certificado y ponga $H^*(t)=t^{n-3}H(1/t)$.
Por la fórmula por soportes del §4 de
[Independencia de las coloraciones](INDEPENDENCIA_DE_COLORACIONES.md),
$$
 (1-t)^3 H^*(t)
 =h+\sum_L t^{w(L)}-\sum_i(f_i-1)t^{w_i}-t^n .                       \tag{1}
$$
En efecto, tras invertir se obtiene el negativo de
$\sum_{A:\,\operatorname{rg}(A)=3}\prod_{i\in A}(t^{w_i}-1)$.
La suma sin exigir rango es $t^n$. Se resta la contribución del vacío,
de los puntos y, para cada recta, de los subconjuntos de al menos dos puntos
que la generan. Esto da (1), incluido el valor de $h$.
Como la serie original tiene último grado $n-3$ con coeficiente $h$,
se justifican el número y la suma de coordenadas de los sitios.

Para una celda $(a,b)$ de la proyección use coordenadas positivas.
Los pares de $P$ que dominan a $(a,b)$ tienen un menor elemento
por la clausura. Si es $p$, la altura de la celda es $y_p$,
pues $y_p=n-x_p-z_p$.
Llame $R_p$ al conjunto de celdas con ese menor elemento.
Es el rectángulo de lados $(x_p,z_p)$ menos los rectángulos
de sus predecesores inmediatos.
Para todo ideal inferior $D$ del poset $P$ se tiene
$$
                  \bigcup_{p\in D} R_p
                = \bigcup_{p\in D} [1,x_p]\times[1,z_p],             \tag{2}
$$
con puntos enteros y unión disjunta en el lado izquierdo.
Escriba
$$
 R_p^*(t)=\sum_{(a,b)\in R_p} t^{x_p-a+z_p-b},\qquad
 [u]_t=1+\cdots+t^{u-1}.
$$
La contribución a $H^*$ de esa región es $[y_p]_t R_p^*(t)$.

Fije $p$ y abrevie $x=x_p,z=z_p$.
Enumere sus predecesores inmediatos $(x_j,z_j)$, $1\le j\le l$,
con $x_j$ creciente y $z_j$ decreciente.
Ponga $x_0=z_{l+1}=0$, $u_j=x-x_j$ y $v_j=z-z_j$ en sus respectivos rangos.
Al medir las distancias desde la esquina superior derecha,
$R_p$ se vuelve una escalera de rectángulos con lados
$(u_j,v_{j+1})$, $0\le j\le l$.
Las intersecciones de rectángulos sucesivos tienen lados $(u_j,v_j)$.
Por inclusión y exclusión en esa escalera,
$$
 (1-t)^2 R_p^*(t)
 =1-t^x-t^z+\sum_{j=0}^l t^{u_j+v_{j+1}}-
                    \sum_{j=1}^l t^{u_j+v_j}.                       \tag{3}
$$
Se admiten rectángulos vacíos.
Si $l>0$ y $v_1=0$, cancele $t^x$ contra el sumando de índice cero.
Si $l>0$ y $u_l=0$, cancele $t^z$ contra el último sumando positivo.
Todos los exponentes que quedan fuera del término constante son positivos.

Para sumar los términos con factor $t^{y_p}$ use
$t^{y_p+x_p-a+z_p-b}=t^{n-a-b}$ y (2).
Escriba $(s_j,r_j)$, $1\le j\le d$, para los maximales de $P$,
con $s_j$ creciente y $r_j$ decreciente, y ponga $s_0=r_{d+1}=0$.
La misma cuenta de rectángulos, esta vez con el signo opuesto, da
$$
  -(1-t)^2\sum_p t^{y_p} R_p^*(t)
    =-t^n+\sum_{j=0}^d t^{n-s_j-r_{j+1}}
             -\sum_{j=1}^d t^{n-s_j-r_j}.                           \tag{4}
$$
Al sumar (3) sobre los sitios y agregar (4) se obtiene el miembro
izquierdo de (1).

## 3. Por qué las coordenadas son sumas de pesos de puntos

Llamemos masas positivas y negativas a los exponentes con cada signo
en (3) y (4), después de las dos cancelaciones indicadas en (3),
dejando aparte los términos constantes y $-t^n$.
Se cuentan con multiplicidades.

En una fila horizontal de $P$ la diferencia entre dos abscisas
consecutivas es una masa negativa.
En efecto, el sitio anterior es un predecesor inmediato del siguiente,
y el exponente $u_j+v_j$ es la diferencia al tener $v_j=0$.
La primera abscisa de la fila es también una masa negativa,
pues en su (3) no hay cancelación del término $-t^x$.
Vale la afirmación simétrica en las columnas.
Por tanto cualquier coordenada $x$ o $z$, y cualquier incremento
sobre un solo eje entre sitios, es suma de hasta $h$ masas negativas.

Cada masa positiva se descompone en por lo menos dos y a lo sumo $h+1$
masas negativas, todas estrictamente menores.

* En (3) con $l=0$ es $x+z$.
  Si $l>0$, el extremo de índice cero es $(u_1+v_1)+x_1$
  y el último es $(u_l+v_l)+z_l$.
  Se usan solo los extremos no cancelados.
* En un índice interior es
  $(u_j+v_j)+(z_j-z_{j+1})$.
  El mínimo $(x_j,z_{j+1})$ pertenece a $P$, por lo que la última
  diferencia se descompone en incrementos sobre un solo eje.
* En (4), para $1\le j\le d$ la masa es
  $(n-s_j-r_j)+(r_j-r_{j+1})$.
  Para $j<d$ se usa el mínimo entre dos maximales consecutivos.
  Para $j=d$ se usa toda la ordenada.
  La masa de índice cero es $(n-s_1-r_1)+s_1$.

Por (1) cada masa negativa o bien es un peso de punto o bien coincide
con alguna masa positiva.
En el segundo caso use la descomposición anterior y repita en los sumandos.
La disminución estricta termina el proceso.
Se obtiene una expresión de toda masa como suma de pesos de puntos,
con repeticiones admitidas por ahora.

Detallamos el uso de la cota de genericidad.
Hay a lo sumo
$R=h(h-1)/2+2h+1$
masas positivas, contando todas las parejas posibles de sitios
para los predecesores, $h$ extremos adicionales en (3) y hasta
$h+1$ términos en (4).
Las sumas obtenidas por el descenso tienen a lo sumo $B^R$ términos,
pues en cada rama se visitan a lo sumo $R$ valores positivos distintos.
Para $x_p,z_p$ se usaron hasta $h$ masas negativas.
Para $y_p$ también basta esa cantidad.
Se sube por predecesores inmediatos en sentido creciente hasta un maximal.
La diferencia de alturas de cada paso es una masa negativa $u_j+v_j$
del sitio de llegada. Este término de (3) se conserva también
si uno de $u_j,v_j$ es cero, pues las cancelaciones indicadas
solo retiran los negativos exteriores $-t^x$ o $-t^z$.
La altura final figura entre los negativos de (4).
En consecuencia $x_p+y_p+z_p$ usa a lo sumo $3h B^R\le K$ términos.
Por su igualdad con $n$ y la genericidad, cada punto aparece una sola vez.
Esto da la partición $X_p,Y_p,Z_p$.

Al conservar una coordenada su conjunto no cambia.
Toda diferencia descrita como suma de masas negativas conserva
esa igualdad a nivel de vectores de coeficientes por la misma cota.
En particular, al subir un paso la clase $Y$ decrece por inclusión
y al avanzar en un solo eje la clase correspondiente crece por inclusión.
Esto prueba la primera propiedad de MIPLX2.

## 4. El reparto de las bases

Las identidades de exponentes que igualan (1) con (3) y (4)
persisten al cambiar las masas de cada clase por las mismas sumas
de pesos de puntos variables.
En efecto todas las igualdades de sumas usadas para recomponer las
coordenadas tienen a lo sumo $3hB^R$ términos por lado.
Por ejemplo $u_j+v_j=y_{(x_j,z_j)}-y_p$,
y para una masa positiva de índice interior se usa la descomposición
del §3. Estas igualdades y las coincidencias de masas para la cancelación
de términos son identidades de coeficientes.
Las masas de las rectas también usan a lo sumo $K$ términos
por la cota de $|E|$ del §1.

En un entorno abierto de los pesos dados se mantienen los órdenes
de las coordenadas, también las igualdades, y la misma clausura.
Para pesos racionales de ese entorno se puede multiplicar todo por
un denominador común. Se obtienen sitios enteros y la misma identidad
de numeradores por las fórmulas anteriores.
Al evaluar la serie en uno se cuenta el volumen de las cajas,
igual a la cantidad de bases de la expansión.
Por homogeneidad cúbica se quita el denominador.
Así se tiene una identidad polinómica en los pesos, pues vale en un
subconjunto denso de un abierto.

Escriba ahora $X_p,Y_p,Z_p$ también para las sumas formales de los pesos
en las respectivas clases. La identidad de volúmenes es
$$
       \sum_{p\in P} Y_p\, |R_p|
            =\sum_{\{a,e,b\}\text{ base}}w_aw_ew_b .                \tag{5}
$$
El área $|R_p|$ se expresa por diferencias de áreas de rectángulos
en el orden fijado. En la derecha cada base se cuenta una sola vez.
Agrupe la izquierda por el punto $e$ aportado por la clase $Y$.
Por (2) la suma de las áreas para ese punto es la de la proyección
del ideal inferior $D_e$.

En cualquier anticadena, al crecer $x$ se tienen clases $X$
crecientes por inclusión y clases $Z$ decrecientes por inclusión.
En efecto, el mínimo de dos sitios incomparables permite pasar
por un eje a cada uno de ellos y se aplica la primera propiedad.
En particular, para los maximales de $D_e$ en ese orden,
el área de la proyección es la suma de los productos $X_p Z_p$
menos los productos de la abscisa anterior por la ordenada siguiente
para cada pareja consecutiva.
Esta es también la suma de $w_a w_b$ sobre la unión de
$X_p\times Z_p$ sin repetir parejas.
En efecto, los índices que contienen una pareja fija forman un intervalo.
Las dos orientaciones de una misma pareja no pueden aparecer,
por el anidamiento y la disjunción de clases en cada sitio.

Resulta que la izquierda de (5) cuenta ternas con coeficientes no negativos,
una vez por cada elección posible del punto central $e$ según MIPLX2.
La identidad de coeficientes prueba la segunda propiedad del lema. $\square$

## 5. El caso de un plano proyectivo

En el plano completo, las clases de cada maximal global $p$ de $P$
no pueden dar los tres colores en una recta.
En efecto, para todo $e\in Y_p$ ese maximal figura entre los de $D_e$,
y MIPLX2 impide que una terna así sea dependiente.

El complemento de cada clase en tal coloración contiene una recta.
Por [Colores con puntos borrados](COLORES_CON_PUNTOS_BORRADOS.md), §1,
o bien hay un color unitario o bien dos clases están contenidas
en una recta. En el segundo caso la ocupan entera, pues un punto
del tercer color en ella daría una recta tricolor.
Con un color unitario cada recta por su punto tiene otro color constante
fuera de él. Para evitar uno de los otros colores use una recta por el punto
con el color restante. Para evitar el unitario use cualquier recta
que no pase por él.
En el caso de dos clases sobre una recta se evita la clase exterior
con esa misma recta. Para evitar una de las dos interiores sirve otra
recta que corte a la primera en un punto de la otra clase.

Enumere de nuevo los maximales globales $p_1,\ldots,p_d$ con abscisas
crecientes. Como $X_{p_d}$ y $Z_{p_1}$ tienen complementos que contienen
sendas rectas, esos complementos se intersectan.
Un punto $e$ de la intersección pertenece a todo $Y_{p_j}$ por anidamiento
y a todo $Y_p$ por la primera propiedad de MIPLX2.
Los otros puntos se agrupan en $q+1$ rayos por $e$, sin incluir el cruce,
donde $q$ es el orden del plano.

Ninguna terna con $e$ puede ser contada en (5) con otro punto central,
pues $e$ nunca está en $X$ ni en $Z$.
Por tanto, entre los maximales globales, las parejas separadas por
$X,Z$ son exactamente las parejas de rayos distintos.

Esto obliga a tener los cortes de un orden de los rayos.
Para un rayo $R$, ponga
$$
 a_R=\min\{j:X_{p_j}\cap R\ne\varnothing\},\qquad
 b_R=\max\{j:Z_{p_j}\cap R\ne\varnothing\}
$$
con valores por defecto $d+1$ y cero, respectivamente.
Se tiene $b_R<a_R$, pues no se puede separar una pareja de $R$.
Para rayos distintos $R,T$ se tiene $a_R\le b_T$ o $a_T\le b_R$,
al separar una pareja entre ellos.
Los intervalos enteros $[b_R+1,a_R]$ son así disjuntos y determinan
un orden de los rayos $R_1,\ldots,R_{q+1}$.

Para dos rayos consecutivos $R_i,R_{i+1}$ todas las parejas se separan
con el punto de $R_i$ en $X$ y el de $R_{i+1}$ en $Z$.
Tome el último índice de entrada en $X$ entre los puntos de $R_i$.
En ese índice todo $R_i$ está en $X$ y todo $R_{i+1}$ en $Z$,
por el anidamiento. Todo punto de un rayo anterior ya está en $X$,
pues debe separarse de cada punto de $R_i$.
Simétricamente todos los rayos posteriores están en $Z$.
Hay, pues, un maximal para cada corte con
$$
     X=R_1\cup\cdots\cup R_i,\qquad Y=\{e\},\qquad
     Z=R_{i+1}\cup\cdots\cup R_{q+1}.
$$
Entre los maximales de dos cortes consecutivos no puede haber otro.
Debería crecer estrictamente $X$ respecto del primero y crecer
estrictamente $Z$ respecto del segundo, separando una pareja del
rayo intermedio.

Use los dos primeros cortes, disponibles pues $q\ge2$.
Su mínimo $p$ pertenece a $P$.
Tiene $X_p=R_1$, $Z_p=R_3\cup\cdots\cup R_{q+1}$ y
$Y_p=\{e\}\cup R_2$.
Para $f\in R_2$ elija un maximal de $D_f$ por encima de $p$.
Todo maximal global que domina a $p$ es uno de los dos cortes usados.
En consecuencia, desde $p$ hasta el maximal elegido de $D_f$
solo puede cambiar una coordenada de la proyección.
Por MIPLX2 su clase $X$ contiene $R_1$ y su clase $Z$ contiene $R_3$.
Una recta por $f$ distinta de la del cruce corta esos dos rayos
en puntos $a,b$. MIPLX2 contaría $\{a,f,b\}$ como base,
contradicción. Esto prueba MIPLX1. $\square$

## 6. Controles

El [programa](minimos_en_planos.py) compara el numerador de (3) y (4)
con el barrido directo en una retícula de tres abscisas y tres ordenadas.
El [registro](minimos_en_planos.log) da 229 conjuntos no vacíos cerrados
por mínimo. Se cuentan 53 pasos a predecesores que difieren en ambos ejes
y 814 cancelaciones de borde. Se comprueba la descomposición de cada una
de las 1519 masas positivas.

Se usan además tres ejemplos de siete a doce puntos con pesos genéricos,
potencias de $K+1$. Todas sus rectas largas son intervalos consecutivos
con intersecciones de a lo sumo un punto.
Para los índices $i<j$ no consecutivos que no pertenecen a una misma recta
larga se toman las tres partes desde el inicio hasta $i$, entre $i$ y $j$
y desde $j$ hasta el final, con los dos extremos en las partes exteriores.
Se comprueban (1) y el reparto de las bases de MIPLX2.

Por último se enumeran las coloraciones de los planos de órdenes dos y tres
que evitan tres colores en una recta, y las listas de esas coloraciones
con $X$ estrictamente creciente y $Z$ estrictamente decreciente
por inclusión. Se obtiene lo siguiente.

| Orden | Coloraciones | Listas no vacías | Con cobertura de las parejas del centro |
|---|---:|---:|---:|
| 2 | 126 | 714 | 42 |
| 3 | 780 | 51 012 | 312 |

En las listas que cubren las parejas requeridas por los puntos fijos de $Y$
se comprueba la unicidad de ese punto, el número de cortes y la contradicción
geométrica entre cortes consecutivos.
Los controles no intervienen en las pruebas.

~~~sh
python3 -B minimos_en_planos.py | diff - minimos_en_planos.log
~~~
