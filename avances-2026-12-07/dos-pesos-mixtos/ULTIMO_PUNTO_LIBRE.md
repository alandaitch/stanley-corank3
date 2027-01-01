# Último punto libre y cimas alcanzables: lemas chicos y registro de cómputo

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Corrección del 18 de diciembre de 2026.** La Conjetura Q′ del §8 es falsa con 9 puntos. El contraejemplo ya estaba en el repositorio desde el 29 de noviembre, en otro lenguaje. El §8 lo explica. Los demás enunciados no cambian.

## 1. Resumen

Seguimos el caso modelo: rango tres, rectas de hasta tres puntos y pesos arbitrarios. El marco es la pila real anidada de [RESULTADO](../../RESULTADO.md). Esta nota continúa a [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md).

No hay teorema nuevo sobre Stanley. No hay prueba general. La nota tiene tres partes.

**Probado a mano (§3).**

- Lema A. Un prefijo sin pila obliga a elegir el último punto dentro del prefijo.
- Lema B. Un ciclo alternado entre dos palabras seguidas se resuelve con una rotación. La rotación empieza en una letra extrema.
- Lema C. Con inserción en cualquier orden, conservar el orden de las letras alcanza bajo una condición de pesos.
- Lema Z y Lema S. La compatibilidad equivale a que ningún corte viejo caiga en una zona. El Lema S da rangos de corrimiento. Dentro de ellos, el bloque viejo de una letra es anfitrión de la zona de su bloque nuevo.
- Corolario. Con inserción por peso, toda transición aislada es factible. La dificultad está solo en encadenar transiciones.
- Lema F. Si la palabra de la cima tiene a lo sumo una pareja, toda disposición de la palabra anterior tiene continuación.
- Lema D. Sea un espacio formado por dos rectas de cinco puntos o más por el punto más pesado. Supongamos que la suma de dos pesos supera a todo peso. Entonces la inserción por peso falla con todo último punto.
- Observación E. El plano de Fano no admite un orden único de letras para todas sus palabras.

**Comprobado en ejemplos (§4 a §6).** El [programa de control](control_ultimo_punto_libre.py) reproduce cada dato. Sus registros son el de [escala 1](control_ultimo_punto_libre.log) y el de [escala 30](control_ultimo_punto_libre_escala30.log). El [control de la cima](control_cima_llena.py) reproduce los datos sobre la forma del primer prefijo malo, la propiedad local y los testigos de 9 puntos. Su registro es [este](control_cima_llena.log).

- Inserción por peso con último punto libre, rectas de tres puntos: ningún caso quedó sin último punto válido.
- Ninguna de las tres reglas fijas probadas para el último punto sirvió siempre.
- La *regla estrella* elige el último punto dentro del primer prefijo malo. No falló en ningún caso probado.
- Dos planos de Fano con una recta común tampoco dieron un caso sin último punto válido.
- Con rectas largas la inserción por peso puede fallar (Lema D). Otro orden de inserción sirvió en todos los casos probados.
- Con orden libre y rectas de tres puntos, todo punto pudo ser el último. Con $m\le 8$, varias disposiciones canónicas de su palabra fueron siempre alcanzables. Con $m=9$ hay testigos contra la disposición decreciente y contra el valle. Corrección del 18 de diciembre: eso vale en las muestras, no siempre. Con 9 puntos hay un contraejemplo (§8).
- En los primeros prefijos malos hallados por sorteo, el punto más pesado es colineal con todos los demás puntos del prefijo. Una búsqueda local halló una excepción de 10 puntos.

**Intentos fallidos (§7).** Registramos ocho intentos y su obstrucción exacta.

**Corrección posterior.** Las conjeturas P y P\* del §8 son falsas con 14 puntos. La prueba está en [DOS_NUCLEOS](DOS_NUCLEOS.md). Es a mano, más un cómputo de 7 puntos. El cómputo de esta nota usa a lo sumo 12 puntos. Sus datos siguen en pie.

La conjetura de trabajo L′ del §8 sigue abierta. Las conjeturas P, P\*, Q y L del §8 quedaron refutadas. Corrección del 18 de diciembre: la Conjetura Q′ también es falsa (§8). Era más fuerte que la hipótesis FC de la nota de T3, refutada el 29 de noviembre.

## 2. Marco

Un espacio tiene puntos $0,\dots,m-1$ con pesos enteros positivos $a_x$. Sus rectas tienen tres puntos o más. Dos rectas comparten a lo sumo un punto. Dos puntos son *colineales* si alguna recta contiene a los dos. Sea $N$ la matroide de rango tres con una clase paralela de tamaño $a_x$ por cada punto $x$. Sea $M=N^*$.

Una pila fija un orden de inserción de los puntos. Cada punto $c$ es *centro* una vez. Su *palabra* $W_c$ tiene como letras los puntos insertados antes que $c$. Cada recta por $c$ aporta un *bloque*: sus puntos anteriores a $c$. Las letras restantes son bloques sueltos. Una *disposición* de $W_c$ es un orden de sus bloques. Los *cortes* son las sumas parciales de las masas de los bloques. Incluyen el $0$ y el total.

Sean $g$ y $f$ centros seguidos, con $g$ insertado antes. Sean $B$ y $A$ disposiciones de $W_g$ y $W_f$. La transición es *compatible* si cada corte $c$ de $B$ tiene un corte de $A$ en la *ventana* $[c,\,c+a_g]$. Es el Lema 4 de RESULTADO. Equivale al criterio de zonas, Lema 1 de [PARES_SATURADOS_POR_DOBLES](PARES_SATURADOS_POR_DOBLES.md). La pila es *anidada* si todas sus transiciones son compatibles. Por el Teorema 1 de RESULTADO, el multicomplejo de una pila anidada es puro y tiene el h-vector de $M$.

La pila de RESULTADO borra puntos y termina cuando el resto es colineal. Aquí insertamos todos los puntos. La diferencia no cambia nada. Una palabra con letras colineales con su centro tiene un solo bloque. Sus cortes son $0$ y el total. El corte $0$ siempre tiene al $0$ en su ventana. El total de $B$ más $a_g$ es el total de $A$. El Lema 4 usa solo los cortes interiores.

**Lema Z (zonas).** Es el Lema 1 de PARES_SATURADOS_POR_DOBLES. Lo repetimos con su prueba porque el Lema S lo usa. Los intervalos son reales. Sean $B$ y $A$ disposiciones de $W_g$ y $W_f$. La *zona* de un bloque de $A$ que ocupa $[u,v)$ es el intervalo abierto $(u,\,v-a_g)$. Es vacía si la masa del bloque es a lo sumo $a_g$. La transición es compatible si y solo si ningún corte de $B$ cae en una zona.

*Prueba.* Sea $c$ un corte de $B$. Sea $c'$ el menor corte de $A$ con $c'\ge c$. Existe porque el total de $A$ supera a $c$. La ventana de $c$ contiene un corte de $A$ si y solo si $c'\le c+a_g$. Si $c$ es corte de $A$, resulta $c'=c$. Si no, $c$ está en el interior de un bloque $[u,v)$ de $A$ y $c'=v$. La condición falla exactamente cuando $u<c<v-a_g$. $\square$

Un bloque de $B$ que ocupa $[p,q)$ es *anfitrión* de la zona $(u,\,v-a_g)$ si $p\le u$ y $v-a_g\le q$. Una zona está dentro de $(0,T)$, con $T$ el total de $B$. Por eso una zona sin cortes de $B$ tiene anfitrión. La transición es compatible si y solo si cada zona no vacía tiene anfitrión.

La *cima* de una pila es su último centro $f$ con la disposición de $W_f$. La letra $f$ no aparece en ninguna palabra. Una cima es *alcanzable* si alguna pila anidada termina en ella.

Usamos dos familias de órdenes.

- *Orden por peso con último punto $f$.* Los pesos cumplen $a_0\le\dots\le a_{m-1}$. Se insertan los puntos distintos de $f$ en orden creciente de índice. Después se inserta $f$. Es el marco de CRITERIO_SIN_PESOS.
- *Orden libre.* Cualquier orden de inserción.

En el orden por peso la ventana $a_g$ es el peso máximo entre las letras de $A$.

## 3. Lemas

**Lema A (prefijo).** Sea $p_1,\dots,p_m$ un orden de inserción y sea $k<m$. Las palabras de $p_2,\dots,p_k$ y sus transiciones solo dependen de $p_1,\dots,p_k$, de sus pesos y de las rectas entre ellos.

*Prueba.* La palabra de $p_i$ usa las letras $p_1,\dots,p_{i-1}$ y las rectas por $p_i$ cortadas con esas letras. La ventana de la transición de $p_{i-1}$ a $p_i$ es $a_{p_{i-1}}$. $\square$

**Consecuencia.** Fijemos el orden por peso. Supongamos que los $k$ puntos más livianos, insertados en ese orden, no admiten pila anidada. Entonces todo último punto válido $f$ cumple $f<k$. En efecto, si $f\ge k$ el orden empieza con esos $k$ puntos. Llamamos *prefijo malo* a ese conjunto de $k$ puntos.

**Lema B (rotación de ciclos).** Sean $v_1,\dots,v_{2r}$ letras de $B$, distintas entre sí, con $r\ge2$. Supongamos que $B$ contiene, seguidos y en este orden, los bloques
$$\{v_1,v_2\},\ \{v_3,v_4\},\ \dots,\ \{v_{2r-1},v_{2r}\}.$$
Supongamos que $A$ contiene, seguidos y en este orden, los bloques
$$\{v_2,v_3\},\ \{v_4,v_5\},\ \dots,\ \{v_{2r-2},v_{2r-1}\},\ \{v_{2r},v_1\}.$$
Sean $s$ y $s'$ los comienzos de los dos tramos y $M_0$ su masa común. Supongamos una de estas condiciones.

1. $s'=s$ y $a_{v_1}\le a_{v_{2i+1}}\le a_{v_1}+a_g$ para $1\le i<r$.
2. $s'=s+a_g$ y $a_{v_1}-a_g\le a_{v_{2i+1}}\le a_{v_1}$ para $1\le i<r$.

Entonces cada corte de $B$ en $[s,\,s+M_0]$ tiene un corte de $A$ en su ventana.

*Prueba.* Los cortes de $B$ en el tramo son $c_i=s+a_{v_1}+\dots+a_{v_{2i}}$, con $0\le i\le r$. Los cortes de $A$ en su tramo son $t_0=s'$, después $t_i=s'+a_{v_2}+\dots+a_{v_{2i+1}}$ con $1\le i<r$, y $t_r=s'+M_0$. Resulta $t_0-c_0=t_r-c_r=s'-s$. Para $1\le i<r$ resulta $t_i-c_i=(s'-s)+a_{v_{2i+1}}-a_{v_1}$. Las dos condiciones dan $0\le t_i-c_i\le a_g$. $\square$

Con inserción por peso, las cotas con $a_g$ valen solas. La condición 1 pide que $v_1$ sea la más liviana entre $v_1,v_3,\dots,v_{2r-1}$. La condición 2 pide que sea la más pesada. La condición de ventana es simétrica. Por eso el lema vale también invirtiendo a la vez el orden de $B$ y el de $A$.

**Lema C (mismo orden de letras).** Supongamos rectas de hasta tres puntos. Sean $B=X\cdot Y$ y $A=X'\cdot Y'$, con $X$ y $X'$ de igual masa. Supongamos que $Y'$ contiene a $g$ y que $Y$ tiene las letras de $Y'$ sin $g$, en el mismo orden. Supongamos que cada pareja de $Y'$ sin $g$ cumple:

- si está antes de $g$, su segunda letra pesa a lo sumo $a_g$;
- si está después de $g$, su primera letra pesa a lo sumo $a_g$.

Entonces cada corte de $B$ mayor o igual que la masa de $X$ tiene un corte de $A$ en su ventana.

*Prueba.* Sea $\sigma$ el comienzo de $g$ en $A$. Un corte $c$ de $B$ en $Y$ es un borde entre letras seguidas de $Y$, o un extremo de $Y$.

Si $c\le\sigma$, el mismo borde está en $c$ dentro de $A$. Si es corte de $A$, sirve. Si no, parte una pareja $[u\,v]$ de $A$ con $v\ne g$, anterior a $g$. El corte siguiente de $A$ es $c+a_v\le c+a_g$. Si $c=\sigma$ y el borde precede a $g$ dentro de una pareja $[u\,g]$, el corte siguiente es $c+a_g$.

Si $c>\sigma$, el borde está en $c+a_g$ dentro de $A$. Si es corte de $A$, sirve. Si no, parte una pareja $[u\,v]$ posterior a $g$. Aquí $u\ne g$, porque el borde está después de $\sigma+a_g$. Esa pareja empieza en $c+a_g-a_u$. Ese comienzo es corte de $A$ y está en $[c,\,c+a_g]$ porque $a_u\le a_g$. $\square$

Con $X$ vacío y $g$ de peso máximo se recupera el orden maestro, Lema 2 de PARES_SATURADOS_POR_DOBLES. El Lema C permite insertar una letra que no es la más pesada.

**Lema S (corrimientos).** Fijemos un orden de las letras dentro de cada bloque de $B$ y de $A$. Para una letra $z\ne g$, sean $p_z$ y $p'_z$ sus comienzos en $B$ y en $A$. Su *corrimiento* es $s_z=p'_z-p_z$.

1. Sea $[x\,y]$ una pareja de $A$ sin $g$, con $x$ primero. Si $0\le s_x\le a_g-a_y$, el bloque de $B$ que contiene a $x$ es anfitrión de su zona.
2. En la misma pareja, si $a_x\le s_y\le a_g$, el bloque de $B$ que contiene a $y$ es anfitrión de su zona.
3. Sea $z\ne g$ un bloque suelto de $A$. Si $0\le s_z\le a_g$, el bloque de $B$ que contiene a $z$ es anfitrión de su zona.
4. Sea $[u\,g]$ una pareja de $A$. Si $s_u=0$, el bloque de $B$ que contiene a $u$ es anfitrión de su zona. Sea $[g\,v]$ una pareja de $A$. Si $s_v=a_g$, el bloque de $B$ que contiene a $v$ es anfitrión de su zona.

*Prueba.* El bloque de $B$ que contiene a una letra $z$ no tiene cortes en $(p_z,\,p_z+a_z)$. En el caso 1 la zona es $(p'_x,\,p'_x+a_x+a_y-a_g)$. Su extremo izquierdo es $p_x+s_x\ge p_x$. Su extremo derecho es $p_x+a_x+(s_x+a_y-a_g)\le p_x+a_x$. En el caso 2 la zona es $(p'_y-a_x,\,p'_y+a_y-a_g)$. Su extremo izquierdo es $p_y+(s_y-a_x)\ge p_y$. Su extremo derecho es $p_y+a_y+(s_y-a_g)\le p_y+a_y$. En el caso 3 la zona es $(p_z+s_z,\,p_z+a_z+s_z-a_g)$, contenida en $(p_z,\,p_z+a_z)$. En el caso 4 la zona de $[u\,g]$ es $(p'_u,\,p'_u+a_u)=(p_u,\,p_u+a_u)$. La zona de $[g\,v]$ es $(p'_v-a_g,\,p'_v-a_g+a_v)=(p_v,\,p_v+a_v)$. $\square$

Las condiciones son suficientes. No son necesarias: el anfitrión puede ser el mismo bloque, si tiene más letras, u otro bloque. El lema trata bloques de $A$ de una o dos letras. No restringe los bloques de $B$.

El Lema C es el caso de corrimientos $0$ y $a_g$. En el Lema B el anfitrión contiene una letra de la pareja, pero el corrimiento de esa letra puede salir del rango del Lema S. Por eso el Lema B no se deduce del Lema S.

**Corolario (transición aislada).** Supongamos rectas de hasta tres puntos y $a_g\ge a_x$ para toda letra $x$. Sean dados los bloques de $W_g$ y los de $W_f$. Entonces existen disposiciones $B$ y $A$ compatibles.

*Prueba.* Las parejas de $W_g$ y de $W_f$ forman un grafo sobre las letras. Cada letra tiene a lo sumo una pareja de cada palabra. Los componentes son ciclos alternados y caminos. No hay ciclos de dos letras: una pareja común daría una recta con $g$, $f$ y dos letras más. La letra $g$ no tiene pareja en $W_g$. Por eso $g$ está en un camino.

Escribimos primero los ciclos. En cada ciclo elegimos $v_1$ de peso mínimo en el ciclo y $v_2$ su pareja en $W_g$. Seguimos el ciclo. $B$ lleva el tramo del Lema B y $A$ lleva el tramo rotado. Los tramos de un mismo ciclo tienen igual masa. Vale la condición 1 con $s'=s$.

Después escribimos los caminos, cada uno en su orden. $A$ empieza esa parte con $g$ y sigue con el camino de $g$. $B$ lleva las mismas letras sin $g$. Las parejas de las dos palabras quedan contiguas. El Lema C cubre los cortes de esa parte. $\square$

**Lema F (cima con a lo sumo una pareja).** Supongamos rectas de tres puntos. Entonces todo bloque tiene una o dos letras. Sean $g$ y $f$ centros seguidos, con $a_g\ge a_x$ para toda letra $x$ de $W_f$. Supongamos que $W_f$ tiene a lo sumo una pareja. Entonces toda disposición $B$ de $W_g$ tiene una disposición $A$ de $W_f$ compatible.

*Prueba.* Usamos el Lema Z. Una letra suelta $x$ de $A$ no tiene zona, porque $a_x\le a_g$. Si $W_f$ no tiene parejas, ninguna disposición $A$ tiene zonas. Supongamos que $W_f$ tiene una pareja $\pi$. Sea $\zeta$ el largo de su zona. Si $\pi=\{x,y\}$ no contiene a $g$, resulta $\zeta=a_x+a_y-a_g\le\min(a_x,a_y)$. Si $\pi=\{z,g\}$, resulta $\zeta=a_z$. La letra $g$ no es letra de $B$. Sea $\beta$ el primer bloque de $B$ con una letra $x$ de $\pi$. Ocupa $[s,t)$. En los dos casos $\zeta\le a_x\le t-s$. Armamos $A$ así. Primero van, como sueltas, las letras de los bloques de $B$ anteriores a $\beta$. Ninguna es de $\pi$. Después va $\pi$. Después van las letras restantes, como sueltas. Las letras que preceden a $\pi$ en $A$ son las de los bloques anteriores a $\beta$. Su masa es $s$. Por eso la pareja $\pi$ empieza en $s$. Su zona es $(s,\,s+\zeta)$ y está dentro de $(s,t)$. Ningún corte de $B$ cae en $(s,t)$. $\square$

**Consecuencia.** Fijemos el orden por peso. Supongamos que el punto más pesado de un prefijo está en a lo sumo una terna del prefijo. Si el prefijo anterior tiene pila anidada, el prefijo también. El enunciado y la prueba del Lema F son de un subagente de exploración. La quinta ronda de revisión siguió la prueba. El [control de la cima](control_cima_llena.py) comprueba el lema en una muestra. En 2000 sistemas de 5 a 7 puntos hay 17 105 disposiciones de la palabra anterior. Todas tienen continuación.

**Lema D (rectas largas).** Supongamos que el espacio es la unión de dos rectas de cinco puntos o más por un punto $c$. Supongamos que $c$ es el último punto del orden por peso. Supongamos que la suma de dos pesos cualesquiera supera a todo peso. Entonces el orden por peso no admite pila anidada con ningún último punto $f$.

*Prueba.* No hay otras rectas: una tercera recta compartiría dos puntos con alguna de las dos. Si $f\ne c$, el punto $c$ es el centro anterior a $f$. Si $f=c$, el punto $c$ es la cima. En los dos casos $W_c$ tiene dos bloques. Tiene un solo corte interior $q$.

Sea $g$ el centro anterior a $c$. Las letras de $W_g$ son los puntos distintos de $g$, $c$ y $f$. La recta de $g$ aporta un bloque de dos letras o más. La otra recta aporta tres letras o más. Todas son bloques sueltos, porque por $g$ pasa una sola recta. Luego $W_g$ tiene cuatro bloques o más. Tomamos tres cortes interiores $q_1<q_2<q_3$.

Los cortes de $W_c$ son $0$, $q$ y $T+a_g$, con $T$ el total de $W_g$. La ventana de $q_i$ no contiene a $0$ ni a $T+a_g$. Entonces $q\in[q_i,\,q_i+a_g]$ para los tres. Resulta $q_3-q_1\le a_g$. Pero $q_3-q_1$ es la masa de al menos dos bloques. Supera a $a_g$ por hipótesis. $\square$

El Teorema 5 de RESULTADO evita este problema con pesos unitarios. Recorre cada recta larga con centros seguidos.

**Observación E (Fano sin orden único).** Un *orden único* es un orden $\sigma$ de las letras tal que cada palabra es $\sigma$ restringido a sus letras. En el plano de Fano no existe, con ningún orden de inserción.

*Prueba.* Sea $f$ la cima. Las tres parejas de $f$ son contiguas en $\sigma$. Sea $g$ el centro anterior. Su palabra es $\sigma$ sin $g$. Las otras dos rectas por $g$ cruzan dos parejas de $f$: son $\{b,c\}$ y $\{b',c'\}$, con $\{b,b'\}$ y $\{c,c'\}$ parejas de $f$. En $\sigma$ sin $g$ serían vecinas $b$ con $b'$, $c$ con $c'$, $b$ con $c$ y $b'$ con $c'$. Cuatro letras no forman un ciclo de vecindades en un orden lineal. $\square$

Entonces la última transición del plano de Fano exige cambiar el orden de las letras. El Lema B da una manera de hacerlo.

## 4. Inserción por peso con último punto libre

Todo lo de esta sección está comprobado en ejemplos. Las rectas tienen tres puntos. Los pesos son enteros concretos de seis tipos: casi iguales y distintos, casi iguales con empates, de 1 a 40, de 1 a 6, en tres escalas, y de 100 a 139.

Un sistema *maximal* no admite otra terna. El control toma el mayor de 20 sistemas voraces. No siempre es máximo.

**Parte 1 del control.** Para cada sistema y cada vector de pesos contamos los últimos puntos válidos.

| Muestra, escala 1 | Casos | Cantidad de últimos puntos válidos |
|---|---|---|
| $STS(9)$ con rótulos al azar | 4000 | 8 en 42 casos, 9 en 3958 |
| Sistemas maximales, $m=8$ | 3000 | siempre 8 |
| Sistemas maximales, $m=9$ | 3000 | 8 en 17 casos, 9 en 2983 |
| Sistemas maximales, $m=10$ | 1500 | 9 en 1 caso, 10 en 1499 |
| Sistemas maximales, $m=11$ | 600 | siempre 11 |
| Sistemas maximales, $m=12$ | 300 | siempre 12 |
| Densidad 0,7, $m=10$ | 1000 | siempre 10 |
| Densidad 0,8, $m=12$ | 200 | siempre 12 |

Son 13 600 casos. Ninguno quedó sin último punto válido. La escala 30 suma 408 000 casos, también sin fallas. Su mínimo fue 6 últimos puntos válidos de 9, en un caso de $STS(9)$.

**Reglas para $f$.** Probamos tres reglas fijas sobre la misma muestra. La *regla del tercero* toma el tercer punto de la recta de los dos más pesados. Si no son colineales, toma el más pesado. Con empates, los dos más pesados son los dos puntos de mayor índice.

| Regla | Fallas en escala 1 | Fallas en escala 30 |
|---|---|---|
| El punto más pesado | 7 | 192 |
| El punto más liviano | 4 | 212 |
| Regla del tercero | 0 | 4 |
| Regla estrella | 0 | 0 |

La *regla estrella* usa el Lema A. Si el orden completo tiene pila, toma el punto más pesado. Si no, existe un primer prefijo malo. La regla aplica la regla del tercero dentro de ese prefijo. El orden completo no tuvo pila en 7 casos de la escala 1 y en 192 de la escala 30. El primer prefijo malo fue propio en 0 y en 4 de esos casos.

Si el primer prefijo malo es el sistema entero, la regla estrella elige lo mismo que la regla del tercero. Por eso la Parte 1 distingue a las dos reglas solo en 4 casos de la escala 30. La evidencia propia de la regla estrella está en esos 4 casos y en la Parte 7.

La regla estrella tiene un caso de falla segura. Supongamos que el primer prefijo malo es el sistema entero. Supongamos que sus dos puntos más pesados no son colineales. Entonces la regla elige el punto más pesado, y ese punto no sirve. Ese caso no apareció en ningún caso probado. Los dos puntos más pesados del primer prefijo malo fueron colineales en los 7 casos de la escala 1 y en los 192 de la escala 30.

El control cuenta los primeros prefijos malos de la Parte 1 por puntos y ternas. En la escala 1 los 7 son $STS(9)$. En la escala 30 hay 169 $STS(9)$, 22 sistemas de 9 puntos con 10 ternas y un plano de Fano sin una recta. Un sistema de 7 puntos con 6 ternas es siempre un plano de Fano sin una recta. En efecto, seis ternas cubren 18 de los 21 pares. En cada punto queda una cantidad par de pares libres. Tres pares libres con grados pares forman un triángulo. Al agregar esa terna queda un sistema de Steiner de 7 puntos, que es el plano de Fano.

**Parte 2: prefijo malo.** $T_2$ es el plano de Fano de CRITERIO_SIN_PESOS. Según el dato de cómputo de esa nota, con pesos casi iguales, $\varepsilon$ distintos y $\varepsilon_3+\varepsilon_4>\varepsilon_0+\varepsilon_5$ no admite pila en el orden $0,\dots,6$. El control lo vuelve a comprobar en cada caso.

- Pusimos $T_2$ malo en los siete puntos más livianos y agregamos de uno a tres puntos pesados aislados. Los últimos puntos válidos fueron exactamente los siete de $T_2$. El Lema A explica la mitad: ningún punto agregado sirve. La regla del tercero elige un punto agregado. Entonces falla.
- Agregamos ternas al azar sobre el prefijo malo, hasta 12 puntos. Buscábamos un caso sin último punto válido. No apareció: los siete puntos de $T_2$ sirvieron siempre. Son 950 casos en la escala 1 y 28 500 en la escala 30.
- Pusimos un punto liviano aislado debajo de $T_2$ malo. Sirvió todo último punto salvo el aislado. El Lema A explica la excepción.

Lectura, sin control: el punto liviano extra da una letra suelta a cada palabra, y esa letra parece reparar el encadenamiento.

**Parte 3: criterio casi igual.** El criterio de la Proposición 2 de CRITERIO_SIN_PESOS decide si unas palabras sirven para todo peso casi igual. Con la regla del tercero hubo solución en las 30 rotulaciones del plano de Fano y en las 840 de $STS(9)$. En sistemas maximales al azar la regla no falló en los 5600 casos de la escala 1. En la escala 30 falló en 5 de 168 000. En esos 5 sirvió otro último punto. El control incluye además un ejemplo maximal de 8 puntos donde la regla falla. En él sirven los otros siete últimos puntos.

**Parte 7: regla estrella sobre núcleos malos.** Un *núcleo malo* es un sistema con pesos cuyo primer prefijo malo es el sistema entero. El control sortea candidatos de 7 a 10 puntos y conserva los núcleos malos. Los candidatos son planos de Fano enteros o sin una recta, $STS(9)$ enteros o sin una a tres ternas, sistemas maximales y sistemas al azar. El sorteo es dirigido. La mezcla de núcleos refleja esa elección. Extendimos cada núcleo con 0 a 5 puntos de peso mayor o igual, hasta 12 puntos. Cada terna nueva usa algún punto nuevo. La densidad de ternas nuevas toma los valores 0; 0,4; 0,7 y 1. Con densidad 0 los puntos nuevos quedan aislados. La regla estrella sirvió en todas las extensiones: 300 en la escala 1 y 9000 en la escala 30. El control cuenta los núcleos por puntos y ternas. En la escala 1 hay 52 planos de Fano, 7 planos de Fano sin una recta y un sistema de 9 puntos con 11 ternas. En la escala 30 hay 1532 planos de Fano, 231 planos de Fano sin una recta, 24 $STS(9)$ y 13 sistemas de 9 puntos con 10 u 11 ternas. En todos los núcleos, los dos puntos más pesados son colineales.

**Parte 8: dos planos de Fano con una recta común.** Es un ataque dirigido a la Conjetura P del §8. El sistema tiene el plano $T_2$ y otro plano de Fano. Los dos comparten una recta. Son 11 puntos. En parte de los casos hay un punto más, de índice 11. Sus ternas unen un punto de $T_2$ fuera de la recta común con un punto nuevo del segundo plano. Ese punto puede quedar sin ternas. Usamos tres modos de pesos: $T_2$ malo en los siete puntos más livianos, pesos casi iguales con rótulos al azar, y los seis tipos con rótulos al azar. Son 300 casos en la escala 1 y 9000 en la escala 30. Ninguno quedó sin último punto válido. Con $T_2$ malo sirvieron exactamente los siete puntos del primer plano. En los otros dos modos sirvieron todos los puntos en la escala 1. En la escala 30 el mínimo fue de 7 últimos puntos válidos.

**Control aparte: forma del primer prefijo malo.** El [control de la cima](control_cima_llena.py) sortea 120 000 sistemas de 7 a 12 puntos con pesos de los seis tipos. Su [registro](control_cima_llena.log) cuenta 556 primeros prefijos malos. En los 556, el punto más pesado del prefijo es colineal con todos los demás puntos del prefijo. En los 556, el segundo y el tercer punto más pesados son colineales. En esos 556 prefijos, eso obliga a una cantidad impar de puntos y a que los dos puntos más pesados sean colineales. Los 556 prefijos tienen 7 o 9 puntos. Con empates, el punto más pesado es el de mayor índice.

El mismo control comprueba tres núcleos malos de 11 puntos, con 16 o 17 ternas. Salieron de una exploración a mayor escala (§7). En los tres, el punto más pesado es colineal con los otros diez. En los tres, la regla estrella elige un último punto válido. En los tres, todo punto distinto del más pesado es un último punto válido.

**Excepción de 10 puntos.** Un subagente de exploración halló por búsqueda local un primer prefijo malo cuya cima tiene una letra suelta. El control de la cima lo comprueba con dos métodos. Tiene 10 puntos y 9 ternas: $127$, $258$, $678$, $348$, $057$, $269$, $379$, $189$ y $459$. Los pesos son $1,6,8,9,10,10,12,12,13,13$. El prefijo de 9 puntos tiene pila. La palabra $W_9$ tiene las parejas $\{2,6\}$, $\{3,7\}$, $\{1,8\}$, $\{4,5\}$ y la letra suelta 0. Hay 84 disposiciones alcanzables de $W_8$. Ninguna tiene continuación. Este primer prefijo malo tiene una cantidad par de puntos. Sus dos puntos más pesados son colineales. La regla estrella elige el punto 1, que es un último punto válido. Los últimos puntos válidos son los puntos 1 a 8. El ejemplo sigue siendo malo con los pesos distintos $10,61,82,93,106,107,128,129,140,141$. El sorteo al azar no halló ningún caso así.

## 5. Rectas largas

El Lema D da una familia donde el orden por peso falla. El control verifica un ejemplo de 9 puntos: dos rectas de cinco puntos por el punto más pesado. Usa dos vectores de pesos: uno casi igual y el vector $11,\dots,19$. Con los dos falla todo último punto. Con los dos sirve el orden de inserción $7,0,3,1,2,8,4,6,5$.

**Parte 4.** Tomamos espacios al azar con alguna recta de cuatro puntos o más. Probamos primero el orden por peso con cada último punto. Después probamos órdenes al azar y, si hace falta, todos los órdenes.

| Muestra | Espacios | Con pila por peso | Solo con otro orden | Sin pila |
|---|---|---|---|---|
| $m=7$, rectas de hasta 5 puntos, escala 1 | 529 | 528 | 1 | 0 |
| $m=8$, rectas de hasta 5 puntos, escala 1 | 363 | 359 | 4 | 0 |
| $m=9$, rectas de hasta 6 puntos, escala 1 | 196 | 184 | 12 | 0 |
| $m=7$, escala 30 | 15 522 | 15 457 | 65 | 0 |
| $m=8$, escala 30 | 11 143 | 11 032 | 111 | 0 |
| $m=9$, escala 30 | 5829 | 5556 | 273 | 0 |

La columna "sin pila" es un control de consistencia. El Teorema 2 de RESULTADO ya prueba, con asistencia de computadora, que toda matroide con hasta 9 clases paralelas admite pila anidada. El dato nuevo es la frecuencia. El orden por peso con último punto libre alcanza entre el 93,9 % y el 99,8 % de estos espacios, según la muestra.

## 6. Orden libre: cimas alcanzables

Con orden libre decidimos, para sistemas chicos, si ciertas disposiciones canónicas son cimas alcanzables. El cálculo es exacto: recorre todos los órdenes de inserción por recursión sobre subconjuntos.

**Parte 5.** Rectas de tres puntos, $m=6,7,8$. Una disposición es *decreciente* si las masas de los bloques no crecen. Es *en valle* si los bloques, de mayor a menor, van alternados a las dos puntas. Es *en monte* si van alternados al medio. Probamos también dos formas con las parejas primero, en orden decreciente. Una pone después las letras sueltas en orden decreciente. La otra las pone en orden creciente.

| Muestra | Pares (espacio, $f$) | Decreciente | Valle | Monte |
|---|---|---|---|---|
| $m=6$, escala 1 | 1800 | 1800 | 1800 | 1651 |
| $m=7$, escala 1 | 1400 | 1400 | 1400 | 1364 |
| $m=8$, escala 1 | 480 | 480 | 480 | 475 |
| $m=6$, escala 30 | 54 000 | 54 000 | 54 000 | 49 626 |
| $m=7$, escala 30 | 42 000 | 42 000 | 42 000 | 40 932 |
| $m=8$, escala 30 | 14 400 | 14 400 | 14 400 | 14 261 |

Cada columna cuenta los pares donde esa disposición es una cima alcanzable. Las dos formas con las parejas primero fueron siempre alcanzables. En todos los pares, el punto $f$ pudo ser el último.

**Nueve puntos.** Las formas canónicas dejan de ser siempre alcanzables. El [control de la cima](control_cima_llena.py) comprueba dos testigos y una muestra.

- Testigo 1. Plano afín de orden 3 con pesos $7,7,1,7,1,7,2,30,2$ y último punto $f=7$. Las masas de los bloques de $W_f$ son $14,14,3,3$. La disposición decreciente $(14,14,3,3)$ no es alcanzable. Ningún centro anterior tiene una disposición compatible con ella. La creciente tampoco es alcanzable. Son alcanzables $(3,14,3,14)$, $(14,3,3,14)$ y $(14,3,14,3)$. Un subagente de exploración halló este testigo.
- Testigo 2. Un sistema de Steiner de 9 puntos con pesos $1,2,11,13,18,22,22,24,38$ y último punto $f=8$. El valle $(40,35,3,35)$ no es alcanzable. Los valles amplios $(40,3,35,35)$ y $(35,35,3,40)$ sí. El §7 define el valle amplio.
- Los dos testigos usan el mismo espacio, salvo isomorfismo. Difieren en los pesos.
- Muestra. 4000 sistemas de 9 puntos dan 36 000 pares. La disposición decreciente es alcanzable en 35 955. El valle es alcanzable en los 36 000. En todos los pares, el punto $f$ pudo ser el último. Los pesos son de los seis tipos o toman valores entre 1, 2, 7 y 30. La mitad de los casos no ordena los pesos.

$T_2$ malo confirma la diferencia entre los dos marcos. Con el punto más pesado al final no tiene pila en el orden por peso. Con orden libre sus seis disposiciones son alcanzables. El orden de inserción $5,4,3,1,2,0,6$ da una pila anidada.

**Propiedad local medida.** Un argumento inductivo necesita una familia de cimas cerrada por predecesores. Probamos la versión más simple: para cada $f$, ¿existe $g$ tal que la misma forma canónica de $W_g$ es compatible con la de $W_f$?

| Muestra | Pares | Valle con valle | Decreciente con decreciente |
|---|---|---|---|
| $m=6$, escala 1 | 1800 | 1800 | 1627 |
| $m=7$, escala 1 | 1400 | 1374 | 1283 |
| $m=8$, escala 1 | 480 | 467 | 434 |
| $m=6$, escala 30 | 54 000 | 54 000 | 48 892 |
| $m=7$, escala 30 | 42 000 | 41 261 | 38 690 |
| $m=8$, escala 30 | 14 400 | 14 082 | 13 008 |

La forma en valle cierra casi siempre, pero no siempre. Falta la familia correcta.

## 7. Intentos fallidos y obstrucción exacta

1. **Regla fija para el último punto.** El más pesado, el más liviano y el tercero fallan (§4). Obstrucción: un prefijo malo con puntos pesados aislados obliga a elegir dentro del prefijo. La regla estrella evita esa obstrucción porque mira los prefijos.
2. **Propiedad local fuerte.** "Toda disposición de la cima tiene predecesor" es falso. Ejemplo de 6 puntos del control: rectas $014$, $025$, $123$, $345$, pesos $15,28,32,32,35,37$, cima $f=3$. La disposición $(60,72,15)$ y su espejo no son alcanzables. Las otras cuatro lo son. Obstrucción: ningún centro anterior tiene una disposición compatible con $(60,72,15)$. La pareja más pesada queda al medio y deja un hueco entre cortes.
3. **Familia de todos los valles amplios.** Un *valle amplio* es una disposición cuyas masas no crecen hasta un mínimo y después no decrecen. Una cima en valle amplio puede no tener predecesor en valle amplio. Ejemplo de 7 puntos del control: la cima creciente de tres parejas es alcanzable. Sus predecesores alcanzables tienen centro 3 o 5 y llevan la pareja en el segundo lugar.
4. **Orden único de letras con orden libre.** Imposible en el plano de Fano (Observación E).
5. **Orden por peso con rectas largas.** Puede fallar por conteo de cortes (Lema D).
6. **Continuar toda disposición alcanzable.** La Conjetura L del §8 decía que la cima de un primer prefijo malo no tiene letras sueltas. Un argumento local probaría más: con una letra suelta en la cima, toda disposición alcanzable de la palabra anterior tiene continuación. Eso es falso. El control de la cima enumera las disposiciones alcanzables en el orden por peso, en 20 000 sistemas de 6 a 9 puntos. Omite 9 sistemas con más de 6 bloques en alguna palabra. De 14 435 sistemas con letra suelta en la cima, 1165 tienen alguna disposición alcanzable sin continuación. En los 14 435, otra disposición alcanzable sí tiene continuación. Obstrucción: un argumento sobre cimas con letra suelta debe elegir la disposición de la palabra anterior.
7. **Disposición decreciente como cima con orden libre.** Era la Conjetura Q. Es falsa con 9 puntos (§6). El valle también falla con 9 puntos.
8. **Cima llena.** Era la Conjetura L: la cima de un primer prefijo malo es colineal con todos los demás puntos. Es falsa con 10 puntos (§4). Obstrucción: una letra suelta muy liviana no da holgura. El emparejamiento de la cima y el de la palabra anterior forman un ciclo alternado de seis letras, $2,6,7,3,4,5$. El sorteo al azar no halló el contraejemplo. Una búsqueda local sí.

Seis datos de exploración no tienen control en esta nota. Los cuatro últimos usan las funciones del control.

- El emparedado de CRITERIO_SIN_PESOS, usado como único criterio, dejó casos de $STS(9)$ sin solución.
- Las disposiciones fijas por letra más liviana, más pesada o media fallaron en una fracción alta de casos del orden por peso.
- Clasificación de primeros prefijos malos. En 629 490 sistemas al azar de 7 a 12 puntos, 2117 no tuvieron pila en el orden completo. El primer prefijo malo tuvo 7 puntos y 7 ternas en 1961 casos, y 7 puntos y 6 ternas en 33. Tuvo 9 puntos y 12 ternas en 102 casos, 9 puntos y 10 ternas en 19, y 9 puntos y 9 ternas en 2. En esa muestra no apareció ninguno de 8, 10, 11 o 12 puntos. Sorteo: 45 % de sistemas maximales, 45 % de sistemas al azar con densidad 0,7; 0,85 o 1, y 10 % de $STS(9)$. Semilla 2026121413.
- Búsqueda de fallas de la regla estrella. En 1 500 000 sistemas al azar de 8 a 12 puntos, 573 no tuvieron pila en el orden completo. La regla estrella sirvió en los 573. Los dos puntos más pesados del primer prefijo malo fueron colineales en los 573. Sorteo: 20 % de $STS(9)$, 65 % de sistemas maximales y 15 % de sistemas al azar con densidad 0,6 o 0,8. Semilla 2026121411.
- Forma del primer prefijo malo, a mayor escala que el control de la cima. En 849 083 sistemas al azar de 7 a 12 puntos, 4205 no tuvieron pila en el orden completo. En los 4205, la cima del primer prefijo malo fue colineal con todos los demás puntos del prefijo. En los 4205, el segundo y el tercer punto más pesados fueron colineales. Tres prefijos tuvieron 11 puntos, con 16 o 17 ternas. El control de la cima comprueba esos tres. Sorteo: el mismo del control de la cima. Semilla 2026121414.
- Formas canónicas con orden libre y 9 puntos, a mayor escala que el control de la cima. Una corrida de 100 segundos dio 740 151 pares de sistema y último punto. La disposición decreciente no fue alcanzable en 1051. El valle no fue alcanzable en 10. Algún valle amplio fue alcanzable en todos. Sorteo: el mismo del control de la cima. Semilla 1.

## 8. Lectura

**Conjetura P, refutada.** Decía: con rectas de hasta tres puntos y pesos arbitrarios, existe un último punto $f$ tal que el orden por peso admite pila anidada. Es falsa con 14 puntos ([DOS_NUCLEOS](DOS_NUCLEOS.md), Proposición N). No falló en ningún caso probado de hasta 12 puntos.

**Conjetura P\*, refutada.** Decía: en esas condiciones, el punto que elige la regla estrella sirve como último punto. Implica P. Es falsa con 14 puntos. No falló en ningún caso probado de hasta 12 puntos.

**Conjetura Q, refutada.** Decía: con rectas de hasta tres puntos y pesos arbitrarios, para todo punto $f$ la disposición decreciente de $W_f$ es una cima alcanzable con orden libre. Es falso con 9 puntos (§6, testigo 1).

**Conjetura Q′, refutada.** Decía: con rectas de hasta tres puntos y pesos arbitrarios, para todo punto $f$ algún valle amplio de $W_f$ es una cima alcanzable con orden libre. Es falsa con 9 puntos.

*Corrección del 18 de diciembre de 2026.* Q′ afirma en particular que todo punto puede ser el último de un orden de inserción con pila anidada. Esa es la hipótesis FC de la [nota de T3](../../avances-2026-11-29/t3/RESULTADO.md), §3.1, en el otro lenguaje: el primer centro de un orden de borrado es el último punto de un orden de inserción. El diccionario está en [DOMINANCIA_DE_UN_LADO](DOMINANCIA_DE_UN_LADO.md), §2. La [revisión del 29 de noviembre](../../revision/continuacion/t3-29/INFORME.md), §2, refutó FC. Esta nota no la conocía.

*Contraejemplo.* Sea $AG(2,3)$ con las rectas $012$, $036$, $048$, $057$, $138$, $147$, $156$, $237$, $246$, $258$, $345$ y $678$. Los pesos son $(50,46,41,2,14,1,29,23,31)$. Ningún orden de inserción que termina en el punto $4$ admite pila anidada. Los otros ocho puntos sí pueden ser el último. Un segundo caso: pesos $(50,28,25,28,41,1,5,37,45)$ y punto $1$. El [control](control_q_prima.py) lo decide con una búsqueda exacta y lo repite orden por orden. Su [registro](control_q_prima.log) da los resultados. La clase `Espacio` del control de esta nota da la misma respuesta. La muestra de 36 000 pares del §6 no halló el caso: la revisión de noviembre lo halló con una búsqueda dirigida.

*Qué queda.* Sigue abierta la forma débil: con rectas de hasta tres puntos, algún punto puede ser el último con orden libre. Es T3 con orden de borrado libre. En el régimen lexicográfico sí vale la forma fuerte: es el Corolario L1 de [REGIMEN_LEXICOGRAFICO](REGIMEN_LEXICOGRAFICO.md). En $AG(2,3)$, todo punto puede ser el primero con todo peso: es [STS9_PRIMER_PUNTO](STS9_PRIMER_PUNTO.md).

**Conjetura L (cima llena), refutada.** Decía: con rectas de tres puntos y pesos arbitrarios, el punto más pesado de un primer prefijo malo es colineal con todos los demás puntos del prefijo. Es falsa con 10 puntos (§4, excepción de 10 puntos).

**Conjetura L′.** Con rectas de tres puntos y pesos arbitrarios, los dos puntos más pesados de un primer prefijo malo son colineales. Con empates, son los dos últimos puntos del orden de inserción.

La Conjetura Q′ implicaba la Conjetura A de RESULTADO para rectas de hasta tres puntos. Como Q′ es falsa, ese camino se cierra. La Conjetura A para rectas de hasta tres puntos sigue abierta.

- P y P\* valen en todo el cómputo de hasta 12 puntos (§4). Fallan con dos núcleos malos disjuntos a escalas separadas (DOS_NUCLEOS). Un último punto repara un solo núcleo. Una regla general debe reparar cada núcleo. Los hallados tienen 7, 9 u 11 puntos (§4). Los de 7 y 9 puntos son planos de Fano, planos de Fano sin una recta, $STS(9)$ y sistemas de 9 puntos con 9 a 11 ternas. Los tres de 11 puntos tienen 16 o 17 ternas. Una búsqueda local halló además uno de 10 puntos con 9 ternas.
- La regla estrella no está definida si los dos puntos más pesados de un primer prefijo malo no son colineales. El revisor buscó un núcleo así de 7 a 9 puntos en 2 688 261 intentos. No apareció. La Conjetura L′ dice que ese núcleo no existe.
- Q′ sugería una inducción de arriba hacia abajo: quitar la cima y hallar un predecesor en una familia fija. El Lema B y el Lema C son las dos herramientas locales. Los valles amplios no forman una familia cerrada (§7). Falta la familia cerrada. Corrección del 18 de diciembre: como Q′ es falsa, esa inducción no puede partir de un último punto cualquiera.
- Con rectas largas, el Lema D descarta el orden por peso. El Teorema 5 de RESULTADO sugiere seguir las rectas. Un resultado general debería usar orden libre.

**Lectura del mecanismo de la falla, sin prueba.** Sea $g$ el centro anterior a $f$. Si $g$, $f$ y una letra $x$ son colineales, $W_f$ tiene la pareja $\{x,g\}$. Su zona tiene el largo de $x$. En $W_g$ la letra $x$ es suelta. El anfitrión natural es $x$, con corrimiento $0$ o $a_g$ según el lado (Lema S, caso 4). Eso ata la pareja a un lugar con igual masa a su izquierda en las dos palabras, por ejemplo un extremo. El [control del mecanismo](control_mecanismo_falla.py) enumera las disposiciones alcanzables en dos ejemplos: $T_2$ malo y un plano de Fano sin una recta. Su [registro](control_mecanismo_falla.log) muestra tres hechos en los dos ejemplos. En el piso anterior a la cima, la pareja con el centro anterior queda siempre en un extremo. Ninguna pareja de la cima pesa tanto como ella. La cima no tiene disposiciones alcanzables en el orden por peso. La regla del tercero pone al final al tercer punto de la recta de los dos más pesados. En el orden nuevo, la letra 5 queda suelta en $W_6$, y la cima tiene disposiciones alcanzables en ese orden. Es una lectura de dos ejemplos. No es una prueba.

Estos datos no contradicen la conjetura de Stanley. Tampoco prueban el caso general.

[Revisión independiente](REVISION_ULTIMO_PUNTO_LIBRE.md).
