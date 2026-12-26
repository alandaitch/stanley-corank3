# Revisión de Teselación unitaria y cotas con solapes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos lecturas y control independiente

Conforme con [Teselación unitaria](TESELACION_UNITARIA.md), §§1–6.
En la necesidad, el coeficiente de grado $n-2$ da característica de Euler uno.
El argumento que excluye ciclos en el dual conserva una coordenada estrictamente superior mediante descensos en otra dirección.
En la suficiencia, dos huecos vecinos tienen un sucesor común en el grado de la teselación, de modo que no pueden proceder de piezas distintas.
La conectividad de cada triángulo discreto y la recuperación de sus mínimos por divisibilidad dan el perfil multigraduado.
La cuenta de árboles también justifica la pérdida de a lo sumo una componente por cada arista contada en la cota de empaquetamiento.

Verifiqué la observación de los dos primeros niveles del borde para rectas de tamaños variables.
En el §5 comprobé el argumento de las esquinas, la exclusión de la igualdad con $n\ge8$ y el redondeo por congruencia.
La mayor clase de la coloración da la igualdad para el problema de empaquetamiento.

Escribí y ejecuté [mi control](revision_teselacion_unitaria/ensayo.py) antes de consultar el programa del autor.
Usa la construcción de redes de los programas de Flujos de caras y Redes oblicuas, con NetworkX 3.7.
Desde el directorio de esta nota se ejecuta con `PYTHONPATH=. python3 -B revision_teselacion_unitaria/ensayo.py`.
Recorre todas las colecciones de piezas de masa al menos tres, menor que $n$, disjuntas y con tamaños variables hasta $n=7$.
El resto se rellena con piezas de masa dos.
En cada una de las 823 teselaciones comprueba sitios, ausencias, pesos y etiquetas de las caras.
A la inversa, para todos los conjuntos no vacíos de sitios de $3\le n\le6$ examina el dual después de suprimir igualdades y comprueba el árbol en cada grado $n-2$ y la separación de piezas en componentes distintas.
Resultan 16.020 árboles sobre 1.094 discos.
Un cálculo de conjuntos independientes por exclusión o inclusión de un vértice en el grafo de vecinos verifica el mínimo de puntos libres para las ternas de $n=6$ a $19$.
Reproduje [mi registro](revision_teselacion_unitaria/ensayo.log) y el del autor sin diferencias.

## 2. Refuerzo de la revisión para rectas de tamaños dos y tres

Usamos [Flujos de caras](FLUJOS_DE_CARAS.md), abreviado FC, y $T_j$ entero como en Teselación unitaria.
Suponga $n\ge6$, con $t$ rectas de tamaño tres y $A=\binom n2-3t$ rectas ordinarias.
El número de cancelaciones en cualquier disco estricto de FC para este perfil es exactamente el de aristas internas de peso dos.
En efecto, la masa máxima de las caras no se puede cancelar por la desigualdad estricta y por tanto no supera tres.

**Reducción exacta.**
Los posibles números $c$ de cancelaciones son precisamente los obtenidos así.

- Elija $t$ orígenes distintos $B\subseteq T_{n-3}$ sin ninguna terna $v+T_1$ contenida en $B$, con $v\in T_{n-4}$.
- Coloque $b+T_1$ por cada $b\in B$ en $T_{n-2}$, ahora admitiendo solapes.
  El coste $c$ es la suma, en cada punto cubierto, del número de piezas que lo cubren menos uno.

En particular, si $H$ es el número de puntos sin cubrir,
$$
             H=A+c.                                                     \tag{1}
$$

Para la necesidad, las caras de masa tres tienen etiquetas de grado $n-3$ y hay exactamente $t$.
No hay aristas internas de ese grado de etiqueta.
Por el numerador multigraduado de Teselación unitaria, §2, esas etiquetas son distintas y son exactamente los huecos en ese grado.
No hay huecos en grado $n-4$, por lo que queda excluida toda terna $v+T_1$ de huecos.
En grado $n-2$, un punto cubierto por $k\ge1$ piezas conserva en el árbol del §2 por lo menos esas $k$ caras.
No puede conservar una cara de masa dos porque ésta sería un vértice aislado del árbol, al tener todas sus aristas internas de peso uno.
Por tanto el árbol tiene $k-1$ aristas de peso dos.
Un punto sin cubrir conserva una sola cara de masa dos.
Cada arista de peso dos se cuenta en un solo árbol, el de su propia etiqueta.
Así resulta el coste indicado.

Para la suficiencia tome como sitios $w+\mathbf1$ con $w\in T_{n-3}\setminus B$.
La condición de las ternas excluidas asegura que no falte ningún monomio de grado $n-4$ ni por debajo.
En particular hay sitios.
El ideal puro generado tiene el perfil de la geometría, pues solo se quitan $t$ monomios en el último grado respecto del simplex completo, según la fórmula de los tamaños de las rectas en FC.
Más explícitamente, los términos de rectas en el numerador ordinario empiezan en grado $n-3$ con coeficiente $-t$ y todos los demás términos no constantes tienen grado mayor.
Se obtiene el disco estricto por FC, §5.
Su coste es el indicado por la necesidad ya demostrada.

## 3. Cotas inferiores

**Proposición candidata a mano.** En el caso del §2,
$$
                   2c\ge n-4-A,\qquad 5c\ge3(n-6-A).                 \tag{2}
$$

**Prueba.**
Repita las dos filas del §5 de Teselación unitaria, con $a_i$ piezas que empiezan en la fila $i$, $H_i$ puntos descubiertos y $c_i$ coste de solapes en esa fila.
Escriba $r$ para el número de extremos descubiertos de la fila cero.
Ahora
$$
 2a_0+H_0-c_0=n-1,\qquad 2a_1+a_0+H_1-c_1=n-2,
 \qquad                 a_1\le H_0-r+c_1 .                              \tag{3}
$$

Para la desigualdad, marque en la fila uno las posiciones cubiertas desde la fila cero.
Son distintas.
Al colocar las parejas de la fila uno descarte toda pareja que toque una marca o una pareja ya retenida.
Hay a lo sumo $c_1$ descartes porque cada una de esas adiciones incrementa el coste al menos en uno al colocar todas en ese mismo orden.
Las retenidas caben disjuntas en los huecos entre marcas.
Si dos inicios consecutivos de la fila cero distan $d$, entre sus marcas caben $\lfloor(d-1)/2\rfloor$ parejas, a lo sumo los $\max(0,d-2)$ sitios sin cubrir entre las dos parejas de la fila cero.
Esto incluye $d=1$.
En un hueco extremo de longitud $g>0$ caben $\lfloor g/2\rfloor\le g-1$.
Si no hay marcas, caben $\lfloor(n-2)/2\rfloor\le n-3$ parejas.
Esto prueba (3).

Sustituyendo y sumando para los tres lados, con $R$ esquinas descubiertas, resulta
$$
         3(n-3)+8R\le\sum_{\text{lados}}(3H_0+2H_1+c_0+2c_1).          \tag{4}
$$
Cada punto descubierto aporta a lo sumo tres y cada unidad de coste aporta a lo sumo dos, salvo cerca de las esquinas.
Como $n\ge6$, las tres vecindades formadas por dos coordenadas en $\{0,1\}$ son disjuntas.
En una vecindad, en orden $(0,0),(0,1),(1,0),(1,1)$, los excesos positivos posibles sobre tres por punto descubierto son $3,2,2,1$.
Sobre dos por unidad de coste los excesos son $0,1,1,2$.
Sobre tres por unidad de coste son $0,0,0,1$.

Si la esquina está cubierta, también lo están sus dos vecinos.
A lo sumo uno de éstos tiene solape porque los orígenes de los tres puntos formarían una terna excluida en $B$.
Por ello $(1,1)$ tiene a lo sumo una unidad de coste.
El exceso en la vecindad es a lo sumo tres usando dos por unidad de coste, o uno usando tres.

Si la esquina está descubierta, sus dos vecinos no tienen solapes.
Si ambos están descubiertos, $(1,1)$ tampoco tiene solape.
Si uno está cubierto, $(1,1)$ tiene a lo sumo una unidad de coste y si ambos lo están tiene a lo sumo dos.
En cualquiera de los tres casos el exceso es a lo sumo ocho con ambas convenciones.

Por tanto el lado derecho de (4) está acotado a la vez por
$$
        3H+2c+3(3-R)+8R,\qquad 3H+3c+(3-R)+8R.
$$
Aplicando (1) se obtiene (2). $\square$

## 4. Construcciones por colores

Para $n\ge8$ sea $\mu=\lceil\binom{n-1}2/3\rceil$.
En $t\le\mu$ no hacen falta solapes por Teselación unitaria.
Si $s=t-\mu>0$, hay certificados con exactamente el siguiente coste
$$
   c=\begin{cases}
      2s-\min(2,s),& 3\nmid n,\\
      2(s+1)-\min(3,s+1),& 3\mid n .
   \end{cases}                                                        \tag{5}
$$

**Prueba.**
En $T_m$ con $m=n-3$ tome colores $x-y$ módulo tres.
Si $3\nmid n$, las clases son equinumerosas por permutación cíclica de coordenadas.
Si $3\mid n$, la clase cero tiene $\mu$ elementos y las otras $\mu-1$ cada una.
En efecto para $m=3k$ la clase cero equivale a las tres coordenadas congruentes, de modo que tiene $\binom{k+2}2+\binom{k+1}2+\binom k2$ elementos.
Las otras dos clases son simétricas.

Partiendo de una clase completa, cada origen de otro color aporta al coste, por su cruce con la clase inicial, la cantidad de sus coordenadas positivas.
En efecto, entre los predecesores posibles de cada punto $b+e_i$ hay uno por color antes de imponer la no negatividad.
El de la clase inicial es $b+e_i-e_j$ con $j\ne i$ determinado por los colores.
Al variar $i$, los tres valores de $j$ son distintos.
El predecesor existe si y solo si $b_j>0$.
En particular una esquina cuesta uno y un punto del borde sin ser esquina cuesta dos.
Se suman exactamente esos costes al añadir orígenes no vecinos entre sí.

Para $3\nmid n$ empiece por la clase cero y agregue $s$ orígenes.
Primero las dos esquinas que faltan, o solo una de ellas si $s=1$.
Luego tome puntos de color uno en el interior relativo del lado opuesto a la esquina de color dos.
No son vecinos de ella.
Para $3\mid n$ empiece por la clase uno y agregue $s+1$ orígenes de color cero.
Use primero las esquinas y luego el interior relativo de un lado cualquiera.
En ambos casos hay suficientes puntos porque $s\le\lfloor(n-1)/3\rfloor$ y en el interior relativo de un lado hay al menos $\lfloor(n-4)/3\rfloor$ puntos del color pedido.
Los agregados son mutuamente no vecinos.
Así no se forma ninguna terna excluida, pues sus tres puntos serían vecinos de dos en dos y la clase inicial solo puede contener uno.
La cuenta de costes da (5). $\square$

## 5. Control del refuerzo

[Segundo programa](revision_teselacion_unitaria/solapes.py) y [registro](revision_teselacion_unitaria/solapes.log).
Para las primeras dos filas se ensayaron todas las elecciones de orígenes en $6\le n\le13$, incluso sin prohibir las ternas ascendentes.
El cálculo del coste mínimo por (1) hace un barrido por filas de orígenes, reteniendo por máscara final los pares alcanzables de cantidad de orígenes y coste.
Si $y$ es la fila previa y $x$ la actual, la condición prohibida es que dos bits consecutivos en $y$ empiecen donde $x$ tiene un bit.
El coste nuevo es el de los solapes entre las parejas de $x$, más la cantidad de posiciones que éstas cubren sobre bits presentes en $y$.
El último nivel lleva máscara vacía.
Así se obtienen mínimos para todos los tamaños de familia $t\le\binom n2/3$ de $n=6$ a $15$.
No se exige que todos los perfiles provengan de geometrías.

En este rango de prueba se verifican las dos desigualdades (2) y, para $n\ge8$, la construcción (5) da siempre el mínimo.
Para sistemas de Steiner de ternas sobre $7,9,13,15$ puntos el cálculo da respectivamente $2,3,6,7$ cancelaciones mínimas.
La construcción se comprobó además contando uniones y verificando la condición de ternas excluidas para 1.022 perfiles con $8\le n\le80$.
No se ha probado que (5) sea mínima en general.
