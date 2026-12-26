# Teselación unitaria y número de cancelaciones

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio para discos sin cancelaciones

Use una matroide simple de rango tres sobre $n$ puntos de peso uno.
Sean $\mathcal L$ sus rectas, $m_L=|L|$ y $f_p$ el número de rectas por $p$.
Aquí escribimos
$$
            T_j=\{a\in\mathbb Z^3_{\ge0}:|a|=j\},
            \qquad T_j=\varnothing\quad(j<0).
$$
La notación en esta nota siempre designa puntos enteros.
Dos puntos de un mismo nivel son vecinos si difieren en $e_i-e_j$ con $i\ne j$.

Usamos [Flujos de caras](FLUJOS_DE_CARAS.md), abreviado FC.
En toda solución estricta de FC cada cara tiene masa al menos dos.
En efecto, toca una arista interna, o es la cara única de masa $n$.
El perfil exige entonces exactamente $\sum_p(f_p-1)$ aristas internas de peso uno.
Por encima de uno exige una cara de masa $m_L$ por cada recta $L$.
Las caras restantes forman parejas con las aristas internas de peso al menos dos.
Cada pareja tiene masa común $d$ y se llama cancelación.
En particular, no hay cancelaciones si y solo si todas las aristas internas pesan uno.

**Teorema candidato a mano.**
Son equivalentes las condiciones siguientes.

1. Existe una solución estricta de FC sin cancelaciones.
2. Existe una partición disjunta
$$
                T_{n-2}=\bigsqcup_{L\in\mathcal L}
                            \big(b_L+T_{m_L-2}\big),
                \qquad b_L\in T_{n-m_L}.                              \tag{1}
$$

Las rectas ordinarias dan piezas de un solo punto.
Así basta empaquetar las piezas de las rectas de al menos tres puntos.
El resto se llena automáticamente porque $\sum_L\binom{m_L}{2}=\binom n2$.
El criterio concerniente a las cancelaciones no es necesario para la conjetura de Stanley.

## 2. Necesidad y árboles en grado $n-2$

Considere una solución de FC, permitiendo cancelaciones.
Tome su dibujo de [Redes oblicuas](REDES_OBLICUAS.md).
Denote por $b(F),b(e)$ los mínimos coordenados de las caras y aristas internas.
Tienen grados $n-M_F$ y $n-d_e$ respectivamente.
Sean $S$ los sitios interiores y $\Gamma$ el ideal de divisores de $X^{v-\mathbf1}$, $v\in S$.
Aquí $\mathbf1=(1,1,1)$.

Fije $u\in T_{n-2}$.
En el grafo dual conserve las caras con $b(F)\le u$.
Conserve las aristas internas con $b(e)\le u$, que tienen ambas caras conservadas.
Por Redes oblicuas, §4, se cumple
$$
       H_\Gamma(X)=
       \frac{1-\sum_F X^{b(F)}+\sum_e X^{b(e)}-\sum_{v\in S} X^v}
            {(1-X_1)(1-X_2)(1-X_3)}.
$$
En grado $n-2$ el ideal es vacío.
El coeficiente de $X^u$ muestra que hay una cara conservada más que aristas conservadas.

**Lema.** El grafo conservado es un árbol.

Basta descartar ciclos.
En cada vértice interior $v$ del dibujo hay algún $i$ con $v_i>u_i$.
Elija $j\ne i$.
Los descensos por $j$ llegan al borde sin bajar la coordenada $i$.
En toda arista de ese recorrido se mantiene $b(e)_i>u_i$.
Así hay camino al borde sin usar aristas cuyo dual se haya conservado.
Un ciclo simple de aristas duales conservadas separaría algún vértice interior del borde.
En efecto, dibuje el ciclo dentro del disco cruzando solo las aristas correspondientes.
Cada arista cruzada tendría un extremo a cada lado del ciclo.
Esto da la contradicción. $\square$

Si no hay cancelaciones, todas las aristas internas tienen etiqueta de grado $n-1$.
Queda una sola cara para cada $u$.
Los $u$ que conservan una misma cara $F$ forman $b(F)+T_{M_F-2}$.
Esto prueba (1).

## 3. Suficiencia mediante los huecos

Dada (1), llame huecos en $T_{n-3}$ a los puntos de
$$
                         \bigcup_L \big(b_L+T_{m_L-3}\big).             \tag{2}
$$
Dos huecos iguales o vecinos necesariamente vienen de la misma pieza.
En efecto, los dos admiten una cota superior común de grado $n-2$.
Esta cota pertenece a las dos piezas de (1).
Las componentes de huecos por vecindad son exactamente los triángulos no vacíos de (2).
Cada triángulo es conexo porque se puede transferir una unidad entre coordenadas.

Use como sitios los $v=w+\mathbf1$ para todos los puntos restantes $w\in T_{n-3}$.
Su cantidad es
$$
       \binom{n-1}{2}-\sum_L\binom{m_L-1}{2}
        = \sum_L(m_L-1)-(n-1)>0 .
$$
Las rectas por cualquier punto ya suman $n-1$ en esa última suma.
Por rango tres existe además una recta que evita ese punto.

**Descensos.**
En cada eje $i$, cada sitio tiene un descenso de longitud uno.
Si $v_i=1$ sirve una salida al borde.
Si $v_i>1$, considere los dos candidatos $v-e_i+e_j$ con $j\ne i$.
Si ambos faltasen, los dos puntos $w-e_i+e_j$ serían huecos vecinos.
Pero entonces ambos dominarían el mismo $b_L$.
Su mínimo $w-e_i$ lo dominaría también y $w$ sería hueco.
Esto prueba la afirmación.

Use la red de Redes oblicuas, §5, eligiendo los vecinos más próximos.
Todas las aristas internas pesan uno por la afirmación anterior.
Suprima las igualdades internas por FC, §5.
Esto conserva los sitios y deja una solución estricta de los cortes.
Queda verificar el perfil de las caras.

**Perfil.**
Tome $u\ge0$ con $|u|\le n-2$.
El monomio $X^u$ falta en $\Gamma$ exactamente cuando domina algún $b_L$.
Para $|u|=n-2$ esto es (1).
Para grados menores, la ausencia significa que $u+T_{n-3-|u|}$ consiste enteramente en huecos.
Por conexidad tendría que estar dentro de un único triángulo de (2).
Tomar mínimos coordenados da $u\ge b_L$.
La vuelta es inmediata.
Además no puede dominar dos $b_L$ distintos, por (1).

De la serie multigraduada del §2 y las aristas de peso uno resulta
$$
             \sum_{F}\mathbf 1_{\{b(F)\le u\}}
                 =\sum_L\mathbf 1_{\{b_L\le u\}}
                        \qquad (|u|\le n-2).
$$
Por inducción en el grado, las listas de etiquetas coinciden con multiplicidades.
En efecto, para una etiqueta $u$ basta descontar las contribuciones de sus divisores propios.
Estas listas son completas porque cada cara tiene masa al menos dos.
Por el primer momento de Redes oblicuas el número de aristas internas es
$\sum_L m_L-n=\sum_p(f_p-1)$.
Esto completa el perfil exigido y prueba el teorema. $\square$

## 4. Cotas por empaquetamiento

Considere una solución estricta de FC cualquiera.
Escriba $c_d$ para el número de cancelaciones de masa $d\ge2$.

**Proposición candidata a mano.**
Para $3\le m\le n$ se pueden empaquetar en $T_{n-2}$ al menos
$$
                 \#\{L:m_L\ge m\}-\sum_{2\le d<m}c_d                    \tag{3}
$$
traslaciones disjuntas de $T_{m-2}$.

En el dual conserve todas las aristas internas de peso al menos dos.
Hay $\sum_d c_d$ aristas en este grafo.
Considere dos caras $F,G$ de distintas componentes.
Sus piezas $b(F)+T_{M_F-2}$ y $b(G)+T_{M_G-2}$ son disjuntas.
Si compartieran un punto $u$, el árbol del §2 las conectaría en el grafo.
En efecto, en ese árbol todas las aristas tienen peso al menos dos.

Hay $\#\{L:m_L\ge m\}+\sum_{d\ge m} c_d$ caras de masa al menos $m$.
Cada arista puede reducir en una a lo sumo las componentes que las contienen.
Quedan al menos tantas componentes como indica (3).
Elija una de esas caras grandes por componente.
Cada pieza elegida contiene una traslación de $T_{m-2}$.
Esto prueba la proposición. $\square$

**Secciones extremas.**
Si todas las rectas tienen tamaño al menos tres, no existe la teselación (1).
Esta generalización de la obstrucción uniforme surgió en la revisión independiente.
En efecto, sobre un lado de $T_{n-2}$ cada pieza aporta $m_L-1$ puntos o ninguno.
Se necesitan varias piezas porque $m_L<n$.
En la fila siguiente cada una de ellas cubre un punto menos.
Se pierde el mismo extremo en todas las piezas al numerar por otra coordenada.
Entre dos consecutivas queda un solo punto libre y no hay otros libres.
Las nuevas piezas necesitarían al menos dos puntos consecutivos.
Esto es imposible.
En particular, se requiere alguna cancelación en todo plano proyectivo de orden $q\ge2$.

## 5. Ternas y cancelaciones de masa dos

Sea $H$ el número de puntos sin cubrir al empaquetar traslaciones disjuntas de $T_1$
en $T_{n-2}$.
Demostraremos
$$
          H\ge n-4\quad(n\ge6),\qquad H\ge n-3\quad(n\ge8).           \tag{4}
$$
En particular, si todas las rectas tienen tamaño tres, por (3) resulta
$$
           c_2\ge \left\lceil\frac{n-3}{3}\right\rceil\quad (n\ge8).
$$
Para Fano la cota da $c_2\ge1$ usando $n-4$.
En general ponga
$$
             A=\binom n2-3\#\{L:m_L\ge3\}.
$$
Para $n\ge8$ vale $3c_2\ge n-3-A$.
En efecto, por (3) hay un empaquetamiento con $H\le A+3c_2$.
Este argumento permite rectas de más de tres puntos.

**Dos filas.**
Fije una coordenada.
Considere sus filas cero y uno, de tamaños $n-1$ y $n-2$ respectivamente.
Las posiciones de cada fila se numeran desde cero por otra coordenada.
Cada pieza que empieza en la fila cero ocupa allí dos posiciones consecutivas $x,x+1$.
Ocupa también la posición $x$ de la fila uno.
Sean $a_0,a_1$ las cantidades de piezas que empiezan en esas filas.
Sean $h_0,h_1$ los respectivos números de puntos sin cubrir.
Se cumple
$$
             2a_0+h_0=n-1,\qquad 2a_1+a_0+h_1=n-2 .
$$
Llame $r$ a la cantidad de extremos de la fila cero sin cubrir.
Entonces
$$
                       a_1\le h_0-r .                                  \tag{5}
$$

En efecto, si $a_0=0$ se tiene $a_1\le\lfloor(n-2)/2\rfloor\le n-3$.
En otro caso observe los huecos entre las parejas de la fila cero.
Un hueco interno de $g$ puntos deja $g+1$ posiciones consecutivas en la fila uno.
Caben a lo sumo $\lfloor(g+1)/2\rfloor\le g$ inicios de piezas.
Cada hueco extremo no vacío de longitud $g$ deja exactamente $g$ posiciones.
Admite a lo sumo $\lfloor g/2\rfloor\le g-1$ inicios.
Esto demuestra (5).

**Tres lados.**
De (5) se obtiene
$$
             3h_0+2h_1=n-3+4(h_0-a_1)\ge n-3+4r .
$$
Sume para las tres coordenadas.
Sea $R$ la cantidad de esquinas sin cubrir.
La suma de los $r$ es $2R$.
Cada punto sin cubrir aporta a lo sumo tres, salvo cerca de las esquinas.
En efecto, solo se excede tres si dos coordenadas están en $\{0,1\}$.
Estas vecindades son disjuntas porque $n-2\ge4$.

En cada vecindad los excesos posibles sobre tres son $3,2,2,1$.
Corresponden a las posiciones $(0,0),(0,1),(1,0),(1,1)$ de las dos coordenadas pequeñas.
Si la esquina está cubierta, su pieza cubre también $(0,1)$ y $(1,0)$.
Así el exceso allí es a lo sumo uno.
Si está descubierta el exceso es a lo sumo ocho.
Luego
$$
             3(n-3)+8R\le 3H+8R+(3-R).
$$
Se deduce $3H\ge3(n-4)+R$.

**Exclusión de igualdad para $n\ge8$.**
Suponga $H=n-4$.
Se tendría $R=0$ e igualdad en cada comparación.
En cada esquina la posición $(1,1)$ estaría descubierta.
Ningún otro punto de la fila uno podría faltar.
En efecto, fuera de las vecindades un punto de esa fila aporta solo dos.
Tampoco podría faltar ningún punto cuyas tres coordenadas fueran al menos dos.

Para una fila cero, (5) da ahora $a_1=h_0$.
Como $h_1=2$, resulta $3h_0=n-7$, luego hay un hueco al menos.
Las parejas de la fila cero empiezan en $0$ y después en $2$.
En efecto, el hueco interno tras la primera pareja debe ser cero.
Para alcanzar igualdad en (5), cada hueco interno mide cero o uno.
Con primer hueco de longitud uno, la fila uno ocuparía la posición $1$.
Pero $(1,1)$ está descubierto.

En la fila uno, la posición $2$ está cubierta desde la fila cero.
La posición $3$ debe estar cubierta.
Aquí $n\ge10$ porque $3h_0=n-7>0$.
No puede cubrirse desde la fila cero porque en ella hay pareja en $2,3$.
Por tanto empieza allí una pareja de la fila uno.
En la fila dos queda cubierta así la posición $3$.

Mire ahora la fila dos desde la misma esquina.
Su posición $1$ también está cubierta.
En efecto, en el lado perpendicular de coordenada cero empieza una pareja en $2$.
Esa pareja cubre la posición $(1,2)$.
La posición $(2,2)$ queda libre.
No puede recibir cobertura desde la fila uno porque allí $2$ ya estaba ocupado.
Tampoco cabe una pareja de la fila dos por tener ambos vecinos ocupados.
Pero sus tres coordenadas $2,2,n-6$ son al menos dos, contradicción.
Queda probada (4). $\square$

**Valor exacto del mínimo.**
Para $n\ge8$ la estimación anterior da el mínimo exacto de $H$.
Esta observación se obtuvo también en la revisión independiente.
Como $H\equiv\binom n2\bmod 3$, el mínimo es al menos
$$
                   H_*(n)=
           \begin{cases} n-3&3\mid n,\\ n-1&3\nmid n.\end{cases}
$$
Coloree los posibles orígenes $b\in T_{n-3}$ por $b_1-b_2$ módulo tres.
Dos piezas distintas que se intersecan tienen orígenes vecinos, luego de distinto color.
Una clase mayoritaria da un empaquetamiento con al menos $\lceil\binom{n-1}{2}/3\rceil$ piezas.
Sustituyendo en $H$ se obtiene $H\le H_*(n)$, como se quería.
El valor exacto corresponde al empaquetamiento, sin afirmar suficiencia de esa cantidad de cancelaciones.

## 6. Controles ilustrativos

Use el [programa](control_teselacion_unitaria.py) con Python 3.10 o posterior.
Consulte el [registro](teselacion_unitaria.log).
Las pruebas anteriores son a mano.

Se enumeraron los conjuntos no vacíos de sitios para $3\le n\le6$.
En cada conjunto se construyó la red de vecinos más próximos con desempate lexicográfico.
Se verificaron los árboles del §2 para cada $u$ de grado $n-2$.
Fueron 1 094 redes y 16 020 árboles.
Se compararon las redes de aristas internas unitarias con todas las teselaciones del §1.
Se omitieron piezas de masa $n$, pues eliminarían todos los sitios.
Las listas de mínimos coincidieron para las 115 teselaciones obtenidas.
No se exigió origen matroidal en ese recuento.

Por separado, se maximizaron los empaquetamientos del §5 en $3\le n\le18$.
Se guardaron las posibles filas de orígenes mediante máscaras de bits.
Se excluyeron vecinos en la misma fila y en filas consecutivas.
El programa retiene el máximo para cada máscara final.
Los resultados satisfacen (4) y dan tres puntos libres para $n=7$.

## 7. Verificación del refuerzo de la revisión

La [revisión independiente](REVISION_TESELACION_UNITARIA.md), §§2 a 5, considera solo parejas y ternas.
Leí ambas direcciones de su reducción a triángulos con solapes.
En el árbol del §2 una cara de masa dos solo puede aparecer sola.
Así, bajo $k$ ternas aparece un árbol con exactamente $k-1$ aristas de peso dos.
Las ternas prohibidas entre los orígenes equivalen a ausencias en grado $n-4$.
Verifiqué también las dos primeras filas, incluidas las cuatro posiciones por esquina.
Las dos convenciones de exceso dan las dos cotas indicadas.
La construcción por colores cuenta una colisión por coordenada positiva de cada origen añadido.
No hay colisiones entre añadidos.

Preparé [otro control](control_ternas_con_solapes.py) por celdas sucesivas, con su [registro](ternas_con_solapes.log).
Se recorren los posibles orígenes en orden de segunda coordenada y luego de primera.
Para cada origen decida si se incluye.
Basta guardar las decisiones anteriores que todavía afectan a vecinos futuros.
Cada inclusión incrementa el coste por cada punto de su pieza cubierto antes.
Para cada estado y cantidad de inclusiones, retenga solo el menor coste.
Así comprobé los mínimos de $6\le n\le15$.
También conté directamente 565 construcciones con solapes en $8\le n\le60$.
En segunda vuelta revisé el programa y reproduje ambos registros de solapes.
No quedan objeciones.
