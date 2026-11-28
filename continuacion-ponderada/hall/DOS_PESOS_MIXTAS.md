# Dos pesos y rectas mixtas de hasta tres puntos

Sea $N$ una matroide sin lazos de rango tres.
La simplificación tiene $h$ puntos de peso $A$ y $l$ puntos de peso $b$.
Supongamos $A\ge b\ge1$ y $h,l\ge1$.
Llamaremos pesados a los primeros y livianos a los segundos.
Cada recta que contenga ambos tipos tendrá a lo sumo tres puntos distintos.
Las rectas de un solo tipo admiten cualquier longitud.

**Teorema.** Entonces el vector $h$ del dual de $N$ es una O-sucesión pura.
En particular, cualquier ponderación con dos pesos sirve si todas las rectas tienen hasta tres puntos.

## Cuenta de las rectas mixtas

Sean $T_1,T_2$ los números de triples con uno y dos pesados, respectivamente.
Se cumplen
$$
 T_1\le h\lfloor l/2\rfloor,\qquad
 T_2\le l\lfloor h/2\rfloor,\qquad
 T_1+T_2\le\lfloor hl/2\rfloor.                 \tag{1}
$$
En un pesado, las parejas livianas de los triples incidentes son disjuntas.
Sumar sobre los pesados prueba la primera desigualdad.
La segunda resulta intercambiando los papeles.
Cada triple mixto usa dos de los $hl$ pares de distinto tipo.
Esto prueba la tercera.

Ordenemos los puntos primero pesados, luego livianos.
Numeremos desde cero y llamemos $w_s$ al peso del punto de índice $s$.
Sea $n=hA+lb$ y $P_i=w_0+\cdots+w_i$.
Los ápices del uniforme ponderado se indexan por $0\le i<j\le h+l-2$.
Sus tres exponentes son $P_i-1,\ P_j-P_i-1,\ n-P_j-1$.

Las celdas internas pesadas son las de $j<h-1$.
Las internas livianas son las de $i\ge h$.
En cada región interna conservemos un certificado de la restricción correspondiente.
Si la restricción tiene rango a lo sumo dos, borremos todos sus ápices internos.
La existencia de la elección se explica en DOS_PESOS.md.
En efecto, se dilata un certificado del dual simple en tres ejes.
La uniformidad del peso dentro de cada bloque convierte sus maximales en ápices uniformes.
Las celdas mixtas restantes tienen $i<h$ y $h-1\le j\le h+l-2$, siempre con $i<j$.

## Qué aporta una pareja de filas

Retengamos cualquier conjunto $K$ de ápices.
Por la fórmula de PRIVADAS.md, borrar $(i,j)$ contribuye la pérdida inversa
$$
 [w_i]_t [H_{ij}]_t [w_{j+1}]_t,qquad
 H_{ij}=P_j-P_i-\max\bigl(\{P_d-P_c:(c,d)\in K,\ i\le c<d\le j\}\cup\{0\}\bigr).
$$
Aquí $[s]_t=1+\cdots+t^{s-1}$.
En una celda mixta, los factores exteriores son siempre $[A]_t$ y $[b]_t$.
Llamemos de tipo uno a una pérdida de altura $b$, y dos a una de altura $A$.

Emparejemos las filas pesadas como $(0,1),(2,3),\ldots$.
Consideremos una pareja $(i,i+1)$ y fijemos $1\le d\le l$.
Borremos en su primera fila el prefijo de $d$ columnas,
$$j=h-1,\ldots,h+d-2.$$
Retengamos esas mismas posiciones en la segunda fila, cuando existan.

Cada celda borrada en este prefijo tiene $H_{ij}=A$.
Un intervalo retenido que empiece después de $i$ pierde por lo menos $w_{i+1}=A$.
Un intervalo retenido que todavía empiece en $i$ termina antes de $h-1$.
Por consiguiente, pierde por lo menos $w_{h-1}=A$.
El intervalo vacío tampoco mejora la pérdida, pues $P_j-P_i\ge A$.
Si $i+1<j$, el intervalo retenido $(i+1,j)$ alcanza exactamente esa pérdida.
Si $j=i+1$, el intervalo original tiene anchura $A$ y el vacío alcanza la pérdida.
Por tanto obtenemos las $d$ cajas de tipo dos.

Quedan $l-d$ columnas consecutivas con $j\ge h$.
Numerémoslas desde uno.
En la primera fila habilitemos las posiciones pares para borrados de tipo uno.
En la segunda, habilitemos las impares.
Podemos borrar cualquiera de esas celdas.
Cada una deja retenido el vecino horizontal $(i',j-1)$ de su propia fila $i'$.
Para la primera columna habilitada en la segunda fila, ese vecino pertenece al prefijo retenido.
Si $j=i'+1$ y el vecino no existe, sirve el intervalo vacío.
La pérdida por ese lado vale $w_j=b$.
Todo subintervalo propio pierde al menos $b$, pues ningún peso es menor.
Se obtienen entonces $l-d$ lugares de tipo uno.
Estas decisiones no cambian las alturas anteriores del prefijo.

Si $d=0$, habilitemos $j=h,h+2,h+4,\ldots\le h+l-2$ en ambas filas.
Cada lugar tiene un vecino horizontal retenido o un intervalo elemental de coste $b$.
Hay $2\lfloor l/2\rfloor$ lugares de tipo uno.
Una última fila pesada sin pareja admite $\lfloor l/2\rfloor$ lugares de esa misma manera.

## Distribución entre parejas

Escribamos $g=\lfloor h/2\rfloor$.
Por (1), se puede distribuir $T_2$ en $g$ enteros de cero a $l$.
Hagámoslo usando exactamente $\min(g,T_2)$ enteros positivos.
Basta asignarles primero una unidad y repartir las unidades restantes hasta llenar sus capacidades.
Si $g=0$, necesariamente $T_2=0$.

Con $l$ par, la capacidad total para $T_1$ es $\lfloor hl/2\rfloor-T_2$.
En efecto, cada pareja aporta $l-d$ lugares, incluso cuando $d=0$.
Si hay una fila final, aporta $l/2$.
La tercera desigualdad de (1) alcanza para completar $T_1$.

Con $l$ impar, la capacidad vale
$$ h\lfloor l/2\rfloor+\min(g,T_2)-T_2. $$
Cada pareja inactiva aporta $l-1$ lugares.
Cada pareja activa aporta $l-d$, uno más que $l-1-d$.
La fila final aporta $\lfloor l/2\rfloor$.
Cuando $T_2\le g$ la capacidad es $h\lfloor l/2\rfloor$.
Cuando $T_2\ge g$ coincide con $\lfloor hl/2\rfloor-T_2$.
Las respectivas cotas de (1) vuelven a alcanzar.
Borremos exactamente $T_1$ de los lugares habilitados y retengamos las otras celdas mixtas.

## Identificación del polinomio

La fórmula de pérdidas usa solamente subintervalos de cada intervalo.
Por ello las pérdidas internas se calculan exclusivamente con las decisiones del propio bloque.
Dan exactamente las correcciones de las rectas monocromáticas.
En efecto, restringir una recta mixta a cualquiera de los dos colores deja hasta dos puntos.
Si todo un bloque tiene rango dos y al menos tres clases, él mismo es una recta monocromática.
Un bloque menor carece de ápices internos y de correcciones.

Una recta triple con pesos $A,b,b$ exige la pérdida reversa $[A]_t[b]_t^2$.
Una de pesos $A,A,b$ exige $[A]_t^2[b]_t$.
En efecto, el uniforme ponderado de rango tres sobre tres clases tiene una sola caja.
La identidad de relajación suma independientemente estas contribuciones por recta.
Nuestros borrados mixtos realizan exactamente ambas cantidades.
El ideal retenido tiene, por tanto, el vector $h$ requerido.
Todos sus maximales tienen grado $n-3$ porque proceden de los ápices uniformes.
La matroide tiene rango tres y garantiza que el ideal no sea vacío. $\square$

## Control

dos_pesos_mixtos.py reconstruye todos los ápices retenidos y cada altura de pérdida.
Cuenta después los monomios del ideal y compara los grados con el numerador matroidal.
Incluye configuraciones con ambos tipos de triples mixtos y distintos pesos enteros.
Revisa también las 35 elecciones de tres clases especiales en Fano.
