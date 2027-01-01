# Huecos binarios y una recta que contiene al menos doce treceavos del exterior

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Marco y resultados

Sea $N$ simple de rango tres, con $m\ge2$ centros de pesos enteros positivos y $n$ exteriores de peso común entero positivo $w$.
Ninguna recta que pase por un exterior tiene dos centros.
Una recta de la restricción exterior $Q$, incluyendo las parejas, tiene base igual al peso de su centro en $N$, o cero si no hay centro.
Tiene altura $h=|L|-1$.
En el caso de centros de igual peso distinguimos dos colores, uno en base positiva y cero en base cero.

**Teorema candidato a mano.** Si los centros tienen un peso común y $Q$ tiene una recta de tamaño $K=n-t$ con
$$
                              n\ge13t,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.
Se permiten cualesquiera razones entre los dos pesos y cualesquiera cantidades de centros y de rectas secundarias de todo tamaño.

La prueba está en §§4–6.
En §3 se da otro resultado para hasta tres listas de rectas, que admite pesos distintos en los centros.

Usamos [Suavizado por colores](SUAVIZADO_POR_COLORES.md), §4, y [Reparto global de incrementos](REPARTO_GLOBAL_DE_INCREMENTOS.md), §2.
Hay filas $0\le r<n$.
Un estado empieza en cero y sus diferencias consecutivas son cero o uno.
Basta construir una tabla de entradas enteras no negativas con suma $r$ en la fila $r$ y un estado después de cada prefijo de columnas.
Hay una columna por centro y columnas adicionales de base cero.
Para cada base se pide en total una copia de $1,\ldots,h$ por cada recta de esa base y altura $h$, completando las columnas con ceros.
En centros de rango tres se usa un certificado de su bloque con proyección en la escalera de sus pesos en el orden de las columnas de centros.
Para pesos iguales está disponible en cualquier orden por el caso simple y dilatación.
Con pesos distintos se supone disponible en el orden utilizado.
En rango dos no hace falta ese certificado.

## 2. Número de columnas binarias

Fije $s\ge1$ columnas $Y_i$ en ese orden, cada una un estado, y escriba $h_i=Y_i(n-1)$.
Se permite intercalar columnas binarias en los $s+1$ huecos, incluso a los lados.

**Lema candidato a mano.** Basta y hace falta
$$
                        \sum_i Y_i(r)\le r\quad(0\le r<n).                  \tag{1}
$$
En caso afirmativo se necesitan a lo sumo $n-1-h_s$ columnas binarias.
Se puede prescribir una cantidad de unos de color uno entre cero y el total binario y usar para ello las columnas de mayor suma hasta completar el pedido, partiendo a lo sumo una columna.
En particular, si hay a lo sumo $t>0$ columnas binarias con suma total $F$ y hay $p$ columnas disponibles de color uno, se puede dar a ese color cualquier cantidad entera de unos entre cero y $\min(1,p/t)F$.

**Prueba.** La necesidad de (1) es inmediata.
Calcule hacia atrás los estados anterior y posterior a cada columna.
Ponga $P_{s+1}(r)=r$ y
$$
       P_i(r)=\min_{v\ge r}(P_{i+1}(v)-Y_i(v)),\qquad Q_i=P_i+Y_i .
$$
Por inducción $P_{i+1}(v)\ge\sum_{k\le i} Y_k(v)$.
Restando y tomando el mínimo se sigue por monotonía que $P_i(r)\ge\sum_{k<i}Y_k(r)$.
Así $P_i$ es no negativo y empieza en cero.
El mínimo de sufijo de una lista con incrementos a lo sumo uno tiene pasos cero o uno.
Además no sube entre $r-1$ y $r$ si $Y_i$ sube allí, pues en ese caso la lista no sube en ese paso.
Así $Q_i$ también es estado y $Q_i\le P_{i+1}$.

Entre dos estados $U\le V$ se usan $z=\max(V-U)$ columnas binarias con estados consecutivos $\min(V,U+j)$, $0\le j\le z$.
El primer hueco hasta $P_1$ pide $P_1(n-1)=n-1-\sum_i h_i$ columnas.
La diferencia $P_{i+1}(r)-Q_i(r)$ es a lo sumo $h_i$ por monotonía de $P_{i+1}$ en la fórmula del mínimo.
El último hueco está vacío pues $r-Y_s(r)$ es estado.
La suma de anchos es a lo sumo $n-1-h_s$.

En una columna binaria entre $U$ y $V$ se puede partir a voluntad la cantidad de unos entre dos columnas sucesivas.
En efecto se pueden añadir las unidades de $V-U$ una a una manteniendo un estado.
Si en una posición pendiente el aumento rompe la condición con una vecina, esa vecina debe estar pendiente también, pues $V$ es estado.
En cada par consecutivo la dependencia solo puede apuntar en un sentido, según el salto de $U$.
Elija un sumidero y repita sobre el nuevo estado.
Esto da un estado intermedio para cada cantidad deseada.
Por tanto se pueden usar primero las columnas de mayores sumas para el color uno, incluso si quedan separadas, y compartir la última necesaria entre los dos colores.
La afirmación con $p$ sigue por la media. $\square$

Para los incrementos monótonos, (1) retoma la cuenta de vencimientos de [Reservas](RESERVAS_CENTROS.md), §5.
El argumento permite columnas de base cero con entradas grandes, prescinde del margen inicial de tres posiciones y acota el ancho binario.
En §§3 y 5 se usará también con una bajada final fuera del tramo monótono.

## 3. Hasta tres listas

Agrupe las rectas exteriores en hasta tres listas no vacías, dejando fuera las parejas de base cero que desee.
Dentro de cada lista las rectas son disjuntas y tienen una misma base, que puede ser cero.
Cada lista de base positiva debe disponer de una columna de esa base.
Las columnas de centro sobrantes se completan con ceros.
Así también se admiten varias rectas sin centro de más de dos puntos, sin pedir una lista distinta para cada una.

**Corolario candidato a mano.** Ponga $h_i$ igual a la mayor altura de la lista $i$.
Si $\sum h_i\le n-1$ se obtiene la tabla en cualquier orden prescrito.
Para $\sum h_i=n$ basta que dos listas tengan la misma base, usando el orden que se describe abajo.
En particular funciona sin condiciones adicionales en el caso de dos colores.

**Prueba.** Sin listas basta completar con columnas binarias.
Ordenando los valores de una lista con ceros al inicio resulta un estado $Y_i$.
Las frecuencias desde cero hasta $h_i$ son no crecientes por disjunción, pues cada recta puede aportar su propio cero.
Por tanto
$$
                            Y_i(r)\le(h_i+1)r/n.
$$
En efecto los niveles menores que $Y_i(r)$ abarcan al menos $n Y_i(r)/(h_i+1)$ entradas.
Si $\sum_i(h_i+1)\le n+1$, al sumar y redondear se obtiene (1).
Esto basta para hasta dos listas y para tres con $\sum h_i\le n-2$.
Para dos listas las alturas suman a lo sumo $n-1$ por intersección.

Con tres listas, elija una recta máxima en cada una.
Su unión tiene al menos $\sum h_i$ puntos por intersección.
Si $\sum h_i=n-1$, cualquier otra recta de una lista tiene tamaño a lo sumo tres, pues evita la máxima propia.
Si $Y_i(r)\ge2$ todos los niveles mayores de esa lista aparecen exactamente una vez, de modo que $Y_i(r)=h_i-(n-1-r)$, suficiente para (1).
Si todos los valores son a lo sumo uno, basta $r\ge3$ o bien $r<n/2$ por la cota lineal y redondeo.
Solo resta $n=4,r=2$, con las tres listas binarias.
En cualquier caso enteramente binario se usa el lema del tramo binario de [Columnas de rayos](COLUMNAS_RAYOS.md), §3, si los márgenes cumplen sus cortes.
Aquí se puede simplemente tomar el borrado real de Suavizado, §4, que da los márgenes por disjunción en cada lista y una columna por pareja libre.

Queda $\sum h_i=n$.
Todas las rectas de las listas salvo las tres máximas son parejas.
Si dos alturas son uno, la mayor es $n-2$ y su lista solo contiene esa recta.
Póngala al final, dejando para las binarias un uno en cada fila positiva.
Basta asignar esos unos en intervalos sucesivos desde la última fila hacia la primera en el orden de columnas requerido.
Si hay una sola altura uno, en su columna mueva un cero inicial al final y póngala entre las otras dos.
Queda al menos un cero inicial, pues las parejas son disjuntas y $n\ge5$.
Hasta la penúltima fila las tres son estados.
Si una de las dos columnas grandes alcanza dos, es $h_i-(n-1-r)$.
La otra grande no supera su máximo menos uno en este tramo, pues su máximo es único.
Así la suma no supera $r$.
Si las tres valen a lo sumo uno basta $r\ge3$.
En realidad las dos máximas grandes juntas cubren todo el exterior, pues sus tamaños suman $n+1$.
No queda otra recta en sus listas.
Por tanto ambas columnas empiezan con al menos tres ceros, cubriendo también $r=1,2$.
Aplique §2 a las primeras $n-1$ filas.
En la última fila mantenga las binarias.
Las tres columnas cambian en $+1,-1,+1$ de izquierda a derecha, compatible con todos los prefijos.

Suponga ahora $h_i\ge2$ en las tres listas, siendo las dos primeras de igual base.
Ponga sus dos máximas en una sola columna ordenada $M$ y todas sus parejas en otra columna binaria ordenada $E$.
La primera tiene $h_3$ ceros iniciales y la segunda a lo sumo $(n+h_3-2)/2$ unos por disjunción en las listas de partida.
Si $Y_3(r)\ge2$, entonces $Y_3(r)=h_3-(n-1-r)$ y basta $\max(h_1,h_2)+1+h_3\le n-1$.
Donde $M$ vale cero se tiene (1) por $Y_3(r)<r$ para $r>0$.
Si $Y_3(r)\le1$ y $M$ está activa, basta $M(r)\le r-h_3+1$ para $h_3\ge3$.
Para $h_3=2$ hay dos unos en $M$, así que $M(r)\le r-2$ desde $r=3$.
En $r=2$ se tiene $E(r)=0$ por $n\ge6$.
Esto prueba (1) y termina el corolario. $\square$

La excepción de bases distintas existe en el modelo de tablas.
Tome tres rectas de tamaños al menos cuatro, que se cortan por pares en tres puntos distintos y cubren todos los exteriores, una en cada uno de tres centros de pesos distintos.
Complete con parejas sin centro y con la recta de los centros.
Cada columna de centro empieza en cero, cambia a lo sumo en uno y recibe exactamente una copia de cada nivel hasta su altura.
Su máximo solo puede estar en la última fila, pues no hay segundo ejemplar del nivel anterior ni del máximo.
Los tres máximos suman $n$ y no caben.
Esto no decide la existencia de otros certificados puros.

## 4. Preparación para la recta larga

Volvemos al teorema de §1 con dos colores.
Si $t=0$, la recta sola da una columna completa.
Suponga $t\ge1$.
Sea $Z$ la recta de tamaño $K=n-t$ y sea $T$ el conjunto de los otros $t$ puntos.
Para cada recta $L\ne Z$ de altura $h$, elija un conjunto de $h$ puntos en $L\cap T$.
Esto es posible por intersección.
Tales conjuntos se cortan en a lo sumo un punto.
En particular
$$
         h\le t,\qquad \sum_{L\ne Z} h(h-1)\le t(t-1).                  \tag{2}
$$
En el color uno, por disjunción en un mismo centro, la suma de las alturas fuera de $Z$ es a lo sumo $mt$.

Llamamos especiales a $Z$ y todas las restantes rectas de tamaño al menos tres.
Si $m\le4$ declaramos especiales también todas las parejas de color uno.
Las rectas no especiales pedirán solo entradas binarias.

Considere las especiales distintas de $Z$.
Llamemos primera clase a las de igual color que $Z$ y segunda clase a las demás.
Reserve en la primera clase una recta $D$ de altura máxima $d$, si existe.
En las listas restantes elija dos máximas $A,B$, la primera de la primera clase y la segunda de la segunda clase.
Sean $a,b$ sus alturas.
Para una recta que no existe usamos altura cero y conjunto vacío.
Ponga
$$
                     u=t-a-b\ge-1 .
$$
Si $a>0$, los conjuntos de $A$ y $B$ cubren al menos $a+b-1$ puntos de $T$ y el de $D$ no puede tener más de dos en esa unión.
Luego $a\le d\le u+3$.
Con $a=0$ se tiene $t-b=u$ directamente.
En cualquier caso $t-b\le2u+3$.
Con $R$ la suma de $h(h-1)$ de las especiales fuera de $Z,D,A,B$, resulta de (2)
$$
                R\le(t-b)(t+b-1)\le (2t-1)(2u+3).                         \tag{3}
$$

Ponga $Z$ junto con $D$ en una columna del color de $Z$.
Las entradas positivas ocupan $K-1+d\le n-1$ filas.
Empaque las demás especiales, separando los dos colores, en columnas de capacidad $n-2t$ entradas positivas.
Dentro de cada clase tome las alturas en orden no creciente.
Cada altura $h$ usa $h$ sitios.
Abra una columna nueva solo cuando la siguiente altura no cabe en la actual.

Sumemos las alturas máximas de las columnas nuevas, sin contar la primera de cada clase.
Cada una de esas máximas $h$ cumple $h\ge2$.
En efecto, las parejas solo se empacan cuando $m\le4$ y dan una clase de color uno con a lo sumo $4t$ sitios en total.
En la columna inmediatamente anterior se han usado más de $n-2t-h$ sitios.
Si debemos quitar $A$ o $B$ de ella, su altura $x$ cumple $x+h\le t+1$ por intersección de los conjuntos elegidos en $T$.
Quedan siempre más de $n-3t-1$ sitios.
Cada altura $v$ de esa porción cumple $v\ge h$ y así $hv\le2v(v-1)$.
Las porciones usadas para columnas nuevas distintas son disjuntas.
Por tanto la suma adicional, si no es cero, es estrictamente menor que
$$
                      \frac{2R}{n-3t-1}\le\frac{2(2t-1)(2u+3)}{10t-1}\le\frac{8u+12}{10}.              \tag{4}
$$
Para $u\ge1$ la última cota no supera $u+1$ y la suma adicional es a lo sumo $u$ por integridad.
Para $u=0,-1$ no hay columnas nuevas, pues cualquiera pediría al menos dos.
La mejora del denominador en (4) se debe a la revisión independiente.

## 5. Construcción de las columnas especiales

Si $u\ge0$, ordene las entradas de cada columna con sus ceros al principio.
Son estados porque cada columna lleva todas las alturas intermedias.
Hasta antes de $r=2t$ solo puede estar activa la columna de $Z$.
Desde $r=2t$ esa columna vale $r-t$, pues los niveles mayores que $d\le t$ aparecen una sola vez y su máximo final es $K-1$.
Las demás suman a lo sumo $a+b+u=t$ por (4).
Así vale (1).
Coloque la de $Z$ al final.
Por §2 se usan a lo sumo $t$ columnas binarias adicionales.

Suponga $u=-1$.
Ambas clases después de reservar $D$ son no vacías y $1\le a\le d\le2$.
En realidad $d=a$.
Si $a=1$, entonces $b=t$ y el conjunto de $D$ se corta con el de $B$ en $d$ puntos, así que $d=1$.
Por construcción $b\ge2$.
Si fuera uno, $B$ sería una pareja marcada y $Z$ de color cero.
Se tendría $a=d=2$ y $t=2$, imposible por (2).

El máximo $b$ es único en su clase.
En efecto, si $b=t$, todos los otros conjuntos tienen tamaño a lo sumo uno.
Si $b=t-1$ otro conjunto tiene tamaño a lo sumo dos.
Una repetición exigiría $b=2$ y $t=3$, y ya $A,B,D$ usan los tres pares de $T$.

Separe ahora $D$ de $Z$ y reúnala con $A$.
No hay columnas nuevas por (4).
Deje las tres columnas en orden $B,A,Z$, con todas las especiales de cada clase en su columna y $Z$ sola.
La suma de sitios usados en las dos primeras es a lo sumo
$$
                 a+b+d+R+4t\le t+1+2+2t+4t\le 9t,
$$
pues $t\ge2$ y los sitios aportados por las parejas se cuentan aparte si hace falta.
En la columna de $A$ mueva una copia de $a-1$ al final, conservando el resto en orden.
Hay dos copias si $a=2$ por $D,A$ y abundan los ceros iniciales si $a=1$.
Hasta la penúltima fila todas las columnas son estados y las dos primeras empiezan con al menos $t$ ceros.
En ese tramo la columna de $B$ llega a lo sumo a $b-1$, por unicidad.
Junto con la columna de $A$ suma a lo sumo $t$.
La última columna vale $(r-t)^+$, lo que da (1) en esas $n-1$ filas.

El §2 en el tramo truncado pide a lo sumo $(n-2)-(K-2)=t$ columnas binarias.
Manténgalas al pasar a la fila final.
Los cambios en las tres especiales son $+1,-1,+1$, válidos en todos los prefijos.
La suma final de las especiales es $b+(a-1)+(K-1)=n-1$.
Por tanto no se usa ningún uno adicional al extender las binarias, que terminaban en cero.

## 6. Asignación de los colores

Para $m\le4$ se usa a lo sumo una columna de color uno aparte de la de $Z$ porque las especiales marcadas fuera de $Z$ ocupan a lo sumo $4t$ sitios.
Con $m\ge2$ alcanza.
Las columnas binarias adicionales pueden ser todas de color cero.

Para $m\ge5$ se usan a lo sumo $2+m/10$ columnas especiales de color uno.
En efecto se cuenta una por $Z$, una por la primera columna empacada del color y para cada nueva se usaron antes más de $n-3t\ge10t$ sitios, con a lo sumo $mt$ en total.
El cambio de $D$ en §5 no aumenta esta cuenta.
Así quedan al menos $m/3$ columnas de centro disponibles.

La cantidad $F$ de parejas ordinarias de ambos colores, es decir las rectas de tamaño dos, satisface
$$
      F\ge \binom n2-\binom K2-3\binom t2\ge t(K-t).
$$
En efecto las otras rectas tienen altura $h\ge2$ y $\binom{h+1}2\le3\binom h2$, de modo que basta (2).
Estas parejas piden justamente los unos de las columnas binarias adicionales, por el balance global de parejas.
A lo sumo $mt$ de ellos son marcados.
Si quedan disponibles al menos $t$ columnas de centro, basta §2.
Si no, el mismo lema permite asignar al color uno por lo menos la fracción $m/(3t)$ del total, eligiendo cualquier pedido entero hasta ahí.
Es suficiente porque $F\ge3t^2$.

En todos los casos complete con columnas nulas las de centro que sobren.
El criterio de §1 da la O-sucesión pura. $\square$

## 7. Controles

[Programa](control_huecos_binarios_y_recta_larga.py), [registro](huecos_binarios_y_recta_larga.log) y [revisión independiente](REVISION_HUECOS_BINARIOS_Y_RECTA_LARGA.md).
Se usó Python 3.12 sin dependencias adicionales.
Son comprobaciones ilustrativas de pruebas a mano.

- Se tomaron todas las ternas ordenadas de estados para $2\le n\le7$ que cumplen (1).
  Se verificaron los prefijos y la cota de ancho en 20.686 ternas, con igualdad de ancho en 1.133.
- Para $5\le n\le26$ se formaron tres máximas sobre un triángulo, con cero o un punto libre, omitiendo el caso de dos alturas uno.
  Se añadieron parejas admisibles en orden lexicográfico.
  Se controlaron 2.233 tablas con suma $n-1$, 759 con una bajada final y 1.771 con fusión de dos máximas.
- Para $n=13t$, con $1\le t\le13$ y $t=19,24,39,58$, se usaron 874 perfiles numéricos, contando repeticiones, sin requerir realización geométrica.
  Se verificaron el empaquetado, los histogramas por color, el número de columnas de color uno y todos los prefijos.
  Hubo 91 casos con lotes adicionales, 216 con bajada final y 158 con una columna binaria repartida.
