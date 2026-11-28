# Insertar secantes privadas entre los bloques ya ordenados

Los exteriores a $L$ están en posición general y todos los pesos son positivos e independientes.
Un bloque contiene las aristas cuyas secantes llegan a la misma ancla.
Cada secante sin ancla posee su bloque privado virtual.

Ordenemos los exteriores por peso no creciente, excepto un primer centro elegido libremente.
Ningún corte ni ventana depende del peso de ese primer centro.
Al incorporar el vértice $k$, numerado desde cero, consideramos sus aristas $(i,k)$ con $i<k$.
Una de ellas tiene una **cita** si su bloque ya contenía alguna arista de vértices anteriores.

**Teorema.** Si cada vértice nuevo tiene a lo sumo una cita, existe una pila para todos los pesos del cono.
Un vértice puede iniciar tantas anclas compartidas como permita la incidencia.
Una ancla iniciada en un paso puede reunir arbitrariamente muchas aristas en pasos posteriores.

**Corolario.** Supongamos que todos los encuentros de secantes no privadas ocurren en un único exterior $z$.
Precisamente, todo otro exterior pertenece a lo sumo a una secante cuyo bloque no es privado.
Entonces hay una realización pura para cualquier asignación de pesos.
En efecto, elegimos $z$ primero y ordenamos los demás por peso.
Cada columna posterior contiene a lo sumo una arista no privada.

En particular, dos anclas pueden tener tamaños arbitrarios y un único extremo común entre todos sus pares.
Los pares dentro de cada bloque siguen siendo disjuntos.

## Extensión de una palabra fija

Use el perfil por umbrales $d_i^r$ de EVENTOS_DE_SECANTES.md.
Supongamos que ya existe una lista válida sobre los vértices anteriores a $k$.
Al extenderla, ningún umbral anterior a $k$ cambia.
Para el umbral $k$, cada nueva arista $(i,k)$ activa un incremento de uno en la fila $i$.
El perfil admisible requiere diferencias consecutivas de cero o uno.

Sin cita, dejamos la vieja lista y añadimos las nuevas aristas al final.
Usamos orden decreciente de $i$.
El perfil viejo completo tenía diferencias uno entre sus filas.
Éstas pueden bajar temporalmente a cero dentro de la columna nueva.
La nueva fila final tiene valor cero.

Con una cita $(v,k)$, sea $B$ el bloque anterior que la recibe.
Sean $a$ y $b$ los perfiles de grados viejos inmediatamente antes y después de $B$.
Alargamos ambos con un cero final para la fila $k$.
También la fila $k-1$ de ambos es cero.

Justo antes de $B$, activaremos las filas indicadas por un vector binario $z$.
Buscamos $z_i=L_0$ para $i<v$ y $z_i=R_0$ para $v<i<k$.
Fijamos $z_v=z_k=0$.
Los perfiles inmediatamente anterior y posterior serán $a+z$ y $b+z+e_v$.

Para una fila $j$, abreviemos $\Delta a_j=a_j-a_{j+1}$, y análogamente para $b$.
Si $v>0$, en la fila $v-1$ el primer perfil exige $L_0=0$ cuando $\Delta a_{v-1}=1$.
El segundo exige $L_0=1$ cuando $\Delta b_{v-1}=0$.
Ambas exigencias nunca chocan.
En efecto, $B$ no contiene ninguna otra arista incidente a $v$, porque sus pares son disjuntos.
Luego la fila $v$ no crece dentro del bloque viejo y $\Delta b_{v-1}\ge\Delta a_{v-1}$.

Si $v<k-1$, la fila $v$ del primer perfil exige $R_0=0$ cuando $\Delta a_v=0$.
El segundo exige $R_0=1$ cuando $\Delta b_v=1$.
Otra vez no hay conflicto, pues $\Delta b_v\le\Delta a_v$.
Los vecinos interiores de las dos bandas conservan sus diferencias.
En el borde final, la fila $k-1$ recibe cero o uno y la fila $k$ permanece vacía.
Si $v=k-1$, dicha fila pasa directamente de cero a uno en $B$.
Por tanto podemos elegir $L_0,R_0$ asegurando ambos perfiles admisibles.

Antes de $B$ pasamos desde $a$ hasta $a+z$ por aumentos individuales.
Cada aumento activa una sola arista nueva, distinta de la cita.
Ordenamos los aumentos por altura de destino creciente y, en empates, por fila creciente.
Esto conserva la admisibilidad, por el lema de interpolación de COINCIDENCIAS_HOMOGENEAS.md.
Después de $B$ completamos hasta $b+(1,\ldots,1,0)$ por el mismo procedimiento.
Durante las demás posiciones posteriores crecen todas las filas viejas en la misma unidad.
Así no cambia ninguna diferencia interior.
El borde final permanece admisible.
Las aristas añadidas en la columna tienen bloques distintos porque comparten $k$.
Pueden entonces ocupar exactamente sus nuevas posiciones, salvo la cita, ya incorporada a $B$.
Esto prueba por inducción el teorema. ∎

## Cualquier número de citas para una palabra fija

Hay un criterio exacto que conserva el orden de la palabra anterior.
Para cada instante previo o posterior a un bloque viejo, usamos un bit $z_i$ por arista $(i,k)$.
El bit indica si tal arista ya fue activada.
Necesitamos las siguientes condiciones.

1. Cada bit es no decreciente en la sucesión de instantes.
2. Antes y después de un bloque sin su cita, el bit mantiene igual valor.
3. Cada cita tiene bit cero inmediatamente antes y uno inmediatamente después de su bloque.
4. Si la diferencia antigua en dos filas vecinas es cero, exigimos $z_i\ge z_{i+1}$.
5. Si la diferencia antigua vale uno, exigimos $z_i\le z_{i+1}$.

Las dos últimas reglas expresan exactamente la admisibilidad del perfil enriquecido.
La nueva fila final queda fija en cero y su borde acepta ambos valores.

Cada desigualdad o igualdad se traduce en implicaciones entre bits.
Partimos de los bits forzados a uno y recorremos las implicaciones.
Existe una extensión exactamente cuando este recorrido evita los bits forzados a cero.
En ese caso asignamos uno sólo a los bits alcanzados.
La asignación respeta todas las implicaciones y las condiciones de las citas.

Entre dos bloques consecutivos, las nuevas filas activadas se interpolan por altura y después por índice.
Aquí el perfil viejo permanece fijo.
Antes del primer bloque partimos del perfil nulo, y después del último completamos todas las aristas.
Las citas se insertan en sus bloques forzados.
Esta reconstrucción prueba suficiencia; toda extensión efectiva proporciona los bits necesarios.
El recorrido es polinómico en la longitud de la palabra y la cantidad de filas.

**Controles.** una_cita_por_columna.py reconstruyó 156 espacios y verificó todas las desigualdades por umbrales.
refina_columna.py cotejó su decisión con todas las intercalaciones en 140 casos.
Encontró 76 extensiones y 64 fallos para las palabras concretas ensayadas.
Rechazar una palabra de partida deja abiertas otras palabras.
