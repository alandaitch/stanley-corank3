# Ciclos del módulo canónico sin condición de planitud

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Datos y dos criterios

Fije $n\ge3$ y un conjunto no vacío $S$ de $h$ sitios interiores enteros del triángulo $T_n$.
Son ternas positivas de suma $n$.
El ideal de orden $\Gamma$ es la unión de los divisores de los $X^{v-(1,1,1)}$ para $v\in S$.
Es puro de grado $n-3$.

Considere un grafo con un vértice por sitio y un vértice auxiliar $*$.
Sus aristas tienen etiquetas $b_e$ y longitudes $d_e=n-|b_e|$, donde las barras indican suma de coordenadas.

- Una arista entre dos sitios distintos tiene por etiqueta su mínimo coordenado.
- Una salida desde $v$ por $i$ va a $*$ con etiqueta $v-v_i e_i$.
  Aquí $e_i$ es un vector unitario.
  Se distingue una salida por cada eje, aun con los mismos extremos.

Se exige al menos un descenso por cada sitio $v$ y cada eje $i$.
Puede usarse una salida por $i$ o una arista a $w$ con $w_i<v_i$ y $w_j\ge v_j$ para los otros dos índices $j$.
Se admite aumentar simultáneamente estas otras dos coordenadas.
No se exige dibujar las aristas sin cruces.
No se cuentan dos veces las aristas idénticas.
Se pueden agregar aristas.

El grafo es conexo por descenso hasta $*$.
Tome como cuerpo $\mathbb F_2$.
Con $E$ aristas, la dimensión del espacio de ciclos es $r=E-h$.
Se admiten ciclos simples de dos aristas paralelas.
Para un ciclo no nulo $C$ tome
$$
 b(C)=\min_{e\in C} b_e,\qquad m(C)=n-|b(C)|.
$$
En particular, en el vértice auxiliar cada salida interviene con su propia etiqueta.
Un circuito de ciclos es una familia de $r+1$ ciclos tales que al eliminar cualquiera quedan $r$ independientes.

Sea $N$ simple de rango tres con pesos positivos enteros $a_p$ de suma $n$.
Use las masas $w_L$ de las rectas y el número $f_p$ de rectas por cada punto.
Exija $h=1-\#\{L\}+\sum_p(f_p-1)$.
Prepare una lista $M_1\le\cdots\le M_{r+1}$ de enteros positivos que cumpla
$$
 \sum_{j=1}^{r+1}t^{M_j}-\sum_e t^{d_e}
             =\sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}.                         \tag{1}
$$
La lista queda fijada si existe.
Se permiten cancelaciones.
La identidad en $t=1$ da la cantidad de entradas y los dos primeros momentos son
$$
               \sum_j M_j^k=n^k+\sum_e d_e^k,\qquad k=1,2.                  \tag{2}
$$
En efecto, cada punto cuenta una vez después de restar las repeticiones y cada pareja pertenece a una sola recta.

**Teorema A, base de ciclos.**
Elija siempre un descenso de longitud mínima entre todos los posibles, incluidos los oblicuos, para cada $v,i$.
En otras palabras, entre todos los demás sitios admisibles tome uno con coordenada $i$ máxima, o use la salida si no hay ninguno.
Conserve las aristas elegidas, admitiendo todavía aristas adicionales.
Con los datos anteriores, $\Gamma$ certifica la conjetura de Stanley para el dual de la expansión de $N$ si hay $r$ ciclos simples independientes $C_1,\ldots,C_r$ con
$$
                      m(C_j)\le M_j,\qquad 1\le j\le r .                   \tag{3}
$$
La condición es también necesaria cuando no se agregan aristas adicionales, o si $\max_e d_e<M_{r+1}$.

**Teorema B, circuito de ciclos.**
Omita la condición de descensos mínimos. No se pide comprobar la conexidad de los filtros interiores.
Basta un circuito de ciclos simples con
$$
                   m(C_j)\le M_j,\qquad 1\le j\le r+1.                     \tag{4}
$$
En este caso todas las desigualdades de (4) son igualdades.
Se verificará también que basta podar un grafo de A para que B resulte necesario y suficiente.

Ambos resultados son candidatos a mano.
En el primero puede calcularse el rango de los ciclos de masa a lo sumo $s$ sin enumerarlos uno por uno.
Tome todos los filtros de suma $n-s$, con las tres coordenadas no negativas, y una base del espacio de ciclos de cada uno.
El rango de la reunión es el pedido, pues cada ciclo de masa a lo sumo $s$ pertenece a alguno de esos filtros.
Para obtener (3) compruebe rango al menos $j$ en los límites $s=M_j$ y extienda sucesivamente una lista independiente con ciclos simples de las bases de los filtros.

## 2. Filtros e incidencia

Para $u\in\mathbb N^3$ conserve los sitios $v\ge u$ y las aristas con $b_e\ge u$.
El vértice $*$ se conserva cuando alguna coordenada de $u$ es cero.
El resultado es el filtro de $u$.
Llame $V_u,E_u$ a las cantidades de sitios y de aristas del filtro, y $Z_u$ a su espacio de ciclos, como subespacio del espacio de ciclos total.
En las cadenas de aristas escribimos $\partial$ para el borde, ignorando en su valor al vértice auxiliar.
Su núcleo sigue siendo el espacio de ciclos, por paridad.

En cualquier filtro con $u_i=0$ se puede llegar desde todo sitio a $*$ por descenso en $i$.
Suponga ahora que se eligieron descensos mínimos.
Probamos la conexidad de todos los filtros positivos no vacíos como en [Rayos de polígonos, §3](RAYOS_DE_POLIGONOS.md), permitiendo descensos oblicuos.

Basta conectar dos sitios $v,w$ por encima de su mínimo.
Se induce sobre la semidistancia $D=\|v-w\|_1/2$, atendiendo a distancia fija primero las parejas sin empate.
Para estas últimas tome $v_i>w_i$, $v_j<w_j$, $v_k<w_k$, permutando si hace falta.
El descenso de $v$ en $i$ llega a otro sitio con coordenada $i$ al menos $w_i$ porque $w$ es candidato.
Su distancia a $w$ baja estrictamente, ya que aumenta alguna coordenada deficitaria sin bajar $i$ por debajo de su objetivo.
Se mantiene el mínimo de la pareja como cota inferior.

En el caso $v_k=w_k$, $v_i>w_i$ se tiene $D=v_i-w_i=w_j-v_j$.
El descenso elegido desde $v$ en $i$ mide a lo sumo $D$.
Si aumenta $j$ reduce la distancia.
Si solo aumenta $k$ y mide menos que $D$, se llega a una pareja sin empate de la misma semidistancia, ya tratada.
Si solo aumenta $k$ y mide $D$, se llega a la tercera esquina $(w_i,v_j,v_k+D)$ en orden $i,j,k$.
El descenso en $j$ desde $w$ resuelve el caso o llega a la misma tercera esquina.
Esto concluye la inducción.

Recíprocamente, la conexidad de todos los filtros no vacíos obliga a conservar algún descenso de longitud mínima para cada $v,i$.
Considere el mayor nivel final $t$ posible en un descenso, permitiendo las salidas y todas las parejas de sitios, aunque falten aristas en el grafo.
El filtro de $v-(v_i-t)e_i$ contiene a $v$ y al menos un candidato, o al vértice auxiliar cuando $t=0$.
La primera arista de un camino desde $v$ a ese otro vértice necesariamente desciende en $i$ y no puede bajar de $t$.
Por la definición de $t$ es un descenso mínimo.

Con filtros positivos conexos o vacíos, el rango de la matriz de incidencia da
$$
       z_u:=\dim Z_u=E_u-V_u+g_u,\qquad
       g_u=\mathbf 1\{u>0,\ V_u>0\},                                      \tag{5}
$$
donde $u>0$ pide tres coordenadas positivas.
Para $u>0$, $g_u$ indica si $X^{u-(1,1,1)}\in\Gamma$.

**Interpretación algebraica.**
Dé al dual vectorial del álgebra de monomios estándar $\Gamma$ la acción por descenso de exponentes.
Es el módulo canónico, salvo la elección de grados.
Se genera por los funcionales de coeficiente en los maximales, denotados $s_v$.
Una arista $vw$ da la relación
$$
                  X^{v-b_e}s_v=X^{w-b_e}s_w
$$
y una salida por $i$ da $X_i^{v_i}s_v=0$.
En un grado común residual $u$ los términos posibles son $X^{v-u}s_v$ para $v\ge u$.
El filtro conexo identifica todas las copias cuando $u>0$ y las anula si tiene una coordenada cero.
Si alguna coordenada es negativa se usa el filtro de $u$ con las negativas reemplazadas por cero y se multiplica por el factor restante.
Así las aristas generan las relaciones.
El espacio de ciclos mide las dependencias en cada grado.
La prueba que sigue usa solo incidencia lineal.

## 3. Una dependencia global

Para cada $u$ elija ciclos simples de $Z_u$ que den una base de
$$
                  Z_u\big/\sum_i Z_{u+e_i}.
$$
Esto es posible porque los ciclos simples generan el espacio de ciclos, por descomposición de grafos de grados pares.
Cada ciclo elegido tiene etiqueta exactamente $u$.
Las elecciones con etiquetas $\ge u$ generan $Z_u$, por inducción descendente.

Denote por $c_u$ el número de ciclos elegidos en $u$.
Para una función de soporte finito ponga
$$
              Df(u)=\sum_{J\subseteq\{1,2,3\}}(-1)^{|J|}
                         f\big(u+\sum_{i\in J}e_i\big).
$$
Con las hipótesis del teorema A demostraremos que
$$
                          c_u=Dz(u)+\mathbf 1\{u=0\}.                       \tag{6}
$$

Tome $U_i=Z_{u+e_i}$.
Las intersecciones de dos y tres de estos subespacios son los filtros correspondientes al aumento en las coordenadas respectivas.
El defecto $c_u-Dz(u)$ es la dimensión del espacio de ternas
$$
             z_i\in U_i,\qquad z_1+z_2+z_3=0,
$$
módulo las ternas formadas al poner el mismo ciclo en dos lugares y cero en el tercero, y sus sumas.
En efecto antes de tomar el cociente la dimensión es $\sum_i\dim U_i-\dim\sum_i U_i$.
La contribución a restar es la suma de las dimensiones de las tres intersecciones dobles menos la de la triple, pues la única libertad de representación consiste en sumar un mismo ciclo común a los tres pares.

En una terna tal, cada arista usada aparece exactamente en dos lugares.
Agrupe las aristas por esos pares y llame $p_{ij}$ a las tres cadenas resultantes.
La cadena $p_{ij}$ pertenece al filtro de $u+e_i+e_j$.
Sus bordes $\partial p_{ij}$ son iguales porque sumar cualesquiera dos cadenas produce un ciclo.
El borde común se apoya en los sitios de $u+(1,1,1)$.

Si el borde común tiene cardinal par, es borde de una cadena $q$ en ese último filtro.
Esto usa su conexidad si es no vacío, y en caso de borde nulo basta $q=0$.
Sumando $q$ a cada una de las tres cadenas obtenemos ciclos en los tres filtros dobles sin cambiar la terna.
Si $u\ne0$, el borde común siempre tiene cardinal par, porque al menos un filtro doble tiene tres coordenadas positivas y no contiene a $*$.

Si $u=0$, la paridad del borde común sigue bien definida aunque se use cualquier descomposición $z_i=p_{ij}+p_{ik}$ por cadenas en los filtros dobles.
En efecto dos de ellas difieren en una misma cadena común a los tres filtros, sin $*$, cuyo borde tiene cardinal par.
Por tanto la paridad es una función lineal del cociente estudiado, con núcleo cero por el párrafo anterior.
El valor impar se alcanza eligiendo un sitio y tres caminos de él a $*$, uno en cada filtro doble.
Tome como $p_{ij}$ el camino en el filtro de $e_i+e_j$, que existe por descenso en la coordenada restante.
El borde común es el sitio elegido.
Esto demuestra (6).

Al sumar (6) obtenemos $r+1$ ciclos, pues $\sum_u Dz(u)=z_0=r$.
Hay una única relación entre ellos, sin necesidad de que incluya a todos.
Si sus masas ordenadas son $m_1\le\cdots\le m_{r+1}$, entonces
$$
    h-\sum_e t^{d_e}+\sum_j t^{m_j}-t^n
                    =t^{n-3}(1-t)^3 H_\Gamma(t^{-1}).                     \tag{7}
$$
En efecto $D$ aplicado a la indicadora de $u\le b$ da una sola unidad en $b$.
Aplique $D$ a (5), use (6), multiplique por $t^{n-|u|}$ y sume.
Para $Dg$ cada monomio contribuye con el factor $(1-t)^3$ porque $g$ se apoya en ternas positivas.

## 4. Demostración del teorema A

El lado derecho de (7) para la serie matroidal pedida es
$$
                h+\sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}-t^n
$$
por [Abanicos, §5](ABANICOS_FERRERS.md).
Por tanto el objetivo equivale a que las masas del §3 sean las pedidas en (1).

**Suficiencia.**
Por (7) las masas $m_j$ satisfacen (2), al igual que las pedidas.
Si se cumple (3), para cada $j\le r$ los primeros $j$ ciclos de esa condición se expresan usando ciclos del §3 de masa a lo sumo $M_j$.
En efecto, en cualquier etiqueta las elecciones con etiquetas mayores o iguales generan el espacio respectivo.
Por independencia $m_j\le M_j$.
Escriba $\delta=\sum_{j\le r}(M_j-m_j)\ge0$.
Los primeros momentos dicen $m_{r+1}=M_{r+1}+\delta$.
Si $\delta>0$ el crecimiento del cuadrado de la última masa excede $2M_{r+1}\delta$, mientras que la disminución total de los otros cuadrados es a lo sumo esa cantidad.
Contra el segundo momento, luego $\delta=0$.

**Necesidad con aristas cortas.**
Si la serie es correcta y $\max_e d_e<M_{r+1}$, elija un ciclo del §3 cuya masa es la mayor.
Sea $b$ su etiqueta.
Debe participar en la única relación.
En efecto, de no ser así hay una función lineal sobre $Z_0$ que vale uno en ese ciclo y cero en los demás del §3.
Extiéndala al espacio de aristas.

En el filtro $H_i$ de $(b_i+1)e_i$ se anula en todos los ciclos, porque entre los generadores de ese filtro no aparece el elegido.
Por tanto sobre cada arista del filtro el valor es la suma de un potencial en sus extremos, normalizado en cero sobre $*$.
Basta definirlo sumando los valores por un camino desde $*$, independiente del camino por la anulación sobre ciclos.
Los potenciales de $H_i,H_j$ coinciden en su intersección por la conexidad del filtro con los dos umbrales y por la normalización.
Toda arista está en uno de los tres filtros, pues $|b_e|>|b|$.
Así los potenciales dan uno solo sobre todo el grafo y la función lineal se anula en todos los ciclos, contradicción.
Al suprimir ese ciclo quedan $r$ independientes con exactamente las $r$ menores masas.

**Descensos mínimos sin extras.**
Si una arista de longitud $d$ se eligió en el descenso $i$ de $v$, ponga $t=v_i-d$.
Tome el vector de exponentes $(t,v_j,v_k-1)$ en orden $i,j,k$.
Es ausente, pues un sitio que lo cubriera sería candidato con coordenada $i$ estrictamente mayor que $t$.
Es de grado $n-d-1$.
Si la serie es correcta, el primer grado con ausencias es $n-\max_L w_L$, por el numerador matroidal y porque toda masa de punto es menor que la de alguna recta.
En consecuencia $d<\max_L w_L\le M_{r+1}$.
Esto prueba la necesidad para ese grafo. $\square$

**La salvedad sobre las aristas adicionales.**
Esta observación procede de la revisión independiente.
Tome todos los sitios interiores de $T_6$.
Dan el ideal de todos los monomios de grado hasta tres, con la serie pedida por $U_{3,6}$ de pesos uno.
Elija solo descensos mínimos y agregue una arista de $(1,1,4)$ a $(1,4,1)$ de longitud tres.
Las demás longitudes son uno.
En (1) la masa mayor es tres y aparece una sola vez, pues todas las rectas tienen masa dos y los descuentos tienen masa uno.
Ningún ciclo de masa hasta dos puede usar la arista adicional.
Como los descensos mínimos ya daban un grafo conexo, al omitir la arista adicional el rango baja en uno.
Por tanto (3) falla para ese grafo ampliado.

## 5. Demostración del teorema B

Ahora solo suponemos los descensos generales y un circuito como en (4).
Escriba $b^{(l)}=b(C_l)$ y
$$
               I_{i,s}=\{l:b^{(l)}_i\ge s\},\qquad s\ge1 .
$$
Cada conjunto es propio.
En efecto, existe una salida por $i$ siguiendo un descenso en ese eje.
Esa salida pertenece a un ciclo, pues desde su sitio inicial se puede descender por otro eje hasta $*$.
Así algún ciclo del circuito, que genera el espacio de ciclos, contiene esa salida y tiene nivel cero en $i$.

**Un eje.**
Se tiene $|I_{i,s}|\le z_{s e_i}$ por independencia de todo subconjunto propio.
Por (5) en estos filtros,
$$
 \sum_{i,s} z_{s e_i}
       =\sum_e |b_e|-hn
       =rn-\sum_e d_e .
$$
Por otra parte la suma de $|I_{i,s}|$ es $\sum_l |b^{(l)}|$, al menos $(r+1)n-\sum_l M_l$.
Por (2) las dos cotas coinciden.
Así todas las masas en (4) son exactas y en cada filtro de un eje los ciclos indicados dan una base.

**Dos ejes.**
El mismo razonamiento da
$$
   |I_{i,s}\cap I_{j,t}|\le z_{s e_i+t e_j}\qquad (i\ne j,\ s,t\ge1).
$$
Por (2) y las masas exactas tenemos
$$
              \sum_l |b^{(l)}|^2=\sum_e |b_e|^2-hn^2 .
$$
Los cuadrados de las coordenadas individuales ya dan igualdad por el caso de un eje, sumando con coeficientes $2s-1$.
Para los términos cruzados use (5) en los filtros de dos ejes.
La identidad restante iguala la suma de los dos lados de las últimas desigualdades sobre $i<j$ y todos los umbrales.
Por tanto cada desigualdad es igualdad.

En particular $I_{i,s}\cup I_{j,t}$ es un conjunto propio.
Si contuviera los $r+1$ índices, la intersección de los subespacios generados tendría dimensión
$$
           |I_{i,s}|+|I_{j,t}|-r=|I_{i,s}\cap I_{j,t}|+1,
$$
imposible porque esa intersección es el espacio de ciclos del filtro doble.

**Otra prueba del paso de dos ejes.**
De hecho basta el primer momento.
Desde un sitio baje hasta $*$ por $i$ y por $j$.
La suma de ambas rutas es un ciclo en el filtro de $e_k$, para el índice restante $k$, con cantidad impar de salidas por $i$.
Por la base de un eje, algún ciclo del circuito en ese filtro tiene cantidad impar de salidas por $i$.
No utiliza salidas por $k$, así que también utiliza una salida por $j$.
Su etiqueta tiene ceros en $i,j$.
Luego $I_{i,s}\cup I_{j,t}$ es propio y la intersección de los dos espacios está generada por los índices comunes, como se requería.

**Tres ejes.**
Interseque el espacio de dos ejes con el del tercero.
Las dos bases son tomadas de un mismo conjunto independiente, pues sus índices juntos se contienen en la unión de dos de los conjuntos anteriores.
Así también para estos filtros los ciclos del circuito presentes dan una base.

Falta la conexidad interior para aplicar (5) con tres ejes.
Primero suprima $*$.
Si quedaran varias componentes, cada una tendría un ciclo propio al reponer $*$ y sus salidas.
En efecto en cada una se alcanza una salida por descenso y esa salida se puede completar a un ciclo como antes.
Cada ciclo simple usa sitios de una sola componente.
El circuito, que genera todo, tendría que usar varias componentes y su relación se separaría en relaciones de subconjuntos propios, absurdo.
Esto da conexidad en $(1,1,1)$.

Si fallara la conexidad de algún filtro positivo no vacío, tome $u$ de mínima suma entre los fallos y sitios $v,w$ de componentes distintas.
Elija caminos $P_i$ de $v$ a $w$ en los filtros de $u-e_i$, conexos por minimalidad o por descenso.
La suma $P_i+P_j$ es un ciclo, posiblemente nulo, en el filtro de $u-e_i-e_j$.
Ese umbral es no nulo y las elecciones del circuito presentes dan una base.
Hay un índice $k$ con $u_k\ge2$, por lo ya probado en $(1,1,1)$.
Por ello las tres expansiones de esas sumas solo usan índices en el conjunto propio $I_{k,1}$.
Como la suma de las tres es cero, cada ciclo usado aparece en dos de las expansiones.

Un ciclo que aparece para los pares $ij,ik$ pertenece al filtro de $u-e_i$, por intersección.
Súmelo a $P_i$ y proceda así con cada ciclo usado.
Las tres cadenas resultantes coinciden y siguen teniendo borde $v+w$.
La cadena común está en el filtro de $u$, contra la elección de $v,w$.
Queda probada la conexidad.

En todos los filtros salvo el de cero, $z_u$ cuenta exactamente los ciclos del circuito con etiqueta al menos $u$.
En cero se resta una unidad por la dependencia.
Aplicando $D$ a (5) se recupera (7) con las masas de ese circuito.
La identidad (1) concluye la prueba. $\square$

**Corolario de poda.**
En cualquier grafo de A suprima mientras sea posible una arista $e$ cuyo filtro de $b_e$ la contenga en un ciclo.
En todo filtro que contiene la arista ese mismo ciclo permite prescindir de ella.
Así en cada etapa todos los filtros no vacíos siguen conexos.
Se conservan descensos mínimos por §2.

Para el grafo final recalcule $E,r$ y la lista de (1).
En él el siguiente ensayo es necesario y suficiente para que la serie sea la pedida.
Exija que exista la lista de (1) y que valga la condición de circuito de B.

La suficiencia ya está probada.
Para la necesidad suponga que la serie es correcta.
La identidad (7) da la lista de (1).
Todos los ciclos elegidos en el §3 participan en la relación.
En efecto, suponga que se omite uno de etiqueta $b$ y use la función lineal y los tres potenciales del §4.
Estos se pegan en todas las aristas con $b_e\not\le b$.
Si todas las aristas del ciclo estuvieran entre ellas su evaluación sería cero.
Así alguna arista del ciclo cumple $b_e\le b$, y necesariamente $b_e=b$ por definición de etiqueta de ciclo.
Se la podría suprimir todavía.
La contradicción prueba el corolario. $\square$

## 6. Dos sitios sin empate

Para enteros positivos $a,b,c$ ponga $d=a+b$, $n=2d+c$.
Tome tres puntos colineales de pesos $a,b,c$ y un punto exterior de peso $d$.
Use los sitios
$$
                         v=(a,b,c+d),\qquad w=(d,d,c).
$$
No comparten ninguna coordenada, de modo que estos sitios no se obtienen por polígonos truncados según [Rayos, §3](RAYOS_DE_POLIGONOS.md).

Use las salidas $v_x,v_y,w_x,w_y,w_z$ y la arista $vw$, que baja $z$ aumentando a la vez $x,y$.
Hay cinco ciclos simples que forman un circuito.
En el orden siguiente sus masas se leen directamente de los mínimos.

| Aristas | Masa |
|---|---:|
| $v_x,v_y$ | $d$ |
| $v_x,vw,w_x$ | $d+a$ |
| $v_y,vw,w_y$ | $d+b$ |
| $w_x,w_z$ | $d+c$ |
| $w_y,w_z$ | $d+c$ |

Cada salida aparece en dos ciclos sucesivos del orden circular dado por la primera fila, segunda, cuarta, quinta, tercera y vuelta a la primera.
Así toda relación obliga a usar todos, y la suma completa es cero.
Las longitudes son $a,b,d,d,c,d$.
Cancelando una masa $d$ se obtiene (1).
Se aplica B.
El ejemplo distingue las construcciones para los sitios fijados.
La misma serie admite otras elecciones de sitios.

## 7. Control

El [programa](control_ciclos_canonicos.py) y el [registro](ciclos_canonicos.log) requieren Python 3.10 o posterior.
Todos los resultados anteriores son a mano.

Para cada conjunto no vacío de sitios con $3\le n\le6$ se ensayaron tres grafos.
El primero elige un descenso mínimo por cada exigencia, el segundo contiene todas las parejas y salidas y el tercero se obtiene podando el segundo.
Se comprueban (5), (6) y (7) mediante ciclos fundamentales de bosques, eliminación binaria y comparación con el cierre directo por divisores.
En el grafo podado se controla que la relación sea la suma de todos los ciclos elegidos.
Son 3282 grafos contando las repeticiones.
El registro llama omisiones a los casos donde una base de rango completo no puede obtenerse respetando las $r$ masas menores.
Ocurrió en 479 grafos completos.
También se comprobó el ejemplo específico de arista adicional del §4.

Para $3\le n\le5$ y hasta tres sitios se ensayaron todas las selecciones de un descenso por sitio y por eje, con independencia de la longitud, unificando grafos repetidos para el mismo conjunto de sitios.
Se enumeraron los circuitos de ciclos simples.
De los 314 238 circuitos, 309 alcanzaron el primer momento.
En todos ellos se verificaron el segundo momento, la presencia de descensos mínimos y la identidad de la serie obtenida por divisores.
No se exigió que los datos numéricos provinieran de una matroide.
Para el §6 se ensayaron además las 216 ternas de parámetros entre uno y seis.
