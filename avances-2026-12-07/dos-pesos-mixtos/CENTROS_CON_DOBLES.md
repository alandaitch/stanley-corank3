# Centros con dobles y unitarios en el tablero de un punto

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ un matroide sin lazos de rango tres. Los puntos de la
simplificación tienen pesos iguales a las multiplicidades de las
clases paralelas. Fijemos un punto $p$ de peso arbitrario.
Trabajamos con los demás puntos. Los rayos son las rectas por
$p$ después de quitar $p$. Las transversales son las rectas que
evitan $p$, incluidas las de dos puntos.

**Teorema CCD1.** Para cada entero fijo $k\ge2$ existe $B(k)$
con la siguiente propiedad. Supongamos que toda transversal
tiene masa a lo sumo $k+2$. Basta que se cumplan las dos
condiciones siguientes para que el vector $h$ de independientes
de $N^*$ sea una O-sucesión pura.

1. Hay al menos $B(k)$ puntos de trabajo de peso uno o dos en
   total.
2. Fuera de cada rayo hay al menos $B(k)$ puntos de trabajo.

Es suficiente que abunden los puntos de esos pesos, incluso si
las incidencias de todos ellos son pocas en comparación con
la cantidad total de puntos. No se exige que se distribuyan
entre varios rayos.

Usamos [Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT,
[Incidencias sin cota](INCIDENCIAS_SIN_COTA.md), IS,
[Exterior sin cota](EXTERIOR_SIN_COTA.md), EX,
[Parches con dobles](PARCHES_CON_DOBLES.md), PA, e
[Incidencias con dobles](INCIDENCIAS_CON_DOBLES.md), ID.

Supongamos lo contrario y tomemos una sucesión de contraejemplos
en que ambas cantidades mínimas del teorema tiendan a infinito.
Se admiten subsucesiones. Sean $n$ la cantidad de puntos de
trabajo y $e$ el mínimo número de ellos fuera de un rayo.
Cada punto de trabajo pesa a lo sumo $k+1$ y pertenece al menos
a $e/(k+2)$ transversales.

Por CT, §2, basta realizar el histograma
$$
       q=\sum_L T_L,\qquad T_L=\sum_{i<l}[a_i][a_{i+1}+\cdots+a_l],
       \qquad [a]=1+t+\cdots+t^{a-1},
$$
donde $L$ recorre las transversales y $a_1,\ldots,a_l$ sus pesos,
en cualquier orden. El tablero tiene franjas consecutivas de
anchos iguales a las masas de los rayos, cada una de altura igual
a la suma de las masas posteriores. Podemos elegir el orden.
Las edades son las distancias mínimas a las marcas avanzando hacia
arriba y a la derecha. Para un vector $v$ escribimos
$\delta(v)=2v_0-v_1$. En $T_L$ este déficit cuenta los puntos
unitarios de $L$.

Si la cantidad de unitarios tiende a infinito se aplica la prueba
de EX en su versión para el tablero de un punto. Precisemos la
reducción. Si las incidencias de unitarios divididas por $n$
tienden a infinito, se cumplen las hipótesis desde (3) de IS
para el tablero de CT. De lo contrario podemos suponerlas $O(n)$.
Cada unitario tiene al menos $e/(k+2)$ incidencias, por lo que
$e=o(n)$. En el rayo de $n-e$ puntos hay una cantidad de
unitarios que tiende a infinito, pues cada unitario exterior
tiene al menos $n-e$ incidencias. Son las hipótesis de EX desde
la elección de la recta larga en el §1, con el rayo mayor como
conjunto de centros. La masa exterior está entre $e$ y $(k+1)e$.
Los otros rayos suman $e$ incidencias de puntos. En este tablero
el vector de trabajo es exactamente $q$ y la longitud de los
polinomios de las buenas está acotada por $k+1$. Para la notación de esas notas se toma
$s=k+1$ y hay $n+1$ puntos contando a $p$. El mínimo exterior
coincide con $e$ desde cierto término. En efecto la recta por
$p$ del rayo mayor tiene $n-e+1$ puntos, mientras que las
transversales tienen tamaño acotado. Si $p$ es unitario añade
solo $O(n)$ al recuento de incidencias de unitarios de IS.
La descripción de la cola acotada de IS, §3, en la rama del
punto usa que $e$ tiende a infinito. Los §§2–5 de EX
en la rama del punto dan las edades en el tablero de CT.
No se requiere una hipótesis sobre las caídas del vector original.

Por tanto suponemos acotado el número de unitarios.
La cantidad de dobles tiende a infinito. Si no hay unitarios
y $q_3$ es acotado, se aplica directamente el primer párrafo
del §4 de ID, incluida la división por dos. Para esa división
basta $e\to\infty$, pues en el tablero dividido cada punto
unitario queda en al menos $e/(k+2)$ transversales. En lo que
sigue, siempre que $q_3$ sea acotado, habrá al menos un unitario.

## 2. Reserva de un tablero más pequeño

Llamemos $F_2$ al número de incidencias de dobles en las
transversales, sumando una por cada doble de cada transversal.
Si $F_2/n\to\infty$, pasamos directamente al §3 sin reducir el
tablero. En otro caso podemos suponer $F_2=O(n)$.
Cada doble tiene al menos $e/(k+2)$ incidencias, por lo que
$e=o(n)$. Sea $A$ un rayo de $n-e$ puntos, que llamaremos
centros. Sea $Q$ el conjunto exterior a ese rayo y $K$ su masa.
Se tiene $K\asymp e$ y $K=o(n)$. En $Q$ hay solo $O(1)$
dobles porque cada uno tiene al menos $n-e$ incidencias.
En $A$ la cantidad de dobles tiende a infinito.

Pongamos $A$ como último rayo. En la base del tablero hay un
rectángulo de ancho $K$ y altura igual a la masa de $A$. Sobre
él está el tablero de los rayos de $Q$. Cada transversal que
contiene un centro $x$ da, comenzando por él,
$$
             [a_x][b]+T_{L\cap Q},\qquad b=w(L\cap Q),
$$
con $T$ nulo para un solo punto. El perfil del centro es
$P_x=[a_x]\sum_i[b_i]$, donde las partes suman $K$.

Como en EX, §3, tomemos subsucesiones tales que cada $q_j/K$
sea acotado o tienda a infinito. Los índices del segundo caso
forman un prefijo $0\le j<f$. En efecto hay finitos tipos de
rectángulos con soporte inicial. Además $f\ge3$, pues los
centros dobles dan cada uno al menos
$(e-O(1))/(k+2)$ rectángulos con ambos lados al menos dos.

Escojamos enteros $L\to\infty$ tan despacio que $M=LK=o(n)$,
que $q_j/M\to\infty$ para $j<f$ y que la cantidad de centros
dobles dividida por $L$ tienda a infinito. Retengamos los
siguientes centros.

* Todos los unitarios y los centros cuyos perfiles contribuyen
  en el índice $f$. Estos últimos son $O(K)$.
* Para cada $j<f$ tomemos $M$ rectángulos que aporten en ese
  índice, reteniendo el centro cuando el sumando sea de su perfil.
  Los términos exteriores siempre se conservan.
* Hasta $M$ centros dobles, o todos si hay menos. Completemos
  hasta al menos $M$ centros con otros elegidos libremente.

En total hay entre $M$ y $O(M)$ centros retenidos.
Al suprimir los demás, queda la misma estructura de puntos con
los rayos restringidos. Cada transversal restringida que aún
tiene dos o más puntos es la recta de alguno de sus pares.
No hay repeticiones. Su suma $V$ se obtiene restando de $q$
los perfiles suprimidos. Tenemos $V_j\ge M$ para $j<f$ y
$V_j=q_j$ para $j\ge f$. Las incidencias de dobles retenidos
divididas por $M$ tienden a infinito. En efecto cada centro
retenido está en al menos $e/(k+2)$ transversales y la cantidad
de centros dobles retenidos dividida por $L$ tiende a infinito.

### Bandas y separación

La suma de los perfiles suprimidos es combinación lineal
no negativa de a lo sumo $k+1$ de ellos. En una dependencia se
quita un múltiplo hasta anular un coeficiente. Se conserva la
suma de las áreas y por tanto la altura total, pues cada perfil
de centro de peso $a$ tiene área $Ka$.

Redondeemos los coeficientes hacia abajo. Por cada coeficiente
entero apilemos en la base una banda con esa cantidad de copias
idénticas de su perfil. Cada copia tiene alto $a\ge2$ porque
retuvimos todos los unitarios. Se usan los anchos $b_i$ del
perfil, con marcas en las esquinas superiores derechas de los
rectángulos resultantes. Dentro de la misma copia cruzar un
corte no acorta las distancias. Entre copias de una banda los
cortes coinciden, de modo que tampoco se acortan las distancias.
Antes de unir bandas las edades son menores que $f$.

Inmediatamente encima de las bandas pongamos un rectángulo
separador de ancho $K$ y alto seis, con las piezas de ID, §6.
Se puede hacer para $K\ge2$ usando cuadrados de lado dos y tres.
Sus edades son a lo sumo dos. No hay marcas en su fila inferior.
Se toma la altura seis de lo que quedaba del rayo $A$, posible
porque quedan al menos $M$ unidades de altura. En la parte
superior que falta marcar exigiremos que la fila inferior no
tenga marcas. Entonces, al unir todo, la parte ya hecha mantiene
las edades que tiene al medir conjuntamente las bandas y el
separador. En efecto, para salir hacia arriba es necesario pasar
por la fila superior del separador. Desde esa fila ya se llega
a una marca en a lo sumo dos pasos y no puede alcanzarse ninguna
de arriba en menos.

Sea $z$ el histograma pendiente, obtenido restando de $q$ lo que
dan las bandas y el separador. Las uniones de bandas entre sí o
con el separador solo pueden acortar edades en una zona de altura
acotada junto a cada unión, pues las edades ya estaban acotadas.
Cada fracción descartada en el redondeo corresponde a $O(K)$
celdas. Por tanto
$$
            \|z-V\|_\infty=O(K),\qquad z_j=V_j\quad(j\ge f).
$$
Para $j<f$ el error es $o(V_j)$ por $V_j\ge M$. Luego $z$ tiene
coordenadas no negativas desde cierto término. Su área es la
del tablero superior. Este tiene la forma de CT para los puntos
retenidos, modificando solo la masa del último rayo en $O(1)$.
En efecto la diferencia en el alto es el efecto del redondeo
de un número acotado de coeficientes, menos las seis unidades
del separador.

Además
$$
                       \delta(z)=\delta(V)+O(1)\ge\delta(V).        \tag{1}
$$
Para comprobarlo, en una copia de perfil cada marca da siempre
una predecesora vertical de edad uno. La horizontal se pierde
exactamente en partes de ancho uno, donde falta o ya es marca.
No hay incidencias repetidas, pues las filas de marcas de las
copias están separadas en dos o más y la primera del separador
también dista al menos dos de la última de las bandas.
El separador tiene déficit cero. Cada perfil usado pierde así
exactamente tantas incidencias como su déficit, sin cambio al
unir. Esas partes de ancho uno son a lo sumo la cantidad de
unitarios de $Q$, que es acotada. La diferencia en (1) es
la suma no negativa de las fracciones descartadas multiplicadas
por esos déficits. Si no hay unitarios, $\delta(z)=0$.

## 3. Datos para la construcción final

Denotemos por $m$ el número actual de puntos de trabajo.
Si no se hizo la reducción, tomamos $V=z=q$ y $m=n$.
En otro caso $m$ es de orden $M$, y la masa efectiva del rayo
final es al menos $M-6$. En ambas situaciones se cumplen las
siguientes propiedades.

1. El mínimo $E$ de las cantidades de puntos de trabajo fuera
   de un rayo tiende a infinito. Hay $O(1)$ unitarios y las
   incidencias de dobles en las transversales divididas por
   $m$ tienden a infinito.
2. $V$ es la suma exacta de los $T_L$ de la geometría actual.
   Se tiene $\|z-V\|_\infty=o(m)$. En cada índice las cuentas
   son idénticas o el error es de orden estrictamente menor que
   la cuenta de $V$. En el caso de cuentas acotadas son idénticas.
3. El déficit buscado es $O(m)$ y es al menos el de $V$.
   Si hay unitarios, crece al menos como $E/(k+2)$.
   En otro caso es cero. Cuando se reduce el tablero no se
   elimina ningún unitario.
4. El tablero tiene dimensiones $O(m)$ y área $H$ con
   $H/m\to\infty$. En efecto $V_0,V_1,V_2$ divididas por $m$
   tienden a infinito. Para verlo, las transversales con algún
   unitario son $O(m)$. Tras omitirlas sigue habiendo una
   cantidad de incidencias de dobles cuyo cociente por $m$
   tiende a infinito y quedan rectángulos con lados al menos dos.

Tomemos $d\ge3$ como en ID, §2, usando $V$ y el parámetro $m$.
Así $V_j/m\to\infty$ para $j<d$ y $V_j=O(m)$ desde $d$.
Valen las conclusiones de ese apartado con las siguientes
precisiones.

* Para $2\le j\le d$, la diferencia
  $D_j(V)=(j+1)V_{j-1}-jV_j$ dividida por $m$ tiende a
  infinito. La prueba por pares usa ahora como primera clase
  la de todos los pesos a lo sumo $j$, incluidos los unitarios.
  Las incidencias de dobles siguen dando los pares necesarios.
  Borrar de la suma los $O(m)$ rectángulos de transversales con
  unitarios no cambia la divergencia.
* La monotonía asintótica de ID, (1), y la descripción de las
  cuentas acotadas se mantienen para $V$. La prueba por incidencias
  de puntos de peso al menos $j+2$ solo necesita que haya al
  menos dos puntos por transversal, todos de peso positivo,
  masa acotada y $E\to\infty$.
* En ID, (2), si $V_j\to\infty$, vale aquí
$$
                    V_{j-1}\ge2V_j-O_k(V_{j+1})-o(V_j)              \tag{2}
$$
  para $j\ge3$. En efecto, cada transversal de masa $j+2$
  aporta uno a $V_j$ y dos a $V_{j-1}$, salvo una pareja de
  pesos $1,j+1$, que aporta uno a cada cuenta. Cada punto de
  peso $j+1$ está en al menos $E/(k+2)$ transversales y en
  todas contribuye la recta a $V_j$. Como los tamaños son
  acotados, hay $O(V_j/E)$ puntos así. Cada uno se empareja
  con $O(1)$ unitarios. Las transversales de masa mayor que
  $j+2$ son $O(V_{j+1})$, lo que prueba (2).

Por tanto se puede usar la construcción de islas de ID, §§3–4,
para las cuentas de $z$ desde $d$ cuando $z_3\to\infty$.
En efecto los grupos de cuentas no acotadas de $V$ tienen
exactamente los mismos límites relativos en $z$ y el último paso
dentro de cada grupo de dos o más índices es estrictamente
decreciente en el límite por (2). Las colas acotadas se mantienen
idénticas. Basta un fondo con cero aportes desde $d$, admitiendo
$o(z_3)$ treses adicionales si $d=3$. Las islas, en cantidad
$O(m)$, se insertan en regiones regulares de dos por dos y
conservan el déficit. Si $z_3$ está acotado también lo estaba
$q_3$, pues en el caso de reducción un índice debajo de $f$
tiene cuenta al menos $M-O(K)$. En ese caso tenemos al menos
un unitario por el §1.

## 4. Fondo con pocos defectos

Construimos un fondo de edad a lo sumo tres con las siguientes
propiedades.

* Si no hay unitarios, el déficit es cero. Si los hay, el
  déficit es $o(E)$.
* Cuando $z_3\to\infty$, la cuenta de treses es $o(z_3)$.
  Cuando $z_3$ es acotado, no hay treses.
* El fondo regular de dos por dos ocupa $H-o(H)$ celdas en
  rectángulos de lados que tienden uniformemente a infinito.
* Si se hizo la reducción, no hay marcas en la fila inferior.

Elegimos enteros $J\to\infty$ tan despacio que $J^2/E\to0$ y
$Jm/H\to0$. Proseguimos con las masas efectivas del tablero,
incluido el posible ajuste de $O(1)$ en el último rayo. Ese rayo
tiene masa mayor que $J$ si se hizo la reducción.

Llamemos pequeños a los rayos de masa menor que $J$. Entre ellos
los de masa impar sin unitarios contienen un punto de peso al
menos tres. Ese punto pertenece al menos a $(E-O(1))/(k+2)$
transversales que contienen otro punto de peso al menos dos.
Cada una aporta en $V_3$. Por tanto hay $O(V_3/E)$ de esos
rayos. Si $z_3$ es acotado, no hay ninguno desde cierto término.

Agrupemos los rayos pequeños consecutivamente, cerrando grupo al
alcanzar masa $J$. Sumemos un resto al último grupo si lo hay,
de modo que cada grupo tiene masa entre $J$ y $3J$. Los rayos
grandes se dejan solos. Tratamos aparte el caso de una masa
pequeña total estrictamente entre cero y $J$.

Entre grupos distintos usamos el rectángulo completo de sus masas,
con los bloques de ID, §§6–7. En cada lado impar dejamos cinco
unidades para la parte irregular y en el resto usamos cuadrados
de dos por dos. Se conserva el déficit cero y la edad máxima dos.
Se pierde a lo sumo la fracción $10/J$ de área regular.
Los interiores de grupos de rayos pequeños tienen área total
$O(Jm)=o(H)$.

* Dentro de cada grupo de rayos pequeños con algún unitario,
  marquemos todas las celdas. Son $O(J^2)$ celdas en total,
  pues hay $O(1)$ unitarios.
* En los otros grupos todos los lados son al menos dos. Para
  los pares de rayos de masas pares usemos solo cuadrados de
  dos por dos. Para los demás pares dividamos cada lado en
  doses y treses y usemos los bloques de PA, §6. Solo en los
  grupos con algún rayo impar se gastan treses. En total son
  $O(J^2 V_3/E)$, que es $o(z_3)$ si $z_3\to\infty$, y ninguno
  si $z_3$ es acotado desde cierto término.

En estos cálculos se pueden juntar las piezas sin aumentar
edades. Cada marca de un bloque compatible con ambas predecesoras
internas conserva dos celdas distintas de edad uno en su bloque.
No se cuentan dos veces. Así el déficit solo puede llegar a dos
veces el número de marcas de las partes donde se marcó todo.
En el caso reducido se pone último el rayo de centros, separado
de los grupos de rayos pequeños. Toda la fila inferior pertenece
a rectángulos entre grupos distintos, sin marcas en esa fila.

### Resto sin grupo previo

Supongamos ahora que la masa total $t$ de los rayos pequeños está
entre uno y $J-1$. Hay al menos dos rayos grandes, pues cada rayo
deja al menos $E$ puntos de trabajo fuera y $J=o(E)$.

Sin unitarios, unamos los rayos pequeños a un rayo grande
distinto del último. En su interior procedemos como en ID, §7.
Frente a cada parte de dos de un rayo pequeño se parte el lado
grande en doses y a lo sumo un tres. Frente a cada parte de tres
se parte en treses y a lo sumo dos doses. Se gastan $O(J)$
treses en esos rectángulos y $O(J^2)$ en los demás del grupo.
Si todas las masas del grupo son pares no se gasta ninguno,
usando solo cuadrados de dos por dos. Si alguna masa es impar,
hay un punto de peso al menos tres, pues en este grupo no está
el rayo de masa ajustada. Luego $V_3$ es al menos de orden $E$
y el gasto es $o(z_3)$. El área interna del grupo es $O(Jm)$.

Con unitarios, tomemos dos rayos grandes de masas $a,c$,
intercalemos entre ellos todos los pequeños y pongamos este
grupo al final del orden. En el caso reducido elegimos como
último, de masa $c$, el de centros. Su tablero interno tiene
ancho $a+t$ y alto $c+t$. A la izquierda hay un rectángulo
completo de ancho $a-5$ y alto $c+t$. A su derecha hay abajo
otro de ancho $5+t$ y alto $c-5$. El resto cabe en un cuadrado
de lado $5+t$ encima del segundo. En ese resto se marca todo,
con coste $O(J^2)=o(E)$ y sin marcas en la fila inferior del
tablero. En ambos rectángulos usamos los bloques de ID, §6,
conservando la edad máxima dos y déficit cero. En el de la
izquierda se reserva como antes el fondo regular salvo a lo
sumo cinco unidades por lado. El segundo tiene área $O(Jm)$.
Entre el grupo final y los otros se aplica la regla de grupos
distintos sin cambio.

Estas construcciones dan todas las propiedades anunciadas,
pues los lados de las regiones regulares reservadas son al menos
$J-10$. Si en el caso reducido el último grupo contiene varios rayos,
la fila inferior
se repartirá entre los dos rectángulos descritos y los de los
otros grupos contra ese grupo final.

## 5. Ajuste del histograma

### Prefijo hasta una edad de al menos tres

Si $d\ge4$, se tiene $z_3\to\infty$. Hagamos las islas del §3
bien dentro de las regiones regulares, con margen suficiente
para que no modifiquen las edades ni las incidencias fuera de
ellas. Hay sitio para $O(m)$ islas de lados acotados porque
$H/m\to\infty$. Quedan todos los índices desde $d$ exactos.
El déficit es cero en ausencia de unitarios y $o(E)$ en el
otro caso, en ambos casos a lo sumo $\delta(z)$.

Apliquemos el §5 de ID con $b=d-1$. En $V$ omitamos los
rectángulos de longitud mayor que $d$ y los de transversales
con unitarios. Se pierden $O(m)$ sumandos. Las diferencias
$D_j$ para $2\le j\le d$ divididas por $m$ siguen tendiendo
a infinito y el error respecto de $z_{\le b}$ es $O(m)$.
La cadena de tipos de rectángulos de ese apartado permite
reservar un múltiplo de $[2][b]$ de coeficiente dividido por
$m$ tendente a infinito. Se cumplen las hipótesis de PDC1
de PA con su parámetro de error de orden a lo sumo $m$.
La prueba de PDC1 conserva el borde del fondo, por lo que
en el caso reducido la fila inferior sigue sin marcas.
Se obtiene el resultado.

### Prefijo hasta la edad dos

Supongamos $d=3$. Entonces $V_3=O(m)$ y
$z_0=H/4+O(m)$, porque solo $O(m)$ sumandos de $V$ no son de
dos por dos y el error por coordenada es $o(m)$.

Si $z_3\to\infty$, usemos las islas del §3 para obtener todas
las cuentas desde tres, descontando los $o(z_3)$ treses del
fondo. Estas operaciones se hacen bien dentro de las regiones
regulares. No cambian el déficit ni la fila inferior.

Si $z_3$ está acotado, tenemos unitarios y el fondo no gasta
treses. Las cuentas desde tres son idénticas a las de $V$.
Por el §3 son suma de una cantidad acotada de funciones de la
forma $(l+1-i)_+$ para edades $i\ge3$, $l\ge3$.
En este caso podemos gastar un déficit acotado. Reemplacemos
un cuadrado alineado de lado par suficientemente grande en una
región regular por el dibujo de IS, §4. Marquemos el cuadrado
entero salvo un triángulo interior $x,y\ge0$, $x+y<l$, en
coordenadas trasladadas. Cada celda del triángulo tiene edad
$l-x-y$, de modo que se obtiene exactamente la función pedida.
Las cuatro orillas están marcadas. Fuera del cuadrado no se
crean edades altas, pues los demás bloques de dos por dos
conservan caminos internos de longitud a lo sumo dos. Cada
sustitución cambia el déficit en $O_k(1)$ como máximo y se hace
lejos del borde. Aún resulta un déficit a lo sumo $\delta(z)$,
pues este último tiende a infinito.

Para llegar al déficit exacto usemos el siguiente reemplazo de
un cuadrado alineado de seis por seis, con la convención de
ID, §6. En cada fila se anotan las abscisas marcadas desde cero,
de arriba abajo.
$$
                         245/1/3/25/14/- .
$$
Hay nueve marcas y diecisiete celdas de edad uno. La edad
máxima es dos, como se comprueba por las filas. No hay marcas
ni en la primera columna ni en la fila inferior. Todas las
incidencias se miden dentro del cuadrado. El resto, en un
entorno regular, conserva sus marcas y su cuenta de edad uno.
El cambio añade exactamente una unidad de déficit. Necesitamos
a lo sumo $O(m)$ cambios. Si no había unitarios no se necesita
ninguno.

Ya están fijados el área, el déficit y las cuentas desde tres.
El número de marcas es $H/4+o(H)$ porque salvo $o(H)$ celdas
se mantiene el fondo regular. Los dos cambios de ID, §6, ajustan
la cuenta de marcas en ambos sentidos sin tocar las condiciones
anteriores. Hay espacio para los $o(H)$ cambios en cuadrados
alineados con margen, como en ID, §7. Quedan fijas también
las cuentas de uno y dos. Toda la construcción respeta la fila
inferior sin marcas si se hizo la reducción.

Se realiza así $z$. Al unir con la parte inferior en el caso
reducido se realiza $q$ por el §2. Obtenemos la contradicción
que prueba CCD1.

## 6. Alcance y control

No se obtiene una cota explícita. Quedan fuera, en particular,
los regímenes con pocos puntos de peso uno o dos y los de pocos
puntos fuera de un rayo. La prueba usa un punto con la cota
transversal. El tablero ordinario puede tener otro contorno.

[Programa auxiliar](control_centros_con_dobles.py) y
[registro](centros_con_dobles.log). Los ensayos comprueban las
bandas con separador y déficit, la partición del grupo final y
el cambio unitario de déficit. No se usan para la demostración.
