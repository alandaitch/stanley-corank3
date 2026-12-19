# Tres pesos excepcionales en cualquier sistema de Steiner de pares

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N un matroide simple de rango tres cuyas rectas tienen todas el mismo número de puntos. Sean tres puntos cualesquiera de N y asignémosles pesos enteros positivos arbitrarios. Los restantes tienen peso común w, también entero positivo arbitrario. El vector h del dual de la expansión es una O-sucesión pura.

Esto incluye **todos los planos proyectivos y afines finitos**, sin condición sobre el orden ni sobre los tres pesos. Si los tres puntos son colineales se admiten, de hecho, pesos arbitrarios en toda su recta. La prueba es para Stanley y usa hasta tres ejes.

El caso de un peso excepcional aparece en el [Corolario 10.2](../../avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md). Para tres vértices independientes, [W1-MT-Tri](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) trata ciertos rangos de pesos en planos. Partimos de la [construcción periódica en el plano proyectivo](TRI.md). Aplicamos el mismo patrón con otra cantidad de bloques y otra regla de fusiones. En particular la construcción depende sólo de los parámetros del diseño y de si los tres puntos están sobre una misma recta.

## 1. Parámetros

Escribimos $q+1$ para el tamaño de cada recta, n para la cantidad de puntos, t para la cantidad de rectas por punto y b para el número de rectas. Como cada pareja está en una sola recta, el espacio es un diseño $S(2,q+1,n)$, y
$$n=tq+1,\qquad b=\frac{nt}{q+1},\qquad t\ge q+1.$$
La última desigualdad sale de mirar una recta desde un punto ajeno. Si $q=1$ la simplificación es uniforme. Basta la pila real que borra por cualquier orden hasta dejar dos puntos, pues en cada contracción las clases son individuales y pasar a la siguiente elimina una sola clase. En adelante $q\ge2$.

## 2. Pesos en una recta completa

Sea L la recta. Fuera de ella quedan $W=(t-1)q$ puntos. Cada punto de L los ve en $t-1$ clases de tamaño q. En el complemento Q todas las rectas tienen tamaño q o $q+1$. Q tiene rango tres porque $W\ge q^2>q+1$.

Primero usamos peso uno fuera de L. Elegimos una recta máxima de Q de tamaño K y $k=W-K$. Por [D′](../../continuacion-2026-11-27/informe.md) y el [Lema 16 de RY](../../avances-2026-11-29/rayos/RESULTADO.md) hay una pila con k pisos cuya última parte en cada piso s mide al menos
$$1+\#\{i\ge1:\min(k,R_i)\ge s\},\qquad R_i=\sum_{F\ne L_0}(|F|-1-i)^+,$$
donde $L_0$ es la recta elegida y la suma recorre las demás de Q. Para $1\le i\le q-2$ cada una aporta al menos uno. Hay al menos $W-1$ de ellas por el argumento de rango de D′. Así la última parte mide al menos $q-1$ en todo piso.

En la cara lateral de ese extremo, la columna s tiene altura a lo sumo $W-s-(q-1)$. El primer múltiplo de q mayor o igual que s difiere a lo sumo en $q-1$ y es a lo sumo $W-q$ porque $s\le k\le W-q$. Es un corte propio de la escalera de $t-1$ clases iguales a q. Esa escalera contiene toda la cara. Al dilatar por w, las clases pasan a medir qw y la inclusión se conserva.

Agregamos el primer punto de L por esa pared mediante [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). Para agregar los siguientes sobre el mismo eje, ordenamos primero las $t-1$ clases de masa qw y al final la clase con toda la masa ya agregada de L. Los cortes anteriores se conservan y la masa total aumenta. Las escaleras quedan anidadas y cada nueva cara es la última escalera agregada. Esto prueba el caso colineal.

## 3. Un triángulo. Las paredes y el núcleo

Quitamos los tres vértices y llamamos Q a lo que queda. Tiene $W=tq-2$ puntos y rango tres, pues $tq-2\ge q(q+1)-2>q+1$ para $q\ge2$. Usamos fondo unitario y al final dilatamos.

La contracción en cada vértice sobre Q tiene dos clases de tamaño $q-1$ y $t-2$ de tamaño q. Empleamos en las tres paredes la escalera B de composición
$$(q-1,\ \underbrace{q,\ldots,q}_{t-2},\ q-1).$$
Sus cortes $L_i=iq-1$, $1\le i\le t-1$, se reflejan entre sí respecto de W. Las tres aristas requieren longitud $W-q+1$, alcanzada por ambos extremos de B. Por el [pegado cúbico](CUBO.md) basta dar un ideal puro G de Q con sus tres caras dentro de B.

## 4. Pisos periódicos

Usamos $k=W-(q+1)=(t-1)q-3$ pisos. Para $s=1,\ldots,k$ escribimos $s=aq+j$ con $0\le j<q$ y $m=t-2-a$. La composición tiene masa $W-s$. Una potencia indica repetición y se omiten las partes cero.

* Si $j=0$, la composición es $(q-1,q^m,q-1)$.
* Si $j>0$, partimos de
$$
(q-1-j,\ j,\ (q-j,j)^m,\ q-1-j).\tag{2}
$$

Para un j fijo positivo, hay en total $D=\binom{t-1}{2}$ pares interiores $(q-j,j)$ entre todos los pisos de ese residuo. En efecto, aparecen $m=t-2,t-3,\ldots,1$ y a veces $m=0$. Ordenamos los pares por a creciente y dentro de cada piso de izquierda a derecha. Para cada j usamos el mismo orden de las posiciones $(a,\text{índice del par})$. Fusionamos en q los primeros $d_j$ pares. Además, para $q\ge3$ dividimos en dos unidades la entrada j que precede a todos los pares en $s=2$. Esta división se hace una sola vez.

Definimos
$$A=t^2-b=\frac{t(t-1)}{q+1}.$$
Es entero. Para $q\ge3$ se cumple $A\le D$ porque $(q-1)t\ge2(q+1)$. En el caso $q=2$ sólo se necesita $A/2-1\le D$, que vale para todo $t\ge3$. Si q es par, A es par por ser el denominador impar. Usamos las siguientes cantidades.

| q | Valores de $d_j$ |
|---|---|
| 2 | $d_1=A/2-1$ |
| 3 | $d_1=0,\ d_2=A-1$ |
| 4 | $d_1=0,\ d_2=A/2-1,\ d_3=A$ |
| $\ge5$ | $d_1=d_2=0,\ d_{q-2}=A-1,\ d_{q-1}=A$. Para $3\le j\le q-3$ se toma $\lfloor A/2\rfloor$ si $2j\le q$ y $\lceil A/2\rceil$ si $2j>q$ |

Todos están entre 0 y D y son no decrecientes al aumentar j. Para $q\ge3$ se cumple
$$d_\mu+d_{q-\mu}=A-[\mu=2]-[\mu=q-2],\qquad 1\le\mu\le q-1,\tag{3}$$
con los indicadores sumados aun si coinciden. En particular $\sum_jd_j=(q-1)A/2-1$, identidad que también vale para $q=2$ por la tabla.

## 5. Inclusiones

Cada composición tiene al menos dos partes. Si $j<q-1$ sirven las dos puntas y si $j=q-1$ queda la entrada j más al menos un par, posiblemente fusionado. Un corte l del piso s da el rectángulo $x<W-s-l,\ y<l$ en $z=s-1$.

Los finales de los tramos de longitud $q-1,q,\ldots,q$ anteriores a la última punta son cortes fijos cuando son propios. En un mismo bloque a, cada corte móvil está j unidades antes de uno de estos extremos. Al pasar de $j=0$ a uno lo atestigua ese extremo. Después lo atestigua su posición previa, una unidad mayor. Como $d_j$ no decrece, ningún corte borrado reaparece dentro de un bloque. El corte extra del piso 2 es $q-2$, presente en el piso 1 si $q\ge3$. Al pasar de $j=q-1$ al siguiente cero sólo se piden extremos que ya eran propios. Los rectángulos quedan anidados, de modo que forman un ideal puro de grado $W-3$.

En el primer piso cada corte es un $L_i$ o $L_i-1$. Esto da la inclusión en B de la cara $z=0$. En el piso $s=aq+j$ el siguiente corte de B, incluyendo s si ya es corte, es $(a+1)q-1$. El exceso es $q-1-j$, a lo sumo cada una de las partes extremas del piso. Por eso las dos caras laterales caben en B. Esta cuenta incluye $q=2$, donde el exceso nunca pasa de uno.

## 6. Balance

En Q quedan $b-3t+3$ rectas de tamaño $q+1$ que evitan el triángulo, $3(t-2)$ de tamaño q que tocan un vértice y tres lados de tamaño $q-1$ si éste es al menos dos. La [fórmula C de RY](../../avances-2026-11-29/rayos/RESULTADO.md) pide para cada tamaño $\mu\ge2$ tantas partes como rectas de Q tienen más de $\mu$ puntos, descontando $[q+1>\mu]$ por la masa final. Esto da
$$
\begin{array}{c|c}
2\le\mu\le q-2& b-1\\
\mu=q-1\ge2& b-4\\
\mu=q& b-3t+2\\
\mu>q&0.
\end{array}
$$

Antes de los ajustes, para $q\ge3$ y $2\le\mu\le q-1$, los pares interiores contribuyen $2D$ veces cada tamaño, contando las dos entradas. La entrada j contribuye $t-1-[\mu\ge q-2]$ veces y las dos puntas juntas $2(t-1)-2[\mu=q-1]$ veces. En efecto, hay $t-2$ bloques con todos los residuos positivos y un bloque final con residuos $0,\ldots,q-3$. Los pisos con residuo cero tienen índices de bloque $1,\ldots,t-2$. El excedente es exactamente
$$A-[\mu=q-2].$$
La división del piso 2 quita una parte de tamaño 2 y las fusiones quitan las otras por (3).

Para tamaño q, sólo cuentan inicialmente los pisos de residuo cero. Dan $\binom{t-2}2$ partes, también cuando $q=2$ ya que sólo falta el bloque con $m=0$. Faltan
$$b-3t+2-\binom{t-2}2=\frac{(q-1)A}{2}-1$$
partes. Es exactamente el número de fusiones. No hay partes mayores. Queda probado que la pila realiza $H_Q$.

Por último, sustituimos cada celda de G, de las paredes y de los intervalos por un bloque de lado w en las coordenadas correspondientes. Se conservan los extremos y todas las inclusiones. Las series son las de la expansión uniforme por la [identidad de dilatación](ASINTOTICO.md). El pegado da la conclusión para cualquier peso de los tres vértices. $\square$

La [revisión por otro autor](CONTROL_TRI.md) incluye otra regla de fusiones y una verificación por generadores de los ideales completos. Las cuentas de parámetros se refieren a diseños hipotéticos o existentes con esos parámetros. La prueba funciona en todo diseño que exista.
