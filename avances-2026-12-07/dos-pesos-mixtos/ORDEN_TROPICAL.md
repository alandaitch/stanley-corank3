# Del tipo universal a una pila tropical tipada en cualquier orden

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Todos los órdenes en corrango tres

Se usan las reglas de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1.
Sea $N$ una matroide simple de rango tres.
Tome una palabra en sus puntos cuyas primeras tres letras constituyen una base.
Cada repetición indica una copia paralela.
Para cada prefijo se pide el vector $h$ del dual de la restricción expandida.

**Teorema candidato OTROX1.**
Si $N$ admite un tipo universal, cada palabra como la anterior admite una pila tropical tipada.
Use una sola familia universal $\mathcal F$.
En cada prefijo restrinja las coloraciones a las letras presentes.
Descarte las que pierdan colores y elimine las repeticiones.
Pondere por las multiplicidades del prefijo.
La regla del §2 elige las extensiones que dan la pila.

**Corolario candidato OTROX2.**
Se obtiene el Enunciado 5.1 bis de Pilas tropicales para los arreglos
en posición general del grupo (s) de [Resultados ponderados](../../WEIGHTED_RESULTS.md).
No se decide la conjetura T para matroides sin tipo universal.

## 2. Demandas entre sitios distintos

Cada prefijo generador tiene una familia universal por [TUPX](TIPOS_POR_RESTRICCION.md), §2.
Dos coloraciones restringidas distintas dan sitios distintos.
En efecto, una igualdad de tamaños ponderados daría un grafo de cambios equilibrado
con alguna flecha, lo que exigiría un ciclo.
Al comienzo hay una sola coloración restringida y el monomio es uno.

Ponga $p$ igual a la letra entrante y $e_i$ igual al vector unitario de índice $i$.
Use los sitios de anchuras, aumentando en uno los exponentes de los maximales.
Para un sitio antiguo $u$ sea $L(u)$ el conjunto de colores disponibles.
Un color $i$ está disponible si alguna extensión de su coloración
asigna $i$ a la letra entrante.
En tal caso aparece el sitio $u+e_i$.
Hay al menos un color disponible.
Al repetir una letra, su color queda determinado.

Para dos sitios antiguos distintos $u,v$ decimos que $u$ exige $i$ en $v$ si
$$
           i\in L(u),\qquad v_j\le u_j\quad(j\ne i).                 \tag{1}
$$
Por la suma común se tiene entonces $v_i>u_i$.

**Regla.** Si algún sitio exige un color en $v$, elíjalo.
De no haber demanda, elija cualquier color de $L(v)$.
Llamamos $\sigma(v)$ al color elegido.

## 3. Disponibilidad y unicidad

Al comparar las letras antiguas de dos coloraciones, dé a cada flecha
el peso igual a la multiplicidad de la letra.
El saldo de entrada menos salida es la diferencia de los sitios.
Los cambios son acíclicos incluso al agregar la flecha de la letra entrante.
Esto resulta de la compatibilidad de las extensiones.
En una repetición se puede contar por separado la flecha de la copia nueva.

Suponga que $u$ exige $i$ en $v$.
Compare una extensión de $u$ por $i$ con cualquier extensión de $v$.
En las flechas antiguas todo camino no vacío se prolonga hasta $i$.
En efecto, todo sumidero que recibe una flecha tiene saldo positivo.
El único color con saldo positivo es $i$.

Si la extensión de $v$ da un color $j\ne i$ a la letra nueva,
la flecha adicional $i\to j$ prohíbe que salga una flecha antigua de $j$.
Como el saldo de $j$ es no positivo, tampoco recibe ninguna.
Por tanto los únicos cambios antiguos van del tercer color $k$ a $i$.
Hay al menos uno.
No puede tratarse de una copia repetida porque su cambio también sería antiguo.

Las clases de color $i$ de las dos extensiones son incomparables.
La primera contiene la letra nueva y la segunda los puntos que pasaron de $k$ a $i$.
Aplique la tercera regla de [TUPX1](TIPOS_POR_RESTRICCION.md) al prefijo nuevo.
Se obtiene una coloración que tiene en $i$ la unión de ambas clases,
en $j$ la clase antigua común y en $k$ la clase restante de $v$.
Las inclusiones son igualdades porque esas partes ya cubren todos los puntos.
Esto da $i\in L(v)$.

No puede haber demandas de dos colores distintos $i,j$ en $v$.
Suponga que proceden respectivamente de $u,w$.
Al comparar $u$ con $w$ se tiene
$$
                  u_i<v_i\le w_i,\qquad w_j<v_j\le u_j .
$$
En los cambios antiguos $j$ tiene saldo negativo e $i$ saldo positivo.
En tres colores hay un camino de $j$ a $i$.
Si falta la flecha directa, $j$ debe enviar al tercer color
y de allí debe llegar alguna flecha a $i$.
Pero se pueden elegir las extensiones de $u,w$ por $i,j$,
que dan la flecha inversa $i\to j$.
Es la contradicción requerida.

## 4. Las reglas de la pila

La regla del §2 está bien definida por el §3.
La monotonía es inmediata.
Si $\sigma(u)=i$ y $v$ es distinto y satisface las desigualdades de (1),
$u$ exige precisamente $i$ en $v$.

Los sitios elegidos $u+e_{\sigma(u)}$ son distintos.
Cada coloración nueva tiene una sola restricción antigua y cada sitio identifica su coloración.
Se agregan como sitios adicionales todos los sitios nuevos no elegidos.
Son la cantidad requerida por las dos series.
Al repetir una letra no hay sitios adicionales.

Verifiquemos la regla de la recta.
Si un adicional $s$ la viola, hay un antiguo $u$ con $\sigma(u)=i$ tal que
$$
                   s_i-1\ge u_i,\qquad s_j\le u_j\quad(j\ne i).
$$
Si su letra entrante tiene color $j\ne i$,
la lista de las letras antiguas de $s$ tiene tamaños $s-e_j$.
No importa si pierde algún color.
Frente a $u$ hay saldo estrictamente negativo en $j$ y positivo en $i$.
Como antes, el camino de $j$ a $i$ contradice la flecha nueva de $i$ a $j$.

Luego la letra entrante de $s$ tiene color $i$.
Su restricción da el sitio positivo $v=s-e_i$.
Si $v=u$, el sitio $s$ ya fue elegido.
En otro caso $u$ exige $i$ en $v$, por lo que también fue elegido.
Ambas opciones contradicen que sea adicional.

Se pueden guardar los colores como exige la variante tipada.
Cada sitio movido conserva la coloración antigua en los puntos anteriores
y guarda para $p$ el color elegido.
Un sitio adicional empieza sin colores guardados.
Todo color guardado coincide con la coloración de su sitio,
por lo que la siguiente repetición lo respeta.
Por universalidad las series son las requeridas en todos los pasos.
Esto prueba OTROX1. $\square$

## 5. Las regiones de un arreglo

Considere un arreglo de rectas tropicales en posición general como en W81–82.
Las diferencias de los ápices de cada pareja tienen las tres coordenadas distintas.
Empiece por tres rectas no concurrentes.
Por W82 las regiones abiertas acotadas dan un tipo universal.
El color de una recta en una región es el índice de su sector abierto.

Al restringir a un prefijo, las listas que conservan los tres colores
son precisamente las regiones acotadas del subarreglo.
En efecto, una región de sector fijo es una intersección de desigualdades estrictas
entre diferencias de coordenadas.
Es convexa.
Si aparecen todos los colores, esas desigualdades acotan cada diferencia
en ambos sentidos.
Si falta un color, se puede disminuir indefinidamente su coordenada
sin perder los sectores elegidos.
Cada región abierta del prefijo contiene algún punto exterior a las rectas restantes.
Esto prueba las dos inclusiones y justifica identificar las listas con las regiones.
Por OTROX1 se elige en cada región antigua una de las partes abiertas
que deja la recta entrante.
Las demás regiones acotadas son las adicionales.
Se obtiene el paso de 5.1 bis. $\square$

## 6. Extensión a sistemas auxiliares

**Corolario candidato OTROX3.**
Basta disponer de una familia de tres colores como en
[VYLSX2](VOLUMEN_Y_LISTAS.md), aunque sus ternas no satisfagan intercambio.
Se pide que la fórmula (2) de esa nota dé la serie deseada en cada prefijo
de la palabra, anulando los pesos exteriores al prefijo.
Se supone como antes que las primeras tres letras son una base de la geometría buscada.
Entonces la misma regla da una pila tropical tipada para esa palabra.

**Prueba.**
Por la fórmula citada las series son correctas.
Las letras ausentes se pueden anular porque se permiten cajas vacías.
La compatibilidad de la familia auxiliar resulta de la prueba de ICOLX4, §4,
que solo usa la igualdad de volumen con una suma de productos sin cuadrados.
Aquí esa igualdad vale para todos los pesos por VYLSX1 y el orden único.

Solo hay que justificar el uso de la tercera regla de TUPX1 en el §3.
El complejo auxiliar es inducido por sus vértices, incluso al restringirlo,
por VYLSX1, §3.
Allí se pide una coloración sobre los puntos del nuevo prefijo.
Al elegir un punto por clase, si en $i$ se elige la letra entrante,
la terna con su orden aparece en la extensión de $u$.
Si en $i$ se elige otra letra, la terna aparece en la extensión de $v$.
Todos los vértices del producto están por tanto presentes.
El producto es una celda y usa todo el soporte del prefijo.
Procede de una de las coloraciones restringidas, como se necesitaba.
El resto de la demostración no usa intercambio. $\square$

En particular, use las ocho listas de Fano de VYLSX3.
Basta que en cada prefijo que ya contenga el punto 5
coincidan las multiplicidades de 0 y 1, o las de 3 y 6.
Se permite cambiar de igualdad entre prefijos.
Antes de aparecer el punto 5 también se anula la diferencia de numeradores.
Así se obtiene, entre otros casos, una pila tipada para todo orden
de los siete puntos sin repeticiones que empiece en una base.
Por simetría se toma como punto 5 el último de la palabra.
La existencia en los órdenes sin repeticiones ya tenía respaldo computacional
en el grupo (r) de Resultados ponderados.

## 7. Por qué se eligen las extensiones y controles

No toda elección simultánea sirve.
En el uniforme de cinco puntos use los colores cero, uno y dos.
Tome
$$
        01120,\quad00122,\quad00120,\quad01112,\quad01122,\quad01222.
$$
Las quince parejas son compatibles por inspección.
Son seis listas, por lo que [FTUPX2](FIBRAS_DE_TIPOS.md) da universalidad.
Sobre los primeros cuatro puntos del soporte considere los sitios
$u=(1,2,1)$ y $v=(2,1,1)$.
Las extensiones $01120$ y $00122$ elegirían cero en $u$ y dos en $v$,
violando la monotonía.
En la regla del §2 se exige cero en $v$.
Para llegar al soporte anterior se puede empezar por los puntos de índices cero, dos y tres.

El [programa](orden_tropical.py) usa el buscador de [ORDBX1](ORDEN_DE_LAS_BASES.md).
En el uniforme de cinco puntos toma los 560 órdenes normalizados.
Comprueba 5 600 pasos y 7 820 firmas, admitiendo todas las elecciones de la regla.
En el sistema auxiliar de VYLSX3 ensaya multiplicidades de cero a dos
y una incorporación dentro de esas cotas.
En los 9 296 pasos con algún sitio antiguo comprueba 12 784 firmas.
Este último control ensaya las reglas entre los sitios del sistema auxiliar,
incluso cuando la serie no coincide con Fano.
El [registro](orden_tropical.log) no interviene en las pruebas.

~~~sh
python3 -B orden_tropical.py | diff - orden_tropical.log
~~~
