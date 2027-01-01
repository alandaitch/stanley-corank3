# Tapas entre grupos de una misma recta de centros

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. En su simplificación
tomamos pesos iguales a las multiplicidades. Fijemos una recta $A$.
Sus puntos se llaman centros y los demás son los $e\ge2$ exteriores,
de conjunto $Q$ y pesos $b_i$. Fijemos un índice $i_*$ de peso
máximo. Sean
$$
            b'=\max_{i\ne i_*} b_i,\qquad P=\binom e2 .
$$
Así $b'$ es el segundo mayor peso exterior, con repeticiones.

**Teorema candidato TEG1, a mano.** Si hay al menos
$$
                           (e+3)P+1                                \tag{1}
$$
centros de peso al menos $b'$, el vector $h$ de independientes de
$N^*$ es una O-sucesión pura. No se pide que se repita un peso.
Los demás pesos de centros son arbitrarios. No se limita el
número de caídas de $h$.

Cada centro agrupa los exteriores según las rectas distintas de
$A$ que pasan por él. Un centro simple tiene todos sus grupos
unitarios en cardinalidad. Extenderemos el método de
[Nivelar escaleras](NIVELAR_ESCALERAS.md), NDE.
Allí se trabaja principalmente con un grupo distinguido por centro.
Aquí se incluyen a la vez todos los grupos no unitarios, sin cota
de masa, en una misma escalera. Se agregan marcas interiores que
contabilizan los productos de las parejas de grupos diferentes.
Así éstos se pueden descontar en los intercambios posteriores.
Además se fija siempre el primer índice $i_*$ en las capas
ordinarias para evitar una cota por el peso máximo.

## 2. Las listas y el tablero

Hacemos las listas siguientes, cada una de ellas con una partición
de $Q$ en grupos $G$ y una base $d$.

* Cada centro no simple da su partición y tiene por base su peso.
* Cada recta sin centro con al menos tres exteriores da un grupo
  con esos exteriores y los demás como grupos unitarios.
  Tiene base cero.

Usamos $[t]=1+\cdots+z^{t-1}$, con $[0]=0$. Para cada grupo
sea $w(G)$ su masa. Como en
[Cambios de un grupo](CAMBIOS_DE_UN_GRUPO.md), CDUG, escribimos
$$
  T(G)=\frac{\sum_{i\in G}[b_i]-[w(G)]}{1-z},\qquad
  C(G)=T(G)-\sum_{\{i,j\}\subseteq G}[b_i][b_j].
$$
Para un grupo de uno o dos puntos vale $C(G)=0$.

Elegimos un centro simple $p$ y usamos el tablero de NDE, §5.
El ancho de la tira es $\sum_i b_i$ y el alto es la masa de los
centros distintos de $p$. Encima se añade la escalera de
las parejas exteriores de ese apartado. La edad es la distancia
mínima hasta una marca avanzando hacia arriba o a la derecha.
Basta obtener en la tira los histogramas siguientes, sumados.

* Cada centro simple distinto de $p$, de peso $c$, pide
  $[c]\sum_i[b_i]$.
* Cada lista pide
  $$
                   \sum_G\big([d][w(G)]+C(G)\big).                 \tag{2}
  $$

En efecto, en el criterio del tablero una recta con exteriores
$G$ distinta de $A$ que evita a $p$ pide $T(G)+[d][w(G)]$,
con $d=0$ si no hay centro. La escalera superior ya aporta
$[b_i][b_j]$ por cada pareja exterior, que pertenece a una sola
de esas rectas. Esto da (2) y permite omitir las rectas libres
de dos puntos.

## 3. Una sola escalera por lista

Sea $S$ la unión de los grupos no unitarios de la lista más
$i_*$, si éste no estaba ya. Ordenamos primero los elementos de
$S$ por grupos consecutivos, empezando por $i_*$ y su grupo.
Ponemos después los exteriores restantes en cualquier orden.
Se trabaja con coordenadas desde uno, $y$ hacia arriba.
Cada exterior tiene su columna de ancho $b_i$.

Para la lista separamos $2+\binom{|S|}{2}$ centros simples
distintos de $p$ de pesos al menos $b'$, que pueden ser
diferentes. Sus pesos se usan uno por capa de protección y
uno por intercambio. Siempre contabilizamos la contribución
ordinaria de estos centros además de (2).

Tomemos el tramo de NDE, §§3–4, con $L=S$ y los demás exteriores
sueltos, de base $d$. Recordemos la construcción antes de añadir
marcas interiores.

1. Al pie se pone una capa ordinaria de protección en el orden
   elegido, con una marca en cada esquina superior derecha.
   Desde su borde superior se miden las alturas siguientes.
2. Se hace una escalera inicial en $S$. La altura de cada columna
   es $d$ más la suma de los pesos posteriores en $S$.
   Fuera de $S$ las alturas son $d$. Se marcan las esquinas
   superiores derechas de las alturas positivas.
3. Se hacen los intercambios de NDE para $S$ y se cierra con otra
   capa ordinaria de protección en el mismo orden que al pie.

Numeremos por posición dentro de $S$ para recordar las condiciones
de contacto del paso 3. Así el primer elemento es $i_*$.
Se recorren $r=2,\ldots,|S|$, moviendo $r$ a la izquierda a través
de $r-1,\ldots,1$ y restableciendo al final de cada recorrido el
orden del prefijo nivelado. En el intercambio de $j$ con $r$, con
peso de capa $c$, las alturas suben en $c$ salvo en la columna de
$j$, que sube en $c-b_r$.
La pareja tiene una sola marca en la nueva esquina superior
derecha del conjunto, y las otras columnas tienen las suyas.

Basta $c\ge b'$. En efecto el descenso relativo $b_r$ es a lo
sumo $b'$. Dentro de un recorrido, al partir una pareja para
el intercambio siguiente, el retroceso de extremo de intervalo
se acota en NDE, §4, por el ancho del elemento que acaba de
cruzarse. Tiene índice mayor que uno porque aún queda otro
intercambio. Al pasar al recorrido siguiente, o al cierre,
se restablece directamente el orden original del prefijo
y el retroceso se acota por $b_r$, aun cuando la última pareja
incluya el primer elemento. Las alturas de las porciones con
retroceso suben en el peso completo de la capa. Son las únicas
comparaciones del §4 que necesitan una cota sobre los pesos.
La regla de contacto de NDE, §2, vale por tanto también aquí.
Al cambiar de orden entre tramos la primera columna se conserva
y cualquier retroceso restante es a lo sumo $b'-1$.

Así, antes de añadir marcas interiores, la escalera inicial
contribuye
$$
        [d][w(S)]+T(S)+\sum_{i\notin S}[d][b_i].
$$
Cada intercambio descuenta $[b_j][b_r]$ de la contribución
ordinaria de esa capa, por el recorte de NDE, §4.
Por cada pareja de $S$ se descuenta su producto exactamente una vez.
El alto del tramo es $d$ más la suma de los pesos de las capas
de protección y de intercambio.

## 4. Marcas interiores en la escalera inicial

Ordenemos los grupos de $S$ como en el §3.
Para $i$ de un grupo $G$ pongamos
$$
                H_i=\sum_{j\in G,\ j\text{ posterior a }i} b_j .
$$
Dentro de la altura inicial de esa columna hacemos cortes que
la dividen, de abajo arriba, en las alturas siguientes.

* Primero $d+H_i$.
* Después, por cada exterior $j$ de los grupos posteriores en
  $S$, una altura $b_j$. Se sigue exactamente el orden fijado
  en la lista. Llamamos tapas a estas partes de la columna.

La suma es la altura de la escalera inicial del §3. Marcamos
la esquina superior derecha de cada parte no vacía y conservamos
el resto del tramo. No se duplican marcas en una esquina.

**Contacto con otras capas.** En la escalera inicial la esquina
asignada a cada celda solo ha podido bajar, manteniendo su
abscisa. Ninguna marca de los intercambios posteriores puede
mejorar su distancia, porque ya se cumplía la regla de NDE con
la esquina antigua. En sentido inverso, el perfil al terminar
la escalera inicial es no creciente hacia la derecha y las
marcas nuevas quedan en él o debajo. Desde una celda de los
intercambios, incluido el primero, no se alcanza ninguna de
estas marcas. Lo mismo vale desde el cierre.
En la protección al pie los extremos de columna son los mismos
que en la escalera y las nuevas marcas tienen altura positiva.
Así no acortan edades en la protección. Las demás uniones se
mantienen protegidas como en NDE, §2. Para este argumento
equivalentemente se puede comparar en cada paso arriba o a la
derecha la suma de coordenadas de la esquina asignada.

**Dentro de la escalera.** La suma de coordenadas de la marca
del corte $d+H_i+u$ en $G$, con $u$ una suma parcial de alturas
de tapas, es
$$
                           X_G+d+u,                                \tag{3}
$$
donde $X_G$ es el extremo derecho del grupo.
En una columna se usa el primer corte a altura suficiente para
la fila. Al pasar a la derecha dentro del grupo, $H_i$ disminuye
y la lista de tapas es la misma, de modo que $u$ no disminuye.

Sea ahora $G'$ un grupo posterior de $S$. Para cualquier marca
de $G'$ con suma $X_{G'}+d+u'$ hay en cada columna $i$ de $G$
el corte
$$
                      d+H_i+(X_{G'}-X_G)+u'.
$$
En efecto se toman todas las tapas hasta terminar el grupo $G'$
y se siguen las mismas tapas que en la marca de $G'$.
La altura de ese corte es al menos la de la marca de $G'$,
pues $X_{G'}-X_G\ge w(G')$. Su suma de coordenadas es
exactamente $X_{G'}+d+u'$ por (3). Por tanto la marca de $G'$
no acorta ninguna edad en $G$. Los exteriores sueltos fuera de
$S$ tienen únicamente el corte $d$ si es positivo. Para las
filas que tiene ese corte se alcanza ya el primero en $G$,
de suma menor. Esto prueba que se pueden usar las esquinas
asignadas en todas las celdas.

**Cuenta.** Las primeras alturas de cada grupo aportan
$$
                  \sum_{i\in G}[b_i][d+H_i]=[d][w(G)]+T(G).
$$
Se obtiene desarrollando $[d+H_i]=[H_i]+z^{H_i}[d]$.
Las tapas aportan $[b_i][b_j]$ por cada pareja de $S$ de
grupos diferentes. Esos productos se cancelan con los
correspondientes descuentos de los intercambios.
Quedan los descuentos de las parejas internas a cada grupo,
que convierten $T(G)$ en $C(G)$. Se tiene así exactamente (2)
incluidos los términos de los exteriores sueltos, además
de los centros simples usados para construir el tramo.

## 5. Número de centros y cierre

Para cada lista $\ell$ sea $p_\ell$ el número de parejas internas
a sus grupos. Las parejas de listas diferentes son disjuntas,
de modo que $\sum_\ell p_\ell\le P$. Cada lista usa al menos una.
Si $u$ es el número de exteriores de grupos no unitarios en la
lista, entonces $u\le2p_\ell$. Se tiene $|S|\le u+1$ y
$$
            \binom{|S|}{2}\le \frac{eu}{2}\le e p_\ell .
$$
Sumando las capas de los tramos, incluidas las de protección,
se usan a lo sumo $(e+2)P$ centros simples de peso al menos $b'$.
Hay a lo sumo $P$ centros no simples. Así (1) alcanza también
para la elección de $p$.

Empezamos la tira con todos los centros simples no usados y
distintos de $p$, cada uno en su banda ordinaria y con un orden
fijo que empieza por $i_*$. Encima se ponen los tramos, con las
protecciones descritas, y al terminar se usa el último orden
en la escalera superior de las parejas. Si no hay tramos puede
usarse directamente el orden fijo. En ausencia de listas todas
las parejas son libres y cada centro es simple.
La altura de la tira y su histograma son los del §2.
Por el criterio de NDE, §5, esto prueba TEG1. $\square$

## 6. Control auxiliar

El [programa](control_tapas_entre_grupos.py) genera 168 tableros
con dos a nueve exteriores, incluyendo centros simples de pesos
distintos en las capas. El peso exterior máximo supera en hasta
90 unidades al siguiente. Se usaron 5 801 capas de protección
o intercambio de peso menor que el máximo.

Se procesaron 841 listas con 4 582 tapas y 7 090 intercambios.
Se incluyeron 87 rectas libres de al menos tres exteriores.
El programa calcula por recurrencia las edades de 4 002 659
celdas y compara el numerador con el obtenido directamente
de las rectas que evitan a $p$.

El [registro](tapas_entre_grupos.log) se reproduce con Python
3.12 y aserciones activas.

~~~sh
python3 -B control_tapas_entre_grupos.py | diff - tapas_entre_grupos.log
~~~
