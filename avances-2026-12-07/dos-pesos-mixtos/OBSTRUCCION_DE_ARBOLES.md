# Obstrucción de árboles a un mismo disco de flujos para todos los pesos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué datos quedan fijos

Sea $N$ simple de rango tres, con conjunto de puntos $E$ y rectas $\mathcal L$.
Escribimos $f_p$ para el número de rectas por $p$.
Los pesos enteros positivos $a_p$ suman $n$ y $w_L=\sum_{p\in L}a_p$.

Usamos el disco de [Flujos de caras](FLUJOS_DE_CARAS.md), abreviado FC.
Una **plantilla** fija los siguientes datos.

- El disco combinatorio con sus tres arcos de borde.
- Una cara distinta por recta $L$, con masa prescrita $w_L$.
- $f_p-1$ aristas internas por punto $p$, todas distintas, de peso prescrito $a_p$.
- Una biyección entre las demás caras y las demás aristas internas.
  Para cada pareja de la biyección, la masa de su cara iguala el peso de su arista.

Decimos que la plantilla admite un vector de pesos si se pueden elegir todos los datos numéricos de FC, §§1–2, respetando esas prescripciones.
En particular se exigen los tres sistemas de cortes y la desigualdad estricta entre el peso de una arista interna y la masa de cada una de sus caras incidentes.
Las masas de las parejas de cancelación, los pesos del borde y los flujos pueden depender de cualquier manera de los pesos de los puntos.
No se les exige una fórmula, ni siquiera continuidad.
Tampoco se fija el dibujo geométrico.

Para un vector individual sin coincidencias entre masas de rectas y pesos de puntos, FC permite siempre hacer este marcado cuando se dispone de un certificado.
En efecto en su identidad de perfiles se pueden cancelar cara con arista, salvo las cantidades netas.
Si por coincidencias numéricas faltan tanto una cara prescrita como una arista prescrita del mismo peso, ese marcado podría faltar en el disco dado.
Para evitar esa salvedad se puede trabajar con pesos para los cuales ninguna masa de recta iguala un peso de punto.
Esta es la única situación que necesitaremos para extraer plantillas de discos no marcados.

Decimos que $p$ es **accesible** si la misma plantilla admite una sucesión con $a_p/n\to1$.
La sucesión puede ser distinta para cada $p$.
La plantilla es universal si admite todos los pesos.

## 2. El criterio de los árboles

Para una geometría simple de rango tres, pedimos un grafo dibujado sin cruces dentro de un disco.

- Sus vértices interiores son las rectas, uno por recta.
- Para cada punto $p$ hay un árbol $T_p$ sobre los vértices de las rectas por $p$, sin usar otros vértices.
  El grafo interior es la unión de esos árboles.
- En cada uno de los tres arcos consecutivos del borde hay una salida por $p$.
  Es una arista desde un vértice de $T_p$ hasta un punto del interior relativo de ese arco.
  Todas las salidas tienen extremos de borde distintos y no se cortan, salvo posibles extremos interiores comunes.

**Teorema candidato a mano.**

1. Si todos los puntos son accesibles en una plantilla, existe el grafo de árboles.
   Más generalmente, si $S\subseteq E$ consta de puntos accesibles de una misma plantilla y tiene rango tres, existe el grafo para la restricción a $S$.
2. Si existe el grafo para $N$, existe una plantilla universal para $N$ sin parejas de cancelación.

En particular, permitir cancelaciones y elegir sus masas para cada vector no amplía la clase de geometrías que admiten **una sola plantilla universal**.
La nueva plantilla que da la segunda parte puede usar otro disco.

## 3. De los cortes a los árboles

**Una desigualdad adicional.**
Para un conjunto no vacío $U$ de caras use $D(U)$ de FC, la suma de los pesos de las aristas internas con ambas caras en $U$.
Toda solución cumple
$$
                      D(U)\le\sum_{F\in U}M_F-\max_{F\in U}M_F.          \tag{1}
$$
En efecto tome el dibujo plano de FC, §§2–4.
Ponga $\lambda(\Delta X,\Delta Y)=\max(0,-\Delta X,\Delta Y)$.
En el recorrido antihorario de cada cara la suma de $\lambda$ sobre los desplazamientos es su masa.
En dos desplazamientos opuestos de una arista interna se obtiene en total el peso de la arista.
Por tanto $\sum_U M_F-D(U)$ es la suma de $\lambda$ en el contorno orientado que queda al cancelar las aristas comunes.

Este contorno se descompone en ciclos simples dirigidos, pues en cada vértice coinciden el número de entradas y el de salidas.
Elija un punto interior de una cara $F\in U$.
Alrededor de él los números de vueltas de los ciclos suman uno, por cancelación en la suma de los contornos de las caras.
Algún ciclo simple positivo lo contiene y contiene toda la cara en su región cerrada, porque no cruza el interior de esa cara.

La suma de $\lambda$ en ese ciclo positivo domina la de su envolvente convexa en sentido antihorario.
En efecto, los vértices extremos de un polígono simple aparecen en el orden de su envolvente al recorrerlo con la misma orientación.
Dos arcos disjuntos con extremos alternados en el contorno convexo tendrían que cruzarse, y el sentido se fija por el interior a la izquierda en los extremos.
Al reemplazar cada arco por la cuerda correspondiente se usa la desigualdad triangular de $\lambda$, máximo de formas lineales.
Por FC, §4, la suma en la envolvente es
$$
                         \max(X+Y)-\min X-\min Y ,
$$
monótona por inclusión.
Por tanto alcanza al menos $M_F$.
Todos los demás términos son no negativos, lo que prueba (1) aun con huecos o varias componentes.

**Límites por punto.**
Fije una solución de referencia con pesos positivos.
En ella, cada cara de cancelación tiene masa estrictamente menor que las dos caras incidentes en su arista emparejada.
Desde cualquier cara se llega por esos pasos crecientes a una cara prescrita.
Este orden de comparación entre incidencias emparejadas se mantiene en cualquier otra solución.
En particular todas las masas internas son a lo sumo $n$.

Para cada $p\in S$ tome una sucesión de la definición de accesibilidad.
Divida todas las masas y pesos por $n$ y pase a una subsucesión donde todos convergen.
Para cada cara y arista tome como coordenada $p$ el límite correspondiente.
Son números entre cero y uno.
Las caras prescritas tienen valor uno exactamente en los puntos seleccionados de su recta.
Las aristas prescritas tienen valor uno únicamente en la coordenada de su punto, si está en $S$.
Las igualdades de cancelación se conservan.
La coordenada de una arista no supera la de ninguna cara incidente.

En el dual interior forme $G_p$ con las caras y aristas de coordenada $p$ igual a uno.
Tiene $f_p$ vértices y $f_p-1$ aristas de los datos prescritos, además de iguales cantidades de ambos por las cancelaciones.
Es un árbol.
En efecto para cualquier conjunto no vacío de sus vértices, (1) en el límite deja a lo sumo tantos arcos internos como vértices menos uno.
No hay ciclos y el conteo da conexidad.
Además no puede haber otra arista de coordenada $p$ positiva entre vértices de $G_p$, pues para el conjunto completo el árbol agota el presupuesto de (1).

No hay caras de coordenada $p$ estrictamente entre cero y uno.
Si las hubiera, elija entre ellas una de mayor masa en la solución de referencia.
Debe ser de cancelación.
Su arista emparejada tiene la misma coordenada fraccionaria.
Ambos extremos en el dual tienen una masa de referencia mayor y coordenada $p$ al menos tan grande como la fraccionaria.
Por la elección maximal deben ser vértices de $G_p$.
Esto da justamente la arista adicional imposible.
Tampoco puede haber aristas internas fraccionarias por las prescripciones y las cancelaciones.

Para cada arco del borde la suma de pesos normalizados vale uno también en el límite de $p$.
Elija una arista de ese arco con límite positivo.
Su cara incidente tiene coordenada $p$ positiva por el corte de una cara de FC, y por tanto pertenece a $G_p$.
Marque una salida de $G_p$ por ese lado.
Si varios puntos eligieron la misma arista, se permiten salidas contiguas distintas sobre ella.

**Contracción de los árboles.**
Llamamos soporte de una cara al conjunto de sus coordenadas uno.
En los pasos crecientes de la solución de referencia cada soporte se incluye en el siguiente, por la comparación débil en los límites.
Todo soporte está por tanto contenido en una recta original.

Para $p,q\in S$ distintos, $G_p\cap G_q$ tiene un vértice prescrito, el de la recta por $p,q$, y ninguna arista prescrita.
Las cancelaciones vuelven a contribuir por igual a ambos conteos.
Como es un subgrafo de un árbol, resulta conexo.
Para una recta $L$ con $|L\cap S|\ge2$ reúna los subárboles
$$
                    C_L=\bigcup_{\{p,q\}\subseteq L\cap S} (G_p\cap G_q).
$$
Todos contienen el vértice prescrito de $L$.
Los conjuntos $C_L$ son disjuntos en vértices, pues un soporte con dos puntos determina la única recta que lo puede contener.
La intersección con $G_p$ es vacía si $p\notin L$.
Si $p\in L\cap S$, es conexa.
En efecto, cada vértice de esa intersección pertenece a algún $G_p\cap G_q$ con $q\in L\cap S$ distinto de $p$, y estos subárboles llegan al vértice de $L$.

Dibuje en el disco la unión de los $G_p$ con las salidas marcadas.
Las aristas duales se trazan dentro de las dos caras correspondientes y la salida va hasta el borde por su propia cara.
Contraiga cada $C_L$ a un vértice, borrando los lazos resultantes.
Cada $G_p$ sigue siendo un árbol por la conexidad de las intersecciones que se contrajeron.
Los vértices restantes que no representan rectas tienen soporte de un solo punto.
Cada uno de ellos pertenece a un único árbol, en el cual se puede contraer una arista desde ese vértice hacia una recta.
Se conservan las salidas, cuyo extremo interior se mueve con cada contracción.
Repita hasta que solo queden los vértices de las rectas de la restricción.
Las contracciones se hacen en el interior del disco y conservan el dibujo plano y el orden circular de las salidas.
Resulta el grafo requerido.
Dos árboles distintos ya no tienen arista común porque solo comparten un vértice.
Por lo mismo el grafo interior es simple.

## 4. De los árboles a los cortes universales

Suponga que tenemos el grafo del §2 para $N$.
Agregue un único vértice exterior $*$ uniendo a él todas las salidas, conservando su orden circular.
Se obtiene un grafo plano, posiblemente con aristas paralelas hacia $*$.
Al borrar $*$ el grafo es conexo.
En efecto se puede pasar de cualquier recta a cualquier otra usando árboles de puntos de ambas y la recta que une esos puntos.
Al borrar una recta $L$, cualquier otra recta tiene un punto fuera de $L$ y por su árbol llega a $*$ sin pasar por $L$.
Por tanto el grafo es biconexo.

Hay además al menos tres aristas en todo corte no trivial.
Tome el lado sin $*$ del corte.
Por cada punto de la unión de sus rectas debe salir al menos una arista, por el camino hasta $*$.
Solo queda el caso de una recta de dos puntos sola.
Para verlo, observe que para cada $p$, el subárbol mínimo de $T_p$ con sus tres salidas que conecta los tres extremos del borde pasa por **todas** las rectas de $p$.
En efecto para $q\ne p$ los dos subárboles mínimos deben cortarse.
Uno divide el disco en tres regiones, cada una en contacto con solo dos de los tres arcos abiertos marcados del borde.
El otro toca los tres arcos, así que no cabe en una sola región.
El único vértice común posible es la recta por $p,q$.
En consecuencia cada recta usa al menos dos aristas de cada uno de sus puntos, contando las salidas, y una recta de dos puntos tiene grado al menos cuatro.

Tome el dual plano en la esfera y declare exterior la cara de $*$.
Esto da un disco como el de FC.
En detalle, en un grafo plano biconexo cada cara se encuentra a lo sumo una vez en cada vértice, pues dos sectores de la misma cara separarían el grafo al quitar el vértice.
Así las caras duales, incluida la del borde, tienen contornos simples.
Por la cota de los cortes tampoco hay lazos ni pares de aristas paralelas en el dual.
Las aristas del borde conservan la partición en tres arcos de las salidas, invirtiendo el orden si hace falta.

Asigne a la cara dual de $L$ su masa $w_L$, a las aristas de $T_p$ el peso $a_p$ y a las de las salidas de $p$ ese mismo peso.
Las aristas internas tienen pesos estrictamente menores que los de sus caras.
Cada arco suma $n$ y los conteos dan el perfil de FC sin cancelaciones.
Para un conjunto $U$ de rectas, sea $c_p(U)$ el número de componentes del bosque inducido en $T_p$ sobre las rectas de $U$ por $p$, contando cero si es vacío.
Entonces
$$
                   \sum_{L\in U} w_L-D(U)=\sum_p a_p c_p(U).
$$
Cada salida de un arco fijo que corresponde a $U$ cobra el peso de un punto con al menos una componente.
Como hay una sola salida por punto en ese arco, se cumple el corte de FC.
Esto da la plantilla universal y termina la equivalencia. $\square$

## 5. Las restricciones y los planos proyectivos

Sea $S$ de rango tres accesible en una plantilla, esto es, todos sus puntos son accesibles.
Sea $v$ el número de rectas de la restricción y $e=\sum_{p\in S}(f_p(S)-1)$, con $f_p(S)$ el número de rectas por $p$ en la restricción.
Sea $\rho$ la menor cantidad de rectas de la restricción cuya unión cubre $S$.

**Corolario candidato a mano.**
Se cumple
$$
                                 e\le 3(v-\rho).                         \tag{2}
$$

En efecto dibuje el grafo interior del §2, simple y conexo.
Sean $b$ los pasos de su caminata de cara exterior, contando repeticiones.
Las caras acotadas tienen largo al menos tres.
Por Euler,
$$
                         2e\ge b+3(e-v+1),\qquad b\le3v-3-e .
$$
Las salidas se encuentran en las esquinas de la caminata exterior en el orden de sus extremos del borde.
Esto se ve recorriendo el contorno de un entorno del grafo y prolongando las salidas desde ese contorno, sin cruces.
Puede haber varias salidas en la misma esquina.
Las tres separaciones entre arcos dividen la caminata en tres intervalos cerrados con a lo sumo $b+3$ visitas en total, incluyendo los dos extremos de cada tramo, o una sola visita si el tramo no mueve ningún paso.
En cada tramo aparecen al menos $\rho$ vértices distintos porque sus salidas tocan árboles de todos los puntos.
Así $3\rho\le b+3$, lo que da (2). $\square$

**Ejemplo.** En el plano de Fano se tiene $v=7$, $e=14$, $\rho=3$.
Dos rectas no bastan y tres por un punto sí.
Resultaría $14\le12$.
No hay una plantilla universal ni siquiera con cancelaciones arbitrarias.

**Cantidad de plantillas.**
Sea un plano proyectivo de orden $q\ge2$ y escriba $V=q^2+q+1$.
Una plantilla tiene a lo sumo $3q+2$ puntos accesibles.
En efecto, si su cantidad $k$ supera $q+1$, forman una restricción de rango tres.
Si $v_1$ rectas originales tienen exactamente un punto seleccionado, por incidencias
$$
                 e=qk-v_1,\qquad v\le V-v_1,\qquad
                 \rho\ge \left\lceil\frac{k}{q+1}\right\rceil .
$$
La desigualdad (2) implica $qk\le 3V-2v_1-3\rho$.
Para $k\ge3(q+1)$ ya falla porque $qk\ge3V-3$.

Por consiguiente una familia de plantillas que admita todos los pesos tiene al menos
$$
                            \left\lceil\frac{V}{3q+2}\right\rceil         \tag{3}
$$
miembros.
Basta probarlo para una familia finita.
Para cada punto ponga en él un peso entero que tiende a infinito y en los demás peso uno.
Alguna misma plantilla sirve en una subsucesión, así que cada punto es accesible para alguna plantilla.
La cota se refiere a plantillas con los marcados del §1.
No cuenta discos sin esos marcados.
En particular no impide cambiar la construcción en función de los pesos.
Tampoco da una obstrucción a Stanley para un vector individual.

**Datos afines.**
Si un disco fijo da una solución para todos los pesos y las masas de las caras y aristas internas son formas afines fijas en los pesos de puntos, entonces existe una plantilla universal.
No hace falta que se hayan fijado los marcados de antemano.
En efecto para los vectores sin coincidencias entre rectas y puntos hay algún marcado y solo hay un número finito de ellos.
Si ninguno satisficiera sus igualdades idénticamente, de cada marcado elegiríamos una igualdad con diferencia afín no nula como polinomio.
El producto de esas diferencias y de todas las diferencias entre recta y punto sería no nulo, pero se anularía en todos los vectores de enteros positivos.
Esto es imposible por inducción en el número de variables.
Un marcado con identidades sirve en todo el dominio.
Por tanto en el plano de Fano también queda descartada esta variante afín.

## 6. Controles

[Programa](control_obstruccion_de_arboles.py), [registro](obstruccion_de_arboles.log) y [revisión independiente](REVISION_OBSTRUCCION_DE_ARBOLES.md).
Se usó Python 3.12 con NetworkX 3.7.
Son datos de control de los argumentos a mano.

- En un límite de una coordenada se ensayaron dos a cinco vértices positivos de masas uno o medio, agrupando primero los enteros.
  Se enumeraron aristas de grafo simple con pesos cero, medio y uno, sin superar las masas incidentes, con los balances de cancelación para esos pesos.
  De 800 perfiles, 468 cumplen (1) en cada subconjunto.
  En todos ellos las aristas de peso uno forman el árbol exigido en los vértices de masa uno.
  Cuando hay vértices de masa media, la arista que pediría el máximo de referencia nunca está disponible.
- Se probaron los árboles y las salidas para las geometrías uniformes y para una recta con un punto exterior, de tres a 16 puntos.
  En las uniformes, las parejas por cada punto se ordenaron por su otro extremo.
  Para la recta con un punto exterior, las parejas por el exterior se pusieron en camino.
  El programa verifica planaridad añadiendo una rueda en las salidas ordenadas y comprueba biconexidad al reunirlas en un vértice.
  Para grafos de hasta 15 rectas se verificaron los tres cortes y (1) en todos los subconjuntos no vacíos, con pesos potencias de dos.
  Fueron 99.375 subconjuntos.
- Se probaron todas las restricciones de rango tres de los planos de órdenes dos y tres, calculando los números de cobertura por recurrencia.
  La condición (2) descarta solo el conjunto completo en el primero.
  En el segundo descarta 378 conjuntos y el mayor tamaño que no descarta es nueve.
  El cumplimiento de (2) no certifica existencia de árboles.
