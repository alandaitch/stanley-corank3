# Canje de rayos entre centros de pesos distintos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Conservar la serie al cambiar el tamaño de un grupo

Sea $N$ de rango tres sin lazos, con pesos enteros positivos en su
simplificación y con $h$ el vector del complejo de independencia del
dual. Una recta $A$ contiene varios puntos llamados centros. Todos los
puntos restantes se llaman ordinarios y tienen un mismo peso $b$.
Puede haber ordinarios en $A$. Son $g$ en ella y $s\ge1$ fuera. Cada
centro $v$ de peso $a_v$ da una partición $P_v$ de los $s$ exteriores
por las rectas que pasan por él distintas de $A$. Las partes cuentan
puntos, no pesos.

**Lema del canje entre pesos.** Se conservan todos los coeficientes
de la serie si se hace la sustitución de esta tabla, para $a>0$ y
$k\ge3$. Los tamaños de grupo se indican con sus repeticiones.

| Peso de centro | Antes | Después |
|---|---|---|
| $a$ | un $k$ y $k-2$ unos | $k-1$ doses |
| $a+b$ | $k-1$ unos | un $k-1$ |

Los centros, sus pesos, $g,s$ y la lista de tamaños de las rectas que
evitan a todos los centros quedan fijos. Se pueden usar varias copias
de la regla simultáneamente, sin repartir los datos en particiones en
los pasos intermedios. Basta que al final se obtenga el número debido
de particiones de $s$ por cada peso. Lo afirmado es una identidad de
series. En la construcción geométrica posterior se justificará qué
hacer si los datos nuevos no vienen de una matroide.

**Prueba.** Se usa el numerador de [Diferencias](DIFERENCIAS.md), §2,
hasta el grado $n-3$, donde $n$ es la masa total. A cada recta de
masa $w$ le corresponde un término de signo negativo con exponente
$n-w$. Cada punto de peso $c$ en $f$ rectas aporta $f-1$ términos de
signo positivo y exponente $n-c$. Basta demostrar la igualdad antes
de eliminar los términos de grado mayor que $n-3$ del recuento de
rectas y puntos.

La masa $a+kb$ se conserva, pues es $(a+b)+(k-1)b$.
Las $k-1$ rectas de masa $(a+b)+b$ pasan a ser $k-1$ de masa $a+2b$.
Solo se pierden $k-2$ rectas de masa $a+b$.
Para cada centro, $f-1$ es el número de partes de su partición.
La cantidad total de partes para el peso $a$ se mantiene y la del peso
$a+b$ baja en $k-2$. Esto compensa la pérdida.

La suma de incidencias con puntos ordinarios también se conserva porque
cada fila sigue sumando $s$. Respecto de la restricción a los ordinarios,
se cambia una recta de tamaño $k$ por una de tamaño $k-1$ y se ajustan
las parejas. En efecto, el número de parejas cubiertas por las partes
involucradas sigue siendo
$$
                  \binom k2=\binom{k-1}2+(k-1).
$$
En particular no cambia la lista de rectas de dos puntos que no
contienen centros, entendida solo por sus cantidades. La cuenta del
numerador termina la prueba. $\square$

## 2. Aplicación con tantas caídas como se quiera

**Teorema candidato a mano.** Suponga $b\ge2$. Hay un centro $p$ de
peso libre, $u$ centros de peso $a$ y $t\ge1$ centros de peso $a+b$.
Los tres grupos de centros se declaran por separado aunque el peso de
$p$ coincida con otro. No hay más centros. Suponga $u+t\ge2$. Sean
$\mathcal U,\mathcal T$ las listas de partes con repeticiones de los
centros de peso $a,a+b$, respectivamente, sin contar $p$. Escriba
$$
\begin{aligned}
 d_p&=s-|P_p|,\qquad R_0=\sum_{L\text{ sin centros}}(|L|-2),\\
 D&=\sum_{k\in\mathcal T}(k-1),\qquad
 R_1=\sum_{k\in\mathcal U}(k-2)_+,\qquad
 B_1=\sum_{k\in\mathcal U}(k-1).
\end{aligned}
$$
Si
$$
          d_p+2D+2R_1+R_0\le s,\qquad B_1\le u\lfloor s/2\rfloor,    \tag{1}
$$
entonces $h$ es una O-sucesión pura. El peso de $p$ no figura en las
condiciones. El valor $a$ puede ser mayor, menor o igual que $b$.

**Consecuencia para las caídas.** Sean $a<b$, $z=2b+a$ y $r=n-3$.
Si $a_p\ge z-1$ y $h_{r+2-z}\ge h_{r+1-z}$, la primera desigualdad
de (1) es automática. Por tanto solo hace falta comprobar la segunda.
Para $b=2,a=1$ esto da tres caídas y un punto de peso al menos cuatro.
Las partes de los unitarios pueden ser arbitrariamente grandes.
Para $a=1$ y $b$ creciente no se exige un divisor común de los pesos.

En efecto, por [Formas de cuatro](FORMAS_DE_CUATRO.md), §2, al truncar
los pesos en $z$ el presupuesto tras descontar $A$ es $bs$.
El centro $p$ gasta al menos $bs-s+d_p$. Una parte de peso de centro
$a+b$ cuesta $b(k-1)$ y una de peso de centro $a$ cuesta $b(k-2)_+$.
Una recta con $j\ge3$ ordinarios y sin centros cuesta
$b(j-2)-a\ge j-2$ porque $a\le b-1$. Resulta
$d_p+bD+bR_1+R_0\le s$.

## 3. Construcción para (1)

Canjee todas las partes largas, de tamaño al menos tres, de
$\mathcal U$. Después hacen falta $B_1$ doses entre las $u$ filas de
peso $a$, pues la contribución de cada parte $k$ es $k-1$.
Caben por (1), completando las filas con unos. En las de peso $a+b$,
las partes de tamaño al menos dos ocupan en total
$$
   \sum_{k\in\mathcal T,\ k\ge2} k+
   \sum_{k\in\mathcal U,\ k\ge3}(k-1)
       \le 2D+2R_1\le s.
$$
Todas van en la primera de las $t$ filas. Complete con unos.
En los dos grupos el número requerido de unos coincide con el de la
regla porque se conserva el total de tamaños en cada grupo.

Insertaremos en el eje $X$ solo la fila de $p$. En el eje $Y$ use
primero las $t$ filas de peso $a+b$ y luego las $u$ filas de peso $a$
ordenadas por número no creciente de doses.

### El núcleo modificado

En la restricción simple a los $d=s+g$ ordinarios conserve la recta
común de $g$ puntos si tiene al menos dos. Conserve los tamaños de
todas las rectas sin centros. Conserve también todas las partes de
tamaño al menos dos por $p$. Para las otras filas use las nuevas
partes de tamaño al menos dos. Todos estos tamaños, con repeticiones,
describen los datos de rectas del núcleo. La cuenta de parejas del
§1 sigue dando $\binom d2$. Cada tamaño de al menos tres se identifica
con uno anterior distinto, de tamaño igual o mayor. En particular dos
tamaños de rectas distintas suman a lo sumo $d+1$.

Para el núcleo de pesos uno se pide, en grados hasta $d-3$, la serie
cuyo numerador tras multiplicar por $(1-y)^3$ es
$1-\sum_K y^{d-K}$, contando esos tamaños $K$. Se trata de datos
numéricos. Construimos la serie y las proyecciones sin apelar a la
existencia de una geometría nueva.

Las filas visibles son $P_p$ y la primera fila de peso $a+b$.
Las únicas partes largas están en esas filas. La suma de anchos
de conos libres es $R_0$. En la notación de
[Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), abreviado DC, §3,
tenemos
$$
        \sum_{\rm visibles,\ k\ge3}(2k-3)+2R_0
                   \le 2d_p+2D+2R_1+2R_0\le 2s.                     \tag{2}
$$
En efecto por $p$ y por los centros originales de peso $a+b$ basta
$2k-3<2(k-1)$. Para el grupo acortado desde $k$ basta
$2(k-1)-3<2(k-2)$. La desigualdad entre extremos es estricta si hay
alguna parte larga visible.

Si $d\le2$ o hay un tamaño $d$ se toma el ideal vacío para el núcleo.
En este último caso la cuenta de parejas excluye otras rectas de
tamaño al menos dos. En los demás casos aplique el argumento de DC,
§3, con el parámetro auxiliar $e=0$, como en Formas de cuatro, §3.
Precisamos los datos que requiere.

- A cada tamaño $K\ge3$ se le asigna un generador de grado $d-K$.
  Se distinguen los de las dos filas visibles, el grupo de tamaño
  $g$ y los demás. En las composiciones de las dos filas se usan los
  tamaños nuevos con sus repeticiones. Solo el grupo inicial es común.
- La separación en el vértice común usa (2). El caso que movería una
  parte entre las dos filas necesita igualdad con ambos lados activos
  y no puede ocurrir. Para la separación de los demás conos basta (2)
  y la cota $K+K'\le d+1$. En el extremo de $d$ conos libres de ancho
  uno se tiene $3d\le\binom d2$ por la cuenta de parejas.
- La prueba por múltiplos y las ventanas de
  [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md), §§4–5,
  usan solo las posiciones de estos generadores. No necesitan asignar
  los puntos de una geometría a las rectas de la lista nueva.

Resulta un ideal puro con la serie indicada y las dos proyecciones
visibles. Dilate por $b$ los tres ejes. Para insertar los centros en
los órdenes descritos se usa como grupo inicial $bg+v$ si es positivo,
donde $v$ es la suma de pesos de centros ya insertados. Las demás
partes se multiplican por $b$. Las dos primeras inclusiones, una por
eje, y los refinamientos se prueban como en Formas de cuatro, §4.
Al pasar del último centro de peso $a+b$ al primero de peso $a$ los
tamaños de llegada son como máximo dos. Para un corte de salida
$bg+v+bj$, tome el último corte exterior de llegada $j'\le j$ en
cantidades de puntos, admitiendo cero. Entonces $j-j'\le1$ y
$bg+v+(a+b)+bj'$ es un corte propio con avance entre cero y $a+b$.
Esto da la inclusión en la única transición que podría no ser un
refinamiento. Anteponer la escalera tantas veces como el peso del
centro y trasladar el ideal previo preserva el cierre y la pureza.

### Verificación algebraica sin geometría auxiliar

Para una serie $H(y)$ con masa total $m$ en tres variables use
$P(x)=x^m(1-x^{-1})^3 H(x^{-1})$. Para el núcleo simple esta expresión
es
$$
           X^d-\sum_K X^K+\alpha X+\beta                            \tag{3}
$$
en una variable $X$. En efecto, los términos de grado al menos tres
son los prescritos, y la expresión se anula al orden al menos tres en
uno. Para $d\ge3$ el coeficiente cuadrático es $-\#\{K=2\}$ por la cuenta de parejas.
Los coeficientes $\alpha,\beta$ se determinan anulando la primera
derivada y el valor en uno. También para el núcleo vacío se cumple (3)
por la cuenta de parejas, con la lista vacía cuando $d=1$.
La dilatación da $X=x^b$.

Por cada centro de peso $c$ y partición $P_v$, el efecto de la inserción
es sumar al polinomio de masa anterior
$$
   (x^c-1)\left(x^{bd+v}-x^{bg+v}-\sum_{j\in P_v}(X^j-1)\right).     \tag{4}
$$
Se obtiene de la serie de la escalera, multiplicada por
$1+y+\cdots+y^{c-1}$, y del traslado. Los dos primeros términos del
paréntesis telescopan al sumar sobre los centros. Los restantes
dependen solo de las partes reunidas por peso.

Para un canje ponga
$$
                     F=X^{k-1}-1-(k-1)(X-1).
$$
La suma de $X^j-1$ cambia en $F$ para el peso $a+b$ y en $-XF$
para el peso $a$. Por tanto (4), sumada, cambia en
$$
       -\big(x^{a+b}-1-X(x^a-1)\big)F=-(X-1)F.
$$
A su vez el cambio en (3) es $(X-1)F$. En efecto hasta términos
lineales y constantes es
$X^k-X^{k-1}-(k-1)X^2$, y el valor y la derivada deben anularse en
uno. Se compensan exactamente. Con los datos originales (3) y (4)
dan el numerador de la matroide por eliminación y contracción,
incluidos los pasos antes de llegar al rango tres, por la suma sobre
conjuntos generadores. Por tanto el ideal construido da todos los
coeficientes correctos. $\square$

## 4. Control auxiliar

El [programa](control_canje_de_rayos.py) compara los polinomios antes
y después del canje para 1701 ternas de parámetros. También construye
96 ideales para una recta $A$ con tres centros de pesos $a_p,a+b,a$
y una única recta larga adicional con el centro de peso $a$ y $k$
exteriores. Usa $3\le k\le10$, $2\le b\le5$ y tres elecciones de los
otros parámetros, incluidos $a=b$ y $a>b$. Después del canje sitúa
el grupo de tamaño $k-1$ al comienzo de la segunda composición visible.

Se comprueban las inclusiones en las tres inserciones, la pureza y los
5616 coeficientes por columnas de divisores. El [registro](canje_de_rayos.log)
se reproduce con Python 3 y las aserciones activas. Los ensayos no son
parte de la prueba.
