# Tres unitarios colineales y cualquier cantidad de dobles

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** Sea $N$ una matroide de rango tres sin lazos. Sus puntos son las clases paralelas. Exactamente tres puntos tienen peso uno y están sobre una recta $A$. Los restantes tienen peso dos. Sean $n$ el número de elementos, $r=n-3$ y $h$ el vector del complejo de independencia del dual. Con $h_{-1}=0$, supongamos
$$
                          h_{r-2}\ge h_{r-3}.
$$
Entonces $h$ es una O-sucesión pura. No se impone una cota mínima de exteriores por recta.

El argumento redistribuye los tamaños de los rayos de los tres unitarios. Basta que **dos** de las tres particiones resultantes sean comparables por refinamiento. Esos dos unitarios se insertan sucesivamente en una misma coordenada y el otro en una segunda coordenada. La tercera queda disponible para ubicar los conos que no exigen las dos caras. Las ideas de inicio son el orden por refinamientos de [Clases excepcionales sobre una recta](../../continuacion-ponderada/geometry/COLINEALES.md) y los cortes en caras distintas de [Cubo](../../continuacion-ponderada/raiz/CUBO.md).

Sean $g$ los dobles en $A$, $s$ los dobles exteriores y $d=s+g$. Por el rango, $s\ge1$. Así $n=2d+3$. Desde cada unitario, las rectas distintas de $A$ parten los $s$ exteriores. Llamaremos partes a los tamaños de los grupos de estas tres particiones, contando repeticiones. Denotemos por $T$ el número de partes uno, por $C$ el de partes dos y por $H$ la suma de las partes de tamaño al menos tres. Éstas serán las partes largas. Escribimos
$$
 \delta=\sum_{\text{largas }k}(k-3),\qquad
 R=\sum_{L\text{ sin unitarios}}(|L|-2),\qquad
 \epsilon=[g=0].
$$
Las longitudes $|L|$ cuentan puntos de la simplificación.

Por la fórmula de diferencias de [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md), §2, el supuesto equivale a $\sum_L(w_L-4)_+\le n-4$, siendo $w_L$ la masa de $L$. La recta $A$ aporta $(2g-1)_+$ y cada parte $k$ aporta $(2k-3)_+$. Por tanto
$$
            H+\delta+C+2R\le2s-\epsilon,\qquad H+2C+T=3s .             \tag{1}
$$

## 2. Redistribución de tres particiones

**Lema.** Dadas tres particiones de $s$ con $H+\delta+C\le2s$, se pueden redistribuir todas sus partes en tres particiones $U,V,W$ de $s$ tales que $W$ refine a $V$. Aquí refinar significa obtener una partición subdividiendo independientemente cada parte de la otra.

Pongamos $q=H-s$. Intentaremos colocar las partes largas en $U,V$ dejando para $W$ solo doses y unos. Si asignamos a $V$ una sublista larga de suma $b$ con $a$ partes impares, basta que
$$
               q\le b\le s,\qquad T\ge a+2((s-b)\bmod 2).              \tag{2}
$$
En efecto, a $U$ le queda espacio $s-H+b$ y a $V$ le queda $s-b$. Los llenamos con el mínimo de unos y el resto doses. Formamos $W$ dividiendo cada parte larga de $V$ en doses y, si es impar, un uno. El número total de unos usados es el lado derecho de (2) más $(s-H+b)\bmod 2$. Tiene la misma paridad que $T$ por $H+2C+T=3s$, luego no excede $T$. Si hacen falta más unos, sustituimos doses por parejas de unos, primero en $U,W$ y después en $V$ cuando $W$ ya consta de unos. Se conserva el refinamiento y se puede llegar hasta $3s-H$ unos.

### Cuando $q\le0$

La sublista vacía basta si $s$ es par o $T\ge2$. Si $s$ es impar y $T=1$, alguna parte larga es impar, pues inicialmente había tres particiones de suma impar. Tomamos una de ellas para $V$ y vale (2). Si $s$ es impar y $T=0$, hay al menos tres partes largas impares. Ponemos una de ellas en $V$ y otra menor o igual en $W$. Las demás partes largas caben en $U$. Las tres filas dejan espacio par, que llenamos con doses. La parte impar de $V$ se subdivide en la de $W$ más algunos doses.

### Cuando $q>0$

Ahora
$$
        m=s-q-\delta\ge C,\qquad T=q+2(m+\delta-C)\ge q+2\delta .
$$
Buscamos una sublista de suma entre $q$ y $s$ con a lo sumo $\lceil q/3\rceil$ partes. Si $m\ge2$, tomamos partes largas hasta alcanzar o superar $q$. Su suma es a lo sumo $q+2+\delta\le s$.

Sean $p$ las partes largas en total. Usamos $3p+2\delta=2s-m$ para los otros valores de $m$.

- Si $m=0$, tenemos $p=2j$ y $s=3j+\delta$. Cualesquiera $j$ partes sirven pues $q=3j$.
- Si $m=1$, tenemos $p=2j+1$, $s=3j+2+\delta$ y $q=3j+1$. Se cumple $j\ge1$, pues una sola parte no puede superar $s$. Si $\delta>0$, elegimos $j$ partes incluyendo una mayor que tres.
- Si $m=1$ y $\delta=0$, resolvemos directamente. Todas las partes largas son treses y hay a lo sumo un dos. Ponemos $j$ treses en cada una de $V,W$, iguales, y el tres restante en $U$. El dos, si existe, cabe en $U$ pues $s\ge5$. Completamos con unos.

Para la sublista obtenida, (2) vale si $q\ge3$ porque $\lceil q/3\rceil+2\le q$. También vale si $T\ge q+2$. Solo resta $q=1,2$ con $T=q$. Entonces $\delta=0$. Si $s$ es impar, un tres en $V$ satisface (2).

Sea $s$ par. Para $q=2$ ponemos un tres y un uno en cada una de $V,W$ e igualamos esas filas con doses. Los demás treses suman $s-4$ y van a $U$, que se completa con doses. Para $q=1$ tenemos $3p=s+1$ y $s\ge8$, porque $s=2$ no permite un tres. Ponemos dos treses en $V$ y un tres y un uno en $W$. Completamos con doses y $W$ refina a $V$ dividiendo un tres en dos y uno. Los treses restantes suman $s-8$ y van en $U$ con cuatro doses. Esto prueba el lema. $\square$

## 3. El polinomio permite la redistribución

Sea $Q$ la restricción simple a los $d$ dobles, inicialmente con peso uno, e $I$ un certificado para el núcleo de dobles con sus pesos reales dos. Escribamos $H_I$ para su polinomio. Cuando la restricción tiene rango menor que tres, usamos el ideal vacío y $H_I=0$.

Al agregar el unitario número $\nu+1$, para $\nu=0,1,2$, el total previo es $B_\nu=2d+\nu$. Las masas de los grupos por ese unitario son $2g+\nu$ sobre $A$ y $2k$ para las partes $k$ de su partición $P_\nu$. Omitimos el primer grupo si tiene masa cero. Usamos la escalera $E_\nu$ de dos variables que corresponde a esta composición, con el grupo de $A$ primero. Para cada corte interno $a$ se toma la esquina de exponentes $(a-1,B_\nu-a-1)$ y todos sus divisores. Si falta todo corte, el ideal es vacío.

La identidad de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) da
$$
        \sum_i h_i t^i=t^3H_I(t)+\sum_{\nu=0}^2 t^{2-\nu}H_{E_\nu}(t).   \tag{3}
$$
En efecto, se clasifican los complementos de rango tres según contengan el último punto o no. Si lo contienen se debe generar el rango dos de la contracción. Si no, se debe generar el rango tres sin el punto, con un factor $t$. Esto vale también si en algún paso no hay complementos de rango tres. Para la contracción de rango menor que dos se usa cero y una composición de un solo grupo.

Por suma de columnas de cada escalera,
$$
 (1-t)^2H_{E_\nu}(t)=1-t^{2s}-\sum_{k\in P_\nu}t^{B_\nu-2k}
                              +|P_\nu|t^{B_\nu}.
$$
La fórmula sigue siendo válida si $2g+\nu=0$ por cancelación. Tras multiplicar por $t^{2-\nu}$, cada parte $k$ aporta $-t^{2d+2-2k}+t^{2d+2}$, sin dependencia de la fila. Por eso podemos usar en (3) las particiones $U,V,W$ del lema en ese orden. No hace falta que las particiones nuevas sean realizables por otra matroide.

## 4. Los conos en las dos caras y el lado libre

Construimos un certificado simple para $Q$ y lo duplicaremos después. Si el rango es menor que tres, el ideal vacío ya tiene todas las inclusiones requeridas, y pasamos directamente al §5. En este apartado $Q$ tiene rango tres.

En las variables $X,Y,Z$ empezamos con todos los monomios de grado hasta $d-3$. Por cada recta de $Q$ de longitud $k\ge3$ debemos excluir los múltiplos de un monomio de grado $d-k$. Llamamos cono al conjunto de múltiplos hasta grado $d-3$ y ancho al número $\beta=k-2$. Si los conos son disjuntos, se obtiene la serie correcta. En efecto, el numerador de rectas hasta grado $d-3$ es $1-\sum_{k\ge3}t^{d-k}$ con una contribución por recta larga. Véase también [Tablero con tres unitarios](TABLERO_CON_TRES_UNITARIOS.md), §4.

Una recta larga de $Q$ es de uno de los siguientes tipos.

- El grupo de $A$ si $g\ge3$.
- Una parte larga entre las de $U,V,W$.
- Una recta sin unitarios de longitud al menos tres.

Fijamos una correspondencia entre partes largas redistribuidas y sus rectas originales, respetando las longitudes. Cualesquiera dos rectas distintas de $Q$, de longitudes $k,k'$, obedecen
$$
                              k+k'\le d+1.                           \tag{4}
$$
En una cara como $X=0$, para una parte larga de tamaño $k$ que sigue a un prefijo de tamaño $b$ en la composición de $d$, usamos
$$
                           Y^b Z^{d-b-k}.
$$
Sus múltiplos ocupan en la coordenada $Y$ las posiciones de $b$ a $b+\beta-1$ y en $X$ solo alcanzan $\beta-1$. En cada cara las partes largas dejan al menos dos posiciones de separación. El grupo $g$, si es largo, usa $Z^{d-g}$, común a las dos caras.

### Colocación

En $X=0$ usamos la composición $g,U$ con abscisa $Y$ y en $Y=0$ la composición $g,V$ con abscisa $X$. Un grupo inicial cero no ocupa espacio. Llamamos activo a un lado de estos dos si contiene una parte larga fuera del grupo común. Cuente $a$ lados activos. Para cada lista $i=U,V$ defina
$$
 Z_i=\sum_{k\in i,\ k\ge3}k,\qquad
 T_i=\sum_{k\in i,\ k\ge3}(k-3),\qquad
 f_i=s-Z_i,\qquad r_i=\max_{k\in i}(k-2)_+ .
$$
Los conos libres son los de la lista $W$ y los de las rectas sin unitarios. Su ancho total es
$$
                         B=R+\sum_{k\in W}(k-2)_+ .
$$
Cada parte larga $k$ de $W$ cuesta $2k-3>2(k-2)$ en (1). En los lados activos se tiene $Z_i+T_i\ge2r_i+1$. De (1) obtenemos
$$
 \sum_{i=U,V}(Z_i+T_i)+2B\le2s-\epsilon,\qquad
                 2(B+r_U+r_V)+a\le2s-\epsilon .                      \tag{5}
$$

Supongamos primero
$$
                          B+r_U+r_V\le d-2.                          \tag{6}
$$
En cada lado ponemos tras $g$ las partes cortas y después las largas. Los conos de las dos listas son disjuntos. En efecto, cuando ambas son activas basta $g+f_U\ge r_V$ o $g+f_V\ge r_U$ por los rangos de abscisas descritos. Si fallaran ambas, de $r_i\le T_i+1$ saldría
$$
                 f_U+f_V\le T_U+T_V-2g
$$
en contradicción con $f_U+f_V\ge T_U+T_V+2B+\epsilon$ de (5), pues $2g+\epsilon>0$.

En $Z=0$ ponemos los conos libres consecutivos con abscisas $X$ desde $r_U$ en adelante, reservando las últimas $r_V$ posiciones. Hay $d-2$ posiciones de cero a $d-3$. Si el intervalo comienza en $b$ usamos $X^bY^{d-b-k}$. Por (6) los exponentes son no negativos y cada múltiplo tiene $X\ge r_U$, $Y\ge r_V$ en sus exponentes. Estos conos son disjuntos entre sí y de los de las dos listas. Además un cono en el vértice de $Z$ y otro en $Z=0$ tienen generadores con mínimo común múltiplo de grado $2d-k-k'\ge d-1$ por (4). Esto separa también el cono común si existe.

### Pureza

Si un monomio permitido $M$ de grado menor que $d-3$ no pudiera crecer, los tres productos $XM,YM,ZM$ pertenecerían a tres conos distintos. En efecto un generador que dividiera dos productos dividiría a $M$. Tampoco dos productos pueden pertenecer a conos de una misma cara de las listas $U,V$, incluido el grupo $g$, por las posiciones de separación.

El producto $ZM$ no puede entrar en un cono de $Z=0$, porque su generador dividiría a $M$. Si entra en el cono común, los demás productos no pueden entrar ni en los conos de las listas ni en los del lado libre. En este último caso el mínimo común múltiplo de los generadores tendría grado a lo sumo $\deg M+2\le d-2$, contrario a (4).

Si $ZM$ entra en un cono de $U$, el producto $YM$ no puede entrar en otro de $U$ ni en uno de $V$, pues los de $V$ no usan $Y$ en sus generadores. Debe entrar en un cono libre. El exponente de $X$ en $M$ sería a la vez menor que $r_U$ y al menos $r_U$. Si $ZM$ entra en un cono de $V$, se razona con $XM$. Esto prueba la pureza.

### Cuando no vale (6)

Por (5) se cumple (6) si $a=2$. Si $a=1$ y falla (6), necesariamente $g=0$ y $B+r_U+r_V=s-1$. El único lado activo tiene una sola parte larga. En efecto en (5) hay igualdad y cualquier segunda parte larga daría exceso estricto en $Z_i+T_i\ge2r_i+1$. En ese lado ponemos la parte larga **primera**, en el vértice de $Z$, y después las partes cortas. Los conos libres caben consecutivos en $Z=0$ pues $B\le s-2$. El cono del vértice está separado de todos ellos por (4).

Si $a=0$ y falla (6), por (5) se tiene $g\le1$ y $B=d-1$. No hay cono común. Tomamos un cono libre cualquiera y lo ponemos en el vértice de $Z$. El resto cabe en $Z=0$. Otra vez vale (4). En ambos arreglos la pureza es inmediata por el mismo argumento de los tres productos. El único cono que podría recibir $ZM$ está separado de los demás por (4). Cuando $a=0$, los conos libres proceden de rectas sin unitarios, pues $W$ refina a $V$.

## 5. Inclusiones y pegado

Para la primera cara, si $(x,y,z)$ es un exponente permitido simple, la composición $g,U$ tiene algún corte interno en
$$
                             [\,y+1,d-z-1\,].
$$
De lo contrario las posiciones del intervalo, que tiene al menos dos enteros, quedarían estrictamente dentro de un solo grupo de longitud $k\ge3$ que empieza en $b$. Tendríamos $y\ge b$ y $z\ge d-b-k$. Se habría excluido el monomio en el §4. El argumento incluye al grupo $g$ si es largo. Lo mismo vale en la segunda cara, con $g,V$ y la ventana $[x+1,d-z-1]$.

Duplicamos el ideal simple sustituyendo cada vector de exponentes $\alpha$ por $2\alpha+\eta$ con $\eta\in\{0,1\}^3$. Esto da $I$ puro de grado $2d-3$ si no es vacío. La serie es $(1+t)^3H_Q(t^2)$, la del núcleo duplicado por el numerador de rectas. Tomamos las composiciones de las dos primeras caras con los órdenes fijados y ordenamos $W$ como refinamiento de $V$.

1. Multiplicamos $I$ por $X$ y agregamos $E_0$ en $X=0$, con coordenadas $Y,Z$. La proyección de $I$ está contenida en $E_0$. En efecto, un corte simple $c$ de la primera ventana da el corte $2c$, cuya esquina domina $(2y+1,2z+1)$.
2. Multiplicamos el resultado por $Y$ y agregamos $E_1$ en $Y=0$, con coordenadas $X,Z$. La parte procedente de $XI$ cabe en la proyección porque el corte $2c+1$ de $E_1$ para la segunda ventana domina $(2x+2,2z+1)$. La parte procedente de $E_0$ tiene $X=0$ y exponente de $Z$ a lo sumo $2s-1$. Queda cubierta por el primer corte $2g+1$ de $E_1$.
3. De nuevo multiplicamos por $Y$ y agregamos $E_2$ en $Y=0$ con las mismas coordenadas. La proyección previa es $E_1$. Cada corte de $E_1$ aparece aumentado en uno en $E_2$ por el refinamiento. El total también aumenta en uno, luego la nueva esquina domina la anterior.

En todos los pasos las inclusiones garantizan cierre por divisores. Las partes vacías no exigen ninguna inclusión. Cada nueva escalera no vacía tiene maximales de grado $B_\nu-2$, el mismo grado que los maximales previos trasladados, si los hay. La última escalera es no vacía porque $s\ge1$ y $2g+2>0$. Se obtiene un ideal puro de grado $2d=r$ con la serie (3). $\square$

## 6. Ejemplo y controles

Tomemos $s=7$, $g=1$. Numeremos los dobles exteriores de uno a siete. En cada una de las siguientes filas se dan los grupos exteriores de al menos dos elementos vistos desde un unitario. Los restantes grupos tienen un solo elemento.
$$
 \begin{array}{c|l}
 1 & 12,\ 34,\ 56\\
 2 & 135,\ 24\\
 3 & 1467
 \end{array}
$$
Tomamos como rectas $A$, las uniones de cada grupo con su unitario y los pares no cubiertos. Cada par aparece una vez, lo que define una geometría simple de rango tres. Toda recta deja al menos seis puntos fuera. Las tres particiones iniciales son distintas y tienen cuatro partes cada una. Ninguna refina a otra. Se pueden usar
$$
            U=(4,3),\qquad V=(2,2,2,1),\qquad W=(2,1,1,1,1,1).
$$
Los cuatro últimos coeficientes de $h$ son $92,94,75,29$.

El [programa](control_tres_unitarios_colineales.py) y el [registro](tres_unitarios_colineales.log) comprueban la redistribución en $58913$ listas de tamaños con $s\le22$. Para $d\le8$ se prueban también listas de longitudes de las rectas sin unitarios. Se agregan controles de (4) y del número total de pares. Hay $2842$ comprobaciones por recuento de divisores de los maximales, incluidos los arreglos del §4 cuando falla (6) y los núcleos de rango menor que tres. Se permiten perfiles artificiales y no se afirma que todos procedan de geometrías. Los controles no intervienen en la prueba.
