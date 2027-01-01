# Un arco de livianos impide toda pila con herencia

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

**Teorema candidato a mano.**
Hay infinitas geometrías simples de rango tres con el siguiente comportamiento.
Cada punto tiene un peso de referencia $c_i$ igual a uno o siete.
Escriba $m$ para el número de puntos y $K$ para el tamaño máximo de una recta.
Ponga
$$
 h=1-m+\sum_L(|L|-1),\qquad A=m!(h+1)^m.
$$
Considere todos los pesos reales positivos $a_i$ con estas dos propiedades.

- Tras dividirlos por una misma constante positiva, $|a_i-c_i|<1/(10m)$ para cada $i$.
- Para $0\ne b\in\mathbb Z^m$ con $\|b\|_\infty\le A$, se tiene $b\cdot a\ne0$.

Entonces se cumplen las conclusiones siguientes.

1. No hay filas de [Puente con herencia](PUENTE_CON_HERENCIA.md), §2.
   Se permite cualquier orden de inserción y cualquier cantidad de esquinas heredadas.
   Se permite también la versión débil.
2. En cualquier solución por sitios reales hay al menos $m-K+1$ alturas **en cada eje**.
   Se usa la identidad (2) de [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md).
3. Hay pesos enteros en ese entorno, tras escalar, que satisfacen además otra condición.
   Su masa total admite una sola representación como suma de pesos con repeticiones.
   Para ellos ningún certificado admite todos sus espesores representables en un mismo eje.

El punto 1 es independiente de los teoremas anteriores.
El punto 2 usa el teorema de [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md).
El punto 3 usa la necesidad de [Secciones impuras](SECCIONES_IMPURAS.md), §§4–6.

La obstrucción alcanza a toda pila de ese modelo.
No impide otras soluciones por sitios ni refuta la conjetura de Stanley.
Tampoco establece la obstrucción para los pesos de referencia sin perturbación.
En [Dos rectas pesadas](DOS_RECTAS_PESADAS.md) se estudiaron limitaciones de filas puras.
Aquí habrá que controlar edades incluso en las tres últimas filas que se comparen.

La idea es que muchos puntos livianos conecten casi todos los rayos de dos centros.
Se preservará esa conexión al quitar todos los puntos de las edades relevantes.
Entonces la herencia apenas puede separar los rayos restantes.
Si se insertan dos livianos al final, sus rayos tendrían perfiles casi idénticos.
Una elección de los pesados impide esa coincidencia.
Si tras un liviano se inserta un pesado, aparece otra obstrucción módulo siete.

## 2. El arco

Fije
$$
 j\ge42,\qquad q=2^{6j+4},\qquad s=\sqrt q,\qquad k=32,\qquad t=q/k.
$$
Aquí $j$ es entero, $s\ge2^{128}$ y $t\equiv4\pmod7$.
Trabajaremos con el plano afín sobre el cuerpo $F$ de $q$ elementos.
Las rectas del matroide serán las trazas con al menos dos puntos.

Tome un subgrupo aditivo $D\subset F$ de tamaño $t$.
Elija $\lambda$ fuera de la imagen de $x\mapsto x^2+x$.
Existe porque el núcleo tiene tamaño dos.
Ponga
$$
 Q(x,y)=x^2+xy+\lambda y^2,\qquad S=\{(x,y)\in F^2:Q(x,y)\in D\}.
$$
Los puntos de $S$ serán los livianos.
La única raíz de $Q$ es el origen.
Cada recta por el origen contiene $t$ livianos porque elevar al cuadrado es biyectivo.
Sobre otra recta, $Q$ toma la forma
$$
 c+\alpha u^2+\beta u,\qquad \alpha\beta\ne0.
$$
En efecto $\alpha$ es el valor de $Q$ sobre la dirección.
Y $\beta$ es el determinante de un punto base y la dirección.
La parte aditiva tiene núcleo de tamaño dos.
Su imagen tiene índice dos y no contiene a $c$.
La otra clase corta a $D$ en cero o $t/2$ valores.
Cada valor tiene dos preimágenes.
Así cada recta contiene cero o $t$ livianos.

Se deduce que
$$
 |S|=1+(q+1)(t-1)=(q+1)t-q.
$$
Por un punto exterior hay exactamente $q+1-|S|/t=k$ rectas sin livianos.
En particular $S$ tiene rango tres.

## 3. Conectividad tras los borrados

Tome dos centros distintos $u,v$ del plano, con $u\in S$.
Use dos familias de vértices, las rectas por $u$ y las rectas por $v$.
Omita en ambas la recta común.
Cada liviano fuera de esa recta une los dos vértices que lo contienen.
Llame densa a una recta que contiene $t$ livianos antes de los borrados.

**Lema.**
Tras borrar hasta $3t/2$ aristas, hay una componente que contiene todas las rectas densas,
salvo a lo sumo dos de cada familia.

Elija coordenadas afines con $u=(0,0)$ y $v=(1,0)$.
Las filas son $x=\alpha y$ y las columnas $x=1+\beta y$.
Cuando $\alpha\ne\beta$ se cortan en la altura $y=1/(\alpha+\beta)$.
Para $\alpha=\beta$ son paralelas.

La prueba mostrará que dos filas distintas tienen, antes de borrar, al menos
$$
                      (q-2)/k^2-2q^{3/4}                         \tag{1}
$$
columnas vecinas comunes.
Basta esa estimación.
Las filas que pierden hasta $q/(4k^2)$ aristas todavía se tocan de dos en dos.
En efecto (1) es mayor que $q/(2k^2)$.
Hay a lo sumo $6k$ filas que pierden más aristas.
Cada columna densa que pierde hasta $t/2$ aristas conserva al menos $t/2-1>6k$.
Por tanto pertenece a la misma componente que las primeras filas.
A lo sumo dos columnas pierden más de $t/2$ aristas.
Cada fila que pierde hasta $t/2$ tiene a su vez alguna de aquellas columnas.
Solo dos filas podrían perder más de $t/2$.
Esto dará el lema.

Para probar (1), escriba el polinomio $Q$ en las nuevas coordenadas.
El término constante está en $D$.
Sobre una fila, la pertenencia a $S$ equivale a
$$
                 A_\alpha y^2+B_\alpha y=0\pmod D.
$$
La aplicación aditiva de la izquierda hacia $F/D$ es sobreyectiva.
En efecto su núcleo tiene tamaño $t$, porque $u$ es liviano.

Fije un carácter aditivo no trivial $\psi$ de $F$.
Se obtiene aplicando $(-1)^b$ a una forma lineal no nula sobre $\mathbb F_2$.
Los caracteres $\psi(c\,\cdot)$ son distintos y agotan los $q$ caracteres.
La indicadora de la condición anterior es el promedio de los $k$ caracteres del cociente,
compuestos con la aplicación aditiva.
Esto resulta de la ortogonalidad, por suma sobre las formas lineales del cociente.
Cada sumando tiene la forma $\psi(cy)$.
Solo el carácter trivial da $c=0$, por la sobreyectividad.

Para dos filas $\alpha,\alpha'$ multiplique sus promedios y sume en $\beta\ne\alpha,\alpha'$.
El término con ambos caracteres triviales da $q-2$ antes de dividir por $k^2$.
Con un solo numerador no nulo, la suma tiene valor absoluto a lo sumo dos.
En efecto, tras invertir se omiten dos valores del cuerpo.
Con ambos no nulos, el cambio
$$
 z=(\alpha+\beta)/(\alpha'+\beta)
$$
es biyectivo hacia $F\setminus\{0,1\}$.
Los dos inversos son $(1+1/z)/(\alpha+\alpha')$ y $(1+z)/(\alpha+\alpha')$.
Quite el factor constante y escale $z$ para normalizar su coeficiente.
Falta a lo sumo un término para tener una suma de Kloosterman
$$
                 T(c)=\sum_{x\ne0}\psi(x+c/x).
$$

Incluimos una cota elemental suficiente.
Como los caracteres son reales, la ortogonalidad da
$$
 \sum_{c\in F}T(c)^4
 =q\sum_{b\in F}\left|\sum_{1/x+1/y=b}\psi(x+y)\right|^2.
$$
Aquí $x,y$ son no nulos.
Para $b=0$ el cuadrado vale $(q-1)^2$.
Para $b\ne0$ escriba $1/x=bz$ y $1/y=b(z+1)$.
El carácter interior pasa a ser $\psi(b^{-1}/(z(z+1)))$.
Sume los cuadrados extendiendo $b^{-1}$ a todo el cuerpo.
Por ortogonalidad, resulta a lo sumo $2q(q-2)$.
En efecto $z(z+1)$ tiene fibras de tamaño a lo sumo dos.
Así el cuarto momento es menor que $3q^3$.
Aun con el término omitido basta la cota $2q^{3/4}$.
Promediando se obtiene (1) y queda probado el lema. $\square$

## 4. Elección de los pesados

Para $H\subseteq F^2\setminus S$, cuente en cada recta cuántos elementos de $H$ contiene.
Para cada liviano $u$, sea $N_u(b)$ el número de rectas por $u$ con cuenta $b$.
Se consideran las $q+1$ rectas, incluyendo las de cuenta cero.

**Lema.**
Se puede elegir $H$ de manera que se cumplan ambas propiedades.

- Ninguna recta tiene más de $q^{3/4}$ elementos de $H$.
- Para cualesquiera livianos distintos $u,v$, en alguna cuenta $b$ se cumple
  $|N_u(b)-N_v(b)|>19$.

Elija cada punto exterior a $S$ independientemente, con probabilidad $1/s$.
Para la cuenta $X$ de una recta se tiene $\mathbb E\,2^X\le(1+1/s)^q\le e^s$.
Por Markov la probabilidad de superar $q^{3/4}=s^{3/2}$ es menor que $e^{-s}$.

Fije ahora $u,v$ livianos distintos.
Las contribuciones de su recta común se cancelan en las diferencias.
Use las $q$ filas y las $q$ columnas del §3.
En cada fila hay $q-t$ celdas candidatas a recibir un pesado.
Son los puntos de esa recta fuera de $S$.
Las filas son disjuntas en esas celdas.

Agrupe las filas arbitrariamente en $q/2$ pares ordenados.
En cada par elija una columna candidata en ambas filas.
Hay por lo menos $q-2t>0$ opciones.
Oculte las dos celdas correspondientes de cada par.
Revele todo lo demás, y también la suma de las dos celdas ocultas de cada par.
Todas las cuentas de las columnas han quedado fijadas.
Donde la suma es uno, la ubicación del pesado es todavía equiprobable e independiente.
Pares distintos usan celdas distintas, aunque elijan la misma columna.

La cuenta visible en cada fila tiene distribución
$$
 X_0\sim\operatorname{Bin}(q-t-1,1/s),\qquad \mu=(q-t-1)/s.
$$
Fije los $64$ valores $b_i=\lceil\mu\rceil+3i$, con $0\le i<64$.
Usaremos las cotas
$$
       \Pr(X_0=b_i)\ge1/(16\sqrt s),\qquad
       \max_b\Pr(X_0=b)\le 80/\sqrt s.                             \tag{2}
$$

Para comprobarlas, la varianza es a lo sumo $s$.
Al menos tres cuartos de la masa distan a lo sumo $2\sqrt s$ de $\mu$.
Por tanto el máximo es al menos $1/(8\sqrt s)$.
El cociente de las masas en $x+1$ y $x$ es
$$
                    \frac{q-t-1-x}{(s-1)(x+1)} .
$$
Una moda es $x_*=\lfloor(q-t)/s\rfloor$, entre $\lceil\mu\rceil-1$ y $\lceil\mu\rceil$.
Si $|x-\mu|\le2\sqrt s$ el cociente dista de uno a lo sumo $6/\sqrt s$.
En efecto, al restar uno el numerador pasa a $s(\mu-x)-(s-1)$,
y el denominador supera $s^2/2$.
Los primeros $\lfloor\sqrt s/40\rfloor$ pasos a la derecha de la moda
conservan más de la mitad del máximo por la desigualdad de Bernoulli.
Incluyen todos los $b_i$.
Sumando esos valores junto con la moda se obtiene también la cota superior de (2).

Marque un par con $i$ si cumple estas tres condiciones.

1. La suma oculta es uno.
2. La primera cuenta visible es $b_i$.
3. La segunda cuenta visible evita los $128$ valores $b_l-1,b_l$ de la lista entera.

Las probabilidades de esas condiciones independientes son al menos
$1/s$, $1/(16\sqrt s)$ y $1/2$, respectivamente, por (2).
Para cada $i$, el número $n_i$ de marcas tiene media al menos $\sqrt s/64$.
Las marcas de distintos pares son independientes.
Por tanto
$$
                    \Pr(n_i<\sqrt s/128)\le e^{-\sqrt s/512}.
$$
En efecto, para una suma $Y$ de indicadores independientes de media total $M$,
$\mathbb E\,e^{-Y}\le e^{-(1-e^{-1})M}$.
Aplique Markov con el umbral $e^{-M/2}$.

Ahora suponga que todos los $n_i$ alcanzan $\sqrt s/128$.
Revele también las ubicaciones que quedaban ocultas en pares sin marca.
En los pares marcados con $i$, la segunda fila nunca termina en un valor de la lista.
La primera termina en $b_i$ o $b_i+1$.
Por el espaciado entre valores, las $64$ frecuencias en filas reciben sumandos
$\operatorname{Bin}(n_i,1/2)$ independientes, sobre cantidades fijas.
Las frecuencias en columnas ya están fijadas.
La masa máxima de $\operatorname{Bin}(n,1/2)$ es a lo sumo $\sqrt{2/n}$.
Para $n=2r$ use
$$
 4^{-r}\binom{2r}r=\prod_{\ell=1}^r(1-1/(2\ell))\le1/\sqrt{r+1}
$$
por la suma armónica.
Para $n=2r+1$, agregar un ensayo no aumenta el máximo.
Así, para una frecuencia hay a lo sumo $39$ valores con discrepancia a lo sumo $19$.
La probabilidad condicional de acertar en las $64$ frecuencias es a lo sumo
$$
                \left(\frac{1024}{s^{1/4}}\right)^{64}.
$$

En total la probabilidad de algún fallo es a lo sumo
$$
     2q^2 e^{-s}+q^4\left(64e^{-\sqrt s/512}
                         +(1024/s^{1/4})^{64}\right)<1.
$$
En efecto el último término es $2^{640}/s^8$.
Los otros dos son menores que $1/4$ en $s=2^{128}$ y decrecen desde allí.
Esto prueba el lema. $\square$

En adelante la geometría es $E=S\sqcup H$ con tal elección de $H$.
Los pesados son los elementos de $H$.
Asigne las referencias $1$ en $S$ y $7$ en $H$.
La familia es infinita pues $|S|$ no está acotado.

## 5. Qué información conserva una fila

Normalice los pesos como en el §1.
Una masa es la suma de los pesos de un conjunto.
Su diferencia con la masa de referencia tiene valor absoluto menor que $1/10$.

Suponga que hay filas.
Se empieza con al menos dos puntos colineales y se insertan los restantes de uno en uno.
Se admite incluir filas iniciales de un solo rayo.
En la fila con centro $v$ sean $V$ el conjunto anterior y $M$ su masa.
Los rayos reales son los grupos no vacíos en que las rectas por $v$ parten $V$.
Recuerde las reglas de [Puente con herencia](PUENTE_CON_HERENCIA.md), §2.
Escribimos $y_i$ para el extremo derecho de cada intervalo.

- La lista de intervalos $[x_i,y_i]$ empieza en $[0,0]$ y termina en $[M,M]$.
  Ambas listas de extremos son estrictamente crecientes.
- La edad es $\delta_i=y_i-x_i\ge0$.
  El hueco que acaba en el intervalo $i$ tiene masa $g_i=y_i-x_{i-1}$.
  Los huecos son las masas de los rayos reales más una copia de cada edad positiva.
- Una edad positiva solo puede provenir de una herencia.
  Si el centro anterior fue $w$, el intervalo anterior era $[x_i,y_i-a_w]$.
- Cuando hay fila siguiente, cada intervalo interior necesita allí un intervalo interior en su ventana
  $[x_i,y_i+a_v]$.

Se pierde generalidad aparente al pedir crecimiento estricto.
Justificamos el paso desde la versión débil, como en
[Subconjuntos y tramos](SECCIONES_SUBCONJUNTOS.md), §5.
Si $x_i=x_{i-1}$, se tiene $g_i=\delta_i>0$.
Borre el intervalo $i$ y ese hueco.
Si $y_i=y_{i-1}$, borre el intervalo $i-1$ junto con $g_i=\delta_{i-1}>0$.
Los demás huecos conservan su masa y se mantiene el multiconjunto pedido.
Los auxiliares nunca se borran porque su edad es cero.

En coordenadas $(x_i,M-y_i)$ cada borrado quita un punto dominado por otro.
La herencia conserva estas coordenadas y la ventana exige un punto dominante en la próxima fila.
En la lista final estricta todos los puntos interiores tienen ambas coordenadas positivas.
En particular ninguna ventana suya queda cubierta solo por un auxiliar.
Una herencia superviviente conserva su punto en la fila anterior.
Si allí lo dominara estrictamente otro punto superviviente, este sería interior por positividad.
La ventana de ese otro punto daría dominación estricta también en la fila actual.
Esto contradice el orden estricto.
Los puntos repetidos se reducen a una copia.
Así basta estudiar filas estrictas.

En una fila estricta
$$
                    g_i>\max(\delta_i,\delta_{i-1}).
$$
En particular toda edad es menor que alguna masa real.
En efecto una edad máxima positiva tiene al lado un hueco mayor, que debe ser real.
El número de intervalos interiores puntuales, de edad cero, es el número de rayos menos uno.
Cada edad positiva es la masa de un sufijo de centros anteriores.
Se remonta la herencia hasta el nacimiento en un intervalo puntual.
Etiquete los huecos con los rayos reales y con estos sufijos, según la regla de masas.
Se permiten repeticiones.

Divida una fila en tramos separados por los intervalos heredados y los auxiliares.
Un tramo reúne los huecos entre dos de esos intervalos consecutivos.
Sus cortes interiores son todos puntuales.
Valen dos propiedades de [Subconjuntos y tramos](SECCIONES_SUBCONJUNTOS.md), §§2–3,
aquí con la sola independencia frente a relaciones cortas.

1. Existen conjuntos $X_i\subseteq Y_i\subseteq V$ de masas $x_i,y_i$.
   La diferencia $Y_i\setminus X_i$ es el sufijo de la edad, vacío en los puntuales.
   Si $G_i$ etiqueta el hueco, entonces $Y_i=X_{i-1}\sqcup G_i$.
2. Por tramo hay a lo sumo un hueco etiquetado con una edad.

Para probarlo, proceda por inducción.
Los auxiliares usan el vacío y $V$.
Para un heredado conserve el conjunto izquierdo y añada el centro anterior al derecho.
En un tramo desde el intervalo $l$ hasta el intervalo $r$ vale
$$
                  x_l+\sum_{i=l+1}^r g_i=y_r.
$$
En toda la fila hay a lo sumo $m-1$ cortes puntuales interiores.
Por tanto cada tramo suma a lo sumo $m$ huecos.
La igualdad de masas da la igualdad de vectores indicadores con la misma suma.
En efecto la diferencia tiene coeficientes enteros de valor absoluto a lo sumo $m+1\le A$.
Se obtiene así una partición de $Y_r$ por $X_l$ y los $G_i$ del tramo.
Los prefijos dan los conjuntos de los puntuales interiores.
Si hay centro anterior, $X_l$ lo excluye y $Y_r$ lo incluye.
Por tanto lo contiene una sola etiqueta del tramo.
Toda etiqueta de edad lo contiene.
En la primera fila no hay edades positivas.
Esto prueba ambas propiedades.

## 6. Tres filas consecutivas

Lea las inserciones al revés, como borrados.
Considere dos borrados consecutivos $p,u$ donde $u$ es liviano.
Suponga que antes de $p$ se borró a lo sumo un liviano.
Llame $w$ al siguiente borrado tras $u$.
Existe, porque en la recta inicial hay a lo sumo $t$ livianos.
En el sentido de inserción las tres filas consecutivas son $W,U,P$, de centros $w,u,p$.

**Lema.**
Se pueden emparejar por lo menos $q-18$ rayos reales distintos de $U$
con otros tantos rayos reales distintos de $P$.
En cada par, las masas de referencia difieren a lo sumo en uno.

Para probarlo, empiece por acotar todas las edades de las tres filas.
Cada rayo pesa menos que $t+7q^{3/4}+1/10$ por los §§2 y 4.
Ninguna edad alcanza esa cota por el §5.
El sufijo de una edad contiene entonces menos de $t+7q^{3/4}+1$ puntos,
comparando con los pesos de referencia.
Los sufijos de cada fila terminan en el mismo lugar.
Los de las tres filas terminan en tres posiciones consecutivas.
Su unión queda en un sufijo de menos de $t+7q^{3/4}+3$ puntos antes de $p$.

Forme $S_0$ con los livianos presentes antes de $W$, excluyendo todos los de esa unión.
Antes de $W$ faltan a lo sumo cuatro livianos de $S$.
Por tanto $|S\setminus S_0|\le3t/2$.
Proyecte todos los conjuntos del §5 por intersección con $S_0$.
En cada intervalo $X_i$ e $Y_i$ tienen ahora la misma proyección.
La fórmula $Y_i=X_{i-1}\sqcup G_i$ dice que esta proyección es el prefijo de rayos reales,
restringido a $S_0$.
Los huecos de edades no contribuyen.

Si un intervalo pasa por herencia de $W$ a $U$, el prefijo proyectado es el mismo.
Así es unión de rayos proyectados en ambas filas.
En el grafo del §3, sobre las aristas que pertenecen a $S_0$,
incluye todas o ninguna de las aristas de cada componente.
En efecto la pertenencia es constante a lo largo de cada vértice.
Esto vale también para las herencias de $U$ a $P$.

De las $q+1$ rectas por $u$, todas son densas y tienen rayo real en $U$.
Para la pareja $W,U$, a lo sumo tres quedan fuera de la componente grande del §3.
Contamos la recta común y hasta dos excepciones.
Lo mismo vale para $U,P$.
Por tanto al menos $q-5$ rayos de $U$ están en ambas componentes grandes.
Cada uno contiene puntos de $S_0$.
Entre el primero y el último de sus huecos no puede haber un intervalo heredado de $W$.
Tampoco puede haber un intervalo que se herede en $P$.
En cualquiera de esos casos el prefijo separaría dos rayos de la misma componente.

Se obtienen así al menos $q-6$ cortes interiores puntuales consecutivos de un tramo de $U$.
Sus ventanas deben recibir cortes puntuales de un solo tramo de $P$.
En efecto, toda herencia en $P$ procede de un intervalo de $U$ anterior o posterior al bloque.
Si procede de uno anterior, su extremo izquierdo es menor que el de cada ventana.
Si procede de uno posterior, su extremo derecho es mayor que el de cada ventana.
Ninguna cabe en ellas.
Además, los cortes puntuales anteriores a la primera clase de herencias quedan demasiado a la izquierda.
Los posteriores a la segunda quedan demasiado a la derecha.
Solo queda el tramo entre ambas clases, usando los auxiliares si hace falta.

Cada hueco real entre cortes del bloque supera $a_u$, pues contiene al menos $t-3$ livianos.
En efecto podrían faltar $u$, $p$ y un liviano borrado antes de $p$.
En el tramo hay a lo sumo un hueco de edad.
Quite, si hace falta, un corte adyacente a ese hueco dentro del bloque.
Quedan al menos $q-7$ cortes cuyas ventanas son disjuntas y ordenadas.
Elija en cada ventana un corte puntual de $P$.
Todos son distintos.
Hay a lo sumo $q$ cortes puntuales interiores en $P$, por lo que sobran a lo sumo siete.

Se tienen al menos $q-8$ parejas sucesivas de cortes elegidos en ambas filas.
Descarte a lo sumo una pareja que salte el corte quitado en $U$.
Descarte a lo sumo siete que salten algún corte de $P$.
Finalmente descarte hasta dos parejas que usen huecos de edad, una por tramo.
Quedan al menos $q-18$ parejas.
Cada una compara dos huecos reales, medidos por diferencias de cortes consecutivos.
El desplazamiento de cada corte pertenece a $[0,a_u]$.
Las masas reales de los huecos difieren entonces a lo sumo en $a_u$.
Las de referencia difieren en menos de $a_u+1/5<2$.
Como son enteras, esto prueba el lema. $\square$

## 7. Obstrucción para todos los órdenes

Si los dos primeros borrados $p,u$ son livianos, se aplica el lema del §6.
En $U$ y $P$ están presentes todos los pesados.
Cada rayo de $U$ tiene $t-1$ o $t-2$ livianos.
Cada rayo de $P$ tiene $t-1$.
Si dos rayos emparejados tienen distintas cuentas de pesados,
sus masas de referencia difieren al menos en $7-1=6$.
Por tanto sus cuentas coinciden.
Como hay $q+1$ rayos de cada lado, sobran a lo sumo $19$ por lado.
Se sigue $|N_u(b)-N_p(b)|\le19$ para toda cuenta $b$, contra el §4.

Así entre los dos primeros borrados debe haber un pesado.
Tome el primer liviano $u$ que se borra después de haber borrado algún pesado.
Existe porque solo $t$ livianos como máximo pueden estar en la recta inicial.
El borrado inmediatamente anterior $p$ es pesado.
Antes de $p$ se borró a lo sumo un liviano y se aplica otra vez el §6.

Cada rayo de $U$ contiene $t-1$ o $t-2$ livianos.
Su masa de referencia es congruente a $3$ o $2$ módulo siete, pues $t\equiv4$.
No puede emparejarse con ningún rayo de $P$ que solo tenga pesados.
Pero $p$ es exterior a $S$ y solo $q+1-32$ rectas por $p$ contienen livianos.
Eso es menos de $q-18$.
La contradicción prueba el punto 1 del teorema. $\square$

## 8. Alturas y pesos enteros

Para la lectura por sitios, escriba $n=\sum_i a_i$, $w_L=\sum_{i\in L}a_i$
y $f_i$ para el número de rectas por $i$.
Considere $h$ sitios distintos en $\mathbb R_{>0}^3$ de suma de coordenadas $n$ cada uno.
Sea $U(z)$ el numerador de sus cajas por inclusión y exclusión.
Cada subfamilia no vacía $J$ aporta
$$
  (-1)^{|J|+1}\prod_{r=1}^3(1-z^{\min_{x\in J}x_r}).
$$
Se pide para todo $z>0$ la identidad
$$
      U(z)=1-\sum_L z^{n-w_L}+\sum_i(f_i-1)z^{n-a_i}-h z^n .
$$

Fije cualquier eje y sea $d$ su número de alturas distintas.
Por el punto 3 de [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §1,
la ausencia de las relaciones cortas del §1 implica $d\ge m-K$.
Si hubiera igualdad, su §6 recuperaría filas con una recta inicial de tamaño $K$.
El punto 1 ya probado las excluye, luego $d\ge m-K+1$.
El mismo argumento vale en los tres ejes.
Esto demuestra el punto 2.

Para el punto 3 numere $E$ de $0$ a $m-1$ y ponga $n_0=\sum_i c_i$.
Tome un entero $B>10m+2A+2n_0$.
Use
$$
                 L=B^{m+1},\qquad a'_i=Lc_i+B^i .
$$
La normalización por $L$ da errores menores que $1/(10m)$.
Si $b\cdot a'=0$ con $\|b\|_\infty\le A$, entonces $\sum_i b_i B^i$ es múltiplo de $L$.
Su valor absoluto es menor que $L$, por la suma geométrica.
Reduciendo módulo $B$ y dividiendo sucesivamente por $B$ se obtiene $b=0$.

Además, $\sum_i a'_i<(n_0+1)L$ y cada $a'_i\ge L$.
En una representación del total con coeficientes enteros no negativos, cada uno es a lo sumo $n_0$.
Al reducir módulo $L$, las contribuciones de las potencias son menores que $L$ a ambos lados.
La unicidad de las cifras en base $B$ da todos los coeficientes iguales a uno.
Por [Secciones impuras](SECCIONES_IMPURAS.md), §§4–6, si en algún eje todos los espesores
fueran sumas de pesos con repeticiones, se recuperarían las filas.
Otra vez lo excluye el punto 1.
Esto prueba el punto 3. $\square$

## 9. Controles

El [programa](control_arco_de_livianos.py) y su [registro](arco_de_livianos.log)
sirven de comprobación finita, sin intervenir en la prueba.

- Para $q=32,64,128,256,512$ se usan campos binarios pequeños.
  Se revisan todas las rectas del arco, el cuarto momento y una cuadrícula de dos haces.
  El cuarto momento exacto es $q((q-1)^2+2q(q-2)-(q-2)^2)$.
  El término restado es el cuadrado añadido al incluir $b^{-1}=0$ en el §3.
- En la primera cuadrícula se fijan doce pares marcados artificialmente.
  Se enumeran las $4096$ orientaciones y se comprueba el producto de tres distribuciones binomiales.
  Se conservan todas las cuentas de columnas.
- Se controlan desigualdades numéricas para $42\le j\le54$.
  Se prueban también $1500$ listas sintéticas de ventanas y cortes.

Los planos pequeños no satisfacen los umbrales del teorema.
El programa no busca la muestra $H$ de la prueba de existencia
ni decide si las geometrías del §1 admiten certificados generales.
