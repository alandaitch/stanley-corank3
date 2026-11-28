# Dos pesos y cuádruples mixtos de ambas orientaciones

Las rectas monocromáticas de la simplificación tienen hasta cuatro puntos.
Las únicas rectas mixtas no ordinarias tienen tres puntos de un color y uno del otro.
Los $h$ puntos del primer color pesan $A$; los $l$ del segundo pesan $b$.
Los dos pesos son enteros positivos libres.

**Teorema.** El dual ponderado satisface la conjetura de Stanley, sin condiciones adicionales de tamaño.

Usamos las franjas, los indicadores $X,Y$ y las notaciones de CUADRUPLES_EN_TIRAS.md.
$X$ cuenta las rectas con tres puntos del primer color, e $Y$ las opuestas.
Si falta alguna orientación, la respectiva cota de franjas ya demuestra el resultado.
Supongamos $X,Y>0$. Escribimos $h=3u+r$, $l=3v+s$, con $0\le r,s\le2$.

## Corrección en la última fila

En la primera orientación de franjas, las $X$ rectas verticales ocupan sus prefijos usuales.
La capacidad horizontal restante es

$$C=hv-3\left\lceil (X-su)^+/3\right\rceil.$$

Supongamos que faltan $d=Y-C>0$ rectas horizontales. Entonces $X>su$ por $Y\le hv$.
Como $3(X+Y)\le hl$, tenemos $d\le 2+\lfloor rs/3\rfloor\le3$.
A su vez, $d\ge1$ implica $X+Y\ge3uv+rv+su-1$.
Por tanto $hl-3(X+Y)\le rs+3\le7$.

Usamos las $C$ plazas horizontales disponibles, llenando hasta la última fila cada banda positiva.
Una banda positiva tiene al menos una fila libre para un cuádruple horizontal.
Sus índices forman un sufijo de bandas consecutivas.
En su fila inferior, una banda positiva presenta las tres alturas $0,b,2b$.
La primera posición era la guardia izquierda.

Necesitamos $2d$ bandas positivas con comienzo de columna $c>0$.
Tomamos las últimas $2d$ y cambiamos sus guardias, alternadamente, a pérdidas $b$ y $2b$.
Así añadimos $d$ pares de alturas $b,2b$.
Una guardia modificada a $2b$ tiene inmediatamente a su izquierda una celda de altura $2b$.
En efecto, la banda activa precedente termina allí y ambas bandas son contiguas.
Una guardia modificada a $b$ puede corresponder a un intervalo elemental de anchura $b$.

Prescribimos exactamente la cara del núcleo del segundo color, normal a la primera coordenada.
Sus huecos son los vecinos en dicho núcleo de cada posición inferior que cuesta $2b$.
Hay un hueco por banda positiva, más uno por cada segunda guardia modificada.
Su número $f$ no supera $Y=C+d$. Denotemos el conjunto de huecos por $F$.
Conservamos todos los monomios superiores en la primera capa paralela a esta cara.
Entonces cada hueco de $F$ pierde altura exactamente $b$ en su intervalo interno.
Su vecino hacia la capa paralela está presente, o su intervalo es elemental.
Todas las demás posiciones de cara tienen altura cero.

Desde la fila mixta inferior, el paso vertical cuesta $b$ más la pérdida correspondiente de cara.
Por eso realiza exactamente todas las alturas $b,2b$ indicadas.
Para las alturas $2b$, el paso horizontal tampoco mejora el coste.
Esto vale tanto al final de una banda como en sus nuevas guardias profundas.
En las filas superiores permanecen las antiguas guardias y las mismas alturas.
Los dos tipos de altura aumentados sólo afectan la última fila.
La recurrencia de intervalos demuestra que las demás celdas mantienen sus valores.
Por consiguiente, el parche realiza todas las pérdidas de ambas orientaciones.

## Construcción de la cara exacta

Reetiquetamos las coordenadas del núcleo monocromático para que la cara prescrita sea $z=0$.
Pongamos $m=l$, $D=m-3$ y $B=\lfloor\binom m2/3\rfloor$.
Sean $t,q_0$ las cantidades de triples y cuádruples en la restricción a ese color.
Se cumple $t\ge Y$ y $t+2q_0\le B$.
Por incidencia en los puntos,

$$q_0\le q_{\max}=\min\left(\lfloor(B-Y)/2\rfloor,\left\lfloor m\lfloor(m-1)/3\rfloor/4\right\rfloor\right).$$

Si el núcleo tiene rango inferior a tres, sus ápices internos se borran enteros.
En la aplicación del borde, el núcleo corregido tiene necesariamente rango tres.
En efecto, hay al menos $2d$ bandas positivas modificables.
La condición $Y=C+d$ implica $Y\ge3$. Sus triples corresponden a tantas rectas monocromáticas distintas.

Escogemos $q_0$ centros en grado $D-1$, con $z$ par al menos dos y $x$ par.
Borramos esos centros y sus tres sucesores disjuntos.
Borramos además $F$. Completamos con $t-f$ bajas superiores de $z$ par al menos dos.
Los dos grupos de candidatos tienen capacidades

$$P_1=\sum_{2\le z\le D-1,\ z\;\mathrm{par}}\left(1+\left\lfloor\frac{D-1-z}{2}\right\rfloor\right),\qquad P_0=\sum_{2\le z\le D,\ z\;\mathrm{par}}(D-z+1).$$

Basta $P_1\ge q_{\max}$ y $P_0\ge B-f$.
En efecto, dos sucesores por centro se descontaron entre los $P_0$ candidatos.
Ninguna baja adicional toca $z=0$ ni $z=1$.
En grado $D-1$ con $z=0$, el sucesor vertical permanece en $z=1$.
Fuera de esa cara, la prueba de pureza por paridad es la de IMPARES_22.md.
Así obtenemos una cara exacta incluso cuando sus huecos son consecutivos.

Cuando $m\ge21$ las capacidades alcanzan incluso antes de descontar $Y,f$.
Para $m=2k$ o $2k+1$, se tiene $P_1=\binom{k-1}{2}$.
Igualmente, $P_0=(k-1)(k-2)$ en el caso par y $P_0=(k-1)^2$ en el impar.
Por sustitución con $k\ge10$, $P_1\ge\binom m2/6$ y $P_0\ge\binom m2/3$.

## Al menos un color con 37 clases

Si $Y\ge6h+4$, se usaron $C=Y-d\ge6h+1$ plazas.
Cada banda admite hasta $h$ plazas. En consecuencia, hay al menos siete bandas positivas.
Aun descartando la primera columna nula cuando corresponda, hay $2d$ guardias modificables.
Aplicamos entonces la corrección horizontal si $l\ge21$.
La construcción permite la condición simétrica para la otra orientación.

Si ambos tamaños son al menos 37, supongamos que ninguna condición numérica se satisface.
Entonces $X\le6l+3$ e $Y\le6h+3$.
El fallo de las franjas obligaría $hl\le18(h+l)+25$, imposible desde $h=l=37$.
En efecto, $(h-18)(l-18)\ge19^2>349$.

Por simetría sólo falta $1\le h\le36$ y $l\ge37$.
Si $Y\le6h+3$, el límite $3X\le\binom h2$ da

$$hl\le3(X+Y)+7\le h(h-1)/2+18h+16.$$

Con $l\ge37$ esto contradice $h^2-39h+32<0$ para $1\le h\le36$.
Así $Y\ge6h+4$, y el núcleo corregido tiene al menos 37 clases.

## Hasta 36 clases por color

La última comprobación es una enumeración de enteros acotados.
En el primer color, los triples provenientes de las $X$ rectas no repiten pares.
Por incidencia, $X\le\lfloor h\lfloor(h-1)/2\rfloor/3\rfloor$.
Si $h\equiv5\pmod6$, restamos uno a esa cota.
Al alcanzarla quedaría exactamente un par sin cubrir por esos triples.
En cada vértice, el número de pares restantes sería par, contradicción.
Las mismas cotas valen para $Y$ en el segundo color.

Sea $d_i$ el número de esas rectas incidentes en el pesado $i$.
Entonces $0\le d_i\le\min(l,\lfloor(h-1)/2\rfloor)$ y $\sum_i d_i=3X$.
Las rectas de tipo opuesto centradas en $i$ usan triples disjuntos de sus otros $l-d_i$ vecinos.
En consecuencia $Y\le\max\sum_i\lfloor(l-d_i)/3\rfloor$, bajo estas condiciones.
Estimamos también $X$ intercambiando los colores.
El máximo se calcula agregando un punto cada vez y guardando cada suma parcial posible.

`cupo_todas_opuestas.py` recorre todos los enteros $1\le h,l\le36$ y todos los conteos permitidos.
Primero prueba ambas desigualdades de franjas.
Si ambas fallan, descarta sólo los perfiles que contradicen las cotas de grado anteriores.
Calcula luego las capacidades efectivas de cada banda, $f,P_1,P_0$ y $q_{\max}$.
Para cada perfil restante funciona el borde en al menos una de las dos orientaciones.
El programa usa exclusivamente aritmética entera de la biblioteca estándar.
`../geometry/rev_tiras_pequenas.py` hace una segunda enumeración independiente.
El lema previo de paredes simples incluye sus propios certificados finitos auditados.

Los controles `tiras_con_borde.py` y `../geometry/rev_borde_tiras.py` verifican además los intervalos retenidos.
El primero incluye planos con 39 y 45 clases livianas, saturando todos los pares mixtos.
La relajación por rectas de CUADRUPLES_EN_TIRAS.md concluye la demostración. ∎
