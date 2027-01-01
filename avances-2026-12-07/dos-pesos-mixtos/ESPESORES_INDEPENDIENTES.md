# Cuándo los espesores independientes obligan a insertar puntos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Use los sitios de [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §1.
Los pesos pueden ser reales positivos.
La simplificación de rango tres tiene $m$ puntos, rectas $R$ de masa $w_R$, a lo sumo $K$ puntos por recta y $f_p$ rectas por punto $p$.
Hay $h=1-m+\sum_R(|R|-1)$ sitios y $d$ alturas distintas en el eje elegido.
Cada sitio tiene coordenadas positivas de suma $n=\sum_p a_p$.
Se exige la identidad de numeradores de esa nota.

Use las filas de mayor a menor altura y los caminos del §2.
Fije una recta completa $L$ con $s$ puntos.
Suponga que $s\ge3$ o que para cada $x$ exterior hay algún $p\in L$ con recta $\{p,x\}$.
Pida a los caminos lo siguiente.

- El camino de $L$ termina en $B$.
- Para $p\in L$, todo camino de otra recta por $p$ termina en una copia de $a_p$.

Se distinguen las copias aun si hay empates de masas.

**Teorema candidato a mano.**
Con $r=m-s$, suponga que no hay relación
$$
   0\ne v\in\mathbb Z^d,\qquad v\cdot b=0,\qquad
   \|v\|_\infty\le (h+1)2^r .                                    \tag{1}
$$
Aquí $b$ es el vector de espesores del eje.
Entonces $d=r$, $B=w_L$ y los espesores son exactamente los pesos exteriores en algún orden.
En cada fila se recupera la lista de grupos de la contracción sobre los puntos anteriores con una parte adicional por cada esquina heredada, de masa igual a su edad.
Con pesos enteros, todos los sitios son enteros.
La misma conclusión vale si en lugar de excluir (1) se cumple $\operatorname{rg}(D\mid E)=\operatorname{rg}D$ para las matrices del §2.

La cota sobre relaciones se aplica aquí a los espesores.
El argumento no requiere independencia de los pesos ni una cota previa sobre $d$.
En particular, hay que descartar que un peso exterior sea suma de varios espesores.
Esto se hace en el §4.

**Corolario candidato a mano.**
Para cualquier elección de caminos, $\operatorname{rg}D\ge m-K$.
Si $d>m-K$, entonces
$$
                       \operatorname{rg}(D\mid E)>m-K .
$$
Si además $\operatorname{rg}D=m-K$, hay una relación (1) con $r=m-K$.
Cuando $d=m-K+1$ y se cumple la hipótesis sobre los pesos de Descenso por fracciones, (1) de aquella nota, en todos los casos $E$ tiene rango columna completo.
Los caminos determinan todos los espesores como formas racionales de los pesos.
Esto no asegura que esas formas sean enteras ni que existan los sitios.

## 2. Sistema sin la variable inicial

Los espesores $b_j$ son las diferencias entre alturas consecutivas, incluida la última diferencia hasta cero.
Ponga $B=n-\sum_j b_j$ y $M_j=B+\sum_{i<j}b_i$.
En una fila ordene las esquinas por abscisa creciente, $(x_i,y_i)$ para $1\le i\le k$, con $x_0=y_{k+1}=0$.
Las masas de los huecos son $u_i=M_j-x_{i-1}-y_i$ para $1\le i\le k+1$.
Son positivas y
$$
              \sum_i u_i=M_j+\sum_{i=1}^k(M_j-x_i-y_i).
$$
El segundo sumando de la derecha suma las edades.
Cada sitio nace como esquina en su propia fila y permanece durante un intervalo de filas de duración total $\ell$.
La edad en una fila es la suma de los espesores desde el nacimiento hasta la fila anterior.
Cada fila tiene al menos una esquina nueva.

En símbolos de masas positivas vale
$$
 \sum_R[w_R]-\sum_p(f_p-1)[a_p]
    =[B]+\sum_{j,u}([u+b_j]-[u])-\sum_{\text{sitios}}[\ell].          \tag{2}
$$
Por [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §4, las flechas $u+b_j\to u$ se descomponen en caminos desde las rectas y duraciones hasta $B$ y los pesos con las multiplicidades indicadas.
Se admiten caminos sin flechas.
En las ecuaciones de caminos sustituya $B=n-\sum_j b_j$.
Resulta
$$
                               D a= E b.                               \tag{3}
$$
Cada fila de $D$ toma el indicador de la recta de origen, o cero para una duración, y resta el unitario del destino, o el vector de unos para $B$.
En $E$ se cuentan los pasos de cada fila y se resta el indicador de las filas de la duración si la hay.
Para el destino $B$ se resta además el vector de unos.
Así $|D_{ij}|\le1$, $|E_{ij}|\le h+1$.

## 3. Las columnas

Con los destinos prescritos en el teorema quedan agotados $B$ y las copias de los puntos de $L$.
Las demás fuentes son duraciones y rectas disjuntas de $L$.

Se pueden expresar los pesos exteriores como formas enteras $A_x$ de los espesores.
En efecto, si faltan los puntos de un conjunto no vacío $H$, necesitan $\sum_{x\in H}(f_x-1)$ destinos.
A lo sumo $\sum_{x\in H}(f_x-s)$ rectas disjuntas de $L$ tocan $H$, pues por cada punto exterior pasan $s$ rectas distintas que tocan $L$.
Algún destino de $H$ tiene como fuente una duración o una recta con todos sus puntos ya expresados.
Su ecuación da la forma buscada por sustitución.
Las $r$ ecuaciones elegidas son triangulares con diagonal $-1$ en los exteriores.
Las columnas de $D$ sobre $L$ son nulas.

Tras $i$ sustituciones la suma de las normas máximas de las formas obtenidas es a lo sumo $(h+1)(2^i-1)$.
En cada paso se añade a lo sumo esa suma anterior más $h+1$.
Por tanto cualquier ecuación restante, al sustituir, da una relación de norma a lo sumo $(h+1)2^r$.
Si se excluye (1), todas son identidades de formas.
La condición alternativa de rango da lo mismo, pues las $r$ filas elegidas generan las filas conjuntas.

Sea $\lambda_j$ el número de pasos de espesor $b_j$ en el camino de $L$.
Fije $j$ y denote por $c_x$ el coeficiente de $b_j$ en $A_x$.
El camino de $L$ da $q=\sum_{x\notin L}c_x=1-\lambda_j$.
Las otras rectas por cada $p\in L$, al quitar $p$, particionan los exteriores.
En cada parte la suma de coeficientes es el número de pasos de esa fila, luego $0\le q\le1$.

Si cada exterior aparece solo en alguna parte, todos los coeficientes son no negativos.
En el otro caso $s\ge3$.
Si el mínimo fuese $c_x=-u<0$, las otras contribuciones en cada una de las $s$ rectas por $x$ que tocan $L$ sumarían al menos $u$.
En cada recta por $x$ disjunta de $L$ la suma total sería al menos $-u$, por el coeficiente del destino y los pasos no negativos.
Así, al quitar $x$, las demás contribuciones en ella sumarían al menos cero.
Se obtiene $q+u\ge su$, imposible con $q\le1$ y $u\ge1$ entero.

Cada columna es por tanto un unitario o cero.
En el segundo caso $\lambda_j=1$ y en el primero $\lambda_j=0$.

## 4. Por qué no se puede dividir un punto

Use una etiqueta inicial por punto de $L$ y una etiqueta nueva por cada fila $j$.
Dé a la etiqueta $j$ peso $b_j$ y asígnela al punto de su columna unitaria.
Si la columna es cero, asígnela a un punto fijo $p_0\in L$.
Dé a cada etiqueta inicial el peso de su punto menos los espesores asignados a ese punto.
Este peso auxiliar puede ser negativo.
Cada punto exterior tiene alguna etiqueta porque su peso es positivo.

Identifique cada punto con el conjunto de todas sus etiquetas y cada recta con la unión correspondiente.
Represente $B$ por el conjunto inicial y cada duración por su intervalo de etiquetas nuevas.
Los caminos son ahora identidades entre vectores indicadores.
Para los que salen de rectas por $p\in L$ distintas de $L$, se cancela el mismo punto $p$.
Para el de $L$ la diferencia con $B$ consta de las columnas nulas.
Los demás usan las identidades del §3.
Al recorrer cada camino desde el destino hasta la fuente se agregan etiquetas una a una.
Como la fuente es un conjunto, no hay repeticiones ni siquiera en las etapas intermedias.
Así (2) vale también en símbolos de conjuntos de etiquetas, tomando para cada hueco el conjunto de su aparición particular en el camino.
La etiqueta de la fila está ausente del propio hueco.

Antes de la fila $j$ llame $P$ al conjunto de etiquetas iniciales y de filas anteriores.
Por inducción, los huecos de filas anteriores solo usan etiquetas anteriores a sus filas.
Para $\tau\in P$ cuente en (2) los conjuntos que contienen a la vez $\tau$ y $j$.
El miembro izquierdo da uno.
Si las etiquetas son de puntos distintos, cuenta la recta que los une.
Si pertenecen al mismo punto $p$, da $f_p-(f_p-1)=1$.
Las filas posteriores dan cero neto, pues añaden una etiqueta distinta de las dos.
Una duración que contiene ambas representa una esquina heredada en esta fila cuya edad contiene a $\tau$.
Aquí la edad es el intervalo anterior a $j$ dentro de la duración.
Por tanto
$$
 \#\{\text{huecos de esta fila con }\tau\}
       =1+\#\{\text{edades de esta fila con }\tau\}.
$$
Multiplique por el peso auxiliar de $\tau$ y sume en $P$.
Las etiquetas de $P$ pesan $M_j$ y las edades solo usan etiquetas de $P$.
Por la suma de los huecos del §2, las contribuciones de etiquetas posteriores tienen suma cero.
Todas esas etiquetas pesan estrictamente más de cero.
Así cada hueco de la fila usa solo etiquetas de $P$, incluso si algún peso inicial fuese negativo.
Cada hueco es no vacío por su masa positiva.

Cuente ahora en (2) los conjuntos que contienen $j$ y **por lo menos una** etiqueta de $P$.
A la derecha queda el número de huecos de la fila menos el de esquinas heredadas.
En efecto, las duraciones que cuentan son exactamente las de esas esquinas.
Resultan uno más el número de esquinas nuevas, al menos dos.
Si $j$ se asignase a un punto con una etiqueta anterior, a la izquierda se obtendría $f_p-(f_p-1)=1$.
Es imposible.

Esto excluye las columnas nulas y la repetición de unitarios.
Luego $d=r$, $B=w_L$ y cada punto tiene una sola etiqueta.
Al contar para cada conjunto no vacío $Y\subseteq P$ los superconjuntos de $Y\cup\{j\}$, la misma igualdad dice que las cuentas de los huecos son las de los grupos de la contracción más las de las edades positivas.
Por resta desde los conjuntos mayores resulta la igualdad de listas con multiplicidades.
Para pesos enteros el eje elegido es entero y se aplica el §2 de Descenso por fracciones.
Queda probado el teorema. $\square$

## 5. Rango y una altura adicional

Sea $V$ el espacio racional de filas de $D$.
En $\mathbb Q^m/V$ use las clases $v_p$ de los unitarios y $v=\sum_p v_p$.
Ponga $S=\{p:v_p\ne0\}$ y $l=|S|$.
En (3), cada clase de recta iguala la de su destino y cada duración tiene clase cero.
El destino $B$ tiene clase $v$.
Si $v=0$, el §3 de Descenso por fracciones da que $S$ es colineal o vacío.
Si $v\ne0$, reste de las incidencias con $S$ las rectas con suma de clases no nula.
Se obtiene
$$
 l-1=\sum_{R\cap S\ne\varnothing}(|R\cap S|-1)
       +\#\{R:R\cap S\ne\varnothing,\ \sum_{p\in R}v_p=0\}.
$$
Si $S$ no es colineal, la suma sola es al menos $2l-3$, pues tres puntos no colineales aportan tres y cada punto adicional aporta al menos dos.
Esto es imposible para $l\ge3$.
Por tanto también aquí $S$ es colineal.

Así $\operatorname{rg}D\ge m-K$.
En la igualdad hay exactamente $K$ clases no nulas linealmente independientes.
Los puntos correspondientes forman una recta completa $L$.
La clase de $L$ solo puede terminar en $B$ y las otras rectas por cada $p\in L$ solo en copias de $a_p$.
Si $K=2$, todas las rectas son de dos puntos.
El teorema da las dos conclusiones del corolario para $d>m-K$.

Suponga ahora $d=m-K+1$ y la exclusión de relaciones entre pesos de norma máxima a lo sumo $m!(h+1)^m$.
Si $\operatorname{rg}E<d$, tome una base de filas de $E$ y agregue de a una las demás filas.
Cada dependencia resultante usa a lo sumo $d\le m$ filas.
Se puede tomar con coeficientes enteros de módulo a lo sumo $(d-1)!(h+1)^{d-1}$ por cofactores de un menor de rango máximo, incluido el menor vacío.
Aplicada a $D$, da un vector ortogonal a $a$ dentro de la cota excluida, luego da cero.
Así $\operatorname{rg}(D\mid E)=\operatorname{rg}E<d$, contra lo ya probado.
Esto termina la demostración. $\square$

**Clases de pesos.**
El mismo argumento de $v\ne0$ funciona en cualquier grupo abeliano.
En particular, si un subgrupo aditivo de los reales contiene los espesores y no contiene $n$, los puntos cuyos pesos están fuera del subgrupo son colineales.
Cuando constituyen una recta completa de al menos tres puntos, con clases distintas entre sí y distintas de la clase de $n$, los destinos del teorema son automáticos.

## 6. Alcance

El resultado no construye las filas.
Con más alturas y dependencias entre espesores, una ecuación de masas puede ser cierta sin ser identidad de formas.
El §3 usa esa distinción antes de discutir los signos.

El [programa](control_espesores_independientes.py) y su [registro](espesores_independientes.log) dan controles finitos ajenos a la prueba.
