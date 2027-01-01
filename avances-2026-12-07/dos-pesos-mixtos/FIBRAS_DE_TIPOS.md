# Borrado y número máximo de coloraciones compatibles

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Un criterio de cardinalidad

Sea $N$ una matroide simple de rango tres sobre $E$.
Tome una familia $\mathcal F$ de coloraciones sobreyectivas distintas
$E\to\{1,2,3\}$.
Llamaremos compatibles a dos coloraciones $P,Q$ si el grafo de los cambios
$P(e)\to Q(e)$, omitiendo igualdades, no tiene ciclo dirigido.
La condición es simétrica.
La familia es admisible si todas sus parejas son compatibles
y ninguna recta usa los tres colores en una coloración.
Ponga
$$
        h(N)=1-|E|+\sum_L(|L|-1).
$$
La suma incluye las rectas de dos puntos.
Use $h=0$ para toda restricción de rango menor que tres.
En cada restricción se conservan las coloraciones sobreyectivas resultantes
sin repeticiones, con los colores ordenados.

**Teorema candidato FTUPX1.**
Si la familia es admisible, en toda restricción a $S$ se cumple
$$
 0\le h(N|S)-|\mathcal F|_S\le h(N)-|\mathcal F|,                    \tag{1}
$$
donde $|\mathcal F|_S$ es la cantidad de coloraciones restringidas.
En particular, si $|\mathcal F|=h(N)$,
se alcanza el correspondiente en todas las restricciones.

**Teorema candidato FTUPX2.** Una familia es un tipo universal
si y solo si es admisible y tiene $h(N)$ coloraciones.
Por tanto se puede decidir la existencia de un tipo universal con una sola búsqueda de clique.
Los vértices son las coloraciones sobreyectivas que evitan tres colores en cualquier recta
y las aristas indican compatibilidad.
Se pide una clique de tamaño $h(N)$.

Esto elimina la condición de completar pares de [Tipos universales](TIPOS_POR_RESTRICCION.md)
cuando se conoce el cardinal total.
Solo se trata de los sitios que se obtienen sumando los pesos de cada clase
de una coloración fija.
Si no existe la clique se requiere otro método o variar la lista con los pesos.

## 2. Fibras al retirar un punto

Fije $p\in E$ y escriba $f$ para la cantidad de rectas por $p$.
Al quitar $p$ de esas rectas se obtienen $f$ grupos no vacíos
que particionan $E\setminus\{p\}$.
La diferencia $h(N)-h(N\setminus p)$ vale $f-1$.
En efecto cada recta por $p$ pierde una unidad en la suma del §1,
también las parejas que desaparecen.
Si el borrado tiene rango dos, la fórmula del §1 con una sola recta sigue dando cero.

Agrupe las coloraciones originales por su lista de colores sobre los demás puntos,
incluyendo las listas que solo conservan dos colores.
Cada grupo de coloraciones es una fibra.
Para una fibra $U$ escriba $L(U)$ para los colores disponibles en $p$,
y $U_x$ para los puntos distintos de $p$ con color $x$.
Las fibras contribuyen a la pérdida $|\mathcal F|-|\mathcal F|_{E\setminus\{p\}}$
como sigue.

* Si se conservan los tres colores, la pérdida es $|L(U)|-1$.
  Solo importan las fibras con al menos dos extensiones.
  Si $L(U)$ contiene los otros dos colores $y,z$, llamaremos a $U$ de clase $x$.
  Una fibra con las tres extensiones tiene las tres clases.
* Si solo quedan $y,z$, la única extensión pone $x$ en $p$.
  La pérdida es uno.
  Llamaremos a esta fibra bicolor de color ausente $x$.

En una fibra de clase $x$, el conjunto $U_x$ es unión de grupos completos.
Si en el mismo grupo apareciesen $x$ y otro color,
se podría poner el tercero en $p$.
En una fibra bicolor, las dos clases de puntos son uniones de grupos completos
por el mismo argumento.
Para una unión $A$ de grupos ponga $g(A)$ igual a su cantidad de grupos.

Al comparar fibras $U,V$, para cada $a\in L(U), b\in L(V)$ distintos
se prohíbe todo camino dirigido de $b$ a $a$ entre los cambios de los otros puntos.
La flecha de $p$ cerraría un ciclo.

## 3. Cuando todas las fibras tienen los tres colores fuera de $p$

Dos fibras distintas $U,V$ de clase $x$ tienen $U_x,V_x$ estrictamente anidados.
En efecto, se prohíbe toda flecha entre $y,z$ y todo camino de uno al otro.
Si hubiera cambios tanto hacia $x$ como desde $x$, formarían un ciclo
o un camino prohibido entre $y,z$.
Si $U_x=V_x$ no queda cambio posible.
Esto prueba el anidamiento.

Si $U$ es de clase $x$ y $V$ de clase $y$, los posibles cambios en $p$
incluyen $y\to x$, $y\to z$ y $z\to x$.
En los demás puntos solo quedan esas direcciones.
Por consiguiente
$$
                   U_x\subseteq V_x,\qquad V_y\subseteq U_y.          \tag{2}
$$
En particular $U_x$ y $V_y$ son disjuntos.
Hay a lo sumo una fibra con tres extensiones, pues al comparar dos
se prohibiría todo cambio fuera de $p$.

Primero suponga que no hay fibra con tres extensiones.
Para cada clase $x$ tome el mayor conjunto $A_x=U_x$ de su cadena,
o el vacío si no hay tal fibra.
Los $A_x$ son disjuntos.
La cantidad de fibras de clase $x$ es a lo sumo $g(A_x)$.
Si la unión de los tres conjuntos no es todo, la pérdida es a lo sumo $f-1$.
Si cubren todo, en cada fibra que realiza un máximo no vacío
las clases de puntos contienen a los tres conjuntos respectivos por (2).
Por tanto tienen que coincidir con ellos.
Esto exige que los tres máximos sean no vacíos, pues las fibras usan tres colores.
Por tanto las fibras que realizan los máximos son la misma
y tienen las tres clases, lo que exigiría tres extensiones.
Así este último caso no ocurre.

Si hay una fibra $V$ con tres extensiones,
para toda fibra distinta $U$ de clase $x$ se tiene $U_x\subsetneq V_x$.
En efecto, por (2) usando en $V$ una clase distinta de $x$
se tiene inclusión, y por el anidamiento en la clase $x$ no hay igualdad.
Las cadenas distintas de $V$ contribuyen en total a lo sumo
$\sum_x(g(V_x)-1)=f-3$.
La fibra $V$ contribuye dos.
La pérdida sigue siendo a lo sumo $f-1$.

## 4. Cuando hay fibras bicolores

Dos fibras bicolores no pueden tener colores ausentes distintos $x,y$.
Al pasar de la primera a la segunda, $p$ daría $x\to y$.
Si algún punto pasa de $y$ a $x$ hay ciclo.
En otro caso todos los puntos de color $y$ deben pasar a $z$
y los de color final $x$ deben proceder de $z$.
Ambos conjuntos son no vacíos, luego hay un camino $y\to z\to x$,
también imposible.

Sea $x$ el color ausente común.
Las fibras bicolores se ordenan por sus clases de color $y$
en una cadena estricta $Y_1\subsetneq\cdots\subsetneq Y_k$,
pues dos cambios opuestos formarían un ciclo.
Las clases de color $z$ son los complementos $Z_i$.

No hay fibra de clase $x$.
Desde una bicolor hasta una de clase $x$ se necesita una flecha
de $y$ o $z$ hacia $x$ fuera de $p$, y en $p$ se puede poner la inversa.
Se excluye en particular la fibra con tres extensiones.

Para una fibra $U$ de clase $y$ se tiene $U_y\subsetneq Y_1$.
Desde la primera bicolor está disponible $x\to z$ en $p$.
Esto prohíbe $z\to x$, de modo que para tener puntos de color $x$ en $U$
es necesario un cambio $y\to x$ fuera de $p$.
Se prohíbe entonces $z\to y$ por el camino de regreso a $x$.
Así $U_y$ se obtiene retirando de $Y_1$ al menos un punto y sin agregar ninguno.
De modo simétrico las fibras de clase $z$ usan subconjuntos propios de $Z_k$
en ese color.
Por el anidamiento probado en el §3 la pérdida total está acotada por
$$
      k+g(Y_1)-1+g(Z_k)-1\ \le\ f-1,
$$
pues $g(Y_k)\ge g(Y_1)+k-1$.
Esto concluye el conteo.

## 5. Deducciones

La admisibilidad pasa a restricciones.
Al borrar un punto en rango tres, la diferencia de $h$ es $f-1$
y la pérdida de coloraciones es a lo sumo $f-1$ por los §§2–4.
Por tanto el defecto no aumenta al borrar.
En rango menor que tres no puede quedar una coloración sobreyectiva admisible
y el defecto es cero.
Continuar hasta llegar a ese rango da también la no negatividad en cada paso anterior.
Queda probado FTUPX1.

Un tipo universal es admisible por TUPX1.
Tiene $h(N)$ coloraciones porque con potencias distintas de dos
todos los sitios son distintos.
Recíprocamente, una familia admisible de cardinal $h(N)$
alcanza el cardinal de cada restricción por (1).
En una terna independiente el cardinal es uno y en una dependiente es cero.
Esto da la primera regla de TUPX1.
A pesos uno, dos coloraciones compatibles distintas siempre producen sitios distintos.
En efecto, si las cantidades coinciden, en el grafo no vacío de cambios
la entrada iguala a la salida en cada color y hay un ciclo dirigido.
Las restricciones uniformes de cuatro a seis puntos tienen por tanto
todas las composiciones positivas a pesos uno.
Se aplica TUPX3, lo que demuestra FTUPX2. $\square$

## 6. Controles

El [programa](fibras_de_tipos.py) construye el grafo con tres colores ordenados
y usa una coloración voraz del grafo candidato para acotar la búsqueda de una clique máxima.
Verifica (1) en todas las restricciones de las familias obtenidas y de subfamilias escogidas.
El [registro](fibras_de_tipos.log) incluye 11 760 restricciones y 38 640 borrados.
Se cotejan además las tres reglas de TUPX1.
Para 21 vectores se compara el numerador con el obtenido por conjuntos generadores.
Se requiere detectar el fallo de las familias de tamaño insuficiente.
Para esos controles se usan funciones de [TUPX](tipos_por_restriccion.py).

Como datos, el grafo de Fano con 126 vértices da una clique máxima de tamaño seis,
frente a los ocho sitios requeridos.
Al relajar una de sus rectas de tres puntos se obtienen 180 vértices
y una clique máxima de tamaño siete, frente a nueve.
Las exclusiones de tipos universales ya se conocían, véanse W80 y W101
en [resultados ponderados](../../WEIGHTED_RESULTS.md).
Los controles no intervienen en las pruebas a mano.

~~~sh
python3 -B fibras_de_tipos.py | diff - fibras_de_tipos.log
~~~
