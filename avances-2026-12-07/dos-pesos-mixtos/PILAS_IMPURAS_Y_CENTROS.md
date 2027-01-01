# Pilas impuras con los centros colineales al final

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Una obstrucción

Fijemos un primo $q\ge17$ y los $2q$ puntos
$Q=(\mathbb Z/q)\times\{0,1\}$.
Tomemos una recta $T$ de $q$ centros disjunta de $Q$,
con un centro para cada residuo $h$.
Usaremos los emparejamientos reservados de
[Muchas cadenas](MUCHAS_CADENAS_DE_PAREJAS.md), §2.
En la fila de $h$ unimos $(a,e)$ con $(h-a,e)$ si $2a\ne h$.
En el residuo fijo unimos las dos copias.
Cada pareja con su centro da una terna.
Las únicas rectas largas son las de estas ternas y $T$.
Esto da una geometría de rango tres.
Los emparejamientos son perfectos, no comparten aristas
y no hay tres puntos colineales en $Q$.

**Proposición candidata PICEX1.** Hay pesos enteros positivos, todos distintos,
para los que no se puede comenzar con $Q$ y terminar con $T$
en el criterio de construcción de
[Secciones impuras](SECCIONES_IMPURAS.md), §§1–3.
Se admiten todos los órdenes dentro de ambas partes,
todas las elecciones de esquinas heredadas y todas las duraciones permitidas.

La obstrucción se refiere a insertar por un mismo eje,
con espesor igual al peso del punto insertado y con el balance por fila de esa nota.
El comienzo usa dos puntos de $Q$ y a continuación se insertan todos los demás puntos de $Q$.
No se excluyen otros órdenes entre partes, otros espesores ni otros certificados.
En particular no se obtiene un contraejemplo a Stanley.

### Dos propiedades de los emparejamientos

La unión de dos filas distintas sobre $Q$ es un ciclo hamiltoniano.
En efecto, en cada copia las reflexiones $a\mapsto h-a$ y $a\mapsto k-a$
generan por composición una traslación no nula, transitiva por primalidad.
Al quitar los lazos en los puntos fijos queda un camino que une esos dos puntos.
Las dos aristas entre copias cierran el ciclo.
Por tanto el único subconjunto propio de $Q$ que es unión de parejas
de dos filas distintas es el vacío.

Además, las sumas enteras de las primeras coordenadas de las parejas en la fila $h$
solo pueden ser $h,h+q$, usando representantes de cero a $q-1$.
Elijamos pesos de $Q$ para que las masas de parejas respeten el orden estricto de esas sumas.
Entonces en una sucesión de filas con las masas de todos los prefijos
de parejas no decrecientes a igual índice hay a lo sumo tres filas.
En efecto, las masas de las primeras parejas no decrecen, las de las últimas no crecen
y entre filas distintas no se repiten las sumas enteras citadas.
La suma de las primeras coordenadas en la primera pareja menos la correspondiente
en la última pareja crece estrictamente y solo vale $-q,0,q$.
Por inversión vale lo mismo para prefijos no crecientes.

## 2. Las escalas y las edades que sobreviven

Fijemos los enteros
$$
 U=100q^4,\quad K=2^{2q+2},\quad V=100q^2 K U,\quad
 W=4V,\quad C=(2q+1)V .
$$
Tomemos los pesos
$$
           w_{a,e}=C+U(Ka+2^{2a+e}),\qquad w_h=W+h .
$$
Las desviaciones sobre $C$ suman menos de $V/25$ en $Q$.
Sus sumas en subconjuntos distintos difieren en al menos $U$,
por la codificación en potencias de dos módulo $K$ tras dividir por $U$.
También se cumple la comparación de parejas del §1.
Los centros tienen masa total menor que $2C$.

### Regla de la pila

En una fila sea $M$ la masa de los puntos anteriores.
Ordenamos las esquinas $(x_j,y_j)$ por primera coordenada creciente
y segunda decreciente, con extremos auxiliares $(0,M),(M,0)$.
Las edades $\delta_j=M-x_j-y_j$ son no negativas.
Los huecos $u_j=M-x_{j-1}-y_j$ satisfacen
$$
 u_j>\max(\delta_{j-1},\delta_j),\qquad
 x_j-x_{j-1}=u_j-\delta_j,\qquad
 y_{j-1}-y_j=u_j-\delta_{j-1}.
$$
Las edades de los extremos son cero.
Una esquina de edad cero es nueva.
Una de edad positiva es heredada, con coordenadas idénticas a una esquina de la fila anterior.
Su edad es la suma de los espesores desde su nacimiento hasta la fila anterior incluida.
Toda esquina propia necesita en la fila siguiente una que la domine en ambas coordenadas.

Los huecos son las masas de los grupos reales de la contracción
y una copia de cada edad positiva, contando multiplicidades.
De aquí que cada fila cree tantas esquinas nuevas como grupos reales menos uno.
Nunca hay más de $9q^2$ esquinas en una fila, pues hay menos de $3q$ inserciones
y menos de $3q$ grupos por inserción.

### Últimas filas

Numeremos las filas de centros por su número $t$ de centros anteriores, de cero a $q-1$.
Sea $A_t$ la masa de esos $t$ centros y $L$ la masa de $Q$.
Entonces $M=L+A_t$.
Para $t>0$ los huecos reales son $A_t$ y las $q$ masas de parejas de la fila.
Hay exactamente $q$ esquinas nuevas.

Para $t\ge(q+1)/2$ toda edad positiva es la masa de un sufijo de centros anteriores.
En efecto, si la esquina nació antes de las filas de $T$,
su edad alcanza al menos
$$
                 C+tW\ \ge\ 2C+V .
$$
Supera así todos los huecos reales.
Esto es imposible porque una esquina de edad máxima necesita al lado
un hueco estrictamente mayor, que no puede proceder de las edades.

En las filas de este intervalo, cada coordenada $x$ de esquina se escribe
$$
                x = 2iC + r W + E(S) + \eta .                       \tag{1}
$$
Aquí $S$ es el conjunto de los puntos de las $i$ parejas que aparecen
en los huecos hasta la esquina, $E(S)$ es su desviación sobre $2iC$,
$r$ es entero y $|\eta|<U/4$.
En efecto, al sumar las diferencias de $x$ se usan las masas de esas parejas
y una suma con signos de a lo sumo $18q^2+2$ masas de conjuntos de centros.
Cada masa de centros se aparta del múltiplo correspondiente de $W$ en menos de $q^2$.
Por la misma razón existe la fórmula para $y$ leyendo al revés.

Si dos valores de (1) son iguales en estas filas, los subconjuntos $S$ coinciden.
Primero coinciden los términos $2iC+rW$ porque son múltiplos de $V$
y la diferencia de los restos es menor que $V$.
Después coinciden las desviaciones de $Q$, pues son múltiplos de $U$
y los errores $\eta$ difieren en menos de $U$.

En adelante usaremos solo las filas
$$
                        (q+3)/2\le t\le q-1 .                        \tag{2}
$$
Hay $(q-3)/2\ge7$ filas consecutivas.
Toda esquina heredada en ellas coincide con una de una fila
en la que ya vale (1).
Su subconjunto $S$ es unión de parejas de dos filas consecutivas.
Por el §1 ha de ser vacío o todo $Q$.

## 3. Estructura de una fila de (2)

Llamemos índice de una esquina a su número $i$ de parejas precedentes,
incluida la del hueco inmediatamente anterior si corresponde.
Los índices cero y $q$ son las dos fronteras, izquierda y derecha.
Las esquinas propias de índices $1,\ldots,q-1$ son interiores.
Todas las interiores son nuevas por el §2.
Cada uno de esos índices aparece al menos una vez.
Como hay $q$ esquinas nuevas, solo hay dos formas.

* **Simple.** Aparece una esquina por índice interior y una sola esquina nueva de frontera.
* **Doble.** Un índice interior aparece dos veces y todos los demás una.
  Todas las esquinas de frontera son heredadas.

Los huecos de parejas quedan consecutivos en una fila simple.
En una doble se intercala un solo hueco de centros entre dos parejas.
Llamamos huecos de centros tanto al de $A_t$ como a las copias de edades positivas.

### El orden de las edades

Leamos cada frontera desde su extremo exterior hacia las parejas.
Cada esquina de frontera recibe el hueco que acaba de recorrerse en esa lectura.
Es un hueco de centros, estrictamente mayor que su edad.
Cada hueco de centros se usa así una vez, salvo el intercalado en una fila doble.

Las edades de las esquinas de frontera se ordenan en una sola cadena estrictamente decreciente.
Primero, ninguna edad alcanza $A_t$.
Una frontera con esa edad necesitaría para recibirla un hueco de centros aún mayor,
imposible porque todos son sufijos de masa a lo sumo $A_t$.
Partamos entonces del hueco real $A_t$.
Si es intercalado, terminemos allí.
Si no, pasemos a la edad de la esquina receptora.
Si es cero, terminemos.
Si es positiva, sigamos por la copia de esa edad entre los huecos.
En caso de repeticiones fijemos una biyección de las apariciones.
Este recorrido cubre todo.
En efecto, desde cualquier hueco se puede retroceder a su origen,
si no es el de $A_t$.
Se encuentra la esquina correspondiente de esa edad y el hueco que la alcanza,
estrictamente mayor.
Retrocediendo se llega necesariamente al hueco inicial.
Por tanto no quedan repeticiones.
La única salida es la edad cero en la fila simple y el hueco intercalado en la doble.

En cada frontera, desde su extremo exterior, las edades crecen estrictamente.
En efecto, el hueco que recibe una esquina vale el término inmediatamente mayor
de la cadena respecto a la edad de esa esquina.
Además es estrictamente mayor que la edad de la esquina anterior en la misma frontera,
si existe, por la regla de huecos.
Así, entre las dos edades vecinas, la anterior es menor.
En particular, si una frontera tiene alguna heredada,
la más próxima a las parejas es heredada.

### Las alturas enteras de los prefijos

En una masa de centros llamaremos longitud al número de centros que intervienen.
El bloque $A_t$ tiene longitud $t$ y las edades son sufijos de esa lista.
Al leer una frontera, cada aumento de la coordenada correspondiente es
la diferencia entre un hueco de centros y la edad de la esquina que alcanza.
Como son sufijos anidados, el aumento es la masa de una parte no vacía
y su longitud es positiva.

Denotemos por $r_t$ la suma de esas longitudes en la frontera izquierda
y por $s_t$ la correspondiente a la derecha.
Una longitud de frontera es cero si y solo si esa frontera está vacía,
por la positividad de todas las diferencias.
Sea $d_t$ la longitud del hueco intercalado en la fila doble y cero en la simple.
El balance entre huecos y edades da
$$
                         r_t+s_t+d_t=t .                             \tag{3}
$$
En efecto, cada sufijo positivo de las edades se cancela una vez
con su copia entre los huecos.
De la cadena también se ve que las diferencias de sufijos usadas en ambas fronteras
son partes disjuntas del conjunto de centros anteriores,
disjuntas asimismo del hueco intercalado si lo hay.

Todas las esquinas interiores tienen en (1) $r=r_t$ hasta el hueco intercalado,
y $r=r_t+d_t$ después de él.
En la lectura inversa para $y$ se usa $t-r$.
Sus contribuciones de centros son masas de subconjuntos de los centros anteriores.
En las fronteras, $x$ por la izquierda e $y$ por la derecha son también
masas de subconjuntos de centros.
En particular están estrictamente por debajo de $2C$.

## 4. Qué puede cambiar entre filas

Una esquina interior solo puede ser dominada por otra interior del mismo índice $i$.
En efecto, usa al menos una pareja en cada coordenada, excluyendo ambas fronteras.
La contribución de centros y todas las desviaciones juntas pesan menos de $2C$,
pues $qW+q^2+V/25<2C$.
Por tanto bajar el índice pierde demasiado en $x$ y subirlo pierde demasiado en $y$.

Entre las esquinas interiores correspondientes el incremento de $x$ está
entre cero y el peso del centro de la fila anterior porque ambas son nuevas.
Sea $P_i$ la masa de las primeras $i$ parejas antiguas y $P'_i$ la de las nuevas.
Son distintas por el §1 y la codificación de subconjuntos.
En (1) solo son posibles los siguientes avances.
$$
 \begin{array}{c|c}
    P'_i>P_i & r'=r \\
    P'_i<P_i & r'=r+1 .
 \end{array}                                                        \tag{4}
$$
En efecto, la diferencia de prefijos tiene módulo entre $U$ y $V/25$,
mientras los errores totales de centros en la comparación son menores que $U/2$
y el peso del centro añadido difiere de $W$ en menos de $q$.

### Un índice doble solo puede aparecer al final

Si un índice es doble, (4) desplaza ambos valores de $r$ del mismo modo.
El índice debe seguir doble y $d_{t+1}=d_t$.
En ambas filas todas las esquinas de frontera son heredadas.
En una frontera no vacía, la esquina más próxima a las parejas
de la fila siguiente ya existía en la misma frontera de la anterior,
por la igualdad del subconjunto en (1).
Su coordenada exterior no puede superar el máximo anterior de esa frontera.
Por las escalas tampoco puede aumentar la longitud de esa frontera.
Si la frontera siguiente queda vacía, la longitud es cero.
Así $r_{t+1}\le r_t$ y $s_{t+1}\le s_t$.
Esto contradice (3) porque el total aumenta en uno.

### Filas simples consecutivas

Según (4), en cada transición simple a simple todas las masas de prefijos
interiores aumentan estrictamente o todas disminuyen estrictamente.
En el primer caso $r_t$ se mantiene y $s_t$ crece en uno.
En el segundo sucede al revés.

En el lado cuya longitud crece no puede quedar una esquina heredada.
Si la hubiera, la más próxima a las parejas sería heredada
por el orden de edades del §3 y la longitud no podría aumentar.
Así el lado que crece contiene únicamente la nueva esquina de frontera.
El otro lado está vacío o contiene solo heredadas.

Mientras las filas simples no tengan herencias, toda la longitud queda de un solo lado.
En transiciones entre ellas ese lado no puede cambiar.
Si en una transición la fila resultante tiene herencias, ambos lados
quedan con longitud positiva, y en las transiciones simples posteriores
no se puede volver a una fila sin herencias, pues ninguna longitud disminuye.

Tampoco puede cambiar entonces el lado que crece.
Supongamos que después de crecer un lado hasta la fila $t$, le toca crecer al opuesto.
El primero, que tenía solo su esquina nueva, debe conservarla por herencia
en la fila $t+1$, pues su longitud no se anula y toda esquina suya es heredada.
No puede conservar otra porque no tenía más.
El lado opuesto solo tiene la esquina nueva.
Así en $t+1$ hay una única heredada y su edad tiene longitud uno.
Debe recibir el hueco $A_{t+1}$ porque la copia de su propia edad es insuficiente.
Su lado tiene entonces longitud $t+1-1=t$.
Pero en la fila $t$ ese lado tenía longitud menor que $t$,
pues el opuesto ya era no vacío.
Esto es una contradicción.

En consecuencia las transiciones entre filas simples cambian de sentido a lo sumo una vez.
El argumento permite cualquier estado inicial en (2).
Tras la primera transición, o bien todas las longitudes están en un solo lado
o bien el lado que creció es el único con una esquina nueva de frontera
y ambos tienen longitud positiva.

Hay entonces a lo sumo dos tramos de monotonía de prefijos.
Cada tramo incluye a lo sumo tres filas por el §1,
y si hay dos tramos comparten una fila.
En total hay a lo sumo cinco filas simples y a lo sumo una doble final.
Las siete o más filas de (2) hacen esto imposible.
Se demuestra PICEX1. $\square$

## 5. Controles auxiliares

El [programa](pilas_impuras_y_centros_v2.py) requiere Python 3.10 o posterior
con aserciones activas.
Véase el [registro](pilas_impuras_y_centros_v2.log).

~~~sh
python3 -B pilas_impuras_y_centros_v2.py
~~~

Para $q=17,19,23,29,31,47,71,97$ se verificaron las comparaciones de masas
y las separaciones de escalas.
Las 9653 uniones de dos emparejamientos fueron ciclos hamiltonianos.

Para $1\le t\le7$ enumeré configuraciones de fronteras de los dos tipos del §3.
Permití hasta $t+2$ edades positivas, inicialmente con repeticiones.
Antes de ordenar las fronteras eliminé los multiconjuntos que ni siquiera permiten
asignar a cada edad un hueco de centros mayor.
Esto se comprueba ordenando ambos multiconjuntos de menor a mayor
y adjuntando una edad cero para el hueco sobrante.
Para cada orden y separación en dos fronteras ensayé la colocación de huecos
y las restricciones locales de ambas edades vecinas.
Hubo 3279 configuraciones.
Se verificó en todas (3) y el orden de edades por frontera.

Como control geométrico local usé dos parejas sintéticas, de masa 10 000 cada una,
variando la primera en $100$ o $-100$ y la segunda en sentido opuesto.
Los espesores sucesivos fueron $500,501,\ldots,506$.
Con esta única posición interior se puede ensayar el comportamiento de un índice
para los dos sentidos de cambio de masa, incluida su posible duplicación.
Se reconstruyeron las esquinas por diferencias de huecos y edades.
Se probaron 3 587 220 transiciones comparando la coincidencia de heredadas
y la dominación de todas las esquinas.
De las 1708 aceptadas, 1456 entraron en una configuración doble
y ninguna salió de una doble.
Se mantuvo la regla de avance (4) entre filas simples
y se comprobó por recorridos que el sentido cambia a lo sumo una vez.
Este último ensayo es una prueba local de las reglas del §4.
No construye pilas enteras de los emparejamientos del §1.
