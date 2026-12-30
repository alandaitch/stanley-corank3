# Revisión de Colores con puntos borrados en un plano proyectivo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Cota y extensión

Revisé [Colores con puntos borrados](COLORES_CON_PUNTOS_BORRADOS.md), en adelante CP, y las reglas de [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), en adelante OS. Escribí el [control independiente](revision_colores_con_puntos_borrados/prueba.py) antes de consultar el del autor.

Si hay un color unitario, cada punto borrado está en una única recta por ese punto especial. Completar con un mismo color distinto del especial en el resto de cada recta basta porque las rectas que evitan el punto especial no pueden tener los tres colores. Si dos clases están en una recta, esa recta no tiene ningún punto de la tercera clase. Al completar como en CP todas las demás rectas solo encuentran un punto en la primera. Las dos construcciones preservan la coloración dada.

Para $b,c\ge2$ sin unión colineal, la familia de rectas de $B$ a $C$ no puede pasar por un punto fijo, incluso si ese punto pertenece a $B$ o a $C$. Así se obtienen tres rectas cuyos tres cruces son distintos. Su unión tiene $3q$ puntos y evita a $A$, lo que da (2). En los dos haces del §2 las rectas que contienen puntos de $B$ fuera de $L$ dejan a $A$ fuera de sus cruces. Cada punto exterior a $L$ pertenece a exactamente una recta de cada haz. Esto justifica (3) también cuando hay puntos borrados en las intersecciones.

Para $a\ge n_0/3$ se cumplen $a>q-1$ y $a>q^2/4$. Los extremos usados al acotar $2x(q-2x)$ salen de $1\le x\le4q/9$, pues $2q^2-27q+108>0$. Se tiene $8q^2/81>q-4$ por discriminante negativo. En la segunda alternativa $a\le(q-1)^2$ da $a-q+1\le(q-1)(q-2)<(q-3/2)^2$. Para el extremo superior de $y$ comprobé $11q^2-108q+189\ge0$ desde ocho y $a-q+1\ge10$ en orden siete. El mínimo de los dos valores de $y(2q-3y)$ en $3/2,5q/9$ supera $2q-5$ desde siete. En los órdenes tres a seis el único caso de (5) es $(q,a,i,j)=(5,8,3,3)$. Se fuerza $b=c=8$. Al intercambiar las clases que cortan $L$ se exigirían cuatro puntos de cada una en una recta de seis.

## 2. Inextensibilidad al agregar un solo punto

El ejemplo del §4 da una propiedad más fuerte. **Cada punto borrado es imposible de pintar por separado**, sin decidir nada sobre los demás. Si $x$ es interior al lado $uw$, el propio lado contiene $B,C$ y prohíbe $A$. La recta $vx$ contiene $v$ y otros $q-1$ puntos distintos de $v,x$ fuera de los tres lados, luego prohíbe $B$. Tome un punto $y$ interior a $uv$. La recta $xy$ corta los tres lados en tres puntos distintos y contiene $q-2\ge1$ puntos de $A$. Como $y$ es de $B$, prohíbe $C$. Para el lado $vw$ se intercambian $u,v$.

En orden dos la exactitud no se reclama. Con dos o más borrados quedan a lo sumo cinco puntos y alguna clase es unitaria. En todo orden mayor la construcción anterior da la primera cantidad posible de borrados sin extensión.

## 3. Árbol de etiquetas

El §4 de OS asegura que cada conjunto de rango tres es recibido una vez y que no puede haber una recta tricolor en la etiqueta de un nodo. El argumento del §5 de CP usa solo estas condiciones y la regla de los hijos. El déficit aumenta estrictamente al descender. Para $d<q$ el teorema de CP es aplicable y, en el caso del punto único, cada otro color presente abarca al menos $q-d$ puntos de una recta por él. La unión de esos dos colores tiene al menos $2(q-d)\ge q+1-d$ puntos. La misma cota $q+1-d$ vale al unir cualquiera con el unitario y en el caso de dos clases sobre una recta.

La etiqueta de un hijo con déficit a lo sumo $q$ supera el tamaño de una recta. En cada antepasado faltan a lo sumo $q-d$ puntos adicionales para llegar a la etiqueta de ese hijo. No pueden faltar dos partes, así que solo el siguiente paso del camino puede contener la etiqueta entera. El antepasado mismo no la recibe al faltar una parte. Esto obliga a que el hijo sea interno.

Para $U=\Pi\setminus L$, en un nodo de etiqueta $U\cup X$ donde $U$ es monocromático, el color de $U$ no puede aparecer en $X$ porque $L$ ya tiene los otros dos. Si en $U$ hay dos colores, dos puntos del tercero en $X$ darían dos haces con todos sus cruces en $U$, lo que fuerza la monocromía. El tercer color es por tanto unitario. Al sumar $|X|$ menos los tamaños sobre $L$ de los hijos conservados se obtiene $q+1$ por cancelación. El receptor único aporta $|Z|$, los nodos de la primera forma cero y los de la segunda uno cada uno. Si $X$ es unitario y el nodo de la segunda forma no tiene hijo conservado, su aporte sigue siendo uno. No hace falta presuponer que la etiqueta $U$ deba ser interna en todas las ramas.

## 4. Igualdad y segunda lectura

Para $n_1=q^2-q+3$ sigue valiendo $n_1/3>q^2/4$. En el caso colineal del §6 se usa que $2x(q-x)$ crece estrictamente hasta $q/2$. Si $x=1$, las igualdades dejan exactamente un punto de $B$ fuera de $L$ y la unión de los tres lados ya contiene todos los puntos que no son de $A$. En el caso no colineal las dos cotas de intervalo de CP para $q\ge9$ son válidas, incluida la igualdad $2q^2-27q+81=0$ en nueve. Los extremos de cada parábola dan contradicción estricta.

Verifiqué los pisos de la tabla sin redondear raíces por separado. Para cada entero $a$ evalué
$$
 20\lceil(n_1-a)/2\rceil-30(q^2+a)+\lfloor\sqrt{3600q^2a}\rfloor .
$$
El mínimo se alcanza solo en el primer $a$ del intervalo y vale sucesivamente $11,6,18,3,6,26$. El control verifica además la desigualdad más fuerte $n_1>a+3(q-\sqrt a)^2$ en esos intervalos mediante cuadrados enteros.

Para la recta que evita $B$, recorrí todos los $a\ge b\ge c\ge2$ de la suma indicada con las cotas de haces. Las seis filas con perfiles de CP coinciden y todas fuerzan exactamente dos puntos de $C$ y $q-1$ de $A$ en la recta. En orden tres los lados del triángulo de $C$ exigirían tres parejas disjuntas de otros colores. Cada clase de tres puntos solo aporta una de estas parejas. En orden cuatro con tamaños $7,4,4$, la cota $x^2<2$ excluye la presencia de $B$ en una recta por dos de $C$ al intercambiar las dos clases de cuatro. La tabla obliga a tres rectas distintas desde un punto de $C$ a los otros de $C$, y se precisan otras cuatro hacia $B$. En orden cinco la condición $ij\ge8$ con $i,j<5$ deja como máximo cuatro cruces complementarios, insuficientes para cinco de $C$. Las restantes filas con tamaños iguales y $q>3$ se excluyen por el intercambio en la misma recta.

## 5. Controles

El [registro independiente](revision_colores_con_puntos_borrados/prueba.log) se reproduce desde su carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

El programa forma los planos con coordenadas afines y puntos del infinito. Para los órdenes cuatro y ocho emplea los polinomios $x^2+x+1$ y $x^3+x+1$ sobre el cuerpo de dos elementos. Los controles son auxiliares y los argumentos de incidencia no requieren cuerpos.

* Recorrí en órdenes dos y tres las coloraciones con hasta $2q-2$ borrados, sin distinguir permutaciones de las clases, y construí la extensión de cada una que admitía alguna forma del §1.
* Para exactamente $2q-2$ borrados en órdenes tres y cuatro recorrí las posibles clases menores $C,B$. Al añadir cada punto de $B$ se excluye de $A$ la unión de sus rectas hacia $C$. Si quedan menos puntos disponibles que $a$, esa elección ya es imposible. Las coloraciones que no tienen ninguna forma del §1 coinciden como conjuntos de ternas de clases con las de los triángulos de lado elegido. Son 702 y 3 360 respectivamente.
* En cada orden $3,4,5,7,8,11$ se probaron las tres inserciones en cada punto borrado de 60 ejemplos del §4. Ninguna funcionó, según predice el §2 de esta revisión.
* En cada uno de esos seis órdenes se ensayaron tres árboles abstractos de $q^3$ nodos internos. En una etiqueta se separa un punto y se dividen en dos grupos sus rayos restantes. Se siguen dividiendo los grupos conservando ese punto, y en la primera división se hace recursión además sobre el complemento del punto. El control comprueba el balance de OS, (5), los hijos forzosos y para cada recta las reglas de CP, §5. Los árboles son ensayos del reparto abstracto sin ninguna afirmación sobre su realización por cajas.

Reproduje el registro del autor y cotejé las tablas, los totales de coloraciones y la cuenta de las 702 excepciones en orden tres. Releí el texto íntegro, incluido el §6. No quedaron objeciones.
