# Árboles ternarios, identidad de incidencia y cajas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Tres niveles distintos

Use las matrices $U,V,J,K$ de [Isometría de las masas](ISOMETRIA_MASAS.md).
La simplificación $N$ tiene rango tres y conjunto de puntos $E$.
Sus pesos $a_p$ suman $n$.
Escriba $w(S)=\sum_{p\in S}a_p$.

**Resultado candidato a mano.**
Toda simplificación tiene órdenes estrictos realizables y emparejamientos con
$$
 VJ=K.
$$
El emparejamiento natural es rígido.
Su solución para las masas canceladas es entera en todos los pesos enteros.
Incluso se obtienen sitios positivos de suma $n$.
Pueden faltar las desigualdades de los órdenes escogidos.

Para separar las cuestiones usaremos un árbol ternario con una caja por nodo interno.

1. El árbol determina una isometría de órdenes realizables.
   Las etiquetas de subconjuntos darán la identidad matricial sin usar las desigualdades.
2. Para que los sitios respeten unos límites recursivos, se deben satisfacer comparaciones de masas.
   Esos límites bastan para obtener un certificado y permiten girar los tres lados.
   Ya fallan en todo árbol para el uniforme de siete puntos sin multiplicidades.
3. Todavía puede funcionar el mismo reparto de cajas con otros órdenes.
   Basta que sean disjuntas y su unión sea un ideal de orden.
   Damos un criterio exacto cuando se piden además prefijos que sean ideales.

El último requisito de prefijos permite en particular todas las pilas reales.
No sabemos si siempre se consigue una partición en cajas con estos datos.

## 2. Operación local y árbol

Use un árbol con $h$ nodos internos.
Cada nodo interno tiene tres hijos ordenados, numerados de uno a tres.
Hay $2h+1$ hojas.
Cada vértice tiene un origen $b$ y una masa $M=n-|b|$.
En la raíz ponga $b=(0,0,0)$.

En un nodo interno elija tres lados positivos $t_1,t_2,t_3$ de suma $M$.
Tome el sitio $p=b+t$ y la caja semiabierta
$$
 R=[b,p)=\prod_{i=1}^3 [b_i,p_i).
$$
El hijo $i$ tiene origen $b+t_i e_i$ y masa $m_i=M-t_i$.
Las hojas no tienen caja.
En esta nota las cajas de distintos nodos tendrán orígenes posiblemente distintos.

A partir de las masas de los tres hijos se recuperan las salidas
$$
 M=\tfrac12(m_1+m_2+m_3),\qquad t_i=M-m_i.                          \tag{1}
$$
Esta aplicación lineal de tres entradas a cuatro salidas conserva suma y norma.
Se comprueba sustituyendo (1).
Compóngala desde las hojas hasta la raíz.
Quedan como entradas las masas de las hojas.
Como salidas quedan los $3h$ lados y $n$.
Se conservan suma y norma porque cada masa interna intermedia aparece en ambos lados.
Denote por $U_T$ esta isometría racional.

Si las cajas enteras son disjuntas y su unión es un ideal de orden, dan sitios maximales distintos.
Todos suman $n$.
Cada celda está dominada por el maximal de su caja, luego el ideal es puro.
Para la serie $H$ de la unión se obtiene
$$
 1-(1-s)^3H(s)
 =\sum_{f\text{ hoja}}s^{n-M_f}
 -\sum_{v\text{ interno},i}s^{n-t_{vi}}+h s^n.                      \tag{2}
$$
En efecto, cada caja aporta $s^{|b|}\prod_i(1-s^{t_i})$ al producto $(1-s)^3H$.
El término de origen de cada hijo interno se cancela con el de su padre.
El de la raíz se cancela con uno.
También vale la versión multigraduada.
Los exponentes positivos de las hojas son $b_f$.
Los negativos son $p_v-t_{vi}e_i$.
Por último están los $h$ sitios.

## 3. Cuándo los prefijos son ideales

Fije cualquier orden de cajas que respete la precedencia entre ancestros y descendientes.
Al agregar una caja $[b,p)$, exija estas dos condiciones.

- El origen $b$ no pertenece a la unión anterior.
- Para cada $i$ con $b_i>0$ existe un sitio anterior $q$ con
  $$
    q_i=b_i,\qquad q_j\ge p_j\quad(j\ne i).                         \tag{3}
  $$

Esto equivale a que las cajas sean disjuntas y todos los prefijos sean ideales de orden.
En efecto, suponga que la unión anterior es un ideal.
La ausencia de $b$ equivale a la disjunción de la caja con esa unión.
En la cara inferior $i$, reste $e_i$ al exponente de coordenadas $b_i$ y $p_j-1$ para $j\ne i$.
Ese vecino debe pertenecer al ideal anterior.
El sitio que lo cubre tiene $q_i\ge b_i$ y $q_j\ge p_j$.
No puede tener $q_i>b_i$ porque cubriría $b$.
Recíprocamente, por (3) todo vecino inferior de la cara pertenece al ideal anterior.
Así sigue siendo un ideal al agregar la caja.

## 4. Límites recursivos y órdenes realizables

En la raíz fije tres límites $L_i=n$.
En cada nodo interno pida $t_i\le L_i$ para los tres lados.
Al hijo $i$ pásenle los límites
$$
 L'_i=L_i-t_i,\qquad L'_j=t_j\quad(j\ne i).                         \tag{4}
$$

**Suficiencia.**
Estos límites garantizan el criterio del §3 en todo orden que respete los ancestros.
Para un nodo con $b_j>0$, sea $q^{(j)}$ el sitio del último ancestro que modificó la coordenada $j$.
Entonces $q^{(j)}_j=b_j$.
Se tiene
$$
 L_i=\min\big(\{M\}\cup\{q^{(j)}_i-b_i:j\ne i,\ b_j>0\}\big).
                                                                         \tag{5}
$$
Para la raíz vale por definición.
Al pasar al hijo $i$, cada candidato del límite $i$ disminuye en $t_i$.
Para $j\ne i$ aparece el candidato $p_j-b_j=t_j$.
Los candidatos anteriores conservados son al menos $t_j$.
La masa $M-t_i$ supera $t_j$.
Esto prueba (5) por inducción.
Resulta (3) con los sitios indicados.

Falta verificar la ausencia de cada origen.
Considere los nodos internos pendientes cuyo padre ya se procesó, inicialmente solo la raíz.
Sus orígenes son ausentes mínimos distintos.
En efecto, al agregar una caja solo se cubren exponentes mayores o iguales a su origen.
Los otros ausentes mínimos siguen ausentes y mínimos.
El hijo interno $i$ tiene origen $b'=b+t_i e_i$ todavía ausente.
Su vecino $b'-e_i$ pertenece a la caja nueva.
Si $b_j>0$ con $j\ne i$, el sitio $q^{(j)}$ cubre $b'-e_j$.
En la coordenada $i$ se usa $t_i<L_i$.
Vale porque el hijo tiene un lado positivo acotado por $L_i-t_i$.
En la tercera coordenada basta (3).
Los nuevos orígenes son distintos entre sí.
No pueden coincidir con otro pendiente porque dominan al origen recién cubierto.
Esto prueba la inducción.

Sin empates entre coordenadas del mismo eje, (4) también es necesario para esos prefijos.
En efecto, (3) solo puede usar al último ancestro que modificó el eje.
Por (5), los límites se cumplen desde la raíz.
Con empates, un testigo distinto puede servir.

**Realización estricta abstracta.**
Para cualquier árbol elija masas reales positivas sin exigir etiquetas de puntos.
Si $L_i>0$ para todo $i$ y $\sum_i L_i>M$, se puede elegir $0<t_i<L_i$ con suma $M$.
Por ejemplo, tome los lados proporcionales a los límites.
En el hijo $i$ los límites son positivos y su suma vale
$$
 (M-t_i)+(L_i-t_i)>M-t_i.
$$
Partiendo de la raíz, todo árbol admite elecciones estrictas.

Con $n$ variable y dos lados libres por nodo interno se obtiene un abierto no vacío.
Se puede evitar toda igualdad de coordenadas del mismo eje entre sitios distintos.
Para un par, elija un nodo que no sea ancestro del otro.
Su sitio varía en el eje considerado al variar sus lados, sin cambiar el otro sitio.
Así cada igualdad vive en un hiperplano propio.
Tome un punto racional del abierto restante y multiplique para obtener datos enteros.

**Interpretación como isometría de órdenes.**
Fije los órdenes de esos sitios.
La fórmula (2) multigraduada tiene $2h+1$ ocurrencias positivas antes del grado $n$ y $3h$ negativas.
Según [Isometría de las masas](ISOMETRIA_MASAS.md), §2, ninguna se cancela en el numerador multigraduado.
Las primeras dan exactamente los ausentes mínimos.
Las negativas dan exactamente las duraciones.
En efecto, las cantidades de ambos signos ya son las exigidas sin empates.
Cada exponente negativo identifica su sitio por sus dos coordenadas conservadas.

Las identificaciones valen en un abierto de esos mismos órdenes y límites estrictos.
La inversión (1) establece una biyección lineal entre las masas de hojas y los parámetros libres.
En un sentido se usan los lados para hallar los hijos.
En el otro, (1) recupera todos los lados y el total.
También la transformación entre parámetros y sitios es invertible, restando el origen en cada paso.
Por tanto $U_T$ coincide con una matriz $U$ de la nota citada, salvo permutaciones de etiquetas.
Basta la coincidencia en un abierto para la identidad lineal.
En particular, las fórmulas lineales de recuperación de sitios valen fuera de ese abierto.
Eso no prolonga las desigualdades de los órdenes.

## 5. Etiquetas que producen la identidad de incidencia

Etiquete la raíz con $E$.
En un nodo con etiqueta $S$, separe $S$ en tres subconjuntos no vacíos $T_1,T_2,T_3$.
Tome $t_i=w(T_i)$ y etiquete al hijo $i$ con $S\setminus T_i$.
Se pueden permutar los tres lados en cada nodo.
Las masas de hojas y lados satisfacen (1) por construcción.

Para el sitio de cualquier nodo, las tres coordenadas son masas de una partición de $E$.
En efecto, los conjuntos excluidos durante el camino son disjuntos entre sí y con el conjunto restante.
Cada coordenada de $b$ suma los excluidos en su eje.
Después se agrega el conjunto $T_i$ del nodo.

Use $[S]$ para un símbolo formal por subconjunto no vacío.
El balance del árbol suma los símbolos de hojas y resta los símbolos de lados internos.
Para una restricción de rango al menos dos sobre $S$, defina
$$
 D(S)=\sum_{L\text{ recta de }S}[L]-\sum_{p\in S}(d_p(S)-1)[\{p\}].
$$
Aquí $d_p(S)$ cuenta las rectas de la restricción.
Si $S$ tiene rango dos, tome $S$ como única recta y $D(S)=[S]$.

**Construcción.**
Para rango dos basta una hoja.
Para rango tres elija un centro $p$ y ponga $Q=S\setminus\{p\}$.
Sean $R_1,\ldots,R_k$ los grupos reales por $p$ sobre $Q$.
Hay al menos dos.
Tome cualquier árbol binario con esos grupos como hojas.

En cada bifurcación, use las tres partes $\{p\},B,C$.
Aquí $B,C$ son las uniones de grupos de las dos ramas.
Para los hijos que conservan $p$ siga las ramas correspondientes.
Al llegar al grupo $R_i$ deje la hoja $R_i\cup\{p\}$.
Para el hijo que excluye $p$ en la primera bifurcación use recursión sobre $Q$.
En las demás bifurcaciones deje ese hijo como hoja.

**Verificación.**
En cada bifurcación salvo la primera, la hoja que excluye $p$ cancela un lado del padre.
Queda el balance
$$
 D(Q)+\sum_{i=1}^k\big([R_i\cup\{p\}]-[R_i]\big)-(k-1)[\{p\}].
                                                                         \tag{6}
$$
Cada grupo de al menos dos puntos era una recta de $Q$ y se extiende por $p$.
Un grupo unitario da una recta nueva e incrementa en uno el grado de su punto.
El grado de $p$ es $k$.
Así (6) es precisamente $D(S)$, también cuando $Q$ tiene rango dos.
Por inducción se obtiene $D(E)$.

Este balance ya fija el número de nodos internos.
Al evaluar todos los símbolos en uno se obtiene $2h+1-3h=1-h$.
La misma evaluación en $D(E)$ da el valor requerido por [Isometría de las masas](ISOMETRIA_MASAS.md), §5.

**Identidad matricial.**
Empareje hojas y lados del mismo subconjunto hasta agotar las coincidencias.
Las hojas restantes son las rectas, una por recta.
Los lados restantes son $d_p-1$ copias de cada punto.
Los subconjuntos de los pares dan un vector $z$ de masas canceladas.
Cada componente es una forma lineal entera en los pesos $a$.

Para cualquier $a$, la isometría $U_T$ aplicada a las hojas recupera las salidas por (1).
Con las permutaciones indicadas, queda
$$
 U_T\binom{Ja}{z}=\binom{Ka}{z}.
$$
Por el §4 es una isometría de órdenes realizables.
Al eliminar las parejas como en [Isometría de las masas](ISOMETRIA_MASAS.md), §4, resulta $VJa=Ka$ para todo $a$.
Es decir, $VJ=K$.
Se usaron igualdades de subconjuntos, incluso cuando hay coincidencias numéricas adicionales.
Esto prueba el resultado abstracto del §1.

**Rigidez para el emparejamiento natural.**
La siguiente mejora surgió en la revisión independiente.
Empareje en la recursión exactamente como en (6).
Primero conserve los pares elegidos dentro de $Q$.
Cada bifurcación distinta de la primera aporta una hoja sin $p$.
Empareje esa hoja con el lado correspondiente de su padre.
Por último, para $|R_i|\ge2$ empareje el lado $R_i$ con la hoja de su recta en $Q$.
Esa hoja estaba libre después de las cancelaciones internas de $Q$.
No se usan otras parejas.
Esta regla especifica las ocurrencias, incluso si un subconjunto aparece varias veces.

Para esta elección vale $\ker(1-C)=0$ en la notación de Isometría, §4.
En efecto, considere datos homogéneos con todas las masas de rectas libres iguales a cero.
Suponga que las entradas y salidas emparejadas coinciden.
Por conservación de la norma, todas las salidas libres son cero.
En particular cada lado unitario de centro $p$ es cero.
Los lados pueden ser reales arbitrarios en este argumento.

Las hojas $R_i\cup\{p\}$ son libres.
Por (1), la masa de cada una es la suma del lado de centro y del lado $R_i$.
Luego cada lado $R_i$ es cero.
Suba ahora desde las hojas del árbol binario.
Si los dos lados de ramas son cero, la masa de la hoja que excluye $p$ es cero.
Cuando la bifurcación no es la primera, el lado emparejado de su padre queda en cero.
Así todos los lados de ramas quedan en cero.

Cada hoja de recta antes libre en $Q$ sigue libre o se emparejó con un lado $R_i$.
En ambos casos vale cero.
Por inducción en $Q$, todos los pares restantes se anulan.
La base de rango dos consta de una sola hoja.
Esto prueba que el núcleo es trivial, sin usar las desigualdades.

Cuando las cajas son disjuntas y forman un ideal, (2) da exactamente la serie requerida.
Esto usa el balance de subconjuntos, sin exigir los órdenes de realización estricta del §4.

## 6. Rotaciones y límites del criterio

**Un árbol sin eje de espesores representables.**
Use el uniforme de rango tres y cuatro puntos de pesos
$$
 (P,A,B,C)=(30,28,16,24).
$$
La suma 98 tiene representación única.
En efecto, los pesos son $32-2^i$ para $i=1,2,3,4$.
Una representación con $r$ términos exige una suma de potencias $32(r-3)-2$.
Por tanto $r\ge4$.
Al combinar pares de potencias iguales menores que 16, quedan una copia de $2,4,8$ y $2r-7$ copias de 16.
Los $2r-4$ términos finales no superan los $r$ iniciales.
Así $r=4$ y no hubo combinaciones.

En la raíz use los lados $(P,A,B+C)$.
El primer hijo usa $(A,C,B)$ y el segundo usa $(B,P,C)$.
No hay más nodos internos.
Los pares entre $A,B,C$ aparecen en el primer hijo.
Los pares entre $P,B,C$ aparecen en el segundo.
El par $B,C$ aparece dos veces y se cancela una con el tercer lado de la raíz.
El tercer hijo aporta el par $P,A$.
Cada símbolo unitario se resta dos veces.
Es el balance requerido.

Los límites de los dos hijos son $(68,28,40)$ y $(30,70,40)$ respectivamente.
Los lados elegidos cumplen las desigualdades estrictas.
Los sitios son
$$
 (30,28,40),\qquad(58,24,16),\qquad(16,58,24).
$$
En cada eje los espesores son las diferencias consecutivas de coordenadas distintas, incluyendo el cero.
En efecto, cada valor de coordenada señala la aparición de algún maximal.
En los tres ejes hay espesores $14,4,8$, respectivamente.
Ninguno es representable porque todos son menores que 16.
Así las cajas del árbol permiten certificados fuera de la hipótesis de [Secciones impuras](SECCIONES_IMPURAS.md), §1.

**Obstrucción a los límites recursivos.**
Suponga que se respetan los límites del §4 y que la raíz tiene sitio $t$.
Todo sitio $p$ del subárbol del hijo $i$ satisface $p_j\le t_j$ para ambos $j\ne i$.
En efecto, mientras no se vuelva a modificar $i$, vale por (5).
Si se modifica, en el nuevo hijo siguen valiendo las dos cotas, por (4).
Equivalentemente, $b_j+L_j$ nunca aumenta al pasar a un hijo, y ya vale $t_j$ en el hijo $i$.

Tome el uniforme de rango tres sobre $s\ge7$ puntos con pesos uno.
Se requieren $\binom{s-1}{2}$ sitios, tantos como ternas enteras positivas de suma $s$.
Por tanto se requieren todas.
Alguna coordenada $t_i$ vale al menos tres.
La terna $t-2e_i+e_j+e_k$ es positiva pero supera a la raíz en dos coordenadas.
Ningún subárbol la contiene.
Esto excluye los límites del §4 para cualquier árbol, incluso sin etiquetas de subconjuntos.
No impide otros órdenes de cajas.

## 7. Toda pila real se recupera por prefijos

Parta de una pila real en el sentido de [Secciones puras](SECCIONES_PURAS.md).
Use el procedimiento del §5 desde el último centro de inserción hacia los anteriores.
En cada fila ponga la parte del centro sobre el eje uno.
Respete el orden de los grupos reales en la pila.
Cada bifurcación divide un segmento consecutivo de grupos en dos segmentos, izquierdo y derecho.
Coloque sus masas en los ejes dos y tres respectivamente.

Para un centro $p$ escriba $b$ para la suma de pesos de los centros posteriores.
Sea $M$ la masa de los puntos anteriores.
Escriba $0=s_0<s_1<\dots<s_k=M$ para las sumas parciales de los grupos.
En la bifurcación de un segmento desde $s_l$ hasta $s_r$, corte en $s_j$, con $l<j<r$.
La caja es
$$
 [b,b+a_p)\times [s_l,s_j)\times [M-s_r,M-s_j).
$$
Esto se obtiene desde la raíz aplicando los orígenes del §2.
Al pasar al subárbol izquierdo se aumenta la tercera coordenada del origen.
Al pasar al derecho aumenta la segunda.

En el plano transversal, procese cada padre antes de sus hijos.
Las cajas proyectadas son disjuntas.
Su unión es la escalera de todos los cortes, con esquinas $(s_j,M-s_j)$ en anchuras.
En efecto, al cortar un segmento por primera vez queda el rectángulo de la bifurcación.
Los dos subárboles agregan escalones arriba y a la derecha.
Para la parte superior usan abscisas menores que $s_j$ y ordenadas desde $M-s_j$.
Para la derecha usan abscisas desde $s_j$ y ordenadas menores que $M-s_j$.
Por inducción en cada segmento, todo prefijo de la fila forma una escalera desde el origen transversal.

Procese la fila entera antes del hijo que excluye al centro de su primera bifurcación.
Las ventanas de la pila garantizan que cada escalera cabe en la fila anterior de este recorrido.
Los intervalos del eje uno son contiguos y avanzan desde cero.
Así todos los prefijos son ideales y no hay solapes.

Por ejemplo, para el uniforme con pesos uno ordene los puntos por sus etiquetas.
En cada fila use el mismo orden restringido.
Los cortes son todos los enteros interiores y las ventanas se cumplen.
Esta construcción sirve para todo $s$, incluido el caso excluido por los límites del §6.

## 8. Control finito

El [programa](control_seccion_arbol.py) produjo el [registro](seccion_arbol.log).
Usa el enumerador de espacios de [Secciones puras](control_secciones_puras.py).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_seccion_arbol.py
~~~

Se recorrieron los árboles ternarios ordenados con uno a cinco nodos internos.
Las cantidades respectivas fueron $1,3,12,55,273$.
Para cada árbol se generó una elección estricta.
Se compararon los orígenes de hojas con los ausentes mínimos enumerados por coordenadas.
También se compararon los lados con las duraciones y se verificó la inversión (1).

Para el §5 se recorrieron todos los espacios etiquetados de tres a cinco puntos.
Se usaron todas las elecciones recursivas de centros y árboles binarios.
No se distinguieron las permutaciones de los tres ejes ni el intercambio de ramas binarias.
Para cada árbol se verificaron los emparejamientos de subconjuntos y cada columna de incidencia.
Se calculó también el determinante de $1-C$ tras multiplicar la matriz por $2^h$.
Nunca fue cero.

| Puntos | Espacios | Árboles etiquetados | Parejas canceladas en total |
|---|---:|---:|---:|
| 3 | 1 | 3 | 0 |
| 4 | 5 | 84 | 84 |
| 5 | 31 | 12555 | 37350 |

Se comprobaron los prefijos de las tres cajas rotadas del §6 mediante sus monomios.
También se verificaron los prefijos del uniforme con pesos uno, de tres a doce puntos.
En los casos de siete a doce puntos comprobamos la obstrucción para cada posible raíz.
Estos controles no intervienen en las pruebas.
