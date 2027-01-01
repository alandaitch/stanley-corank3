# Rotación en dos rayos con dobles

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Conservemos las definiciones de [Contacto con dobles](CONTACTO_CON_DOBLES.md), §1, abreviado CD.
Cada punto distinto de $p$ pesa al menos dos.
Cada transversal tiene masa a lo sumo ocho.
Fijemos dos rayos distintos $R,S$ que contengan todos los dobles fuera de $p$.
Supongamos que ambos contienen dobles.
CD cubre el caso con dobles en un solo rayo.

**Teorema candidato a mano.**
Supongamos que toda transversal de pesos $2,3,3$ encuentra ambos rayos $R,S$.
Entonces el vector $h$ de independientes de $N^*$ es una O-sucesión pura.
El peso de $p$ queda libre.

**Versión ampliada.**
Llamemos exteriores a los puntos de los demás rayos.
Denotemos por $d_J,t_J$ las cantidades de dobles y triples de $J=R,S$.
Sea $L$ la cantidad de triples exteriores.
Pongamos
$$
 D=d_R+d_S,\quad T=t_R+t_S,\quad C=\min(d_R,t_S)+\min(t_R,d_S).
$$
Contemos solo las transversales que contienen algún punto exterior.
Sean $F,A$ las cantidades de pesos $2,3,3$ y $2,2,3$ respectivamente.
En lugar de la hipótesis del teorema basta una descomposición entera no negativa
$$
   \sum_{i=1}^L f_i=F,\qquad
   \sum_{i=1}^L g_i=A,\qquad
   f_i\le C,\qquad f_i+2g_i\le D.                     \tag{1}
$$
Bajo la hipótesis original, cada transversal contada tiene exactamente un triple exterior.
Para cada triple exterior tomemos las cantidades de ambos tipos que lo contienen.
Las parejas restantes toman puntos distintos de $R,S$ sin repetir puntos.
Esto da todas las desigualdades.

## 2. Preparación

Usemos el tablero, el histograma y el contacto de CD, §2.
Con dos rayos las listas de partes coinciden.
En adelante supongamos que hay al menos tres rayos.
Cada punto distinto de $p$ pesa a lo sumo seis.
Con un punto de peso seis distinto de $p$ apliquemos CD, §4.
Los pesos cinco, si existen, pertenecen a un solo rayo.

Pongamos $R,S$ al final.
Dejemos libre por ahora su orden.
Si hay un peso cinco exterior, pongamos primero su rayo.
Cada transversal encuentra cada rayo a lo sumo una vez.
Si tiene tres o más puntos, sus pesos son $2,2,3$, $2,2,4$ o $2,3,3$.

Para cada columna exterior empecemos con las partes individuales de los rayos posteriores.
En las columnas de ancho cuatro hagamos las fusiones prescritas por sus transversales.
Son fusiones $2+2$ en partes de cuatro.
Las columnas de ancho cinco no necesitan fusiones.
Enumeremos las columnas de ancho tres según el orden del tablero.
Asignémosles los pares $(f_i,g_i)$ de (1) por $f_i$ no decreciente.
Para cada una fusionemos $f_i$ parejas $2+3$ y $g_i$ parejas $2+2$.
Utilicemos para esto solamente partes individuales procedentes de $R,S$.
Bastan $f_i\le C\le T$ y $f_i+2g_i\le D$.
No importa de qué puntos provienen las partes fusionadas.
Cada fusión $u+v$ en ancho tres modifica el histograma pedido en
$$
                     [3]([u+v]-[u]-[v]).
$$
El número total de fusiones de cada tipo coincide con la construcción por transversales.
Por tanto se conserva la suma de histogramas requerida.

La última franja positiva es un rectángulo.
Su ancho es la masa del penúltimo rayo y su altura la del último.
Cada pareja entre $R,S$ aporta allí el producto de los dos intervalos correspondientes.
Aunque pertenezca a una transversal larga, esa pareja queda después de quitar los exteriores.

## 3. Contacto entre columnas exteriores

Si quedan cincos individuales en las columnas exteriores, pertenecen a $R,S$.
Pongamos esas partes de cinco como prefijo común.
En las columnas de ancho tres pongamos después las $f_i$ partes de cinco fusionadas.
Toda otra parte mide a lo sumo cuatro.
Así hay contacto para llegadas de ancho al menos cuatro.
Para llegadas de ancho tres basta observar el prefijo de cincos.
Si la columna anterior tiene ancho tres, su prefijo no supera el nuevo.
Si tiene otro ancho, solo puede tener los cincos individuales.
Esto da todos los contactos entre columnas exteriores.

Si algún punto de $R,S$ pesa al menos cuatro, pongamos su rayo penúltimo.
Empecemos esa franja por un punto de peso máximo.
Cada parte anterior mide a lo sumo cinco.
Hay contacto y cada columna final usa la misma lista del último rayo.
Esto termina ese caso.

En adelante $R,S$ solo contienen dobles y triples.
No hay cincos individuales en las listas exteriores.
Podemos reservar un prefijo de masa común $c$ antes de las fusiones de cinco.
Admitimos listas distintas de doses y cuatros, con la misma masa par $c$.
También admitimos una lista común de treses.
Hay contacto dentro de esos prefijos porque las partes miden a lo sumo cuatro.
La prueba anterior sigue valiendo después del prefijo.

Llamemos $X$ a la última columna exterior.
Sea $f$ la cantidad de sus fusiones de cinco, nula si el ancho supera tres.
En $X$ tenemos $f$ cincos, $T-f$ treses y $D-f$ unidades de masa dos.
Estas unidades pueden aparecer sueltas o agrupadas por parejas en cuatros.
Si $T=0$, basta el contacto por paridad con una lista final de doses.

## 4. Contacto con el rectángulo final

Supongamos $T>0$.
En el rectángulo final permitimos cambiar la partición en rectángulos menores.
Conservemos sus pares de lados, sin distinguir el orden.
Cada lado mide dos o tres.
Marquemos las esquinas superiores derechas.

Las edades internas son exactas para cualquier partición así obtenida.
En efecto, al salir por arriba o la derecha faltaban dos pasos como máximo.
Entrar en la pieza siguiente cuesta un paso.
Desde su borde de entrada hasta su esquina falta al menos otro paso.
Así se cumple la desigualdad local para las distancias asignadas.
En los pasos internos la distancia asignada baja exactamente uno.
Esto prueba la afirmación.

Leamos las piezas del borde izquierdo de abajo arriba.
Anotemos sus cortes y el ancho de llegada en cada pieza.
El contacto con $X$ requiere un corte anterior dentro de ese ancho.
El argumento de CD, §2, se aplica pieza por pieza.
Para llegada de ancho tres solo molestan los cincos de $X$.
Con cincos consecutivos desde la altura $c$, solo debemos evitar los cortes
$$
                   c+1,\ c+6,\ \ldots,\ c+5f-4.                        \tag{2}
$$
En las llegadas de ancho dos verificaremos el contacto directamente.

Sin rotaciones, llamemos $R$ al penúltimo rayo y $S$ al último.
Elijamos $t_R>0$.
Tomemos las columnas de $R$ empezando por una de ancho tres.
Usemos en ellas una misma lista de pesos de $S$.

**Ambos rayos con $t_J\ge d_J$.**
Reservemos en todas las columnas exteriores un prefijo de $e=t_S-d_S$ treses.
Es posible porque $T-f_i\ge T-D\ge e$.
Las columnas de otros anchos mantienen todos los treses de $R,S$.
Usemos en $S$ ese prefijo y luego $d_S$ parejas $3,2$.
Sus cortes posteriores al prefijo evitan (2).

**Ambos rayos con $t_J\le d_J$.**
Pongamos $e=d_S-t_S$ y $u=2\lfloor e/2\rfloor$.
Reservemos en todas las columnas exteriores un prefijo de $u$ unidades de masa dos.
Es posible porque $D-f_i\ge D-T\ge e$.
Las columnas de otros anchos mantienen todas esas unidades, quizás agrupadas.
Podemos tomar $u$ unidades entre grupos de dos y unidades sueltas.
En efecto, tomemos primero grupos y completemos con unidades sueltas si hace falta.

El prefijo de $X$ tiene masa $c=2u$.
Usemos en $S$ primero $e$ doses y luego $t_S$ parejas $3,2$.
El último dos inicial alcanza $c$ o $c+2$ cuando $e>0$.
Los cortes posteriores al prefijo tienen residuos $0,2,3$ módulo cinco después de restar $c$.
Así evitamos (2).

## 5. Rotación de seis por seis

Queda, tras intercambiar nombres si hace falta, el caso
$$
                       t_R>d_R,\qquad d_S>t_S.
$$
Pongamos $e=d_S-t_S$.
No usemos prefijo común.
Empecemos en $S$ con $t_S$ parejas $3,2$ y terminemos con $e$ doses.
Para $f\le t_S+1$ alcanza esa lista sin rotación.
En efecto, después de las parejas, el siguiente corte avanza dos unidades.
En adelante $f\ge t_S+2$, luego $t_R\ge2$.

Podremos desplazar el tramo de cincos de $X$ mediante una sola parte inicial.
Sea $c$ su tamaño, dos, tres o cuatro.
Sin desplazamiento tomemos $c=0$.
Esto no afecta el contacto anterior.
En efecto, $X$ tiene ancho tres y cualquier prefijo anterior de cincos tiene longitud $\le5f$.
Cada corte de $X$ hasta $c+5f$ evita el residuo uno módulo cinco.

**Rotación sobre doses.**
Empecemos en $R$ con dos columnas de ancho tres.
Sobre tres filas consecutivas de altura dos, las dos columnas forman un cuadrado de seis.
Hay seis piezas de tres por dos.
Podemos cambiarlas por seis de dos por tres dentro del mismo cuadrado.
Denotemos por $P$ esta rotación sobre tres doses.
Denotemos por $N$ una fila normal de altura dos.

Consideremos una lista de llegada que empiece con las siguientes partes normales.

- Una parte inicial de altura $c$ si $c=2,3$.
  Para $c=4$ usemos dos doses.
  Para $c=0$ no tomemos parte inicial.
- Varias parejas $3,2$, posiblemente ninguna.

Esas partes aseguran contacto hasta su último corte.
Supongamos que restan $z$ doses, con $z\not\equiv3\bmod 5$.
Apliquemos el siguiente procedimiento.
Si queda como máximo un cinco de $X$ por recorrer, usemos filas normales hasta terminar.
Esto da contacto como en el caso $f\le t_S+1$.
Mientras queden al menos dos cincos por recorrer, usemos grupos de cinco doses según $NPN$.
Desde el comienzo de cada grupo, los cortes y anchos son
$$
               (2,3),\ (5,2),\ (8,2),\ (10,3).
$$
Estamos dentro del tramo de cincos y el grupo empieza en un corte de $X$.
Las distancias al siguiente corte de $X$ son $3,0,2,0$.
Ninguna supera el ancho de llegada.
Con menos de cinco doses y al menos dos cincos, usemos la siguiente tabla.

| Doses pendientes | Filas |
|---|---|
| 0 | Ninguna |
| 1 | $N$ |
| 2 | $NN$ |
| 4 | $NP$ |

Para $NN$, los cortes dos y cuatro requieren avances de tres y uno.
Las otras filas son prefijos de $NPN$.
En particular, toda llegada de ancho dos queda dentro del tramo de cincos.

**Elección de la parte inicial.**
Si $e\not\equiv3\bmod5$, usemos $c=0$, las $t_S$ parejas y $z=e$.
Si $e\equiv3\bmod5$, tenemos $e\ge3$.

- Si $X$ contiene un dos o cuatro, usemos esa parte inicial.
  En $S$ quitemos $c/2$ doses para formar el inicio normal.
  Conservemos las $t_S$ parejas.
  Quedan $z=e-c/2$ doses.
- Si no, $D=f$.
  Entonces $t_S\ge d_R\ge1$ porque $f\le C$.
  Si queda un tres en $X$, usemos $c=3$.
  En $S$ empecemos con un tres y luego $t_S-1$ parejas.
  Quedan $z=e+1$ doses.

En todos estos casos $z\not\equiv3\bmod5$.

**Rotación sobre treses.**
Solo resta $e\equiv3\bmod5$ con todo $X$ formado por cincos.
Entonces $D=T=f=C$, de donde $d_R=t_S$ y $d_S=t_R$.
Invirtamos el orden final, poniendo $S$ penúltimo y $R$ último.
No cambia ninguna lista exterior.

El rayo $S$ tiene $t_S=d_R\ge1$ triples y $d_S\ge e\ge3$ dobles.
Para las filas normales del rectángulo empecemos con ancho tres.
En $R$ tomemos $d_R$ parejas normales $3,2$.
Quedan $e$ treses.
Llamemos ahora $N$ a una fila normal de altura tres.
Sobre dos filas de altura tres podemos empezar con tres columnas de ancho dos.
Rotemos ese cuadrado de seis para usar dos columnas de ancho tres.
Esto da tres filas de altura dos en el borde izquierdo.
Denotemos esta operación por $P$.
El orden horizontal de las piezas puede cambiar entre grupos de filas.
El §4 garantiza las edades internas.

Usemos $NPNN$ por cada grupo de cinco treses.
Los cortes desde el comienzo del grupo son $3,5,7,9,12,15$.
Todos los anchos de llegada son tres.
Para los tres treses finales usemos $NP$, con cortes $3,5,7,9$.
Ningún corte viola (2).
Esto completa el contacto y prueba el teorema. $\square$

## 6. Control auxiliar

El [programa](control_rotacion_en_dos_rayos.py) comprueba los §§4–5.
La prueba es a mano.
Ejecutá con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_rotacion_en_dos_rayos.py
~~~

Tomamos $1\le d_R,d_S\le5$ y $0\le t_R,t_S\le5$.
Usamos dos columnas exteriores consecutivas de ancho tres en la misma franja.
En ambas ponemos la misma cantidad $f$ de cincos.
Probamos $0\le f\le C$.
En la primera agrupamos en cuatros todas las parejas posibles de doses restantes.
En la segunda probamos todas las cantidades permitidas por (1).
Incluimos datos sin exigir interpretación geométrica.

En cada tablero verificamos los pares de lados finales y todas las edades.
Usamos las ecuaciones de distancia mínima desde los vecinos inmediatos.
Agregamos 28 ensayos para explorar inicios y rotaciones con $e=3,8,\ldots,33$.
El [registro](rotacion_en_dos_rayos.log) reúne los 11 888 tableros.
La letra $P$ cuenta rotaciones sobre doses.
La letra $Q$ cuenta rotaciones sobre treses.

El argumento deja abiertos casos con muchas transversales $2,3,3$ y dos triples exteriores.
