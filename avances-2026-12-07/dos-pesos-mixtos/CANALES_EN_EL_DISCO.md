# Canales en el disco y pesos ordenados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio por caminos

Usamos el disco de [Flujos de caras](FLUJOS_DE_CARAS.md), abreviado FC.
En su grafo dual dibuje un nodo por cara, una arista por contacto interno y una salida por arista del borde.
Cada salida termina en el arco de su color $1,2,3$.
Se mantienen las masas enteras positivas $M_F$ en caras y los pesos enteros positivos $d_e$ de aristas y salidas.
Para aristas internas se requiere $d_e<M_F$ en ambas incidencias.
Se suponen por ahora los dos momentos de FC y las sumas de borde $n$ por arco.

Por **canal** entendemos una copia de una arista o salida, orientada y con un color.
Una salida solo admite canales hacia el borde, de su mismo color.
Los canales se unen en los nodos mediante estas tres operaciones.

- Una fuente emite un canal de cada color.
- Un pozo recibe un canal de cada color.
- Un tránsito recibe un canal y emite otro del mismo color.

Cada operación usa una vez cada extremo que interviene en ella.
No se exige dibujar los enlaces internos de un nodo sin cruces.
Se permiten varias operaciones en un mismo nodo.
Escribimos $p_F,q_F,r_F$ para las cantidades de fuentes, pozos y tránsitos.

**Teorema candidato a mano.**
Los cortes de FC equivalen a poder organizar los canales de modo que haya $d_e$ copias sobre cada arista y salida y
$$
                  M_F=p_F+2q_F+r_F.                                    \tag{1}
$$
Se puede exigir que en ninguna cara coincidan fuentes y pozos.
Si se permite que coincidan, se conservan todas las conclusiones siguientes.

Los canales forman caminos monocromos que parten de fuentes y terminan en pozos o en el borde.
Cada camino visita una sola vez cada nodo que usa.
Dos caminos de una misma fuente no vuelven a encontrarse en ningún nodo.
Análogamente dos caminos que llegan a un mismo pozo no habían tenido ningún nodo común antes de él.

Al unir los caminos solo en sus fuentes y pozos se obtienen componentes.
No se los une por compartir un nodo del disco.
Cada componente tiene $h\ge1$ salidas en cada arco y un número $b$ de pozos que satisface
$$
                   h-1\le b\le\binom h2.                               \tag{2}
$$
Tiene $h+b$ fuentes.
Las componentes pueden repetirse con multiplicidades positivas arbitrarias, conservando los cortes, la desigualdad estricta, las sumas del borde y los momentos para la nueva masa total.
El perfil debe comprobarse aparte.
Cuando se cumple el perfil de FC para los pesos deseados, se obtiene el certificado.

## 2. De los repartos a los canales

En cada incidencia de una arista interna la terna de reparto de FC, tras permutar los colores, tiene forma $(d,z,0)$ con $0\le z\le d$ y $d=d_e$.
Lo garantizan los momentos y el argumento de área de FC, §3.
Descompóngala en $d-z$ unidades del primer color y $z$ parejas de los colores primero y segundo.
En la incidencia opuesta use los complementos en los tres colores.
Cada unidad de un color $i$ se interpreta como un canal que sale en ese color.
Su pareja complementaria es la llegada del mismo canal.
En el borde todas las unidades salen al arco correspondiente.
Así, sobre cada arista todos los canales en una misma dirección tienen el mismo color, y en la otra dirección, si hay canales, usan un color distinto.

En $F$ sean $s_i$ las salidas de color $i$ contando también las que van a otros nodos y $a_i$ las llegadas de color $i$, siempre con multiplicidad.
La suma recibida por la cara en el reparto de FC en color $i$ es
$$
                      s_i+\sum_{j\ne i}a_j=M_F .
$$
Por tanto $s_i-a_i$ es independiente de $i$ y vale
$$
                    \sum_{e\ni F} d_e-2M_F=p_F-q_F.                    \tag{3}
$$
Haga tránsitos de igual color hasta agotar las llegadas o las salidas, lo que deja solo fuentes o solo pozos.
Se cumple (1).
Si desea, puede deshacer ternas de tránsitos de los tres colores y formar en cada terna una fuente y un pozo.

Recíprocamente, en cualquier organización como en §1, sume en la incidencia inicial la unidad de su color y en la final de cada arista interna la pareja complementaria.
Cada tránsito y cada fuente aportan uno a cada color, cada pozo aporta dos.
Esto da los repartos de FC y garantiza los cortes.
También se recupera la propiedad de los colores por dirección.
En efecto una de las tres coordenadas agregadas en una incidencia cuenta todas las copias y otra no cuenta ninguna.
Todas las unidades solas deben ser de ese primer color y todas las parejas deben omitir el último.

Fije un color $i$.
El grafo dirigido de FC, §6, permite pasar de una cara a la vecina cuando la primera recibe reparto positivo en ese color en la arista común.
Admite el sentido de cada canal $i$ y el sentido inverso de cada canal de otro color.
No hay ciclos dirigidos de aristas distintas por la unicidad de los repartos.
Un camino monocromo tampoco puede retroceder por su última arista porque los canales de igual color sobre una arista tienen una sola dirección.
Así no puede repetirse ningún nodo, ni hay componentes de tránsitos sin fuente.

Dos caminos de distintos colores $i,j$ desde la misma fuente empiezan por aristas distintas.
Si se reencontrasen, tome el primer nodo del camino $i$ después de la fuente que pertenece al camino $j$.
Los prefijos hasta ese nodo solo coinciden en los extremos.
Al seguir el primero y volver por el segundo se da un ciclo dirigido de FC en color $i$.
Es imposible.
En el caso de dos caminos hacia un mismo pozo, use los sufijos disjuntos antes del pozo, siguiendo el de color $i$ y regresando por el otro.
Esto prueba las afirmaciones de caminos.

## 3. Cuentas por componente

Para una componente $A$ cuente $M_F^A$ por (1) con sus operaciones y $d_e^A$ por sus canales.
Las cantidades pueden ser cero.
Los repartos propios se obtienen como en §2.
La diferencia entre fuentes y pozos cuenta en cada color las salidas al borde.
Llámela $h_A$.
Se tiene
$$
 \sum_F M_F^A-\sum_{e\text{ interna}}d_e^A=h_A,
 \qquad
 \sum_F (M_F^A)^2-\sum_{e\text{ interna}}(d_e^A)^2=h_A^2 .              \tag{4}
$$
La primera igualdad resulta de sumar los repartos de un color.
Para la segunda, cada incidencia conserva un color que cuenta todos los canales presentes y otro que no cuenta ninguno.
En particular $d_e^A\le M_F^A$.
Además las posiciones con reparto positivo en cada color son subconjuntos de las originales, de modo que se conserva el orden cíclico positivo de FC, §3.

Use los desplazamientos de FC, (4), para los repartos propios.
Se obtienen caminos de cara cerrados y posiciones en el plano, permitiendo degeneraciones.
El borde recorre el triángulo $T_{h_A}$ o es constante si $h_A=0$.
Denote por $A_F$ el área orientada doble en cada cara para esta componente.
El orden cíclico y el mínimo cero en cada incidencia dan por la fórmula de área de FC
$$
 A_F=(M_F^A)^2-\sum_{e\ni F}(x_e y_e+y_e z_e+z_e x_e),                \tag{5}
$$
con $(x_e,y_e,z_e)$ el reparto propio de la incidencia.
Si $M_F^A=0$ es inmediato.
La suma de las áreas es $h_A^2$ por cancelación de segmentos internos.
Los términos cuadráticos de dos incidencias opuestas suman $(d_e^A)^2$, pues las ternas son $(d_e^A,z,0)$ y $(0,d_e^A-z,d_e^A)$ en algún orden de colores.
En el borde son cero.
Esto da (4).

Las mismas cuentas valen para cualquier unión de componentes con repeticiones.
También se conservan las desigualdades estrictas al usar todas con multiplicidad positiva, porque cada una satisface la desigualdad débil y en la suma original había holgura.
Por diferencia de los segundos momentos se tiene, para dos componentes distintas,
$$
           \sum_F M_F^A M_F^B-\sum_{e\text{ interna}}d_e^A d_e^B
                                  =h_A h_B.                              \tag{6}
$$

**Área mínima local.**
Si en una cara la componente aporta $p$ fuentes, $q$ pozos y $r$ tránsitos, entonces
$$
                     A_F\ge p^2+q^2+pq+r(p+q).                          \tag{7}
$$
Para verlo expanda (5) por operaciones.
Una fuente aislada aporta área uno por sus tres unidades en incidencias distintas.
Un pozo aislado aporta $4-3=1$ por sus tres parejas en incidencias distintas.
Un tránsito da $1-1=0$.
Para dos operaciones distintas se restan del doble producto de sus masas los términos cruzados de las incidencias comunes.
En una incidencia dos unidades solas del mismo sentido son del mismo color y no cuestan nada.
Dos parejas tienen los mismos colores y cuestan dos.
Una pareja con una unidad cuesta uno, pues la unidad es de un color de la pareja.

| Operaciones | Doble producto | Coste cruzado a lo sumo |
|---|---:|---:|
| Dos fuentes | 2 | 0 |
| Dos pozos | 8 | 6 |
| Fuente y pozo | 4 | 3 |
| Fuente y tránsito | 2 | 1 |
| Pozo y tránsito | 4 | 3 |
| Dos tránsitos | 2 | 2 |

En la última fila, si las dos parejas coinciden en incidencia, no hay otro coste.
En otro caso solo pueden coincidir una unidad con una pareja en cada uno de los dos sentidos.
Esto justifica la tabla y (7).

Toda componente contiene una fuente.
Por (7) se tiene $h_A^2\ge h_A+2b$, donde $b$ es su número de pozos.
En particular $h_A>0$ y se obtiene la cota superior de (2).
Para la inferior, el grafo conectado de fuentes y pozos, omitiendo los extremos libres del borde y tomando cada camino a un pozo como una arista, tiene $h_A+2b$ vértices y $3b$ aristas.
Luego $3b\ge h_A+2b-1$.

## 4. Componentes extremas y árboles

Una componente de peso $h$ con $\binom h2$ pozos tiene un grafo de caminos determinado.
Es el dual de la división de $T_h$ en sus $h^2$ triángulos unitarios de lados paralelos al borde, con una salida por cada lado unitario del borde.
Las fuentes son los triángulos orientados como $T_h$ y los pozos los invertidos.
Aquí se reemplaza cada camino completo por una arista o salida.

En efecto, hay igualdad en la cota de área anterior.
Cada fuente o pozo está solo en su cara para esta componente, sin tránsitos.
Sus tres incidencias no nulas dibujan un triángulo unitario de la orientación correspondiente.
Las demás caras tienen área cero.
Cada una de área cero está contenida en una recta en el dibujo propio.
Para verificarlo con (5), si la masa es positiva y el área nula, no hay tres posiciones distintas de reparto positivo respectivamente en los tres colores, por la identidad de signo de FC, §3.
Si solo hay dos posiciones no nulas, los dos segmentos son opuestos.
Si hay más, por Hall dos colores están confinados a una sola posición.
Ésta tiene por tanto los dos repartos completos y cero en el tercero.
Las restantes posiciones usan solo ese tercer color, dando de nuevo colinealidad.

Los bordes de los triángulos unitarios y los caminos colineales, sumados con orientación, dan exactamente el borde de $T_h$.
Por número de vueltas, en todo punto genérico interior hay un solo triángulo unitario y en uno exterior ninguno.
Como son triángulos de la malla entera, aparece cada uno exactamente una vez.

Para identificar las adyacencias hace falta controlar las caras de puro tránsito.
En una cara de éstas no puede haber dos tránsitos de un mismo color.
En efecto, por la última fila de la tabla y la igualdad en (7), sus parejas entrarían por la misma incidencia.
Remontando esa arista, los dos canales tendrían que proceder de otros dos tránsitos de ese color, pues en una cara con fuente o pozo hay una sola operación de la componente.
Iterando se contradice la finitud de los caminos.
Dos tránsitos de colores distintos deberían por la tabla usar las mismas dos incidencias, en sentidos opuestos.
Al remontar el primero y seguir el segundo se llega a la misma situación en el nodo anterior, ya que una fuente o un pozo aislado no admite una llegada y una salida a la vez.
De nuevo es imposible.
Así cada tránsito va solo en la cara de su componente y en el dibujo propio se reduce a ir y volver por el mismo segmento unitario.
Cada camino transmite por tanto un lado unitario íntegro de una fuente a un pozo o al borde.
La división ya probada obliga a las adyacencias indicadas.

En particular para $h=2$ hay tres fuentes unidas a un pozo central.
Para $h=1$ se tiene un solo árbol con tres brazos al borde, simple por el §2.
Cuando todas las cantidades de (3) son no negativas se pueden elegir solo árboles por el emparejamiento máximo de §2.
Recíprocamente, una descomposición sin pozos exige ese signo.
En tal caso hay $n$ árboles y cualesquiera dos tienen intersección conexa no vacía en el dual interior.
En efecto sus masas y pesos son indicadores de vértices y aristas en cada árbol.
El primer miembro de (6) es entonces el número de componentes del bosque intersección y el segundo es uno.
Nada obliga a que estos árboles se agrupen por los puntos de la geometría.
La diferencia es importante frente a la obstrucción para pesos universales de [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md).

## 5. Una prueba para pesos ordenados o dos pesos

Fije una cadena de conjuntos no vacíos de puntos
$$
                      P_1\subsetneq\cdots\subsetneq P_l=E .
$$
Considere todos los pesos
$$
             a_v=\sum_{j:v\in P_j} u_j,\qquad
             u_1,\ldots,u_{l-1}\ge0,\quad u_l>0
$$
con $u_j$ enteros.
Para una cadena completa son todos los pesos de un orden débil dado.
Con dos conjuntos son dos pesos, incluido el caso de igualdad.

En un disco fijo con arcos fijos marque una cara por recta $L$ y $f_v-1$ aristas internas por punto $v$, siendo $f_v$ la cantidad de rectas por él.
Asigne las masas y pesos prescritos en FC.
Las caras y aristas internas sobrantes se emparejan biyectivamente, con una misma forma lineal homogénea entera fijada en $u$ por pareja.
Las longitudes del borde se pueden elegir de nuevo para cada vector.
Para cada $j$ escriba $M_{F,j},d_{e,j}$ para los coeficientes de $u_j$ en los datos internos.
En las caras prescritas son $|L\cap P_j|$ y en las aristas prescritas $\mathbf1\{v\in P_j\}$.
Las condiciones siguientes son equivalentes.

1. El disco marcado funciona en FC para todos esos pesos, con los mismos datos fijados.
2. En cada capa $j$ los coeficientes internos son no negativos, satisfacen $d_{e,j}\le M_{F,j}$ en las incidencias y admiten los tres repartos de FC, con pesos de borde enteros no negativos de suma $|P_j|$ en cada arco.
   Para $j=l$ se exige positividad en todos los datos y desigualdades estrictas en las incidencias internas.
3. Hay una organización de canales del §1 para el solo vector $u_1=\cdots=u_l=1$ y una asignación de una etiqueta $j$ a cada componente.
   Las operaciones y canales de etiqueta $j$ dan exactamente los coeficientes $M_{F,j},d_{e,j}$ por (1) y por multiplicidades internas.
   La etiqueta $l$ da positividad de masas, aristas y salidas y desigualdades estrictas internas.

En particular al buscar la tercera condición se pueden permitir fuentes y pozos simultáneos.
Con dos pesos el vector agregado usa solo los pesos dos y uno.
La equivalencia no dice que cualquier solución para ese único vector admita las etiquetas requeridas.

**Prueba.**
De la primera condición tome primero $u_l=1$ y los demás cero, lo que da la última capa.
Para $j<l$ mantenga $u_l=1$, haga tender $u_j$ a infinito con las demás diferencias cero y divida por $u_j$.
Al pasar a una subsucesión convergen los repartos y los pesos de las salidas pues están acotados después de dividir.
Se obtienen los datos internos de la capa $j$ y los repartos reales con sumas de salida enteras por arco.
Se pueden elegir repartos enteros.
En cada color reúna las salidas de su arco en una oferta única de tamaño $|P_j|$ hacia todas sus caras incidentes.
El flujo entero de FC, §2, se aplica a esta red con capacidades enteras y solución real.
Luego se distribuye la oferta de cada cara de ese arco por alguna de sus salidas correspondientes.
Los arcos usan salidas distintas.
Esto prueba la segunda condición.

Su suficiencia es el argumento de [Flujos débiles](FLUJOS_DEBILES.md), §5.
Se suman los datos de cada capa con multiplicidad $u_j$.
La última capa da todas las desigualdades estrictas, y el marcado garantiza el perfil.
El disco funciona directamente en FC.

Para ver la tercera condición, sume los repartos enteros con multiplicidad uno por capa.
Se tiene el disco estricto para el vector agregado.
En cada incidencia hay por tanto un color de reparto completo y otro de reparto nulo.
Lo mismo se cumple en todas las capas con esos mismos dos colores, pues cada reparto está entre cero y el peso de la capa en esa arista.
Ejecute la descomposición del §2 dentro de cada capa por separado.
Las operaciones se suman dando (1) y las componentes quedan etiquetadas como se pidió.
En sentido inverso extraiga las componentes de cada etiqueta, que dan sus propios repartos por el §3.
Sus sumas de borde por arco son $\sum_F M_{F,j}-\sum_e d_{e,j}=|P_j|$ contando solo aristas internas en la resta, por el marcado y la cancelación por parejas.
Esto concluye la prueba.

Si no se ha fijado el marcado, basta para la construcción que la diferencia de histogramas de los vectores de etiquetas en caras y aristas internas sea la correspondiente a las rectas y los puntos.
En efecto cada elección de multiplicidades evalúa esos vectores mediante el mismo producto escalar, por lo que se conserva el perfil.
Hay que mantener las condiciones estrictas de la última capa.
La equivalencia anterior con una familia para todos los pesos se refiere al disco marcado y a las formas homogéneas fijadas.
No da obstrucción si se permite cambiar de disco o de fórmulas al variar los pesos.

## 6. Control

[Programa](control_canales_en_el_disco.py) y [registro](canales_en_el_disco.log).
Usa los programas de Flujos de caras y Redes oblicuas y se ejecutó con NetworkX 3.7.
Las pruebas de la nota son a mano.

Para los 1.094 conjuntos no vacíos de sitios de masas tres a seis se usaron tres elecciones de enlaces por disco.
Se hicieron cuantos tránsitos fuera posible en cada color, se hicieron los mínimos compatibles con (1) y se usó una elección intermedia al azar, admitiendo empates con las anteriores.
Se comprobaron caminos, momentos, (6), (7) y la estructura de las componentes extremas por isomorfismo de grafos con tipos de vértice y colores de arista.
Se usaron también todos los sitios de masa nueve cuyas tres coordenadas son congruentes módulo tres.
Esa elección de canales produjo dos componentes extremas de peso tres.

En el caso de tres puntos independientes, numerados cíclicamente, se colocó la fuente de cada punto $i$ en la recta $\{i,i+1\}$.
De ahí salen al borde los colores $i,i+1$ y se envía el color $i-1$ a la recta $\{i-1,i\}$, que lo lleva al borde.
El disco es un triángulo en el dual interior con dos salidas por nodo, una por color de los puntos de la recta.
Se tomaron las cadenas de prefijos de los seis órdenes, con uno, dos o tres conjuntos, y tres elecciones de multiplicidades por cadena.
Son 72 comprobaciones de los balances por capas.
