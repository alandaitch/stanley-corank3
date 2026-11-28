# Cuatro multiplicidades excepcionales en un sistema de triples

**Teorema.** Sea $N$ una matroide ponderada de rango tres, con simplificación sin lazos.
Todas sus clases tienen peso común $b$, salvo hasta cuatro clases de pesos arbitrarios.
Cada recta que toca una clase excepcional tiene a lo sumo tres puntos.
Las rectas formadas solamente por puntos comunes pueden tener cualquier longitud.
Entonces el vector $h$ del dual es una O-sucesión pura.

Llamaremos fondos a los puntos comunes. Sea $L$ su cantidad.
La demostración combina una construcción cúbica con una comparación finita de dos particiones.
Los pesos nunca están sujetos a una cota numérica.

## Casos iniciales

Con hasta tres excepciones independientes se aplica el [cubo sobre fondo común](CUBO.md).
Con excepciones colineales sirven las [extensiones sobre una recta](../geometry/COLINEALES.md).
Si todos los fondos son colineales, quedan hasta cuatro puntos fuera de su recta.
La [construcción para cuatro exteriores](../local/CUATRO_EXTERIORES.md) permite todos sus pesos.
Con hasta tres fondos hay hasta siete puntos en total.
Si alguna recta tiene tres o más, quedan hasta cuatro exteriores.
En otro caso la simplificación es uniforme y se aplica su construcción por intervalos.
Podemos suponer cuatro excepcionales y un fondo de rango tres con $L\ge4$.

## La proyección de un cubo

Nombremos las cuatro clases excepcionales $p,q,r,s$. Elegiremos sus papeles después.
Exigimos que $q,r,s$ sean independientes.
Escribamos $Q,R,S$ para sus pesos, respectivamente.
Aplicamos el cubo a $q,r,s$ y los fondos.
Existe un ideal del núcleo homogéneo por el teorema para dual simple y su dilatación.
La [prueba cúbica](CUBO.md) justifica las identidades y las inclusiones de sus tres paredes.
En particular, para la pared de $q$, cada grupo del núcleo pesa $b$ o $2b$.
Pueden permutarse estos grupos, respetando los extremos exigidos por $qr,qs$.
Si la recta $qr$ contiene un fondo, éste constituye un grupo individual de esa pared.
Análogamente para $qs$. Los fondos indicados son distintos porque $q,r,s$ son independientes.

Sea $u$ el indicador de un fondo en $qr$, y $v$ el correspondiente a $qs$.
La proyección del cubo sobre el plano de $r,s$ es una escalera con composición
$$(R+ub,\ g_1,\ldots,g_h,\ S+vb).\tag{1}$$
Aquí $g_i$ son los demás grupos de fondos en la contracción por $q$, ordenados libremente.

Para comprobarlo, proyectar un ideal equivale a tomar su sección de altura cero.
El sector con coordenadas altas en $r,s$ contiene la escalera del núcleo trasladada por $(R,S)$.
El sector con $r<R$ llega hasta $S+Lb-ub$ en la segunda coordenada, como anchura.
El sector con $s<S$ llega hasta $R+Lb-vb$ en la primera.
El rectángulo bajo de ambos sectores también está completo.
Con $u=0$, el primer sector aporta el corte $R$.
Con $u=1$, la primera esquina trasladada lo prolonga en $b$ y aporta $R+b$.
Los cortes intermedios son los trasladados de los $g_i$.
El cálculo simétrico da la parte final $S+vb$.
Estas son todas las regiones de la sección. Queda (1).

## Incorporar la cuarta clase

La contracción por $p$ agrupa los demás puntos según las rectas por $p$.
Sus partes pueden permutarse libremente.
Llamemos inferior a esa composición y superior a (1).
La inferior pesa exactamente $Q$ más que la superior.
Para cada corte propio superior $x$ basta un corte propio inferior $y$ con
$$x\le y\le x+Q.\tag{2}$$
Las desigualdades expresan la contención rectangular en ambas coordenadas.
Si se cumplen, apilamos $w_p$ copias de la escalera inferior y trasladamos arriba el cubo.
Los maximales alcanzan el mismo grado por la diferencia de pesos totales.
La [identidad de contracción](MARCAS.md) da el polinomio completo.
El peso de $p$ queda libre.

## Eliminar módulos de dos fondos

Sea $s_i$ el número de triples que reúnen a la excepción $i$ con dos fondos.
Numeremos los cuatro especiales de modo que $s_0\le s_1\le s_2\le s_3$.
Tomaremos $p<q$ según esta numeración.
En cada fila hay $s_i$ parejas puras de fondos.
Los fondos unidos a otros excepcionales en esa fila son a lo sumo tres.
El resto son individuales.

Elijamos $L_0=4$ con $L$ par, y $L_0=5$ con $L$ impar.
Sea $K=(L-L_0)/2$.
Retiremos formalmente $K$ módulos de dos fondos de cada fila.
En la fila $i$ usamos $m_i=\min(K,s_i)$ parejas verdaderas.
Completamos los otros módulos con dos individuales.
Si $s_i<K$, hay suficientes individuales porque $L_0$ cubre los fondos unidos a excepcionales.
Quedan $s'_i=(s_i-K)^+$ parejas puras y $L_0$ fondos.
Las identidades de los fondos retirados pueden diferir entre filas.
Solamente importan las masas de grupos de cada escalera.
No se presupone que los perfiles reducidos se realicen por una geometría conjunta.

Supongamos resuelto (2) en ambas composiciones reducidas.
Tomemos cualquier corte superior $x$ y un testigo inferior $y$.
Hay al menos un corte porque los especiales $r,s$ están en extremos distintos.
Insertamos los $K$ módulos en ese corte de cada fila.
En cada fila usamos parejas verdaderas en los últimos $m_i$ módulos.
Como $p<q$, todo corte nuevo intermedio superior tiene su homólogo inferior.
Los cortes nuevos comparten la diferencia $y-x\in[0,Q]$.
Los cortes posteriores en ambas filas se trasladan por $2Kb$.

Más precisamente, para un corte superior anterior cuyo testigo original superaba $y$, ahora sirve $y$.
Para uno posterior cuyo testigo precedía a $y$, sirve $y+2Kb$.
Las dos afirmaciones siguen de (2) y la monotonía.
Por tanto (2) sigue valiendo para la lista completa.
Los módulos superiores se insertaron entre los extremos de (1).
Así su nueva disposición también corresponde a una pared cúbica disponible.

## Enumeración independiente de los pesos

Entre cuatro excepcionales aparece a lo sumo una triple excepcional.
Dos triples distintas en cuatro puntos compartirían una pareja.
Registramos también el grafo de pares excepcionales cuya recta contiene un fondo.
Ninguna arista de ese grafo pertenece a la triple excepcional.
Si $d_i$ es el grado del vértice $i$, entonces $2s_i+d_i\le L$.
Los $d_i$ fondos son distintos por unicidad de la recta entre dos puntos.
Después de comprimir, $2s'_i+d_i\le L_0$.
Cuando $s_i<K$ esto también vale porque $d_i\le3$.
El grafo, la posible triple y los $s'_i$ determinan todas las masas de las dos filas.
Incluimos todos los cuádruples crecientes que cumplen estas cotas.

Recorremos los 120 órdenes relativos de las cuatro masas y $b$.
Resolver todos los órdenes estrictos cubre empates por las mismas desigualdades débiles.
Para cada perfil probamos las asignaciones con $p<q$ y $q,r,s$ independientes.
En (1) permutamos todas las partes intermedias.
En la fila inferior probamos todas las permutaciones de sus grupos efectivos.
Verificamos (2) por dominancia bajo cada umbral de pesos.
Una suma domina otra para todo el orden si domina sus cantidades sobre cada umbral.
Esto se deduce multiplicando cada conteo por el incremento de pesos de ese umbral.
Cada testigo encontrado vale por tanto en todo el cono ordenado correspondiente.

Ambas implementaciones contaron 177.000 perfiles y cero fallos.
La primera enumeró permutaciones inferiores explícitas.
La independiente usó vectores de conteos y programación dinámica sobre subconjuntos.
El cálculo agota las hipótesis formales, incluyendo perfiles cuya realización geométrica sería innecesaria.
Esto completa la demostración. $\square$

[Enumeración principal](cuatro_excepciones.cpp) · [Registro](cuatro_excepciones.log)
· [Revisión independiente](../hall/rev_cuatro_excepciones.cpp) · [Registro independiente](../hall/rev_cuatro_excepciones.log)
· [Control sobre incidencias genuinas](cubo_cuarto.py)

[Reconstrucción completa independiente](../hall/rev_cubo_y_piso.py) · [Auditoría de la proyección](../geometry/rev_cubo_cuarto.py)
