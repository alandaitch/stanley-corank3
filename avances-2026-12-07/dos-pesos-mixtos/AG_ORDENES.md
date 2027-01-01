# Una proyección por espesores para todo orden de pesos del plano afín de nueve puntos

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Teorema asistido por certificado

Sea $N$ el plano afín sobre $\mathbb F_3^2$ con pesos enteros positivos arbitrarios. Fijamos cualquier punto $f$. En la restricción $Q=N-f$ ordenamos los pesos de mayor a menor, desempatando libremente. Los rayos de $f$ son los cuatro pares de puntos de $Q$ de las rectas por $f$. Llamemos $R$ al rayo que contiene el primer punto de la lista y $S$ al rayo del primer punto exterior a $R$.

**Teorema.** Existe una pila real por dominancia de $Q$ cuya proyección en las coordenadas de espesores y prefijos cabe por dominancia en la escalera de los rayos de $f$. Al leer los rayos en la coordenada de prefijos se puede exigir $R$ último, $S$ penúltimo y **cualquiera de los dos órdenes** para los primeros dos rayos. La pila puede depender del orden elegido. Alternativamente, si se admite libertad en el orden de los rayos, hay una pila con esa proyección que empieza por el primer punto de la lista de pesos en su orden de inserción.

El pegado de $f$ usa su peso solo como espesor. Se obtiene el vector $h$ del dual de la expansión como O-sucesión pura para todo peso de $f$. Los mismos testigos sirven en todo el cono cerrado de orden de pesos, restringido a pesos positivos. Para la existencia de una pila real del plano en otro orden véase [STS9](STS9_PRIMER_PUNTO.md). El interés aquí es reservar un punto cualquiera para la última losa y no decidir su peso de antemano.

En las 840 clases de orden de §3, para 805 existe también alguna pila real por dominancia que termina en $f$ sin cambiar el eje de los espesores. Para las otras 35 no existe tal pila de dominancia. Esto no decide si para cada peso numérico se puede encontrar una pila propia. [Tres bandas](TRES_BANDAS.md) da una familia de pesos con imposibilidad numérica. [AG por dos ejes](AG_DOS_EJES.md) da dos pilas particulares de la restricción sin ninguna proyección axial admisible para esos pesos. Aquí se eligen otras pilas.

## 2. Prueba mediante conjuntos de letras

Sea $a(A)$ la masa de un conjunto de letras $A$ y $D=a(Q)$. Para conjuntos de $Q$ escribimos $A\preceq B$ si $|A\cap P|\le|B\cap P|$ para todo prefijo $P$ de la lista de pesos decrecientes. Es equivalente a emparejar las letras de $A$ inyectivamente con letras de $B$ situadas antes o en la misma posición. Basta emparejar de mayor a menor. También equivale a $a(A)\le a(B)$ para todos los pesos del orden, por descomposición en diferencias consecutivas. La relación se invierte al complementar ambos conjuntos en $Q$.

En la palabra del centro $p$ agrupamos en parejas las letras anteriores que con él formen terna. Las demás son individuales. Un corte propio es el conjunto de letras de un prefijo de bloques no vacío y no total. Pedimos para cada corte propio $A$ un corte propio $B$ de la palabra siguiente con
$$
 A\preceq B\preceq A\cup\{p\}. \tag{1}
$$
Los extremos se sirven entre sí. Un corte propio no puede usar un extremo siguiente con pesos positivos. Esta es la condición de pila real por dominancia. Al garantizar una diferencia de masas entre cero y el peso de $p$, produce las inclusiones de escaleras de la [pila real](../../RESULTADO.md). El ideal de $Q$ se denota $G$, con coordenadas $x,y,z$ de espesores, prefijos y sufijos, respectivamente.

Sea $T$ el conjunto de centros anteriores a $p$. El corte $A$ en esa fila da en $G$ la caja
$$
 [0,a(Q\setminus T))\times[0,a(A))\times[0,a(T\setminus A)).
$$
En efecto, la sección más alta de la losa está a espesor acumulado $a(Q\setminus T)-1$ y todas las secciones inferiores la contienen. Estas cajas cubren $G$. Las filas con a lo sumo un bloque no tienen cajas.

Ordenamos los cuatro rayos y llamamos $S_1,S_2,S_3$ a las uniones de los primeros uno, dos y tres. En el plano $x,y$ la escalera tiene los rectángulos de lados $D-a(S_j),a(S_j)$. Para que cada caja proyectada tenga un mismo rectángulo testigo sobre todo el orden basta y es necesario pedir
$$
 A\preceq S_j\preceq T\quad\text{para algún }j. \tag{2}
$$
En cada fila basta comprobar el mayor corte propio, pues todos los demás son subconjuntos. Esta prueba solo expresa la condición de testigo fijo por dominancia. Por simetría, para usar $x,z$ basta invertir todas las palabras, conservando (1) por complementos. Así la existencia con cualquiera de esas dos proyecciones es equivalente.

Si se usa $y,z$, la condición correspondiente es
$$
 A\preceq S_j\preceq A\cup(Q\setminus T).
$$
Basta comprobarla en la última fila de $Q$ por anidamiento y transitividad. En ella $Q\setminus T=\{p\}$, de modo que es precisamente (1) para la última transición a la fila de $f$. Por tanto la clasificación por $y,z$ es la de las pilas con $f$ al final sin cambio de ejes.

Con (2) trasladamos $G$ en el peso de $f$ por el eje $z$ y añadimos por debajo la escalera de sus rayos en $x,y$ en todo ese espesor. La inclusión da cierre bajo divisibilidad. Las esquinas de la escalera tienen grado $D-2$ y los maximales trasladados partían del grado $D-3$. Los posibles maximales de la unión tienen por tanto grado $D+a_f-3$. La serie viene de separar los soportes según usen $f$ o lo eviten, como en [Inserción por dos ejes, §1](INSERCION_DOS_EJES.md). Es el caso axial que recibe la cara $x,y$.

## 3. Normalización y certificado

Numeramos los puntos por $3i+j$ para $(i,j)\in\mathbb F_3^2$. Las ternas son los tríos distintos de suma vectorial cero.
$$
 012,036,048,057,138,147,156,237,246,258,345,678.
$$
Por traslación suponemos $f=4$. Llevamos por una transformación afín que fija el 4 el primer punto de la lista decreciente al 0, y el primero fuera de ese rayo al 1. Es posible y único, pues los dos vectores desde el 4 forman una base y las imágenes prescritas también. Los rayos son $08,17,26,35$. Las listas normalizadas empiezan por $01$ o por $081$. Son $6!+5!=840$. La normalización vale también al elegir cualquier desempate.

El [certificado principal](ag_ordenes.txt) da un testigo de (1) y (2) por clase, con rayos $35,26,17,08$. El [certificado adicional](ag_ordenes_extra.txt) da por clase un testigo para el orden $26,35,17,08$ y uno con primer centro 0 y rayos libres. Se registran en cada línea los campos siguientes.

1. Lista de pesos decrecientes, tipo y orden de inserción de $Q$.
2. Las ocho palabras de la pila en ese orden. Un punto separa los bloques. Un guion representa el vacío.
3. Los cuatro campos de rayos, separados internamente por dos puntos. Se dan las letras del rayo y los conjuntos para las partes $x,z$ de [Inserción por dos ejes](INSERCION_DOS_EJES.md). Son siempre $Q\setminus S_j$ y vacío, tomando $S_4=Q$.

Los tipos del archivo principal son «ambas» cuando la clase admite **alguna** pila por $y,z$, que podría ser diferente de la registrada, y «xy» cuando no la admite. En el archivo adicional «intercambio» es la segunda elección de los dos primeros rayos y «mayor» exige el 0 como primer centro.

El [verificador](verificar_ag_ordenes.py) reconstruye las ternas por sus coordenadas. Comprueba exactamente el conjunto de clases, las tres líneas de cada clase, las particiones de cada fila por las ternas reales, las ventanas (1), los rayos y la inclusión (2) para **cada** corte. El [registro](verificar_ag_ordenes.log) da 2520 testigos válidos. La parte positiva del teorema solo necesita esos testigos y su comprobación. No requiere dar por exhaustivo el [generador](generar_ag_ordenes.cpp).

Para la clasificación adicional se decide (1) al agregar $f$ como última fila. Para cada orden de los cuatro rayos se examina si hay una fila anterior admisible con las letras pendientes. Elegimos cada centro pendiente por turno como último entre ellos y probamos todas las permutaciones de los bloques que le corresponden en los demás. Si satisface (1) frente a la fila siguiente, repetimos con ese centro eliminado y su fila como nuevo destino. Con dos pendientes o menos las palabras no tienen cortes propios y se puede completar. El estado consiste en el conjunto pendiente y la lista de cortes del destino. Por inducción se deciden todas las continuaciones. Se puede fijar la pareja del 0 entre las dos primeras de la fila final, pues invertir simultáneamente las palabras conserva (1). Esta decisión se hace en el verificador y debe coincidir con el tipo del certificado. Resultan 805 clases posibles y 35 imposibles. $\square$

Para repetir la comprobación basta ejecutar el verificador con Python 3 y los dos certificados en su misma carpeta. El generador se compila como C++17 y recibe dos nombres de archivos de salida, primero el principal y después el adicional. No se usan resolvedores numéricos.
