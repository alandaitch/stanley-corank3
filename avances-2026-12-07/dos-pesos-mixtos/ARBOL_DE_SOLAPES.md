# Árbol de solapes para la inserción de un punto

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El criterio

Sea $\Gamma$ un certificado en tres variables para la eliminación de una clase paralela completa.
Su grado maximal es $n-3$, con $n$ la masa anterior.
Sus sitios $S$ son los exponentes maximales más $\mathbf1=(1,1,1)$.
Al insertar el punto nuevo de peso $f>0$ sin crear paralelos, sean $g_1,\ldots,g_s$ las masas de los rayos entre los puntos anteriores, de suma $n$, con $s\ge2$.
Una traslación simultánea usa una lista fija de parejas $(v,i)$ y toma como sitios nuevos $v+fe_i$ para todo entero $f>0$.
Cada $v$ debe ser disponible, es decir, un sitio anterior o un punto entero del borde de
$$
                          T_n=\{x\ge0:|x|=n\}.
$$
Se exige que $v_j>0$ para $j\ne i$.
Los datos equivalen a los de [Cilindros de inserción](CILINDROS_DE_INSERCION.md), §1.
Buscamos una lista que dé la serie de inserción para todo $f$.

Para $b\ge0$ entero defina $Q_b=\{x\in T_n:x\ge b\}$, de masa $m_b=n-|b|$.
Cuando $m_b>0$ es un triángulo y cuando $m_b=0$ es un punto.
El signo $\vee$ indica el máximo coordenado.
El siguiente criterio no requiere colocar aristas sin cruces en el plano.

**Teorema candidato a mano.**
Existe una traslación simultánea si y solo si hay un árbol con estos datos y pruebas.

- Sus vértices son una anticadena de etiquetas $b$ con $0<m_b<n$.
  Ningún sitio es estrictamente mayor que $b$ en las tres coordenadas.
  Los triángulos $Q_b$ tocan en conjunto los tres lados de $T_n$.
- Cada arista $e=bb'$ tiene etiqueta $\ell=b\vee b'$ y masa $d_e=n-|\ell|\ge0$.
  Su solape geométrico es $Q_\ell$.
  Usando un símbolo $[j]$ por cada entero no negativo, incluido el cero, exija
  $$
         \sum_b [m_b]-\sum_e [d_e]
                     =\sum_{l=1}^s[g_l]-(s-1)[0].                      \tag{1}
  $$
- Para cada etiqueta de arista $\ell$ se exige la siguiente condición de puntos disponibles.

Si $d=n-|\ell|=0$, se pide que $\ell$ sea disponible.
Para $d>0$, tome los índices $i$ tales que algún vértice $b\le\ell$ tenga $b_i<\ell_i$.
Una dos índices si hay un mismo vértice de esos que baje ambos y tome las componentes como bloques.
Hay dos o tres bloques, según se prueba en el §2.
Denote por $p_i=\ell+d e_i$ los tres vértices geométricos del solape.

| Bloques, salvo permutación | Puntos que deben ser disponibles |
|---|---|
| $\{i\},\{j\}$, con $k$ ausente | $p_k$ y algún punto de $Q_\ell$ sobre el lado $x_k=\ell_k$ |
| $\{i\},\{j,k\}$ | $p_j$ y $p_k$ |
| $\{1\},\{2\},\{3\}$ | Los tres $p_i$ |

Cada solape positivo contiene así un paso entre un vértice y el lado opuesto, como en [Triángulos vacíos](TRIANGULOS_VACIOS.md), §2.
Su masa se resta en (1).
Con masas de aristas todas cero se recupera el criterio de esa nota.
La posibilidad de solapes positivos es esencial incluso para ciertos certificados sencillos del §5.

## 2. Estructura del árbol

**Subniveles.**
El perfil y el contacto con los tres lados obligan a que en cualquier camino las etiquetas estén por debajo del máximo de las dos extremas.

En efecto, evalúe cada símbolo de (1) por su índice.
Resulta
$$
                   \sum_b |b|-\sum_{bb'}|b\vee b'|=0 .
$$
Para una coordenada $i$, enraíce el árbol en una etiqueta con coordenada $i$ nula.
La contribución de esa coordenada a la izquierda es, con cada arista orientada de padre $b$ a hijo $b'$,
$$
          -\sum_{b\to b'}\max(0,b_i-b'_i)\le0.
$$
Por tanto cada una de las tres contribuciones es cero y el valor crece débilmente desde su raíz respectiva.
Cada subnivel de una coordenada es conexo o vacío.
Lo mismo vale por intersección para el subgrafo $G(u)$ inducido por $b\le u$.

**Bloques.**
Como la lista es una anticadena, ninguna etiqueta de arista $\ell$ es un vértice del árbol.
En el subárbol $G(\ell)$ suprima las aristas de etiqueta exacta $\ell$.
Queda la unión de los subárboles $G(\ell-e_i)$, considerando vacío un vector con alguna coordenada negativa.
En efecto cada vértice baja alguna coordenada, y una arista restante también la baja en ambos extremos.
Las componentes de esta unión corresponden a los bloques del §1 porque las intersecciones no vacías dan sus enlaces.
Por tanto hay al menos dos bloques y el número de aristas con esa etiqueta es uno menos que la cantidad de bloques.

**Elección de las aristas.**
Si se conocen las etiquetas de vértices, se puede buscar un árbol de peso máximo usando los solapes no vacíos y tomando como peso su masa.
Si algún árbol sirve, todo árbol de peso máximo sirve.
En efecto, el mismo cálculo de raíces da siempre $\sum_e d_e\le\sum_b m_b-n$.
En un árbol de peso máximo que alcanza esa igualdad se tienen los mismos subniveles conexos.
Todas las multiplicidades de etiquetas de aristas están entonces fijadas.
Para cada $u$, la cantidad de aristas de etiqueta a lo sumo $u$ es el número de vértices de $G(u)$ menos uno, o cero si es vacío.
Por sustracción en orden de grado creciente se recupera cada cantidad exacta.
Así se conservan (1) y todas las pruebas de puntos.
Esta observación se obtuvo también durante la revisión independiente.

## 3. De los cilindros al árbol y viceversa

Abreviamos por IS la nota [Inserción por sicigias](INSERCION_POR_SICIGIAS.md).
La existencia pedida equivale a hallar una unión $C$ de tres cilindros de transversales finitas que satisfaga IS con
$$
                    (1-t)^3 H_C=1-\sum_l t^{n-g_l}+(s-1)t^n.           \tag{2}
$$
En una dirección lo da IS, §4.
En la otra, las parejas simultáneas dan cilindros $U_i$ con $\Gamma\subseteq C$, (2) y todos los cruces en $\Gamma$, por Cilindros de inserción, §2.
En cada cilindro su unión de cajas originales coincide con $U_i\cap\Gamma$.
En efecto, en los puntos compartidos esa nota exige pertenencia a cada grupo y los demás solo pueden estar cubiertos por su propio grupo.
Así las traslaciones coinciden con agregar los primeros $f$ ausentes en cada rayo del cilindro.
Se aplica la necesidad de IS.

**A partir de un árbol.**
Sea $K$ el ideal de monomios generado por las etiquetas $b$, y $C$ su complemento.
La condición de interior vacío equivale a $\Gamma\subseteq C$.
La propiedad de caminos del §2 y el contacto global con los tres lados dan que $C$ es unión de cilindros con transversales finitas, como en IS, §5.
En detalle, si un exponente $x$ de $C$ no admite ningún rayo infinito en $C$, en cada par de coordenadas alguna etiqueta está por debajo de $x$ en ambas.
Los tres subárboles de subniveles se cortan por pares.
La mediana de los tres puntos de corte da un vértice común, contradicción.
Para el rayo en dirección $i$ se acota cada coordenada transversal $j$ mediante una etiqueta de coordenada $k$ nula en el tercer eje, pues si $x_j\ge b_j$ se alcanzaría esa etiqueta al aumentar $i$.

La función indicadora de estar fuera de $C$ en $u$ es el número de vértices menos el de aristas de $G(u)$.
Sumando por grados y usando (1) se obtiene (2).

**A partir de los cilindros.**
Tome como vértices los monomios mínimos fuera de $C$.
Hay una etiqueta de coordenada cero para cada eje, pues en el plano donde esa coordenada es cero basta tomar las otras dos suficientemente grandes para salir de los tres cilindros.
La inclusión inicial da la condición de interior vacío.

Se puede elegir un árbol de modo que todos los $G(u)$ no vacíos sean conexos.
Damos los detalles de la adaptación de [Árboles de intersección](ARBOLES_DE_INTERSECCION.md), §3.
Recorra los $u$ por grado creciente hasta el máximo coordenado de todos los vértices, dentro de esa caja finita.
En cada paso una las componentes de $G(u)$ por un árbol entre ellas.
Las nuevas aristas tienen etiqueta $u$ porque, en otro caso, sus extremos se hubieran conectado antes.

No aparece ningún ciclo.
En un $u$ que no sea vértice, antes del paso se tiene la unión de los tres subárboles o vacíos correspondientes a $u-e_i$.
Las intersecciones dobles y triple también son subárboles o vacías por inducción.
La unión es un bosque, salvo posiblemente si las tres intersecciones dobles son no vacías y la triple es vacía.
En efecto al pegar los subárboles uno a uno, solo ese caso podría pegar uno de ellos por dos partes disjuntas de una misma componente.
Pero en tal caso $x=u-\mathbf1$ sería no negativo, pertenecería a $C$ y los tres $x+e_i$ estarían fuera de $C$.
Esto contradice el rayo infinito de $x$.
El último paso da por tanto un árbol y los subniveles superiores o exteriores a la caja se leen recortando cada coordenada al máximo utilizado.

El mismo conteo de vértices menos aristas da la identidad de grados de (1) por (2).
En principio podrían aparecer etiquetas de grado mayor que $n$.
Pero si alguna arista tuviese tal grado, al tomar el máximo grado de arista no podría cancelarse con ningún vértice.
En efecto hay al menos dos vértices por el contacto con todos los lados y la exclusión del origen, y cada vértice tiene grado estrictamente menor que el de cualquier arista incidente, por la anticadena.
Se concluye que todas las aristas tienen grado a lo sumo $n$ y todos los vértices grado estrictamente menor.
Así las masas satisfacen exactamente (1).

## 4. Traducción de las condiciones locales

Para una etiqueta $\ell$ positiva en las tres coordenadas tome $x=\ell-\mathbf1$.
En el grafo $D_C(x)$ de IS, el índice $i$ está presente si y solo si $G(\ell-e_j)\cap G(\ell-e_k)$ es vacío.
La arista $ij$ existe si y solo si $G(\ell-e_k)$ es vacío.
Por tanto el grafo tiene al menos dos componentes exactamente cuando $\ell$ etiqueta una arista del árbol.
En efecto, si $G(\ell)$ es vacío el grafo es completo y si $\ell$ es vértice también lo es.
En otro caso los subárboles de $G(\ell-e_i)$ cubren los vértices de $G(\ell)$ y (como en §2) dan sus bloques.
Con un solo bloque, si solo hay un subárbol no vacío el grafo es conexo, si hay dos que se tocan queda una arista con sus dos extremos, y si hay tres conectados queda a lo sumo un vértice.
Con dos o tres bloques se tienen exactamente las tres filas del cuadro, con componentes respectivamente
$$
                      \{i,j\},\{k\},\qquad \{j\},\{k\},\qquad
                      \{1\},\{2\},\{3\}.
$$

Si $d=0$, la condición $x\in\Gamma$ dice que $\ell$ es un sitio.
Si $d>0$, el aumento $x+e_i$ está en $\Gamma$ exactamente si existe un sitio $v\ge\ell+e_i$.
La exigencia de uno de esos aumentos en cada componente garantiza también $x\in\Gamma$.
Verifiquemos qué sitios son posibles.

- Cuando faltan descensos en $k$ y hay dos bloques, cada uno de $i,j$ baja en alguna etiqueta dejando las otras coordenadas iguales a las de $\ell$.
  Para aumentar $k$, el sitio no puede aumentar simultáneamente $i$ ni $j$, pues quedaría en el interior de una de esas dos piezas.
  Debe ser $p_k$.
  La otra componente exige y permite precisamente un sitio en el lado $x_k=\ell_k$.
- Con bloques $\{i\},\{j,k\}$ hay una etiqueta que baja a la vez $j,k$.
  Ello impide que un sitio sobre $\ell$ aumente $i$.
  Tampoco puede aumentar a la vez $j,k$, por la etiqueta que baja $i$.
  Se necesitan los dos vértices $p_j,p_k$.
- Con tres bloques ninguna pareja de coordenadas puede aumentar simultáneamente, por la etiqueta que baja la restante.
  Se necesitan los tres vértices.

Finalmente una etiqueta de arista con un cero, digamos $\ell_k=0$, tiene las otras dos coordenadas positivas por incomparabilidad.
Solo cabe el primer tipo del cuadro.
Para $d=0$ el contacto es automáticamente disponible.
Para $d>0$ la prueba de borde de IS pide que $y=\ell-\mathbf1+e_k$ esté en $\Gamma$.
En efecto $G(\ell-e_i)$ y $G(\ell-e_j)$ son no vacíos, mientras que su intersección es vacía.
Esto equivale a $y\in C$ con los dos aumentos transversales fuera de $C$.
La equivalencia vale en ambos sentidos y por eso no quedan otras pruebas de borde, pues tales aumentos obligan a dos etiquetas en grupos distintos para el $\ell$ correspondiente.
Un sitio que cubra a $y$ tiene que ser $p_k$, por el mismo argumento de las dos piezas.
En el lado opuesto sirve cualquier punto entero del borde.
Queda probado el criterio. $\square$

## 5. Dos rectas y dos ejes de traslación

Damos una familia con cualquier cantidad de puntos en dos rectas disjuntas, donde se puede elegir un certificado inicial que requiere solapes y al menos dos ejes de traslación.
No se afirma que la geometría por sí sola exija estas elecciones.

Las dos rectas, de tamaños al menos dos, tienen listas de pesos enteros positivos
$$
                 L=(a,r_1,\ldots,r_l),\qquad V=(u_1,\ldots,u_m).
$$
Cada pareja entre ambas es una recta ordinaria.
Se inserta un punto en la intersección de las dos rectas, prolongando ambas.
Ponga
$$
 \begin{aligned}
  r&=\sum_i r_i,& P&=a+r,& \rho_i&=r-\sum_{j\le i}r_j,\\
  s_i&=\sum_{j\le i}u_j,& B&=s_m,& n&=P+B .
 \end{aligned}
$$
Los rayos tienen masas $P,B$.
Corte la segunda lista tras $k$ términos, $1\le k<m$, y ponga $b=s_k$, $c=B-b$.
Pedimos
$$
 \begin{gathered}
       b\ge r,\qquad u_m\ge\rho_1,\qquad
       s_h\le r+u_1\quad\text{donde }h=\min\{i:s_i\ge r\},\\
       r-r_l\le u_1\le r\quad\text{si }l\ge2.                         \tag{3}
 \end{gathered}
$$
Si $u_1\ge r$ la condición de $s_h$ es automática.

**El certificado inicial.**
Para una lista $W$ de masa $D$ defina $E(W)$ en dos variables mediante las cajas de anchuras $(t,D-t)$ para todos sus prefijos propios no vacíos de masa $t$.
Es la escalera de rango dos.
Use $F(W)$ para su serie y $[v]_t=1+t+\cdots+t^{v-1}$.
Por franjas
$$
       (1-t)^2 F(W)
          =1-\sum_{w\in W} t^{D-w}+(\#W-1)t^D.
$$
Cada término de lista se cuenta con su multiplicidad.

Tome el siguiente $\Gamma$ en coordenadas de monomios $x,y,z$.

- Si $x<a$, use en $y,z$ la escalera de
  $V'=(u_1,\ldots,u_k,r,u_{k+1},\ldots,u_m)$.
- Si $x\ge a$, para $r-\rho_i-r_i\le y<r-\rho_i$ incluya
  $a\le x<a+\rho_i$, $z<B$, y a continuación la escalera
  $(x-a-\rho_i,z)\in E(V)$.

En la segunda parte las secciones de $x,z$ decrecen con $y$ porque las longitudes $\rho_i$ decrecen y el rectángulo inicial tiene toda la altura $B$.
En la cara de unión la primera parte debe cubrir $y<r,z<B-u_1$.
Esto vale por la esquina $(s_h,r+B-s_h)$ y (3).
Cuando $l\ge2$ debe cubrir además $y<r-r_l,z<B$, lo que hace la esquina $(u_1,r+B-u_1)$.
Estas son todas las exigencias para el cierre bajo divisores.

La primera parte es pura de grado $n-3$.
En la segunda, cada esquina de las escaleras trasladadas al final de una franja da un sitio
$$
                  (a+\rho_i+s_j,\ r-\rho_i,\ B-s_j),\quad 1\le j<m,
$$
y cuando $\rho_i>0$ el rectángulo inicial da $(a+\rho_i,r-\rho_i,B)$.
Todos suman $n$.
Los sitios de la primera parte también suman $n$, por lo que se conserva la pureza.

Ponga $W=(r_1,\ldots,r_l)$.
La serie de la unión es
$$
       [a]_t F(V')+
        t^a\left([B]_t F(W)+\sum_i t^{r-r_i}[r_i]_t F(V)\right).
$$
En efecto, los rectángulos iniciales sobre todas las franjas forman la escalera $E(W)$ con los ejes permutados, multiplicada por el intervalo de longitud $B$.
Usando $F(V')=[r]_t[B]_t+t^r F(V)$ y $F(L)=[a]_t[r]_t+t^a F(W)$, queda
$$
                    [B]_t F(L)+\sum_{w\in L} t^{P-w}[w]_t F(V).
$$
Al multiplicar por $(1-t)^3$ se obtiene
$$
 1-t^P-t^B-\sum_{w\in L,u\in V} t^{n-w-u}
 +m\sum_{w\in L}t^{n-w}+(l+1)\sum_{u\in V}t^{n-u}
 -\big((l+1)m-1\big)t^n .
$$
Éste es el perfil de las dos rectas disjuntas, incluidas todas las parejas mixtas.

**Inserción.**
Use el árbol en camino
$$
                   (n-r,0,0),\qquad (a,r,0),\qquad (0,b,c).
$$
Los tres vectores están fuera del ideal.
Para el primero se usa $\rho_1\le u_m$.
Para el segundo basta la condición $y<r$ en la segunda parte.
Para el último, la primera escalera tiene esquinas consecutivas $(b,r+c)$ y $(b+r,c)$ y en la segunda parte siempre $y<r\le b$.
Las masas son $r,B,P$ y las aristas tienen masas $0,r$.
El primer contacto es $(n-r,r,0)$, disponible en el borde.
En el segundo, $\ell=(a,b,c)$, las esquinas indicadas dan los sitios
$$
                          (a,b+r,c),\qquad(a,b,r+c).
$$
Si $b>r$ los bloques son $\{1\},\{2,3\}$.
Si $b=r$ son $\{1\},\{3\}$ y el primer sitio es el vértice requerido en el eje dos, con el segundo en el lado opuesto.
Vale el criterio.
El primer generador es una potencia pura en $x$, de modo que no existe cilindro infinito en esa dirección.
Bastan los ejes $y,z$.

**Separación.**
Pida además
$$
          b,c>P,\qquad u_m>\max(r,a+\rho_1),\qquad u_1\ne r.             \tag{4}
$$
Estas hipótesis son compatibles con listas arbitrariamente largas.
Por ejemplo, para $l\ge2$ tome todos los $r_i=2$, $a=1$, $u_1=r-1$, $u_2=2$, $u_3=2$, corte tras el tercer punto y termine con un peso mayor que $2r+2$, permitiendo otros pesos positivos antes del último.
Para $l=1$ basta tomar dos términos $u_1,u_2>P$ y cortar entre ellos.

Los máximos de los sitios en los tres ejes son
$$
              a+\rho_1+B-u_m,\qquad r+B-u_m,\qquad r+B-u_1 .
$$
En el tercero, si $l=1$ no hay rectángulos de altura $B$ en la segunda parte y, si $l\ge2$, se tiene $u_1\le r$.
Los tres máximos son mayores que $P$ y ninguno vale $B$.

Dos triángulos ordinarios del criterio de Triángulos vacíos, de masas $P$ y $B$, tienen que tocar los tres lados.
Alguno toca dos y su mínimo es $P e_i$ o $B e_i$.
La primera posibilidad se descarta por los máximos.
La segunda exige que el máximo en ese eje sea menor que $B$.
El otro triángulo toca el lado restante y el único punto común tiene coordenada $i$ igual a $B$.
No es un sitio.
Para que sea de borde el segundo triángulo necesitaría mínimo $P e_j$ en otro eje, imposible.
Así no hay tal inserción sobre estos sitios.

Tampoco se puede usar un eje único con las parejas del §1.
De ser así, la transversal de ese único cilindro tendría serie $[P]_t[B]_t$ por (2) y contendría la proyección de $\Gamma$.
En grado $P$ debe faltarle exactamente un monomio.
Los ejes de traslación $x,y$ son imposibles porque sus proyecciones contienen el grado $P$ entero.
Para $x$ use el sitio $(a,b,r+c)$ y para $y$ el sitio $(a+\rho_1+b,r-\rho_1,c)$.

Queda el eje $z$.
La proyección en $x,y$ evita el monomio $(a,r)$ y contiene todos los demás de grado $P$.
En efecto contiene los rectángulos de anchuras $(a,r+B-u_m)$ y $(a+B-u_m,r)$.
Por tanto $(a,r)$ debe seguir ausente.
En grado $B-1$ solo quedan $P$ monomios que no lo dominan y se necesitan todos por la serie.
En particular se requieren las dos potencias puras de grado $B-1$.
No están en la proyección inicial porque los máximos en $x,y$ son menores que $B$.

Cada sitio inicial tiene que trasladarse y queda exactamente un sitio nuevo adicional.
Esto se ve por la cobertura de Cilindros de inserción, §2, y el coeficiente superior de la fórmula de inserción en [Triángulos vacíos](TRIANGULOS_VACIOS.md), §5, que aumenta la cantidad de sitios en uno.
Basta tomar $f>n$ para evitar toda coincidencia de parejas distintas.
En un solo eje, esa pareja adicional tendría que salir del borde.
Pero su rectángulo proyectado no puede tener ambas anchuras al menos $B$, pues su suma es $n=P+B<2B$.
Esto descarta el último eje y prueba la separación.

## 6. Tres bloques en una misma etiqueta

Este ejemplo fue propuesto durante la revisión independiente.
Tome siete puntos unitarios en posición general y agregue uno sobre las tres parejas $15,26,37$, con el punto $4$ restante solo.
Los rayos tienen masas $2,2,2,1$.
Los sitios iniciales son todos los puntos enteros interiores de $T_7$.

Use como etiquetas las tres permutaciones de $(1,2,2)$ y las tres de $(0,3,3)$.
Una las tres primeras por un árbol y cada una de las otras con la primera que tenga el mínimo en el mismo eje.
Entre las primeras se repite dos veces la etiqueta $(2,2,2)$ de masa uno.
Las otras aristas tienen masa cero, con etiquetas las permutaciones de $(1,3,3)$.
Queda
$$
                3[2]+3[1]-2[1]-3[0]=3[2]+[1]-3[0].
$$
El solape de masa uno tiene tres bloques.
Los tres puntos necesarios son las permutaciones de $(3,2,2)$ y están disponibles.

Cambie la geometría anterior permitiendo como única terna $123$.
Se pueden insertar los mismos rayos porque las ternas nuevas no repiten parejas con ella.
En el certificado inicial se puede omitir el sitio $(3,2,2)$.
Esto retira solo el monomio de exponente $(2,1,1)$, como pide el perfil, pues sus predecesores tienen otros sucesores en el último grado.
Con el mismo árbol falla únicamente la exigencia de ese punto en el solape triple.
La inserción por los mismos cilindros sigue dando el tamaño pedido en cada grado, pero pierde la pureza.
En efecto, el único contacto interior positivo del árbol tiene $x=\ell-\mathbf1=(1,1,1)\in\Gamma$ y los contactos de masa cero siguen disponibles, de modo que todos los cruces satisfacen IS, §2.
En $D_C(x)$ el índice $1$ queda aislado sin su aumento en $\Gamma$.
Por la [lista de defectos](REVISION_INSERCION_POR_SICIGIAS.md), §2, $x+fe_1$ es maximal de grado $3+f$ en lugar de $4+f$.

## 7. Controles

[Programa](control_arbol_de_solapes.py) y [registro](arbol_de_solapes.log).
Los argumentos anteriores son a mano.

- En masas tres a cinco se enumeraron las transversales de grado a lo sumo $n-2$ cuyos rayos no se cruzan en ese grado.
  Se recuperaron los generadores mínimos y las etiquetas de aristas por árbol de peso máximo.
  Se conservaron 930 elecciones que dan perfiles de al menos dos rayos con masas positivas, sin exigir procedencia matroidal.
  Se consideraron todos los conjuntos no vacíos de sitios compatibles con el interior vacío.
  De 42.852 elecciones, 12.153 pasaron las condiciones de puntos disponibles.
  La admisión coincidió con la serie y la pureza al agregar directamente los primeros ausentes de cada rayo, tanto en peso uno como en peso tres.
- En la familia de dos rectas se ensayaron 136 casos con comparación del numerador anterior y de la serie y pureza después de la inserción.
  Para las 72 instancias bajo (4) se descartaron directamente los contactos sin solape y las tres proyecciones con cualquier rectángulo adicional de borde.
- Se comprobaron los dos casos con solape triple para los primeros nueve pesos.

## 8. Construcción directa por tres brazos

El árbol del §1 admite una descripción sin búsqueda de grafos.
Sea $h=|S|$.

**Forma del árbol.**
Cada hoja es la única etiqueta con coordenada cero en algún eje.
En efecto, si para cada eje se pudiera elegir un mínimo en otro vértice, la prueba del §2 mostraría que el vecino de la hoja es menor o igual a ella en todas las coordenadas.
Esto contradice la anticadena.
Elija un vértice de coordenada cero por cada eje.
El árbol está cubierto por los caminos que los unen, pues entre los elegidos ya están todas las hojas.
Tome su mediana como centro $z$, admitiendo coincidencias.
Quedan tres brazos desde $z$, con posibles brazos de longitud cero.

En un paso del brazo $i$ desde un padre $b$ hasta un hijo $b'$, la coordenada $i$ baja estrictamente y las otras dos aumentan débilmente, al menos una en forma estricta.
Las desigualdades débiles se deben a los subniveles del §2, y la anticadena da la precisión restante.
Cada brazo termina con la coordenada propia nula.

Recíprocamente, parta de una etiqueta $z$ para el centro y de tres listas de pasos con estas reglas de coordenadas y extremos.
La lista del centro y de los hijos ya es una anticadena que alcanza los tres lados.
En un mismo brazo es inmediato.
En brazos distintos, las dos coordenadas propias comparan en sentidos opuestos por sus valores respecto del centro.
Exija las masas permitidas, el interior vacío y el perfil (1).

**Prueba de cada paso.**
Escriba $\ell=b\vee b'$ y $d=n-|\ell|$.
Cuando $d=0$ se requiere la disponibilidad de $\ell$.
Si $d>0$ basta la siguiente comprobación, con $p_j=\ell+d e_j$.

- Si suben las otras dos coordenadas $j,k$, pida $p_j,p_k$.
- Si solo sube $j$, pida $p_k$ y un punto disponible en el lado $x_k=\ell_k$.
- Si la misma etiqueta de solape aparece dos veces, pida los tres $p_l$.

En efecto el padre y el hijo están en bloques distintos del §2 porque al eliminar esa arista se separan.
Cuando suben $j,k$ el padre baja ambos respecto de $\ell$ y se aplica la segunda fila del cuadro del §1.
Si solo sube $j$, el índice $k$ puede faltar, unirse a uno de los dos bloques o constituir un tercero.
Cuando falta se usa directamente la primera fila.
Cuando se une a otro índice, el §4 demuestra que los únicos puntos disponibles posibles son $p_k$ y el vértice del otro índice de su bloque.
Así pedir un punto en el lado opuesto equivale a pedir precisamente ese segundo vértice.
Cuando hay tres bloques, la etiqueta se repite y se aplica la última prueba.
Una repetición solo puede darse entre dos primeros pasos de brazos diferentes.
En efecto, en el brazo $i$ las etiquetas de los solapes tienen coordenada $i$ estrictamente decreciente, con primer valor $z_i$.
En otro brazo tienen coordenada $i$ al menos $z_i$.

**Cota por sitios.**
En cada paso con $d>0$ del brazo $i$ existe un sitio $v$ con
$$
                         v_i=b_i,\qquad v_j>b_j,\quad v_k>b_k .          \tag{6}
$$
Si aumentan ambas coordenadas transversales, use cualquiera de los dos vértices pedidos.
Si solo aumenta $j$, use $p_k$.
Los puntos indicados son interiores porque $b_i>b'_i\ge0$ y las otras dos coordenadas son estrictamente positivas.
En particular $b-e_i\in\Gamma$.
Dos pasos del mismo brazo no usan el mismo sitio por el descenso estricto de la coordenada $i$ de los padres.
En brazos distintos tampoco, ya que en (6) solo la coordenada $i$ no supera la correspondiente del centro.
Quedan a lo sumo $h$ solapes de masa positiva.
Hay exactamente $s-1$ de masa cero por (1).
El árbol tiene por tanto a lo sumo $h+s$ vértices.

**Descomposición de las masas de rayos.**
A cada vértice distinto del centro asígnele la bajada en su paso de entrada, y al centro su masa.
Estas cantidades positivas suman $n$ por telescopado en los brazos.
En efecto la bajada de cada hijo $b'$ es
$$
                     b_i-b'_i=m_{b'}-d_e .
$$
Por (1) empareje cada solape de masa positiva con un vértice de esa masa, usando vértices distintos.
Desde el hijo de ese paso trace una flecha auxiliar al vértice emparejado.
Cada vértice recibe y emite a lo sumo una flecha.
No hay ciclos porque la masa decrece estrictamente.
Los inicios de estas cadenas, contando los vértices aislados, tienen exactamente las masas de los rayos.
La suma de cantidades asignadas a cada cadena es la masa de su inicio, por otra suma telescópica.
Así los solapes permiten que una masa se distribuya en pasos incluso de brazos distintos.

Estas reglas dan una búsqueda finita por centro y listas monótonas.
El número de vértices tampoco supera $n$ por la suma de cantidades positivas.
Para un brazo de longitud $m\le n$ cada coordenada es una lista monótona en $0,\ldots,n$ que se puede escoger en a lo sumo $\binom{n+m}m$ formas una vez fijado el centro.
Con tres brazos y tres coordenadas se tiene un total $2^{O(n)}$ de elecciones, con verificaciones polinómicas en $n$.
Se trata de una cota en la masa, que puede ser muy grande en relación con la longitud binaria de los pesos.

**Control de los brazos.**
El [programa adicional](control_brazos_solapes.py) genera los tres brazos directamente desde el centro para las masas tres a cinco, sin enumerar transversales ni árboles generales.
En cada lista con perfil de rayos compara la prueba local con la de bloques para todos los conjuntos de sitios compatibles con el interior vacío.
Comprueba el emparejamiento y las cadenas de masas, las repeticiones y los sitios de (6).
Tras identificar solo por anticadena y sitios quedan respectivamente 19, 431 y 11.703 casos positivos, como en el §7.
Véase el [registro](brazos_solapes.log).
