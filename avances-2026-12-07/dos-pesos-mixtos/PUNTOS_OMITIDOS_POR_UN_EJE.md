# Puntos omitidos por un eje y caminos de los rayos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con conjunto de puntos $E$ y pesos enteros
positivos $a_p$. Use $w(A)=\sum_{p\in A}a_p$ y $n=w(E)$. Suponga que
la única representación de $n$ en esos pesos con multiplicidades
enteras no negativas los usa todos una vez.

Considere un ideal de orden puro con la serie del dual de la expansión
y una M-partición, sin exigir prefijos. Por
[Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), §§2–4, cada
maximal da un sitio con coordenadas aumentadas en uno. Sus coordenadas
son las masas de tres partes no vacías de una partición de $E$.

En el eje $X$ sean $H_1<\cdots<H_d$ las alturas distintas de los
sitios y $S_i$ sus subconjuntos, con $H_i=w(S_i)$. Ponga
$H_0=0,S_0=\emptyset$ y
$$
                 F=E\setminus\bigcup_{i=1}^d S_i .
$$
Llamamos omitidos a los puntos de $F$. Suponemos $F\ne\emptyset$.
Una capa $i$ es el intervalo $[H_{i-1},H_i)$ de exponentes de $X$.
Su espesor tiene vector $\Delta_i=\mathbf1_{S_i}-\mathbf1_{S_{i-1}}$.
Puede tener entradas negativas.

**Teorema candidato a mano.** Para cada $p\in F$ agregue una última
capa auxiliar con $S_{d+1}=E\setminus\{p\}$ y $H_{d+1}=n-a_p$.
Los rayos $R$ de $p$ son las rectas por él sin el propio $p$.

1. Se pueden repartir los índices de uno a $d+1$ entre esos rayos,
   usando cada índice una sola vez, de modo que
$$
              \sum_{i\text{ asignado a }R}\Delta_i=\mathbf1_R .      \tag{1}
$$
   En particular los espesores de cada parte suman exactamente
   $w(R)$. La capa auxiliar tiene espesor positivo.
2. Si hay al menos dos puntos omitidos, todos están en una recta $L$.
   En cada sección transversal, las esquinas, ordenadas por coordenada
   $Y$ creciente, distribuyen $F$ en prefijos en $Y$ y los respectivos
   sufijos en $Z$. Se da una de dos posibilidades. Aparecen todos los
   cortes interiores de un orden de $F$, o no aparece ninguno.
   Se permiten repeticiones y cortes extremos.
3. En el reparto construido, para todo $p\in F$ la asignación a $L\setminus\{p\}$ se compone
   exactamente de las capas sin cortes interiores y la auxiliar.
   Si $F=L$, todas las capas reales tienen todos los cortes, y
   $S_d=E\setminus L$.

La demostración da caminos de subconjuntos que certifican (1).
El §4 limita la ambigüedad con una altura adicional. No se supone
que los $S_i$ estén encadenados ni que los espesores sean representables.

## 2. Una sola transición por punto omitido

Use el numerador multigraduado
$$
            K=(1-X)(1-Y)(1-Z)\sum_{(i,j,k)\in I} X^iY^jZ^k
$$
del ideal $I$. Cada exponente de cada variable en el soporte de $K$
es cero o la altura de un sitio en ese eje. Se le asigna el conjunto
vacío o la etiqueta correspondiente. En cada término, las tres
etiquetas son disjuntas. En efecto, por la M-partición cada caja
contribuye con las ocho elecciones de sus extremos. En cada eje
la etiqueta del extremo inferior es subconjunto de la del superior
por Orígenes y subconjuntos. Esto prueba también las afirmaciones
para los términos que quedan tras cancelar.

Sustituya cada término de $K$ por su coeficiente multiplicado por
$z^A=\prod_{p\in A}z_p$, donde $A$ une las tres etiquetas. Se obtiene
$$
              R_N(z)=\sum_{D:\ r(D)=3} z^{E\setminus D}
                                      \prod_{p\in D}(1-z_p).         \tag{2}
$$
En efecto ambos polinomios son multiafines. Bajo $z_p=t^{a_p}$
coinciden por la serie matroidal, y todas las sumas de subconjuntos
son distintas.

En cada capa real tome el numerador transversal $K_i$ en $Y,Z$.
Para $i=d+1$ ponga $K_{d+1}=0$. Se cumple
$$
          K=K_1+\sum_{i=1}^d X^{H_i}(K_{i+1}-K_i).
$$
Por sumas parciales, en cada término de $K_i$ las etiquetas de los
dos ejes son disjuntas. Además, las de cualquier término de
$K_{i+1}-K_i$ evitan a $S_i$.

Ordene las esquinas de la sección por abscisa creciente. Sean $B_j,C_j$
las etiquetas de sus anchuras en $Y,Z$, respectivamente, para
$1\le j\le l$, con $B_0=C_{l+1}=\emptyset$. Cada esquina es la
proyección de un sitio que alcanza la capa. Por tanto $B_j,C_j$
reparten $F$ entre ambas. El numerador transversal, con las etiquetas
ya sustituidas, es
$$
            1-\sum_{j=1}^{l+1} z^{B_{j-1}\cup C_j}
                    +\sum_{j=1}^l z^{B_j\cup C_j}.                  \tag{3}
$$
Es la suma telescópica por columnas. Antes de la sustitución son
términos distintos, pues las abscisas crecen y las ordenadas decrecen
estrictamente. En particular $B_{j-1}\cap C_j=\emptyset$.

Así $B_j\cap F$ crece por inclusión. Para cada $p\in F$ hay un único
$j$ en que pasa de estar en $C$ a estar en $B$, incluyendo el inicio
y el final. En otras palabras, hay un único término de la primera
suma de (3) que evita a $p$. Denote su etiqueta por $A_i(p)$.
Al poner $z_p=0$ en (3) queda $1-z^{A_i(p)}$.
Fije $p$ y abrevie $A_i=A_i(p)$.

## 3. Los caminos

Al poner $z_p=0$ en (2) se obtiene el polinomio de la contracción
por $p$. Se deben tocar al menos dos rayos. Restando los casos de
cero o un rayo a la suma sobre todos los subconjuntos de
$U=E\setminus\{p\}$ se obtiene
$$
              1-\sum_R z^{U\setminus R}+(f_p-1)z^U ,
$$
donde $f_p$ es el número de rayos. Por otro lado, el desarrollo por
capas da
$$
              \sum_{i=1}^d (z^{S_{i-1}}-z^{S_i})(1-z^{A_i}).
$$
Agrupe las capas consecutivas con igual $A_i$ en tramos maximales.
Si un tramo va de $i$ a $j$, tanto $S_{i-1}$ como $S_j$ son disjuntos
de su etiqueta $A_i$. En efecto un cambio de etiqueta deja ambos
términos distintos en la diferencia de numeradores tras poner
$z_p=0$, y en esa diferencia cada etiqueta evita a la altura común.
En los extremos usamos $S_0=\emptyset$ y $K_{d+1}=0$.
Por eso al agrupar solo se sustituyen términos con etiquetas disjuntas,
aunque dentro del tramo pudiera haber repeticiones de puntos al
multiplicar antes de cancelar.

Añada el tramo auxiliar $d+1$ por separado, con $A_{d+1}=\emptyset$.
Para cada tramo de $i$ a $j$ dibuje la flecha
$$
                S_{i-1}\cup A_i \longrightarrow S_j\cup A_i .
$$
La diferencia de indicadores es la suma de los $\Delta$ del tramo.
La masa aumenta estrictamente. Para el tramo auxiliar esto se debe
a que un sitio de altura $H_d$ deja a $p$ y al menos otro punto en
las otras coordenadas.

Al restar la expresión por capas de uno y usar el polinomio de la
contracción, queda la identidad
$$
     \sum_{\text{flechas }V\to W}(z^V-z^W)
            =\sum_R z^{U\setminus R}-f_p z^U .
$$
Las flechas se descomponen en caminos desde cada $U\setminus R$
hasta $U$ al emparejar entradas con salidas en cada vértice, pues
no hay ciclos dirigidos. La suma de diferencias prueba (1).

**Dos o más omitidos.** El conjunto $F$ no genera porque si contuviera
una base, la caja que la recibe en el reparto de Orígenes y subconjuntos
tendría que usar un punto de $F$ en el lado de $X$. Así $F\subseteq L$
para una recta $L$. En cada flecha real ambos extremos cortan a $F$
en $A_i\cap F$. En todo camino la intersección es por tanto constante
hasta el comienzo de la flecha auxiliar, si la usa.

El camino del rayo $L\setminus\{p\}$ empieza con intersección vacía
y los demás con $F\setminus\{p\}$. En consecuencia el primero es el
que utiliza la flecha auxiliar, que sale con intersección vacía.
En particular para cada capa $i\le d$ se tiene
$$
                A_i(p)\cap F=\emptyset
       \quad\text{o}\quad A_i(p)\cap F=F\setminus\{p\}.
$$
En el primer caso todos los puntos de $F$ cambian a la vez de $C$
a $B$ en (3). En el segundo $p$ cambia solo. Al aplicarlo para cada
$p$ resulta la alternativa de cortes del punto 2 y se identifica el
camino de $L$.

La suma de espesores reales en ese camino es $H_d-w(E\setminus L)$.
Si $F=L$, tenemos $S_d\subseteq E\setminus L$. Por positividad se
requiere $S_d=E\setminus L$ y no se usa ninguna capa real en el
camino de $L$. Esto prueba el punto 3. $\square$

## 4. Una altura adicional

Suponga $F=L$ y sea $r=|E\setminus L|$. Aquí $r$ cuenta puntos.
Para los rayos distintos de $L\setminus\{p\}$ solo se usan las capas
reales. Forme la matriz $D$ de $r$ filas y $d$ columnas con los
$\Delta_i$ exteriores de las capas reales. Tiene rango $r$ por
[Elección de un lado](ELECCION_DE_UN_LADO.md), §§1 y 3, porque los
indicadores de altura generan el mismo retículo que los de los lados
en ese eje y tomar diferencias sucesivas conserva el retículo.

Si $d=r+1$, hay a lo sumo dos asignaciones de capas a los rayos para
cada $p$ por (1), aun sin imponer las flechas. Cuando son dos, una
se obtiene de la otra intercambiando dos conjuntos de capas entre
dos rayos. Los dos conjuntos intercambiados son independientes de
$p$ y de los rayos que permitan el cambio.

En efecto las dos matrices con una columna indicadora por rayo
difieren en columnas del núcleo de $D$. Si alguna diferencia es no
nula, es un generador primitivo del núcleo entero, salvo signo,
porque sus entradas están en $\{-1,0,1\}$. En una posición no nula
del generador cambian exactamente dos rayos. Por tanto solo cambian
esas dos columnas y lo hacen en todo el soporte del generador, con
signos opuestos. Fijada la primera asignación, una capa de cada signo
determina los dos rayos afectados. Hay ambos signos por la positividad
de los espesores. Esto prueba la afirmación.

Para $d=r$ la asignación es única y [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md),
junto con Elección de un lado, da mucho más cuando $L$ tiene tamaño
máximo. El argumento de caminos anterior funciona también para
rectas menores y con cualquier número de alturas.

## 5. Control auxiliar

El [programa](control_puntos_omitidos_por_un_eje.py) usa las funciones
del control de Orígenes y subconjuntos en cuatro puntos. Recorre las
cinco geometrías y los catorce órdenes estrictos de sumas que se
obtienen con pesos crecientes hasta 16. Para cada muestra multiplica
los pesos por $10^9$ y suma $100^i$ para $0\le i\le3$. En cualquier
representación del total caben menos de cien términos, así que la
parte añadida se lee sin llevadas en base cien y da la unicidad.

En cada árbol que pasa la comprobación de ideal con puntos omitidos
en el primer eje se extraen las esquinas de todas las capas. Se
verifican los cortes sobre los omitidos y se trazan 65 136 caminos.
Para una recta completa omitida de dos puntos y tres alturas se
encuentran dos asignaciones a los rayos en los 4184 ensayos de
ese tipo, contando por punto omitido. El
[registro](puntos_omitidos_por_un_eje.log) se reproduce con Python 3
y las aserciones activas. Los controles no intervienen en la prueba.
