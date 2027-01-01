# Tres excepciones en toda geometría suficientemente grande

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

**Teorema.** Existe un entero absoluto $n_0$ con la siguiente propiedad. Sea $N$ cualquier matroide simple de rango tres. Damos a tres puntos cualesquiera pesos enteros positivos propios y a los otros $n$ puntos un peso entero positivo común. Si $n\ge n_0$, el vector $h$ del dual de la expansión es una O-sucesión pura.

No hay condición sobre el orden de los pesos. Se permiten incidencias entre los tres puntos y los ordinarios. La prueba es a mano. No calcula $n_0$.

## 2. Integración

Si no hubiera un umbral, habría una sucesión de fallos con $n\to\infty$. Si los tres puntos fueran colineales en infinitos términos, se aplicaría [CENTROS_FIJOS](CENTROS_FIJOS.md) con $r=3$. Así podemos suponerlos independientes.

Cada recta que evita los tres centros determina por lo menos un par de ordinarios y no comparte ese par con otra. Para su cantidad $e$ tenemos
$$
 0\le e\le\binom n2.
$$
Tomamos una subsucesión donde $e/n^2$ tiene límite. Si el límite es positivo, [TRIANGULO_COMPARABLE](TRIANGULO_COMPARABLE.md) da una contradicción. Si vale cero, se aplica [TRIANGULO_DISPERSO](TRIANGULO_DISPERSO.md), cuya primera parte usa [PREFIJO_TRIANGULO](PREFIJO_TRIANGULO.md) en ausencia de una recta dominante. Esto también contradice la hipótesis de fallo. En las tres ramas se pueden variar los pesos en cada término. El umbral es uniforme. $\square$

## 3. Proyección cuando una excepción tiene peso máximo

En el caso independiente se obtiene además el siguiente dato. Si una excepción pesa al menos lo que pesa cada ordinario, la realización tiene una proyección contenida en las escaleras de **todos** los órdenes de los pesos individuales.

En efecto, en las dos ramas del triángulo se usa el [pegado por tres caras](../h-salto/CUBO.md). Esto incluye la aplicación de [RECTA_LARGA](../h-salto/RECTA_LARGA.md) cuando sus tres excepciones son exteriores al eje. Para el desvío a una recta dominante que contiene alguna excepción, damos abajo el detalle necesario.

Si $A$ es el peso máximo y $D$ la masa total, basta que todos los maximales alcancen exponente al menos $A-1$ en un mismo eje. En los otros dos ejes la suma de exponentes será a lo sumo $D-A-2$ por pureza. En cualquier orden de los pesos, el primer extremo que supera el exponente del primer eje proyectado lo supera en a lo sumo $A$. Así es un corte propio y da altura suficiente en el segundo eje, como en [EXTENSION_CENTROS, §2](EXTENSION_CENTROS.md).

En el pegado basta el eje de la excepción máxima. Debajo del umbral $A$, todo exponente en ese eje puede crecer hasta $A-1$ dentro de la misma pieza. Falta justificarlo cuando la recta dominante contiene una o dos excepciones y la máxima está entre ellas. Usamos §1 de RECTA_LARGA para el núcleo, con las excepciones sobre la recta como torres. Ponemos la torre de peso $A$ primera en cada composición. Se puede hacer porque las torres no se reordenan al bajar y la regla de MT coloca las unidades liberadas después del elemento que disminuye. Así toda esquina del núcleo alcanza $A-1$ en el eje que mide el primer corte. Si el núcleo es colineal se usa el ideal vacío.

### 3.1. La máxima está sobre el eje dominante

Llamemos $x$ a ese eje de exponentes. Escribimos $M$ para la recta dominante, $m$ para su cantidad de ordinarios y $k$ para los ordinarios exteriores. Así $k=o(m)$. Llamamos $a$ al punto de peso $A$ y $W$ a la masa del núcleo formado por todos los ordinarios y los centros de $M$. Los pisos se miden en $z$. Es posible que $k=0$. En ese caso no hay pisos y sólo usamos las paredes y su eventual intersección.

Si queda un solo centro exterior $p$, lo agregamos con umbral en $y$. Sus cortes $L$ en $z$ dan rectángulos de su pared de lados $L,W-L$ en $z,x$. Ponemos primero $k$ clases unitarias de ordinarios de $M$ y última la clase de $a$. Hay al menos $m-k$ unidades disponibles, pues las rectas que contienen un exterior ordinario pueden quitar a lo sumo $k$ de ellas. Los cortes $sw$ cubren la pila como en §2 de RECTA_LARGA. Cada rectángulo alcanza longitud al menos $A$ en $x$, por la clase final.

Si quedan dos centros exteriores $p,r$, los agregamos con umbrales en $y,z$ respectivamente. En particular $a$ es el único centro en $M$. Escribimos $d$ para la masa del núcleo sobre $pr$. La independencia asegura que esa clase no contiene a $a$. Usamos ahora la preparación más amplia de §§3 y 4 de RECTA_LARGA, permitida porque $m\ge 3k+S+2$ desde cierto índice. Sólo hay que prescribir el extremo derecho para $pr$.

- En la pared de $r$ medimos los cortes en $x$. El primer trozo corresponde a $a$, con su clase al principio. El último corresponde a $pr$ si $d>0$, con su clase al final. En el primer piso ordenamos igual los trozos emparejados. El de $a$ empieza con la torre de $a$. El de $pr$ termina en el ladrillo o unidad correspondiente. Así se aplican los testigos de los trozos y los cortes centrales de §3. Todo corte de la pared mide al menos $A$ en $x$.
- En la pared de $p$ medimos los cortes en $z$. Va primero la clase de $pr$ si existe, después $k$ unidades y última la de $a$. Hay al menos $m-k-1$ unidades disponibles excluida la de $pr$. Como $a$ está al final, todo rectángulo mide al menos $A$ en $x$. Para la inclusión se usa la **última** parte de cada piso. Si $d=gw>0$, el extremo derecho conserva longitud al menos $(g-s)w$ en el piso $s<g$ por la regla de §4. Para $s\ge g$ hay corte en $sw$. Si $d=0$, éste sirve en todos los pisos.
- Sobre $x$ las dos proyecciones tienen longitud $W-d$ cuando $d>0$. Si $d=0$ basta la cota $W$. La pieza común mide $W-d\ge A$ porque contiene la contribución de $a$.

Con $k=0$ basta el mismo orden de las clases de las paredes, sin trozos emparejados. Se usa aquí el caso de núcleo de rango dos de CUBO. En todas las piezas, por tanto, cada maximal alcanza $A-1$ en $x$. El argumento por sucesiones de §2 también da la uniformidad de esta conclusión. $\square$

### 3.2. Alcance

Esto habilita [EXTENSION_CENTROS](EXTENSION_CENTROS.md) sobre el nuevo núcleo, bajo su condición sobre las secantes y con suficientes puntos adicionales. El argumento de §3 no garantiza esa proyección si todos los centros pesan menos que un ordinario. En tal caso los tres umbrales pueden quedar por debajo del máximo. Tampoco usamos esa conclusión para centros colineales. En §3.1, usar directamente $x$ como normal de una pared de peso menor que $A$ perdería la cota sobre esa pared. Por eso se reservaron $y,z$.

[Revisión independiente](REVISION_TRES_EXCEPCIONES.md).
