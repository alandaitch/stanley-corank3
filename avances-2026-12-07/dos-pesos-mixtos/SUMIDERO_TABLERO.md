# Recubrimiento de parejas mediante sumideros de cuadrículas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio con cuatro puntos

Fije el orden del tablero $D$ de [Rectángulos por rectas](RECTANGULOS_POR_RECTAS.md).
Fije en cada recta un árbol binario de intervalos en su orden inducido.
Cada bifurcación da un par de partes $P,Q$, con $P<Q$.
La notación $A<B$ para conjuntos no vacíos significa $\max A<\min B$.
Cada pareja $p<q$ pertenece exactamente a un producto $P\times Q$.

A cada bifurcación asigne dos conjuntos $X,Y$.
Pida que $X,P,Y,Q$ sean disjuntos dos a dos.
Escriba $U=X\cup P$, $V=Y\cup Q$.
La pieza correspondiente es
$$
                  [w(X),w(U))\times[w(Y),w(V)).
$$

**Teorema candidato a mano.** Son equivalentes estas afirmaciones.

1. Para todos los pesos enteros positivos las piezas recubren exactamente $D$.
2. Para cualesquiera $A,B$ no vacíos, aplique la siguiente prueba.
   Cuente las piezas con
$$
 A\subseteq U,\quad B\subseteq V,\quad A\cap P\ne\varnothing,\quad B\cap Q\ne\varnothing.       \tag{1}
$$
   La cuenta debe ser uno si $A<B$ y cero si no.
3. Basta la prueba de 2 para $|A|+|B|\le4$.
4. Se cumplen las condiciones de palabras y cuadrículas del §4.

Esto trata del recubrimiento exacto sin la monotonía de las etiquetas.
El criterio convierte esa parte en restricciones combinatorias de tamaño acotado.
Todavía se deben comprobar los contactos para los pesos solicitados.

## 2. Inversión en cada eje

Cada extremo del tablero y de las piezas está identificado por un subconjunto.
Para recuperar todas las identidades de estos subconjuntos, basta usar pesos que sean potencias distintas de dos.
La identidad (2) de Rectángulos por rectas equivale entonces a
$$
 \sum_R ([U]-[X])\otimes([V]-[Y])
 =
 \sum_{i<j}([E_{\le i}]-[E_{<i}])\otimes([E_{\ge j}]-[E_{>j}]).        \tag{2}
$$
Aquí $E_{\le i}$ es el prefijo hasta $i$, y análogamente para los demás conjuntos.
Cada símbolo es un vector unitario, incluido $[\varnothing]$.
Se cambió el signo en ambos ejes.
Recíprocamente esta identidad da el recubrimiento con cualquier peso por la misma referencia.

Evalúe $[S]$ en el primer eje mediante el indicador de $A\subseteq S$.
En el segundo haga lo mismo con $B$.
La evaluación del lado izquierdo cuenta exactamente (1).
En el derecho hace falta $i=\max A$, $j=\min B$, con $i<j$.
Las evaluaciones con un conjunto vacío dan cero en ambos lados.
La transformación por todos los subconjuntos es triangular e invertible en cada eje.
Esto prueba la equivalencia entre 1 y 2.

## 3. Localidad

Suponga que vale 3.
Cada pieza cumple $U<V$.
Si hubiera $u\in U$, $v\in V$ con $u\ge v$, elija $p\in P$, $q\in Q$.
La pieza se contaría para $A=\{p,u\}$, $B=\{q,v\}$, en contra de 3.
Por tanto solo cabe un fallo con $A<B$.

Tome un fallo minimal por inclusión, de tamaño total $m\ge5$.
En una pieza contada, eliminar un elemento de un lado conserva (1), salvo si era el único que tocaba su parte.
En cada lado hay a lo sumo un elemento así.
Llamemos esenciales a esos elementos.
Si hubiera dos piezas, algún elemento sería no esencial en ambas.
Quedaría no vacío su lado al quitarlo y persistiría el fallo.

Suponga que no se cuenta pieza alguna.
Si un lado tiene un elemento, el otro tiene al menos cuatro.
Al quitar cada elemento $x$ del lado mayor, se obtiene una pieza $R_x$ por minimalidad.
Su soporte en ese lado omite $x$, pues en otro caso se contaría antes de quitarlo.
Las piezas son distintas.
Para cada par $x,y$ del lado mayor, $y$ debe ser esencial en $R_x$ o viceversa.
Si no, suprimiendo los dos elementos quedarían ambas piezas.
Cada $R_x$ solo tiene un esencial posible en ese lado.
Entonces el tamaño $k$ del lado mayor satisface $\binom{k}{2}\le k$, imposible.

Finalmente suponga que ambos lados tienen al menos dos elementos.
Defina ahora $R_x$ al eliminar cada uno de los $m$ elementos.
Para cualquier pareja $x,y$ debe ocurrir la misma alternativa de esencialidad.
Si se vaciara un lado al quitar ambos, en ambas piezas el único elemento restante era esencial.
En los demás casos sirve el argumento de doble reconocimiento.
Hay a lo sumo dos esenciales por pieza, luego $\binom m2\le2m$.
Esto obliga a $m=5$ y exige igualdad en cada pareja.
Pero un lado tiene tamaño dos y sus dos elementos dan ambas direcciones de esencialidad.
Es una contradicción.
Así 3 implica 2.

## 4. Palabras y cuadrículas

Imponga $U<V$ en cada pieza.
Para cada $q$ ordene en una palabra los bloques $P$ de las piezas con $q\in Q$.
Son una partición de los puntos anteriores a $q$.
Para cada $p$ ordene análogamente los bloques $Q$ de las piezas con $p\in P$.
Son una partición de los puntos posteriores a $p$.

Se piden las condiciones siguientes.

- En cada palabra para $q\in Q$, la unión de los bloques anteriores a $P$ debe ser $X$.
- En cada palabra para $p\in P$, la unión de los bloques anteriores a $Q$ debe ser $Y$.
- Refine cada bloque por el orden creciente de sus puntos.
  Para cualesquiera $i<i'<j<j'$, observe el cuadro $\{i,i'\}\times\{j,j'\}$.
  Si el orden de $i,i'$ cambia entre las palabras de $j,j'$, no puede cambiar el de $j,j'$ entre las de $i,i'$.

La última condición exige un único sumidero en cada cuadro de dos por dos.
Oriente las comparaciones hacia el punto posterior de la palabra correspondiente.
Si dos órdenes opuestos coinciden, uno de sus lados contiene el único sumidero.
Si ambos pares se invierten, hay dos sumideros o ninguno.
Esta es la noción de sumidero único en cuadrículas de [Gärtner, Morris y Rüst](https://people.inf.ethz.ch/gaertner/subdir/texts/own_work/ipco.pdf).
Damos la comprobación necesaria sin usar resultados externos.

**De 2 a las palabras.**
Fije $q$ y ponga $B=\{q\}$.
Para puntos $p,p'$ de bloques distintos, aplique 2 a $A=\{p,p'\}$.
Exactamente uno pertenece al conjunto $X$ del bloque del otro.
En cada bloque la comparación con el otro es uniforme, porque $X$ pertenece al bloque entero.
Queda un torneo de bloques.
Un ciclo de tres bloques impediría contar una pieza al tomar un representante de cada uno.
Por tanto el torneo es transitivo.
Esto da la palabra y recupera sus conjuntos $X$.
No puede haber en $X$ puntos ajenos al prefijo por $U<V$.
Análogamente se recuperan las palabras para $p$ y los conjuntos $Y$.

**Sumideros.**
Para cualquier $A<B$, en la cuadrícula $A\times B$ compare todas las parejas de una misma fila o columna.
En cada pieza contada por (1), elija el mayor de $A\cap P$ y el mayor de $B\cap Q$.
Son los últimos según los desempates dentro de sus bloques.
Como los restantes elementos pertenecen a los mismos bloques o a bloques anteriores, resulta un sumidero.
Recíprocamente un sumidero debe estar en una pieza contada y usar ambos últimos elementos.
Por tanto los sumideros están en biyección con las piezas contadas.
Se sigue la última condición a partir de 2.

**De las palabras a 3.**
Por $U<V$ se descartan las parejas de conjuntos no separadas.
Si un lado tiene un solo elemento, su palabra da exactamente un sumidero.
Solo queda comprobar dos por dos, que es la última condición.
Esto completa las equivalencias.

## 5. Control

El [programa](control_sumidero_tablero.py) produce el [registro](sumidero_tablero.log).
Los controles no intervienen en la prueba.
Se usó Python 3.12 con aserciones activas.
Se recorrieron las geometrías etiquetadas de tres a cinco puntos en el orden de sus índices.
Para cada recta se usaron todos los árboles binarios de intervalos.
Se combinaron todas las palabras cuyos bloques anteriores daban conjuntos comunes $X,Y$.
Se exigió luego $U<V$ y se probaron los cuadros.

En cada combinación separada se comparó el criterio de cuadros con todas las cuentas para $A<B$.
En cada combinación aceptada se comprobó además la identidad polinómica para pesos $128-2^{i-1}$.
Se contaron los recubrimientos monótonos para esos mismos pesos.
El programa usa las funciones de geometrías, árboles y polinomios del [control de Rectángulos](control_rectangulos_por_rectas.py).

| Puntos | Con acuerdos sobre bloques anteriores | Con separación | Con sumideros únicos | Además monótonos |
|---|---:|---:|---:|---:|
| 3 | 4 | 3 | 3 | 3 |
| 4 | 284 | 125 | 107 | 90 |
| 5 | 218176 | 30168 | 15732 | 9099 |

Las dos últimas columnas coinciden con la construcción directa de la nota anterior.
