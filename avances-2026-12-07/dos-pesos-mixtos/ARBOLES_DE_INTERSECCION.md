# Árboles de intersección en dos grados consecutivos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Elección de los vértices

Se dan enteros $p_m$, $1\le m<n$, con $n\ge3$, que cumplen
$$
                 \sum m p_m=n,\qquad \sum m^2p_m=n^2.                  \tag{1}
$$
Ponga $h=1-\sum p_m>0$.
En la aplicación de rango tres con pesos positivos de suma $n$,
$p_m$ cuenta las rectas de masa $m$ menos la suma de $f_q-1$ sobre los puntos de peso $m$, donde $f_q$ es el número de rectas incidentes.
Los dos momentos se obtienen por incidencias de puntos y de parejas.
El polinomio pedido es
$$
 H(t)=\frac{1-\sum p_m t^{n-m}-h t^n}{(1-t)^3}.                        \tag{2}
$$
Véase [Redes oblicuas](REDES_OBLICUAS.md), §1.
El numerador es divisible por el denominador por (1) y el valor de $h$.
Se tiene $\deg H=n-3$.

Use $T_j=\{u\in\mathbb N^3:|u|=j\}$, con $0\in\mathbb N$.
Elija una lista de vértices con etiquetas $b\in T_{n-M}$ de masas $2\le M<n$.
Sea $A_m$ la cantidad de vértices de masa $m$, con $A_1=0$.
Pida $D_m=A_m-p_m\ge0$.
Ese es el número disponible de aristas de masa $m$.
Así se permiten cancelaciones.

En un grafo sin lazos sobre la lista, cada arista entre $b,c$ recibe la etiqueta $b\vee c$ de máximos coordenados y la masa $n-|b\vee c|$, que debe ser positiva.
Para $u$ llame $G(u)$ al grafo inducido por los vértices de etiqueta $b\le u$.
Las aristas presentes son exactamente las de etiqueta $\le u$.

**Teorema candidato a mano.**
Existe un ideal de orden puro en tres variables de grado maximal $n-3$ y serie (2) si y solo si se puede elegir la lista y un grafo sujeto a las dos reglas siguientes.

- Se usan a lo sumo $D_m$ aristas de cada masa $m$.
- Para cada $u$ de grado $n-2$ o $n-1$, el grafo $G(u)$ es conexo o vacío.

No se exige planitud, ni cubrir las dos capas, ni excluir ciclos.
En toda solución se usan todas las aristas disponibles y los grafos de las dos capas son árboles no vacíos.
En grados menores son árboles o vacíos.
Los monomios del ideal son exactamente los que tienen grafo vacío.

Se puede exigir que los vértices formen una anticadena de etiquetas.
En tal caso se necesitan a lo sumo $2h+1$ vértices, por el argumento del §4.
El §5 permite trabajar solo con las etiquetas y decidir si alcanzan las aristas.
Los dos grados no se pueden reemplazar por uno solo en el enunciado sobre la lista dada.

## 2. Suficiencia

Sea $E_m$ la cantidad de aristas usada de masa $m$.
Cuente en cada grafo los vértices menos las aristas.
Por la hipótesis de conexidad el resultado es a lo sumo uno en los dos grados elegidos.
Sumando en el mayor se obtiene
$$
 \binom{n+1}2\ \ge\sum_m(A_m-E_m)\binom{m+1}2
      \ \ge\sum_m p_m\binom{m+1}2=\binom{n+1}2.
$$
Una etiqueta de masa $m$ interviene en tantos puntos como maneras de repartir $m-1$ unidades.
Así $E_m=D_m$ para todo $m$ y cada grafo del grado $n-1$ es un árbol no vacío.
En el grado $n-2$ la misma cuenta con $\binom m2$ da $\binom n2$ por (1).
También allí todos los grafos son árboles no vacíos.

Descienda por inducción.
Para $|u|\le n-3$ se tiene
$$
             G(u)=G(u+e_1)\cap G(u+e_2).
$$
Ambos grafos de la derecha están en $G(u+e_1+e_2)$.
Si la intersección no es vacía, son subárboles de un árbol por inducción.
La intersección contiene el camino único entre cualesquiera dos de sus vértices.
Esto demuestra que $G(u)$ es un árbol o es vacío en todos los grados inferiores.

Sea $\Gamma$ el conjunto de monomios con grafo vacío.
Es un ideal de orden, sin elementos a partir del grado $n-2$.
Si $|u|\le n-4$ y los tres grafos $G(u+e_i)$ son no vacíos, considere los tres subárboles
$$
                 G(u+e_i+e_j),\qquad i<j,
$$
de $G(u+(1,1,1))$.
Cada dos se cortan en uno de los grafos no vacíos.
Por la propiedad de Helly para subárboles, los tres tienen un vértice común.
En efecto, elija un vértice en cada intersección doble.
El punto común de los tres caminos entre los elegidos pertenece a cada subárbol.
Así $G(u)$ tampoco es vacío.
Por contraposición, todo monomio de $\Gamma$ de grado menor que $n-3$ se puede aumentar por algún eje sin salir de $\Gamma$.

Finalmente el indicador de ausencia en cada grado hasta $n-1$ es el número de vértices menos aristas.
Al sumar sus series, en esos grados se obtiene $\sum_m p_m t^{n-m}/(1-t)^3$.
La serie de los presentes es (2) por diferencia y por el grado.
Esto prueba la suficiencia.

## 3. Construcción a partir de un ideal puro

Tome como vértices los exponentes de los monomios ausentes mínimos de un ideal puro con serie (2).
Son incomparables, no incluyen el origen y sus grados no superan $n-2$, porque en ese grado todo falta.

Recorra los exponentes $u$ hasta grado $n-1$ en orden creciente de grado.
En cada $u$ conecte las componentes de $G(u)$ por un árbol entre ellas si hay al menos dos.
La etiqueta de cada arista que se agrega es exactamente $u$.
Si fuese menor, ambos extremos se habrían conectado antes.
Así cada paso conserva todos los anteriores.

Veremos que al llegar a $u$ todavía no hay ciclos dentro de $G(u)$.
Si $u$ es un ausente mínimo hay un único vértice.
En los demás casos el grafo ya dibujado en $u$ es la unión de los grafos $G(u-e_i)$.
Un vector con alguna coordenada negativa da siempre el grafo vacío.
Las aristas ya dibujadas tienen etiqueta estrictamente menor que $u$ cuando están en esta unión.
Por inducción cada grafo no vacío es un árbol.
Lo mismo se cumple para las intersecciones, pues son grafos de índices menores.

La unión de hasta tres de esos árboles es un bosque salvo posiblemente si las tres intersecciones dobles son no vacías y la triple es vacía.
En efecto la unión de dos árboles que se cortan en un subárbol es un árbol.
Si dos son disjuntos, agregar el tercero une a lo sumo esas dos componentes sin crear ciclos, pues las intersecciones con ellas son conexas cuando existen.
Si todos se cortan de a dos y hay intersección triple, el tercero corta la unión de los dos primeros en un subárbol.

En el caso pendiente se tendría $a=u-(1,1,1)\ge0$, pues cada coordenada se resta en alguna intersección doble.
El monomio $X^a$ estaría presente, con sus tres aumentos inmediatos ausentes.
Pero $|a|\le n-4$ contradice la pureza.
Por tanto al concluir cada paso queda un árbol o el grafo vacío.

La cuenta de series del §2 ahora determina $A_m-E_m$ para todo $m$.
En efecto, los coeficientes hasta el grado $n-1$ del numerador de los ausentes son los de $\sum p_m t^{n-m}$.
Así $E_m=D_m$ y queda probada la necesidad.

## 4. Tamaño de la lista

Para una solución cualquiera se puede volver a construir el grafo por el §3.
Así basta considerar anticadenas.
De hecho, si la lista inicial ya es una anticadena, sus etiquetas son justamente los ausentes mínimos del ideal obtenido.

Hay una cuenta directa, propuesta en la revisión.
Fije un vértice $b$ y un índice $j$ tal que $b_i>0$ para algún $i\ne j$.
Ponga $u=b+(n-1-|b|)e_j$.
En grado $n-2$ el árbol $G(u-e_i)$ tiene algún vértice $c$ que no puede ser $b$.
La primera arista del camino de $b$ a $c$ en $G(u)$ tiene etiqueta $b+\lambda e_j$ con $\lambda>0$, pues la lista es una anticadena.
Para índices distintos estas aristas son distintas.
Así todos los vértices tienen grado al menos tres salvo las potencias puras, que tienen grado al menos dos.
Hay a lo sumo tres potencias puras por incomparabilidad.
Con $A$ vértices y $E$ aristas resulta
$$
                    3A-3\le 2E,\qquad E=A+h-1 .
$$
La segunda igualdad se obtiene sumando $D_m$.
Se deducen $A\le 2h+1$ y $E\le 3h$.

## 5. Costo forzado por las etiquetas

Fije una anticadena con $D_m\ge0$.
Para cada $u=b\vee c$ de grado menor que $n$ entre vértices distintos, forme hasta tres conjuntos
$$
                     B_i(u)=\{a:a\le u-e_i\},
$$
donde $a$ recorre la lista.
Descarte los vacíos y una conjuntos que se cortan, hasta que queden disjuntos.
Si quedaron $k(u)$ conjuntos, cargue $k(u)-1$ aristas de masa $n-|u|$.
La unión contiene a $b,c$ y por tanto no es vacía.
Sea $C_m$ la cuenta total cargada en masa $m$.

**Criterio equivalente para la lista.**
Basta y hace falta
$$
                      \sum_{m\ge r} C_m\le\sum_{m\ge r} D_m
                      \qquad(1\le r<n).                                \tag{3}
$$
Se puede usar también $C_m\le D_m$ para cada $m$.
Todos los índices de la prueba provienen de parejas, aun para pesos muy grandes.

En efecto, al ejecutar el algoritmo del §3 sobre la anticadena, incluso sin conocer un ideal puro, se logra la conexidad de cada grafo no vacío.
Aquí todavía se admiten ciclos.
Antes del paso en $u$ cada $B_i(u)$ no vacío está conectado y todo enlace anterior presente en $u$ está dentro de uno de ellos.
Por tanto el algoritmo carga las cantidades indicadas.
Si no hay pareja con ese máximo, no se hace ninguna conexión.
En cualquier grafo que conecte todos los grados hasta $n-1$ la cantidad necesaria en cada $u$ es al menos la cargada, porque toda arista con etiqueta menor queda dentro de una de las partes.
Por el §2 esto se aplica también al grafo del teorema.
De ahí la necesidad.

Para la suficiencia, (3) permite asignar a cada arista cargada una plaza distinta de masa al menos igual entre las $D_m$, empezando por las mayores.
El algoritmo da grafos conexos o vacíos en grado $n-1$, así que la primera cuenta del §2 exige
$$
         \sum_m C_m\binom{m+1}2\ge\sum_m D_m\binom{m+1}2.
$$
La función de costo crece estrictamente y es positiva en esas masas.
Toda plaza tiene que usarse con su masa exacta.
Se aplica el teorema.

**Otra lectura.**
Sin la hipótesis (3), el mismo cálculo en los dos grados da
$$
                   \sum_m C_m m^2\ge\sum_m A_m m^2-n^2 .
$$
La igualdad equivale a que los grafos construidos en los dos grados sean árboles no vacíos.
En tal caso el argumento de Helly da pureza, aunque la lista $A_m-C_m$ puede no ser la pedida.
La conjetura requiere además acertar en el perfil.

## 6. Necesidad de las dos pruebas en una lista dada

Sobre seis puntos tome las ternas $123,145,246$ y las parejas no cubiertas por ellas.
Cada pareja pertenece a una sola recta y se obtiene una geometría simple de rango tres.
En pesos unitarios el perfil es $p_3=3$, $p_2=6$, $p_1=-15$.
Elija en ambos ejemplos las tres etiquetas de masa tres
$$
                  A=\{(2,0,1),(2,1,0),(3,0,0)\}.
$$
La etiqueta $(2,0,0)$ no domina ninguna de ellas y sus tres aumentos son los tres miembros de $A$.
En consecuencia el ideal de los monomios sin cobertura no puede ser puro de grado tres.

**Solo el grado cinco.**
Agregue como vértices todos los puntos de $T_4$ que no dominan ningún miembro de $A$, salvo $(0,2,2)$.
Son ocho vértices adicionales.
Entre las tres parejas de $A$ use solo las dos que pasan por $(3,0,0)$.
Sus etiquetas son de grado cuatro.
Todos los puntos de $T_5$ dominan algún vértice.
Para verlo, todo punto de $T_4$ salvo el omitido ya domina algún vértice, y los puntos de $T_5$ con un único predecesor tienen ese predecesor en una esquina.
En grado cinco las dos aristas presentes solo pueden formar un bosque.
Conecte sus componentes, contando los vértices aislados, por un árbol en cada punto de $T_5$.
Se pueden elegir las conexiones con etiqueta de grado cinco.
La única pareja omitida de grado cuatro está entre $(2,0,1)$ y $(2,1,0)$.
En los puntos de grado cinco que dominan a ambos hay siempre un tercer vértice.
En $(3,1,1)$ ya están conectados por $(3,0,0)$.
En $(2,2,1)$ y $(2,1,2)$ se pueden unir a través de $(1,2,1)$ y $(1,1,2)$ respectivamente.
Por la cuenta del §2 se usan exactamente quince aristas de masa uno.
En grado cuatro el grafo de $(2,1,1)$ es disconexo.

**Solo el grado cuatro.**
Agregue ahora también el punto omitido.
Una las tres parejas de $A$ y no use ninguna arista de masa uno.
Las tres aristas son de masa dos, que es la cantidad disponible.
En grado cuatro cada grafo es un árbol no vacío, pues los tres máximos de parejas son distintos y los demás puntos llevan exactamente un vértice.
El grado cinco falla, por ejemplo en $(1,1,3)$.
Aun si se desea usar las quince aristas de masa uno se pueden elegir fuera de ese punto.
Además el grafo de $(3,1,1)$ ya contiene un ciclo.

Ambas fallas se refieren a las listas propuestas, sin excluir otras soluciones del mismo perfil.

## 7. Control ilustrativo

[Programa](control_arboles_de_interseccion.py) y [registro](arboles_de_interseccion.log).
La prueba es a mano.
Para cada conjunto no vacío de sitios interiores de $T_n$, con $3\le n\le6$, se calcularon los ausentes mínimos y se construyó el grafo mediante las uniones del §5.
Se verificaron los momentos y, en cada grado hasta $n-1$, la condición de árbol o vacío y la recuperación de los monomios.
Las primeras cuatro líneas indican $n$, cantidad de conjuntos y totales de vértices y aristas.
En los dos ejemplos se usaron todas las aristas disponibles.
Las dos últimas columnas del registro indican la prueba de conexidad en grados cuatro y cinco.
