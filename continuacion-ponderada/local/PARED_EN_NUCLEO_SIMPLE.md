# Dos construcciones de pared para un núcleo simple arbitrario

Sea $N$ de rango tres, sin lazos, y $p$ una clase de peso $a\ge1$.
Su eliminación $Q=N-p$ es simple de rango tres, con $W$ puntos.
Las rectas por $p$ agrupan esos puntos. Denotemos la partición por $G$.
Todo grupo de al menos dos puntos es una recta completa de $Q$.
Pongamos $g_*=\max_{G_i\in G}|G_i|$.

**Teorema.** Si $g_*\le3$, cualquier peso $a$ admite certificado puro.
Las demás rectas pueden tener cualquier longitud.
Se admiten arbitrariamente muchas rectas de cuatro puntos por el centro excepcional.
Más generalmente, cada criterio siguiente permite cualquier $a$ y tamaños mayores en $G$.

Usamos $E$ para la escalera de la contracción, con los tamaños de $G$.
Un certificado de $Q$ cuya pared cabe en $E$ admite el pegado habitual.
Su justificación mediante generadores está en la sección 6.2 del informe inicial.
Los argumentos también permiten dilatar uniformemente todos los pesos de $Q$.
Se dilatan conjuntamente la pared y la escalera, sin restringir $a$.

## El primer ladrillo de la pila

Elegimos una recta máxima de $Q$, de longitud $K$. Escribimos $k=W-K$.
Definimos $R_j=\sum_{L\ne L_0}(|L|-j-1)^+$.
Las filas del certificado simple tienen totales $W-s$ en altura $s-1$, con $1\le s\le k$.
D asigna una cadena completa en su primera ronda.
Fijamos esa cadena al principio y conservamos el orden entre pisos.
Las unidades desprendidas se colocan después.

Sea $b(s)$ su tamaño. Es el tamaño máximo del piso.
Cuando sólo quedan unidades, escribimos $b(s)=1$.
Los tamaños de cadenas bajan como máximo una unidad entre pisos consecutivos.
El procedimiento de desprendimiento no inserta partes delante de la primera cadena.
Luego $b(s+1)\ge b(s)-1$ para $s<k$.

La primera ronda alcanza simultáneamente el máximo $\min(k,R_j)$ de cada nivel con $R_j>0$.
En la primera ronda de D todas las ofertas valen $k$.
Si $R_j\ge k$, todos los niveles anteriores también pueden pagar $k$.
Si $R_j<k$, el nivel sale con etiqueta $R_j$.
Ninguna etiqueta supera ese máximo por capacidad y suma.
Por tanto $b(s)\ge j+1$ si $s\le\min(k,R_j)$.

**Criterio lateral.** Ordenemos los grupos colocando uno máximo al final.
Los restantes se pueden ordenar por tamaño decreciente.
Sea $s_i=1+\sum_{h<i}|G_h|$ el comienzo del grupo $i$.
Basta verificar, para cada grupo de tamaño $g_i\ge3$ con $s_i\le k$,

$$
                    s_i\le R_{g_i-2}.
$$

El último grupo empieza después de $k$, ya que $g_*\le K$.

**Prueba.** Permutamos la pila para usar la antigua altura como segunda coordenada de pared.
En el piso $s$, la primera coordenada alcanza hasta $x=W-s-b(s)-1$.
La segunda vale $s-1$.
Para pertenecer a $E$ necesitamos un corte en $[s,W-x-1]$.
Si $s$ pertenece al grupo $i$, basta alcanzar su corte final $s_i+g_i-1$.
Ese corte es interno porque el último grupo empieza después de $k$.

En $s=s_i$ basta $b(s_i)\ge g_i-1$.
Para $g_i\le2$ esto es automático. Para $g_i\ge3$ lo da el criterio.
Después el ladrillo decrece a lo sumo una unidad por piso.
Por tanto $s+b(s)$ alcanza aquel corte durante todo el grupo. ∎

En particular, $R_1\ge k$ basta para toda partición con $g_*\le3$.
Otro caso permite tamaños arbitrarios en $G$.
Si hay al menos $k+1$ rectas máximas y $K\ge3$, entonces $R_{K-2}\ge k$.
Así se verifica el criterio para todos los grupos.
Esto incluye los diseños $2$-$(W,K,1)$ de rango tres.
Sus matrices de incidencia dan al menos $W$ rectas por el argumento de rango.
En efecto, el producto por la traspuesta es positivo definido.
Su diagonal supera a las entradas externas, todas iguales a uno.

## Conos disjuntos en dos alturas

**Criterio de conos.** Supongamos $g_*\ge3$ y

$$
 \sum_{L\text{ de }Q,\ L\notin G} (|L|-2)^+\ \le W-g_*-1 .
$$

En esta suma, $L\notin G$ significa que la recta no es uno de los grupos.
Entonces existe un certificado de $Q$ compatible con $E$.

**Prueba.** Sea $d=W-3$. Partimos de todos los monomios de grado hasta $d$.
Un cono con ancla $(x,y,z)$ elimina los múltiplos de ese monomio.
Para un grupo de tamaño $g\ge3$ con prefijo $b$, elegimos el ancla

$$
                        (W-g-b,\ b,\ 0).
$$

Es no negativa porque $b+g\le W$.
Tiene grado $W-g$. El cono termina a más tardar en altura $g-3$.
Los puntos del plano prohibidos por ese grupo son exactamente su cono horizontal.
En efecto, $[y+1,W-x-1]$ queda estrictamente entre $b$ y $b+g$
exactamente cuando $y\ge b$ y $x\ge W-g-b$.
Analizamos sólo monomios de grado hasta $d$.
Los conos de grupos distintos son disjuntos.
En la diagonal superior del plano sus intervalos son disjuntos.
Si cualquier punto perteneciera a dos conos, también habría un punto común en esa diagonal.
Bastaría bajarle la altura a cero y aumentar alguna coordenada horizontal.

Para las demás rectas de tamaño $l\ge3$, usamos altura $Z=g_*-1$.
La diagonal superior de ese piso contiene $W-g_*-1$ puntos cuando $Z\le d$.
Asignamos a cada recta un intervalo exclusivo de $l-2$ posiciones consecutivas.
Puede hacerse por la hipótesis.
Con $Z>d$ no caben intervalos positivos. La hipótesis excluye esas rectas.
Si el intervalo de la recta empieza en $b$, elegimos el ancla

$$
                         (W-l-Z-b,\ b,\ Z).
$$

Su primera coordenada es no negativa porque el intervalo cabe.
Su grado es $W-l$. El cono intersecta aquella diagonal exactamente en su intervalo.
Nuevamente, cualquier intersección entre conos alcanzaría la diagonal en altura $Z$.
Por tanto son disjuntos. Tampoco cortan los conos de grupos, que terminan en $Z-2$.

La recta de tamaño $l$ elimina, en grado $r\ge W-l$, exactamente
$\binom{r-W+l+2}{2}$ monomios.
Para $r<W-l$ no elimina ninguno.
La fórmula por rectas de $Q$ resta exactamente estos coeficientes hasta $d$.
En efecto, cada complemento no generador con tres puntos o más determina una única recta.
Así, el complemento de los conos tiene vector $h$ correcto.

Verifiquemos la pureza. Sea $u$ un monomio superviviente de grado menor que $d$.
Por debajo del piso $Z-1$, multiplicar por la tercera variable conserva la pertenencia.
Los conos superiores siguen ausentes y los inferiores dependen sólo de las coordenadas horizontales.
Desde altura $Z$ también podemos multiplicar por la tercera variable.
Los conos inferiores siguen ausentes y los superiores dependen sólo de las coordenadas horizontales.
En altura $Z-1$ faltan ambas familias de conos.
Allí podemos multiplicar por la primera variable sin cambiar altura.
Si $Z>d$, el mismo argumento sigue siendo válido en los pisos existentes.
Todo superviviente alcanza grado $d$. Su conjunto es un ideal por construcción.
La eliminación de los conos basales garantiza la inclusión de la pared en $E$. ∎

## La dicotomía para los grupos de hasta tres

Si $g_*\le2$, la escalera contiene cualquier pared de grado hasta $W-3$.
Supongamos entonces $g_*=3$.
Si $R_1\ge k$ usamos el criterio lateral.
Si $R_1<k$, usamos el criterio de conos.
En efecto, para cualquier $g_*\ge3$,

$$
\sum_{L\notin G}(|L|-2)^+
 = R_1+(K-2)-\sum_{G_i\in G}(|G_i|-2)^+
 \le (W-K-1)+(K-2)-(g_*-2)=W-g_*-1.
$$

Esto completa el teorema y explica por qué el caso ralo admite grupos arbitrarios.

Un ejemplo tiene $m\ge5$ triples disjuntos y una transversal de longitud $m$.
Las demás rectas de $Q$ son ordinarias.
Agregamos $p$ a todos los triples, sin agregarlo a la transversal.
Los grupos en $p$ son esos $m$ triples. Tenemos $W=3m$, $K=m$ y $R_1=m<2m=k$.
La construcción por conos permite cualquier peso de $p$.

## Controles

primera_cadena.py comprueba directamente las esquinas proyectadas de los pisos de D.
Incluye cinco planos afines con una clase paralela de rectas como partición exterior.
conos_exteriores.py reconstruye los conos y verifica todo el ideal en ejemplos pequeños.
Además comprueba el caso de la transversal para tres tamaños.
La revisión independiente usa rev_pegado_lineas.py.
