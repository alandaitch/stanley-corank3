# Cuándo una ponderación admite un sustituto simple

Sea $N$ un espacio de rango tres con pesos enteros positivos.
Su masa total es $n$. El punto $p$ pesa $a_p$ y pertenece a $d_p$ rectas.
La masa de una recta $L$ se denota $w_L$.
Para $k\ge3$, escribamos
$$
m_k=\#\{L:w_L=k\}-\sum_{p:a_p=k}(d_p-1).
$$
Esta es una lista finita de enteros, inicialmente con signo.

**Equivalencia.** Existe un espacio simple de $n$ puntos con idéntico polinomio dual $h$ si, y sólo si,
los $m_k$ son no negativos y admiten una familia de bloques sobre $n$ vértices.
Se requieren exactamente $m_k$ bloques de tamaño $k$.
Dos bloques diferentes deben compartir, como máximo, un vértice.

**Demostración.** El [numerador por incidencias](../geometry/SEMILINEAL.md) da coeficiente $-m_k$ en grado $n-k$.
Aquí $3\le k<n$. El término constante vale uno.
Ninguna recta tiene toda la masa, pues el rango es tres.
En un espacio simple, esos coeficientes cuentan directamente las rectas largas, con signo negativo.
Éstas determinan los bloques necesarios.

Recíprocamente, completamos los bloques con todas las parejas todavía libres, como rectas ordinarias.
Obtenemos un espacio lineal auténtico. Tiene rango tres, pues ningún bloque contiene todos los vértices.
Los dos numeradores coinciden hasta grado $n-3$ inclusive.
Dividiendo por $(1-t)^3$ coinciden también sus polinomios hasta ese grado.
Ambos polinomios terminan allí. El teorema del dual simple produce el ideal puro. $\square$

**Criterio finito.** Ordenemos los tamaños pedidos de modo decreciente.
Antes de colocar un bloque de tamaño $k$, sean $E$ las parejas ya cubiertas.
Basta verificar en cada paso
$$ E\binom{k}{2}<\binom{n}{2}. $$
En un $k$-subconjunto uniforme, cada pareja fija aparece con probabilidad $\binom{k}{2}/\binom{n}{2}$.
La cantidad esperada de parejas prohibidas es inferior a uno.
Algún bloque evita entonces todas esas parejas. Insertemos ese bloque e iteremos. $\square$

## Extensiones genéricas de peso unitario

Fijemos el espacio inicial y agreguemos $z$ clases nuevas, todas de peso uno.
Pedimos que cualquier recta que contenga alguna de las nuevas clases sea ordinaria.
Ésta es una extensión libre sucesiva en rango tres.
Escribamos $c_j$ para las cantidades iniciales de clases de peso $j$.

**Teorema.** Para cada $k\ge3$ supongamos $c_{k-1}\ge c_k$.
Si hay igualdad, supongamos también $m_k(0)\ge0$.
Entonces para todo $z$ suficientemente grande, la extensión tiene sustituto simple.
Incluso admite un sustituto realizable mediante puntos racionales en el plano.
En particular alcanza cualquier espacio inicial con pesos uno y dos.
No hay restricción sobre las rectas iniciales ni sus longitudes.

**Demostración.** Cada clase añadida crea una recta de masa $a_p+1$ por punto antiguo.
También aumenta $d_p$ en uno. Las rectas entre dos nuevos puntos pesan dos.
En consecuencia, para $k\ge3$,
$$
m_k(z)=m_k(0)+z(c_{k-1}-c_k).
$$
Las hipótesis son exactamente las condiciones para que todos estos valores sean finalmente no negativos.
Sus índices posibles permanecen acotados por una constante $K$ del espacio inicial.
El total de bloques pedidos crece a lo sumo linealmente con $z$.
Cada uno usa hasta $\binom K2$ parejas.
Durante todo el criterio finito tenemos $E\binom{k}{2}=O(z)$.
La cantidad de parejas disponibles es cuadrática en $z$.
Por tanto el criterio finito se cumple para todo $z$ suficientemente grande.

Con pesos uno y dos, los $m_k(0)$ son no negativos para $k\ge3$.
El único incremento posible es $c_2z$ en $k=3$. Esto verifica el caso particular.
El lema racional que sigue demuestra la afirmación adicional. $\square$

**Corolario.** Cualquier espacio ponderado admite alguna extensión libre con polinomio dual de un espacio simple racional.
Primero agreguemos clases de pesos entre dos y el máximo original.
Elijamos sus cantidades para obtener $c_2>c_3>\cdots>c_A>0$ hasta ese máximo $A$.
En índices superiores a $A+1$ el perfil ya es no negativo, pues carece de correcciones puntuales.
Se aplica entonces el teorema agregando clases unitarias.
Esta construcción certifica la extensión. El descenso al espacio inicial sigue abierto.

## Realización racional de perfiles dispersos

**Lema.** Fijemos $K,D$. Considérese un perfil no negativo de bloques de tamaños $3,\ldots,K$.
Si pide hasta $Dn$ bloques, puede realizarse racionalmente para todo $n$ suficientemente grande.
El umbral depende solamente de $K,D$.

**Demostración.** Para cada $3\le k\le K$, elegimos $P\subset\mathbb Q$ de cardinal $k$.
Pedimos que $(v-u)/(w-u)$ distinga todas las ternas ordenadas de elementos diferentes de $P$.
Tal elección existe. En variables independientes, ese cociente depende de sus tres variables.
Una permutación propia de las tres produce una función racional distinta.
Por tanto sólo hay finitas igualdades polinómicas propias que evitar, además de coincidencias entre puntos.
Alguna especialización racional evita simultáneamente todos sus ceros.

Consideremos la rejilla $P^d\subset\mathbb Q^d$.
En tres puntos colineales distintos, cada coordenada es constante o recorre tres valores diferentes.
En todas las coordenadas variables, sus ternas ordenadas presentan el mismo cociente.
Luego esas ternas son idénticas.
La recta completa tiene las coordenadas variables iguales entre sí, y las restantes fijas.
Cuenta exactamente $k$ puntos de la rejilla. Cada elección no vacía de coordenadas variables define una dirección.
Fijar los valores restantes da, en total,
$$
L_{k,d}=\sum_{j=1}^d\binom dj k^{d-j}=(k+1)^d-k^d
$$
rectas largas sobre $k^d$ puntos.
Una proyección lineal racional genérica al plano conserva todas las incidencias.
En efecto, evita finitas coincidencias de puntos y finitos determinantes para ternas inicialmente independientes.
Cada determinante es no idénticamente nulo porque alguna proyección preserva esas dos direcciones independientes.

Elijamos $d$ para cada $k$ de modo que $L_{k,d}/k^d\ge 2D+1$.
Realicemos $m_k$ usando tantas copias completas como permita la división por $L_{k,d}$.
Para el resto, usemos rectas individuales con $k$ puntos cada una.
Las copias completas consumen menos de $n/2$ puntos.
Los restos juntos consumen menos de $\sum_{k=3}^K kL_{k,d}$ puntos, constante independiente de $n$.
Completemos hasta $n$ con puntos aislados de esas configuraciones.
Una colocación afín racional genérica evita triples nuevos entre componentes.
Para dos puntos de un componente y uno de otro, basta trasladar el segundo.
Para tres componentes diferentes, basta trasladar uno evitando la recta de los otros dos.
Como hay finitas ternas, pueden evitarse todos sus determinantes simultáneamente.
El espacio racional resultante tiene exactamente el perfil pedido. $\square$

**Controles.** El [programa](perfil_simple.py) construyó 64 sustitutos y verificó sus numeradores completos.
Incluyó 8.469 rectas largas y nueve rejillas racionales proyectadas con hasta 125 puntos. [Registro](perfil_simple.log)

El [revisor independiente](../geometry/rev_genericos_cuadriculas.py) calculó rectas mediante direcciones primitivas.
Revisó 14 rejillas racionales, 904 rectas largas y 260 perfiles ponderados. [Registro](../geometry/rev_genericos_cuadriculas.log)

## Un perfil positivo que no puede empacarse

Tomemos dos rectas racionales que se cortan en $p$, con otros tres puntos por recta.
Demos peso dos a $p$ y uno a los otros seis puntos.
La masa total es ocho. El perfil exige dos rectas de cinco puntos.
Las restantes parejas ordinarias previstas son ocho, por lo que también ese conteo resulta positivo.
Dos subconjuntos de tamaño cinco entre ocho vértices comparten al menos dos puntos.
Por lo tanto no existe sustituto simple.

Agregando un punto genérico unitario, el perfil exige dos rectas de cinco y una triple.
En nueve vértices, las dos rectas grandes deben cubrirlos todos y compartir un único punto.
Cada terna utiliza dos puntos de alguna recta grande. Así tampoco cabe la triple adicional.

Agregando dos genéricos, usemos las dos rectas grandes compartiendo un punto entre diez vértices.
Sea $u$ el décimo punto. Seleccionemos diferentes $a_1,a_2$ exclusivos de la primera recta.
Seleccionemos diferentes $b_1,b_2$ exclusivos de la segunda.
Agreguemos las triples $ua_1b_1$ y $ua_2b_2$ como bloques.
Ninguna pareja se repite. Obtuvimos el perfil buscado.

Para cada genérico siguiente se necesita exactamente una triple adicional y un vértice nuevo.
Usemos una pareja ordinaria existente y el nuevo vértice para esa triple.
El nuevo vértice forma parejas ordinarias con todos los otros puntos.
Así obtenemos sustitutos para cada $z\ge2$.
La geometría original ya satisface Stanley por [el teorema de dos rectas](../raiz/DOS_RECTAS_COMPLETO.md).
