# Un criterio para los tipos universales en todo rango

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. El criterio

Sea $N$ una matroide finita sin lazos de rango $r\ge1$ sobre $E$.
Una coloración usa los $r$ colores numerados.
Un conjunto de $r$ puntos es transversal si recibe los $r$ colores.
Sea $\mathcal F$ una familia de coloraciones distintas.
En cada restricción descarte las que pierden colores y quite las repeticiones.
Mantenga los nombres de los colores.
Defina
$$
      T(S)=\sum_{A\subseteq S,\ \operatorname{rg}(A)=r}(-1)^{|A|-r}.
$$

Reemplace cada punto $e$ por $a_e$ copias paralelas, con $a_e$ entero positivo.
Cada coloración $P$ da un monomio de exponentes $a(P_i)-1$,
donde $P_i$ es la clase de color $i$ y $a$ suma los pesos.
La familia es universal si siempre se cumple lo siguiente.
Cuente los divisores de esos monomios sin repeticiones, por grado.
El resultado debe ser el vector $h$ de los independientes del dual de la expansión.

**Teorema candidato TTRGX1.** La universalidad equivale a estas tres condiciones.

1. Toda transversal de cada coloración es base.
2. Para cada pareja $P,Q$ los cambios $P(e)\to Q(e)$ no forman ciclos dirigidos.
   Omita los puntos sin cambio.
3. Se tiene $|\mathcal F|=T(E)$.

La necesidad es [ICOLX4](INDEPENDENCIA_DE_COLORACIONES.md).
Las condiciones 1 y 2 definen la admisibilidad.
La existencia de una familia universal se decide así por una búsqueda de clique.
Esto extiende [FTUPX2](FIBRAS_DE_TIPOS.md).
No garantiza que la clique exista.
En rango tres ya falla para todos los planos proyectivos finitos por
[TPLNX1](TRIANGULOS_EN_PLANOS.md).

## 2. Productos de símplices

Para un conjunto finito no vacío $A$, escriba $\Delta(A)$ para el símplice sobre $A$.
Use un conjunto de vértices por fila.
Una celda es un producto
$$
              c=\Delta(A_1)\times\cdots\times\Delta(A_r)
$$
con todos los $A_i$ no vacíos.
Una cara se obtiene tomando subconjuntos no vacíos en cada fila.
Un complejo es una colección finita de celdas cerrada por caras.
Su dimensión por celda es $d(c)=\sum_i(|A_i|-1)$.
Una restricción por listas permite solamente ciertos vértices en cada fila.
Conserva las celdas cuyas partes están contenidas en las listas respectivas.

**Lema candidato TTRGX2.**
Suponga que cada restricción por listas de $K$ tiene característica de Euler uno
cuando es no vacía.
Entonces
$$
      F_K(t_1,\ldots,t_r)=\sum_{c\in K}\prod_i(t_i-1)^{|A_i|-1}
         =\sum_{u}t_1^{u_1}\cdots t_r^{u_r},                         \tag{1}
$$
donde $u$ recorre sin repeticiones los vectores enteros no negativos
con $u_i<|A_i|$ para toda fila de alguna celda común.
En particular la igualdad vale para complejos vacíos.
La suma de la izquierda usa solo celdas no vacías.

**Demostración.**
El complejo contiene cada producto cuyos vértices contiene.
Si faltase alguno, elija uno de dimensión mínima.
Al restringir a sus partes se tendría exactamente su frontera.
Su característica de Euler es $1-(-1)^{d(c)}$, distinta de uno.

En una fila el lema se sigue de la identidad
$$
    \sum_{\varnothing\ne A\subseteq M}(t-1)^{|A|-1}
                  =[|M|]_t,\qquad [m]_t=\sum_{0\le j<m}t^j .        \tag{2}
$$
Suponga $r\ge2$.
Para cada producto $B$ de las demás filas sea $M_B$ el conjunto de elementos $e$
que admiten la celda $(\{e\},B)$.
Por el primer párrafo, las primeras partes posibles son todos los subconjuntos
no vacíos de $M_B$.
Sea $K_k$ el complejo de productos $B$ con $|M_B|>k$, para $k\ge0$.
Está cerrado por caras.
Por (2) resulta
$$
                  F_K=\sum_{k\ge0}t_1^k F_{K_k}.                     \tag{3}
$$

Verifiquemos la hipótesis de Euler para cada $K_k$.
Restrinja primero las demás filas a listas arbitrarias.
Este paso conmuta con formar $K_k$, porque no cambia $M_B$ para los productos conservados.
Llame $M$ a los elementos de la primera fila que aparecen en algún vértice restante.
Para cada primera parte no vacía $A$ ponga
$$
                  g(A)=\sum_{B:\ (A,B)\in K}(-1)^{d(B)}
$$
usando las listas elegidas.
Si se permite en la primera fila un conjunto $D$, la hipótesis da
$$
      \sum_{\varnothing\ne A\subseteq D}(-1)^{|A|-1}g(A)
                   ={\bf1}\{D\cap M\ne\varnothing\}.
$$
El sistema determina $g$ por tamaños crecientes de $D$.
La solución es $g(A)={\bf1}\{A\subseteq M\}$ por la fórmula binomial.
Por (2) se obtiene $F_K(t,0,\ldots,0)=[|M|]_t$ para las listas elegidas.
De (3) se sigue que $\chi(K_k)={\bf1}\{k<|M|\}$ en esas mismas listas.
Si $K_k$ contiene una celda, $M$ tiene al menos $k+1$ elementos.
Esto prueba la hipótesis necesaria para la inducción.

Por (3) aplique ahora la inducción en las filas restantes.
Una celda $B$ contribuye al exponente $k$ de la primera fila
exactamente cuando puede completarse con al menos $k+1$ elementos.
Esto identifica el soporte de (1) y prueba que cada coeficiente presente vale uno.
$\square$

## 3. Aciclicidad en las restricciones

Suponga las condiciones 1 a 3 de TTRGX1.
Construya $K$ tomando todos los productos de las clases de cada coloración
y todas sus caras.
Las filas usan copias distintas de $E$.
El soporte de una celda es la unión de sus partes en $E$.
Como las partes son disjuntas, su dimensión es el tamaño del soporte menos $r$.
Para cada $S\subseteq E$ sea $K(S)$ la restricción que permite $S$ en cada fila.
Las celdas de soporte exactamente $S$ corresponden a las coloraciones restringidas.
Son $T(S)$ por [ICOLX2](INDEPENDENCIA_DE_COLORACIONES.md).
El complejo $K(S)$ es vacío si y solo si $S$ no contiene una base.
En efecto cada base tiene $T=1$.

Usamos homología reducida sobre un cuerpo fijo.
Llamamos acíclico a un complejo no vacío con toda esa homología nula.
Probaremos por inducción que cada $K(S)$ no vacío es acíclico.
Cuando $|S|=r$ se trata de un vértice.

Ponga $d=|S|-r>0$ y suponga que $S$ contiene una base.
Sea $L$ la unión de los $K(S\setminus\{e\})$ para $e\in S$.
Todas las intersecciones no vacías son acíclicas por inducción.
El nervio tiene como caras los conjuntos $D$ para los que $S\setminus D$ contiene una base.
Es el complejo de independientes de la matroide dual de $N|S$.

Recordamos las dos justificaciones homológicas que se usan aquí.

* Para una cubierta finita por subcomplejos con intersecciones no vacías acíclicas,
  la unión y el nervio tienen la misma homología.
  En efecto, tome el doble complejo de cadenas celulares de las intersecciones,
  con la otra diferencial dada por las inclusiones con signos alternados.
  Use grado horizontal $p$ para intersecciones de $p+1$ miembros.
  Horizontalmente, cada celda da el complejo de cadenas de un símplice
  sobre los miembros que la contienen.
  Queda en grado horizontal cero el complejo de la unión.
  Verticalmente, cada intersección no vacía solo deja una copia del cuerpo en grado cero.
  Queda el complejo del nervio.
  Las dos filtraciones finitas calculan la misma homología total.
* Los independientes de una matroide de rango $d$ tienen homología reducida
  concentrada en grado $d-1$.
  Para verlo, elimine los lazos e induzca por el tamaño.
  En rango cero use el complejo de la sola cara vacía, de grado reducido $-1$.
  Un colazo da un cono.
  En los demás casos borre un elemento no lazo y no colazo.
  El borrado tiene rango $d$ y el enlace del elemento en el complejo inicial,
  es decir, los independientes de la contracción, tiene rango $d-1$.
  La homología relativa al borrado es la reducida del enlace desplazada un grado,
  como se ve retirando el elemento de las caras que lo contienen.
  Aplique la sucesión exacta del par.

Por tanto $L$ solo puede tener homología reducida en grado $d-1$.
Su dimensión allí es $T(S)$.
En efecto, calcule la característica reducida del nervio mediante los complementos
de los conjuntos generadores, incluyendo la cara vacía.
El resultado es $(-1)^{d-1}T(S)$.

Para obtener $K(S)$ se agregan exactamente $T(S)$ celdas de dimensión $d$.
No puede haber ciclos celulares no nulos de dimensión $d$.
En efecto, cada faceta de una celda con coeficiente no nulo
debe aparecer en otra celda con coeficiente no nulo.
Una faceta se obtiene retirando un punto de una parte no unitaria.
La otra celda de dimensión $d$ cambia solamente el color de ese punto.
Se aplica el camino de [ICOLX1](INDEPENDENCIA_DE_COLORACIONES.md).
Comience en una parte repetida.
En cada color alcanzado cambie un punto original de ese color.
El primer retorno produce un ciclo de cambios prohibido.

En la sucesión exacta reducida del par $(K(S),L)$, el morfismo de borde
desde las $T(S)$ celdas relativas es por tanto inyectivo.
Su destino $\widetilde H_{d-1}(L)$ tiene la misma dimensión.
Es un isomorfismo y queda probada la aciclicidad de $K(S)$.

## 4. Listas independientes y serie

Permita ahora que cada punto tenga su propia lista de colores.
Esto equivale a permitir en cada fila una lista arbitraria de puntos.
Se mantiene que todo complejo resultante no vacío es acíclico.

Induzca por la cantidad de puntos con lista no vacía y distinta del total.
El caso cero es el §3.
En un punto con lista propia permita provisionalmente todos los colores.
Divida ese complejo en dos subcomplejos.
Permita en el primero la lista indicada y en el segundo su complemento.
Una celda usa el punto a lo sumo en una fila, luego ambos subcomplejos cubren el total.
La intersección prohíbe el punto.
La unión y la intersección tienen menos listas propias.
Si la intersección es no vacía, use la sucesión reducida de Mayer y Vietoris.
La aciclicidad de la unión y la intersección implica la de ambas partes.
Si la intersección es vacía, la unión no vacía es conexa por inducción.
Solo una parte puede ser no vacía y coincide entonces con la unión.

Aplique TTRGX2.
Los vectores de (1) son exactamente los exponentes de los divisores pedidos a pesos uno.
Al igualar las variables la serie es
$$
       \sum_{S:\ \operatorname{rg}(S)=r} T(S)(t-1)^{|S|-r}
       =\sum_{A:\ \operatorname{rg}(A)=r}(1-t)^{|A|-r}t^{|E|-|A|}.
$$
Sustituya la definición de $T(S)$ y sume primero en $S\supseteq A$.
El miembro derecho es la serie del vector $h$ pedido por complementos.

Finalmente dé a todas las copias paralelas de un punto su mismo color.
Se conservan las condiciones 1 y 2.
También se conserva $T(E)$.
En la suma alternada cada clase representada aporta
$\sum_{j=1}^{a_e}\binom{a_e}{j}(-1)^j=-1$.
Aplique el resultado de pesos uno a la expansión.
Los tamaños de las clases son ahora las sumas de pesos.
Esto completa la demostración de TTRGX1. $\square$

## 5. Controles

El [programa](tipos_en_todo_rango.py) verifica TTRGX2 en productos de tamaños
$(3,3)$, $(2,2,2)$ y $(2,2,2,2)$.
Recorre todos los subconjuntos de vértices con sus productos inducidos.
Filtra por la condición de Euler en todas las listas.
En los 230, 128 y 5 530 casos respectivos verifica (1) coeficiente por coeficiente.

Para TTRGX1 parte de las catorce familias del
[registro de noviembre](../../avances-2026-11-29/general/registros/universal_7.txt).
Añade sucesivamente tres elementos en serie con los puntos de índices cero, uno y dos.
Para un punto $e$ y su nuevo compañero, agrega un color.
Conserva las listas anteriores dando ese color al compañero.
Agrega también las que dan el nuevo color a ambos y conservan todos los colores.
Deduplica estas últimas.
Cada transversal nueva es base por la descripción de las bases de la extensión en serie.
No surgen ciclos de cambios, pues el nuevo color solo puede dar flechas en un sentido.
El compañero nunca cambia. Solo $e$ puede entrar en ese color o salir de él.
El programa comprueba el cardinal y los numeradores completos para dos vectores de pesos.
El [registro](tipos_en_todo_rango.log) reúne 112 series en rangos tres a seis.
Estos controles no intervienen en las pruebas.

~~~sh
python3 -B tipos_en_todo_rango.py | diff - tipos_en_todo_rango.log
~~~
