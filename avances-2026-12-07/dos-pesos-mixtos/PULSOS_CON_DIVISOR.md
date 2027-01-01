# Pulsos con un divisor de la masa exterior

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ un matroide de rango tres sin lazos, simplificado con pesos
dados por las multiplicidades. Fijemos una recta $A$. Llamamos
centros a sus puntos y exteriores a los demás. Sean $b_1,\ldots,b_e$
los pesos de los exteriores y $K=\sum_i b_i$.

**Teorema candidato PDI1, a mano.** Si $e\ge2$ y algún exterior
tiene peso uno, basta que haya suficientes centros de un mismo
peso $c$ divisor propio de $K$ para que el vector $h$ del complejo
de independencia de $N^*$ sea una O-sucesión pura.
La cantidad suficiente solo depende de $K$. Los pesos de los otros
centros son arbitrarios y no se restringe el número de caídas.

Usamos [Pulsos en la tira](PULSOS_EN_LA_TIRA.md), PET.
Los casos en que $c=1$ o todos los exteriores son unitarios ya
están en PET1. Reordenemos los exteriores para tener
$$
                 b_1=1,\qquad b_2=b=\max_i b_i.
$$
Suponemos $2\le c<K$, $c\mid K$, $2\le b<K$.

## 2. Las bandas de reserva

Tomemos $p$ un centro simple, esto es, un punto de $A$ cuyas
rectas distintas de $A$ tienen solo dos puntos.
Solo hay a lo sumo $\binom K2$ centros no simples.
Podemos suponer que aparte de $p$ hay $KR$ centros simples
de peso $c$ para cualquier $R$ suficientemente grande fijado
en función de $K$.

Usamos el tablero de PET, §3, de ancho $K$ y con todas las celdas
de la escalera superior marcadas. Se requiere el histograma $q$
de PET, (2). Una banda ordinaria de alto $s$ tiene marcada
solo la fila superior completa y da $K[s]$, donde
$[s]=1+z+\cdots+z^{s-1}$ y $[0]=0$.

Cada uno de $R$ grupos de $K$ centros simples de la reserva
pide el histograma
$$
                         K\sum_{i=1}^e [c][b_i].
$$
Para el primer exterior ponemos una banda ordinaria de alto $c$.
Para los otros exteriores, un modo de realizar su término
consiste en usar $c$ bandas de alto $b_i$ divididas en $K/c$
intervalos de ancho $c$. Se marca la esquina superior derecha de
cada rectángulo. Las llamaremos bandas divididas. Con las mismas
abscisas de marcas en todas, dan el producto requerido cuando
se protege su borde superior.

Fijemos $M=4K^4$, con $R>M$. En $M$ de los grupos reemplazamos
las bandas divididas del exterior dos. La identidad fundamental es
$$
               [c][b]=\sum_{i=0}^{c-1}\big([b+i]-[i]\big).        \tag{1}
$$
En efecto $[b+i]-[i]=z^i[b]$. Para cada reemplazo ponemos una
banda ordinaria de cada una de las alturas
$b,b+1,\ldots,b+c-1$. Así agregamos una altura de $\binom c2$
y un exceso $K\sum_{i=0}^{c-1}[i]$ en el histograma,
enteramente en edades menores que $c$.
En particular tenemos ahora $M$ bandas ordinarias de altura $b$.

## 3. Orden y protecciones

Sea $E$ la cantidad de centros no simples y $F$ la de rectas
libres, que son las rectas enteramente exteriores.
Tenemos $E+F\le\binom K2$. Para estos centros y rectas usamos,
sin cambios, las bandas de PET, §5, donde se marcan las celdas
de cada rectángulo desde una diagonal en adelante.
Agregan $K(E+F)$ filas al alto que dan los pesos de los
centros no simples. Recordemos su contribución a las edades
positivas. Para una recta $L$ que se usa en estas bandas,
de masa exterior $w$ y peso de centro $u$ o $u=0$ si es libre,
el objetivo en $j\ge1$ es
$$
    \min\{w,(w+u-1-j)_+\}
                   -\sum_{i\text{ exterior en }L}(b_i-j-1)_+ .
$$
El primer término es el aporte real de las marcas en el
rectángulo de esa recta. El exceso total es
$$
          \Gamma_j=\sum_L\sum_{i\text{ exterior en }L}(b_i-j-1)_+
                       \le K(E+F),\qquad j\ge1.                     \tag{2}
$$
Esta cantidad es cero para $j\ge b-1$.

En la reserva del primer exterior tomamos, en vez de $R$ bandas,
$$
      H=R-\frac{K(E+F)+M\binom c2+f}{c},
$$
donde $1\le f\le c$ se elige para que el cociente sea entero.
Así queda espacio para $f$ filas de marcas.
La pérdida $R-H$ está acotada solo en función de $K$.

Debajo de la escalera colocamos de arriba abajo las piezas indicadas.

1. Las bandas de los centros no simples y las rectas libres.
2. Las bandas ordinarias de los reemplazos de (1), primero
   $M-1$ de altura $b$, después las de alturas mayores.
   Se guarda una banda de alto $b$ para el paso 6.
3. Las $f$ filas completas de marcas.
4. Las $H$ bandas ordinarias de altura $c$.
5. Todas las bandas divididas que no se reemplazaron.
6. La banda ordinaria de altura $b$ guardada.
7. Para cada centro simple restante distinto de $p$, de peso $u$,
   una banda de altura $u$ dividida en anchos $b_i$, en el orden
   fijado, con una marca en la esquina superior derecha de cada
   rectángulo.

El alto total es el de la tira. Los pasos 5 y 7 dan las cuentas
de sus productos porque los cortes dentro de cada paso son los
mismos en todas las bandas y hay inmediatamente arriba una banda
ordinaria de altura al menos el máximo de esos anchos.
Esta protección funciona como en PET, §5. Al aplicar pulsos se
conservará la última banda del paso 4 y toda la del paso 6.
En el paso 1 los aportes se conservan por la diagonal de marcas,
como en PET, §5.

## 4. Dos aplicaciones de PET2

Sea $v$ el histograma inicial obtenido en el §3. Para $j\ge1$
tenemos por (1) y (2)
$$
 q_j-v_j=K(R-H)\mathbf 1_{j<c}
     -KM\sum_{i=0}^{c-1}\mathbf 1_{j<i}-\Gamma_j.                   \tag{3}
$$
No hay diferencia para $j\ge\max(b,c)$.
El cálculo solo usa cantidades acotadas en función de $K$,
aun cuando algún peso de centro no simple sea arbitrariamente grande.

**Entre $c$ y $b-1$.** Si $c<b$, la diferencia en esos índices
es $-\Gamma_j$. En las bandas ordinarias de altura $b$ del
paso 2 realizamos tantos pulsos negativos de índice $j$
como indique $\Gamma_j$. La cantidad de pulsos es a lo sumo
$bK(E+F)\le K^4/2$. Se conserva la primera banda y se usan
las siguientes de dos en dos. Alcanzan las $M-1$ bandas y PET2
es aplicable porque $j\le b-1\le K-2$.

**Entre uno y $c-1$.** Para estos índices (3) no cambió en el
paso anterior. Pongamos $Y=\sum_{j=1}^{c-1}|q_j-v_j|$.
Por (2) y (3), $Y$ está acotado en función de $K$.
Elegimos $R$ tan grande que $H\ge2Y+2$ para todos los parámetros
de masa exterior $K$. Esto es posible porque $R-H$ y el lado
derecho de (3) son independientes de $R$.

Usamos el paso 4. Primero colocamos los pulsos positivos con
índices no crecientes, bajo las $f$ filas de marcas. Después
dejamos una banda ordinaria y ponemos los pulsos negativos.
En cada caso usamos un pulso por unidad de diferencia del
signo indicado. Se tiene $j\le c-1\le K-2$ y alcanza la reserva,
incluso conservando ordinaria la última banda del paso 4.
PET2 garantiza las cuentas y los contactos.

Hemos ajustado todas las edades positivas. Los histogramas
tienen igual área, así que también coincide la cuenta de marcas.
Esto demuestra PDI1. $\square$

## 5. Control auxiliar

El [programa](control_pulsos_con_divisor.py) usa el módulo
[de PET](control_pulsos_en_la_tira.py). Arma ocho tableros
completos con 1 095 628 celdas en total y compara los histogramas
por vecindad con la suma de los términos de las transversales.
Para mantener pequeños los ejemplos se toman $M$ y $R$
ajustados a la cantidad efectiva de pulsos, respetando
las reservas de bandas ordinarias para las protecciones.
Se comprueban nueve pulsos negativos en el paso 2 y 1559 positivos
y 57 negativos en el paso 4.

El [registro](pulsos_con_divisor.log) se reproduce con Python
3.12 y aserciones activas.

~~~sh
python3 -B control_pulsos_con_divisor.py | diff - pulsos_con_divisor.log
~~~
