# Plantillas con las rectas sin asignar

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. La pregunta y el resultado

Sea $N$ simple de rango tres sobre $E$, con rectas $\mathcal L$.
Por el punto $p$ pasan $f_p$ rectas.
Los pesos enteros positivos $a_p$ suman $n$ y cada recta $L$ pesa $w_L=\sum_{p\in L}a_p$.

Use una plantilla estricta de [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md), §1, con una libertad adicional.
En cada elección de los pesos se puede permutar arbitrariamente la asignación de las rectas a las caras prescritas.
Llamaremos nodos a las caras en el grafo interior dual.
Quedan fijos el disco con sus tres arcos, el conjunto de nodos prescritos, las $f_p-1$ aristas internas asignadas a cada $p$ y las parejas de cancelación entre los demás nodos y las demás aristas internas.
En cada pareja las dos masas son iguales, con valor libre según la solución.
Los pesos de las salidas y los repartos de los tres colores también pueden cambiar.
En cada incidencia interna se pide peso de arista estrictamente menor que la masa del nodo.

Para $S\ne\varnothing$ diga que se alcanza el límite de $S$ si se admiten pesos positivos que, después de multiplicar todos los datos por un mismo factor positivo en cada ensayo, tienden a uno en $S$ y a cero fuera de $S$.
Se trata de sucesiones de soluciones estrictas.
Se admiten igualdades en el límite.

**Teorema candidato a mano.**
Son equivalentes las siguientes condiciones de existencia para $N$.

1. Una sola plantilla con esta libertad admite todos los pesos enteros positivos.
2. Una sola plantilla con esta libertad alcanza los límites de cada punto y de cada recta.
3. Existe el grafo de árboles del §2 de Obstrucción de árboles.
4. Una sola plantilla con asignación fija de rectas y sin cancelaciones admite todos los pesos enteros positivos.

La implicación nueva es de 2 a 3.
No requiere que una misma asignación de masas a nodos se repita entre los ensayos.
El grafo en 3 tiene un nodo por recta y un árbol por punto que une exactamente sus rectas, con una salida por cada uno de los tres arcos.
Se dibuja en el disco sin cruces, salvo los nodos comunes.
La implicación de 3 a 4 es el §4 de la referencia.
Las otras dos implicaciones son inmediatas, pues para obtener los límites se pueden usar pesos $k$ en $S$ y uno fuera, y dividir por $k$.

En particular el plano de Fano sigue sin admitir una plantilla universal de este tipo.
La obstrucción es del §5 de la referencia.
Esta conclusión no impide cambiar de plantilla con los pesos ni contradice la existencia de certificados de Stanley para Fano.

## 2. El grafo interior y los límites en un punto

Para cada conjunto no vacío de nodos $U$, use
$$
 W(U)=\sum_{F\in U}M_F-\sum_{e\text{ dentro de }U}d_e
                  \ \ge\ \max_{F\in U} M_F .                         \tag{1}
$$
Aquí $M_F$ es la masa de un nodo y $d_e$ el peso de una arista interna.
La desigualdad es la del §3 de Obstrucción de árboles y pasa a límites.
Los dos momentos que requiere se conservan al permutar las rectas.
El grafo interior es conexo por la subdivisión del disco.

**Grado interno.**
Cada nodo tiene al menos dos incidencias internas.
Hay al menos dos nodos por las rectas prescritas.
Si un nodo $F$ fuera hoja, la única arista interna incidente, de peso $d<M_F$, no podría cubrir su demanda de ningún color.
Necesitaría salidas de los tres colores.
El conjunto de los otros nodos es conexo.
También necesita salidas de los tres colores, porque su valor en (1) alcanza por lo menos la masa del vecino de $F$, mayor que $d$.
En efecto, en cada color $W(U)$ es lo recibido por salidas y por aristas que cruzan el corte.
Tendríamos dos subgrafos conexos disjuntos que llegan a los tres arcos abiertos del borde.
Es imposible por separación en el disco.
Un árbol mínimo que une las tres salidas de uno de ellos deja regiones en contacto con solo dos de los arcos abiertos.

**Soportes.**
Fije una solución estricta de referencia.
En cada pareja de cancelación, el nodo emparejado tiene masa estrictamente menor que ambos extremos de su arista.
Esta comparación orienta los pasos desde el nodo emparejado hacia los extremos.
No hay ciclos de pasos porque aumentan la masa en la solución de referencia, y todo recorrido maximal termina en un nodo prescrito.
En particular las masas están acotadas por $n$ en cada solución.
Los repartos y las salidas también están acotados por $n$.
Podemos tomar subsucesiones convergentes de todos los datos normalizados en cada límite.

Para cada $p$ elija un límite en ese punto.
Los nodos prescritos tienen $f_p$ unos y el resto ceros, aunque no sepamos qué rectas se les asignaron.
Las aristas prescritas de valor uno son precisamente las de $p$.
Denote por $G_p$ el subgrafo de nodos y aristas internas de valor uno.
Toda arista de valor uno tiene ambos extremos de valor uno.
Las parejas de cancelación aportan la misma cantidad de nodos y de aristas a $G_p$.
Así el número de aristas de $G_p$ es el de nodos menos uno.
Por (1) en cada subconjunto no vacío de sus nodos hay a lo sumo tantos enlaces de valor uno como nodos menos uno.
Luego $G_p$ es un árbol.

Como en la referencia, ningún nodo queda con valor estrictamente entre cero y uno.
En caso contrario tome uno de masa de referencia máxima entre los de valor fraccionario.
Es de cancelación.
Los dos extremos de su arista emparejada tienen mayor masa de referencia y valor límite al menos el de ese nodo.
Por tanto pertenecen a $G_p$.
La arista de valor fraccionario entre ellos contradice (1) en el conjunto de nodos de $G_p$, donde el árbol ya usa todo lo permitido.
Las aristas internas también tienen valores cero o uno.

Cada $G_p$ toca los tres arcos por salidas porque en el límite cada color aporta uno y solo lo pueden recibir nodos de valor uno.
Al elegir una salida por color se pueden separar las copias contiguas de una misma salida usadas por varios árboles.
Llame soporte de un nodo al conjunto de los $p$ para los que pertenece a $G_p$.
Cada paso de cancelación descrito antes lleva a un soporte que incluye al inicial.

**Ningún soporte vacío.**
Sea $Z$ el conjunto de nodos de soporte vacío.
Todo nodo prescrito o no que sea extremo de una arista de $p$ tiene a $p$ en su soporte.
Por tanto las aristas que tocan $Z$ son de cancelación y tienen sus nodos emparejados en $Z$.
Hay a lo sumo $|Z|$ de esas aristas, contando una sola vez las internas a $Z$.
Si $Z$ no fuera vacío, sería propio porque hay nodos de valor uno.
Por conexidad habría una arista saliente.
La suma de grados internos del grafo original en $Z$ sería estrictamente menor que $2|Z|$.
Contradice la cota de grado.

## 3. Los límites de recta recuperan las incidencias

Denote por $A_p$ el conjunto de nodos prescritos que pertenecen a $G_p$.
Se tiene $|A_p|=f_p$.
Para $p\ne q$, los árboles $G_p,G_q$ tienen un nodo común porque ambos llegan a los tres arcos.
Si ese nodo es de cancelación, siga pasos crecientes de la referencia hasta uno prescrito.
Se conservan $p,q$ en su soporte.
Así
$$
                              A_p\cap A_q\ne\varnothing.              \tag{2}
$$

Fije una recta $L$ y tome la unión $U$ de los conjuntos de nodos de $G_p$ para $p\in L$.
Sean
$$
          r=\left|\bigcup_{p\in L}A_p\right|,\qquad
          b=\sum_{p\in L}(f_p-1).
$$
Por (2), al agregar los conjuntos $A_p$ en cualquier orden, cada uno después del primero repite al menos un nodo.
Por tanto $r\le 1+b$.

**Ahora cambie de solución.**
Evalúe (1) sobre el mismo conjunto $U$, en el límite de pesos uno en $L$ y cero fuera.
Cada nodo de cancelación que está en $U$ tiene su arista emparejada dentro de $U$ por la inclusión de soportes.
Sus dos valores actuales se cancelan, aunque ambos hayan cambiado.
Las $b$ aristas de los puntos de $L$ también están dentro de $U$ y pesan uno cada una.
De ahí
$$
             \max_{F\in U}M_F\le W(U)
                  \le \sum_{F\in U,\ F\text{ prescrito}} M_F-b .
$$
Se entiende en la suma que se consideran los nodos prescritos de $U$.
En toda la lista prescrita solo hay una masa que pueda exceder uno, la de $L$, porque dos rectas distintas comparten a lo sumo un punto.
Reste el mayor término prescrito de la suma.
Quedan $r-1$ términos a lo sumo uno y deben sumar al menos $b$.
Por tanto
$$
                              r=1+b.                                 \tag{3}
$$

En cualquier orden de los $A_p$ de $L$, cada conjunto después del primero repite exactamente un nodo.
Empezando por cualquier pareja se ve que su intersección es unitaria.
Todos los demás conjuntos del grupo intersectan a ambos, por lo que comparten ese mismo nodo.
Denótelo por $F_L$.
Como toda pareja de puntos está en una recta, esto determina su único nodo prescrito común.

## 4. Las rectas no se fusionan

Para un nodo prescrito $F$ sea $S_F$ su soporte.
Las rectas con $F_L=F$ están contenidas en $S_F$ y cubren exactamente una vez cada pareja de $S_F$.
En efecto si $p,q$ pertenecen al soporte, $F$ es el único nodo prescrito común a $A_p,A_q$.

Como $S_F$ no es vacío, al fijar uno de sus puntos y contar las rectas del grupo por él obtenemos
$$
                    |S_F|-1\le\sum_{L:\,F_L=F}(|L|-1).
$$
Si hay dos o más rectas en el grupo, elija un punto de una de ellas que no pertenezca a otra.
La desigualdad es entonces estricta.
Al sumar en todos los nodos prescritos hay igualdad, pues
$$
              \sum_F (|S_F|-1)=\sum_p f_p-|\mathcal L|
                                 =\sum_L (|L|-1).
$$
Como observó la revisión, la misma cuenta también excluiría los soportes vacíos sin la prueba de grado del §2, ya que en ellos la desigualdad sería estricta con $-1<0$.
Por tanto cada nodo prescrito recibe a lo sumo una recta.
Como son tantos como las rectas, se obtiene una biyección.
Además $S_{F_L}=L$, ya que contiene a $L$ y se dio igualdad en la cuenta.

Quedan recuperados los soportes de las rectas sin haberlos fijado.
Ahora se aplica la contracción de Obstrucción de árboles, §3.
Para explicitar sus hipótesis, cada soporte de cancelación está incluido en algún soporte prescrito por los pasos crecientes.
Para cada pareja $p,q$ el subgrafo $G_p\cap G_q$ es un bosque con un único nodo prescrito, sin aristas prescritas y con contribuciones iguales por cancelación.
Por tanto es conexo.
Para cada $L$ contraiga la unión de esas intersecciones de sus parejas.
Todas pasan por $F_L$, y las uniones de rectas distintas no se tocan porque un soporte que contiene una pareja determina su recta.
Para cada árbol la parte contraída en una unión no vacía de ese árbol es conexa, ya que se reúnen allí sus intersecciones con los otros árboles de esa recta.
Todo nodo restante que no representa una recta pertenece a un solo árbol y se puede contraer en él hacia una recta.
Se conservan las salidas y el dibujo sin cruces.
Resulta el grafo requerido en 3. $\square$

## 5. Una lista finita de pesos

Ponga $m=|E|$, $h=1-|\mathcal L|+\sum_p(f_p-1)$.
Con el refuerzo de la revisión se obtiene otra condición equivalente a las del §1.
Basta que una sola plantilla con las rectas sin asignar admita los siguientes $m+|\mathcal L|$ vectores.

- Para cada punto $p$ use peso $(m-1)(2h+1)+1$ en $p$ y uno fuera.
- Para cada recta $L$ de $k$ puntos use peso $k(m-k)+1$ en $L$ y uno fuera.

En Fano son catorce ensayos.
Los pesos especiales son 103 para cada punto por separado y 13 para los tres puntos de cada recta.
No hay una plantilla común con las libertades del §1 para esos catorce vectores.

**Número de nodos de cualquier plantilla estricta realizable.**
Sean $v$ la cantidad de nodos y $e$ la de aristas internas.
Por las cuentas prescritas y las parejas de cancelación, $e=v+h-1$.
Afirmamos que $v\le2h+1$.
La cota se refiere a la propia plantilla, sin cambiar de disco.

El argumento de la hoja del §2 excluye también toda arista cuya eliminación desconecte el grafo interior.
En efecto, en cada una de las dos componentes se aplica (1) al extremo de la arista que pertenece a ella.
Las dos necesitarían salidas de los tres colores.
En particular al quitar un nodo de grado interno dos el resto es conexo, pues si quedaran dos componentes estarían unidas al nodo por una sola arista cada una.

En un nodo de grado interno dos, cada color sin salida en el nodo se recibe en cantidad positiva por ambas incidencias internas, porque ninguna puede enviar toda la masa.
Recordemos que en cada incidencia interna falta al menos un color y que cualquier elección de tres incidencias distintas con tres colores diferentes de cantidades positivas respeta el sentido circular.
Ambas propiedades proceden de la igualdad de área de [Flujos de caras](FLUJOS_DE_CARAS.md), §3, con pesos internos estrictos.

No pueden faltar las salidas de los tres colores por la primera propiedad.
Si faltaran las de dos, se podrían permutar esos dos colores en las incidencias internas y usar una salida del tercero, en contra de la segunda propiedad.
Quedan al menos dos colores con salidas.

Las salidas de ese nodo forman un solo bloque en el orden circular del contorno.
En efecto, los segmentos topológicos desde el nodo hasta sus salidas separan el disco en sectores.
Todo el resto del grafo interior está en un mismo sector por la conexidad ya probada y sus salidas no pueden cruzar los segmentos.
Cada bloque de un nodo de grado dos ocupa entonces un cambio de color en el contorno.
Hay a lo sumo tres de esos nodos.
Así $3v-3\le2e$ y resulta la cota.

**Aplicación.**
La [revisión](REVISION_RECTAS_SIN_ASIGNAR.md) recupera los árboles mediante pesos finitos.
Para el ensayo del punto, si el peso especial es $T>m-1$, prueba que todos los nodos con masa inferior a $T$ tienen masa a lo sumo $m-1$.
Si $T>(m-1)v$, esas masas no alcanzan a cubrir la suma de las salidas de un solo color.
Así los nodos grandes tienen salidas de los tres colores.
Para el ensayo de una recta, la revisión usa peso mayor que $k(m-k)$.
Esto y la cota de nodos prueban la suficiencia de los vectores indicados.
La necesidad para una plantilla universal es inmediata.
El [segundo control](control_ensayos_rectas.py) y su [registro](ensayos_rectas.log) comprueban los argumentos locales y las cuentas de los ensayos.

## 6. Alcance y controles

El argumento recupera la incidencia en los límites elegidos.
La revisión prueba además que en todo vector admitido la masa prescrita de $F_L$ es la de $L$, aunque se puedan permutar masas iguales.
No permite intercambiar las aristas de puntos distintos ni los emparejamientos de cancelación entre los ensayos.

El [programa](control_rectas_sin_asignar.py) y su [registro](rectas_sin_asignar.log) comprueban la parte combinatoria del argumento.
La [revisión independiente](REVISION_RECTAS_SIN_ASIGNAR.md) incluye un control separado.
