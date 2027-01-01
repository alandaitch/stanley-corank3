# Ordenar cada base y comprobar únicamente un punto adicional

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Enunciado

Sea $N$ una matroide sin lazos de rango $r\ge1$ sobre $E$.
Se buscan tipos universales en el sentido de [TTRGX1](TIPOS_EN_TODO_RANGO.md).
Un orden de las bases asigna a cada base una biyección con los $r$ colores.
Es un orden **dentro** de cada base.

Sobre cada conjunto generador $S$ de $r+1$ puntos, forme el grafo siguiente.
Los vértices son las bases contenidas en $S$.
Una arista une dos bases cuando los órdenes coinciden en todos los puntos comunes.
Llamaremos local a la condición de que todos esos grafos sean conexos.

**Teorema candidato ORDBX1.**
Los tipos universales están en biyección con los órdenes que cumplen la condición local.

* Dada la familia, cada base recibe su orden de cualquier coloración donde sea transversal.
* Dado el orden, tome todas las coloraciones sobreyectivas de $E$
  cuyas transversales sean bases con los colores prescritos.

En particular se decide la existencia en corrango tres usando variables de seis valores
sobre las bases y restricciones en conjuntos de cuatro puntos.
No se exige que todo orden sirva.
Los planos proyectivos finitos de [TPLNX1](TRIANGULOS_EN_PLANOS.md)
carecen de órdenes con esta propiedad.

La idea algebraica es separar las variables conservando las primeras relaciones.
Como referencia para el uso de árboles de relaciones en polarizaciones,
véase [Almousa, Fløystad y Lohne](https://arxiv.org/abs/1912.03898).
Allí se estudian potencias del ideal maximal graduado.
Damos la prueba para los ideales de bases que necesitamos.

## 2. El complejo y la necesidad

Dado cualquier orden, forme el complejo $K$ de productos de símplices de
[TTRGX](TIPOS_EN_TODO_RANGO.md), §2, inducido por las bases ordenadas.
En la fila $i$ los vértices posibles son copias de puntos de $E$.
Una celda $(A_1,\ldots,A_r)$ tiene todas las partes no vacías.
Se exige que cada elección de un elemento por parte sea una base en ese orden.
Por tanto las partes son disjuntas como conjuntos de puntos.
Escriba $K(S)$ para las celdas que usan solamente puntos de $S$.

Si hay un tipo universal, cada base aparece como transversal por ICOLX4.
Todas sus apariciones coinciden en los colores por compatibilidad.
Una permutación no idéntica daría un ciclo.
Por [ICOLX3](INDEPENDENCIA_DE_COLORACIONES.md) cada celda de $K$
es una cara de algún producto de la familia.
La recíproca es inmediata.
Por TTRGX1, §3, $K(S)$ es acíclico si $S$ contiene una base.
Sobre $r+1$ puntos es precisamente el grafo del enunciado.
Esto prueba la necesidad.
ICOLX3 aplicado al soporte total prueba también la unicidad de la familia dado su orden.

## 3. Separación de las variables por color

Suponga ahora la condición local.
Trabaje sobre un cuerpo $k$.
En $R=k[x_e:e\in E]$ sea $I$ el ideal generado por los monomios de las bases.
En $R'=k[x_{ie}:1\le i\le r,\ e\in E]$
sea $J$ el ideal generado por los monomios de las bases ordenadas.
El monomio de una base en $J$ incluye el factor $x_{ie}$
si el punto $e$ tiene color $i$.
Escriba $R=R'/D$ identificando las variables de cada punto.
Puede generar $D$ con las formas independientes $x_{ie}-x_{1e}$ para $i>1$.

Afirmamos que $J/DJ\to I$ es un isomorfismo de módulos sobre $R$.
En la presentación de $I$ tome un símbolo $u_B$ por base.
Las relaciones se generan por
$$
            x_f u_B-x_e u_{B-e+f},\qquad e\in B,\ f\notin B,        \tag{1}
$$
cuando ambas son bases.
En efecto, en cada multigrado los símbolos disponibles corresponden a las bases
contenidas en su soporte.
Los intercambios conectan esas bases por el axioma de intercambio.
Las diferencias de los símbolos multiplicados hasta ese multigrado generan todas las relaciones allí.
Además basta usar en (1) las aristas del grafo local.
En el multigrado de $B\cup\{f\}$ cualquier intercambio es suma a lo largo de un camino.
En cada arista los puntos intercambiados tienen el mismo color $i$,
pues coinciden los otros $r-1$ colores.
Por tanto la relación se levanta a $J$ usando $x_{if},x_{ie}$.
Esto prueba la afirmación, pues el mapa ya era sobreyectivo.

Las formas que generan $D$ constituyen una sucesión regular sobre $R'/J$.
Damos los detalles.
Al tensorizar $0\to J\to R'\to R'/J\to0$ con $R$,
el primer grupo de torsión $\operatorname{Tor}_1^{R'}(R'/J,R)$
es el núcleo del mapa de $J/DJ$ en $R$, que acabamos de anular.
Es también la primera homología del complejo de Koszul de las formas sobre $R'/J$,
pues las formas independientes resuelven el cociente $R$ mediante ese complejo sobre $R'$.
Si hay al menos una forma, separe la última.
Por la sucesión exacta del cono, la multiplicación por ella es sobreyectiva
sobre la primera homología de las anteriores.
Esta homología graduada está acotada inferiormente, luego es nula.
La misma sucesión dice que la última forma es inyectiva sobre el cociente por las anteriores.
Induzca sobre la cantidad de formas.
Los cocientes son no nulos porque los ideales son homogéneos propios.

En consecuencia una resolución libre mínima multigraduada de $R'/J$
sigue siendo una resolución libre mínima al identificar las variables de cada punto.
En efecto los grupos de torsión positivos se anulan por regularidad en el complejo de Koszul.
Las entradas de grado positivo siguen en el ideal maximal graduado.
Así los números de Betti de $J$ se suman para dar los de $I$
al reunir los multigrados sobre un mismo multigrado de puntos.
Aquí se retira el primer módulo de las resoluciones de los cocientes.

## 4. Cuenta de celdas por soporte

Para un ideal generado por monomios sin cuadrados y un conjunto de variables $A$,
su número de Betti de índice $j$ en el multigrado sin cuadrados $A$
es la dimensión de la homología reducida de grado $j-1$ de
$$
        \{U\subseteq A:A\setminus U\text{ contiene algún generador}\}.
                                                                    \tag{2}
$$
Esto se obtiene directamente del complejo de Koszul en las variables con coeficientes en el ideal.
En ese multigrado, la base en grado $j$ corresponde a los $U$ de tamaño $j$
de (2) y la diferencial es el borde con signos.
Si no hay generador disponible, todos los módulos son cero.

Para $I$ y $S$ generador, (2) es el complejo de independientes del dual de $N|S$.
Su homología reducida se concentra en grado $|S|-r-1$,
con dimensión $T(S)$, como en TTRGX, §3.
Recordemos que
$$
       T(S)=\sum_{B\subseteq S,\ \operatorname{rg}(B)=r}(-1)^{|B|-r}.
$$

Para $J$ tome $A$ que se proyecta al multigrado de $S$.
Estos multigrados tienen una sola variable por punto de $S$, sin repeticiones.
Agrupe las variables elegidas en sus filas $A_1,\ldots,A_r$.
Si alguna es vacía no hay generadores.
En otro caso (2) es un subcomplejo del join
$\partial\Delta(A_1)*\cdots*\partial\Delta(A_r)$,
donde cada cara es una unión de caras de los distintos factores.
Sus facetas posibles omiten exactamente un elemento por fila.
El complejo completo es una esfera de dimensión $|S|-r-1$.
Una fila unitaria aporta la sola cara vacía al join.
Si todas son unitarias se usa homología reducida en grado $-1$.

La homología en esa dimensión vale uno para la esfera completa y cero si falta alguna faceta.
En efecto, en dimensión positiva cada cara de codimensión uno pertenece a dos facetas.
Un ciclo no nulo debe usar ambas si usa alguna.
El grafo de facetas por esos cambios es conexo,
pues permite cambiar la elección en una fila por vez.
En dimensión cero se requieren ambos puntos de la esfera.
En dimensión menos uno basta la comprobación directa de (2).
La esfera está completa exactamente cuando las filas forman una celda de $K$.

Sume ahora los números de Betti de índice $|S|-r$ usando el §3.
Se concluye que hay exactamente $T(S)$ celdas de soporte $S$ para cada $S$.
No se han supuesto aún ni la pureza del complejo ni la compatibilidad.

## 5. Extensión de cada celda

Como en TTRGX, §3, todo $K(S)$ no vacío es acíclico.
Justificamos el único cambio que requiere aquella inducción.
Para $|S|>r$ se debe excluir un ciclo celular no nulo de dimensión máxima $|S|-r$.
Una faceta de una celda con coeficiente no nulo necesita otra celda de ese soporte.
Se puede mover por tanto cualquier punto de una clase no unitaria a algún otro color.
Comience en una clase repetida y cambie en cada paso un punto original del color alcanzado.
Deténgase en el primer retorno de un color.

Compare las celdas justo al comenzar y al terminar la parte cerrada del camino.
Los únicos cambios son los del ciclo simple.
En los colores del ciclo elija los puntos cambiados.
En todos los colores exteriores elija puntos de las clases comunes.
Se obtiene una misma base con dos órdenes, imposible.
Así no hay ciclo celular.
El resto de la inducción usa precisamente la cuenta del §4.
También se conserva la aciclicidad para listas arbitrarias de colores por punto
por el argumento de Mayer y Vietoris de TTRGX, §4.

Probemos ahora que cada celda se extiende al soporte total.
Sea $S$ su soporte, $d=|S|-r$ y $p\in E\setminus S$.
Ponga $V=S\cup\{p\}$ y
$$
                L=\bigcup_{e\in S} K(V\setminus\{e\}).
$$
El nervio de esta cubierta de $L$ es la eliminación de $p$
en el complejo de independientes de $(N|V)^*$.
Por ser $p$ no lazo en $N$, no es colazo en ese dual.
La eliminación conserva rango $d+1$.
Por el argumento del nervio y la homología de independientes de TTRGX, §3,
se anula $\widetilde H_{d-1}(L)$.
Para $d=0$ esto incluye que $L$ es no vacío.

Por aciclicidad de $K(V)$ la sucesión exacta reducida del par da
$H_d(K(V),L)=0$.
Las únicas celdas fuera de $L$ tienen soporte exactamente $S$ o $V$.
Sus dimensiones son $d$ y $d+1$, respectivamente.
El borde relativo de las segundas sobre las primeras es por tanto sobreyectivo.
Cada celda de soporte $S$ es faceta de alguna celda de soporte $V$.
Repita hasta llegar a $E$.

Tome ya las coloraciones de las celdas de soporte total.
Sus productos y caras forman todo $K$.
Para pesos enteros positivos replique cada punto con su color en cada producto.
El complejo resultante es inducido por las bases ordenadas de la expansión,
dando a cada copia el color original en su base.
En efecto, una celda de la expansión no puede usar copias del mismo punto en dos filas.
Al proyectarla queda una celda original, que acabamos de extender al soporte total.
Recíprocamente todos los productos replicados son válidos.
Además la condición local se conserva.
Si los $r+1$ puntos tienen soportes distintos sirve el grafo anterior.
Si contienen repeticiones y generan, hay una única pareja paralela repetida
en el sentido de copias de un punto original.
Las dos bases posibles coinciden en los colores comunes.

Por los §§3 a 5 aplicados a la expansión se tiene la cuenta por soporte
y la condición de Euler en todas las listas.
Aplique [TTRGX2](TIPOS_EN_TODO_RANGO.md) e iguale las variables como en TTRGX, §4.
Resulta la serie requerida.
Así las coloraciones obtenidas forman una familia universal.
Esto completa la biyección. $\square$

## 6. Controles

El [programa](orden_de_las_bases.py) genera árboles sobre las bases de cada soporte local.
Para un árbol dado, el orden de la primera base determina los demás
por transporte de los colores sobre las aristas.
Basta ensayar árboles generadores porque se exige conexión.
Se usan códigos de Prüfer para enumerarlos.
Se fija el orden de la primera base global para evitar renombramientos.
Se propagan los órdenes posibles y se ramifica cuando quedan varias opciones.
Para cada solución se reconstruyen las coloraciones a partir de las bases.
Se verifican directamente los tres requisitos de TTRGX1.

El [registro](orden_de_las_bases.log) incluye los uniformes de hasta cinco puntos.
En el uniforme de rango tres sobre cinco puntos hay 560 órdenes normalizados.
La misma cuenta se obtiene duplicando un punto en paralelo.
Se ensayan además cinco, seis y siete ternas del plano de Fano
y las correspondientes coextensiones libres, con un punto adicional.
En las coextensiones se toman las cuaternas que contienen alguna base anterior.
Se interrumpe cada búsqueda limitada al alcanzar la cantidad indicada de soluciones.
Una salida nula significa que el recorrido terminó sin solución.
Se obtienen ceros para seis y siete ternas, también en las coextensiones.
Son datos de control. La demostración no usa esas búsquedas.

~~~sh
python3 -B orden_de_las_bases.py | diff - orden_de_las_bases.log
~~~
