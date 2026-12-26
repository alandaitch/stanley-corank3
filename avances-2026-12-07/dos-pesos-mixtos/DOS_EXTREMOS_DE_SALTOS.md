# Dos extremos de saltos y extracción de dos rectas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Marco

Usamos [Ancho por incidencias](ANCHO_POR_INCIDENCIAS.md) y
[Suavizado por colores](SUAVIZADO_POR_COLORES.md).
Sea $N$ simple de rango tres con al menos dos centros de pesos propios
enteros positivos y $n$ exteriores de peso entero positivo común.
Ninguna recta que toque el exterior contiene dos centros.
Se admite rango dos en los centros. Si tienen rango tres pedimos el
certificado con proyección en la escalera de un orden de sus pesos,
como en Suavizado, §4. Conservaremos ese orden en las construcciones.
Con pesos iguales en los centros se dispone de tal certificado para
cualquier orden por el caso simple y dilatación.

Cada recta de la restricción exterior tiene base igual al peso de su centro
o cero si no hay centro. Una recta de tamaño $l$, incluidas las parejas,
pide las entradas $1,\ldots,l-1$ en columnas de su base.
Se agrupan las rectas por base constante, admitiendo subdivisiones.
El grupo $g$ de altura $H_g=\max_{L\in g}|L|-1$ recibe un ancho entero
$$
              m_g\ge I_g/n,\qquad I_g=\sum_{L\in g}|L|.
$$
Los anchos de cada base positiva en conjunto no pueden superar la cantidad
de centros de esa base. Se omiten los grupos vacíos.

Hay $n$ filas $r=0,\ldots,n-1$. Un estado empieza en cero y sus incrementos
son cero o uno. Separamos dos tramos de grupos en los extremos del orden.
El primero construye estados desde cero hasta $A$. El último se construye
en orden inverso desde cero hasta $C$. De este modo se une el estado
$r-C_r$ al estado $r$ con el orden directo del último tramo.
Los grupos restantes se llaman interiores.
Introducimos dos criterios diferentes para asegurar que el hueco
$$
                           d_r=r-A_r-C_r
$$
es no negativo y satisface los cortes de masa del §1 de Suavizado para los
grupos interiores. Así se podrá tratar un tercer grupo o varios.

**Conclusión común.** Una vez comprobado cualquiera de los dos criterios,
para cada grupo interior sea $W_g$ la suma de las
$m_g+\sum_{f\ {\rm interior}}H_f-2$ mayores frecuencias de valores
positivos distintos de $d$, completando con ceros.
Si cada grupo interior de altura al menos dos tiene al menos $W_g$ rectas
de tamaño al menos $H_g$, el vector $h$ del dual de la expansión es una
O-sucesión pura.

En efecto la menor frecuencia solicitada para los valores internos
$1,\ldots,H_g-1$ es la del último. Se aplica Suavizado, §3.
Sin grupos interiores la masa del hueco es cero y ya se unen los extremos.
Reponga las columnas nulas necesarias y aplique el §4 de esa nota.
También sirve cualquier otro criterio de interpolación verificado para
el hueco y los grupos interiores.

## 2. Dos estabilizaciones con inversiones de una unidad

**Primer criterio candidato a mano.**
Para cada extremo por separado use el §2 de Ancho por incidencias.
Se requiere que cada grupo de ese extremo admita sus bloques de longitudes
y que la estabilización conjunta de los grupos de ese extremo sea realizable
por franjas o inserciones, en el orden correspondiente.
Suponga
$$
                           d_i\le d_j+1\qquad(i<j).                    \tag{1}
$$
Entonces se cumple la condición de masa interior y $d\ge0$.

**Prueba.** Por el §1 de Ancho y el §2 de Suavizado se consigue una tabla
agregada en el orden de grupos, con cotas de exceso por grupo.
Denote los estados de ambos extremos por $A'$ y $C'$, sumando en el segundo
las columnas desde el final. Este último es estado porque es $r$ menos un
estado. El hueco $d'_r=r-A'_r-C'_r$ cumple los cortes de los grupos interiores.
En efecto, al recortar a $j_g$ el pedido de un grupo, su masa recortada
no supera la suma de la columna agregada recortada a $m_g j_g$ por las
cotas de exceso. En cada fila, esas columnas recortadas suman a lo sumo
el mínimo entre $d'_r$ y la suma de los topes $m_g j_g$.

El §3 de Ancho da que $A$ mayoriza a $A'$ y $C$ a $C'$.
La prueba allí requiere solo las cotas de exceso de los grupos,
sus pasos entre $-1$ y uno, y el estado agregado correspondiente.
Así puede aplicarse dos veces sobre la misma tabla.
Por diferencia, la suma de cualquier sufijo de $d$ no supera la del
mismo sufijo de $d'$. Las sumas totales coinciden.

Para cada entero $t\ge0$ se cumple
$$
    \sum_r(d_r-t)^+
       =\max_{0\le i\le n}\sum_{r=i}^{n-1}(d_r-t)
       \le\sum_r(d'_r-t)^+ .
$$
En efecto tras el primer término mayor que $t$ ninguno es menor que $t$
por (1). Si no hay tal término use el sufijo vacío.
El caso $t=0$ da $d\ge0$ por igualdad de las sumas totales.
En todo tope entero la desigualdad garantiza la condición de masa. $\square$

Basta, por ejemplo, una columna ordenada en cada extremo con incidencia
hasta $n$ y con al menos dos entradas de cada valor entre uno y el
penúltimo nivel positivo. En una columna de altura al menos dos,
dos saltos sucesivos se separan al menos dos posiciones.
Luego en un intervalo de $v$ pasos cada columna aumenta a lo sumo
$\lceil v/2\rceil$ y se cumple (1).

## 3. Dos columnas ordenadas incluso con inversiones grandes

**Segundo criterio candidato a mano.**
Aparte una lista no vacía de rectas para cada extremo.
Cada lista tiene base constante y consta de rectas disjuntas entre sí.
No se pide disjunción entre las dos listas.
Cada lista usa una sola columna ordenada.
Conserve para los demás grupos los anchos por incidencia del §1.
Entonces el hueco cumple las condiciones de masa, sin exigir (1).

Sean $a\ge b\ge2$ los mayores tamaños de las dos listas, intercambiando
los nombres para esta cuenta si hace falta. Ponga
$$
              \rho=n+1-a-b,\quad S=\sum_r d_r,\quad D=2S/n .
$$
Se tiene $\rho\ge0$ por la intersección entre rectas, y $d_{n-1}=\rho$.
Salvo el caso $\rho=0$ tratado en §4, basta una hipótesis más débil para
cada lista. Su incidencia puede llegar hasta $n$, y en lugar de disjunción
interna basta $D\ge l-1$ para todo tamaño $l$ de recta interior.

**El caso $\rho\ge1$.**
Las frecuencias de la columna $A$ por orden de valor son no crecientes,
incluso entre cero y uno. En efecto, cada recta de tamaño $l$ contribuye
una copia de $0,\ldots,l-1$ y se completa con ceros. También vale para $C$.
Así $A_r\le ar/n$. Las $A_r$ frecuencias anteriores a ese valor suman al
menos $n A_r/a$, y son entradas en filas anteriores a $r$.
Análogamente $C_r\le br/n$. Luego $d_r\ge0$ por $a+b\le n$.

Tenemos las cotas de extremo
$$
 2\sum_{r<i}d_r\ge(i-1)d_i,\qquad
 2\sum_{r>i}d_r\ge(n-1-i)(d_i+\rho-1).                               \tag{2}
$$
En efecto, la media de $A_0,\ldots,A_i$ no supera $A_i/2$ por frecuencias
no crecientes, incluso al truncar el último nivel. Al aplicar lo mismo
a $C$ y restar de la suma de los índices resulta la primera cota.
Para la segunda ponga $j=n-1-i$ y $A^*_r=A_{n-1}-A_{n-1-r}$.
Ahora las frecuencias son no decrecientes.
Los primeros $j$ términos incluyen todos los niveles desde cero hasta
$A^*_j-1$, más posibles términos iguales a $A^*_j$. Por ello
$2\sum_{r<j} A^*_r\ge j(A^*_j-1)$, también si $A^*_j=0$.
Use lo mismo para $C^*$ y sume en
$d_{n-1-r}=\rho-r+A^*_r+C^*_r$. Resulta (2).
Sumando ambas cotas para una fila máxima e incluyendo esa fila se obtiene
$D\ge\max_r d_r$, ya que $\rho\ge1$.

Para enteros $t\ge0$ defina $W(t)=\sum_r(d_r-t)^+$.
Afirmamos
$$
          (t+2)W(t)\le n(D-t)+tW(t+1)\qquad(0\le t\le D).              \tag{3}
$$
Llame activas a las $v=W(t)-W(t+1)$ filas con $d_r>t$.
Si no hay activas basta $t\le D$.

Entre la primera y la última fila activa todos los valores son al menos
$t$. Para verlo, en cada columna de extremo los saltos se separan al menos
dos posiciones hasta que empieza a haber saltos en pasos sucesivos.
Desde la primera pareja de saltos en pasos sucesivos, esa columna sube
en todos los pasos hasta el final por las frecuencias no crecientes.
Así el hueco tiene un tramo inicial que cumple (1), por la cuenta del §2,
y a continuación no aumenta. De aquí la afirmación.

La primera activa está en una posición $i\ge t+1$ y tiene valor $t+1$.
Por (2) las anteriores suman al menos $(i-1)(t+1)/2\ge it/2$.
Si hay filas después de la última activa, esta también tiene valor $t+1$
y la segunda cota de (2) da al menos $t/2$ en promedio para las posteriores.
Las demás filas inactivas valen al menos $t$.
Por tanto
$$
                    nD=2S\ge 2W(t)+2tv+(n-v)t ,
$$
que da (3).

Por inducción descendente desde $t=\lfloor D\rfloor$,
$$
         W(t)\le\frac{n(D-t)(D+1-t)}{2(D+1)}
                          \qquad(0\le t\le D,\ t\ \text{entero}).      \tag{4}
$$
En efecto el primer valor de $W$ es cero por la cota del máximo.
La expresión de la derecha satisface (3) con igualdad, y el coeficiente
de $W(t+1)$ al despejar $W(t)$ es no negativo.

## 4. Los cortes después de las dos extracciones

Suponga primero $\rho\ge1$ y considere una recta interior de tamaño $l$.
Cada recta de una lista de extremo tiene a lo sumo un punto en esa recta.
Dentro de cada lista, por disjunción, el total de puntos descontando uno
por cada recta no supera $n-l$. Así la primera lista usa a lo sumo
$a(n-l)/2$ de la masa total de parejas y la segunda a lo sumo $b(n-l)/2$.
Por $a+b\le n$ se obtiene $D\ge l-1$.

Defina
$$
              G_u(x)=2x-x^2-\frac{x(1-x)}{u+1},\qquad 0\le x\le1.
$$
Para topes interiores $j_g$ ponga $t=\sum_g m_g j_g$.
Si $t\ge D$, se cubre toda la masa por la cota del máximo.
Si $t<D$ use (4). Se obtiene
$$
                       \sum_r\min(d_r,t)\ge S G_D(t/D).
$$
Para cada recta interior $U$ de tamaño $l$ en un grupo $g$ ponga
$x_U=\min(1,j_g/(l-1))$. Su pedido recortado dividido por
$\binom l2$ es $G_{l-1}(x_U)\le G_D(x_U)$.
Pondere por $\binom l2/S$ y tome la media $x$ de los $x_U$.
Los anchos por incidencia dan $t\ge Dx$.
Por concavidad y monotonía de $G_D$ la demanda total queda cubierta.

**Caso $\rho=0$.** Las dos rectas máximas se cortan y cubren los exteriores.
No queda otra recta en ninguna de las dos listas, porque estaría contenida
en la máxima opuesta. Las rectas interiores son parejas.
Ponga $L=n-a=b-1$. Las dos columnas dan
$$
           d_r=\min(r,L,n-1-r),\qquad L\le n/2 .
$$
En cualquier tope total entero $t<L$ se tiene
$\sum_r\min(d_r,t)=nt-t(t+1)\ge nt/2$.
Al ser interiores solo parejas, los grupos seleccionados piden a lo sumo
$nt/2$ por incidencia. Si $t\ge L$ basta la masa total.
Se completa el segundo criterio. $\square$


## 5. Aplicaciones con grupos interiores

Una consecuencia general de §3 para dos colores es la siguiente.
Hay $m$ centros de un mismo peso, y las rectas exteriores son marcadas
si tienen centro. Aparte una de cada color. Si la marcada tiene tamaño $a'$
y las marcadas tienen incidencia total $I$, basta que $I-a'\le n(m-1)$
para poder usar un grupo interior de ese color con ancho por incidencia.
En el otro color no hay límite de ancho. Se sigue pidiendo la condición
de frecuencias del §1 o una interpolación del hueco.
La garantía de los cortes vale por grandes que sean ambas rectas.
En particular, si $a=b$, se tiene $d_r=\min(r,2(n-a)-r)$.
Cada $W_g$ es entonces a lo sumo $2(m_g+\sum_f H_f-2)$.
También se pueden apartar todas las rectas exteriores incidentes con
un centro en cada extremo, con dos centros distintos.
En ese caso siempre caben los anchos de los grupos interiores si se
usa uno por base, por la disjunción de los rayos de cada centro restante.

**Dos columnas con muchos saltos repetidos entre ellas.**
Tome el plano afín de orden $q\ge11$ y $p\ge5$ con $2p\le q$.
Conserve cuatro paralelas completas, dos marcadas en un mismo centro y
dos sin marcar. En otras $2p$ direcciones distintas conserve de cada
recta solo un subconjunto de tamaño $l$, con $3\le l\le q-3$.
En $p$ de estas direcciones ponga un centro propio por dirección, incidente
con las $q$ rectas recortadas de ella. Las demás quedan sin centro.
Complete con parejas ordinarias. Se pueden tomar los $p+1$ centros
colineales, todos de igual peso. Como las líneas de una misma dirección
son disjuntas y entre direcciones se cortan a lo sumo una vez, esto da una
geometría simple. Hay $n=q^2$ exteriores.

En cada extremo coloque las dos rectas completas de un color en una columna.
La incidencia es $2q\le n$. Los saltos tienen longitudes
$2,4,\ldots,2(q-1)$ en ambos lados. Vale el §2.
En el interior hay dos grupos de $pq$ rectas de tamaño $l$, uno de cada
color, con anchos $\lceil pl/q\rceil\le p$. Se añade el grupo binario de
las parejas sin centro si hace falta. La suma de alturas interiores es
a lo sumo $2l-1$ y el hueco alcanza por lo menos $n-1-2(q-1)$.
Por tanto en los dos grupos no binarios
$$
                  W_g\le p+2l-3+2(q-1)\le p+4q\le pq .
$$
El caso queda cubierto incluso cuando $p$ crece.

Para estas mismas dos columnas no se puede usar la inserción conjunta
del §2 de Ancho. Los intervalos para insertar las longitudes dos y
cuatro de la segunda columna se tocan en tres.
Tampoco se pueden estabilizar esas dos columnas juntas por las franjas
de esa nota. Se debe disparar en dos y cuatro, lo que obliga a disparar
en tres. No queda sitio sin disparo en $[2,4]$.
Además el criterio de frecuencia simultáneo de Suavizado, sin apartar
nada, falla para cualquier agrupación por base. Un grupo con una recta
completa tiene altura $q-1$ y a lo sumo dos rectas de tamaño al menos
$q-1$. La frecuencia exigida desde cero sería al menos $q-2$.

**Dos rectas de un tercio del total exterior.**
Sea $q\ge11$ un orden de plano afín y $p\ge5$ con $2p\le q$.
Use tres conjuntos disjuntos de $q^2$ puntos exteriores.
Los dos primeros son sendas rectas, una de ellas marcada con un centro.
En el tercero use el plano afín. Conserve $2p$ direcciones completas,
de las que $p$ tienen un centro propio cada una.
Complete como antes con parejas sin centro y tome los $p+1$ centros
de igual peso. Las dos rectas de tamaño $q^2$ se colocan en los extremos.
El hueco baja en $q^2-1$ pasos seguidos al final, fuera de (1).
El §3 sí se aplica.

En el interior los dos grupos de rectas de tamaño $q$ tienen $pq$ rectas
cada uno y se usan anchos $\lceil p/3\rceil\le p$.
Hay además un grupo binario de parejas sin centro.
Por igualdad de las rectas apartadas,
$W_g\le2(p+2q-3)\le pq$ en los dos grupos no binarios.
De nuevo se obtiene el certificado.

También se pueden agregar dos rectas paralelas más de tamaño $q$ en
una dirección libre del tercer conjunto. Marque una en el centro de la
primera recta de tamaño $q^2$ y deje la otra sin marcar.
En este caso pida $q\ge17$ y $p\ge7$.
Aparte cada nueva recta en la misma columna que la de su color de tamaño
$q^2$. Se sigue aplicando §3. Cada columna ordenada tiene dos entradas de
cada valor $1,\ldots,q-1$ y una de cada valor $q,\ldots,q^2-1$.
Antes del primer uno el hueco sube de uno en uno. Desde el primer valor
$q$ de las columnas desciende de uno en uno. Solo quedan $2q-2$ filas
entre ambos tramos, por lo que en los dos grupos interiores no binarios
$$
                      W_g\le 2(p+2q-3)+2q-2\le pq.
$$
Esto cubre dos listas con más de una recta incluso cuando ambas tienen
un tramo largo de saltos consecutivos.

## 6. Controles

[Programa](control_dos_extremos_de_saltos.py) y
[registro](dos_extremos_de_saltos.log). Se usa Python 3.12 con aserciones
activas, sin dependencias externas.

- Para $2\le n\le8$ se toman todos los estados $A,C,A',C'$ con las dos
  mayorizaciones del §2, la condición (1) y el hueco original no negativo.
  Se comprueba la mayorización de los huecos por las sumas parciales
  ordenadas. Hay 43.788 casos.
- Para $3\le n\le17$ se toman listas de tamaños entre dos y $n-1$ con
  suma a lo sumo $n$, sin pedir realización geométrica. Se verifican
  (2), (3), (4) y la cota del máximo en las 87.861 parejas no ordenadas
  de listas no vacías con $\rho\ge1$, incluidas 42.016 que incumplen (1).
  En otros 64 casos de $\rho=0$ con una recta por lista se comprueba
  la capacidad para parejas.
- Para órdenes de plano afín $11,13,16,17,19,23,25,27,29,31$ se prueban
  los parámetros del §5. Se verifican las frecuencias y los 648.248
  cortes de 1.194 casos de la primera familia y 61 de la segunda, además
  de 40 de su variante final.

Los cálculos ilustran las pruebas a mano.

[Revisión independiente](REVISION_DOS_EXTREMOS_DE_SALTOS.md).
