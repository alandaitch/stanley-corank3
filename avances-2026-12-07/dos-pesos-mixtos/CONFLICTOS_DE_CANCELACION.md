# Cuándo deben cambiar las rectas o las cancelaciones de un disco

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Ensayos que se pueden comparar

Sea $N$ simple de rango tres sobre $m$ puntos.
Por $p$ pasan $f_p$ rectas.
Use discos estrictos de [Flujos de caras](FLUJOS_DE_CARAS.md), §§1–4.
Llamaremos nodos a sus caras en el grafo dual interior.
Cada arista interna tiene dos extremos distintos.
Su peso es positivo y estrictamente menor que la masa de ambos extremos.

Para cada punto $p$ tome un ensayo con pesos enteros positivos, propios de ese ensayo.
Se requiere
$$
                    a_p>r_p,\qquad r_p=\sum_{x\ne p}a_x .             \tag{1}
$$
Para comparar ensayos basta que tengan el mismo grafo dual interior abstracto.
Fije las identificaciones de nodos y aristas, preservando extremos.
Se permiten aristas paralelas, distinguidas entre sí.
Para la primera cota se permiten distintos dibujos planos sin cruces.
En el resultado con borde se mantiene el mismo disco combinatorio con sus tres arcos.
El dibujo geométrico y las cantidades de las salidas pueden cambiar siempre.

En cada ensayo marque el perfil completo de la geometría.

- Un nodo por recta $L$, de masa $w_L=\sum_{x\in L}a_x$.
- $f_x-1$ aristas por punto $x$, de peso $a_x$.
- Una biyección de los demás nodos con las demás aristas internas.
  Cada nodo de cancelación tiene la misma masa que su arista emparejada.

Las asignaciones dentro de cada lista son inyectivas, contando las aristas con sus multiplicidades.
**Todos los marcados pueden cambiar** entre ensayos.
En particular no se presupone qué aristas representan puntos.
Si las masas de recta y los pesos de punto no coinciden, el perfil garantiza algún marcado.
En los ensayos con coincidencias pedimos explícitamente que exista un marcado completo.

Llame grande a un nodo o arista interna de masa o peso al menos $a_p$ en el ensayo de $p$.
En cada nodo grande registre como etiqueta la recta representada o la arista emparejada.
Se distinguen ambas clases de etiquetas.
Una pareja de puntos distintos $p,q$ tiene **conflicto** si ocurre alguno de estos hechos.

- La recta $pq$ ocupa nodos distintos en los dos ensayos.
- Algún nodo grande en ambos ensayos tiene etiquetas distintas en ellos.

No se compara la asignación de puntos a aristas.

**Teorema candidato a mano.**
Sea $S$ un conjunto sin conflictos entre sus puntos y de rango tres.
En la restricción a $S$, sea $v$ el número de rectas,
$e=\sum_{p\in S}(f_p(S)-1)$ y $\rho$ el mínimo de rectas que cubren $S$.
Entonces
$$
                               e\le 3v-6 .                            \tag{2}
$$
Si se conserva el disco con sus arcos y hay $D$ nodos en total, suponga además
$$
                               a_p>D r_p                              \tag{3}
$$
en cada ensayo de $S$.
Entonces se obtiene el grafo de árboles con tres salidas por punto de
[Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md), §2.
En particular
$$
                              e\le 3(v-\rho).                         \tag{4}
$$

La consecuencia del §4 para planos proyectivos cuantifica los cambios necesarios.
Cuando las posiciones de las rectas están fijas, solo cuentan cambios de arista emparejada.
El resultado es complementario al de [Rectas sin asignar](RECTAS_SIN_ASIGNAR.md).
Allí podían permutarse las rectas y se fijaban las aristas de punto y las parejas de cancelación.
Aquí se permite cambiar todo el marcado y se cuenta en qué pares de ensayos cambia.
No se excluye la existencia de otros discos ni se decide la conjetura de Stanley.

## 2. Árbol grande de un ensayo

Usamos la desigualdad de [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md), §3.
Para todo conjunto no vacío de nodos $U$ se tiene
$$
 W(U)=\sum_{F\in U} M_F-\sum_{l\text{ interna a }U}d_l
                           \ge\max_{F\in U}M_F.                       \tag{5}
$$
Se aplica en cada ensayo por separado.
No requiere conservar el marcado entre dos ensayos.
El siguiente argumento adapta los umbrales finitos de la
[revisión de Rectas sin asignar](REVISION_RECTAS_SIN_ASIGNAR.md), §2.

Llame $T_p$ al subgrafo formado por todos los nodos y aristas internas grandes del ensayo de $p$.
Por (1) las únicas rectas grandes son las que pasan por $p$.
Las aristas grandes asignadas a puntos son exactamente las $f_p-1$ de $p$.
Cada cancelación aporta un nodo y una arista al subgrafo, o ninguno de los dos.
Hay por tanto una arista menos que nodos.
La suma de masas menos pesos, dentro de $T_p$, vale
$$
            f_p a_p+r_p-(f_p-1)a_p=a_p+r_p .
$$
En efecto cada otro punto pertenece a una única recta por $p$.

En cada componente esa diferencia vale al menos $a_p$ por (5).
Omitir las aristas pequeñas con ambos extremos en la componente solo aumenta la diferencia.
Como $a_p+r_p<2a_p$, hay una única componente.
Así $T_p$ es un árbol.

Además cada nodo pequeño tiene masa a lo sumo $r_p$.
Si no, el mayor de los pequeños sería de cancelación.
Ambos extremos de su arista emparejada tienen masa estrictamente mayor y serían grandes.
Aplicando (5) al conjunto de nodos grandes, al restar también esa arista,
se obtendría $W<a_p$, absurdo.

Bajo (3), los nodos pequeños no pueden recibir todas las salidas de un arco.
La suma de sus masas es a lo sumo $D r_p$.
En un mismo color cada nodo recibe a lo sumo su masa.
Las salidas del arco suman $a_p+r_p>D r_p$.
Así el árbol $T_p$ tiene una salida en cada arco.

## 3. Intersecciones sin conflicto

Sea $p,q$ una pareja sin conflicto.
En ambos ensayos un mismo nodo grande que representa una recta debe representar la misma recta.
Solo puede tratarse de la recta $pq$.
Hay a lo sumo un nodo común de ese tipo.

Tampoco puede haber un nodo común de cancelación.
Si lo hubiera, elija entre ellos uno de masa máxima **en el ensayo de $p$**.
Por ausencia de conflicto, su arista emparejada es la misma en ambos ensayos.
Es grande en los dos.
Sus extremos son dos nodos comunes distintos y ambos pesan estrictamente más en el ensayo de $p$.
No pueden ser de cancelación por maximalidad.
Pero a lo sumo hay un nodo común de recta.
Es una contradicción.

Por la primera cláusula de la definición de conflicto, la recta $pq$ ocupa el mismo nodo.
Ese nodo es grande en los dos ensayos.
Por tanto los árboles se cortan exactamente en ese nodo, sin compartir aristas.
Aquí no se ha necesitado identificar las salidas.

Cuando se cumple (3) en el mismo disco, basta la segunda cláusula.
En efecto, los dos árboles con las salidas elegidas en el §2 se tienen que cortar.
Un subárbol mínimo que une las tres salidas de uno de ellos separa el disco.
Cada región restante alcanza a lo sumo dos arcos abiertos del borde.
El segundo árbol necesita los tres, luego hay algún nodo común.
Las salidas pueden dibujarse hasta posiciones interiores de los arcos.
Si dos árboles usan una misma salida, ya comparten su nodo.
Por el argumento anterior, sin la segunda clase de conflicto el nodo común representa $pq$ en ambos.

Ahora considere todo $S$ del teorema.
Cada recta $L$ que contiene al menos dos puntos de $S$ tiene un único nodo compartido.
En efecto todos los ensayos de $p\in S\cap L$ colocan $L$ en la misma posición,
comparándolos de dos en dos.
Dos rectas así no pueden usar un mismo nodo.
Bastaría comparar un ensayo de cada una, o usar la inyectividad si fuera el mismo ensayo.
Así hay un nodo por cada recta de la restricción.

Dibuje la unión de los árboles en el grafo interior común.
Los árboles de puntos distintos solo se encuentran en los nodos compartidos recién descritos.
En cada árbol contraiga las aristas necesarias para dejar solo esos nodos,
sin identificar dos de ellos.
Por ejemplo, mientras quede un nodo no compartido, contraiga una arista que lo toque.
Hay siempre algún nodo compartido en cada árbol.
Las contracciones conservan la planitud y no alteran otro árbol.
Si hay salidas marcadas en el borde, consérvelas al contraer dentro del disco.

Queda un árbol por punto $p$ sobre las $f_p(S)$ rectas que lo contienen.
El grafo interior es simple porque cada árbol es simple y dos árboles solo comparten un nodo.
Es conexo porque todos los árboles se tocan de dos en dos.
Tiene $v\ge3$ vértices y $e$ aristas.
Por Euler vale (2).
Con las salidas de los tres arcos tenemos el grafo de árboles de la referencia.
Su §5 da (4).
Esto demuestra el teorema. $\square$

## 4. Cuántos conflictos necesita un plano proyectivo

Para un plano proyectivo de orden $q\ge2$ ponga $m=q^2+q+1$.
Para (1) use
$$
              K_0=\min\left(m,\left\lfloor\frac{3m-6}{q}\right\rfloor\right).
$$
Cuando se cumple (3) en un mismo disco con sus arcos, use en cambio
$$
              K_1=\max\{k\le m:qk+3\lceil k/(q+1)\rceil\le3m\},
$$
donde el máximo es sobre enteros no negativos.
Ambos límites son a lo sumo $3q+2$.

Sea $K$ el límite que corresponda.
No puede haber más de $K$ puntos sin conflictos entre sí.
Esto es inmediato si son colineales, pues $q+1\le K$.
En otro caso llame $k$ a su cantidad y $v_1$ al número de rectas que contienen exactamente uno.
Contando incidencias,
$$
 e=qk-v_1,\qquad v\le m-v_1,\qquad \rho\ge\lceil k/(q+1)\rceil.
$$
En (2) se obtiene $qk\le3m-6-2v_1$.
En (4) resulta $qk+3\lceil k/(q+1)\rceil\le3m-2v_1$.
Esto prueba las cotas anunciadas.

Sobre los $m$ puntos trace una arista por cada pareja con conflicto.
Sea $C$ su cantidad, contando cada pareja una sola vez.
Entonces
$$
                          C\ \ge\ \left\lceil
                        \frac{m(m-K)}{2K}\right\rceil .                \tag{6}
$$
En efecto, ordene los puntos al azar y elija cada punto que precede a todos sus vecinos.
No hay conflictos entre los elegidos.
Si $\delta_p$ es el número de vecinos en este grafo,
por esperanza y Cauchy resulta
$$
                   K\ge\sum_p\frac1{1+\delta_p}
                     \ge\frac{m^2}{m+2C}.
$$
Así la cota inferior de (6) crece como $q^3/6$.
También $C\ge m-K$, pues quitando un extremo de cada conflicto queda un conjunto sin conflictos.

**Refuerzo para $q=3$ propuesto en la revisión.**
Con (3) en un mismo disco se puede reemplazar $K_1=10$ por $9$.
Si $k=10$, las desigualdades de (4) exigen $v_1=0$ y $\rho=3$.
Tres rectas cubren diez puntos solo si son concurrentes y su unión es el conjunto entero de diez.
Pero la cuarta recta del haz toca esa unión solo en el centro.
Contradice $v_1=0$.
En consecuencia $C\ge13-9=4$ en este caso.

Los ensayos pueden ser finitos y explícitos.
Para (1) basta dar peso $m$ al punto del ensayo y uno a los otros.
Para (3) sirve peso $1+D(m-1)$ en él y uno en los otros.
En ambos casos las dos masas de rectas son $q+1$ y $q+a_p$.
Ninguna coincide con un peso de punto, así que se puede marcar cualquier disco con el perfil.
Si se usan discos con a lo sumo $3h$ aristas internas, basta tomar $D=2h+1$ como cota.
En efecto el perfil da $D-1+h$ aristas internas, con $h=1-m+\sum_L(|L|-1)$.
La comparación de (3) exige conservar el disco y sus arcos al repetir los ensayos.
No se afirma que una reducción de discos aplicada por separado conserve esa propiedad.

## 5. Solo se fijan las rectas

Suponga ahora que cada recta ocupa un nodo fijo.
Todas las aristas internas quedan libres, tanto las asignadas a puntos como las de cancelación.
Para un nodo de cancelación $F$, sea $b_F$ el número de ensayos en los que es grande.
Sea $b_{F,l}$ el número de esos ensayos en los que está emparejado con la arista $l$.
Entonces, en un plano proyectivo,
$$
       \sum_F\left(\binom{b_F}2-\sum_l\binom{b_{F,l}}2\right)
                      \ \ge\ C\ \ge\ \left\lceil\frac{m(m-K)}{2K}\right\rceil .       \tag{7}
$$
En efecto, ahora todos los conflictos se deben a cambios de pareja en nodos de cancelación.
La primera suma de (7) cuenta cada conflicto en todos los nodos donde ocurre.
Si cada nodo que cambia de pareja es grande en a lo sumo $b\ge2$ ensayos,
se necesitan al menos $C/\binom b2$ de esos nodos.
Sin controlar $b$, (7) cuenta parejas de ensayos, no nodos distintos.

Si se conservan también las parejas de cancelación, desaparecen todos los conflictos.
Con (3), para cualquier geometría de rango tres se obtiene entonces el grafo de árboles completo.
Por [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md), §4, ese grafo permite todos los pesos
sin cancelaciones y con asignaciones de puntos fijas.
Esa plantilla universal puede usar otro disco.
En sentido inverso, una plantilla con las rectas y las parejas fijas que admite todos los pesos
admite en particular los ensayos de (3).
Así, al fijar las rectas y las parejas de cancelación,
permitir cualquier permutación de las aristas de puntos no amplía la clase universal.
Este corolario permite una asignación de puntos distinta en cada ensayo.

En Fano se tiene $K_1=6$ y (6) obliga al menos a un conflicto.
Para $q\ge3$ ya se obtiene $K_0<m$ sin usar salidas comunes.
En estos planos no basta una sola plantilla con rectas y cancelaciones fijas,
aun dejando libres las aristas de punto.
Más generalmente hacen falta al menos $\lceil m/K\rceil$ plantillas de este tipo
para cubrir todos los pesos.
Para (3) y una lista finita de plantillas use el mayor $D$ de la lista al elegir los ensayos.
Cada plantilla sirve en a lo sumo $K$ de ellos, por la ausencia de conflictos internos.

En cambio, si también se cambian las posiciones de las rectas,
puede haber muchos conflictos debidos solo a ese cambio.
No se deduce que deba cambiar el grafo sin marcar.

## 6. Controles y distinción entre cambios de marcado y de disco

El [programa](control_conflictos_de_cancelacion.py) y su
[registro](conflictos_de_cancelacion.log) verifican los conteos del §4
en las $92$ restricciones de rango tres de Fano y las $8035$ de $\mathrm{PG}(2,3)$.
También se calculan las cotas para siete órdenes de planos.

En Fano se usa el grafo de filas de [Flujos débiles](FLUJOS_DEBILES.md), §7,
con un punto de peso $1000$ y los otros seis de peso uno.
Tras contraer incidencias con igualdad quedan once nodos y dieciocho aristas internas.
Se comprueban el perfil, los cortes de los tres colores y (5) en los $2048$ subconjuntos.
El árbol grande tiene tres nodos y dos aristas.

Todos los ensayos de punto tienen los mismos datos numéricos del perfil.
Se pueden asignar las tres rectas de mayor masa a los tres nodos grandes
y las dos aristas de peso $1000$ al punto correspondiente en cada ensayo.
El resto del marcado se completa por masas.
Los tres nodos grandes son los mismos en cada ensayo.
Dos puntos comparten una sola recta, así que hay conflicto en las $21$ parejas.
Esto ilustra que con marcados completamente libres la cota (6) puede cumplirse
aun cuando el mismo grafo sirva en todos esos ensayos.

Estos controles finitos no intervienen en la demostración.
