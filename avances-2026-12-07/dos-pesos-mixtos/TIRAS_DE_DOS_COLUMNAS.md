# Tiras de dos columnas para tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido.** Sea $N$ un matroide de rango tres sin lazos, con pesos positivos en su simplificación dados por las multiplicidades de las clases paralelas. Si tiene un punto $p$ tal que toda recta que evita $p$ tiene masa a lo sumo cinco, el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

La masa de un conjunto es la suma de los pesos de sus puntos. El peso de $p$ puede ser cualquiera. Por [Contacto y rectángulos para tres caídas](CONTACTO_Y_TRES_CAIDAS.md), en adelante CT, §1, la hipótesis vale en particular si
$$
                a_p\ge5,\qquad h_{r-3}\ge h_{r-4},
$$
donde $r$ es el rango de $N^*$ y los índices negativos se toman con valor cero.

### Reducción a las masas uno y dos

Llamamos rayos a las rectas por $p$ sin el propio $p$ y transversales a las rectas que lo evitan. Aplicamos CT, §§2–3. Si los puntos de peso uno fuera de $p$ están en a lo sumo dos rayos, ya está. En otro caso los pesos tres y cuatro fuera de $p$, si los hay, pertenecen a un solo rayo. Retiramos esos puntos. El rayo que los tenía debe ir primero si sigue presente. En lo que sigue podemos prescribir cualquier primer rayo.

En el rayo $i$ quedan $u_i$ unitarios y $d_i$ dobles, de masa total $g_i=u_i+2d_i$. Usamos solo rayos de masa positiva. Sus totales son $u,d,G$ y escribimos $s=G-\max_i g_i$. Hay unitarios en al menos tres rayos, luego $s\ge2$. El tablero se compone de franjas contiguas en el orden elegido de los rayos, con una base común, anchos $g_i$ y alturas $\sum_{j>i}g_j$. Su área es
$$
           A=\sum_{i<j}g_i g_j\ge Gs/2 .
$$

Sea la edad de una celda la distancia mínima a una marca subiendo y avanzando a la derecha. Por CT, §§2–4, basta realizar con marcas en este tablero el histograma finito
$$
        (C+M+S,\ 2C+M-n,\ C,\ n),\qquad A=4C+2M+S.               \tag{1}
$$
Usamos $U,V,D$ para las cantidades de parejas de tipos $11,12,22$ entre rayos distintos. Se tiene $A=U+2V+4D$. Las cantidades de transversales de tipos $112,1111,111,122,1112,11111$ después de retirar los pesos tres y cuatro se denotan por $R,Q,T,P,H,E$, en ese orden. Por conteo de parejas y CT, (4)–(5),
$$
 \begin{gathered}
    P\le D,\quad 2P+2R+3H\le V,\quad R+6Q+3T+3H+10E\le U,\\
    n=P+H+E,\qquad C=D+R+Q+P+2H+2E,\qquad C\ge 2n,\\
    M=V-2P-2R-3H+T\ge0,\qquad S=U-4Q-2T-2H-8E\ge U/5.
 \end{gathered}                                                     \tag{2}
$$
Sean $k$ el número de masas $g_i$ impares y $h=\lfloor k/2\rfloor$. Se cumple $S\ge h$ por $U\ge\binom{k}2$ e integridad, y $S\equiv h\bmod2$ por el área.

## 2. Un criterio para cualquier orden de los rayos

Agrupamos las columnas de dos en dos de izquierda a derecha y completamos con una vacía si hace falta. Sean $a_j\ge b_j$ las dos alturas de la pareja $j$, con $b_{j+1}=0$ para la última. Definimos
$$
 \begin{gathered}
 t_j=\min\left(\left\lfloor\frac{b_j}{3}\right\rfloor,
                 \left\lceil\frac{b_{j+1}}3\right\rceil\right),
 \qquad \epsilon_j=b_j\bmod2,\qquad
 q=\sum_j\left\lfloor b_j/2\right\rfloor,\\
 Z=\sum_j\left\lfloor\frac{b_j+t_j}4\right\rfloor,\qquad
 X=\sum_j\left\lfloor\frac{t_j+\epsilon_j}2\right\rfloor,\qquad
 O=\sum_{j:t_j>0}\epsilon_j,\\
 J=2M+S,\qquad B=J+2n,\qquad K=J+4n.
 \end{gathered}
$$

**Lema de las tiras.** Basta cumplir las cuatro desigualdades
$$
          n\le Z,\qquad A-J\le 4(q+X),\qquad
          A-B\le 4q+2O,\qquad A-K\le4q.                             \tag{3}
$$
En efecto las tres últimas dicen que
$$
      (C-q)_+\le \min\{X,\lfloor(n+O)/2\rfloor,n\}.
$$

### Reparto de las piezas

En cada pareja de columnas vamos a apilar desde abajo piezas de ancho dos en la altura común $b_j$. La pieza básica de altura tres tiene edades, de arriba abajo,
$$
                       10\qquad 21\qquad 32
$$
donde cada bloque de dos cifras representa una fila. Solo se marca el cero. Da $C=2,M=-1,S=0,n=1$. La usamos de dos maneras.

* Primero ponemos $l_j$ copias seguidas con $0\le l_j\le t_j$.
* Encima de éstas colocamos $r_j$ copias, cada una con una fila de dominó adicional, inmediatamente arriba o abajo de la copia. Su altura con esa fila es cuatro. Se exige $3l_j+4r_j\le b_j$.

Queremos $\sum(l_j+r_j)=n$. Con todos los $l_j=t_j$ el máximo total es
$\sum(t_j+\lfloor(b_j-3t_j)/4\rfloor)=Z$. Para las demás celdas de cada altura común disponemos, en total, de
$$
      \sum_j\left\lfloor\frac{b_j-3l_j-4r_j}{2}\right\rfloor
                 =q-2n+\sum_j\left\lfloor\frac{l_j+\epsilon_j}2\right\rfloor
$$
cuadrados de lado dos. Podemos lograr que la última suma sea $\min\{X,\lfloor(n+O)/2\rfloor,n\}$. Se toma la primera copia sin fila en cada una de las $O$ parejas impares disponibles, hasta llegar a $n$ si se llega. Después se ganan unidades por pares de copias sin fila en las parejas con capacidad. Cada par utilizado agota dos plazas y da una unidad, hasta alcanzar $X$ o quedar menos de dos copias por colocar. Se completan las plazas sin fila restantes en cualquier orden hasta alcanzar $n$ o agotar las capacidades $t_j$. Solo entonces se usan las copias con fila. Esto prueba la afirmación y (3) permite reservar $C-2n$ cuadrados con una marca arriba a la derecha.

Las celdas restantes de las alturas comunes se cubren de dominós horizontales. Cada desnivel $a_j-b_j$ se cubre de dominós verticales dejando, si es impar, una suelta **abajo** de ese desnivel. Hay $h$ sueltas. En efecto un desnivel impar ocurre en un cambio de rayo en mitad de una pareja de columnas, cuando la masa del nuevo rayo es impar. Por la paridad acumulada son las entradas en los rayos impares segundo, cuarto y siguientes pares. Marcamos las sueltas y el extremo superior o derecho de cada dominó.

### Protección de las edades

Solo necesita cuidado la celda inferior derecha de una pieza de altura tres. Su edad es dos, así que su vecina inmediata a la derecha, si existe, debe quedar sin marca. Las demás edades se siguen entonces por la regla local de que una celda sin marca tiene edad uno más el mínimo de las edades de sus vecinas superior y derecha, ignorando las ausentes. La edad de una celda marcada es cero.

Procesamos las parejas de derecha a izquierda. Antes de partir dominós, la primera columna de la pareja siguiente carece de marcas en sus $b_{j+1}$ primeras celdas desde abajo. En toda esa columna nunca hay dos marcas seguidas, por la colocación de la suelta del desnivel. Para las copias sin fila la vecina que se debe proteger está a altura desde cero $3i$ con $0\le i<l_j$, luego $3i<b_{j+1}$. Para cada copia con fila hay dos alturas consecutivas posibles según se coloque el dominó arriba o abajo. En al menos una de ellas la vecina está ausente o sin marca. Escogemos esa altura. En todos los casos reservamos el dominó que contiene a la vecina cuando lo hay. Esto reserva a lo sumo $n$ dominós en total.

Las piezas de altura tres y los cuadrados ya han dado los $C$ y $n$ pedidos. Por (1) quedan $M+n+(S-h)/2$ dominós, contando las filas adicionales, y $h$ sueltas. Conservamos exactamente $M+n$ dominós incluyendo los reservados, lo cual es posible por $M\ge0$ y $S\ge h$. Los demás se parten en sueltas marcadas. Las edades de las piezas no se alteran. Así obtenemos (1). $\square$

## 3. Prueba a mano para $s\ge30,\ G\ge40$

Elegimos el orden de CT, §4, respetando el primer rayo. Con $L=A-4q$ se tiene
$$
 L\le G+\max\{0,\lfloor(k-2)/2\rfloor\},
 \qquad L\le G\ \text{si }k\text{ es par}.                           \tag{4}
$$

### Capacidad de las tiras

En cualquier orden hay a lo sumo $G/2$ parejas con $b_j>0$. Además $\sum_j(a_j-b_j)\le G$, y si $\Delta_j=b_j-b_{j+1}$ se tiene $\sum_j\Delta_j\le G$. Probaremos
$$
                     6Z\ge A-11G/3,\qquad 12X\ge A-7G.              \tag{5}
$$
Escriba $b_j=3v+r$, $0\le r\le2$. Entonces $t_j=v-l$ con $l=\max\{0,\lfloor(\Delta_j-r)/3\rfloor\}$, y
$$
  b_j-3\lfloor(b_j+t_j)/4\rfloor=r+3\lceil(l-r)/4\rceil
                  \le 2+l\le2+\Delta_j/3 .
$$
La primera desigualdad usa $3\lceil a/4\rceil\le a+2$ para enteros $a\ge-2$. También
$$
       b_j-6\lfloor(t_j+\epsilon_j)/2\rfloor\le4+\Delta_j .
$$
Para $t_j=\lfloor b_j/3\rfloor$ el lado izquierdo es a lo sumo cuatro por los seis residuos de $b_j$ módulo seis. Para $t_j=\lceil b_{j+1}/3\rceil$ es a lo sumo $\Delta_j+3$. Sumando ambas cuentas por separado para $b_j>0$ y usando $A=\sum_j(a_j+b_j)$ se obtiene (5).

Como $A\ge15G$ y $8n\le A$, se tiene $Z\ge A/8\ge n$. Además $4X\ge G\ge L-J$ por (4) y $J\ge S\ge h$. Para las otras dos desigualdades de (3) basta $B\ge L$.

### Presupuesto de parejas

Por (2),
$$
   B=U+2V-2P-4R-6H-6E-4Q,\qquad
   B\ge\max\{(U+V)/3,V-U,V/2\}.                                    \tag{6}
$$
La primera cota usa $2U+5V\ge6P+12R+18H+18E+12Q$. La segunda usa $2U+V\ge2P+4R+6H+6E+4Q$. La tercera combina las dos primeras con pesos $3/4,1/4$.

Sea $m=\max_i u_i$, $z=u-m\ge2$. Si un rayo con $m$ unitarios tiene $d-y$ dobles, entonces $z+2y\ge s$. Siempre
$$
 \begin{gathered}
    k\le z+1,\qquad U+V=\tfrac12\sum_i g_i(u-u_i)\ge zG/2,\\
    mz\le U\le mz+\tbinom z2,\quad U\ge zu/2,\qquad
    V\ge zd+\max(0,m+1-z)y .
 \end{gathered}
$$
En la cuenta de $V$, todo doble ve en otros rayos al menos $z$ unitarios. Para los $y$ dobles exteriores ve además de los $m$ unitarios al menos uno más, pues hay tres rayos con unitarios.

Si $z\ge7$, (6) da $B\ge zG/6\ge G+(z-1)/2\ge L$. Para $z\le6$ damos los detalles de los márgenes. Aquí $G=m+z+2d$.

* Si $z=6$, entonces $L\le G+2$. Para $m\ge7$ usamos $U\ge6m+5$ porque los seis unitarios exteriores dan al menos cinco parejas entre rayos. Así $3B\ge6m+5+6d\ge3(G+2)$. Si $m\le6$, se tiene $d\ge14$ y $B\ge3d\ge G+2$.
* Si $z=5$, entonces $L\le G+1$ por (4). Para $m\ge5$ usamos $U\ge5m+4$, $V\ge5d+13(m-4)$ y $B\ge(U+2V)/5$ combinando las dos primeras cotas de (6) con pesos $9/10,1/10$. Así $B\ge G+1$. Si $m\le4$, tenemos $d\ge16$ y $B\ge V-U\ge5d-30\ge G+1$.
* Si $z=4$, entonces $L\le G+1$. Para $m\ge5$, $B\ge V/2\ge2d+13(m-3)/2\ge G+1$. Si $m\le4$, tenemos $d\ge16$ y $B\ge4d-22\ge G+1$.
* Si $z=3$, entonces $L\le G$. Para $m\ge3$, se tiene $d\ge y\ge14$ y $B-G\ge V-U-G\ge d+14(m-2)-4m-6\ge0$. Si $m\le2$, tenemos $d\ge18$ y $B\ge3d-9\ge G$.
* Si $z=2$, entonces $L\le G$. Para $m\ge2$ tenemos $y\ge14$ y $B-G\ge14(m-1)-3m-3\ge0$.

Queda $z=2,m=1$. Hay tres rayos con un unitario cada uno y $d_1\le d_2\le d_3$ dobles respectivamente. Sea $e=d-d_1-d_2-d_3$. Por CT, (6) se tiene $L\le G-2d_1$. Además $U=3,\ V=2d+e$. Si $e+2d_1\ge5$, entonces $B\ge V-U\ge G-2d_1-1$ y basta pues $B$ es impar como $G$.

Si $e+2d_1\le4$, la masa exterior al tercer rayo da $d_1+d_2+e\ge14$, luego $d_3\ge10\ge e+6$. Por cada unitario que participa en transversales $122$, cada pareja de dobles de esas transversales toma al menos uno de los $e$ externos a los tres rayos o uno del menor de los otros dos rayos. Esos dobles no se pueden repetir con el mismo unitario. Así $P\le 2d_1+d_2+3e$. Por $R+3H\le3,\ Q=E=0$ resulta
$$
       B\ge 2V-2P-9\ge 2d+2(d_3-d_1)-2e-9\ge G-2d_1 .
$$
Esto completa $B\ge L$ y la prueba a mano para la parte indicada del teorema.

## 4. Reducción finita por un rayo máximo

Cuando $s\ge30$ y $G\ge40$ se aplica el §3. Cuando $s\ge30$ y $G\le39$ se recorre directamente el caso finito. Para $2\le s\le29$ reducimos a
$$
                            G\le s^2+3 .                            \tag{7}
$$

Sea $I$ un rayo de masa máxima. Hay a lo sumo $s$ puntos exteriores. Cada punto de $I$ que figure en una transversal de al menos tres puntos consume una pareja exterior, distinta para cada uno de dichos puntos. Por tanto bastan $\binom s2$ puntos de $I$ para conservar todas esas transversales. Conservamos también un unitario de $I$ si lo hay y aún no se ha conservado ninguno. La masa total contando los exteriores es ahora a lo sumo $s^2+1$. Esto permite, si $G>s^2+3$, retirar puntos de $I$ uno a uno, respetando lo que se debe conservar, hasta quedar por primera vez con masa total a lo sumo $s^2+3$. Queda $G=s^2+2$ o $s^2+3$. En ambos casos $I$ sigue siendo el único rayo de masa máxima ya que $s^2+2>2s$. Todavía hay al menos tres rayos con unitarios.

En el barrido, cuando $G=s^2+2$ o $s^2+3$, imponemos que $I$ vaya último si no es el primer rayo prescrito. Para reponer un punto retirado de peso $w$, si $I$ es primero añadimos $w$ columnas a la izquierda, de altura $s$. Si es último añadimos $w$ filas abajo, de ancho $s$. En ambos casos se traslada el tablero anterior íntegro. Cada punto exterior de peso $c$ aporta un rectángulo de lados $w,c$ en la tira añadida. Se marca su esquina superior derecha. Como ambos lados miden a lo sumo dos, ni las demás marcas de la tira ni las trasladadas pueden acortar esas edades. Las edades trasladadas tampoco cambian. Cada transversal nueva es de dos puntos y da justamente el histograma de su rectángulo por CT, (1). Esto justifica (7).

## 5. Barrido de particiones y perfiles

Se recorren las particiones de $s$ en al menos dos partes positivas y se antepone otra parte de tamaño $G-s$ al menos tan grande como las demás. Se toman $2\le s\le29$ con (7), y $30\le s\le38$ con $G\le39$. Se prueba como primer rayo cada masa distinta de la lista, con la condición de extremo del §4 si corresponde.

Para cada elección se intentan varios órdenes compatibles con ella. Los filtros son suficientes y todo fracaso pasa al filtro siguiente. El criterio es siempre (3), comparando $Z,4(q+X),4q+2O,4q$ de un **mismo** orden con una cota superior de $n$ y las cotas superiores de $A-J,A-B,A-K$.

### 5.1. Solo masas

Tomamos $U_0=\max(3,\binom{k}2)$, $J_0=\lceil U_0/5\rceil$, $n\le\lfloor(A-J_0)/8\rfloor$ por (1)–(2). Para cotas inferiores de $B,K$ usamos el cálculo siguiente.

Para $z\ge9$ en la notación del §3 basta $G+\max(0,\lfloor(k-2)/2\rfloor)$ para ambos por $B\ge zG/6$. Para $2\le z\le8$ se recorren $m\ge1$ y $z\ge k-1$ con $d=(G-m-z)/2$ entero no negativo, $d\ge y_0=\max(0,\lceil(s-z)/2\rceil)$. Si $z=2$ y $m=1,2$ se exige respectivamente $k=3,2$ por la distribución de unitarios. Usamos
$$
 \begin{aligned}
     U_-&=\max\{mz+z-1,\lceil z(m+z)/2\rceil,\tbinom k2\},\\
     U_+&=mz+\tbinom z2,\qquad
     V_-=zd+\max(0,m+1-z)y_0,\\
     B_-&=\max\{\lceil(U_-+V_-)/3\rceil,\lceil V_-/2\rceil,V_--U_+\},\\
     K_-&=\max\{B_-,2V_--3U_+\}.
 \end{aligned}
$$
La primera cota de $U_-$ cuenta al menos $z-1$ parejas entre los $z$ unitarios de fuera del rayo con $m$ unitarios, pues están repartidos en al menos dos rayos. Las demás cotas se justifican en el §3, salvo $K\ge2V-3U$ que se sigue directamente de
$$
                 K=U+2V-4R-4Q-4H-4E .                              \tag{8}
$$
Tomamos los mínimos respectivos incluyendo la rama $z\ge9$. Siempre se puede usar también $B,K\ge\max\{U_0/3,G/3,(k-1)G/6\}$.

### 5.2. Puntos de cada peso

Si no basta el filtro anterior, recorremos $d_i=0,\ldots,\lfloor g_i/2\rfloor$ con $u_i=g_i-2d_i$, exigiendo unitarios en tres o más rayos. Se identifican permutaciones de rayos de igual masa. En efecto las cotas que siguen son simétricas y las cuatro cantidades del lado del tablero solo usan masas, incluida la prescrita al principio.

Calculamos $U,V,D$ y
$$
     P_0=\min\left(D,\sum_i u_i\min\left\{\left\lfloor\frac{d-d_i}2\right\rfloor,
                      d-d_i-\max_{j\ne i} d_j\right\}\right).
$$
Es cota superior de $P$ porque por cada unitario del rayo $i$ las parejas de dobles de sus transversales $122$ usan puntos disjuntos en rayos distintos del suyo y distintos entre sí.

Se toman las cotas
$$
 \begin{aligned}
 n&\le\min\{P_0+U/3,(3U+7V+16P_0)/30,(U+5V)/10\},\\
 J&\ge\max\{U/5,2V-4P_0-3U\},\\
 B&\ge\max\{(U+V)/3,V-U,2V-2P_0-3U\},\qquad K\ge\max\{B,2V-3U\}.
 \end{aligned}
$$
Las de $n$ se verifican con (2) cobrando por separado las tres clases de masa cinco. Por ejemplo $3U+7V+16P_0$ da al menos 30 por cada una. Las restantes se obtienen de (8), $B=K-2n,\ J=K-4n$ y (2).

Para cada rayo $i$ denotamos por $U_i,V_i,D_i$ las cuentas entre los **otros** rayos y $F_i=U_i+V_i+D_i$. Se añaden
$$
              n\le\min(F_i,P_0+U_i),\qquad J,B,K\ge U+2V-4F_i.
$$
En efecto, cada transversal contada por $n$ consume al menos una pareja exterior. Las contadas por $H,E$ consumen alguna pareja de unitarios exterior y al menos tres parejas exteriores de cualquier tipo. En (8) y las fórmulas de $J,B$ se descuenta como máximo cuatro por cada pareja exterior usada por una transversal de al menos tres puntos.

### 5.3. Perfiles de transversales

Si sigue faltando un orden, se recorren $E,H,Q,R,P$ enteros no negativos con $P\le P_0$ y (2) con $T=0$ para los presupuestos de parejas. Una transversal exige al menos tantos rayos como puntos en ella. Se imponen además para todo $i$
$$
 \begin{gathered}
    6E+H+3Q\le U_i,\qquad
    6E+3H+3Q+R+P\le F_i,\\
    6E+3H+3Q+R\le U_i+V_i,\qquad P\le V_i+D_i .
 \end{gathered}
$$
En cada caso se quita a lo sumo un punto de la transversal para contar las parejas exteriores. Esto demuestra las desigualdades. Con estos datos $C,n$ ya son exactos y se prueba (3) con $n,4C,4C-2n,4C-4n$.

Cuando ningún orden lo acredita, se toma **cada** $T\ge0$ permitido por (2) y se exige un testigo explícito de (1) en la tabla del §6. Cada testigo contiene el histograma, la lista ordenada de masas y las coordenadas de las marcas desde cero. Se verifica celda a celda mediante la regla local del §2 y se comprueban el multiconjunto de masas, el primer rayo y el extremo si corresponde.

## 6. Órdenes, resultados y reproducción

El [programa](control_tiras_de_dos_columnas.cpp) ensaya los siguientes órdenes después de apartar el primer rayo y el último si es obligatorio.

* Se ordenan las masas libres de menor a mayor y también de mayor a menor.
* Para las impares libres se elige en cada paso la mayor disponible, salvo cuando $k$ es impar y el número de impares ya colocadas, contando el primer rayo, es impar. En ese caso se elige la menor disponible. Se insertan las masas pares libres como un bloque antes de las impares, después de ellas o, si hay al menos dos impares libres, tras la primera. Se ensayan los dos sentidos de orden de las pares.

Para contar $b_j$ con multiplicidades, una franja de ancho $x$ precedida por $z$ columnas contiene $\lfloor(x+(z\bmod2))/2\rfloor$ columnas derechas de parejas. El programa usa esta fórmula tanto para las alturas comunes como para localizar el próximo cambio de altura.

El [registro](tiras_de_dos_columnas.log) contiene los acumulados por $s$.

| Último $s$ | Particiones | Primeros | Pasan al §5.2 | Repartos del §5.2 | Pasan al §5.3 | Residuales antes de $T$ | Pedidos de testigo |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 39 466 | 139 397 | 12 021 | 1 578 280 | 932 | 126 | 143 |
| 29 | 14 336 124 | 69 342 561 | 30 872 | 88 354 321 | 938 | 126 | 143 |
| 38 | 14 363 946 | 69 467 202 | 30 874 | 88 354 489 | 938 | 126 | 143 |

Los 143 pedidos se cubren con 133 certificados distintos en la [tabla de marcas](marcas_tiras_de_dos_columnas.txt). Para encontrarlos se usó Z3 con variables booleanas de edad al menos $j$, imponiendo la regla local, ausencia de edad cuatro y las cardinalidades requeridas. Solo se usa la verificación directa de la tabla en la prueba. No hay pedidos pendientes.

Para reproducir, desde la carpeta de la nota, con C++17 y aserciones activas, ejecutar

~~~sh
clang++ -O3 -std=c++17 control_tiras_de_dos_columnas.cpp -o control_tiras_de_dos_columnas
./control_tiras_de_dos_columnas | diff - tiras_de_dos_columnas.log
~~~

En todos los casos queda un tablero con (1). Al reponer los puntos retirados según el §4 y CT, §3, y aplicar CT, §2, se obtiene un ideal de orden puro con la serie requerida. $\square$
