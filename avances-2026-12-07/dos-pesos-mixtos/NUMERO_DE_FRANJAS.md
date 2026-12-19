# Un umbral que depende solo del número de franjas de centros

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Se usan la geometría y la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md), §2. El matroide es simple de rango tres, con pesos enteros positivos y partición en base $Q$ y centros $T$, ambos no vacíos. Ninguna recta contiene tres centros. Cada centro agrupa los puntos de $Q$ según las rectas que forman con él, incluidas las sueltas. Sea $K$ la masa máxima de grupo en todas esas listas. Se ordenan los centros por peso no decreciente salvo el último, de peso libre. La entrada pide una proyección sobre la lista de grupos del primero con extremo reservado para el segundo, si corresponde. Es automática si $Q$ es uniforme y cada grupo inicial tiene a lo sumo dos puntos.

**Teorema.** Para cada entero $s\ge1$ existen constantes explícitas $F_s$ y $\eta_s>0$ con la propiedad siguiente. Supongamos que los pesos de los centros salvo el último pertenecen a la unión de a lo sumo $s$ intervalos de la forma
$$
 [A_i,(1+\eta_s)A_i],\qquad A_i\ge F_s K .
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

**En particular**, para a lo sumo $s$ pesos distintos entre esos centros basta que el menor sea al menos $F_s K$. No se pide relación alguna entre dichos pesos. Los tamaños de las clases son arbitrarios y se permiten todos los pesos en la base con la entrada indicada. La versión de intervalos permite que todos los pesos sean distintos. El ancho relativo es uniforme para cada $s$, aunque las constantes de esta prueba son grandes.

Las dos herramientas son [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md), en adelante MA, con su [revisión](REVISION_MULTIPLOS_APROXIMADOS.md), y el enlace de [Franjas sucesivas](FRANJAS_SUCESIVAS.md). A diferencia de un paso por franja, la elección de los pasos se hará después de conocer dónde están los intervalos.

## 2. Longitudes con denominador común

En MA se puede usar la siguiente regla. Si los pesos salvo el último pertenecen a intervalos $[cU,cU+E]$ con $c$ entero entre $a$ y $b$, $1\le a\le b$, basta
$$
 U\ge100(b/a)(4E+12K).                                          \tag{1}
$$
En efecto, usemos como longitudes auxiliares $c/a$ y en lugar de $L$ usemos $L'=aU/K$. El máximo de las longitudes es ahora a lo sumo $M=b/a$ y el mínimo al menos uno. Normalizamos como en MA y empleamos la cota lineal de la tercera ronda de revisión, con $R=30Md$.

Las comparaciones con $C_m$, la media, las masas centradas, la ordenación por signos y los dos sectores solo usan $1\le c/a\le M$ y la monotonía. En particular siguen valiendo $H\le C_m/2$ en el enlace y $k\le C_{m-1}$ para el inicio de todo bloque de la longitud que se incorpora. Para esta última afirmación hace falta que las zonas de longitudes menores sean vacías. Lo son porque la diferencia de pesos entre longitudes distintas es al menos $U/K-E/K>1$ en la escala de la prueba. En la comparación de (4) y (5) de MA los índices distintos están ahora separados al menos por $1/a$. El margen entre el inicio y un corte de índice superior es al menos
$$
 x_{m-1}/a-2R\ge L'/a-2R\ge100Md-60Md>1 .
$$
Las cotas de los sectores iniciales que usan $L'$ directamente son más holgadas, ya que $a\ge1$. Así se prueba (1).

## 3. Intervalos a distancia relativa acotada

Fijamos $s$. Para $H\ge1$ entero definimos
$$
 P(H)=10^5(H+1)^2,\qquad
 F(H)=10^4(H+1)P(H)^{s-1},\qquad
 \eta(H)=\frac{1}{H P(H)^s}.
$$
Si las referencias $A_i$ de los intervalos están todas en $[B,HB]$, donde $B$ es su mínimo, bastan $B\ge F(H)K$ y ancho relativo a lo sumo $\eta(H)$.

Para probarlo, escribimos $P=P(H)$. Hay enteros $q,p_i$ tales que
$$
 1\le q\le P^{s-1},\qquad |qA_i/B-p_i|\le 1/P .
$$
En efecto los vectores de partes fraccionarias de $jA_i/B$ con $0\le j\le P^{s-1}$, omitiendo una coordenada de referencia $B$, caen en a lo sumo $P^{s-1}$ cajas de lado $1/P$. Restamos dos de una misma caja. Para la referencia omitida ponemos $p_i=q$. Incluye el caso de una única referencia. Como $H$ es entero resulta $q\le p_i\le Hq$.

Sea $V=B/q$ y elijamos
$$
 U=V\left(1-\frac{1}{qP}\right),\qquad E=V\frac{H+2}{P}.
$$
Para un peso $w$ del intervalo $i$,
$$
 \frac{w-p_iU}{V}
 =\frac{w-A_i}{V}+\left(qA_i/B-p_i\right)+\frac{p_i}{qP}.
$$
El primer sumando está en $[0,1/P]$ porque $qH\eta(H)\le1/P$. El segundo tiene valor absoluto a lo sumo $1/P$ y el tercero está entre $1/P$ y $H/P$. Se obtiene $0\le w-p_iU\le E$.

Aplicamos (1) con $a=q$, $b=Hq$. En efecto $V\ge10^4(H+1)K$ y
$$
 100H(4E+12K)/V\le
 \frac{400H(H+2)}{P}+\frac{1200H}{10^4(H+1)}
 <\tfrac12\le U/V .
$$
Esto prueba el paso con referencias en $[B,HB]$.

## 4. División de las referencias y enlace

Definimos enteros por
$$
 H_1=1,\qquad H_{j+1}=3F(H_j)H_j,\qquad
 F_s=F(H_s),\qquad \eta_s=\eta(H_s).
$$
Asignamos cada peso al mayor $A_i$ que no lo supera, tras descartar referencias repetidas. Esto mantiene la pertenencia al intervalo porque crece también el extremo superior. Descartamos los intervalos vacíos. Los puntos de cada referencia quedan consecutivos. Si solo existe el centro libre, basta la entrada.

Agrupamos referencias **de mayor a menor**. Comenzamos con la mayor pendiente. Si ya hay $j$ referencias en el grupo actual, de menor referencia $B$, la mayor está a lo sumo en $H_j B$. Sea $A$ la siguiente hacia abajo. Si
$$
 B\ge3 F(H_j) A,
$$
cerramos el grupo y comenzamos otro con $A$. De lo contrario incorporamos $A$, pues $H_j B\le H_{j+1} A$. Cuando se agotan las referencias cerramos el último grupo.

Construimos ahora en sentido creciente. Para cada grupo de $j$ referencias se toma como base $Q'$ el conjunto $Q$ con los centros de los grupos inferiores ya incorporados. Se aplica §3 a los centros de este grupo con un último libre adicional, el primer centro del grupo siguiente, o el último libre original al terminar. Nunca hay tres centros colineales. Si el grupo es el más bajo se tiene $B\ge F_sK\ge F(H_j)K$. En cualquier otro grupo, con $A$ la mayor referencia inferior, la masa de cada grupo de base en esta aplicación es a lo sumo
$$
 K+(1+\eta_s)A\le 3A.
$$
En efecto cada recta por un centro de la aplicación tiene a lo sumo un centro de grupos inferiores. Se verifica por tanto el umbral de §3 por la regla de cierre. El ancho relativo permitido también alcanza porque $\eta_s\le\eta(H_j)$.

Al enlazar dos aplicaciones se conserva el ideal anterior a la inserción del último libre y la palabra de esa inserción como entrada siguiente. La recta por ese libre y el centro que lo sigue en el nuevo paso solo puede tener puntos adicionales de $Q$, por la condición sobre tres centros. Su grupo, si existe, es un bloque ordinario de la palabra de enlace. Puede ponerse en un extremo declarándolo reserva de la última fila de MA. En todas las estimaciones de MA se usa únicamente su carácter ordinario, su masa a lo sumo uno en la escala local y que sea distinto del bloque de la letra recién llegada. Así vale el argumento de Franjas sucesivas, §§2–3, sin requerir una salida de tipo centro. La entrada de la primera aplicación es la supuesta. La serie y la pureza resultan de las aplicaciones sucesivas, insertando cada punto una vez. $\square$

[Revisión independiente](REVISION_NUMERO_DE_FRANJAS.md).
