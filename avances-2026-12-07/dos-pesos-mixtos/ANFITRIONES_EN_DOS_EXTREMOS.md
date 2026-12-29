# Anfitriones en dos extremos y umbral de tres veces el grupo máximo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Teorema

En una simplificación de rango tres con pesos enteros positivos, separe
una base de puntos $Q$ de masa $D$ y $r\ge2$ centros. Ninguna recta contiene
tres centros. Cada centro reparte $Q$ en grupos por sus rectas, incluidas
las sueltas. Un grupo por una recta con otro centro se llama anfitrión.
Sea $K$ la máxima masa de un grupo.

**Teorema candidato.** Suponga
$$
                D\ge (r+1)K-1,\qquad w(t)\ge3K-1
                \quad\text{para todos los centros salvo uno}.       \tag{1}
$$
El vector $h$ del dual de la expansión es una O-sucesión pura en cualquiera
de los siguientes casos.

- La base tiene la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md),
  §2, para algún orden de los centros que deje el centro libre al final.
- Todos los puntos de $Q$ tienen el mismo peso, con geometría arbitraria.

La primera parte es a mano dada la entrada. La segunda para $Q$ de rango
tres usa [Tres colas](TRES_COLAS.md), asistido por cómputo.
El caso de dos centros con base de peso común ya se conoce sin (1).

En particular, si $Q$ es una recta completa y los exteriores están en
posición general, se aplica la primera parte. En este caso se pueden
apartar antes los puntos de la recta que no son anfitriones y tienen
peso mayor que $K$, calculando $D,K$ sobre el resto. Sus bloques se
ponen al principio en todas las filas. Cada corte de esos bloques es
común y los demás se trasladan por igual. En una base uniforme de rango
tres con grupos iniciales de uno o dos puntos se dispone también de la
entrada por el argumento de las cajas de Masa media por centro.

El antecedente directo es [Centros recientes](CENTROS_RECIENTES.md),
que alterna los extremos con el umbral $5K$ y $D\ge(r+2)K$, y su
[revisión, cuarta ronda](REVISION_CENTROS_RECIENTES.md).
Acá se controlan los **finales** de las aportaciones de base en cada
bloque de centro. No se impone orden de pesos de los centros salvo la
elección del último. Para un umbral independiente de la masa de la base
véase [Umbral absoluto](UMBRAL_ABSOLUTO.md).

## 2. Versión con dos cotas y filas

Sean $H,L$ enteros positivos. Los anfitriones pesan a lo sumo $H$ y
los demás grupos a lo sumo $L$. Por ahora tome $H\le L$. Basta sustituir
(1) por
$$
  D\ge rH+L-1,\qquad
  w(t)\ge B:=\max(2H+L-1,H+2L-2)\quad\text{salvo el último}.       \tag{2}
$$
Para $H=L=K$ se recupera (1).

La fila $m$, $0\le m<r$, es la contracción del centro $t_{m+1}$ en la
restricción a $Q$ y $t_1,\ldots,t_{m+1}$. Sus bloques son los grupos
ordinarios que quedan solos y uno por centro anterior $t_i$, de masa
$w(t_i)+v_m(i)$ con $v_m(i)$ la masa de su anfitrión, o cero cuando
no lo hay. En esta descripción llamamos también ordinario en esa fila
al grupo de una recta con un centro futuro. Por ello mide a lo sumo $L$.
El grupo de la recta por $t_{m+1},t_{m+2}$, si existe, es ordinario y
mide a lo sumo $H$. Lo llamamos reserva. No hay reserva en la última fila.

Los cortes son las sumas parciales entre bloques. Con masa $M$ de la fila
cada corte propio $c$ aporta el rectángulo $X<c,Z<M-c$ de exponentes.
La entrada en rango tres pide un ideal puro para el dual de la expansión
de $Q$, de grado $D-3$, con proyección en la escalera de la fila cero,
para algún orden con la reserva en un extremo si existe. En rango menor
se usa el vacío. La fila cero tiene al menos dos bloques pues $D>L$.
Agregando cada escalera al principio del eje $Y$, en tantas copias como
pese el centro de la fila, se obtiene el ideal buscado si cada corte viejo
$c$ tiene un corte nuevo en $[c,c+W]$, con $W=w(t_m)$ para el paso hacia
la fila $m$. En efecto se traslada el ideal anterior en $Y$ y la ventana
garantiza el cierre. Cada maximal de la escalera prolongado a la última
copia y cada maximal trasladado tienen el grado requerido. La serie es la
de borrado y contracción, como en Masa media por centro.

Por el [lema de zonas](G2_CON_PESOS.md), basta que para cada bloque de
la fila nueva, escrito en el intervalo $[u,v]$ de masas, no haya corte
viejo en $(u,v-W)$. Los bloques ordinarios no presentan problema pues
$L\le W$. Podemos comprobar cada bloque desde cualquier extremo,
reflejando las dos palabras. La reflexión cambia un avance $a$ en $W-a$.

## 3. Construcción con capacidad variable

La siguiente variante incorpora también la observación de la revisión
citada. Fije $0\le d\le H$ y números enteros $c_i\in[d,H]$ para
$1\le i<r$. Se puede tomar siempre $d=c_i=H$ y usar todos los centros
anteriores. En general mantenga $D>L$ y en cada fila $m\ge1$ mantenga dos listas, cada una
leída desde su extremo físico. Un extremo es bajo y el otro alto. En la
fila uno el bajo es aquel donde se puso la reserva de la fila cero, o
cualquiera si no había reserva. Intercambie alto y bajo en cada paso.

Se permite retirar un sufijo de cada lista anterior antes de insertar
$t_m$ al principio de la lista baja. Los retirados pasan al medio y no
se reincorporan a las listas. Sea $J_m$ el conjunto de índices en las
listas resultantes. Se exige
$$
 \begin{aligned}
 &v_m(i)\le c_i && (i\in J_m),\\
 &w(t_i)+v_m(i)\le W+1 && (1\le i\le m,\ i\notin J_m),\\
 &D\ge H+L-1+\sum_{i\in J_m}c_i+
                      \sum_{1\le i\le m,\ i\notin J_m}v_m(i),\\
 &W\ge \max(2H+L-1,2H+2L-2-d).
 \end{aligned}                                                     \tag{3}
$$
Para $d=c_i=H$ y sin retiros, (2) da (3). Para pesos ordenados salvo el
último, se pueden retirar por ejemplo los centros de peso a lo sumo
$W+1-H$ salvo la letra entrante. En efecto son sufijos y siguen
cumpliendo la cota de los retirados.

En cada lista sea $E$ la suma de los $c_i$ **hasta el centro considerado,
incluido**. Medimos desde el extremo de la lista solo la masa de $Q$, sin
contar los pesos de centros. El bloque del centro $t_i$ empieza en $a$
y termina en $b=a+v_m(i)$ en esta medición. Queremos
$$
 \begin{array}{c|l}
  \text{bajo inicial}& a=0,\quad b=v_m(m)\le E\\
  \text{bajo posterior}& E-L+1\le b\le E\\
  \text{alto}& E+H\le b\le E+H+L-1 .
 \end{array}                                                      \tag{4}
$$
En el alto se escribe primero la reserva si existe, incluso sin centros
en ese lado.

Para alcanzar un intervalo de (4), si el bloque ya puede entrar se coloca
directamente. En caso contrario se anteponen bloques ordinarios hasta
alcanzar la cota inferior contando el anfitrión del centro actual. Por
integridad se excede esa cota a lo sumo en $L-1$. Al pasar de un centro
al siguiente su anfitrión no supera el incremento de $E$, por lo que
nunca se parte de un valor excesivo. En el primer alto la reserva más el
anfitrión pesan juntos a lo sumo $H+c_i$.

Para ver la disponibilidad, en cada extremo el máximo relleno acumulado
hasta una posición es la cota superior de $b$ menos la masa de anfitriones
de centros ya incluidos, contando el actual. Es una cota no decreciente,
pues $c_i\ge v_m(i)$. En un alto vacío basta reservar $H$ unidades, a lo
sumo $H+L-1$. Así ambos máximos suman a lo sumo
$$
                 H+L-1+\sum_{i\in J_m}(c_i-v_m(i)).
$$
Por (3) hay al menos esa masa de bloques ordinarios. Se puede completar
un extremo y luego el otro, dejando todo exceso en el medio junto a los
centros retirados con sus grupos enteros.

## 4. Transiciones

Los retirados no prohíben cortes enteros. Para el centro bajo inicial
la zona prohibida tiene largo $v_m(m)$ y la cubre la reserva anterior.

Considere un centro que pasa de bajo a alto. En el mismo borde tiene los
mismos centros anteriores y el mismo $E$. Use $(a,b)$ para su parte de
base nueva y $(a_0,b_0)$ para la vieja. Por (4)
$$
 a\ge E+H-v_m(i)\ge E\ge a_0,\qquad b-b_0\le W .
$$
La segunda desigualdad usa $b-b_0\le H+2L-2$ si no era el bajo inicial.
Si lo era, $E=c_i\le H$ y $b\le2H+L-1$. Al sumar los pesos de centros
la zona prohibida queda dentro del bloque viejo.

Para un paso de alto a bajo no inicial, llame $E$ a la suma previa.
En la lista nueva pasa a $E+c_m$ y los pesos de centros que preceden
al considerado aumentan en $W$. Se tiene
$$
  b\le E+c_m\le E+H\le b_0,\qquad
  a_0-a\le H+2L-2-c_m+v_m(i)\le 2H+2L-2-d\le W .
$$
Por tanto la zona prohibida comienza en el bloque viejo o más adelante
y no supera su extremo final. Esto cubre todos los centros. Queda la
segunda entrada del teorema.

## 5. Base de peso común sin hipótesis de entrada

Sea $Q$ de rango tres, con $n$ puntos de peso $w$ y $D=nw$.
Para $r\ge3$ elija dos centros de peso al menos $B$ para comenzar.
En la construcción de Tres colas llámelos $p,q$ de modo que $p$ tenga
un rayo máximo entre ambos. Si gana el rayo común, deshaga el empate
por el mayor de los restantes en cada centro. Use $t_1=p,t_2=q$, de pesos $a,b$.
Se decide este orden dentro de la pareja antes de aplicar (3). En la
variante con retiros suponemos que todavía se mantienen ambos en $J_2$.

Use el ideal de Tres colas para la restricción a $Q,p,q$. En el pegado
de [Cubo](../h-salto/CUBO.md) use umbrales $X=a$, $Y=b$ y eje común
$Z$. Sea $h=v_2(2)$ la masa de $Q$ en la recta por $q,t_3$.
La sección $Y=0$ satisface
$$
        X<a+D-h,\qquad Z<D,\qquad X+Z\le a+D-2.                    \tag{5}
$$

En efecto, con $X<a$ la sección pertenece al rectángulo sobre la arista
común, de longitud a lo sumo $D$. Con $X\ge a$ es la pared de $q$
desplazada $a$ en $X$. Su grado antes del traslado es a lo sumo $D-2$,
y su largo en $Z$ es a lo sumo $D$. Para la primera cota de (5) use
[Rayos](../../avances-2026-11-29/rayos/RESULTADO.md), lema 15.
La torre de $q$ tiene final común y trabaja con los otros rayos.
Su primer valor $j_1$ es el máximo tamaño menos uno de esos otros rayos.
Esto se ve en [Dos prefijos](PREFIJOS_DOBLES.md), §5, y en el orden
descendente de los niveles del algoritmo de
[Torres por corridas](TORRE_POR_CORRIDAS.md), §2. Las aplicaciones de
[Dos colas](DOS_COLAS.md), §6, y Tres colas, §8, conservan esa elección.
En las salidas por [Salto extremo](SALTO_EXTREMO.md), §5,
[Tríos tardíos](TRIOS_TARDIOS.md), §5, y
[Cuartetos tardíos](CUARTETOS_TARDIOS.md), §5, se usan las torres mixtas
de Rayos, §10, que también empiezan por el máximo con o sin tramo alto.
En [Cuatro bordes](CUATRO_BORDES.md), §§5 y 7, con el desempate indicado
se empieza por los valores de al menos tres en orden descendente,
luego por los doses si no hay tales valores, y en su defecto por las
parejas $1,0$ o los ceros.
En el caso de final vacío se eliminan las columnas terminales vacías.
La primera columna de la torre mide $n-1-j_1$ y las demás no superan
esa longitud. La recta por $q,t_3$ es distinta del rayo común por
posición general de los centros. Así $h\le w(1+j_1)$, incluso si no
contiene puntos de $Q$. Después de dilatar se obtiene (5).

Ahora empiece directamente en la fila dos de la construcción anterior.
En el extremo izquierdo, alto, está $p$. En el derecho, bajo, está $q$,
con su bloque en el extremo mismo. La reserva se coloca a la izquierda
como en §3. Ponga $M=D+a+b$. Para cada punto de (5) se necesita un
corte de la fila dos en
$$
                         [X+1,M-Z-1].
$$
Hay al menos $b+1$ enteros y ambos extremos están estrictamente entre
cero y $M$. Si faltara el corte, todo el intervalo caería estrictamente
dentro de un bloque. No puede ser ordinario por $L\le b$. El bloque de
$p$ termina a más tardar en
$a+c_1+H+L-1\le a+b\le M-Z-1$.
El de $q$ empieza en $a+D-h\ge X+1$. Tampoco pueden ser esos bloques.
Se prueba la inclusión.

Para insertar $t_3$ basta esa inclusión de la sección, que es toda la
proyección por cierre hacia abajo. El pegado y las inserciones siguientes
son los del §2, con las transiciones del §4 a partir de la fila tres.
Queda probado el teorema. $\square$

## 6. Comprobación

El [programa](control_anfitriones_en_dos_extremos.py) verifica los
intervalos y todas las ventanas de las palabras construidas, con pesos
desordenados y grupos de base no necesariamente individuales. Comprueba
además la inclusión de toda la región (5) y, en ejemplos con base recta,
la serie de las cajas por inclusión de secciones. El [registro](anfitriones_en_dos_extremos.log)
se reproduce con

~~~sh
python3 control_anfitriones_en_dos_extremos.py | diff - anfitriones_en_dos_extremos.log
~~~
