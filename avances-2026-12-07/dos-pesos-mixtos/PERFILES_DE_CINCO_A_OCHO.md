# Perfiles de cinco a ocho unitarios y conclusión para pesos uno y dos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos.
Supongamos que todas las clases paralelas tienen tamaño uno o dos.
Sea $r$ el rango del dual y $h$ el vector de su complejo de independencia.
Con $h_i=0$ para $i<0$, si
$$
                         h_{r-2}\ge h_{r-3},
$$
entonces $h$ es una O-sucesión pura.

Las clases de tamaño uno se llaman unitarios y las de tamaño dos, dobles.
Escribimos $u,d$ para sus cantidades. La parte nueva es el tramo finito
$$
                 5\le u\le8,\qquad 3\le d\le31                          \tag{1}
$$
con los unitarios no todos colineales, seis o más puntos de la simplificación
fuera de cada recta y $h_{r-1}<h_{r-2}$. Para situarlo se aplican estas reducciones.

- Si $u\le2$ o $d\le2$ se aplica [Tres colas](TRES_COLAS.md).
  Si alguna recta deja hasta cinco puntos fuera, sirve el
  [resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
- Si todos los unitarios son colineales sirve el corolario de
  [Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md).
  Con tres independientes se aplica [Conos en tres caras](CONOS_EN_TRES_CARAS.md).
  La restricción a los dobles tiene rango tres porque una recta que los
  contuviese dejaría a lo sumo tres exteriores. Para $u=4$ se aplica
  [Cuatro unitarios por perfiles](CUATRO_PERFILES.md).
- Si $h_{r-1}\ge h_{r-2}$ sirve [Caída final](CAIDA_FINAL.md).
  Si todas las rectas tienen masa a lo sumo cuatro se aplica
  [Cuadrados por rayos](CUADRADOS_RAYOS.md).
- Para $u\ge9$ sirve [Nueve unitarios](NUEVE_UNITARIOS.md), abreviado NU.
  Para $5\le u\le8$ y $d\ge32$ sirven [Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md),
  abreviado AS, y [Cinco unitarios](CINCO_UNITARIOS_DOS_CAIDAS.md), abreviado CU.

## 2. Reducción a particiones

Tomamos la notación de AS. Sean $W=2d+u-4=r-1$ y $c=(w-4)_+$ para una
recta de masa $w$. El perfil empieza con la lista no creciente de los $c$
positivos, llamados cortes. Se tiene $l=W-\sum c\ge0$. Sean $B$ el mayor
corte, $T=W-B$, $t$ la cantidad de cortes impares y $O$ la suma de estos.
Una recta con $i$ unitarios y $j$ dobles deja al menos seis puntos fuera,
de modo que para $c>0$
$$
              c\le W-\max(6,12-u+i).
$$
En particular podemos imponer esa cota con $i$ sustituido por $c\bmod2$.
El tamaño del tablero $E$ de AS y las dos caídas obedecen
$$
 \begin{aligned}
  H&=|E|=h_{r-2}=\binom{W+1}2-\sum\binom{c+1}2,\\
  D&=H-h_{r-1}>0,\\
  g&=h_{r-1}-h_r-2D=l+\#\{w=3\},\\
  F&=3h_r-h_{r-1},\\
  8D&=2H-(F-g)-4g .
 \end{aligned}                                                       \tag{2}
$$

### Incidencias entre unitarios

Pongamos $C=\binom u2$. Anotamos los $i\ge2$ de todas las rectas con al
menos dos unitarios, en orden no creciente. Cumplen
$$
  \sum\binom i2=C,\quad i\le u-1,\quad i+i'\le u+1
$$
para dos entradas de rectas distintas. Además hay por lo menos $u$ entradas.
En efecto, la matriz de incidencias entre unitarios y estas rectas,
multiplicada por su traspuesta, es la matriz de unos más una diagonal
estrictamente positiva. Cada pareja determina una recta y cada unitario
pertenece al menos a dos porque no son todos colineales. El producto tiene
rango $u$.

Para cada lista sea $R=\sum\lfloor i/2\rfloor$. Por (10) de AS,
$$
                       A=F-g=t-l+2R-u.                               \tag{3}
$$

### Incidencias mixtas

A una entrada $i$ se le puede asignar un corte de igual paridad, de tamaño
al menos $i-4$ y a lo sumo $W-(12-u+i)$. Cada ocurrencia se usa una sola vez.
Se puede omitir la asignación solo si $i\le4$. La puntuación es
$\lfloor i/2\rfloor c$ en caso de asignar y cero en caso de omitir,
salvo que omitir un tres da $-1$. Sea $M$ el máximo de la suma sobre todas
las asignaciones y todas las listas de índice $R$. Si no existe ninguna,
se descarta ese índice.

Afirmamos que
$$
 \max\{l,\ l+ud-(O+3t)/2+C-3R-M\}
             \le g\le l+ud+\lfloor C/3\rfloor.                       \tag{4}
$$
La cota superior cuenta las rectas de masa tres según tengan uno o tres
unitarios. Para la inferior, contemos $ud=\sum ij$ y restemos
$(O+3t)/2$ y el número de rectas de masa tres.
Las rectas con $i=0,1$ dejan cero. Para $i\ge2$ y $c>0$ queda
$$
          ij-\mathbf1_{i\text{ impar}}(c+3)/2
           =\lfloor i/2\rfloor(c+3)-\binom i2 .
$$
Si $c=0$ la misma expresión de la derecha es una cota superior, con la
corrección $-1$ para $i=3$. En efecto, para $i=2$ son posibles $j=0,1$,
y para $i=3,4$ solo $j=0$. Sumando se obtiene (4).

Para maximizar la puntuación de una lista se atienden las entradas en orden
no creciente y se toma el mayor corte permitido que quede. Si no queda
ninguno y la asignación es obligatoria, la lista no sirve. Para verificarlo
fijemos el prefijo ya atendido. Si el corte preferido está en una entrada
posterior, esta tiene la misma paridad, cota inferior menor o igual y cota
superior mayor o igual. Puede recibir a cambio el corte más chico que usaba
la entrada actual. La permuta no baja la suma por el orden de los factores.
Si la entrada actual se omitía, la posterior también admite omisión y en
esa paridad el coste de omitir es el mismo. Si el corte preferido estaba
libre basta usarlo. Esto prueba el algoritmo por inducción.

## 3. Criterios aplicados a los perfiles

Para cada lista de cortes y cada índice $R$ se recorren los enteros $g$
de (4) que dan $D$ entero positivo en (2). Las comprobaciones que siguen
solo usan estos datos. Las marcas y sus sombras tienen el sentido de AS.
Usamos el orden del §2 de AS con un corte máximo al final. Escribimos
$q$ para el número de cuadrados completos de dos por dos,
$L=H-4q$, $\sigma=|t-l-(W\bmod 2)|$ y $F_0=(2L+3\sigma)/4$.

Basta cualquiera de los criterios siguientes.

### 3.1. Criterios directos

- Si $D\le q$ basta $A\ge\sigma$ por AS, §3.
- Si $F\ge W+T-2$ y $D\le q+3P$ usamos NU, §2.
  Aquí $P=0$ siempre es posible. Se admite $P=1$ para $T\ge11$ o para
  $T,B\ge8$ y $P=2$ para $T\ge17$.
- Si $D>q$ tomamos $p=\lceil(D-q)/3\rceil$ y $b=q+3p-D$.
  Se aplica AS, §3, cuando $q\ge16p+b$, $F\ge F_0+2b$ y
$$
     p\le\sum_{j=6,12,\ldots,\ j\le T-2}
       \max\left(0,\left\lfloor\frac{\max(B,T-j-1)-2}{6}\right\rfloor\right).
$$
  En la banda de seis columnas que termina antes de $j$ caben las zonas
  de seis por seis que indica el sumando, apiladas desde abajo. Las
  protecciones caben en el rectángulo de base $T$ y altura $B$ o en
  el triángulo de lado $T$. Las zonas vecinas pueden compartir las
  protecciones como en AS.

### 3.2. Un rectángulo

Si $D<q$ y $A<\sigma$ probamos una zona de dimensiones $x,y$ con aumento
$p$ de la cantidad de marcas respecto de los cuadrados ordinarios.

| $x$ | $y$ | $p$ | marcas |
|---:|---:|---:|---:|
| 6 | 12 | 1 | 19 |
| 8 | 8 | 1 | 17 |
| 8 | 14 | 3 | 31 |
| 8 | 20 | 5 | 45 |

Marcamos las posiciones locales $i,j$ estrictamente positivas con
$i\equiv j\pmod3$, empezando las coordenadas en cero. Las primeras
sombras de las marcas son disjuntas y de tamaño tres. La segunda sombra
cubre la zona. El control recorre todas las celdas de los cuatro rectángulos.
No hay marcas en los bordes inferior e izquierdo.
El recuento y las protecciones del §3 de AS se aplican sin cambios.

Situamos la zona en el origen. Exigimos $T\ge x+2$ y $B\ge y+2$,
o bien $T\ge x+y+1$. En la segunda alternativa el triángulo de lado $T$
contiene también la protección, que no requiere el cuadrado exterior de la
esquina. Con $b=q-D-3p$ se pide
$$
        b\ge0,\qquad q\ge b+xy/4+(x+y)/2,\qquad
        g\ge8p,\qquad F\ge F_0+2b .
$$
La primera sombra de la zona crece en $3p$ respecto de la ordinaria.
Desarmar $b$ cuadrados y aumentar las marcas según (6) de AS da los
valores requeridos.

### 3.3. Triángulos de lados doce y diez

En esta prueba $W$ es impar, $D>q$, $t>l+1$ y $k=(A-\sigma)/4$ es
entero no negativo. Sean $e=(t+l-1)/2$ y $n_1$ la cantidad de cortes
de uno, sin contar posiciones libres. Usamos $i$ triángulos de lado doce
de CU, §4, y $j$ triángulos de lado diez. Probamos $i,j\ge0$, $i+j\le3$.
Con $s=6i+5j$ y $b=4i+4j+q-D$ exigimos
$$
 \begin{aligned}
 s&\le\min(e-l,n_1-(e-l)-1),\\
 b&\ge0,\qquad q\ge15i+10j+b,\\
 0&\le k-i-2j\le e-l-s .
 \end{aligned}                                                     \tag{5}
$$

En la lista de impares y libres de AS las $e$ posiciones pares, numeradas
desde uno, reciben $l$ libres y $e-l$ unos. Se pueden poner $s$ de esos
unos al comienzo de la sublista de posiciones pares y $s+1$ de los demás
al comienzo de las impares. Esto da al menos $2s+1$ unos seguidos,
con abscisa inicial par puesto que los cortes pares están juntos al
principio o al final. Si hay que dejar un máximo impar mayor que uno al
final, queda disponible una posición impar para él.
Como en CU, §5, se pueden usar las primeras $2s$ columnas de esa corrida
en tramos de doce y diez. Cada tramo se apoya también en el corte de
uno siguiente. No hay sucesora externa en el tablero de ninguna celda
del triángulo respectivo.

El triángulo local de lado diez es $x,y\ge0$, $x+y<10$.
Marcamos las ordenadas de la tabla.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| $y$ | 8, 9 | 1, 4, 8 | 2, 5, 7 | 6 | 1, 3, 5 | 4 | 1, 3 | 2 | 1 | 0 |

Hay 18 marcas, 41 celdas en la primera sombra y las 55 en la segunda.
El triángulo ordinario tenía diez cuadrados completos y cinco parciales
de tres celdas. Por tanto ahora tiene cuatro celdas más de edad dos y
el coste $F$ baja en $5\cdot3-(3\cdot18-41)=2$.
El de lado doce da también cuatro celdas más de edad dos y baja el coste
en cinco. Los traslados que salen de las piezas en un paso no pueden
alcanzar la celda de edad dos de un cuadrado ordinario.

Fuera de las piezas se desarman $b$ cuadrados completos y se añade una
marca inferior izquierda en $k-i-2j$ parciales de tamaño tres. Estos
últimos son $e-l$ antes de reservar las piezas por AS, §2.
Las condiciones (5) permiten ambas operaciones. Se obtiene exactamente
$D$ y el cambio de coste es
$$
            -5i-2j+2b+3(k-i-2j)=3k-2(D-q)=F-F_0
$$
por (5) de AS. Con $D$ y $F$ queda determinada la cantidad de marcas.

### 3.4. Cómputo exacto del coste de los colores

Usamos $p=\max(0,\lceil(D-q)/3\rceil)$ cuando $p\le P$ con el $P$ del §3.1.
Seguimos el §2 de NU, pero para la cobertura por tres colores usamos la
cantidad efectiva de marcas. Precisamos el orden para reproducir la cuenta.

Los cortes pares se ordenan de menor a mayor al principio si $B$ es impar
y al final si $B$ es par. Para ordenar las demás posiciones representamos
cada libre por cero, de ancho uno. Si $W$ es impar, ordenamos los impares y
los ceros de menor a mayor con índices $0,\ldots,2e$. Leemos los índices
$e,0,e+1,1,\ldots,2e-1,e-1,2e$. Si $W$ es par, ponemos $z=\min(t,l)$.
Colocamos $l-z$ libres, luego los $t-z$ cortes impares más chicos, y por
último $z$ parejas de libre y corte impar. Los cortes impares conservan
el orden creciente en sentido amplio.

Sea $m=D-3p$. Se toman las $p$ zonas de NU con sus protecciones.
Cuando $p>0$ ocupan un ideal de cuadrados completos cuyas alturas de columna
en cuadrados son $3p-1$ cuatros seguidos de un tres y un dos. Partiendo de
ese ideal, o del vacío si $p=0$, lo completamos hasta $m$ cuadrados.
En cada paso tomamos un cuadrado completo mínimo disponible para conservar
el ideal. Para desempatar, con coordenadas de cuadrado $x,y$ desde cero,
probamos por separado los cuatro órdenes que minimizan
$$
              (x+y,x),\quad x,\quad (y,x),\quad (-\max(x,y),x).
$$

En las celdas restantes $C'$ del tablero se marca una clase de $x+2y$
módulo tres, ahora en coordenadas de celda, y se agregan las celdas de $C'$
aún no cubiertas en un paso. Si $a$ es el número de marcas así obtenido,
basta $3a-|C'|\le F$ para algún orden y algún color. En efecto, la región
interior tiene primera sombra de tamaño triple de su número de marcas,
y las celdas de edad dos están protegidas. El argumento de NU permite
agregar marcas en $C'$ hasta el total pedido. Para contar las adiciones
en el programa basta mirar la altura de la columna actual y de la siguiente,
porque toda sucesora en $E$ de una celda de $C'$ pertenece a $C'$.

## 4. Alcance del recorrido y tabla de certificados

Ejecute con Python 3.12, aserciones activas y un compilador de C++17.

~~~sh
python3 -B control_perfiles_de_cinco_a_ocho.py
~~~

El [programa](control_perfiles_de_cinco_a_ocho.py) compila y ejecuta el
[recorrido](control_perfiles_de_cinco_a_ocho.cpp), verifica las piezas del
§3.2 y la de lado diez, y lee la [tabla](tabla_perfiles_de_cinco_a_ocho.txt).
Véase el [registro](perfiles_de_cinco_a_ocho.log).

Los cortes se generan uno por uno, desde la lista vacía, conservando cada
prefijo no vacío como partición. Los límites de suma, orden y tamaño del §2
se aplican en cada extensión. Se cuentan también las particiones que no se
pueden realizar. Para cada $R$ se comprueba primero si $2H-A$ es múltiplo
de cuatro. Para ahorrar operaciones, antes del cálculo exacto de $M$ se usa
la siguiente cota superior.

Contamos una copia de cada corte asignado, a lo sumo la suma de los $R$
mayores cortes. Si faltan cortes completamos con ceros. Para las copias
adicionales sea $a=\lfloor(C-R)/4\rfloor$. Una entrada con
$\lfloor i/2\rfloor=2$ consume al menos cuatro unidades de $C-R$.
Una con $\lfloor i/2\rfloor=3$ consume al menos doce y no puede haber
dos de ese tipo. No hay multiplicidades mayores. Para las copias adicionales
tomamos entonces la mayor de estas dos cotas.

- Sin entrada de multiplicidad tres, la suma de los $a$ mayores cortes.
- Si $a\ge3$, dos veces $B$ más los $a-3$ mayores cortes tras retirar
  una ocurrencia de $B$. La suma ponderada es máxima poniendo el factor
  dos en el mayor tamaño.

Si una cota inferior $g_0$ en (4) da $A+4g_0\ge2L-7$, entonces $D\le q$
por integridad de $D$ y (2). Con $A\ge\sigma$ o $g_0+A\ge W+T-2$ se
descarta el índice completo por el §3.1. Las mismas pruebas sirven para
terminar antes un recorrido creciente de $g$.

Se obtuvieron las cantidades siguientes. La última columna cuenta las
tuplas de partición, índice $R$ y valor de $g$ que llegan a la tabla.

| $u$ | Particiones | Tuplas restantes |
|---:|---:|---:|
| 5 | 38 362 035 | 316 |
| 6 | 44 984 157 | 16 |
| 7 | 52 683 518 | 70 |
| 8 | 61 628 304 | 3 |
| Total | 197 658 014 | 405 |

Para cada tupla restante se calcula
$$
 h_i=\binom{i+2}2-\sum_c\binom{(i-W+c+2)_+}2\quad(0\le i<W),\qquad
 h_W=H-D,\quad h_{W+1}=H-3D-g .
$$
La parte inicial usa el numerador de independencia del dual. Solo contribuyen
las rectas de masa mayor que cuatro en esos grados. La parte final usa (2).

Quedan 363 vectores distintos, todos con $d\le10$. Cada renglón de la tabla
da el vector, una barra vertical y los pares de exponentes $x,y$ de los
maximales. El tercer exponente es $W+1-x-y$. Se comprueban la no negatividad,
la distinción, la coincidencia exacta del conjunto de vectores y sus 6347
coeficientes. Para esto se divide sucesivamente por las tres variables
cuando se puede y se eliminan repeticiones en cada grado.

La tabla se encontró mediante intercambios de maximales, penalizando la suma
ponderada de los errores absolutos por grado. La verificación usa solo
los datos finales. Esto completa el recorrido de (1) y la prueba candidata
del teorema. $\square$
