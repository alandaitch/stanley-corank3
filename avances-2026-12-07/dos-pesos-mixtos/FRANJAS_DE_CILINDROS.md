# Franjas de cilindros y extremos de intervalos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. El problema de un paso

Fije $n\ge3$ y un ideal de orden finito no vacío $\Gamma\subset\mathbb N^3$.
Suponga que es puro de grado $n-3$.
Sean $g_1,\ldots,g_s$ masas positivas enteras de suma $n$, con $s\ge2$.
Ponga
$$
             R(t)=\frac{1-\sum_i t^{n-g_i}+(s-1)t^n}{(1-t)^2}.
$$
Buscamos una traslación simultánea de
[Cilindros de inserción](CILINDROS_DE_INSERCION.md), §§1 y 2.
Debe dar un ideal puro de serie $t^fH_\Gamma+[f]R$ para cada entero $f\ge1$.
Usamos $[f]=1+\cdots+t^{f-1}$ y $[0]=0$.

El [árbol de solapes](ARBOL_DE_SOLAPES.md) decide ese problema por tres brazos.
Damos otra decisión mediante intervalos sin signos.
Usamos los mismos cilindros que en [Sectores en cilindros](SECTORES_EN_CILINDROS.md).
La comparación de dos alturas ahora elige una franja completa.

**Teorema candidato FRCIX1.**
Existe la traslación si y solo si hay un recorrido de $n$ franjas
que cumpla las tres pruebas de los §§2 y 3.

**Corolario candidato FRCIX2.**
Ponga $g=\max_i g_i$ y
$b_l=\#\{i:n-g_i\le l\}$ para $0\le l<n$.
Tome $u$ como la única raíz positiva de $u^2+u^3=1$.
Se puede decidir la existencia y recuperar una solución con
$$
 O\left(n^{11}\min\left\{\binom ng,(1+u)^n,\prod_{l=0}^{n-1}(1+b_l)\right\}\right)
$$
operaciones elementales en un modelo con acceso directo a las tablas.
En particular $1+u<1{,}755$ por sustitución directa.
El costo es polinómico en la masa para $g$ o $n-g$ acotados.
No es una cota polinómica en la longitud binaria de la masa.

## 2. Franjas y extremos

Use tres cilindros descritos por
$$
 U_x=\{z<P(y)\},\qquad U_y=\{z<Q(x)\},\qquad U_z=\{(x,y)\in E\}.
$$
Las alturas $P,Q$ son no negativas, enteras, no crecientes y de soporte finito.
El conjunto $E$ es un ideal de orden finito en dos variables.
Sea $C$ la unión de los tres cilindros.

Comience con $(x,y)=(0,0)$.
Queda por tratar el cuadrante $[x,\infty)\times[y,\infty)$.
En cada paso use $k=x+y$ y $h=\max(P(y),Q(x))$.

- Si gana $P(y)$, retire la fila $(x+a,y)$ con $a\ge0$.
  Llame $j$ a la cantidad de posiciones de esa fila en $E$.
  Después aumente $y$ en uno.
- Si gana $Q(x)$, retire la columna $(x,y+a)$ con $a\ge0$.
  Defina $j$ análogamente y aumente $x$ en uno.

Los empates son libres.
En un recorrido finito de $n$ pasos se exige que el cuadrante restante
no contenga posiciones de $E$ y que ambas alturas pendientes sean cero.

**Primera prueba.**
Los $n$ enteros
$$
                              k+j+h
$$
deben formar, con multiplicidades, la unión de los intervalos enteros
$[n-g_i,n-1]$ para $1\le i\le s$.

**Justificación.**
Considere la fila retirada.
Su parte en $C$ permite cualquier $z$ para $a<j$.
Para $a\ge j$ permite exactamente $z<h$, pues $Q(x+a)\le P(y)=h$.
Intercambie los ejes para una columna.
La contribución de esa franja a $(1-t)H_C$ es
$$
              t^k([j]+t^j[h])=t^k[j+h].
$$
Sumando las franjas se obtiene una fórmula sin signos.

Si $(1-t)H_C=R$, la suma tiene grado $n-2$.
En efecto, el numerador de $R$ tiene raíz doble en uno y grado $n$.
Por no negatividad, desde $k=n-1$ se tiene $j+h=0$.
Por tanto el cuadrante restante está vacío de $E$ y las alturas son cero.
Recíprocamente el recorrido finito agota $C$ en las condiciones dadas.
Para ese recorrido
$$
 (1-t)^2H_C=[n]-\sum_{k=0}^{n-1}t^{k+j+h}.
$$
Se tiene también
$$
 (1-t)R=[n]-\sum_i t^{n-g_i}[g_i].
$$
Así la primera prueba equivale exactamente a la serie prescrita.

## 3. Cobertura, cruces y pureza

Para cada eje $i$ escriba $E_i$ para la base del cilindro $U_i$.
Así $E_z=E$.
En la posición transversal $q$ llame $\beta_i(q)$ a la longitud de $\Gamma$
en el rayo paralelo a $i$.
Vale cero si el rayo no corta a $\Gamma$.
Escriba $\beta=\beta_z$ y use $\beta(-1,y)=\beta(x,-1)=+\infty$.

**Segunda prueba.**
En cada fila retirada exija
$$
               \beta(x+j,y)\le h\le\beta(x+j-1,y).                  \tag{1}
$$
En cada columna use $\beta(x,y+j)\le h\le\beta(x,y+j-1)$.
Al terminar exija $\beta(x,y)=0$ en el origen del cuadrante restante.

**Justificación.**
La desigualdad inferior garantiza la cobertura de $\Gamma$ en la franja y es necesaria.
En efecto al terminar el tramo de $E$ quedan columnas verticales de altura $h$.
Las alturas de $\Gamma$ no crecen al avanzar por la fila.
El mismo argumento vale para la columna.
El control final equivale a la ausencia de $\Gamma$ en el cuadrante restante.

En una fila, si $j>0$, la desigualdad superior equivale a cubrir por $\Gamma$
el cruce $U_x\cap U_z$ en el tramo de $E$ de esa franja.
Si $x>0$, todas las columnas anteriores tienen altura $Q$ al menos $h$.
En esa fila se exige también $\beta(x-1,y)\ge h$ para el cruce con $U_y$.
Esta exigencia queda incluida en (1).
Cuando $j=0$ es exactamente la desigualdad superior.
Si $j=x=0$ no se exige nada.
Las mismas comprobaciones se hacen al retirar una columna.

Esto cubre todos los cruces.
Para $U_x\cap U_y$ mire cuándo se retiró la última de las dos franjas de la posición.
Ambas se retiraron si sus alturas son positivas.
Para $U_x\cap U_z$ en una fila, puede faltar el tramo de columnas ya retiradas.
Pero allí $Q\ge h$ y basta el cruce con $U_y$ ya comprobado.
El caso de $U_y\cap U_z$ es simétrico.
Así la segunda prueba equivale a $\Gamma\subseteq C$ con todos los cruces en $\Gamma$.

**Tercera prueba.**
En cada base $E_i$ considere $q\in E_i$.
Para comparar con sus dos sucesores transversales use altura $-1$ fuera de $E_i$.
Si la altura $\beta_i(q)$ supera estrictamente las dos siguientes, exija
$$
                          |q|+\beta_i(q)=n-2.                         \tag{2}
$$

**Justificación.**
Añada a $\Gamma$ los primeros $f$ ausentes en cada rayo de cada cilindro.
Los nuevos puntos están en un solo cilindro porque los cruces están en $\Gamma$.
Los puntos antiguos tienen una extensión por algún cilindro que los contiene.
Un punto nuevo solo puede tener extensiones en su propio cilindro.
Por tanto los maximales son los últimos puntos de los rayos
con los dos descensos estrictos de la prueba.
En efecto, la longitud aumentó en $f$ en todos los rayos de la misma base.
El grado del último punto en $q$ es $|q|+\beta_i(q)+f-1$.
Esto prueba la equivalencia de (2) con la pureza pedida.

La equivalencia de las tres pruebas con una traslación simultánea se sigue de
[Árbol de solapes](ARBOL_DE_SOLAPES.md), §3, y de
[Inserción por sicigias](INSERCION_POR_SICIGIAS.md), §§2 y 4.
En detalle, los cilindros de toda traslación válida cumplen la cobertura,
los cruces y la serie.
Sus traslaciones agregan precisamente los primeros ausentes de los rayos.
En sentido inverso, los últimos puntos de los rayos de (2) forman los maximales.
Cada uno procede de un maximal antiguo o del inicio de un rayo vacío.
Son las parejas permitidas de la traslación.
Los cruces garantizan la serie por disjunción de las colas de ausentes.
Queda demostrado FRCIX1. $\square$

## 4. Construcción por estados

Se pueden construir los tres cilindros durante el recorrido.
Al retirar una fila elija $h=P(y)$ y al retirar una columna elija $h=Q(x)$.
La sucesión elegida debe ser no creciente.
Al final prolongue ambas listas por ceros.
Esto garantiza que en cada paso gana la franja elegida.
Las cantidades $j$ indican los segmentos iniciales de las franjas pertenecientes a $E$.
Se controlará que formen un ideal de orden.

El estado conserva el inventario de extremos disponibles en la primera prueba.
Cada multiplicidad está entre cero y $b_l$.
Guarde además ocho enteros entre cero y $n$.

1. El vértice $x,y$ del cuadrante pendiente.
2. Las últimas alturas de fila y columna, $p,q$.
   Antes de la primera de cada clase use $n$.
3. Dos límites superiores $X,Y$.
   En el cuadrante pendiente solo se permite agregar a $E$ dentro de
   $[x,X)\times[y,Y)$.
4. Dos límites inferiores $L,M$.
   Se exige que $E$ incluya $[x,L)\times\{y\}$ y $\{x\}\times[y,M)$.

Al inicio use $X=Y=n$ y $L=M=0$.
Las cotas superiores son suficientes porque los extremos son a lo sumo $n-1$.
En particular ninguna posición de $E$ puede tener una coordenada mayor o igual a $n$.

**Retirar una fila.**
Elija $h\le\min(p,q)$ y $j\ge0$.
Descuente el extremo $k+j+h$ del inventario disponible y verifique (1).
Ponga $a=x+j$.
Exija
$$
         L\le a\le X,\qquad
         M>y\ \Longrightarrow\ j>0,\qquad
         j>0\ \Longrightarrow\ y<Y .
$$
Esto respeta las obligaciones inferiores y los límites superiores de la fila.

Compruebe (2) para la fila anterior de $E_x$ si $y>0$.
Tiene longitud $p$ en la coordenada $z$.
La siguiente fila de esa base tiene ahora longitud conocida $h$.
Se pueden comprobar los dos descensos en cada posición.

En la fila actual de $E_z$, para $x\le u<a$, considere $(u,y)$.
Si cumple la igualdad (2), no imponga nada.
Tampoco si $u+1<a$ y $\beta(u+1,y)=\beta(u,y)$.
En cualquier otro caso exija $\beta(u,y+1)=\beta(u,y)$.
Obligue a incluir $(u,y+1)$ en $E$.
Es exactamente lo necesario para evitar dos descensos estrictos sin (2).

Actualice $y$ a $y+1$ y $p$ a $h$.
Use los nuevos límites
$$
 X'=a,\quad Y'=\max(Y,y+1),\quad
 L'=\max\big(\{x\}\cup\{u+1:\text{se obligó a incluir }(u,y+1)\}\big),
 \qquad M'=\max(M,y+1),
$$
donde la fórmula usa el $y$ anterior.
Si las obligaciones no caben en el nuevo rectángulo, descarte el estado.
Esto incluye el caso de un rectángulo vacío con obligaciones no vacías.
Para retirar una columna intercambie $x,y$, $p,q$, $X,Y$ y $L,M$.

**Suficiencia de la información.**
El nuevo límite $X'=a$ obliga a que toda posición futura de $E$
tenga su vecino inferior de fila en el segmento recién retirado cuando corresponda.
El límite ortogonal se conserva, recortado por la frontera actual.
Las actualizaciones simétricas al retirar columnas tienen el mismo efecto.
Por inducción todos los segmentos elegidos forman un ideal de orden.
Recíprocamente todo ideal de orden respeta esos límites.
Las obligaciones de (2) solo piden posiciones en la fila o columna siguiente.
Pedir su clausura inferior en la franja no agrega condiciones a un ideal.
Si la franja ortogonal se retira antes, su primera posición cumple la obligación
que le corresponde y las demás quedan pendientes.
Por tanto ninguna posición exigida se pierde al actualizar $L,M$.

Tras $n$ pasos deje vacío el cuadrante pendiente de $E$.
Verifique la ausencia de obligaciones y el control final de la segunda prueba.
Cierre la última fila de $E_x$ y la última columna de $E_y$ con altura siguiente cero.
No se requiere cierre si esa clase de franja nunca se usó.
El inventario quedó completo pues $\sum_l b_l=n$.
Se han verificado las tres pruebas.
A la inversa, cada recorrido admitido por FRCIX1 pasa todas las transiciones correspondientes.

Hay $O(n^8\prod_l(1+b_l))$ estados.
Cada uno prueba $O(n^2)$ elecciones de eje, altura y longitud.
Por elección bastan $O(n)$ operaciones, incluso copiando el inventario.
Las alturas antiguas se pueden precalcular en tablas, incluso desde una lista de maximales.
Conservar una transición de entrada por estado alcanzado permite recuperar una solución.
Finalmente $1+b_l\le2^{b_l}$ y solo los últimos $g$ índices tienen $b_l>0$.

**Compresión del inventario.**
Esta mejora surgió en la revisión independiente.
Ponga $a=n-g$.
Antes del paso $k$ exija que los extremos menores que $k$ estén agotados.
En efecto cada extremo futuro vale al menos $k$.
Entre los extremos ya usados hay entonces
$$
                      k-\sum_{l<k}b_l\le a
$$
que valen al menos $k$.
La desigualdad se sigue del intervalo de masa $g$.
Este aporta al menos $(k-a)_+$ ocurrencias bajo $k$.

Conocido $k$, basta guardar estos últimos extremos usados, todos entre $a$ y $n-1$.
Complete con un símbolo auxiliar hasta tener exactamente $a$ elementos.
Son multiconjuntos de tamaño $a$ sobre $g+1$ símbolos.
Hay $\binom{a+g}a=\binom ng$ posibilidades.
Representando los multiconjuntos por estrellas y barras se obtienen palabras de longitud $n$.
Se calcula el índice lexicográfico en $O(n)$ operaciones sumando cantidades de terminaciones posibles.
Las cantidades se precalculan por el triángulo de Pascal.
Para la otra cota basta el índice en base mixta con bases $1+b_l$.

**Cota uniforme.**
También por sugerencia de la revisión, conserve solo los multiconjuntos
que cumplen las cotas $b_l$.
Para $b\ge1$ ponga $F_b(v)=1+v+\cdots+v^b$.
El número de multiconjuntos de tamaño a lo sumo $a$ con esas cotas satisface
$$
 \sum_{j=0}^a[v^j]\prod_{l=a}^{n-1}F_{b_l}(v)
 \le u^{-a}\prod_{l=a}^{n-1}F_{b_l}(u)
 \le u^{-a}(1+u)^g\left(\frac{1+u+u^2}{1+u}\right)^a
 =(1+u)^n.
$$
Primero use $0<u<1$.
Luego empiece con una copia permitida en cada uno de los $g$ índices.
Quedan $n-g=a$ aumentos de cotas.
Cada aumento multiplica el producto por
$F_{b+1}(u)/F_b(u)=1+u^{b+1}/F_b(u)$.
Este cociente decrece en $b\ge1$.
La igualdad final usa $1+u+u^2=u(1+u)^2$.

Para numerar estos vectores, tabule los recuentos de cada sufijo
con cada presupuesto restante de cero a $a$.
Sume sobre todos los valores permitidos de la primera posición del sufijo.
Precalcule también las sumas parciales según ese valor.
Son $O(n^3)$ operaciones y el índice lexicográfico se obtiene en $O(n)$.
Se cuentan operaciones de acceso y aritmética sobre índices de las tablas.
Esto demuestra FRCIX2. $\square$

## 5. Controles

El [programa](franjas_de_cilindros.py) produce el [registro](franjas_de_cilindros.log).
Las pruebas son a mano.

Para cada masa $3\le n\le5$ se tomaron todos los ideales puros
de grado $n-3$ y todas las particiones de $n$ con dos partes o más.
No se exigió procedencia matroidal.
Se compararon las ternas de bases recuperadas por estados con la enumeración directa.
Para la comparación el programa guarda todos los resultados en cada estado.
Así no pretende cumplir la cota del algoritmo de decisión.
Usa el inventario sin compresión.

En el cálculo directo se enumeran las bases con grado máximo hasta $n-2$.
Esa cota se sigue del §2, pues cada posición de $E$ pertenece al segmento de su franja.
En las otras bases la fila o columna de altura $h$ tiene índice a lo sumo $k$.
Se verifican la serie por capas y la cobertura.
En el grado $n-2$ se comprueba que ya contribuyen todos los rayos sin repeticiones.
Esto garantiza la serie también en grados mayores.
Se agrega el primer ausente en cada rayo.
Se verifica que no se repita ninguno y que la unión sea pura.
Por [Inserción por sicigias](INSERCION_POR_SICIGIAS.md), §§1 y 2, basta ese peso.

Coincidieron los conjuntos de soluciones en los 408 pedidos.
Hubo 360 pedidos con solución.
Se obtuvieron 19, 431 y 11 703 ternas válidas para las tres masas respectivas,
como en [Árbol de solapes](ARBOL_DE_SOLAPES.md), §8.

~~~sh
python3 -B franjas_de_cilindros.py | diff - franjas_de_cilindros.log
~~~
