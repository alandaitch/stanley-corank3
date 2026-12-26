# Revisión de Plantillas con las rectas sin asignar

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura de la prueba por límites

En la [nota](RECTAS_SIN_ASIGNAR.md) los ensayos conservan las aristas prescritas de cada punto y la biyección de cancelación.
Estas dos hipótesis permiten comparar ensayos distintos.
Se puede fijar una subsucesión con una misma permutación de las masas prescritas dentro de cada ensayo límite por finitud.
La desigualdad (1) de la nota es la del §3 de [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md), que solo necesita los momentos y el disco estricto en cada vector antes de pasar al límite.

Para el punto $p$, las cancelaciones aportan igual número de nodos y aristas de valor uno.
La cuenta del árbol y la exclusión de valores intermedios usan solo que hubo $f_p$ nodos prescritos grandes y que se conocen las aristas de $p$.
El paso de un nodo de cancelación a cada extremo de su pareja conserva todo punto del soporte, y es acíclico por la solución estricta de referencia.
La intersección de dos árboles se obtiene separando sus tres salidas en el disco.
Si un nodo común fuera de cancelación, esos pasos dan uno prescrito común.

En los ensayos de recta se conserva el conjunto de nodos $U$ formado a partir de los árboles anteriores.
Toda cancelación iniciada en $U$ tiene ambos extremos en $U$.
Otra cancelación que aporte solo la arista a $U$ puede reducir $W(U)$, en el sentido adecuado.
La prueba fuerza $r=b+1$ y, por poder comenzar en cualquier pareja, el mismo nodo común para toda la recta.
Si un soporte prescrito es vacío, se tiene estrictamente $-1<0$ en la comparación del §4.
Si contiene dos rectas del grupo, basta partir de un punto de una de ellas que no pertenezca a la otra para ver la desigualdad estricta.
Ambas posibilidades desaparecen por la suma de incidencias.

Una vez recuperada la biyección, hay incluso una simplificación de las contracciones.
Ningún nodo de cancelación tiene en su soporte una pareja $p,q$.
En caso contrario elija uno de masa de referencia máxima entre los de cancelación con esa pareja.
Los dos extremos de la arista emparejada son distintos y tendrían que ser prescritos con esa misma pareja, imposible.
Las intersecciones de dos árboles se reducen así a su nodo prescrito.
Los demás nodos de la unión solo requieren contracciones dentro de un árbol, sin identificar dos nodos prescritos.
La prueba del §4 mediante bosques también es válida.

## 2. Ensayos finitos de punto

Ponga $m=|E|$, $v$ igual al número de nodos y $h$ como en la nota.
En el ensayo de $p$ use un peso $T>m-1$ y peso uno en los demás puntos.
Llame grandes a los nodos y aristas de masa o peso al menos $T$.
Los grandes prescritos son los $f_p$ nodos de las rectas por $p$ y las $f_p-1$ aristas de $p$, con la asignación particular de este ensayo.
Las cancelaciones grandes contribuyen por igual de ambos lados, luego en el subgrafo grande la suma de masas menos la de pesos es
$$
                 f_p T+(m-1)-(f_p-1)T=T+m-1 .
$$
Aquí cada otro punto contribuye exactamente una vez a las rectas por $p$.
Por (1), en cada componente del subgrafo grande la misma diferencia es al menos $T$.
En efecto al omitir las aristas pequeñas entre nodos grandes solo se aumenta la diferencia.
Como $T+m-1<2T$, el subgrafo es conexo.
Tiene una arista menos que nodos y por tanto es un árbol.

Todo nodo pequeño tiene masa a lo sumo $m-1$.
De lo contrario, uno de masa máxima entre los pequeños sería de cancelación.
Su arista emparejada uniría dos nodos grandes por la desigualdad estricta en sus incidencias.
Al descontarla del total anterior, (1) sobre los grandes daría un valor menor que $T$, imposible.
Con $T>(m-1)v$, la masa total de los pequeños es menor que la de las salidas de cada color.
Así el árbol grande toca los tres arcos.
Esto basta para el peso de punto del §5, dado $v\le2h+1$.

También basta $T=2h(m-1)+1$.
En efecto, si $C$ es el número de nodos pequeños, $e_C$ el de aristas entre ellos y $q$ el de aristas cruzadas, el grado mínimo interno dos da $2e_C+q\ge2C$.
Restando del total $v+h-1$ las $v-C-1$ aristas del árbol se obtiene
$$
               h\ge e_C+q-C\ge q/2 .
$$
Las aristas cruzadas aportan en total a lo sumo $2h(m-1)$ por color, menos que la demanda $W$ de los grandes, que es al menos $T$.
Se necesita entonces una salida de cada color en los grandes.
El grado mínimo también implica $h\ge1$.

Los soportes se forman con estos árboles finitos de la misma manera que con los límites.
Los pasos de cancelación conservan la condición de grande en cada ensayo, de modo que se aplica el mismo argumento de intersección.

## 3. Ensayos finitos de recta

Para $L$ de tamaño $k$ tome pesos de sus puntos mayores que $k(m-k)$ y peso uno fuera.
En particular sirve el valor común del §5.
Use $U,r,b$ de la nota, ahora a partir de los árboles finitos.
Ponga $B=\sum_{p\in L}(f_p-1)a_p$.
Las aristas prescritas de $L$ dentro de $U$ cuestan $B$.
Por las mismas cancelaciones y (1), las $r$ masas prescritas de $U$ después de quitar la mayor deben aportar al menos $B$.

La mayor masa prescrita global es la de $L$.
Le siguen las $b$ rectas distintas de $L$ que la tocan.
Cada una pesa más que cualquier recta disjunta de $L$.
Estas $b$ masas suman exactamente
$$
                            B+k(m-k),
$$
porque cada punto exterior está en una recta por cada uno de los $k$ puntos de $L$, y esas rectas son distintas para ese punto.
Al quitar cualquiera de las $b$ masas la suma restante es menor que $B$.
Si $r\le b$, los $r-1$ términos menores de la selección en $U$ suman a lo sumo las $b-1$ masas globales mayores después de excluir la de $L$, imposible.
Se obtiene $r=b+1$ y se recupera la incidencia como en el ensayo límite.

## 4. La masa prescrita queda forzada en todos los pesos admitidos

Fijados los árboles en la plantilla original, sea $a$ cualquier vector admitido en ella, y $n=\sum_p a_p$.
Construya en esa misma plantilla una solución débil para $a$.
Para cada $p$ dé una unidad a cada nodo y arista de su árbol, y elija una salida del árbol en cada arco para recibir una unidad del color correspondiente.
Los demás valores de esta capa son cero.
En cada color enraíce el árbol en el nodo de su salida y entregue la unidad de cada arista al hijo.
Todo nodo del árbol recibe exactamente una.
Los pesos de las aristas respetan las cotas débiles y cada cancelación conserva la igualdad de su masa y su peso.
Esto último vale tanto para los límites binarios como para los umbrales finitos, pues en cada ensayo las dos entradas emparejadas son iguales.

Sume las capas multiplicadas por $a_p$.
En los nodos prescritos $F_L$ queda la lista $u=(w_L)$, ya que sus soportes recuperados son las rectas.
Las aristas prescritas tienen sus pesos pedidos.
Promedie con una solución cualquiera del mismo vector, cuya lista prescrita sea $z$, permutación de $u$.
Puede haber cancelaciones diferentes, pero sus dos contribuciones al segundo momento del promedio siguen siendo iguales.
La planitud y los tres arcos son fijos y las condiciones de reparto son lineales.
El lema de área de [Flujos débiles](FLUJOS_DEBILES.md), §2, se aplica al promedio, o a su doble para conservar enteros.
Resulta
$$
           \left\|\frac{u+z}{2}\right\|^2
               \ge n^2+\sum_p(f_p-1)a_p^2=\|u\|^2 .
$$
El miembro izquierdo es $\|u\|^2-\|u-z\|^2/4$.
Se obtiene $z=u$.
Por tanto la libertad de asignar las rectas en esta plantilla se reduce a permutar valores iguales.
Para una masa concreta no se deduce una prohibición de cambiar de plantilla.

## 5. Segunda lectura y controles

En el §5 de la nota, el argumento de la hoja se aplica a todo puente, porque ambos lados conexos requerirían salidas en los tres arcos y se cortarían.
Así al quitar un nodo de grado interno dos el resto es conexo.
En ese nodo los dos colores sin salida, si existen, deberían alcanzar cada uno ambas incidencias internas.
Un tercer color por una salida permitiría elegir dos órdenes opuestos, prohibido por [Flujos de caras](FLUJOS_DE_CARAS.md), §3.
Si tampoco tuviera salida el tercer color, las incidencias internas tendrían tres entradas positivas, igualmente imposible.
Las salidas del nodo ocupan un solo bloque por la conexidad del resto y consumen al menos un cambio de color.
Se sigue el límite de tres nodos de grado interno dos y $v\le2h+1$.
En particular para Fano los números $h=8$, $T=103$ y $k(m-k)+1=13$ de la nota son correctos.

El [programa propio](revision_rectas_sin_asignar/prueba.py) y su [registro](revision_rectas_sin_asignar/prueba.log) comprueban los siguientes pasos.

- Para tres a seis puntos se generan todas las geometrías rotuladas de rango tres como particiones de las parejas en bloques completos.
  Entre 2159 familias de soportes con igualdad de frecuencias y una sola aparición por pareja, admitiendo unitarios y vacíos, pasan la prueba de las uniones exactamente las 389 originales.
  Hasta cuatro puntos se prueban además 300 familias que solo exigen intersección de cada pareja, con posibles repeticiones, sin ordenar los nodos.
- Se revisan 3561 cotas de rectas con pesos especiales no necesariamente iguales y 3561 promedios ponderados con permutaciones cíclicas y cancelaciones variables.
- Para la cuenta local de los grandes se prueban 84 749 elecciones de masas y aristas, incluidas hasta dos cancelaciones grandes.
  Se impone solo la desigualdad por componente.
  Los 187 casos que la pasan son árboles, 12 de ellos con cancelaciones.
  Este control local emplea $T=m$ y prescinde de la colocación de las salidas.
- Se recorren 1032 órdenes locales en grado dos con una salida representativa por color presente.
  En los 108 sin inversiones hay al menos dos colores de salida.
  También se prueba la cuenta $q\le2h$ en 45 900 tuplas numéricas.

Revisé ambos programas del autor, incluida la ampliación a los promedios.
El primero examina intersecciones y agrupaciones.
El segundo comprueba órdenes locales, recuentos de masas en los ensayos y 66 258 promedios en tres y cuatro puntos.
Se reprodujeron sus dos registros y el propio sin diferencias.
No quedan objeciones.
