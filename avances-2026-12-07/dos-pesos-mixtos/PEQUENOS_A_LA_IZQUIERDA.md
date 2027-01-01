# Los pequeños a la izquierda y un grupo inicial de grandes

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En la simplificación ponderada por multiplicidades de un matroide
$N$ de rango tres sin lazos, tomamos una recta de centros y
llamamos exteriores a los demás puntos. Fijamos $c\ge1$.
Los exteriores de peso mayor que $c$ son grandes y los otros
pequeños. Suponemos que hay $h\ge2$ grandes.

Usamos las listas de [Nivelar grandes](NIVELAR_GRANDES.md), NGR,
§2. Cada centro no simple da una lista de base $d$ igual a su peso,
agrupando a los exteriores por sus rectas por ese centro. Cada recta
sin centro da una lista de base cero cuyo único grupo de tamaño
mayor que uno es esa recta. Incluimos las libres de dos puntos.
Llamemos especiales a las listas que contienen un grupo con al
menos dos grandes. Un grupo mixto contiene tanto grandes como
pequeños.

**Teorema candidato PAI1, a mano.** Supongamos lo siguiente.

* En cada lista especial hay una pareja de grandes en un grupo
  y todo otro grande está separado de los demás grandes.
* Entre todas las listas especiales hay a lo sumo un grupo mixto.
  Si existe, contiene la pareja de grandes de su lista.

Entonces basta que haya suficientes centros de peso $c$ para que
el vector $h$ de independientes de $N^*$ sea una O-sucesión pura.
La cantidad suficiente depende solo de los pesos exteriores y de
$c$. Los grupos de pequeños son arbitrarios y tampoco se limitan
las listas no especiales ni los demás pesos de centros.

En particular, si hay tres grandes y en las listas especiales
todos los pequeños están siempre separados de los grandes salvo
en una recta que contiene al menos dos grandes, el resultado vale
sin condiciones sobre la comparación de pesos. Si los tres grandes
están en una recta basta
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.
En otro caso se aplica PAI1. En ausencia de grupos mixtos en
las listas especiales ya se disponía de
[Orden de parejas](ORDEN_DE_PAREJAS.md), ODP2.

## 2. Un criterio más amplio

Escribamos los grandes en un orden
$A_1,\ldots,A_{h-1},B$ y usemos las mismas letras para sus pesos.
Elijamos $2\le r\le h$. Cada lista especial ha de tener un solo
grupo con al menos dos grandes. Los grandes de ese grupo serán
$A_1,\ldots,A_{r-1},B$ en la primera lista especial y una pareja
en cada una de las restantes. Si $r<h$ pedimos
$$
   A_r\ge A_{r+1}\ge\cdots\ge A_{h-1},\qquad
   A_j\ge A_r\quad (2\le j<r).
$$
No se hace comparación alguna con $A_1$ ni $B$.

Al paso inicial con dicha primera lista siguen, para
$k=r,\ldots,h-1$, las listas especiales de las parejas siguientes
en este orden.
$$
         (A_k,B),\quad (A_{k-1},A_k),\quad (A_{k-2},A_k),\quad
                     \ldots,\quad (A_1,A_k).                      \tag{1}
$$
Tras la primera pareja se toman exactamente los índices
$k-1,\ldots,1$ en orden decreciente.
Así intervienen todas las listas especiales una sola vez,
por la unicidad de la recta de cada pareja.

Definimos una cantidad $H$, inicialmente cero. En el paso inicial
sube en $B+\sum_{j=2}^{r-1}A_j$. En cada ronda (1) sube en $A_k$
solo en el último paso. Es la altura adicional de $A_1$ en la
construcción siguiente.

**Teorema candidato PAI2, a mano.** Mantengamos las hipótesis
de orden y grupos grandes de este apartado. En cada lista especial
permitimos a lo sumo un grupo mixto, incluso con un solo grande.
Sea $G_t$ el conjunto de grandes de dicho grupo en el paso $t$,
vacío si no existe. Supongamos que se puede repartir el conjunto
de grandes entre los pasos en conjuntos $R_t$, permitiendo vacíos,
de modo que $G_t\subseteq R_t$ y al terminar cada paso se cumpla
$$
                H\le \sum_{i\le t} w(R_i)\le H+A_1,                \tag{2}
$$
donde $w$ suma pesos. Entonces vale la misma conclusión de PAI1.

Para deducir PAI1 se toma $r=2$ y se empieza por la pareja
del grupo mixto si éste existe. En el paso inicial se asignan
$A_1,B$ y al final de cada ronda $A_k$.
Los otros pasos reciben conjuntos vacíos. Siempre se alcanza
la cota superior de (2). El mismo reparto ampliado con todo el
grupo de grandes del primer paso sirve para $r$ mayor si los
únicos grandes de grupos mixtos aparecen allí.

## 3. Preparación y columnas de los grandes

Se elige un centro simple $p$ como pivote. Usamos el tablero y la
cuenta de NGR, §2, con una columna por exterior.
Denotemos por $D$ la suma de los pesos de los centros distintos
de $p$. La altura final de cada columna debe ser $D$ más la
suma de los pesos de los exteriores posteriores en el orden final.
Las edades son distancias mínimas avanzando arriba o a la derecha
hasta una marca.

Los centros simples sobrantes van al pie en capas ordinarias,
una por peso y con una marca en la esquina superior derecha de
cada rectángulo. Las listas no especiales se tratan primero por
SEG, §3. Las capas ordinarias usadas en las listas y los cambios
de orden emplean centros simples de peso $c$.
En adelante los pequeños van a la izquierda y los grandes a la
derecha. Para alcanzar ese orden inicial desde el de SEG usamos
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG3.
Al cambiar el primer elemento podemos usar la versión sin prefijo
fijo, pues en esta transición interviene la anchura total.
Se añade una capa ordinaria de protección en el orden de llegada.

### Pasos ordinarios y parejas

Midamos las alturas respecto del nivel común del pie, las bases
$d$ ya usadas y las alturas de las capas de centro simple ya usadas.
Llamemos *exceso* a lo que queda en cada columna.
En la parte de los grandes empezamos con el orden
$$
              A_1,\ldots,A_{r-1},B,A_r,\ldots,A_{h-1}
$$
y exceso cero. En la primera lista añadimos en cada columna de
grande la base $d$ y además, en las primeras $r$ columnas, la suma
de los pesos posteriores entre esas $r$. Marcamos las esquinas
superiores derechas de los rectángulos no vacíos.

Antes de cada ronda el orden es
$A_1,\ldots,A_{k-1},B,A_k,\ldots,A_{h-1}$. El sufijo desde $B$
está plano, con exceso cero. Intercambiamos $B,A_k$ en ese
sufijo, como se detalla más abajo.
En el primer paso de (1) se añade la base $d$ en todas las
columnas y se aumenta el exceso de $A_k$ en $B$.
En cada paso restante $(A_j,A_k)$ se añade la nueva base $d$
en todas las columnas y se aumenta el exceso de $A_j$ en $A_k$.
Se siguen marcando las esquinas de los rectángulos no vacíos.

Así, al acabar cada ronda, en el prefijo que termina en $B$ los
excesos son las sumas de los pesos siguientes de ese prefijo.
En la primera columna el exceso es precisamente $H$.
En todos los pasos salvo el cambio de orden y la entrada en el
primer paso de (1), las diferencias de alturas entre columnas
contiguas están entre cero y el ancho de la de la derecha.
En efecto tras $(A_k,B)$ las alturas de $A_{k-1},A_k$ son iguales.
Durante los siguientes pasos vale el cálculo de ODP, §2, ya que
la diferencia que se reduce queda en $A_{j}-A_k\ge0$ cuando
$A_j$ acaba de recibir el aumento y $j>1$. Se conserva la regla
de ODP para perfiles, con la suma de coordenadas de la esquina
asignada no decreciente arriba y a la derecha.

También podemos intercalar capas ordinarias de altura $c$ en las
columnas con los excesos existentes. Lo haremos para las operaciones
sobre los pequeños y para tener protecciones.

### Inserción de $A_k$ en cada ronda

En el sufijo plano movemos $B$ al final mediante RPDG3.
Después pasamos al final sucesivamente $A_{k+1},\ldots,A_{h-1}$.
El orden resultante es el requerido. Se usan capas de altura $c$
en la construcción de cada movimiento y, en paralelo, capas
ordinarias en las columnas anteriores al sufijo. Ponemos capas
ordinarias adicionales de altura total al menos $B+c$ antes
y después del cambio en todos los grandes.

En el sufijo se aplican directamente las reglas de RPDG3.
Cada marca del cambio tiene abscisa a distancia al menos $c$
desde el extremo de $A_{k-1}$. En efecto, en el primer movimiento
se usan sumas positivas de alturas $c$ o posiciones a partir
del ancho $A_k$, y en los siguientes $A_k$ queda primero.
Desde las capas ordinarias del prefijo se llega al destino del
borde en a lo sumo $c-1$ pasos verticales.
Las celdas anteriores a esa protección en $A_{k-1}$ ya tienen
como destino una esquina a altura no mayor que la base del
cambio en el sufijo por el exceso $B$ y la protección elegida.

Justo antes de $(A_k,B)$ sea $U$ la altura alcanzada en el
sufijo. La de $A_{k-1}$ es $U+B$. En ese paso las dos columnas
pasan a altura $U+B+d$. Las celdas nuevas de $A_{k-1}$ no
alcanzan las marcas anteriores del sufijo, que están a lo sumo a
altura $U$. Las esquinas nuevas y las posteriores en el sufijo
no mejoran el destino de las celdas anteriores en $A_{k-1}$.
En efecto durante ese paso la primera esquina del sufijo tiene
altura $U+B+d$ y las siguientes alcanzan por lo menos la misma
suma de coordenadas. Esto incluye el caso $d=0$, cuando el
primer rectángulo del sufijo sigue teniendo altura $B$.
Desde entonces se restablece la regla de perfiles del apartado
anterior. Basta el chequeo del extremo de $A_{k-1}$ para todos
los caminos que cruzan de izquierda a derecha.

## 4. Los pequeños y las tapas

En estos pasos se puede omitir la construcción de la izquierda
si no hay pequeños. De lo contrario se mantiene un perfil plano
en los pequeños entre pasos, con exceso igual a la suma de los
pesos de los $R_i$ ya usados. En las inserciones de grandes solo
se añaden a los pequeños las capas ordinarias correspondientes.

En el paso $t$ de base $d$ tomemos los grupos de pequeños que
quedan al borrar los grandes y eliminar los grupos vacíos.
El conjunto de pequeños del grupo mixto, si existe, va al final.
Los demás grupos se ordenan libremente. Numeremos las columnas
en ese orden y usemos $p_i$ para sus anchos.
Se puede cambiar el orden con capas ordinarias de altura $c$
porque $p_i\le c$ para todo $i$. En efecto el primer destino
de la capa siguiente está al menos a altura $c$ sobre la anterior
y compensa cualquier retroceso de abscisa.

Usamos una capa de protección al pie y luego el método de
[Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md), TEG, §§3–4.
En la primera escalera sobre los pequeños, cada altura es
$$
                     d+w(R_t)+\sum_{j>i}p_j .
$$
Se marcan las esquinas superiores derechas y se hacen los
siguientes cortes, siempre de abajo arriba y omitiendo alturas
cero.

1. Para $i$ fuera del grupo mixto se comienza por $d$ más la
   masa de los pequeños posteriores en su propio grupo. Siguen
   las tapas de los pequeños de grupos posteriores, una por cada
   uno con su propio peso. Luego se añaden las tapas de los
   elementos de $G_t$ con sus pesos en un orden fijado.
2. Para $i$ en el grupo mixto se comienza por $d+w(G_t)$ más la
   masa de los pequeños posteriores en su grupo.
3. En ambos casos se agregan las tapas de los elementos de
   $R_t\setminus G_t$ en un orden común.

En cada corte se marca la esquina superior derecha.
Los dos primeros puntos son exactamente los cortes de TEG si
se escriben los elementos de $G_t$ como columnas al final del
grupo mixto y después se retiran esas columnas. El argumento
de contacto de TEG sigue valiendo entre las que quedaron.
Las tapas del punto tres completan perfiles con suma constante
de coordenadas de las esquinas y no modifican los destinos de
los cortes anteriores.

Se realizan los intercambios de TEG entre todos los pequeños
con capas de altura $c$, terminando con la capa ordinaria de
protección. Estos intercambios parten de la misma escalera
que para una base $d+w(R_t)$ y los cortes interiores no los
afectan. Se vuelve al perfil plano con el nuevo exceso. En
paralelo, en los grandes la capa de protección inicial de los
pequeños va antes de su paso de base $d$, y las de intercambio
y cierre van después de ese paso.

### Contacto con $A_1$

En el borde derecho de los pequeños, entre los niveles de
referencia separados por $c$ se sube a lo sumo $c-1$ pasos.
En efecto durante los intercambios la esquina del extremo
derecho está marcada al terminar cada nivel, como en SEG, §3.
Toda marca de los grandes está a distancia horizontal al menos
$A_1>c$ de ese borde.

Queda la parte de altura $d+w(R_t)$ en la última columna de los
pequeños. Escribamos $U$ para el nivel común sin excesos al
terminar la protección inferior del paso, y $L,H$ para los
excesos de los pequeños y de $A_1$ justo en ese momento.
Sean $L',H'$ los nuevos excesos de ese paso.
Por (2), $L\ge H$, luego desde las celdas nuevas del borde
no se llega a las marcas previas de los grandes, todas a altura
a lo sumo $U+H$. La esquina del borde se alcanza a más tardar en
la fila $U+d+L'$. En el paso de los grandes las sumas de las
esquinas alcanzan al menos
$$
                          A_1+U+d+H'\ge U+d+L',
$$
tomando abscisa cero en ese borde. Esto se sigue de la regla de
perfiles de los grandes tras el paso, también si una esquina de
altura nueva cero se omite. Las marcas posteriores no mejoran
la distancia a esa esquina. Basta aplicar la comprobación de la
parte de grandes desde la primera columna, cuya cima de fila
$U+d+H'$ tiene una marca de la que no se reduce la suma de
coordenadas hacia las capas siguientes. En particular antes de
cada cambio de orden en un sufijo se pusieron las protecciones
del §3.

En el remate se añade en los pequeños la escalera de todas
sus parejas, en su último orden, como en ODP, §4. No se alcanza
ninguna marca de los grandes desde esa escalera porque al final
el exceso de los pequeños es la masa de todos los grandes.

## 5. Cuenta y cierre

Escribimos $[d]=1+\cdots+z^{d-1}$, $[0]=0$ y usamos $T$ de
NGR, §2. Cada grupo $F$ de una lista de base $d$ pide
$[d][w(F)]+T(F)$. Los centros simples usados en la construcción
piden el histograma de sus capas ordinarias, contabilizadas en
cada paso además de las contribuciones de los grupos.

En los grandes las columnas del primer paso y de las parejas
aportan exactamente la cuenta de los grupos al retirar los
pequeños, por la expansión de NGR, (7). Los intercambios de orden
aportan precisamente sus capas ordinarias por RPDG3.

En la izquierda, para los pequeños de un grupo $F$ sin grandes
las primeras alturas dan la cuenta del grupo. Para los pequeños
$P$ del grupo mixto la contribución de las primeras alturas es
$$
                   [d+w(G_t)][w(P)]+T(P).
$$
Junto con la cuenta de $G_t$ de la derecha se obtiene la del
grupo mixto completo.
Las tapas correspondientes a los grandes agregan sus productos
con los pequeños, salvo los de $G_t$ con $P$. Como los $R_t$
reparten los grandes y contienen los $G_t$ respectivos, quedan
contabilizadas exactamente las parejas de grande y pequeño
pendientes de las listas no especiales.
Las tapas entre pequeños y los descuentos de los intercambios
dejan pendientes los productos de las parejas internas de
pequeños de la lista. Al final, la escalera del remate cubre
todos los productos pendientes de pequeños, incluidas las parejas
de las listas no especiales. Ésta es la cuenta requerida en NGR.

La altura final de cada columna es $D$ más la suma de los pesos
posteriores en el orden final. Hay a lo sumo $\binom e2$ listas,
donde $e$ es la cantidad de exteriores. Las capas de intercambio
de TEG por paso son a lo sumo $\binom e2$, las protecciones y
los cambios por RPDG3 están acotados por los pesos exteriores y
$c$, y se descuentan a lo sumo $\binom e2$ centros no simples y
el pivote. Esto da la reserva afirmada y completa la prueba de
PAI2 y PAI1. $\square$

## 6. Control auxiliar

El [programa](control_pequenos_a_la_izquierda.py) usa la clase de
tableros del control de TEG y la comprobación de edades del de ODP.
Se ensayaron 135 tableros con dos a seis grandes, uno a cinco
pequeños y un primer grupo con dos a seis grandes. Se usaron
765 listas especiales, 315 rotaciones de sufijo y 20 grupos mixtos
formados por un solo grande y uno o más pequeños en rondas
posteriores a la lista inicial. En esos casos se difirió la
asignación de un grande a la ronda siguiente aprovechando la
holgura de (2). Se verificaron los numeradores previstos a partir
de las rectas en las 2 782 712 celdas.

El [registro](pequenos_a_la_izquierda.log) se reproduce con
Python 3.12 y aserciones activas.

~~~sh
python3 -B control_pequenos_a_la_izquierda.py | diff - pequenos_a_la_izquierda.log
~~~
