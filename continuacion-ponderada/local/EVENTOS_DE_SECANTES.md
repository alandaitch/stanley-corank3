# Múltiples anclas compartidas y pesos completamente libres

Los exteriores a $L$ están en posición general.
Una secante privada dispone de bloque propio, real o virtual.
Las demás secantes se agrupan según su ancla compartida.
Cada grupo de aristas es un emparejamiento, porque dos secantes incidentes no comparten ancla.

**Teorema.** Supongamos que todas las aristas no privadas, tomadas juntas, forman un emparejamiento.
Entonces el vector $h$ admite realización pura para todos los pesos positivos independientes.
Se permiten arbitrariamente muchas anclas compartidas y arbitrariamente muchas secantes por ancla.

Más generalmente, ordenemos los exteriores por peso no creciente.
Orientemos cada arista desde el primer extremo hacia el segundo.
Alcanza que cada vértice tenga grado entrante y saliente a lo sumo uno entre las aristas no privadas.
Esta extensión admite uniones de caminos dirigidos crecientes.
También se permite elegir libremente el primer centro antes de ordenar los demás por peso.
En efecto, el peso del primer centro nunca interviene en las ventanas.

## Crecer por columnas

Para un conjunto $E$ de aristas definimos
$$d_i^k(E)=\#\{j:i<j\le k,\ (i,j)\in E\}.$$
Llamamos admisible a $E$ cuando las diferencias $d_i^k-d_{i+1}^k$ valen cero o uno para $i<k$.
Para $i\ge k$ ambos grados son cero.
Esta condición en cada prefijo de bloques implica todas las ventanas de los pesos.
La demostración suma los indicadores de los umbrales con coeficientes no negativos.

Todo conjunto admisible $E$ puede activarse desde vacío mediante aristas individuales.
Procesemos las columnas de extremo derecho $k$ en orden creciente.
El perfil $d_i^{k-1}(E)$ y el perfil $d_i^k(E)$ son admisibles.
El segundo suma cero o uno en cada fila respecto del primero.
Podemos efectuar esos aumentos por altura creciente y, dentro de ella, por índice creciente.
La fila anterior ya alcanza la nueva altura y la posterior alcanza la altura anterior.
Así el perfil continúa admisible durante cada paso.
Los umbrales menores que $k$ permanecen fijos.
Los umbrales mayores tienen el perfil actual, pues sus columnas siguen vacías.

El complemento de $E$ también es admisible.
El grafo completo tiene diferencia exactamente uno entre las filas $i,i+1$ para $i<k$.
Por tanto el orden inverso de un crecimiento del complemento permite completar desde $E$.

## Caso de una sola ancla múltiple

Sea $S$ el emparejamiento de esa ancla.
Para cada $(v,k)\in S$, coloquemos en $H$ todas las $(i,k)$ con $i<v$.
Las demás aristas quedan fuera de $H$.
En cada umbral, la diferencia $d_i^k(H)-d_{i+1}^k(H)$ cuenta las aristas que inician en $i+1$.
Aquí sólo se cuentan aristas de $S$ cuyo extremo derecho no supera $k$.
Para $H\cup S$, la misma diferencia cuenta las que inician en $i$.
Ambas cantidades son cero o uno.
Crecemos individualmente hasta $H$, activamos $S$ y completamos mediante el complemento.
Esto demuestra directamente la afirmación para una ancla múltiple.

## Bloques múltiples consecutivos

Denotemos los bloques no privados por $S_1,\ldots,S_b$, en cualquier orden.
Construiremos un grafo privado $H$ tal que
$$H,\ H\cup S_1,\ \ldots,\ H\cup S_1\cup\cdots\cup S_b$$
sean todos admisibles.
El crecimiento inicial y final por aristas privadas demostrará el teorema.

Para un umbral $k$, sea $m_i^t=d_i^k(S_1\cup\cdots\cup S_t)$, incluyendo $t=0$.
Definimos el intervalo entero
$$
I_i(k)=\left[-\min_t(m_i^t-m_{i+1}^t),\ 1-\max_t(m_i^t-m_{i+1}^t)\right].
$$
La diferencia privada $d_i^k(H)-d_{i+1}^k(H)$ debe pertenecer a ese intervalo.
Para grado saliente a lo sumo uno, cada $m_i^t$ pasa de cero a uno como máximo una vez.
La diferencia de dos indicadores de este tipo nunca toma ambos valores $-1$ y $1$.
Luego $I_i(k)$ siempre es no vacío.

Construimos $H$ columna a columna.
En una columna sin arista no privada, omitimos todas sus aristas.
Las antiguas condiciones quedan intactas y el nuevo borde admite diferencia cero.
En otra columna $k$ existe una sola arista no privada $(v,k)$, por la cota del grado entrante.
Su incorporación a los $m_i^t$ sólo aumenta $m_v^t$, en una unidad para ciertos $t$.
El intervalo para $v-1$, si existe, desplaza cada extremo hacia arriba en cero o uno.
El de $v$ desplaza cada extremo hacia abajo en cero o uno.
Los otros intervalos antiguos permanecen idénticos.

Podemos incluir en $H$ todas las $(i,k)$ con $i<v$, o ninguna.
La primera elección incrementa en uno la diferencia de la fila $v-1$.
Podemos elegirla exactamente cuando la antigua diferencia quedó bajo el nuevo mínimo.
Así se satisface $I_{v-1}(k)$ por su no vacuidad.
Cuando $v=0$ omitimos este paso.

Independientemente, podemos incluir todas las $(i,k)$ con $v<i<k$, o ninguna.
Esto reduce en uno la diferencia en la fila $v$, si $v<k-1$.
Elegimos la reducción exactamente cuando la antigua diferencia supera el nuevo máximo.
Las diferencias internas de ambos segmentos permanecen fijas.
En el borde $k-1$, el último segmento puede dejar cero o uno.
Si $v<k-1$, ninguna arista no privada de este umbral sale de $k-1$.
El borde admite entonces ambos valores.
Si $v=k-1$, dejamos fuera $(v,k)$ y obtenemos cero, válido antes y después del evento.
Esto completa la inducción por umbrales.

Por construcción, $H$ no contiene aristas de los bloques no privados.
Todas sus uniones parciales con esos bloques son admisibles.
El lema inicial permite ordenar las aristas privadas restantes.
Las ventanas aseguran la pila en todo el cono de pesos y concluyen la demostración. ∎

**Más ramificación.** La misma prueba necesita grado entrante a lo sumo uno.
Puede omitirse la cota del grado saliente si todos los $I_i(k)$ son no vacíos.
Esta última condición depende del orden elegido para los bloques compartidos.
Su verificación sólo usa conteos enteros.

## Criterio de factibilidad para un grafo arbitrario

Fijemos los órdenes de centros y bloques compartidos.
Los centros deben seguir el orden de pesos, salvo posiblemente el primero.
Exijamos que todos los bloques compartidos aparezcan consecutivamente.
Esto aún permite aristas privadas antes y después.

Buscamos enteros $h_i^k=d_i^k(H)$.
Las condiciones son las siguientes.

1. $h_i^k=0$ para $k\le i$.
2. $0\le h_i^k-h_i^{k-1}\le1$ para aristas privadas $(i,k)$.
3. $h_i^k=h_i^{k-1}$ para aristas no privadas.
4. $h_i^k-h_{i+1}^k\in I_i(k)$.

Toda lista buscada proporciona estas variables usando su prefijo privado $H$.
Recíprocamente sus incrementos indican las aristas de $H$.
La última condición garantiza admisibilidad en todos los estados intermedios.
El crecimiento y el complemento recuperan la lista completa.
Todas las condiciones son restricciones de diferencias con términos independientes enteros.
Un algoritmo de caminos mínimos decide la factibilidad y devuelve un $H$ entero.
Esto proporciona un criterio exacto para el bloque consecutivo y los órdenes prescritos.

**Orden de los centros.** En posición general, la libertad de elegir el primer centro es la única adicional.
La afirmación se refiere al método de prefijos comunes en todo el cono de pesos.
Sean $x,t$ centros consecutivos y sea $y$ posterior a $t$.
Si $y$ precediera a $t$ en el orden de pesos, tomemos los umbrales inmediatamente alrededor de $y$.
Para ambos, la diferencia entre las dos filas debe dar cero, pues todavía falta $t$.
Por sustracción, las aristas $xy,ty$ deberían activarse simultáneamente en cada prefijo.
Sus rectas son distintas por posición general y ambas contienen $y$.
No pueden compartir ancla sobre $L$.
Esta contradicción demuestra que después del primer centro todos deben ir por peso decreciente.
Para empates puede emplearse un desempate fijo al exigir validez en todo el cono cerrado.

**Controles.** anclas_por_columnas.py comprueba emparejamientos arbitrarios con una ancla.
eventos_forestales.py construye y revisa todas las desigualdades en 198 casos, hasta 40 exteriores.
matching_intervalos.py implementa el criterio de caminos mínimos.
Verificó las 315 maneras de dividir cuatro parejas disjuntas entre dos anclas dobles sobre ocho puntos.
