# Inserción por circuitos de ciclos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El primer momento y los filtros

Usaremos los datos y símbolos de [Ciclos canónicos, §§1–2](CICLOS_CANONICOS.md).
Hay $h\ge1$ sitios interiores enteros de suma $n$ y un vértice auxiliar $*$.
Por ahora los sitios llevan nombres y no exigimos que sus posiciones sean distintas.
Cada arista entre sitios tiene por etiqueta $b_e$ el mínimo de sus posiciones.
Cada salida por $i$ desde $v$ hasta $*$ tiene etiqueta $b_e=v-v_i e_i$.
Todas las longitudes $d_e=n-|b_e|$ deben ser positivas.
Necesitamos por cada sitio $v$ y eje $i$ un descenso en $i$, esto es, una salida por $i$ o una arista hacia otro sitio que baja en $i$ y no baja en los otros dos ejes.

Con $E$ aristas el espacio de ciclos sobre $\mathbb F_2$ tiene dimensión $r=E-h$.
Un ciclo será cualquier conjunto no vacío de aristas con grados pares, incluso con varias componentes o con grados mayores que dos.
Su etiqueta $b(C)$ es el mínimo de las etiquetas de sus aristas y su masa es $m(C)=n-|b(C)|$.
Un circuito es una lista de $r+1$ ciclos que generan ese espacio y suman cero.
Así todo subconjunto propio es independiente.

**Teorema.**
En todo circuito se cumple
$$
                   \sum_C m(C)-\sum_e d_e\ \ge\ n .                           \tag{1}
$$
En caso de igualdad diremos que el circuito es exacto.
Entonces los sitios son distintos, todos los filtros no vacíos son conexos y vale
$$
             X^b\notin\Gamma\quad\Longleftrightarrow\quad
             \text{algún ciclo del circuito cumple }b(C)\le b                 \tag{2}
$$
para todo $b\in\mathbb N^3$, donde $\Gamma$ contiene los divisores de los $X^{v-(1,1,1)}$.
Si $H$ es su serie y
$P(t)=\sum_C t^{m(C)}-\sum_e t^{d_e}$, resulta
$$
                    h+P(t)-t^n=t^{n-3}(1-t)^3H(t^{-1}).                     \tag{3}
$$

**Prueba.**
Filtre por $u\in\mathbb N^3$ conservando sitios y etiquetas de aristas mayores o iguales a $u$ y a $*$ si alguna coordenada es cero.
El espacio de ciclos del filtro se denota por $Z_u$.
Cuando $u_i=0$ el descenso en $i$ conecta todo sitio del filtro con $*$.
El rango de incidencia da en esos filtros $\dim Z_u=E_u-V_u$, con $E_u$ aristas y $V_u$ sitios.

Para $s\ge1$ sea $I_{i,s}$ el conjunto de índices del circuito de etiqueta con coordenada $i$ al menos $s$.
Es propio, pues una salida en $i$ pertenece a un ciclo completándola por descenso en otro eje y algún ciclo del circuito ha de usarla.
Por independencia,
$$
  \sum_C |b(C)|=\sum_{i,s}|I_{i,s}|\le \sum_{i,s}\dim Z_{s e_i}
               =\sum_e |b_e|-hn .
$$
Esto da (1) y la igualdad da bases en los filtros de un eje.

Como en la segunda prueba de dos ejes de [Ciclos canónicos, §5](CICLOS_CANONICOS.md), desde un sitio descienda hasta $*$ por $i$ y por $j$.
La suma de los caminos está en $Z_{e_k}$ para el eje restante y tiene cantidad impar de salidas en $i$.
Algún ciclo de la base de ese filtro tiene esta paridad.
Usa también salidas por $j$, ya que no usa salidas por $k$.
Así $I_{i,s}\cup I_{j,t}$ es propio para $s,t\ge1$.
Al intersectar las bases de dos ejes se obtiene una base del filtro doble, por independencia de la unión.
Al intersectar esa base con la del eje restante se conserva el argumento, pues la unión de los índices se contiene en una unión de dos ejes.
Por tanto, para todo $u\ne0$, los ciclos del circuito con etiqueta $\ge u$ forman una base de $Z_u$.

Fijemos $b\ge0$ y $U_i=Z_{(b_i+1)e_i}$.
Consideremos el espacio de ternas
$$
                  z_i\in U_i,\qquad z_1+z_2+z_3=0
$$
módulo las que se generan al poner el mismo ciclo en dos posiciones y cero en la restante.
Al desarrollar en las bases ya obtenidas, el cociente identifica las copias de cada índice común a dos bases, pues dan una base de la intersección.
Queda el espacio de dependencias entre los índices de $\bigcup_i I_{i,b_i+1}$.
Su dimensión es uno si la unión abarca todo el circuito y cero en otro caso.

Esa dimensión también es la cantidad de componentes del filtro de $u=b+(1,1,1)$.
Para verlo, escriba $z_i=p_{ij}+p_{ik}$ para cadenas $p_{ij}=p_{ji}$ del filtro con los dos umbrales $b_i+1,b_j+1$ y cero en la coordenada restante.
Basta agrupar cada arista usada por el par de posiciones donde aparece.
Los bordes de las tres cadenas son iguales, ignorando a $*$, y solo usan sitios del filtro de $u$.
Dos descomposiciones difieren en sumar a las tres cadenas la misma cadena de ese último filtro.

Envíe la terna al borde común, módulo los bordes de cadenas del filtro de $u$.
Lo anterior da una aplicación lineal bien definida.
El núcleo está formado precisamente por las combinaciones de pares iguales, pues cuando el borde común es borde de una cadena del filtro de $u$, se la suma a las tres para volverlas ciclos.
La aplicación es sobreyectiva.
Para cada sitio del filtro de $u$ tómese como $p_{ij}$ el descenso desde él hasta $*$ por el eje restante.
El borde común es ese solo sitio.
El cociente en la llegada tiene dimensión igual al número de componentes, por incidencia.

Concluimos que todo filtro positivo es conexo o vacío.
Es vacío exactamente cuando falta algún índice en la unión, lo que equivale a (2).
Dos sitios en una misma posición $v$ quedarían aislados en el filtro de $v$ por positividad de las longitudes, absurdo.
Por último $\dim Z_u$ cuenta las etiquetas de ciclos $\ge u$ menos una unidad si $u=0$.
Por incidencia también vale $E_u-V_u+\mathbf 1\{u>0,\ V_u>0\}$.
Tomar las tres diferencias como en [Ciclos canónicos, §3](CICLOS_CANONICOS.md) da (3). $\square$

## 2. Qué aristas pueden conservarse

**Criterio.**
Un grafo del §1 admite un circuito exacto si y solo si todos sus filtros no vacíos son conexos y $X^{b_e}$ está ausente para cada arista $e$.

Toda arista está en algún ciclo.
Para una salida ya se vio.
Para una arista interior elija un eje en que no sea descenso desde ninguno de sus extremos, posible porque en cada extremo puede serlo a lo sumo en uno.
Complete la arista por descensos en ese eje desde ambos extremos hasta $*$.
Por generación, algún ciclo del circuito usa la arista y su etiqueta es $\le b_e$.
Esto y (2) dan la necesidad.

Para la recíproca pode el grafo como en [Ciclos canónicos, §5](CICLOS_CANONICOS.md), retirando aristas que pertenecen a un ciclo en el filtro de su propia etiqueta.
La poda conserva todos los filtros conexos y por tanto los descensos mínimos.
El grafo final admite un circuito exacto de ciclos simples.
En efecto, la elección local de bases de [Ciclos canónicos, §3](CICLOS_CANONICOS.md) da (3) y una única relación.
Por el argumento de potenciales del corolario de poda, omitir un ciclo de la relación permitiría retirar otra arista.
Esas pruebas no requieren que la serie provenga de una matroide.
El primer momento de (3) da la exactitud.

Reponga las aristas en orden inverso.
Al reponer $e$ se obtiene un ciclo $Q$ de masa $d_e$ uniendo $e$ al camino conservado entre sus extremos en el filtro de $b_e$.
Como $X^{b_e}$ está ausente, por (2) hay un ciclo $C$ del circuito actual con etiqueta $\le b_e$.
Añada $Q$ y reemplace $C$ por $C+Q$.
La dimensión sube en uno, los nuevos ciclos generan y suman cero.
La masa de $C+Q$ no supera la de $C$, pues todas sus etiquetas de aristas dominan $b(C)$.
Por (1) hay igualdad y el nuevo circuito es exacto. $\square$

## 3. Regla de inserción

Parta de un circuito exacto.
A cada arista $e$ asígnele un conjunto no vacío de colores $B_e\subseteq\{1,2,3\}$.
En una salida se excluye el color del eje de salida.
Para cada sitio $v$ ponga $A_v=\bigcup_{e\ni v}B_e$.
Exija las siguientes condiciones.

1. Para $c\in A_v$ y $i\ne c$ hay un descenso de $v$ en $i$ cuya arista lleva el color $c$.
   Si $A_v$ es unitario pídalo también en $i=c$.
2. Declare activos algunos de los ciclos del circuito.
   Cada inactivo elige un color común a todas sus aristas.
3. En cada arista con $|B_e|\ge2$ que no pertenezca a ningún ciclo activo debe haber un color elegido por una cantidad impar de los ciclos que la usan.
4. Con $k$ ciclos activos, exija
$$
              k+D=L+1,\qquad
              D=\sum_e(|B_e|-1),\qquad L=\sum_v(|A_v|-1).                   \tag{4}
$$

Forme el multiconjunto $G$ con una masa $m(C)$ por ciclo activo y con $|B_e|-1$ copias de $d_e$ por arista.

**Teorema de inserción.**
La suma de $G$ es $n$.
Para cualquier entero $a>0$ los sitios
$$
                      v+a e_c,\qquad c\in A_v                               \tag{5}
$$
son distintos y tienen un grafo con circuito exacto de perfil
$$
                 P_{\rm nuevo}(t)=P(t)+\sum_{g\in G}(t^{g+a}-t^g)-Lt^a .     \tag{6}
$$
En particular se puede repetir la regla.
Si el estado anterior certificaba una geometría ponderada de rango tres y $G$ da las masas de los rayos del nuevo punto en el conjunto anterior, (5) certifica la inserción de ese punto con peso $a$.

**Prueba.**
Una las copias de cada sitio por un árbol cualquiera.
Estas $L$ aristas tienen etiqueta $v$ y longitud $a$.
Replique cada arista $e$ una vez por color $c\in B_e$ uniendo los extremos de ese color y dejando $*$ fijo.
La etiqueta pasa a $b_e+a e_c$, incluso en las salidas, y la longitud queda $d_e$.
Los descensos se conservan por la condición 1.
Si hay varias copias de $v$, toda arista del árbol incidente a la copia $c$ es un descenso de ella en $c$.

Contraer los árboles induce un isomorfismo de espacios de ciclos.
En efecto una cadena que se vuelve par al contraer puede completarse de manera única a un ciclo o a cero mediante aristas de los árboles, corrigiendo las paridades desde las hojas.
En el grafo contraído proyecte sobre el grafo viejo sumando módulo dos las réplicas de cada arista.
La proyección sobre ciclos es sobreyectiva, eligiendo una réplica por arista utilizada.
El núcleo es la suma directa sobre $e$ de los espacios de paridad par en $\mathbb F_2^{B_e}$ y tiene dimensión $D$.

Levante cada ciclo inactivo en su color elegido.
No requiere aristas de los árboles y conserva su masa.
Para cada ciclo activo elija una réplica de cada arista usada.
Hágalo de modo que, para cada $e$ con al menos dos réplicas, el vector $\rho_e$ de paridades de uso por todos los ciclos sea no nulo.
Si hay una ocurrencia activa se la puede elegir al final, pues a lo sumo un color anularía la suma.
Si no la hay basta la condición 3.
El vector es de paridad par porque el circuito anterior suma cero.
Al levantar un ciclo activo a través de los árboles su nueva masa es a lo sumo $m(C)+a$.
Todas las etiquetas de las réplicas dominan $b(C)$ y lo mismo vale en los árboles de los sitios incidentes, los únicos necesarios.

Para cada arista con dos o tres réplicas añada una base de su núcleo local dada por pares de réplicas cuya suma sea $\rho_e$.
Con dos réplicas es el único par.
Con tres, $\rho_e$ es un par y se toman los otros dos.
Cada nuevo ciclo auxiliar se levanta por los árboles con masa a lo sumo $d_e+a$.
La lista genera, suma cero y tiene $r+D+1$ elementos, por tanto es un circuito.

Restando las longitudes nuevas a las cotas superiores de las masas se obtiene
$$
                        n+(k+D-L)a=n+a .
$$
Por (1) todas las cotas son exactas.
El §1 da que las posiciones son distintas.
Así resulta (6) y la cantidad de sitios aumenta en $L$.
La identidad (3) implica $\sum_C m(C)^2-\sum_e d_e^2=n^2$ por los dos primeros momentos.
Comparando los segundos momentos antes y después de (6) se obtiene $2a\sum_{g\in G}g=2an$.

Para la consecuencia matroidal use el perfil
$\sum_{\ell}t^{w_\ell}-\sum_p(f_p-1)t^{a_p}$, con rectas de masa $w_\ell$ y $f_p$ rectas por el punto $p$.
Un rayo que contenía una recta antigua reemplaza su masa $g$ por $g+a$.
Un rayo de un solo punto crea una recta de masa $g+a$ y un descuento de masa $g$ en ese punto.
El nuevo punto aporta $|G|-1=L$ descuentos de masa $a$.
Esto da exactamente (6), y el número requerido de sitios es uno menos el valor del perfil en uno. $\square$

**Dos restricciones locales.**
Una vez satisfechas las cuatro condiciones, las siguientes prohibiciones valen para todo par de sitios $v,w$, incluso si no los une una arista.

- Si $v_i>w_i$, $w_j>v_j$ y $v_k=w_k$, es imposible tener a la vez $j\in A_v$ e $i\in A_w$.
  Para $a=v_i-w_i$ dos sitios nuevos coincidirían.
- Si $v_i>w_i$, $w_j>v_j$ y $w_k>v_k$, entonces $|A_v|\ge2$ implica $i\notin A_w$.
  En efecto, hay una arista del árbol de $v$ con etiqueta $v$.
  El monomio $X^v$ está ausente por el §2 y en cambio lo cubriría $w+a e_i$ para $a>v_i-w_i$.

Por tanto nunca se necesitan tres réplicas de una arista.
En una salida ya se excluye un color.
En una arista interior con tres réplicas ambos sitios tendrían los tres colores, contradiciendo una de las dos prohibiciones tras ordenar los sitios y los ejes.

## 4. Inserciones sucesivas desde un estado sin extensión por un solo eje

Fije pesos positivos $a,b,c,d$ y ponga $t=a+b$, $u=c+d$.
Aquí $t$ es un peso, no la variable del perfil.
Tome $m\ge0$ pesos adicionales $p_1,\ldots,p_m$, $s_i=\sum_{j=1}^i p_j$ y $T=s_m$, con $s_0=0$.
Considere todos estos puntos en una recta y un punto exterior de peso $x>\max(t,u)$.
La masa total es $n=t+u+T+x$.
Use los sitios
$$
  V=(a,b,u+T+x),\quad W=(c,t+T+x,d),\quad
  P_i=(x,t+s_i,u+T-s_i)\qquad(0\le i\le m).
$$

Numere los ejes por $1,2,3$.
Use la notación $V_j$ para la salida de $V$ por $j$ y análogamente en los demás sitios, escribiendo $P_{i,j}$ en los $P_i$.
Tome las salidas $V_1,V_2,W_1,W_3$, todas las $P_{i,1}$ y las dos $P_{0,2},P_{m,3}$.
Añada $U=VP_0$, $R=WP_m$ y $F_i=P_{i-1}P_i$ para $1\le i\le m$.
Hay descensos por los tres ejes en cada sitio, con descensos oblicuos en $V,W$.
Las longitudes son $a,b,c,d,t,u$, los $p_i$ y $m+3$ copias de $x$.

| Ciclo | Masa |
|---|---:|
| $V_1,V_2$ | $t$ |
| $W_1,W_3$ | $u$ |
| $V_1,U,P_{0,1}$ | $x+a$ |
| $V_2,U,P_{0,2}$ | $x+b$ |
| $W_1,R,P_{m,1}$ | $x+c$ |
| $W_3,R,P_{m,3}$ | $x+d$ |
| $P_{i-1,1},F_i,P_{i,1}$ para $1\le i\le m$ | $x+p_i$ |
| $P_{0,2},F_1,\ldots,F_m,P_{m,3}$ | $t+u+T$ |

Cada arista está en dos ciclos.
Los ciclos están conectados por esas coincidencias, ya que desde los primeros seis se alcanza el último pasando por los que usan $P_{0,2}$ o $P_{m,3}$ y todos los de los $F_i$ tocan al último.
Toda relación no nula debe usar todos los ciclos.
Son $m+7=E-h+1$, por lo que forman un circuito.
Cancelando las masas $t,u$ resulta el perfil matroidal pedido y se cumple el primer momento.

Para insertar otro peso en la recta después de los $q$ primeros pesos adicionales, $0\le q\le m$, use el color 3 en las tres aristas de $V$ y el 2 en las tres de $W$.
Ponga 3 en $P_{0,2}$ y 2 en $P_{m,3}$.
Ponga 3 en $F_i$ si $i\le q$ y 2 en caso contrario.
En $P_{i,1}$ ponga 3 para $i<q$, 2 para $i>q$ y ambos para $i=q$.
Declare activo solo el último ciclo de la tabla.
Los demás son monocromáticos, con una elección de cada color 2 y 3 sobre la salida duplicada $P_{q,1}$.
La condición 1 se verifica en $P_q$ porque el descenso en 2 lleva el color 3 y el de 3 lleva el color 2.
En todo otro sitio se conserva cada descenso con el único color del sitio.
Resulta $D=L=1$ y $G=\{x,t+u+T\}$.
La fórmula (5) devuelve los mismos tipos de sitios con la lista ampliada.
Esto admite una sucesión arbitraria de inserciones en la recta.

Para prolongar todos los sitios antiguos por un mismo eje y agregar la pared binaria de esos dos rayos se necesitaría que la proyección en los otros dos ejes cupiera en el rectángulo de lados $x,t+u+T$ en algún orden.
En efecto, el perfil binario de dos rayos tiene un único maximal y determina esos dos lados por el numerador $(1-z^x)(1-z^{t+u+T})$.
Si se omite el primer eje, en los dos restantes hay máximos estrictamente mayores que $x$ por $W,V$.
Si se omite el segundo, la tercera coordenada de $V$ supera ambos lados, pues $x>t$.
Si se omite el tercero, la segunda de $W$ supera ambos por $x>u$.
Tampoco estos sitios admiten la construcción por polígonos truncados, pues ni $V$ ni $W$ tienen coordenada en común con los $P_i$, contra la conexidad de [Rayos de polígonos, §3](RAYOS_DE_POLIGONOS.md).
Estas separaciones se refieren al estado fijado.
La geometría puede tener otros certificados.

**Un ciclo activo no simple.**
Tome $m=q\ge3$.
La revisión independiente sugirió extender el ejemplo de tres cuerdas a todas las aristas $P_iP_j$ con $0\le i<j\le m$ y $j\ge i+2$.
Añádalas en cualquier orden.
En cada paso añada como ciclo inactivo la arista nueva más el tramo $F_{i+1},\ldots,F_j$ y sume ese ciclo al último de la tabla, el activo.
Es el procedimiento del §2.
En efecto la etiqueta del activo sigue siendo $(x,0,0)$ por las dos salidas extremas y los ciclos que se añaden tienen masa igual a la longitud de su arista nueva.
Así el circuito sigue siendo exacto.
El activo final tiene grado $m+(m\bmod 2)$ en $P_0$ y en $P_m$.
En $P_0$ contiene $m-1$ cuerdas, una salida y además $F_1$ si $m$ es impar, ya que cada cuerda que llega a $P_0$ cambia el uso de $F_1$.
El conteo es simétrico en $P_m$.
Incluso el grafo es no plano, ya que $P_0,\ldots,P_m,*$ forman un $K_{m+2}$.
Todas las aristas nuevas y los ciclos nuevos usan el color 3.
No cambian las cuatro condiciones ni el multiconjunto $G$.

## 5. Control

El [programa](control_insercion_por_ciclos.py) requiere Python 3.10 o posterior y [el control de ciclos canónicos](control_ciclos_canonicos.py).
Todos los resultados de la nota son a mano.

El [registro](insercion_por_ciclos.log) comprueba los 71 conjuntos de sitios no vacíos de suma $3\le n\le5$.
Para cada conjunto se tomaron todas las aristas de etiqueta ausente y se podó el grafo.
Se restauraron 302 aristas en total, verificando rango, paridad, primer momento y serie por divisores tras cada restauración.
Entre todos los pasos se contaron 126 apariciones de ciclos no simples.
Se verificó también (2) en los grafos restaurados hasta grado $n$.

En los grafos restaurados con hasta dos sitios se ensayaron todas las coloraciones y decisiones de actividad admitidas por el §3 para el circuito obtenido, con 136 resultados positivos.
En cada uno se probaron las dos restricciones locales y se levantaron los ciclos usando peso nuevo dos.
Se ensayaron además 784 inserciones del §4 y seis con el ciclo activo no simple, para $3\le m\le8$.
En cada inserción se comprobaron el circuito resultante y la identidad de la serie por divisores.
