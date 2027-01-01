# Inserción por triángulos vacíos en un conjunto de sitios

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Datos sin disco

Sea $Q$ una geometría de rango tres con pesos enteros positivos de suma $n$.
Fije un certificado del dual de su expansión, con sitios $S$ en el interior de
$$
              T_n=\{x\in\mathbb R^3_{\ge0}:|x|=n\}.
$$
Las barras suman coordenadas.
Los sitios son los exponentes de los maximales aumentados en uno en cada eje.
Llame puntos disponibles a los sitios y a todos los puntos enteros del borde.

Se agrega un punto de peso entero positivo $f$ sin crear paralelos.
Sean $g_1,\ldots,g_s$ las masas positivas de sus rayos en $Q$.
Así $s\ge2$ y $\sum g_l=n$.
Elija para cada índice $l$ una terna entera $b^l\ge0$ de suma $n-g_l$ y ponga
$$
                C_l=\{x\in T_n:x\ge b^l\}.
$$
Es un triángulo de masa $g_l$.

**Criterio candidato a mano.**
Bastan las tres condiciones siguientes para obtener un certificado después de la inserción, para cualquier $f$.

1. El interior relativo de cada triángulo está vacío de sitios.
   Es decir, no hay $v\in S$ con $v_i>b_i^l$ en las tres coordenadas.
2. Los triángulos forman una familia conexa por contactos en puntos disponibles.
3. La unión toca los tres lados de $T_n$.

En particular se pueden elegir triángulos a partir de monomios ausentes $X^{b^l}$ sin exigir que sean ausentes mínimos.
No hace falta partir de una partición ni elegir cómo se unen los sitios por segmentos.
El §2 da un ensayo equivalente por tres caminos.
El §3 reduce los contactos al caso sin empates.
Los §§4 y 5 usan [Redes oblicuas](REDES_OBLICUAS.md), [Flujos de caras](FLUJOS_DE_CARAS.md) e [Inserción por contactos](INSERCION_POR_CONTACTOS.md).
El problema de elegir el certificado inicial y garantizar un recorrido para masas arbitrarias sigue abierto.

## 2. El centro y los brazos

Una descripción equivalente de las tres condiciones permite elegir como centro un punto disponible $b$ o un triángulo $C$ de mínimos $b$ con interior vacío de sitios.
En el primer caso ponga $M=0$.
En el segundo $M$ es la masa del triángulo elegido y se lo retira de la lista de pasos.

En cada eje $i$ se parte de un punto disponible $v$ del centro con $v_i=b_i$.
Los pasos van de un punto disponible $v$ a otro $w$, hasta llegar a $x_i=0$.
En cada paso se toma una masa $g$ de la lista pendiente y se exige
$$
 \begin{aligned}
     w_i&=v_i-g,\qquad w_j\ge v_j\quad (j\ne i),\\
     &\text{no hay sitio estrictamente mayor que }v-g e_i
                   \text{ en las tres coordenadas}.                     \tag{1}
 \end{aligned}
$$
Se usan todas las masas una sola vez.
La descripción define los triángulos de los pasos por $b^l=v-g e_i$.
Los contactos y la condición de borde son inmediatos.

Para la otra dirección, tome el grafo bipartito de los triángulos y los puntos disponibles contenidos en ellos.
Para cada uno de los tres lados del borde elija un punto disponible contenido en la unión y en ese lado.
Existe por integridad de los mínimos.
Añada una hoja numerada por el lado y unida a ese punto.
Use un árbol mínimo por inclusión que contenga las tres hojas.
No hay otras hojas.
Así existe un único nodo de grado tres, el centro, y los demás nodos distintos de las hojas tienen grado dos.

Si el centro es un punto use su posición $b$ y $M=0$.
Si es un triángulo use sus mínimos $b$ y su masa $M$.
En el camino hacia la hoja $i$ parta del primer punto, incluyendo el centro cuando es punto.
Su coordenada $i$ es al menos $b_i$ y la del último punto es cero.
Cada triángulo de ese camino después del centro permite bajar la coordenada a lo sumo en su masa.
Sumando las tres cotas, la bajada total es al menos $\sum b_i=n-M$ y a lo sumo la suma de las masas usadas fuera del centro, a su vez a lo sumo $n-M$.
Hay igualdad en todo.
Se usaron todos los triángulos y cada paso va del vértice de máxima coordenada $i$ al lado opuesto.
Esto da exactamente (1).

Conviene anotar un hecho adicional.
Para un conjunto no vacío $A$ de puntos del triángulo con mínimos $b(A)$, defina su anchura por $n-|b(A)|$.
Al unir dos familias de puntos con intersección no vacía, la anchura de la unión es a lo sumo la suma de las dos anchuras.
La diferencia es
$$
                  n-|b(A)\vee b(B)|,                                  \tag{2}
$$
con máximo coordenado.
Es no negativa porque un punto común domina a ese máximo.
Toda subfamilia conexa de triángulos tiene anchura igual a la suma de sus masas.
En efecto, agregue primero los de esa subfamilia manteniendo la conexión y luego todos los demás de la misma manera.
La anchura final es $n$, así que no hubo pérdida en ningún paso.
En particular, dos triángulos que se tocan en un punto disponible solo tienen ese punto común por (2).

## 3. Separación de los empates

Conserve el árbol obtenido en el §2.
Sus nodos de punto son distintos, aunque un mismo nodo puede ser el origen de varios brazos o llevar dos hojas.
Si un punto disponible pertenece a dos triángulos, el árbol usa ese punto y las dos incidencias.
Para comprobarlo, divida el camino entre los dos triángulos en el árbol en dos partes por uno de sus puntos intermedios.
Las uniones de triángulos de cada parte comparten ese punto intermedio.
Sus anchuras y la de la unión son sumas de masas, luego por (2) su intersección es ese único punto.
El punto disponible común debe ser él.
Esto vale para cada punto intermedio, así que solo hay uno.

Trabajaremos provisionalmente con coordenadas racionales en el mismo $T_n$.
Use como sitios los antiguos más los nodos de punto del árbol que estén en el borde.
Estos últimos se moverán al interior y desaparecerán del ideal inicial al volver al límite.

Desplace en primer lugar los puntos del árbol hacia una configuración auxiliar estricta.
En el modelo auxiliar pida lo siguiente.

- Todos esos puntos son interiores.
- Si hay triángulo central, entre los tres primeros puntos el del brazo $i$ es el único de menor coordenada $i$.
  La nueva terna de mínimos define el nuevo centro.
- A lo largo del brazo $i$ la coordenada $i$ baja estrictamente y las otras dos suben estrictamente.

Hay un abierto no vacío de tales posiciones.
Para un centro puntual empiece cerca del baricentro.
Para un triángulo central tome tres puntos cerca del baricentro, bajando a cada uno en su eje y aumentando las otras dos coordenadas por igual.
Desde los puntos iniciales use pasos pequeños con los signos indicados.
El último punto de cada brazo aún queda en el interior.
Evite todos los empates de coordenadas en cada eje entre puntos distintos, lo que excluye solo un número finito de hiperplanos.
Puede elegirse todo racional.

Interpólese hacia esas posiciones en una proporción racional $\epsilon>0$ arbitrariamente pequeña.
Se conservan las condiciones estrictas anteriores, pues inicialmente valían en sentido débil.
Las coordenadas ya desiguales quedan desiguales para $\epsilon$ suficientemente pequeño.
Recalcule los mínimos del centro y los triángulos de los pasos mediante (1).
Al final de cada brazo agregue un paso de masa igual a la coordenada $i$ del último punto, hasta el lado $i$ del borde.
Las tres masas adicionales son positivas y tienden a cero.
Las masas de todos los triángulos ahora suman $n$ por telescopado.

Entre los puntos del árbol, cada triángulo de paso solo contiene sus extremos, salvo que en el paso final el extremo de borde no se cuenta como sitio.
En efecto, en el mismo brazo los otros puntos tienen coordenada $i$ fuera del intervalo del paso.
En otro brazo $j$ los puntos después del inicial quedan por debajo de $b_j$.
Si hay centro triangular, el inicial del brazo $j$ también queda excluido de los pasos del brazo $i$, porque su coordenada $j$ es estrictamente menor que la del inicial de $i$.
Si hay centro puntual el inicial es común.
El centro triangular solo contiene los tres puntos iniciales, cada uno en el interior relativo de su lado.

Quedan los sitios antiguos que no son puntos del árbol.
Cada uno pertenece a lo sumo a un triángulo antiguo por el primer párrafo del §3.
Si está en uno, elija una coordenada de igualdad con el mínimo de ese triángulo y disminúyala en una cantidad proporcional a $\epsilon$ que supere en valor absoluto el movimiento de ese mínimo.
Compense en las otras dos coordenadas.
Así queda estrictamente fuera.
Se puede usar una pequeña variación racional para evitar todos los empates.
Un sitio que no estaba en un triángulo sigue fuera para $\epsilon$ suficientemente pequeño.
Los pasos finales añadidos se reducen a puntos de borde al pasar al límite y no pueden contener ninguno de estos sitios interiores para $\epsilon$ pequeño.
Así se logran simultáneamente las condiciones y todos los sitios convergen a las posiciones prescritas.

## 4. Marcas en la red sin empates

Fije una configuración racional del §3 y multiplique todas las longitudes, incluido $f$, por un denominador común.
En este párrafo usamos las coordenadas ya dilatadas.
Tome la red del §5 de Redes oblicuas y aplique la supresión de aristas del §5 de Flujos de caras.
La red sigue teniendo descensos desde cada sitio.
De cada sitio y para cada eje solo había una arista que daba ese descenso.
En efecto, una arista entre sitios aumenta estrictamente las otras dos coordenadas y no es un descenso en sentido inverso.
Las salidas no proceden de otros sitios.
En particular se mantienen todos los descensos elegidos.

Cada paso entre puntos sucesivos de un brazo es uno de esos descensos.
Sea $v$ el primer punto del paso en el eje $i$ y $w$ el siguiente.
El triángulo del paso tiene como mínimos $w_i,v_j,v_k$ en el orden $i,j,k$.
Un candidato de coordenada $i$ mayor que $w_i$ sería un tercer sitio del triángulo, imposible.
La arista tiene masa $v_i-w_i$ y se la marca.
El paso final utiliza la salida de la red en el eje $i$.
El mismo argumento excluye cualquier candidato interior y la longitud de la salida es exactamente $v_i$.

Si hay centro triangular, existe una cara de la red con esa etiqueta $b$.
En efecto, $X^b$ está ausente porque el centro es vacío de sitios en su interior relativo.
Cada $b_i$ es positivo.
El monomio $X^{b-e_i}$ divide al maximal del punto inicial del brazo $i$, por las desigualdades estrictas del §3 y la integridad de las coordenadas dilatadas.
Por tanto $X^b$ es un ausente mínimo.
En la identidad multigraduada de Redes oblicuas, §4, su coeficiente en $\prod_i(1-X_i)H_\Gamma(X)$ es $-1$ por inclusión y exclusión.
La terna $b$ tiene suma menor que la masa total, así que no es un sitio.
Hay una cara con esa etiqueta.
La cara contiene a los tres puntos iniciales, pues tiene que alcanzar los tres mínimos y no hay empates entre sitios.
No toca el borde ya que $b_i>0$ para todo $i$.
Márquela.

Así las marcas forman un conjunto conexo y tocan los tres arcos.
El cambio de perfil es el de [Inserción por contactos, §§1–3](INSERCION_POR_CONTACTOS.md).
Esto no requiere que los sitios perturbados den una serie matroidal.
En efecto, el argumento de los cortes solo utiliza un disco anterior con los tres flujos.
La modificación del perfil conserva las dos identidades de momentos para la masa total aumentada porque las masas de los pasos y el centro suman la masa anterior.
La demostración de Flujos de caras, §§2–4, da la nueva partición y Redes oblicuas da su serie.

Necesitamos un detalle de las posiciones finales.
En el argumento de Inserción por contactos, §3, conserve en cada color el reparto antiguo, con la regla complementaria para las aristas duplicadas.
Cada enlace adicional recibe en cada color cero o el peso nuevo completo en cada extremo, por el reparto del árbol.
En las prolongaciones de borde ocurre lo mismo.
Al contraer esos enlaces y prolongaciones se recuperan los vértices del disco de partida.
Las duplicaciones iniciales de aristas no habían creado vértices.
En consecuencia, deshecha la dilatación, cada vértice final es un vértice anterior más un vector de múltiplos enteros de $f$.
Esto se ve sumando los desplazamientos de Flujos de caras, (4), sobre un camino desde una esquina y comparando con el camino contraído.
El número de aristas usadas para un camino simple queda acotado independientemente del denominador.
En la red de partida use solo las tres esquinas y los extremos de las salidas como vértices de borde.
Las únicas aristas marcadas son internas.
Las salidas antiguas se sitúan por la regla de Redes oblicuas, §5, que transfiere una coordenada completa a otra.
Por tanto todos los vértices antiguos tienen límites enteros al deshacer la dilatación y hacer tender $\epsilon$ a cero.

De hecho, el vector agregado es siempre $f e_i$ para algún $i$, independiente de $f$.
Para una perturbación fija, mantenga las elecciones combinatorias en el árbol.
El reparto descrito funciona para todo entero $f>0$.
El vértice final tiene posición $v+f\lambda$ con $\lambda$ entero independiente de $f$.
La suma de las coordenadas de $\lambda$ es uno y ninguna puede ser negativa porque se admite $f$ arbitrariamente grande.
Así $\lambda$ es unitario.

## 5. Regreso al peso y a los sitios iniciales

Para una lista $P$ de puntos reales no negativos de suma $D$, defina para $0<t<1$
$$
    B(P;t)=\sum_{\varnothing\ne A\subseteq P}
         (-1)^{|A|+1}\prod_{i=1}^3(1-t^{\min_{v\in A}v_i}).
$$
Los subconjuntos son de posiciones de la lista.
Esta expresión es continua para una longitud fija.
No varía al suprimir repeticiones o puntos con alguna coordenada cero.
En coordenadas enteras es el numerador $(1-t)^3 H_{\Gamma(P)}(t)$ por inclusión y exclusión en las cajas de divisores.

Vuelva a unidades sin dilatar y llame $P_\epsilon,P'_\epsilon$ a las listas de sitios antes y después del paso.
Escriba $G_\epsilon$ para la lista de masas de todos los triángulos, incluidos los tres pasos terminales.
Sea $k$ la longitud de esa lista.
Por el cambio de perfil y la fórmula (2) de Redes oblicuas,
$$
 \begin{aligned}
 B(P'_\epsilon;t)={}&1+t^f(B(P_\epsilon;t)-1)\\
 &-(1-t^f)\sum_{g\in G_\epsilon} t^{n-g}
      +(k-1)(t^n-t^{n+f}).                                          \tag{3}
 \end{aligned}
$$
Aquí el número de sitios aumenta en $k-1$ por Euler.
Para usar las fórmulas enteras de la red dilatada basta sustituir en ellas $t$ por la raíz de $t$ de orden igual al factor de dilatación.

Tome una sucesión de $\epsilon$ racionales que tienda a cero.
Por el último párrafo del §4, tras pasar a una subsucesión la lista final tiene longitud fija y converge a una lista entera $P'$.
La lista inicial converge a los sitios originales más los puntos auxiliares del borde.
Se pueden fijar en la subsucesión los vértices de origen y los ejes unitarios para todos los vértices finales porque hay un número acotado de opciones.
Esta subsucesión sirve a la vez para todos los enteros $f>0$.
Las tres masas terminales de límite cero restan en (3) exactamente lo que aportan a través de $k-1$.
Resulta pues (3) con $S,P'$, los $s$ grupos originales y $k=s$.
Es la identidad de numeradores para la inserción pedida por (1) de Inserción por contactos.
Suprima del límite los puntos de borde y las repeticiones.
Los demás dan monomios maximales de grado $n+f-3$ y el numerador correcto.
La identidad en $0<t<1$ basta porque ambos miembros finales son polinomios.
Así se obtiene una lista fija de parejas de un punto disponible y un eje.
La traslación por $f$ en ese eje da los sitios para todo $f>0$.
En efecto, al partir de un punto de borde la condición de conservar alguna coordenada cero es independiente del peso positivo.
Descarte las parejas siempre en el borde y unifique las idénticas.
Las restantes no coinciden entre sí para $f>n$, pues los puntos de origen pertenecen a $T_n$.
En todo peso el coeficiente de grado $n+f$ en (3), ya pasado al límite, es $-|S|-s+1$.
En el numerador de una unión de cajas ese coeficiente es el opuesto de la cantidad de sitios interiores distintos.
Lo da cada caja por separado, porque una intersección de dos cajas distintas de la misma masa tiene suma de anchuras estrictamente menor.
Así quedan exactamente $|S|+s-1$ parejas y no se producen coincidencias para ningún $f>0$.
Cada sitio antiguo conserva al menos una pareja, pues la contracción de los enlaces y prolongaciones cubre los vértices anteriores y el sitio parte del interior.
Esto prueba el criterio. $\square$

## 6. Control de las condiciones

El [programa](control_triangulos_vacios.py) compara dos búsquedas de las listas de masas admitidas sin importar el orden.
El [registro](triangulos_vacios.log) da la masa, la cantidad de conjuntos no vacíos de sitios y el número de parejas de un conjunto y una lista admitida.
Se usaron todos los conjuntos no vacíos de masa de tres a seis, sin exigir procedencia matroidal.

La primera búsqueda agrega triángulos vacíos que toquen la unión anterior en un punto disponible.
Se guarda la unión de los puntos disponibles cubiertos, el mínimo de la unión y las masas usadas.
Se exige la igualdad de anchura demostrada en el §2.
No se puede repetir un triángulo porque la anchura debe aumentar.
La segunda búsqueda parte de cada centro posible y concatena los recorridos de sus tres brazos.
En total coincidieron en 8151 parejas.
La prueba de los §§1 a 5 es a mano.
