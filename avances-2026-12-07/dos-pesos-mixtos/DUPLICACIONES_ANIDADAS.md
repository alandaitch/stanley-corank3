# Duplicaciones anidadas con emparejamientos arbitrarios

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Familias y pesos

En la simplificación del dual de rango tres tomemos una partición
$$
                         T,A_1,\ldots,A_d,\qquad d\ge1 .
$$
El conjunto inicial $T$ es uniforme, no vacío, o una recta de tres puntos.
Cada capa $A_i$ consta de $4s_i$ puntos con $s_i\ge1$.
Para cada punto de las partes anteriores hay un emparejamiento perfecto de $A_i$.
En una misma capa esos emparejamientos no comparten parejas.
Cada pareja con su punto anterior forma una terna.
Las únicas rectas largas son esas ternas y, si corresponde, $T$.
No pedimos que se usen todas las parejas de la capa.

Tomemos pesos enteros positivos, que dan multiplicidades paralelas.
En $A_i$ sean $l_i,B_i$ el mínimo y el máximo. Pongamos
$$
 D_i=B_i-l_i,\quad R_i=\sum_{j>i}D_j,\quad
 R=\sum_{j=1}^d D_j .
$$
En todas las capas pidamos
$$
                              l_i\ge4R_i .                         \tag{1}
$$

**Teorema candidato DANX1.**
El vector $h$ de independencia del dual de la expansión es una O-sucesión pura
bajo (1) si los pesos de $T$ salvo a lo sumo uno alcanzan $4R$.
En particular, para una recta tomamos el orden $a,b,c$ con
$$
                          a,b\ge4R,                                  \tag{2}
$$
sin condición sobre $c$.

**Corolario candidato DANX2.**
Parta de una terna y haga cualquier sucesión de duplicaciones de Steiner.
Cada paso de $m$ a $2m+1$ puntos usa una factorización en emparejamientos perfectos
del grafo completo de los $m+1$ nuevos. Los emparejamientos se asignan en
cualquier orden a los $m$ puntos anteriores.
Se cumplen las hipótesis geométricas, con $|A_i|=2^{i+1}$, porque en cada paso
todas las parejas nuevas se cubren una vez.
Para todas las elecciones de las factorizaciones y las asignaciones
sirve la misma región (1) y (2).
En particular, si los $2^{d+2}-1$ pesos están entre $C$ y $C+E$ con $C\ge4dE$,
sirven todas las asignaciones, incluso las de pesos mutuamente distintos.
En efecto $R\le dE$ y todos los pesos alcanzan $4R$.
Además se puede elegir libremente un peso de la terna inicial.

Se incluyen las geometrías binarias truncadas de rango tres,
tomando las capas de una bandera.
También se incluyen las factorizaciones con muchas cadenas necesarias en
[Muchas cadenas de parejas](MUCHAS_CADENAS_DE_PAREJAS.md) cuando el tamaño es compatible.
En esa comparación solo se habla de las factorizaciones.
Aquí los pesos deben satisfacer (1) y (2).

## 2. Las filas

Insertamos en orden de capas **de afuera hacia adentro**,
$A_d,\ldots,A_1,T$. Dentro de cada parte decidiremos el orden más adelante.
En la fila de un centro disponemos en una palabra los rayos sobre
los puntos ya insertados. Una pareja es un bloque de dos puntos.
La masa de cada bloque es la suma de sus pesos.
Los cortes son las masas de prefijos de bloques, incluso el vacío y el total.
En la fila de un punto de $A_i$ aparecen sus emparejamientos en todas
las capas $A_j$ con $j>i$. Dentro de $A_i$ los puntos anteriores son individuales.
En efecto, la terna formada por el punto de la fila y otro de su capa,
si existe, usa un punto de una parte que aún no se insertó.

Usamos la regla de [Banderas de hiperplanos](BANDERAS_DE_HIPERPLANOS.md), §2.
Al pasar de la fila de un punto de peso $w$ a la siguiente, para cada corte $t$
debe existir un corte $t'$ nuevo que cumpla
$$
                           0\le t'-t\le w .                        \tag{3}
$$
Esto basta por inserción en un solo eje. Cada corte propio da un rectángulo
de lados $t,M-t$ si $M$ es la masa anterior.
El testigo de un corte propio también es propio.
La nueva escalera contiene la previa y las losas realizan la serie
por borrado y contracción, con todos los maximales en el grado requerido.
Las filas sin cortes propios dejan una losa vacía.

## 3. Intercalar las capas completas

En una capa $A_j$ cada lista de parejas tiene $2s_j$ masas
y media $\mu_j$ independiente del emparejamiento.
Hay un orden **alto** en el que cada suma de las primeras $r$ masas
está entre $r\mu_j$ y $r\mu_j+2D_j$.
El orden inverso es **bajo**, con desviaciones entre $-2D_j$ y cero.

En efecto, al restar la media se obtienen números de suma cero y amplitud
a lo sumo $2D_j$. Mantenga la suma en $[0,2D_j]$.
Añada un positivo que quepa si existe. Si ninguno cabe y queda un positivo,
cualquier negativo cabe por la cota de amplitud.
Si ya no hay positivos se termina sumando los términos restantes.
Es la regla de [Centros alternados](CENTROS_ALTERNADOS.md), §2.

Para las capas $j>i$ construya una sola lista, toda alta o toda baja.
En la lista de $A_{i+1}$ intercale la lista para $j>i+1$
exactamente después de sus primeras $s_{i+1}$ parejas.
Repita la regla recursivamente, usando la lista vacía para $i=d$.
Diremos que es la lista exterior de nivel $i$.
El nivel cero sirve en las filas de $T$.

En este orden intercalado, para un mismo índice $r$ de corte se usa
la misma cantidad de parejas de cada capa en todas las filas de ese nivel.
Esas parejas son un prefijo en su propia capa.
Por tanto, al comparar cortes de igual índice de una lista baja y otra alta
del mismo nivel, el corte alto menos el bajo está en $[0,4R_i]$
con $R_0=R$.
Entre dos listas altas el valor absoluto de la diferencia es a lo sumo $2R_i$.

## 4. Dentro de una parte

En cada capa empiece con fila baja y alterne baja, alta, baja, alta.
La última es alta porque el tamaño es par.
En la fila use la lista exterior del nivel de la capa para ese punto
y a los lados dos palabras de puntos individuales ya insertados de la propia capa.
Las dos palabras empiezan vacías.

Al pasar de baja a alta, agregue el punto recién insertado inmediatamente
a la derecha de la lista exterior nueva.
Al pasar de alta a baja, agréguelo inmediatamente a la izquierda.
Se conservan las palabras anteriores a cada lado, sin alterar su orden.
Los cortes de los tramos laterales encuentran cortes con aumento cero
o con aumento igual al peso $w$ del punto.
En el tramo central el primer paso usa aumentos en $[0,4R_i]$,
el segundo en $[w-4R_i,w]$. Basta (1).

La misma receta sirve para $T$ uniforme empezando con fila baja.
Deje último el punto eventualmente exceptuado.
En el caso de la recta las primeras dos filas de $T$ siguen la receta
en el orden $a,b$, con la primera desigualdad de (2).
La última se trata en el §6.

## 5. Una letra trasladada al cambiar de capa

Fijemos la primera fila de la parte que sigue a $A_i$.
Su centro y los emparejamientos completos de la fila ya están elegidos.
La lista es baja y tiene la forma
$$
                           P, F, S ,
$$
donde $P,S$ son las dos mitades de la lista de parejas de $A_i$
y $F$ es la lista exterior de nivel $i$.
Vamos a elegir el orden de inserción de $A_i$ para llegar a esa fila.

En la última fila de $A_i$, antes de insertar su último punto $x$,
la palabra izquierda tiene $2s_i-1$ letras y la derecha $2s_i$.
En efecto se hicieron $4s_i-1$ cambios de fila, empezando con una
adición a la derecha y alternando.
Se puede prescribir cualquier orden de las letras de ambos lados,
pues el §4 determina, para cada posición, en qué turno se agregó.
Elija como $x$ un máximo de $A_i$ y escriba $w=w_x$.

Para comprobar esta única transición leamos ambas filas de derecha a izquierda.
Invertir las dos listas conserva (3), pues cambia el avance $d$ en $w-d$.
Renombremos los tramos en el sentido de lectura de modo que la fila nueva
sea otra vez $P,F,S$.
Así $F$ es alta en esta lectura y la lista exterior anterior $G$ es baja.
La fila anterior debe tener $2s_i$ letras individuales antes de $G$
y $2s_i-1$ después.

Abra las parejas de $P,S$ en letras, en cualquier orden dentro de cada pareja.
Llame $U,V$ a las palabras abiertas.
Prescriba los dos tramos individuales de la fila anterior como sigue.

1. Si $x$ está en $V$, use $U,G,V\setminus x$.
2. Si $x$ está en $U$, llame $y$ a la primera letra de $V$.
   Use $U\setminus x,y,G,V\setminus y$.

La supresión de una letra conserva el orden de las demás.
En ambos casos, si se omiten $G,F$, la lista anterior es la nueva abierta
sin $x$. En los cortes individuales anteriores a la lista central,
hasta la posible letra trasladada, use la regla siguiente.
Si el corte de la palabra abierta se encuentra antes de $x$,
tome el final de su pareja si se partió alguna.
El aumento es cero o el peso de una letra, a lo sumo $w$.
Si se encuentra después de $x$, use el comienzo de la pareja partida,
o el propio corte si es una frontera.
El aumento es $w$ menos cero o menos el peso de una letra.
Cuando hay dos ubicaciones por la supresión se puede tomar cualquiera
que esté en el tramo correspondiente.
La misma regla se aplica a los cortes después de la lista central,
pues en ambas filas ya se sumó la masa completa de esa lista.

En particular, en el segundo caso, inmediatamente antes de la letra
trasladada $y$, el fin de $P$ sirve con aumento $w$.
Tras $G$, un corte que ya incorpore una letra de $V$ sin $y$
ha alcanzado al menos el final de la primera pareja de $S$ en la palabra nueva abierta.
Por eso la regla anterior no necesita un corte dentro del tramo central.

Queda el tramo central, incluidos sus extremos y el corte tras la posible $y$ trasladada.
Su comienzo avanza cero en el primer caso y $w-w_y$ en el segundo.
Al comparar $G$ con $F$ por índice se añaden de cero a $4R_i$.
En el primer caso $4R_i\le w$. En el segundo $4R_i\le w_y$ por (1).
Así se cumple (3) en los dos casos.

Las decisiones se toman desde $T$ hacia afuera antes de ejecutar la pila.
El orden de $T$ fija su primer punto. Con él se escogen las dos mitades
de $A_1$ y se determina el orden de los puntos de $A_1$ por el argumento anterior.
Esto fija el primer punto de $A_1$ y permite hacer lo mismo en $A_2$.
Se continúa hasta $A_d$. En la última fila de la recta, si existe, usaremos el ajuste del §6.
Para las demás se puede fijar de antemano un orden alto o bajo
para cada emparejamiento de cada punto según el signo que le corresponde.
Al asignar el orden de un nuevo grupo de puntos solo se usan las mitades
del primer emparejamiento de la parte anterior, ya decidido.
Las demás listas exteriores pueden elegirse una vez determinados los puntos.

## 6. Cerrar la terna de partida

En esta sección escribiremos $R_1$ para la suma de amplitudes después
de la primera capa, de modo que $R=D_1+R_1$ y $l_1\ge4R_1$.
Sean $F,G$ las listas exteriores de las filas segunda y tercera de $T$.
Tome $F$ alta y $G$ baja. Sus $m$ parejas tienen la misma masa total $L$.
Escribimos $F_j,G_j$ para las sumas de las primeras $j$ parejas,
incluidos los extremos cero y total.

La segunda palabra es $F$ seguida de la letra de peso $a$.
Los cortes propios son $F_1,\ldots,F_m=L$.
Para la tercera fila debemos realizar las parejas de $G$ y el bloque $a+b$.
Pongamos $p,q$ para la menor y la mayor masa de pareja de $G$
en $A_1$ únicamente. Podemos dejar al final de $G$ una pareja de masa $q$.
En efecto, en el orden alto antes de invertirla se puede comenzar con un máximo.
Si las masas son todas iguales la elección es indiferente.

### Caso $q>b$. Heredar la última esquina

La idea de conservar la esquina viene de la instancia de IA que estudió
[Dos cuartetos binarios](DOS_CUARTETOS_BINARIOS.md).
En la última fila, de masa $M=L+a+b$ antes de insertar el punto final,
use rectángulos con estos pares de lados, en el orden indicado.
$$
       (b+G_j,L+a-G_j) \quad (0\le j<m),\qquad (L,a).
$$
Las primeras coordenadas crecen estrictamente porque $G_{m-1}=L-q$.
Las segundas decrecen estrictamente.
Los cortes $F_j$ con $1\le j<m$ usan el rectángulo de igual índice.
En efecto $0\le b+G_j-F_j\le b$ por $b\ge4R$.
La esquina $(L,a)$ continúa exactamente la del corte $F_m$.
La fila nueva contiene entonces toda la escalera anterior.

La esquina continuada tiene suma $M-b$ y ya no da un maximal global,
pues tiene la misma posición en la losa anterior, que está encima.
Las demás tienen suma $M$. Así se conserva la pureza.

Verifiquemos la serie sin suponer pureza de esta última sección.
Para lados sucesivos $(x_j,y_j)$ de una escalera, con $x$ creciente
e $y$ decreciente, la serie multiplicada por $(1-t)^2$ es
$$
        1-\sum_j t^{x_{j-1}+y_j}+\sum_j t^{x_j+y_j},
$$
donde la primera suma incluye la entrada y la salida
(con $x_{-1}=0$ e $y$ final cero) y la segunda solo las esquinas.
Se obtiene al sumar las franjas de anchos $x_j-x_{j-1}$.
Aquí los exponentes de signo negativo son
$$
                M-b,\quad M-(G_j-G_{j-1})\ (1\le j\le m),
                       \quad M-(a+b).
$$
La esquina continuada cancela el término $M-b$.
Quedan $m$ términos positivos en grado $M$ y los negativos esperados
para la escalera ordinaria de las parejas de $G$ y el bloque $a+b$.
La serie es la misma, lo que concluye esta rama.
Es una aplicación de [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3.

### Caso $q\le b$. Dos maneras de elegir el último orden

Las dos ramas siguientes fueron propuestas durante la revisión por otra instancia de IA.
Solo se usan filas ordinarias.

**Si $p>4D_1$**, mueva la última pareja de $G$ al principio
y deje $a+b$ al final.
Para el corte $F_j$, $1\le j<m$, use $q+G_j$.
En el §3 se puede sustituir la cota $2D_1$ de desviación en la capa
de $G$ por la amplitud real $q-p$, aplicando la regla con esa amplitud.
Así
$$
                0\le F_j-G_j\le 2D_1+q-p+4R_1\le q .
$$
En la última desigualdad usamos $p>4D_1$ y $p\ge2l_1\ge8R_1$,
luego $p\ge 2D_1+4R_1$ por promedio.
Como $q\le b$ se cumple (3).
El corte $F_m=L$ encuentra su igual tras todas las parejas.

**Si $p\le4D_1$**, las masas posibles de subconjuntos de las parejas
de $G$ en $A_1$, ordenadas de cero al total, tienen saltos de a lo sumo $4D_1$.
En efecto, empiece con cero y $p$. Cada nuevo peso $u$ sustituye la lista
de masas $S$ por la unión de $S$ y $S+u$.
Los saltos internos ya tienen la cota y la posible separación entre
los dos intervalos es $u-\max S\le q-p\le2D_1$.

Sea $H$ la masa de la primera mitad de las parejas de $A_1$ en $F$.
Queda en esa capa al menos $2s_1l_1\ge4R_1$.
Elija la menor masa de subconjunto que alcanza $H+4R_1$.
Es de la forma $H+e$ con
$$
                         4R_1\le e\le 4R_1+4D_1\le b .
$$
Coloque esas parejas primero en la nueva fila, seguidas de la lista
baja completa de las capas desde $A_2$, las otras parejas de $A_1$
y al final el bloque $a+b$.

Para los cortes de $F$ de su tramo central, incluidos los dos extremos,
use el mismo índice dentro del nuevo tramo central.
El avance está en $[e-4R_1,e]$ por los prefijos del §3.
Esto vale también si el tramo central es vacío.
Para los cortes anteriores al tramo use la primera suma nueva que los alcance.
Existe en el primer grupo de parejas, con saltos a lo sumo $q\le b$.
Para los cortes posteriores, si el nuevo final del tramo central aún los alcanza,
ese final sirve porque adelantó solo $e$. Si no, use el primer corte posterior
que los alcance, otra vez con saltos de a lo sumo $q$.
Esto incluye el último corte $L$ y concluye la prueba.


## 7. Controles

El [programa](duplicaciones_anidadas_v2.py) usa la verificación de
[Tres rayos](asignar_tres_rayos.py).
El [registro](duplicaciones_anidadas_v2.log) discrimina los dos casos del §5.
En cada línea de cierres se cuentan herencia, rotación y elección por subconjunto,
en ese orden.
Hubo 234 ensayos de pilas con 84 276 sitios en total.
Se usaron núcleos uniformes o una terna, hasta cuatro capas,
emparejamientos circulares permutados y emparejamientos binarios.
En el cierre hubo 81 herencias, 18 rotaciones y tres elecciones por subconjunto.
Se cotejaron las parejas reales con las filas, las ventanas y la cantidad de sitios.
En 192 ensayos se verificó además toda la serie por barrido de columnas.
En los 42 ensayos del grupo de pesos distintos se omitió ese barrido
por el tamaño de la masa.
Los controles son auxiliares y no se usan en la demostración.

La [revisión de la nota](REVISION_DUPLICACIONES_ANIDADAS.md)
y la [revisión adicional del cierre](REVISION_DUPLICACIONES_ANIDADAS_SEIS.md)
incluyen controles separados.
