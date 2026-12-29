# Ajustes de las dos sombras para seis, siete y ocho unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y notación

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos, con $u\in\{6,7,8\}$ clases unitarias y $d\ge32$ clases dobles, sin otros pesos. Supongamos que los unitarios no son todos colineales y que cada recta deja al menos seis puntos de la simplificación fuera. Sean $r=2d+u-3$ y $h$ el vector del complejo de independencia de $N^*$. Si
$$
                          h_{r-3}\le h_{r-2}\ge h_{r-1},
$$
entonces $h$ es una O-sucesión pura.

Usamos [Dos caídas con nueve o más puntos unitarios](NUEVE_UNITARIOS.md), en adelante NU, y [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md). Conservamos del §2 de NU
$$
 W=2d+u-4,\quad c_R=(w_R-4)_+,\quad l=W-\sum c_R,\quad
 B=\max c_R,\quad T=W-B,
$$
$$
 D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad
 g=J-2D,\quad F=\sum_{p\ {\rm unitario}}(f_p-1).
$$
Aquí $w_R$ es la masa de cada recta y $f_p$ el número de rectas por $p$. Ponemos $t=\#\{R:c_R\ \text{impar}\}$. Tenemos
$$
 g=l+\#\{R:w_R=3\},\quad F=3h_r-h_{r-1},\quad
                  h_{r-2}-4D=(F+3g)/2 .                           \tag{1}
$$
Los dos parámetros $D,l$ son no negativos.

Tomamos el tablero $E$ de NU. Cortamos del triángulo de celdas $x+y<W$ en coordenadas enteras no negativas los subtriángulos prescritos por intervalos disjuntos de longitudes $c_R>0$ sobre las $W$ posiciones de la diagonal superior. Para un intervalo $[a,a+c_R)$ se quitan las celdas $x\ge a$, $y\ge W-a-c_R$. Las $l$ posiciones libres se dejan. Se tiene $|E|=h_{r-2}$. El tablero es un ideal. Para un conjunto de marcas $S$ sea $\partial S$ la unión de las marcas y sus traslados una celda abajo o a la izquierda, manteniendo coordenadas no negativas. Basta
$$
        |S|=h_r,\qquad |\partial S|=h_{r-1},\qquad \partial^2 S=E.    \tag{2}
$$
Esto da los maximales $X^xY^y Z^{r-x-y}$, $(x,y)\in S$. Las celdas de $E\setminus\partial S$ se llaman de edad dos.

## 2. Cuadrados incompletos

Usamos la cuadrícula de dos por dos con esquinas inferiores izquierdas de coordenadas pares. Sean $q$ los cuadrados completos y $N_i$ las cantidades de cuadrados que contienen exactamente $i$ celdas del tablero, $1\le i\le3$. Escribimos
$$
           L=|E|-4q,\qquad \sigma=2(N_1+N_3),\qquad
                     F_0=(2L+3\sigma)/4 .
$$

**Orden de los cortes.** Contamos provisionalmente cada posición libre como corte de longitud uno. Al final reponemos su celda. Sea $U$ la suma de las longitudes pares y $V_{\rm tot}$ la suma de los cortes impares verdaderos. Así $U+V_{\rm tot}+l=W$. Colocamos los pares juntos al final, salvo que el máximo sea impar, en cuyo caso van juntos al principio. Si se colocan al principio sus alturas tienen la paridad de $W$. Si van al final sus alturas son pares y, para $W$ impar, hay caídas entre columnas de altura par dentro de una misma pareja. En cualquiera de las dos posiciones solo dan cuadrados completos y eventualmente dominós.

- Para $W$ par, formamos parejas consecutivas de impares. Hacemos tantas parejas mixtas de corte verdadero y libre como sea posible. Resulta
$$
                L=V_{\rm tot}+(3l-t)/2.
$$
- Para $W$ impar sea $e=(t+l-1)/2$. Las $e$ menores longitudes impares, dando prioridad a las libres, van en las posiciones pares de la lista de impares, numerada desde uno. Sea $V$ su suma. Resulta
$$
                  L=U+2V+e+l-4\min(l,e).
$$
En ambos casos, si $B>0$ podemos dejar un máximo al final. Y en ambos
$$
             \sigma=|t-l-(W\bmod2)|,\qquad L-\sigma/2\le W.           \tag{3}
$$

**Verificación.** Antes de reponer celdas, las columnas de un bloque tienen altura $W$ menos su extremo derecho. En una pareja de columnas de alturas $a\ge b$ quedan fuera de los cuadrados completos $a-b+2(b\bmod2)$ celdas. La cuenta de $L$ es la de NU, §3. Detallamos la paridad que necesitaremos además.

Una pareja con igual altura deja solo cuadrados completos y, a lo sumo, un dominó. Una caída de altura interna a la pareja se da en una posición impar $p$ entre bloques. La columna de la izquierda tiene altura $W-p$ y la siguiente $W-p'$ con $p'$ el próximo extremo. Se incluye la columna exterior de altura cero si hace falta.

Si $W$ es par, cada pareja de bloques impares da una caída con alturas impar y par. Queda una celda aislada en un cuadrado, además de posibles dominós. Al reponer una libre de esa pareja se añade una celda en el mismo cuadrado. Reponer ambas da tres celdas. Se tienen $|t-l|/2$ cuadrados de cardinal impar por la elección de parejas.

Si $W$ es impar, cada una de las $e$ posiciones pares de la lista impar produce una caída con alturas par e impar. Quedan tres celdas en un cuadrado. Las caídas posteriores por bloques pares tienen alturas pares y no aportan cuadrados de cardinal impar. Cada libre en posición par completa uno de los cuadrados de tres. Cada libre en posición impar crea un cuadrado con una sola celda, pues se repone en coordenadas pares en la diagonal máxima. Resultan $|e-l|$ cuadrados de cardinal impar. Esto da la igualdad de (3). La desigualdad se obtiene sustituyendo las fórmulas de $L$ y usando $U+2V\le W$ en el segundo caso.

Las mismas fórmulas implican
$$
 F_0\le
 \begin{cases}
 W/2+\max(l,t/2),& W\text{ par},\\
 W/2+\max(l,t)+1,& W\text{ impar}.
 \end{cases}                                                        \tag{4}
$$
Para el caso impar, si $l\ge e$ se tiene $F_0=U/2+2(l-e)$. Si $l<e$ se tiene $F_0=U/2+V+2e-3l$.

## 3. El coste de las marcas y tres rectángulos

En cada cuadrado incompleto marcamos las celdas maximales dentro del cuadrado. Se usan $1,1,2$ marcas respectivamente para $1,2,3$ celdas. Las primeras sombras ya cubren esas celdas. La cantidad de marcas es $(L+F_0)/3$, por suma de las tres clases.

En un cuadrado completo ordinario marcamos solo el extremo superior derecho. Se cubren tres celdas y la inferior izquierda queda de edad dos, sin que la pueda alcanzar una marca externa en un paso. Podemos desarmar el cuadrado marcando además esta última celda. Las cuatro quedan cubiertas en un paso.

Consideremos también tres rectángulos de cuadrados completos alineados, con coordenadas locales desde cero.

1. En $6\times6$ usamos las cuatro piezas de $3\times3$ de NU, §2, con marcas $(1,1),(2,2)$ en cada una. Respecto de los nueve cuadrados ordinarios se quita una marca y se agregan tres celdas de edad dos.
2. En $6\times12$ marcamos las coordenadas $i,j$ estrictamente positivas con $i\equiv j\pmod3$. Hay 19 marcas frente a las 18 anteriores. Las sombras de un paso son disjuntas y cubren 57 celdas. Se quitan tres celdas de edad dos.
3. En $12\times12$ usamos la misma regla de congruencia. Hay 41 marcas frente a las 36 anteriores y se quitan quince celdas de edad dos.

Para verificar los dos últimos rectángulos, el color $i-j$ módulo tres distingue una celda y sus dos sucesoras. Las sombras de las marcas se mantienen íntegras por la positividad de ambas coordenadas. Para una celda con ambas coordenadas positivas, si una puede crecer en dos se obtiene una marca variando solo esa coordenada hasta dos pasos. En la esquina final de dos por dos sirve la marca superior derecha. Sobre $i=0$, se alcanza una marca con $i=1$ si $j$ es uno módulo tres, o con $i=2$ si es dos. Si $j$ es cero módulo tres se usa $(1,j+1)$. El otro eje es simétrico.

Ninguno de los rectángulos tiene marcas en su primera fila o columna. Para que las celdas de edad dos queden protegidas, reservamos una franja de cuadrados completos a su derecha y otra arriba. No se necesita el cuadrado de la esquina exterior común. En las franjas dejamos cuadrados ordinarios, permitiendo también parte de otro rectángulo si empieza justo al lado, sin superponer los interiores. En ese caso las sucesoras externas que importan están en su primera fila o columna, sin marcas. Las cantidades de cuadrados completos que debemos reservar, contando el interior, son a lo sumo 15, 27 y 48 respectivamente.

**Criterio para cualquier tamaño.** Tenemos
$$
                          8(q-D)=F+3g-2L.                           \tag{5}
$$
Si $D>q$ tomamos $p=\lceil(D-q)/3\rceil$ rectángulos de $6\times6$ y desarmamos $b=q+3p-D$ cuadrados. Si $D\le q$ elegimos un entero $0\le p\le\lfloor(q-D)/3\rfloor$ y usamos $p$ rectángulos de $6\times12$, permitiendo sustituir cinco de ellos por uno de $12\times12$. Desarmamos $b=q-3p-D$ cuadrados. Exigimos en ambos casos que quepan los rectángulos con sus protecciones y queden por lo menos $b$ cuadrados libres para desarmar. Basta además
$$
          F\ge F_0+2b,\qquad
          g\ge8p\quad\text{si }D\le q.                             \tag{6}
$$

En efecto, la cantidad $M$ de marcas de las piezas no desarmadas, incluyendo los rectángulos, es $D-4p$ en el primer caso y $D+4p$ en el segundo. Esas piezas tienen $3M+D$ celdas y primera sombra de $3M$ celdas. Las demás celdas, en cuadrados incompletos o desarmados, forman un conjunto $C$ que se cubre en un paso con $(|C|+F_0+2b)/3$ marcas. Tenemos $|C|=h_{r-1}-3M$. La primera condición de (6) garantiza que basta con $h_r-M$ marcas en $C$, y se puede aumentar hasta esa cantidad porque
$$
              |C|-(h_r-M)=J-2M\ge0
$$
por (6). Las protecciones y los cuadrados ordinarios impiden modificar las edades dos. Se obtiene (2).

En particular, si $D\le q$, podemos usar $p=0$ siempre que $F-g\ge\sigma$. Esto se obtiene sustituyendo $b=q-D$ en (6) por medio de (5). En general para $D\le q$ y $F\ge F_0+4$ vale la primera condición de (6) con
$$
         p=\min\left(\left\lfloor\frac{q-D}{3}\right\rfloor,
                       \max\left(0,\left\lceil\frac{g-F+\sigma}{8}\right\rceil\right)\right).
                                                                        \tag{7}
$$
Si el mínimo viene del primer término, $b\le2$. En otro caso la primera condición equivale a $8p\ge g-F+\sigma$.

## 4. Cotas de incidencias

Desde aquí usamos las hipótesis del teorema. Sea $A$ una recta que contiene un número máximo $a$ de unitarios. Escribamos $b_A$ para sus dobles, $v=u-a$, $z=d-b_A$, $k=2z+v$ y $c=\min(a,v+1)$. En particular $2\le a\le u-1$. Probaremos
$$
                      F\ge F_0+4,\qquad F\ge l+8.                  \tag{8}
$$
Con $i,j$ los números de unitarios y dobles de una recta, la cuenta de parejas mixtas de NU, §5, da
$$
 F=v(b_A-1)+uz-\sum_{R\ne A}i(j-1)
   \ge v(b_A-1)+uz-\max(1,c/2)(k-l).                               \tag{9}
$$
La segunda desigualdad usa que el coste fuera de $A$ es a lo sumo $k-l$. También $t\le k+1$ y si $a$ es par $t\le k$. Usando todas las rectas en la cuenta se tiene $F\ge ud-u-(a/2)(W-l)$.

Si $v=1$, entonces $z\ge5$ por los exteriores y (9) da $F\ge d+(u-3)z-2+l$. Para $u=6,8$ usamos $t\le2z+2$ y para $u=7$ usamos $t\le2z+1$ porque $a=6$. La sustitución en (4) da las dos afirmaciones de (8). En el caso $u=7$, por ejemplo, la diferencia con la cota para $F_0$ es al menos $2z-11/2$.

Para las otras posibilidades recogemos cotas que implican (8) directamente con $d\ge32$. Se usa (9) cuando $a$ es grande y la cuenta con todas las rectas para $a$ pequeño.

| $u$ | $a$ | cota inferior de $F$ | cota de $t$ usada en (4) |
|---|---|---|---|
| 6 | 4 | $2d+z-5+3l/2$ | $2z+2$ |
| 6 | hasta 3 | $3d-9+3l/2$ | $W$ |
| 7 | 5 | $2d+2z-5+3l/2$ | $2z+3$ |
| 7 | hasta 4 | $3d-13+2l+t-7$ | $t$ |
| 8 | 6 | $2d+3z-5+3l/2$ | $2z+2$ |
| 8 | 5 | $3d+z-9+2l$ | $W$ |
| 8 | hasta 4 | $4d-16+2l$ | $W$ |

En la fila $u=7,a\le4$ usamos $i(j-1)\le2c_R$. Cada corte impar con un unitario ahorra al menos uno respecto de $2c_R$. Los demás impares tienen tres unitarios y son a lo sumo siete, por las 21 parejas de unitarios.

Otra identidad útil es
$$
     F-g=t-l+\sum_{R:i\ge2}\big(i-\mathbf1_{i\ {\rm impar}}\big)-u
                        \ge t-l+u-3 .                              \tag{10}
$$
En efecto, en $g$ se cuentan las rectas de masa tres y en $t$ las de masa impar mayor. Se cubren así todas las de masa impar. Para la desigualdad, $\sum(i-1)_+\ge2u-3$ porque se puede comenzar con tres unitarios no colineales y cada unitario nuevo aporta al menos dos rectas hacia los anteriores.

## 5. Lugar para los rectángulos

Tenemos $W\ge66$. Dejando a la derecha un corte máximo, $E$ contiene el triángulo $x+y<T$ y el rectángulo $x<T,\ y<W-T$. En particular
$$
 |E|\ge T(W-T),\qquad
 |E|=\binom{W+1}2-\sum_R\binom{c_R+1}2\ge WT/2.                     \tag{11}
$$
La última cota usa $c_R+1\le B+1$.

Si $T\le7$ una recta de corte máximo tiene al menos cinco unitarios fuera y a lo sumo un doble fuera, por el mínimo de seis exteriores. Así $F\ge5(d-2)\ge2(W+T)$. Como $L\le W+T$ por NU, resulta $D\le q$ y se aplica el criterio de tres colores de NU, §2. En adelante sea $T\ge8$.

En columnas de rectángulos de ancho seis y altura $h$ podemos utilizar por lo menos la cantidad
$$
 C_h=\sum_{j=1}^{\lfloor(T-2)/6\rfloor}
       \left\lfloor\frac{(\max(W-T,T-6j-1)-2)_+}{h}\right\rfloor .   \tag{12}
$$
En la columna $j$ empezamos en $x=6(j-1)$, $y=0$. Para la protección de la derecha llegamos hasta $x=6j+1$ y para la de arriba reservamos dos filas más. Sirven las dos inclusiones iniciales. Las columnas se apilan desde el origen, así que cualquier encuentro de un borde con otra pieza se da en una primera fila o columna de esa pieza.

**Cuando $D>q$.** Por (5), (8) y $L-\sigma/2\le W$,
$$
 p\le\left\lceil\frac{2L-F_0-4}{24}\right\rceil
    \le\lceil W/16\rceil.
$$
Hay suficientes rectángulos de $6\times6$. Si $T\le W/2$, basta la primera columna con $\lfloor(W/2-2)/6\rfloor$ lugares, que alcanza $\lceil W/16\rceil$ para $W\ge66$. Si $T\ge W/2$, las dos primeras columnas tienen al menos $2\lfloor(T-15)/6\rfloor$ lugares, suficientes por $T\ge33$.

Para las protecciones y los hasta dos cuadrados desarmados basta $q\ge15p+2$. Si $T\ge14$, de (11) y $L\le 3W/2$ resulta $q\ge W(T-3)/8$, suficiente. Si $8\le T\le13$, el rectángulo inferior da $q\ge2(W-14)$, también suficiente. La primera de (6) resulta de (8).

**Cuando $D\le q$.** Si $F\ge W+T-2$ ya sirve NU, §2, sin rectángulos especiales. En otro caso $F<W+T$ y, por (10), $g\le F+l\le W+2T$. Usamos (7). Si $p>0$, (3) y (10) exigen $l>t$ y dan
$$
 8p\le g-F+\sigma+7\le2T+5,\qquad
             p\le\lceil(T-1)/4\rceil\le (T+2)/4.
$$
Para la cota con el techo usamos directamente $g-F+\sigma\le2T-2$. También $\sigma\le l+1$, así que (8) garantiza $8p\le g$.

Para la disponibilidad de cuadrados basta $q\ge27p+b$, equivalente a $D\ge24p$. Se tiene
$$
             D\ge |E|/4-W/2-7T/8.
$$
Esto da $D\ge6T+12$ con (11). En efecto para $T\ge33$ usamos $|E|\ge WT/2$ y $W\ge66$. Para $8\le T\le32$ usamos $|E|\ge T(W-T)$ y $W\ge66$. La diferencia es una cuadrática cóncava en $T$, positiva en ambos extremos.

Solo resta obtener hasta $\lceil T/4\rceil$ unidades del segundo tipo del §3.

- Si $W-T\ge26$, la parte rectangular da al menos $2\lfloor(T-2)/6\rfloor$ lugares de $6\times12$, suficientes para $T\ge28$. Para $14\le T\le27$ hay al menos tres lugares por columna, suficientes. Para $8\le T\le13$ hay al menos cuatro en la primera.
- Si $W-T\le25$, entonces $T\ge41$. Para $T\ge57$ el triángulo basta por sí solo. En (12) con $W-T$ sustituido por cero, para $T=57,\ldots,62$ hay 16 lugares, y para $63,\ldots,68$ hay 20. Subir $T$ en doce añade como mínimo tres lugares, suficientes por inducción.
- Para $41\le T\le56$ el triángulo solo da $m=6,9,12$ lugares respectivamente en los intervalos $41$ a $44$, $45$ a $50$, $51$ a $56$. Podemos reservar dos pares horizontales de lugares contiguos en el rectángulo $12\times24$ del origen, uno encima del otro. Con sus protecciones está dentro del triángulo. Al cambiar un par por una pieza de $12\times12$ se ganan tres unidades. Así se realizan todos los enteros entre cero y $m+6$, pues los intervalos $[0,m]$, $[5,m+3]$ y $[10,m+6]$ no dejan huecos. Se alcanza $\lceil T/4\rceil$ y se respeta el límite de 27 cuadrados reservados por unidad.

Esto completa (6) y la demostración. $\square$

## 6. Controles

El [programa](control_ajustes_de_sombras.py) usa [tres funciones del control de Dos caídas con unitarios](control_dos_caidas_unitarios.py). El [registro](ajustes_de_sombras.log) incluye 10979 particiones con posiciones libres, 13340 pares de dimensiones, 67 tableros con rectángulos y seis ejemplos con 32 dobles y de seis a ocho unitarios. Para estos últimos se contrasta toda la serie grado por grado, contando divisores de los maximales y complementos generadores por cardinalidad. Los controles no intervienen en la prueba.
