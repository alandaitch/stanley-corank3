# Tres colores con triples monocromáticas o arcoíris

**Teorema.** Coloreemos con tres colores las clases de una simplificación de rango tres.
Cada recta no ordinaria debe ser triple.
Cada triple tiene todos sus colores iguales, o los tres distintos.
Asignemos una multiplicidad entera positiva a cada color, independientemente de las otras.
El vector $h$ del dual admite un ideal puro.
Los tamaños de los colores y sus cantidades de triples son arbitrarios.

Esto comprende un diseño transversal de orden $m$ con tres subdiseños triples cualesquiera.
También admite cualquier subconjunto de las triples arcoíris, respetando la unicidad de las parejas.

## Paredes, pisos y cortes

Al eliminar una clase de peso $a$, cada recta por ella forma un grupo de contracción.
El grupo contiene sólo sus puntos restantes.
Ordenemos estos grupos y tomemos los cortes internos de sus sumas parciales de pesos.
Si el total restante es $V$, cada corte $c$ aporta un rectángulo de anchos $(c,V-c)$.
Su unión es el ideal de la contracción de rango dos.
La demostración de esta identidad figura en [la construcción de escaleras](../raiz/MARCAS.md).

Al apilar dos etapas consecutivas, llamemos $D$ a los cortes anteriores e inferiores.
Sea $c$ un corte de la etapa siguiente y $a$ el peso del centro siguiente.
Basta que $D$ contenga algún valor en $[c,c+a]$.
En efecto, su rectángulo domina al del corte superior.
Así podemos colocar la fila inferior durante tantas alturas como pesa su centro.
Los máximos de cada piso superior trasladados y las esquinas inferiores finales alcanzan el grado requerido.
La identidad de eliminación y contracción da el polinomio mediante esos pisos.
Al dejar de tener rango tres, la última fila de contracción ya completa el ideal.

Para comprobar ventanas podemos añadir ambos extremos a los cortes inferiores.
Un corte superior propio es positivo y satisface $c+a<V$, tomando $V$ como total inferior.
Por tanto, ninguno de esos extremos puede ser su único testigo.

## Eliminación del primer color

Llamemos $H,B,C$ a los colores, con pesos $\alpha,\beta,\gamma$.
Elijamos $\beta\ge\gamma$; el peso $\alpha$ puede ocupar cualquier lugar.
Escribamos $n=|B|$, $m=|C|$, $s=\min(n,m)$ y $M=\beta+\gamma$.
En cada punto $h\in H$, las triples arcoíris forman un emparejamiento entre $B,C$.
Sea $t_h$ su tamaño. Eliminemos los $h$ por $t_h$ no decreciente.

Su fila comienza con las $t_h$ partes verdaderas de peso $M$.
Siguen $s-t_h$ pares de partes individuales $(\beta,\gamma)$.
Después colocamos los puntos individuales sobrantes del color más numeroso entre $B,C$.
Finalmente colocamos los grupos interiores de $H$, cuyos tamaños son uno o dos.
La lista usa precisamente los grupos de la contracción sobre los puntos aún presentes.
Corresponden a triples arcoíris, clases individuales y triples internas de $H$ respectivamente.

Al pasar al siguiente $h$, todos los nuevos cortes en la sección $B,C$ ya estaban presentes.
Los cortes en los múltiplos de $M$ permanecen.
Los cortes interiores de pares individuales sólo se suprimen, porque $t_h$ aumenta.
Las partes sobrantes individuales permanecen iguales.
En la sección de $H$, los cortes son múltiplos de $\alpha$ desde una base fija.
Las brechas inferiores son de $\alpha$ o $2\alpha$.
Entre dos múltiplos consecutivos, contando ambos extremos, siempre hay un corte.
Por tanto se cumple la condición entre filas.

## Filas del segundo color

Después de retirar un centro de $B$, queden $k$ puntos de su color.
Todos los $m$ puntos de $C$ son ahora grupos individuales.
Los $k$ puntos de $B$ forman grupos de una o dos clases.
Sea
$$r=\min(k,2\lfloor m/2\rfloor).$$
Reservemos $r$ clases de $B$ respetando sus grupos íntegros.
Tomemos primero tantas parejas como permita $\lfloor r/2\rfloor$; después completemos con individuos.
Si $r=k$, se usan todos los grupos. Si $r<k$, es par y la selección siempre existe.

Asignemos también $r$ puntos de $C$ a esta sección.
Cada pareja de $B$ se escribe como $(\gamma,2\beta,\gamma)$, cuya masa es $2M$.
Cada individuo de $B$ se escribe como $(\gamma,\beta)$, cuya masa es $M$.
Colocamos primero todas las piezas de masa $2M$, luego las de masa $M$.
Las partes de peso $2\beta$ siguen siendo los grupos verdaderos de la contracción.
Los pesos $\gamma$ intercalados corresponden a clases individuales distintas.
Al terminar quedan $k-r$ puntos de $B$ en sus grupos y $m-r$ individuos de $C$.
Colocamos todos esos grupos residuales de $B$ y, finalmente, los individuos residuales de $C$.

Los cortes en la sección inicial tienen residuos $0,\gamma$ o $\beta$ módulo $M$.
Cuando empieza una pieza doble en $2jM$, la única brecha mayor que $\beta$ es
$$2jM+\gamma\quad\hbox{hasta}\quad(2j+1)M+\beta.$$
Por consiguiente, una ventana de anchura $\beta$ sólo puede fallar allí si su inicio pertenece a
$$\big(2jM+\gamma,(2j+1)M\big).\tag{1}$$
Ninguna fila construida tiene un corte de su sección inicial en (1).
En la primera mitad de cada pieza doble sólo aparecen $2jM$ y $2jM+\gamma$.
En una pieza simple que empieza en $2jM$ ocurre exactamente lo mismo.
Una segunda mitad de pieza doble sólo puede empezar en un múltiplo impar de $M$.

## Transición entre los dos colores

La última fila de $H$ tiene cortes en todos los múltiplos de $M$ hasta $sM$.
A partir de allí sus brechas miden $\beta$ o $\gamma$.
Un posible fallo de la ventana superior sólo puede empezar en
$$(jM,jM+\gamma),\qquad 0\le j<s.$$
En la primera fila de $B$, $k=n-1$ y $s-r$ vale cero o uno.
Esto sigue directamente de $s=\min(n,m)$ y la definición de $r$.
Por los tres residuos posibles, ningún corte inicial está en esos intervalos.
Si existe un módulo restante, la cola nueva empieza en $rM$ con una parte al menos $\gamma$.
Ningún corte puede caer en $(rM,rM+\gamma)$.
Por tanto todas las ventanas encuentran un corte de la última fila de $H$.

## Transiciones posteriores

Entre dos filas sucesivas de $B$, $k$ disminuye en uno.
La cantidad $r$ queda igual o disminuye en uno.
Una brecha peligrosa de tipo (1) ocupa una pieza doble anterior con $2j+2\le r$.
El inicio de la cola superior es al menos $(r-1)M\ge(2j+1)M$.
Así, ningún corte de la nueva cola entra en (1).
Los cortes de la sección inicial tampoco, por la alineación par ya demostrada.

Si había cola de $B$ en la fila anterior, necesariamente $k>r$.
Entonces $r$ queda igual en la fila siguiente.
Los cortes de ambas colas de $B$ son múltiplos de $\beta$ desde $rM$.
Toda brecha inferior allí mide $\beta$ o $2\beta$.
Cualquier corte de la nueva cola de $B$ tiene así un testigo a distancia hasta $\beta$.
La cola superior de $C$ empieza una unidad $\beta$ antes del final de la cola inferior de $B$.
Todo corte superior dentro de esa última unidad alcanza su extremo a distancia hasta $\beta$.
Después, las brechas inferiores de $C$ miden $\gamma\le\beta$.
Esto también contempla el caso $m-r=0$, sin cola final de $C$.
Si no había cola inferior de $B$, sólo restan brechas de $\gamma$ tras la sección inicial.

La última fila de $B$ contiene solamente las $m$ partes individuales de $C$.
Cualquier primer corte propio de la siguiente fila de $C$ es uno de esos múltiplos.
Las demás filas de $C$ tienen partes $\gamma$ y $2\gamma$.
Se aplica nuevamente el argumento de dos múltiplos consecutivos.
En cualquier etapa se termina en cuanto los puntos restantes dejan de generar rango tres.
Las ventanas de todas las transiciones realizadas quedan verificadas. ∎

## Controles

monocromas_o_arcoiris.py reconstruye de las incidencias todas las clases de contracción.
Comprueba cada ventana y el polinomio geométrico de los ápices.
También contrasta 217.056 pares de filas y 214.040 inicios formales.
Los controles geométricos incluyen las capas de la geometría afín tridimensional sobre tres elementos.
