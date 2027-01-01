# Un triángulo de Sperner y restricciones con seis pesos libres

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Un criterio para cualquier geometría de rango tres

Usamos los perfiles y las pruebas A y B de
[Cilindros por color](CILINDROS_POR_COLOR.md).
En rango tres, $T$ tiene $n\ge1$ puntos de un peso común
y $Q$ tiene $m$ puntos de pesos individuales, que llamaremos libres.
El perfil $P$ tiene cantidades $c_i(P)$ sobre $T$ y conjuntos $P_i$ sobre $Q$
en los tres colores. Se pide $c_i(P)+|P_i|>0$ para cada color.
La familia no tiene repeticiones.

Al restringir, siempre se conserva $T$ completo.
Se borran de cada perfil los puntos libres exteriores,
se descartan los perfiles que pierden un color y se quitan repeticiones.
Si la restricción no tiene rango tres se pide la serie cero,
como en la fórmula (5) de Cilindros por color.
También usaremos el caso sin puntos libres,
en que basta comparar la serie a peso común uno.

Dos perfiles son **compatibles** si se pueden asignar identidades a las letras
de $T$ en ambos perfiles de modo que los cambios de color no hagan ciclos.
Las asignaciones pueden variar de una pareja a otra.
Equivale a que haya un orden $y,x,z$ en el que todos los cambios
de los puntos libres avancen y
$$
            c_y(P)\ge c_y(V),\qquad c_z(P)\le c_z(V)                \tag{1}
$$
para el paso de $P$ a $V$.
En efecto, se pueden repartir las mismas letras de $T$ en ese orden
en los dos perfiles, sin que ninguna retroceda.
Es la compatibilidad de CPCOX2.

**Teorema candidato SPUNX1.**
Para una matroide simple de rango tres arbitraria, una familia es válida
para todos esos pesos si y solo si lo es en cada restricción a $T$
y hasta seis puntos libres.
En particular, hay un ensayo con un número polinómico de operaciones
en $n,m$ y el tamaño de la familia dada.

Más precisamente, es necesario y suficiente lo siguiente.

* Todas las parejas de perfiles son compatibles.
* En cada restricción a $T$ y hasta tres puntos libres se cumple la prueba B.
* En cada restricción a $T$ y hasta seis puntos libres se cumple la prueba A
  solo para peso común uno y demás pesos libres iguales a $n+1$.
  Aquí el peso del punto cuyo cruce se ensaya es cero o infinito,
  como pide A.

**Teorema candidato SPUNX2.**
Para la matroide uniforme de rango tres basta y es necesario
que todas las parejas sean compatibles y
$$
                  |\mathcal F|=\binom{n+m-1}{2}.
$$
En particular, con el peso común solo hace falta buscar una clique
del cardinal indicado en el grafo de perfiles compatibles,
sin identificar globalmente los puntos de $T$.
En el §4 se deduce por un triángulo de Sperner.
Es el análogo de [Fibras de tipos](FIBRAS_DE_TIPOS.md), FTUPX2,
en el caso uniforme con un peso repetido.

## 2. La condición de cruce en pocas letras

La validez se hereda al restringir.
Basta anular los pesos exteriores en la igualdad de numeradores
de las fórmulas (4) y (5) de Cilindros por color, como se justifica en su §2.
Por CPCOX1 y CPCOX2, todas las condiciones precisas de SPUNX1 son necesarias.

Además, si se sabe la validez en todas las restricciones enunciadas,
todas las parejas originales son compatibles.
En efecto, para dos perfiles conserve un representante libre
de cada flecha distinta de cambio y, por cada color donde exista,
un representante libre que no cambie.
Si hay como máximo tres flechas, esto requiere a lo sumo seis puntos libres.
Ambos perfiles conservan todos sus colores
y la compatibilidad es la misma por (1).
Si hay más de tres flechas, ya hay un ciclo.
Un ciclo de longitud tres conserva por sí mismo todos los colores.
En un ciclo de longitud dos, añada un representante libre del tercer color
en cada perfil que no lo tenga sobre $T$.
Así se obtendría una pareja incompatible en una restricción ensayada,
con a lo sumo cuatro puntos libres.

Probamos ahora la suficiencia de las condiciones precisas para la prueba A completa.
Fije dos perfiles $P,V$ y un punto libre $p$ que cambia.
Si la flecha sale del primer color del orden,
el perfil de partida con $p$ borrado domina la anchura del otro en ese color.
Esto se sigue de (1).
De modo análogo el perfil final con $p$ borrado domina en la última
si $p$ llega a ella.
En las dos coordenadas ajenas a su propio cilindro cada perfil ya domina
el cruce de ambos.
Por tanto una flecha que salta del primer al último color
permite cubrir el cruce con los propios perfiles $P,V$.
Para una flecha entre vecinos podemos invertir los perfiles y el orden
de modo que $p$ pase del primero al segundo, $y\to x$.
Solo falta el testigo en el grupo que da a $p$ el color $x$.

Borre todos los demás puntos libres que salen de $y$.
Quedan, en el orden de coordenadas $x,y,z$,
$$
       P=(A\cup I,B\cup\{p\},C),\qquad
       V=(A\cup\{p\},B,C\cup I).                                    \tag{2}
$$
Se muestran solo las partes libres.
Ambos perfiles conservan todos sus colores porque el color $y$ de $V$
ya era no vacío contando $T$, y en $P$ se conserva $p$.
Se busca un perfil $R$ con partes libres
$$
       (A\cup I\cup\{p\}, B,C)                                      \tag{3}
$$
y cantidades sobre $T$ que dominen por coordenadas
$$
                        (c_x(P),c_y(V),c_z(P)).                      \tag{4}
$$
Cualquier extensión de este perfil al conjunto original sirve.
En efecto, al borrar $p$ al testigo le pedimos las anchuras
del color $x$ de $P$, del $y$ de $V$ y la menor de las dos del $z$,
que es la de $P$. Ninguna de estas tres depende de los puntos borrados.

Si la restricción de (2) tiene a lo sumo seis libres,
la prueba A con los pesos indicados obliga a (3) y (4).
La caja de cruce tiene sus tres lados positivos.
Un testigo en el grupo $x$ contiene a $p$ en ese color.
Tras quitarlo, debe tener por lo menos $|A\cup I|,|B|,|C|$
puntos libres en los respectivos colores,
porque la masa entera de $T$ no basta para sustituir un punto libre.
Todos estos cardinales son exactos por la suma.
Se obtiene (4) y el paso de $P$ al testigo en los libres
tiene el cambio $p:y\to x$ y ninguna variación neta adicional.
Los cambios restantes tendrían entrada igual a salida en cada color,
de modo que la compatibilidad los excluye.
Esto prueba (3).

Suponga ahora que falta el testigo y que quedan más de seis libres.
Reduzca el conjunto de libres manteniendo $p$, la presencia de los dos perfiles
de (2) y la ausencia del testigo, hasta un conjunto mínimo.
Los símbolos de (2) y (3) designarán ahora las partes conservadas.
Para cada punto $q$ de una clase de (3) con dos o más puntos libres
hay en la restricción mínima un perfil que difiere de (3) solo en $q$
y satisface (4). En efecto, si $q=p$ sirve $P$.
En otro caso al borrarlo aparece el testigo por minimalidad
y tomamos una extensión. La única excepción posible es que $P$
pierda el color $x$ al borrar el único punto libre que le daba ese color,
con $c_x(P)=0$. En tal caso sirve $V$, pues no queda ningún punto de $I$
y la cota exigida en $x$ es cero.
En todos los casos se difiere realmente en $q$ por ausencia del testigo.
Dos puntos de una misma clase de (3) no pueden cambiar al mismo destino,
cada uno en su propio perfil. Habría un ciclo de longitud dos al comparar ambos.
Cada clase tiene entonces a lo sumo dos libres.
Se llega al caso de seis o menos ya resuelto.
Esto prueba A.

## 3. Las clausuras

Para $S\subseteq Q$ sea $J_S$ la unión con peso común uno,
infinito en $S$ y cero en el resto de los libres.
Cada caja no vacía en ella ya aparece para algún $D\subseteq S$
de tamaño a lo sumo tres. Basta retener un representante por cada color
que haya recibido peso infinito.

Si $S$ tiene rango tres basta usar una base en $S$.
Su unión ya llena el ortante por la prueba B.
Si $S$ es colineal y tiene al menos dos puntos,
todas sus parejas dan la misma unión.
En efecto, dos parejas que comparten un punto están contenidas en una terna
de la misma recta si son distintas, y por B los tres conjuntos dan series iguales,
pues la clausura es la misma.
Por inclusión las uniones coinciden. Dos parejas disjuntas
se enlazan con una que toca a ambas.
Por tanto todas las ternas de $S$ dan también esa unión,
y todo subconjunto menor tiene su unión incluida en ella.
Por el argumento de los representantes se tiene la misma unión para $S$.
Esto prueba B en todos los casos, y CPCOX1 concluye SPUNX1.
La cota polinómica sigue de enumerar las restricciones
y aplicar los ensayos del §3 de Cilindros por color con a lo sumo seis libres.
$\square$

## 4. El triángulo en el caso uniforme

Resta probar la suficiencia de SPUNX2.
Por compatibilidad, perfiles diferentes dan sitios distintos a pesos uno.
En efecto, al identificar las letras para esa pareja,
un cambio no trivial con entrada igual a salida en cada color tendría un ciclo.
Así están presentes todas las composiciones positivas de $n+m$ en tres partes.

Al borrar un punto libre se conserva la compatibilidad
y siguen presentes todas las composiciones positivas de la suma restante.
Para una composición $v$ de esa suma, tome los tres perfiles
de composiciones $v+e_i$ antes del borrado.
Si el punto tiene color $j$ en uno de ellos, también lo tiene en el de índice $j$.
En efecto, el paso desde el perfil de índice $i\ne j$ al de índice $j$
es un flujo acíclico de una unidad desde $i$ a $j$,
que no puede sacar una letra de $j$.
Borrando el punto en el perfil de índice $j$ se obtiene $v$.
La compatibilidad se conserva porque se pueden quitar flechas.
Esto se puede iterar.

Para dos perfiles $P,V$ con orden $y,x,z$ como en (1),
quite los puntos libres que pasan directamente de $y$ a $z$.
Se conservan los tres colores en ambos perfiles, como en (2).
En la restricción, escriba sus partes libres en el orden $x,y,z$ como
$$
        P=(A\cup I,B\cup J,C),\qquad V=(A\cup J,B,C\cup I).
$$
Ponga
$$
 (c_y(P),c_z(P))=(b+Y,c),\qquad (c_y(V),c_z(V))=(b,c+Z).
$$
Son $Y,Z\ge0$. Al invertir los perfiles e intercambiar $y,z$ si hace falta,
supondremos $Y\le Z$. Ponga $a=n-b-c-Y=\max(c_x(P),c_x(V))$.
Buscamos un perfil con libres $(A\cup I\cup J,B,C)$
y cantidades de $T$ al menos $(a,b,c)$.
Si $A\cup I\cup J$ es vacío y $a=0$ el color $x$ faltaría ya en $P$,
de modo que la composición mínima pedida
$$
                    u=(|A\cup I\cup J|+a, |B|+b, |C|+c)
$$
es positiva en todos los casos.

Para $t=(t_x,t_y,t_z)$ entero no negativo de suma $Y$,
sea $W=W(t)$ el perfil presente de composición $u+t$.
Al pasar de $P$ a $W$ solo $y$ puede perder cantidad total,
contando tanto letras comunes como libres.
En efecto, la variación en $x$ es $|J|+t_x$ y en $z$ es $t_z$.
De $V$ a $W$ solo $z$ puede perder cantidad total,
pues la variación en $x$ es $|I|+Z-Y+t_x$ y en $y$ es $t_y$.
En un flujo acíclico toda flecha se alcanza desde una fuente de pérdida neta,
de modo que en el primer paso no hay flechas hacia $y$
y en el segundo no las hay hacia $z$. Por tanto
$$
            W_y\subseteq B\cup J,\quad c_y(W)\le b+Y,\qquad
            W_z\subseteq C\cup I,\quad c_z(W)\le c+Z.               \tag{5}
$$
Se usa la identificación de las letras de $T$ por separado en cada paso.

Los conjuntos $W_y,B$ están anidados.
En otro caso un punto de $B$ pasaría a $x$ y uno de $J$ llegaría a $y$
en el paso desde $V$, formando un ciclo.
Aquí se usa (5) para descartar que el punto de $B$ pase a $z$.
Análogamente están anidados $W_z,C$, ahora comparando con $P$.
Considere
$$
                     f=|W_y|-|B|,\qquad g=|W_z|-|C|.
$$
Basta lograr $f=g=0$ porque se obtendrán las clases libres pedidas
y las cantidades de $T$ serán $(a,b,c)+t$.

En el lado $t_y=0$ se cumple $f\le0$.
En efecto, de $V$ a $W$ el único posible aumento neto es en $x$,
por lo que no sale ninguna flecha de $x$ y ningún punto de $J$
puede entrar en $y$. De modo análogo $t_z=0$ implica $g\le0$.
En el lado $t_x=0$ se cumple
$$
                         g<0\ \Longrightarrow\ f+g\ge0.             \tag{6}
$$
En efecto, si se pierde un punto de $C$, pasa de $z$ a $x$
en el cambio desde $P$. No puede salir ninguna flecha de $x$
porque no se puede ir a $y$ y volver a $z$ haría un ciclo.
Así $c_x(W)\ge a$. Esta cantidad es $a+t_x+f+g$, lo que da (6).
En el vértice $t_y=Y$ se tiene $f\ge0$ por (5).
Para $Y=0$ estas observaciones ya dan $f=g=0$.

Si $Y>0$, subdivida el triángulo por la retícula unitaria.
En dos vértices vecinos cada uno de $f,g$ difiere a lo sumo en uno.
En efecto, el cambio total es una unidad entre dos colores.
El flujo acíclico consiste en un camino simple de una unidad,
así que cada color gana y pierde a lo sumo una letra.

Si no hay cero simultáneo, asigne las siguientes etiquetas.

* Etiqueta $y$ si $f>0$.
* Etiqueta $z$ si $f\le0$, $g\ge0$ y $t_z>0$.
* Etiqueta $x$ en el resto.

No se usa $y$ en $t_y=0$ ni $z$ en $t_z=0$.
En $t_x=0$ si $f\le0$ se tiene $g\ge0$ por (6).
En ese caso $t_z=0$ obligaría a $t_y=Y$, por lo que $f=0$
y también $g=0$, contradicción.
Así tampoco se usa $x$ en $t_x=0$.
Por el lema de Sperner hay un triángulo elemental tricolor.
En efecto, hay un número impar de aristas de etiquetas $x,y$ en la frontera,
contando los cambios en el lado $t_z=0$, y las aristas interiores
se cuentan dos veces al sumar en los triángulos elementales.
Solo los tricolores contribuyen un número impar.

En los vértices de etiquetas $x,z$ de ese triángulo se tiene $f=0$
por vecindad al de etiqueta $y$.
En el de etiqueta $z$ resulta $g>0$.
En el de etiqueta $x$ se tiene $g<0$,
pues $g>0$ requeriría $t_z>0$ y daría etiqueta $z$.
Esto es imposible en vértices vecinos.
Se obtiene el cero simultáneo y el perfil buscado.

Para aplicar la prueba A, las flechas $y\to z$ ya se resolvieron en el §2.
En las flechas $y\to x$ el perfil hallado, extendido a los puntos borrados,
sirve como testigo en el grupo $x$, y en las $x\to z$ sirve también
en ese mismo grupo al invertir los perfiles.
El otro testigo es el perfil inicial o final respectivo,
como en el §2.
Así se cumple A y CPCOX4 da SPUNX2. $\square$

## 5. Dos límites del criterio de clique

**Observación candidata SPUNX3.**
Si se admiten dos clases de peso repetido y se permutan por separado
sus letras al comprobar la compatibilidad de cada pareja,
el cardinal y la compatibilidad dejan de bastar incluso en rango tres.
Falla también la extensión de SPUNX2 a todo rango con una sola clase repetida.

Para el primer caso tome el uniforme de rango tres en cuatro puntos,
dos de peso $a$ y dos de peso $b$, con $0<a<b$.
Las cantidades de las dos clases son $(0,1,1)$ y $(1,0,1)$.
Use ese perfil y sus dos rotaciones simultáneas.
Dan el cardinal tres y cada paso cíclico entre perfiles tiene como cambios
una letra de cada clase a lo largo de un camino dirigido de dos flechas.
Las cajas tienen lados $(b,a,a+b)$ y sus rotaciones.
El tamaño de su unión es
$$
                 3ab(a+b)-3a^2b+a^3=2ab(a+b)+a(b-a)^2.
$$
Excede al número de bases de la expansión, que es $2ab(a+b)$.
Este número es el tamaño requerido del ideal
porque al evaluar el vector $h$ en uno quedan las bases del dual,
en biyección con las de la expansión.

Para el segundo caso tome el uniforme de rango cinco en seis puntos,
cuatro de peso común dos y dos de peso individual uno cada uno.
Escriba las cantidades comunes y luego los colores de los dos libres.
Se da el cardinal requerido de cinco perfiles.

| Perfil | Cantidades | Colores |
| --- | --- | --- |
| 1 | 00112 | 12 |
| 2 | 11011 | 13 |
| 3 | 11101 | 42 |
| 4 | 11101 | 43 |
| 5 | 11011 | 43 |

Para las parejas $12,13,14,15,23,24$ sirven en ese orden
las listas de colores $45231,35142,51423,52314,14325,12435$.
Para las cuatro restantes sirve $12345$.
En cada caso las flechas de los libres avanzan y en cada prefijo
de la lista las cantidades comunes acumuladas no aumentan.
Esto asegura compatibilidad, repartiendo las cuatro letras comunes
en el orden dado en ambos perfiles.
Las anchuras son
$$
            (1,1,2,2,4),\ (3,2,1,2,2),\ (2,3,2,1,2),
            (2,2,3,1,2),\ (2,2,1,3,2).
$$
Por inclusión y exclusión el tamaño de la unión es
$112-80+48-16+2=66$.
El de las bases es $2\cdot2^4+4\cdot2^3=64$.
$\square$

## 6. Controles

El [programa](sperner_en_el_uniforme.py) usa funciones de
[Cilindros por color](cilindros_por_color.py), Python 3.10 o posterior
y aserciones activas. El [registro](sperner_en_el_uniforme.log)
puede reproducirse así.

~~~sh
python3 -B sperner_en_el_uniforme.py | diff - sperner_en_el_uniforme.log
~~~

Para SPUNX1 se comparó el criterio con las pruebas de CPCOX1
en 1414 familias de cuatro puntos. Coincidieron, con 52 positivas.
Se añadieron tres ejemplos no uniformes por el método de intervalos de CPCOX3,
incluido Fano, y nueve omisiones de un perfil detectadas por el criterio.

Para SPUNX2 se enumeraron todas las cliques con el cardinal completo
para $(n,m)$ igual a $(2,2),(2,3),(3,1),(3,2)$,
con $42,1458,10,320$ familias respectivamente.
Se comprobaron los cruces formales y las condiciones del triángulo
para cada pareja, usando un orden compatible.
Se añadieron dos familias por listas con nueve y doce puntos de peso común.
En total se recorrieron 69 368 vértices de 33 066 triángulos,
incluidos los de lado cero. El mayor lado fue nueve.
Los cálculos no intervienen en las demostraciones.
