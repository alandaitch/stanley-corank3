# Obstrucción a las esquinas máximas en planos proyectivos

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

**Teorema candidato a mano.**
Considere cualquier plano proyectivo finito de orden $q\ge3$.
Con pesos uno, ningún orden permite completar [Recorte por esquinas](RECORTE_ESQUINAS.md), §4.
La afirmación exige letras indivisibles y la regla de esquina máxima.
Por [Orden simultáneo](ORDEN_DE_PALABRAS.md), tampoco existen palabras admisibles con etiquetas débilmente crecientes.

La misma imposibilidad vale si las masas crecen estrictamente con la cardinalidad de los subconjuntos.
Es decir, $|S|<|T|$ implica $w(S)<w(T)$.
Esto incluye perturbaciones con representación única del total, como en [Rectángulos](RECTANGULOS_POR_RECTAS.md), §5.
Los pesos unitarios ya cumplen la condición de crecimiento entre cardinalidades distintas.

[Orden simultáneo](ORDEN_DE_PALABRAS.md), §5, permite otra regla basada solo en contactos.
El §5 de esta nota da una solución con esa regla para $\mathrm{PG}(2,3)$.
La obstrucción tampoco trata los recortes con división de letras.

## 2. Leer al revés

Suponga que existe una ejecución completa.
Léala al revés, partiendo de todas las verticales seguidas de todas las horizontales.
Escriba $i\to j$ si $H_i$ precede a $V_j$ en el estado actual.
Siempre $V_i$ precede a $H_i$, así que no hay lazos.
Los conjuntos de vecinos salientes están anidados por inclusión, leyendo de izquierda a derecha.
Lo mismo vale para los entrantes.
En particular $i\to j\to h$ implica $i\to h$.

Al empezar, cada recta consta de un único bloque.
Cada paso divide un bloque $L$ de una recta en dos partes no vacías $P,Q$.
Acerque las letras del intercambio dentro de sus tramos.
El cambio inverso es
$$
                       V_Q H_P\longmapsto H_P V_Q.
$$
Agrega exactamente las aristas de $P\times Q$.
Ninguna arista desaparece.

Llame $X$ al conjunto de horizontales anteriores al intercambio.
Llame $Y$ al conjunto de verticales posteriores.
Son conjuntos de índices, disjuntos entre sí y de $L$ por $V_i$ anterior a $H_i$.
En efecto, para cada $i\in L$, su vertical está dentro o antes del intercambio.
Su horizontal está dentro o después.
Todos los vecinos entrantes previos de $i$ pertenecen a $X$.
Los salientes previos pertenecen a $Y$.
Además, antes del paso, cada $p\in P$ tiene exactamente $Y$ como vecinos salientes.
Cada $r\in Q$ tiene exactamente $X$ como vecinos entrantes.

La etiqueta nueva es $w(X)+w(Y)+w(L)$.
Por la regla de máximos, estas etiquetas no decrecen en el recorrido inverso.
Si las masas crecen con la cardinalidad, tampoco decrecen las cantidades
$$
                           e=|X|+|Y|+|L|.
$$
En adelante solo usaremos estas cantidades.

## 3. Hasta la primera pareja exterior

Ponga $k=q+1$.
El primer paso divide una recta $C$ de $k$ puntos en $A,B$.
Quedan agregadas todas las aristas de $A\times B$.
Hay $q^2$ puntos exteriores a $C$.
Cada recta distinta de $C$ tiene un único punto en $C$, llamado aquí su centro.
Sus otros $q$ puntos son exteriores.

Considere el primer paso que agrega una arista entre exteriores.
Debe existir porque al final se habrán agregado todas las parejas, con alguna orientación.
Fije el estado inmediatamente anterior.
Cualquier otra recta ya dividida, distinta de $C$, solo pudo dividirse una vez.
En su primera división tuvo que aislar al centro en uno de los dos lados.
Una división adicional ya habría unido dos exteriores mediante una arista.
En consecuencia, sus aristas presentes forman una estrella de $q$ exteriores con ese centro.
Un centro es saliente si envía una estrella, entrante si la recibe.

Para el paso elegido, ambas partes $P,Q$ contienen exteriores.
Por el §2, $X,Y\subseteq C$, pues todavía no hay aristas entre exteriores.
Cada punto de $X$ es un centro saliente y cada punto de $Y$ es entrante.
El bloque $L$ puede ser la propia recta intacta, de tamaño $k$.
En ese caso su centro no pertenece a $X\cup Y$.
También puede ser el bloque exterior restante de una estrella, de tamaño $q$.
En ambos casos
$$
                            e\le k+q.
$$

**Hay a lo sumo un centro saliente.**
En efecto, suponga que dos centros distintos envían estrellas.
Sus conjuntos de vecinos exteriores están anidados.
El menor contiene los $q$ exteriores de una recta por su centro.
Las $q$ rectas restantes por el otro centro cortan esa recta en exteriores distintos.
Por tanto el otro centro ya envió las $q$ estrellas.
Al agregar la última, su vecindario saliente exterior alcanzó tamaño $q^2$.
La cantidad del paso fue al menos $1+q^2$, contando también al propio centro.
Esto supera $k+q=2q+1$ porque $q\ge3$.
Contradice la monotonía de $e$.
Análogamente hay a lo sumo un centro entrante.
En particular
$$
                            |X|,\ |Y|\le1.
$$

## 4. Las dos posibilidades

Todo centro saliente pertenece a $A$.
Si perteneciera a $B$, cada punto de $A$ también enviaría alguna arista exterior por transitividad.
Sería un segundo centro saliente.
Análogamente todo centro entrante pertenece a $B$.

Un centro saliente ya tenía $|B|$ vecinos salientes en $C$ al enviar su primera estrella.
La cantidad de aquel paso fue al menos $k+|B|$.
Para un centro entrante la cota es $k+|A|$.

**Bloque exterior de una estrella.**
Aquí $|L|=q$ y por tanto $e\le q+2=k+1$.
Ya existe algún centro activo por la división previa de esa recta.
Su primera estrella exigió al menos $k+1$.
Debe haber igualdad, luego $|X|=|Y|=1$.
Así hay un centro saliente y uno entrante.
Las dos cotas anteriores fuerzan $|A|\le1$ y $|B|\le1$, imposible.

**Recta intacta.**
Aquí $|L|=k$ y $e\le k+2$.
Sea $c$ el centro de la recta.
Si $c\in A$, todas las aristas de $c$ hacia $B$ ya están presentes.
Por el §2, $B\subseteq Y$.
Luego $B$ consta de un solo centro entrante.
Su primera estrella exigió al menos $k+|A|=2k-1>k+2$, pues $k\ge4$.
Si $c\in B$, se obtiene igualmente $A\subseteq X$.
El único centro saliente de $A$ da la misma contradicción.
Esto termina la prueba.

## 5. Comparación con la regla local

Tome $\mathrm{PG}(2,3)$ con pesos uno.
Los puntos son ternas no nulas sobre el cuerpo ternario, módulo escala.
Normalice a uno la primera entrada no nula.
Las rectas se obtienen anulando un producto escalar con una terna no nula.
Use este orden de puntos.
$$
011,\ 112,\ 010,\ 100,\ 120,\ 110,\ 102,\ 012,\ 101,\ 121,\ 001,\ 122,\ 111.
$$
Use las columnas de Rectángulos, §2.
Desde abajo ordene los grupos por tamaño creciente, desempatando arbitrariamente.
Las alturas de los grupos sucesivos dan estas listas, sin los grupos vacíos.
$$
3333,\ 2333,\ 2233,\ 2223,\ 1133,\ 223,\ 1122,\ 1112,\ 112,\ 12,\ 11,\ 1.
$$
Cada columna tiene anchura uno.
Un contacto horizontal solo puede fallar frente a una pieza izquierda de altura tres.
Si empieza en $y$, la pieza derecha tendría que terminar a altura $y+1$.
En las listas indicadas ninguna columna siguiente tiene una suma parcial así.
Los contactos verticales siempre respetan el orden.
Esto comprueba la monotonía geométrica.
Por Orden simultáneo, §5, la colocación admite intercambios de letras indivisibles con prueba local.
Por el teorema anterior ninguna colocación admite la regla de máximo con letras indivisibles.

## 6. Control

El [programa](control_obstruccion_maximos.py) produce el [registro](obstruccion_maximos.log).
Estos controles no intervienen en la prueba.
Usé Python 3.12 con aserciones.
Para $\mathrm{PG}(2,3)$ recorrí los pasos inversos sin fijar un orden de los puntos.
El estado guarda los tramos de letras y los bloques que admiten división.
Cada intento elige un cambio de vertical a horizontal.
Si esos tramos tienen índices $V,H$, se exige $Q\subseteq V$ y $P\subseteq H$.
Se prueban todas las divisiones cuyo valor $e$ no baje respecto del anterior.
Esto incluye todo recorrido inverso posible.

Basta fijar la primera recta y dos primeras divisiones de tamaños $1+3$ y $2+2$.
La transposición del tablero intercambia ambos lados, invirtiendo la palabra e intercambiando horizontal y vertical.
Los cambios lineales de coordenadas permiten enviar cualquier pareja de puntos distintos a otra.
Basta extender representantes de esos puntos a una base.
Se transportan también sus rectas y, eligiendo el lado menor, las primeras divisiones indicadas.

| Tamaño de $P$ inicial | Paso 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 18 | 117 | 510 | 1602 | 3924 | 7344 | 8856 | 6480 |
| 2 | 1 | 16 | 152 | 720 | 2784 | 7008 | 15264 | 19008 | 19008 |

Son cuentas de prefijos con repeticiones de estados, sin podas adicionales.
Con la raíz vacía hay 92814 nodos.
Ningún recorrido alcanzó el décimo paso de los 39 necesarios.
El programa también verifica las listas y los contactos del §5.

## 7. Verificación del refuerzo ponderado

La [revisión independiente](REVISION_OBSTRUCCION_MAXIMOS.md), §2, demuestra una extensión candidata a mano.
Basta que el máximo peso sea estrictamente menor que el doble del mínimo.
Revisé en dos vueltas las cuentas de esa extensión.

Si coinciden dos centros salientes, se comparan $q(q-1)$ puntos con $q$.
La razón de pesos da contradicción incluso para $q=3$.
Los centros entrantes se tratan igual.
Para el primer paso exterior, tome $c\in A$ por simetría.
En el caso del bloque hijo, el centro $c$ tuvo que enviar la estrella.
Se cancela la masa de su recta en la comparación inicial.
Queda $w(B)\le w(Y)$ y $Y\subseteq B$, luego $B=Y$.
En el caso intacto ya valía $B\subseteq Y$ por el §4.

Así $B$ siempre es un centro entrante único.
Cada estrella recibida corta la recta del primer paso exterior en un punto exterior distinto.
Si recibió $r$ estrellas, se descuentan exactamente $r$ puntos exteriores comunes.
Con un centro adicional y $r\ge2$, quedan al menos $3q-4$ frente a $q-2$ como máximo.
Si $r=1$, ese centro adicional debió enviar al menos $q-1$ estrellas.
Quedan entonces al menos $(q-1)^2$ frente a dos como máximo.
Sin centro adicional quedan al menos $2(q-1)$ frente a $q-1$ como máximo.
Las comparaciones son estrictas bajo la hipótesis indicada.

Escribí el [control ponderado](control_refuerzo_maximos.py) antes de leer los programas de la revisión.
Su [registro](refuerzo_maximos.log) recorre las 182 primeras divisiones de $\mathrm{PG}(2,3)$ sin reducir por simetrías.
Numeré los representantes normalizados en orden lexicográfico desde cero.
Los pesos $13+i$ dieron 3082653 prefijos, incluidos 674656 de longitud nueve.
Los pesos alternados $100,199$ dieron 4200855 prefijos, incluidos 1004976 de longitud nueve.
La segunda elección reproduce los conteos de la revisión para cada longitud positiva.
Ambos totales incluyen el prefijo vacío.
En ningún caso apareció una pareja exterior.
Los datos son controles, sin intervenir en la prueba.
