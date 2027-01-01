# Propagar una proyección al añadir un rayo

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Una extensión con masas iguales de contracción

En dos variables escriba $P(q,D)$ para la escalera de $q$ partes iguales a $D$.
Es la unión de los rectángulos de lados $jD,(q-j)D$ para $1\le j<q$.
Un par de lados $u,v$ representa $[0,u)\times[0,v)$ en exponentes.

Sea $q\ge2$.
Partimos de un núcleo de masa $qD$ con un certificado puro
cuya proyección en $xy$ está contenida en $P(q,D)$.
El certificado realiza el vector $h$ de independencia del dual de la expansión.
Se permite un núcleo de rango dos, con certificado vacío como caso inicial.
Añadimos $q$ puntos de peso $C$ cada uno en una recta que no toca el núcleo.
Todos los pesos, $C$ y $D$ son enteros positivos.

Supongamos que cada punto nuevo agrupa al núcleo en $q$ rayos de masa $D$.
No pedimos que las particiones de los distintos puntos coincidan.
Se supone dada una geometría de rango tres con estas incidencias.

**Teorema candidato PRYX1.** Si $D\ge(q-2)C$, la unión admite un certificado puro
con proyección en $xy$ contenida en $P(q,D+C)$.

## 2. La lista de esquinas

Inserte los puntos nuevos en cualquier orden, siempre por el eje $z$.
La fila $t$ tiene $t$ puntos nuevos anteriores, con $0\le t<q$.
Su espesor es $C$ y su masa previa es $M=qD+tC$.
Al insertar la fila se traslada el ideal anterior en $C$ unidades hacia arriba
y se agrega la sección de la fila en los niveles $0,\ldots,C-1$.

Para cada $j=1,\ldots,q-1$, ponga $d=q-j$.
Lea los siguientes pares de lados en orden creciente de $j$.

* Si $t<d$, use solo $(jD,dD+tC)$.
* Si $t\ge d$, use en este orden
$$
              (jD,dD+dC),\qquad
              \bigl(jD+(t-d+1)C,\ dD+(d-1)C\bigr).                 \tag{1}
$$

En la fila cero se obtiene $P(q,D)$.
Entre dos filas consecutivas con el mismo índice $j$, la primera esquina aumenta
su segundo lado en $C$ hasta llegar a $d(D+C)$ y después se conserva.
La segunda, una vez presente, aumenta su primer lado en $C$ cada vez.
Las secciones crecen por inclusión.
La construcción da un ideal de orden.

Todos los rectángulos del índice $j$ caben en el de lados $j(D+C),d(D+C)$.
Para la segunda esquina se usa $t-d+1\le q-d=j$.
Luego la proyección final está contenida en $P(q,D+C)$.

## 3. Pureza y serie

En la fila $t$ defina la edad de una esquina $(x,y)$ por $M-x-y$.
Para esquinas consecutivas $(x,y),(x',y')$ use el hueco $M-x-y'$.
Incluya al calcular huecos los extremos auxiliares $(0,M),(M,0)$.

Dentro de (1) el primer lado aumenta estrictamente y el segundo baja en $C$.
Entre índices sucesivos el segundo lado baja en $D$.
El primer lado crece en $D$ si el índice anterior no era doble.
Si era doble, el aumento es $D-(t-d+1)C$ usando el $d$ de ese índice anterior.
Como $d\ge2$, el aumento es no negativo.

La única posible igualdad se da con $D=(q-2)C$, $t=q-1$ y $d=2$.
En ese caso la primera esquina del índice $q-1$ queda dominada por la segunda del índice anterior.
Suprímala.
La edad de la esquina suprimida es $D$, igual al hueco que la precedía.
El hueco que la sigue no cambia al suprimirla, porque los primeros lados coincidían.
Las inclusiones ya probadas son inclusiones de las secciones, que tampoco cambian.

Las únicas edades positivas son las de primeras esquinas de (1) cuando $t>d$.
La esquina ya estaba en la fila anterior, con idénticos lados.
Antes de la posible supresión, las edades positivas de la fila $t\ge1$ son
$$
                              C,2C,\ldots,(t-1)C .
$$
Los huecos entre índices, incluidos los extremos, aportan $q$ copias de $D$.
El hueco dentro de (1) es $(t-d+1)C$.
Esos huecos interiores recorren $C,2C,\ldots,tC$.
Así los huecos son exactamente las masas de los grupos reales de la contracción
más una copia de cada edad positiva.
Los grupos reales son los $q$ del núcleo y, si $t>0$, el grupo de masa $tC$.
El balance sigue vigente después de la posible supresión.

Por [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3, este balance da la serie de cada sección.
En efecto, el numerador con denominador $(1-z)^2$ en una variable formal $z$
resta un término de grado $M-u$ por cada hueco $u$
y suma uno de grado $M-\delta$ por cada edad $\delta$, partiendo de uno.
Cada edad positiva cancela con su copia.
Queda el numerador ordinario de los grupos reales.
Por borrado y contracción en cada inserción se obtiene la serie pedida.
Si el núcleo era de rango dos, sus soportes no generan rango tres y la serie inicial es cero.

Una esquina de edad positiva no produce un maximal porque continúa en la losa inmediatamente superior.
Las de edad cero alcanzan en el nivel mayor de su fila el grado del peso total menos tres.
Los maximales del núcleo conservan el grado requerido tras la traslación.
Esto prueba PRYX1. $\square$

## 4. Aplicación al plano proyectivo

Fije un punto $o$ de un plano proyectivo finito de orden $q$.
Conserve $b$ rectas por $o$, excluya $o$ y use un peso común $a_i$
en los $q$ puntos de cada una de las rectas elegidas.
Llamamos rayos a esos conjuntos.
Suponga $2\le b\le q+1$.

**Corolario candidato PRYX2.** Si los rayos admiten un orden con
$$
                  (q-2)a_i\le \sum_{h<i}a_h\qquad(3\le i\le b),       \tag{2}
$$
vale Stanley y se conserva la proyección en $P(q,\sum_i a_i)$.

Para dos rayos use [Giro de dos rectas](GIRO_DOS_RECTAS.md), §2,
con $m=n=q$ y las $q$ partes iguales a $a_1+a_2$.
El caso de masas desiguales de esa nota cubre también $a_1>q a_2$ o $a_2>q a_1$.
Desde cada punto del rayo siguiente parten $q$ rectas distintas de la de $o$.
Cada una encuentra un punto de cada rayo anterior
y juntas particionan esos rayos.
Sus masas son $\sum_{h<i}a_h$, de modo que se aplica PRYX1 y se itera.
Esto prueba PRYX2. $\square$

En orden no creciente basta que $a_1+a_2\ge(q-2)a_3$ cuando $b\ge3$.
La condición es automática para $q\le4$.
Para $q\ge4$, si existe ya un certificado con la proyección indicada
para los $q-2$ rayos de mayor peso, se pueden añadir los restantes en orden no creciente.

## 5. Controles

El [programa](propagar_en_rayos.py) usa Python 3.12 con aserciones activas.
La función `agregar` recibe sitios con coordenadas positivas y aplica PRYX1.
La función `construir` empieza con el giro de dos rectas y aplica PRYX2.

El [registro](propagar_en_rayos.log) incluye 80 cadenas con $2\le q\le11$.
En cada una se controlaron todas las etapas desde dos hasta $q+1$ rayos.
En las 3520 filas añadidas se comprobaron las inclusiones y el balance de huecos.
Hubo 10 516 esquinas heredadas tras 44 supresiones por igualdad.
En los 520 sistemas resultantes se comprobaron 175 032 sitios y las proyecciones.
Se verificó toda la serie por barrido de cajas frente al numerador
$$
      1-\sum_i t^{N-qa_i}-q^2t^{N-S}
           +q^2\sum_i t^{N-a_i}-(b-1)(q^2-1)t^N ,
      \qquad S=\sum_i a_i,\quad N=qS .
$$
En efecto, hay $q^2$ transversales de masa $S$ y cada punto pertenece a $q+1$ rectas.
Además se cotejó la proyección inicial en 1134 pares para $2\le q\le28$.
Se ensayaron las identidades numéricas sin requerir existencia de plano en cada orden.
Los controles son auxiliares.

~~~sh
python3 -B propagar_en_rayos.py | diff - propagar_en_rayos.log
~~~
