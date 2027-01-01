# Bandas de triples y cuarenta y ocho unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y estrategia

**Teorema candidato asistido por cómputo.** Vale el teorema de [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md), abreviado RT, con $u\ge48$ en vez de $u\ge140$. Precisamente, sea $N$ de rango tres sin lazos, cuyas clases paralelas tengan tamaños uno, dos y tres, en cantidades $u,b,t$. Supongamos que los triples tienen rango tres, hay al menos 48 unitarios y toda recta de la simplificación deja al menos seis puntos fuera. Sean $r$ el rango del dual y $h$ el vector de su complejo de independencia. Si
$$
                         h_{r-3}\le h_{r-2}\ge h_{r-1},
$$
entonces $h$ es una O-sucesión pura.

Falta el tramo $48\le u\le139$. El control recorre parámetros de incidencias con cotas para varias cantidades, sin generar matroides. Se utilizan las bandas de ocho columnas de RT junto con las franjas de borde de [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), abreviado TP. Las franjas que alcanzan el extremo derecho en filas de igual longitud pueden producir la misma cantidad de celdas de edades uno y dos. Así necesitamos menos bandas para compensar la diferencia en las demás franjas.

Conservamos las fórmulas de RT, §§1 y 2, en particular
$$
 D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad
 \sigma=D-J,\quad g=J-2D,\quad\Lambda=h_r-D,
$$
$$
 H=h_{r-2}=3D+\Lambda-\sigma,\qquad -g=D+\sigma,\qquad
                    F_1+g=2\Lambda .
$$
El tablero de área $H$ tiene $W=u+2b+3t-4$ posiciones sobre la diagonal original y cortes $c_L=(w_L-4)_+$. Tomamos como ancho $K=W-\max c_L$ cuando el corte máximo va a la derecha. En los §§2 a 5 usaremos cotas
$$
 k\le K\le k',\quad F_1\ge f,\quad -g\le y,\quad
 D\ge D_0,\quad\Lambda\ge L,\quad \sigma\le U .
$$
La cota $L$ no es una recta. Las cotas bastan simultáneamente y pueden ser inexactas.

## 2. Parámetros recorridos

Sea $A$ una recta con el máximo número $a$ de unitarios y $v=u-a$. Sea $m$ el máximo número de triples en una recta. Con los símbolos de RT, $R$ cuenta las rectas sin triples de masa al menos tres y $\tau=1-t+\sum_L(t_L-1)_+$, de modo que $\sigma=\tau-R$. Se recorren
$$
 0\le v\le u-2,\qquad t\ge3,\quad b\ge0,\quad
 2t+b\le v+9,\qquad 2\le m<t.
$$
Definimos
$$
 \begin{aligned}
 \tau_0&=\max((m-1)(t-m),\lceil(t-1)(t-m)/m\rceil),\\
 S&=u+t-m-b-2\tau_0,\qquad G_0=(a-4)_+,\\
 \tau_1&=\min\left(\binom{t-1}2-\binom{m-1}2,\
                       \tau_0+\left\lfloor(S-G_0)/2\right\rfloor\right).
 \end{aligned}
$$
Se exige $S\ge G_0$, $\tau_0\le\tau_1$. En efecto $\tau_0\le\tau\le\tau_1$ por RT, §§1 y 2. El presupuesto de RT, (2), reteniendo la holgura $\delta$ de TP, (6), da
$$
    E+Q+\delta+2(\tau-\tau_0)\le S .
$$
Aquí $E=\sum_{t_L>0}(u_L-1)_+$ y $Q=\sum_{t_L=0} c_L$. La recta $A$ consume al menos $G_0$ en $E+Q$.

Usamos los valores
$$
 \begin{aligned}
 k&=\max(8,v+3(t-m),2(\tau_0+t-m)),\quad
 k'=W-\max(a-4,3m-4),\\
 f&=\lceil Wv/3\rceil,\quad
 y=t(u+b+t-2)-m(m-2),\quad U=\tau_1,\\
 D_0&=\max((m-1)k,(t-m)u+m(2\tau_0-t+2)-t-\tau_0),\\
 L_*&=\max\left(
 \left\lceil\frac{u(u-1)-(a-3)_+S}6\right\rceil,
 \left\lceil\frac{2av}3\right\rceil\right)-u-b-t+2,\qquad
 L=\max(L_*,\lceil(f-y)/2\rceil).
 \end{aligned}                                                      \tag{1}
$$
Si $k>k'$ se descarta el perfil.

En efecto cada recta deja fuera seis puntos y por lo menos un triple. También deja fuera al menos $v$ unitarios y $t-m$ triples. Al excluir la recta de corte máximo, las demás suman al menos $2(\tau+t-m)$ en cortes por $c_L\ge2(t_L-1)_+$. La cota superior de $K$ usa los dos máximos $a,m$.

Para cada unitario $p$ en $d_p$ rectas se cumple $3(d_p-1)\ge W-\sum_{L\ni p}c_L$, repartiendo la masa restante entre esas rectas. Al sumar se tiene $3F_1\ge uW-aW$. Por otra parte $-g\le F_3$ por RT, (1). Cada triple cuenta a lo sumo $u+b+t-2$ en $F_3$ y cada uno de los $m$ triples de una misma recta ahorra al menos $m-2$ respecto de esa cota.

Para la primera cota de $D$ fijemos una recta $P$ con $m$ triples y uno de esos triples $p$. Se tiene $D=\sum_{L\not\ni p}(w_L-3)_+$ por TP, §2, pues los rayos por $p$ aportan exactamente $n-3$. Por cada otro triple de $P$ los rayos distintos de $P$ suman $n-w_P$ en esa fórmula, sin repeticiones entre los $m-1$ triples. La otra cota de $D$ es (7) de TP antes de su última estimación. Las de $L_*$ son las dos cuentas de parejas de RT, §4, válidas sin las restricciones de tamaño que allí se usan tras obtenerlas.

### Refinamiento si no bastan esas cotas

Para los perfiles que lo requieren se recorren los números $j,h'$ de triples y dobles exteriores a $A$,
$$
 t-m\le j\le t,\quad 0\le h'\le b,\qquad s=v+j+h'\ge6 .
$$
Ponemos $t_0=t-j$, $b_0=b-h'$, $k_0=v+3j+2h'$ y
$$
 G=\begin{cases}
        a-1 & t_0>0,\\
        (a+2b_0-4)_+ & t_0=0 .
       \end{cases}
$$
Se exige $S\ge G$ porque $G$ es la contribución de $A$ a $E+Q$. Se actualizan en orden las cotas siguientes.
$$
 \begin{aligned}
 k&\gets\max(k,\min(k_0,a-1+3(t-m))),\quad k'\gets\min(k',k_0),\\
 \tau_1&\gets\min(\tau_1,\tau_0+\lfloor(S-G)/2\rfloor),\\
 f&\gets\max(f,as-\binom s2+v(a+b_0+t_0-1)),\\
 y&\gets t_0s+j(a+b_0+t_0+s-2)-[m>t_0]m(m-2)-h'(a-s+1)_+,\\
 D_0&\gets\max(D_0,(m-1)k,t(u-1)-t_0(a-1)-m(S-G)-\tau_1),\\
 L&\gets\max(L_*,\lceil(f-y)/2\rceil),\\
 U&\gets \tau_1-h'(a-s+1)_+-[t_0=0,\ a+2b_0\ge3].
 \end{aligned}                                                       \tag{2}
$$
Cualquier recta distinta de $A$ deja al menos $a-1$ de sus unitarios fuera. Las cotas para $f,y,U$ son las de RT, §6, usando que $A$ misma cuenta en $R$ si no tiene triples y alcanza masa tres. Para la última cota de $D_0$ usamos $D\ge F_3-\delta-\tau$ de TP, §4. Los $u$ unitarios vistos desde cada triple dan $F_3\ge t(u-1)-\sum_L t_L(u_L-1)_+$. El descuento en $A$ es $t_0(a-1)$ y el de las demás rectas, sumado a $\delta$, no excede $m(S-G)$.

## 3. Primeros criterios

Para $g\ge0$ basta que
$$
       f\ge W+k',\qquad f\ge2(W+k')\ \text{o bien}\ L\ge W+k'.         \tag{3}
$$
Se aplica (3) del §2.1 de [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md), abreviado TC, porque $F_1+3g=2\Lambda+2g$. El programa exige (3) siempre, incluso si se desconoce el signo de $g$. Si $y\le0$ concluye aquí.

Consideremos $g<0$ y $M=\lfloor W/3\rfloor$. Se tienen $M$ grupos de tres filas desde abajo, completando con filas vacías. Una franja interior en una terna, de ancho $l+1$ con $l\ge1$, da $(D,J)=(l,l+1)$ por RT, §3.1.

### Caso $J-D\ge M$

Basta
$$
            L\ge\max(W+2M,2k'+W+2-M).                             \tag{4}
$$
Sean $x=J-D-M$ e $y'=D-x=M-g>0$. Entonces $H=4x+3y'+\Lambda+M$. Usaremos $x$ cuadrados completos de dos por dos, franjas interiores con suma de parámetros $y'$ y dominós.

Las franjas se colocan a la izquierda, consumiendo las ternas desde abajo hasta alcanzar $y'$. Se toma el ancho total de la fila superior de cada terna hasta la última usada, donde se permite acortar. Alcanzan porque por RT, §3.1, la capacidad total multiplicada por tres es al menos $H-2K-W\ge3y'$. Sea $j'$ el número de ternas usadas, $c$ la anchura de la fila superior de la última y $d'$ el sobrante en esa anchura tras colocar la última franja.

En las dos filas inferiores de esa terna, a la derecha de la franja, caben $\lfloor d'/2\rfloor$ cuadrados. Se pierden allí y en las ternas anteriores a lo sumo $2(K-c)+d'+2$ celdas entre las diferencias de anchura y el recorte. En efecto la suma de las diferencias entre filas extremas de las ternas no pasa de $K-c$ y en el recorte se pierden $3d'-4\lfloor d'/2\rfloor\le d'+2$. Arriba de las ternas usadas los cuadrados alineados dejan fuera a lo sumo $c+W-3j'$ celdas. La pérdida total no excede $2K+2+W-3j'$. Como las franjas usan $3y'+3j'$ celdas, por (4) queda lugar para $x$ cuadrados. Se eligen desde la izquierda en cada par de filas utilizado.

Quedan $\Lambda+M-3j'$ celdas, en un intervalo por fila. Se pierden a lo sumo $W$ al emparejarlas horizontalmente, así que por $\Lambda\ge W+2M$ caben los $M-j'$ dominós necesarios. Esto da las dos edades requeridas. Si $U\le-M$ basta este caso.

## 4. Bandas para $J-D<M$

Podemos sustituir $[k,k']$ por cualquier subintervalo de enteros suponiendo que contiene a $K$. El control prueba primero el intervalo entero. Si hiciera falta, tras (2), intenta el criterio por separado para cada valor de $K$. En esta sección se presupone que el corte máximo está a la derecha.

### Alturas

Sean
$$
 \begin{aligned}
 B&=W-k',\qquad b_*=\lfloor B/3\rfloor,\qquad
 Z=\tau_0+(t+1-2m)_+,\\
 c&=\min(W-k,k'-2Z,\lfloor W/2\rfloor-Z),\\
 H_0&=\left\lfloor k(W+(B-c)_+)/2\right\rfloor .
 \end{aligned}
$$
$B$ acota por abajo el mayor corte y $c$ por arriba el segundo. En efecto, dos rectas aportan a la suma de $(t_L-1)_+$ a lo sumo $\min(t-1,2m-2)$. Las demás suman en cortes al menos $2Z$. Se deducen las tres cotas del segundo corte y se descarta $c<0$. Por la fórmula del área, quitando por separado el triángulo de lado $W-K$ y usando $\sum_{\rm otros}c_L(c_L+1)\le K(c+1)$, se obtiene $H\ge H_0$. Aquí se puede usar también $H\ge WK/2$.

En las primeras $K$ columnas con abscisa $x$ hay al menos $\max(B,W-x-c)$ celdas. Las primeras $3b_*$ filas tienen ancho completo $K$. La fila superior de la terna $i$ desde abajo tiene al menos $\min(k,W-3i+1-c)$ celdas, por la misma estimación de las alturas.

### Selección de las bandas

Intentamos enteros $0\le z\le\min(6,\lfloor k/8\rfloor)$. Para colocar $z$ bandas de RT, §3.3, desde la izquierda y apoyadas abajo, calculamos
$$
 C_i=\left\lfloor\frac{\max(B,W-8i+1-c)-5}{6}\right\rfloor,
                      \quad 1\le i\le z.
$$
Exigimos $C_i\ge1$ para todas. Estas capacidades son no crecientes. Sean
$$
 \begin{aligned}
 s&=\min\left(\max(0,\lceil(M-b_*+U)/2\rceil),\sum_i C_i\right),\\
 s_0&=\min\left(s,\left\lfloor
           \frac{\max(D_0,(m-1)k)-7z}{17}\right\rfloor\right).
 \end{aligned}
$$
Exigimos $s_0\ge z$ y $2s_0>U$. Para los datos reales usamos
$$
       s'=\min(s,\lfloor(D-7z)/17\rfloor)\ge s_0 .
$$
Se distribuye $s'$ entre las $z$ bandas como en la versión corregida de RT, §3.4, dando una unidad a cada una y llenando las capacidades desde la izquierda. Para $z=0$ tenemos $s'=0$. La contribución de las bandas es $(17s'+7z,15s'+7z)$.

Faltan $D'=D-17s'-7z$ celdas de edad dos. Podemos usar $n'=2s'-\sigma$ franjas interiores como máximo y además, sin consumir ese cupo, las primeras $b_*$ ternas con franjas de borde. Una franja de borde se alinea a la derecha y sus $l$ columnas dan $(l,l)$. Si la franja es interior la alineamos inmediatamente después de las columnas ocupadas por las bandas en la fila inferior de la terna. La parte ocupada por bandas es un intervalo inicial que solo puede acortarse al subir de fila.

Para $n\ge0$ pongamos
$$
 P(n)=\sum_{i=1}^{\min(n,M)}
   \left(\begin{cases}
       k,& i\le b_*,\\
       \min(k-1,W-3i-c),& i>b_*
   \end{cases}-8z\right)_+.
$$
Por las alturas, $P(n)$ acota inferiormente la capacidad de las primeras $n$ ternas, usando franjas de borde en las primeras $b_*$ e interiores en las demás. Toda terna admite cualquier parámetro desde cero hasta su capacidad real, omitiendo las de parámetro cero.

### Criterio numérico

Calculamos
$$
 \begin{aligned}
 e&=\max(L-U,H_0-3(y+M))-2k'-W+3s-27z,\\
 n&=2s-U+b_*,\qquad V=(y+M-17s-7z)_+ .
 \end{aligned}
$$
Exigimos todas las condiciones siguientes, además de las ya señaladas.
$$
 \begin{aligned}
 e&\ge0,\qquad L\ge W+20z+s+2M,\\
 s_0&=s\quad\text{o}\quad P(2s_0-U+b_*)\ge16,\\
 3(M-n)_+(V-P(b_*))_+&\le (n-b_*)e\quad\text{o}\quad P(n)\ge y-U-17s-7z .
 \end{aligned}                                                      \tag{5}
$$

Si $s'<s$, por la definición de $s'$ se tiene $D'\le16$ y alcanza la segunda línea de (5).

Si $s'=s$, sea $P_{\rm tot}$ la suma de todas las capacidades reales de las ternas, empezando por las $b_*$ de borde y contando una capacidad por terna. Por RT, §3.1, antes de quitar las bandas se tiene $3P_{\rm tot}\ge H-2K-W$. Al quitar una banda de parámetro $a'$ se pierde a lo sumo ocho de capacidad en $2a'+2$ ternas. Por tanto tras quitarlas
$$
 3P_{\rm tot}-3D'\ge H-3D-2K-W+3s-27z\ge e .
$$
La última desigualdad usa $H-3D=\Lambda-\sigma$ y $D=-g-\sigma\le y+M$.

Tomamos todas las ternas de borde y las $\min(n',M-b_*)$ mejores interiores. Si $n\ge M$ basta la capacidad total. Para $n<M$, sea $P_0$ la suma de las capacidades reales de borde. La de las $n-b_*$ mejores interiores es al menos
$$
       \frac{n-b_*}{M-b_*}(P_{\rm tot}-P_0).
$$
La primera opción de la última línea de (5) implica
$$
    3(M-n)(D'-P_0)\le(n-b_*)e
$$
porque $D'\le V$ y $P_0\ge P(b_*)$. Sumando la capacidad de borde a la del promedio llegamos por tanto a $D'$, y $n'\ge n-b_*$.

Para la otra opción, las ternas de borde y las $n-b_*$ mejores interiores tienen capacidad al menos $P(n)$. Al pasar de $n-b_*$ a $n'$ interiores se ganan al menos $U-\sigma$ unidades, salvo que ya se agote la capacidad total en algún paso. Esto se debe a que cada nueva capacidad aporta al menos uno mientras quede alguna positiva. Así se llega a $D'\le y-\sigma-17s-7z$.

Por tanto se realizan $D'$ celdas de edad dos con franjas, usando $j'\le n'$ interiores. Faltan $n'-j'$ dominós. Quedan
$$
              \Lambda-\sigma+3s'-19z-3j'
$$
celdas. Al emparejarlas horizontalmente se pierden a lo sumo $W+z$. En efecto las franjas de borde dejan un solo intervalo libre. Las interiores dejan también uno solo salvo que la ocupación de las bandas retroceda dentro de la terna. Cada banda termina en la fila intermedia de una terna y solo puede ocasionar un intervalo libre adicional en la fila superior de esta. Por la primera línea de (5) hay lugar para los dominós, pues $j'\le M$, $s'\le s$ y $\sigma>-M$. Así se obtienen los valores solicitados de $D,J$.

## 5. Criterio por el borde de $A$

Esta alternativa se prueba tras (2), con $g<0$ y dejando a la derecha el corte de $A$. Suponemos $B_0=W-k_0>0$ y $k_0\ge8$. Usamos el intervalo
$$
 \tau_0-1-\binom{v+h'}2-b_0(v+h')-ah'\le\sigma\le U .
$$
En efecto, aparte de $A$ cada recta contada por $R$ usa una pareja de exteriores no triples o una pareja formada por un exterior y un punto de $A$ de pesos uno o dos, que no sean ambos unitarios.

Llamemos $l$ al extremo inferior de este intervalo. Para $\sigma\le0$ basta que
$$
 3y\le k_0(B_0-2),\qquad
 L\ge W+3k_0-3\max(1,\lceil(D_0+l)/k_0\rceil).
$$
En ese caso usamos $q=\lceil(-g)/k_0\rceil$ franjas de borde para $-g$ columnas en total. Entran en $3q\le B_0$ filas. En las $d$ columnas que sobran a la izquierda de la última franja, contamos $\lfloor d/2\rfloor$ cuadrados de dos por dos en las dos filas inferiores. Por ello la pérdida en el último grupo es a lo sumo $3d-4\lfloor d/2\rfloor\le d+2\le 2k_0$. Se requieren todavía $-\sigma$ cuadrados completos, por $D=-g-\sigma$. En las filas superiores disponibles se pierden a lo sumo $W-3q+k_0$ celdas al alinear cuadrados. Alcanza pues $H=3(-g)+4(-\sigma)+\Lambda$ y $q\ge\max(1,\lceil(D_0+l)/k_0\rceil)$. Es el argumento de TC, §2.1, usando la altura efectiva.

Recorremos los enteros $\sigma$ del intervalo que no se hayan resuelto así, incluidos los negativos si es preciso. Sea $\rho=B_0\bmod3$. En las primeras $3\lfloor B_0/3\rfloor$ filas se usa RT, §5. En las filas superiores probamos $c$ franjas para $\max(0,-\sigma)\le c\le\min(11,\lfloor k_0/3\rfloor)$, una en cada terna consecutiva empezando justo sobre esas filas. Podemos tomar $l_*$ de ellas de borde y $c-l_*$ interiores. Enseguida especificamos las cotas $q_i$ para sus capacidades y los valores permitidos de $l_*$.

Con $P=\sigma+1+c-l_*\ge1$ requerimos
$$
 \begin{gathered}
   6P\le B_0,\qquad D_0\ge6P+2+c,\qquad q_i\ge1\quad(1\le i\le c),\\
   y-\sigma\le k_0\lfloor B_0/3\rfloor-1+\sum_{i=1}^c q_i .
 \end{gathered}                                                       \tag{6}
$$
En efecto con $P$ piezas de borde de tres por seis, una guarda de tres columnas a su izquierda y las restantes franjas inferiores de borde, RT, §5, realiza diferencia $P-1$ para cualquier cantidad de celdas de edad dos entre $6P+2$ y $k_0\lfloor B_0/3\rfloor-1$. Las franjas superiores realizan diferencia $-(c-l_*)$ y cualquier cantidad entre $c$ y $\sum q_i$. Son intervalos de enteros, por lo que (6) permite llegar a $D$ y a la diferencia $\sigma$.

### Capacidades de las franjas superiores

La terna $i$ de esas filas acaba a altura $3i-\rho$ por encima del rectángulo inferior de $B_0$ filas. Sea
$$
     C=k_0-2(\tau_0+t-1-(t_0-1)_+-(m-1)).
$$
Cualquier corte salvo el de $A$ mide a lo sumo $C$, por las restantes incidencias entre triples. Así podemos tomar $l_*=0$ y $q_i=k_0+\rho-3i-C$ para franjas interiores.

Hay otra opción si $m>t_0$. Ponemos a la izquierda inmediata del corte de $A$ el de una recta con $m$ triples, de largo $x$. Verificamos (6) para todo entero $3m-4\le x\le C$. Si el intervalo es vacío el perfil es imposible. Sobre el rectángulo inferior, las primeras $x$ filas tienen anchura $k_0-x$. Otro corte, fuera de los dos indicados, tiene longitud a lo sumo $C'-x$ con
$$
      C'=C+2\min(m-1,t-m).
$$
Aquí se descuenta un tercer sumando de $(t_L-1)_+$, que no supera $t-m$ porque esa recta comparte como máximo un triple con la de $m$.

Ponga $i_0=[\rho>0]$ y
$$
 l_*=\max\left(0,\min\left(c-i_0,
         \left\lfloor\frac{3m-4+\rho}{3}\right\rfloor-i_0,\sigma+c\right)\right).
$$
Usamos franjas de borde en $i_0<i\le i_0+l_*$. Cada una de esas ternas tiene sus tres filas entre las $x$ filas de ancho constante. Si $\rho>0$ no usamos la primera como franja de borde porque comienza en el rectángulo de abajo. Se toma
$$
 q_i=\begin{cases}
 k_0-x-1+[i_0<i\le i_0+l_*],&3i\le x+\rho,\\
 k_0+\rho-3i-(C'-x),&3i>x+\rho .
 \end{cases}
$$
La segunda cota usa la anchura que queda en la fila superior pese a los demás cortes. El programa puede exigir $D_0\ge6(\sigma+1+c)+2+c$ antes de usar esta opción, que es más fuerte que lo pedido en (6).

## 6. Recorrido y registro

El [control](control_bandas_de_triples.cpp) usa enteros con signo. El [registro](bandas_de_triples.log) se reproduce con

~~~sh
clang++ -O3 -std=c++17 control_bandas_de_triples.cpp -o bandas
./bandas
~~~

Se prueban primero las cotas (1). Si no bastan se recorren todos los refinamientos (2). En cada intento se descartan intervalos de ancho vacíos, se exige (3), se termina si $y\le0$ y en otro caso se prueba (4). Si vale (4) basta $U\le-M$ o el criterio del §4, que en los refinamientos puede aplicarse a los anchos de uno en uno. En los refinamientos que todavía no se resuelvan, siempre bajo (3), se prueba el §5 sin requerir (4).

Se recorrieron 22 913 796 perfiles, de los cuales 32 759 se desglosaron en 650 059 refinamientos. La tabla suma los perfiles no desglosados y los refinamientos.

| Primera salida aplicada | Cantidad |
|---|---:|
| Intervalo de ancho vacío | 164 |
| $y\le0$ | 7 123 |
| (4) y $U\le-M$ | 80 293 |
| Bandas en todo el intervalo | 23 397 705 |
| Bandas por ancho | 45 081 |
| Borde de $A$ | 730 |

No quedó ningún refinamiento pendiente. Esto completa el tramo indicado y la prueba candidata. $\square$
