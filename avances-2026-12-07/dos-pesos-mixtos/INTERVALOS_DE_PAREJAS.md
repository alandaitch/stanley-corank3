# Intervalos de parejas y elección simultánea por 2-SAT

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Situación y datos

Sea $Q$ un conjunto inicial de $n\ge3$ puntos de pesos enteros positivos.
Elija una palabra de referencia que liste sus puntos en cualquier orden.
Las posiciones son $0,\ldots,n-1$ y las fronteras $0,\ldots,n$.
Escribimos $I=[l,h)$ para las posiciones entre las fronteras $l<h$.
El interior de $I$ entre fronteras significa $l<g<h$.

Tras $Q$ insertamos centros $1,\ldots,m$ en ese orden, con $m\ge1$.
Sus pesos enteros positivos son $b_i$.
Para $i<m$ pedimos $b_i\ge B$, el mayor peso de $Q$.
El último peso es libre.
En la geometría simple de rango tres solo se admiten ternas como rectas largas.
Cada terna contiene un centro y dos puntos de $Q$.
Por tanto la fila del centro $i$ lleva un emparejamiento de $Q$.
Los centros anteriores aparecen sueltos.

Elija una familia de rectángulos $I\times[r,s]$ de posiciones y filas de centros.
El intervalo $I$ está activo en las filas $r,\ldots,s$ de su rectángulo.
Pedimos lo siguiente.

- Cada pareja está dentro de un intervalo activo en su fila.
- Si dos intervalos comparten posiciones, entre sus tramos temporales queda alguna fila de separación.
  Es decir, $s+1<r'$ o $s'+1<r$.
- Para $s-r\ge2$ admitimos a lo sumo dos pesos distintos en $I$.
  Para una o dos filas los pesos son libres.

**Teorema candidato.**
Si se satisface la fórmula del §3, hay certificado de Stanley para el dual ponderado.
Se respeta el orden de centros prescrito.
No se acotan los pesos distintos del conjunto total ni las cantidades de parejas.
El argumento es a mano.

## 2. Palabras locales

Un corte es una suma parcial de masas de rayos, incluyendo cero y total.
Las listas internas de un rectángulo usan los rayos reales de cada fila en $I$.
Una transición interna lleva signo $+$ si cada corte anterior alcanza uno nuevo hacia adelante.
La distancia permitida es $[0,b_i]$ en el paso $i\to i+1$.
Para $-$ se exige la comparación hacia atrás, con diferencias en $[-b_i,0]$.
Invertir simultáneamente todas las listas del rectángulo invierte sus signos.

Asignamos signos de la siguiente manera antes de elegir las inversiones.

1. En una fila ordene arbitrariamente los rayos.
2. En dos filas puede usarse $+$ por [Filas sueltas](FILAS_SUELTAS.md), §2, Lema 3.
   Es la versión sin letra nueva dentro de $I$.
3. Con dos pesos, use [Exteriores con pesos propios](EXTERIORES_PESOS.md), §§2–3.
   Sean $u_i$ las cantidades de parejas mixtas en el intervalo.
   Use $+$ si $u_{i+1}<u_i$ y $-$ si $u_{i+1}>u_i$.
   Para un empate valen ambos signos.
   En efecto, los paquetes de esa referencia conservan entonces su estado.
   Cada pareja pura recién cerrada alcanza su extremo izquierdo y el derecho.
   Las parejas mixtas se mantienen.
   Se asignan los nombres reales por sus pesos en cada fila independientemente.
4. Con peso único, cada extremo de pareja dista una letra del corte omitido.
   Por tanto siempre se admiten ambos signos.

También pueden usarse listas con signos verificados directamente.
Cuando se permiten ambos signos no se impone condición para esa transición.
Si solo usamos uno, lo llamamos demanda.

## 3. Colocación de los centros

Un centro $i<m$ entra como letra en la fila siguiente.
Elegiremos su frontera $g_i$ en la palabra de referencia.
Se permite que una frontera aloje varios centros.
Un centro insertado a la derecha de $I$ deja fijas las coordenadas de $I$.
Uno a la izquierda las aumenta en $b_i$.
Por tanto $+$ pide $g_i\ge h$ y $-$ pide $g_i\le l$.

Para poder preparar intervalos nuevos permitimos mover algunos centros.
Ponga
$$
 k_i=\max\big(\{i\}\cup\{j+1:i<j<m,\ b_j<b_i\}\big).
$$
Durante la transición $j\to j+1$ podrá moverse el centro $i$ si $j\ge k_i$.
En ese caso $b_i\le b_j$.
La elección de este horizonte se debe a la revisión independiente.

Sea $G_i$ el conjunto de fronteras fuera del interior de los intervalos activos en
$$
                    i+1,\ldots,\min(m,k_i+1).
$$
El centro permanece en su frontera elegida hasta poder moverse.
En la fila $k_i+1$, si existe, puede desplazarse para preparar la siguiente.
El requisito para los intervalos activos en $k_i+1$ sigue siendo necesario en esta regla.
Dichos intervalos estaban preparados o activos en $k_i$.
Con pesos no decrecientes hasta el penúltimo centro solo se evita la fila $i+1$.

**Fórmula.**
Cada rectángulo tiene una variable binaria que decide si se invierten todas sus palabras.
En la transición $i\to i+1$ tome dos demandas de rectángulos que continúan.
Para cada elección de sus inversiones que produzca $+$ en $I$ y $-$ en $J$,
prohíba esa elección si
$$
                 G_i\cap[h_I,l_J]=\varnothing .
$$
Se consideran ambos órdenes de cada par.
Cada prohibición es una cláusula de dos literales.

Estas cláusulas deciden exactamente la compatibilidad de las demandas con $g_i\in G_i$.
En efecto, se toma la mayor cota inferior y la menor superior en cada paso.
Si ambas existen, su compatibilidad fue comprobada por la cláusula correspondiente.
Si falta alguna, sirven los extremos $0,n$ según corresponda.
Así se pueden escoger simultáneamente las inversiones y todas las fronteras.
La prueba booleana es suficiente para la construcción.
Su fracaso no descarta otras elecciones de palabras.

## 4. Preparaciones y ventanas

Fijada una solución, formaremos las filas en orden.
En cada fila se conservan las posiciones de referencia salvo las operaciones siguientes.

- En cada intervalo activo ponga la lista elegida para su rectángulo.
- Si $I\times[r,s]$ empieza en $r>1$, prepare $I$ en la fila $r-1$.
  Escriba allí su primera lista expandiendo cada pareja en dos letras sueltas.
  Los intervalos preparados son disjuntos entre sí y de los activos de esa fila.
- Las demás letras de $Q$ van sueltas en el orden de referencia.

Al pasar a la fila $j+1$ agregue el centro $j$ en $g_j$, entre posiciones originales.
Al cambiar de listas se usa siempre la referencia, incluso tras terminar un rectángulo.
Respete el orden relativo previo de los centros de cada frontera.
Si en esa fila se prepara $I$, saque los centros del interior de $I$.
Muévalos al borde izquierdo, inmediatamente después de los centros que ya estaban en ese borde.
No se cruza ningún centro externo a la región movida.

**Disponibilidad de los movimientos.**
En una preparación para $r$ se llega a la fila $r-1$.
Todo centro $i$ que deba moverse allí cumple $k_i\le r-2$.
En efecto, si $k_i>r-2$ no habría podido moverse antes.
Además $r\le k_i+1$, por lo que $G_i$ habría prohibido su posición.
En una preparación dentro de la primera fila no hay centros anteriores.
Por inducción ningún intervalo activo tiene centros en su interior.
Al empezar ya estaba preparado, y durante su actividad las inserciones interiores están prohibidas.
Los desplazamientos para preparar otros intervalos tampoco lo invaden.

**Verificación de cada paso.**
Todo corte viejo $x$ debe alcanzar uno nuevo en $[x,x+b_j]$.
Si falla, esa ventana queda estrictamente dentro de un hueco nuevo.
Una letra de $Q$ o un centro movido no pueden dar ese hueco.
Tampoco puede darlo el propio centro $j$.
Un centro antiguo inmóvil conserva su posición en masa o avanza en $b_j$.
En efecto las permutaciones y movimientos anteriores no atraviesan su letra.
Una ventana fallida allí obligaría a que $x$ estuviera dentro de esa antigua letra.

Queda un hueco en un intervalo activo nuevo de masa total $W$.
Su origen antiguo $A$ estaba definido por actividad o preparación.
Su origen nuevo es $A'=A$ o $A'=A+b_j$.
Las operaciones fuera del intervalo no cambian su origen salvo por insertar $j$.
El supuesto fallo implicaría
$$
                A'\ < x\le x+b_j<A'+W .
$$
Por tanto $A<x<A+W$ y el corte antiguo pertenece a la palabra correspondiente.
Si el rectángulo continúa, el signo elegido da la ventana requerida.
Si empieza, la palabra preparada sirve con cualquiera de los signos.
Al cerrar una pareja se pierde solo su corte central.
Cada lado de ese corte tiene masa a lo sumo $B\le b_j$.
Esto excluye el fallo.

**Entrada inicial y serie.**
Inserte los puntos de $Q$ por peso no decreciente.
Esto no determina el orden de las sueltas dentro de cada fila.
En la última fila de $Q$ prepare la primera fila de centros.
Expanda todas sus parejas.
Omita el último punto de $Q$, de peso $B$.
Esta preparación proviene de la revisión independiente.
Las filas anteriores de $Q$ solo tienen sueltas y las ventanas son automáticas.
Antes del lugar omitido, cada corte alcanza el extremo derecho de su pareja.
Después, avanza en $B$ y puede retroceder hasta el extremo izquierdo.
Donde se inserta la letra sirven las mismas reglas.
Es el argumento de [Rachas intercaladas](RACHAS_INTERCALADAS.md), §4.

Todas las filas usan exactamente los rayos reales.
Todo corte interior antiguo alcanza un corte interior nuevo porque la masa aumenta en $b_j$.
Para las filas de $Q$ se usa el peso del centro correspondiente.
Se cumplen así las reglas de [Puente con herencia](PUENTE_CON_HERENCIA.md), §2, sin edades positivas.
Esto prueba el teorema. $\square$

## 5. Consecuencias y ejemplo

Si en cada paso hay a lo sumo una demanda, no se necesita resolver cláusulas.
También basta que cada rectángulo pueda orientarse con todas sus demandas positivas.
En este caso siempre se puede insertar en la frontera final.
Con dos pesos por rectángulo sirve, por ejemplo, la monotonía local de $u_i$.
Se permiten sentidos de monotonía distintos en rectángulos diferentes.

Para un ejemplo numere $Q$ desde cero con pesos $(8,8,5,5,9,9,6)$.
Tome cinco centros de pesos no decrecientes, todos al menos nueve.
Los emparejamientos por fila son
$$
          02\mid13\mid46,\qquad03\mid45,\qquad01\mid23\mid56,
          \qquad\varnothing,\qquad14 .
$$
En las tres primeras filas use $[0,4)$ y $[4,7)$.
En la última use $[0,7)$.
Las cantidades mixtas son $(2,1,0)$ y $(1,0,1)$ en los dos primeros rectángulos.
Las demandas sin invertir son $+,+$ y $+,-$ en las dos transiciones.
En el primer paso se puede usar la frontera final.
En el segundo use la frontera cuatro.
La preparación de la fila cuarta libera esa frontera para el rectángulo final.

Si se prohibieran todas las fronteras interiores de cualquier rectángulo futuro, quedarían solo los extremos.
Haría falta que los dos signos coincidieran en cada transición.
El primero de los rectángulos pide signos iguales y el segundo pide signos distintos.
Ninguna inversión lo resuelve.
Esta diferencia se refiere únicamente a las demandas elegidas.

## 6. Comprobaciones auxiliares

El [programa](control_intervalos_de_parejas.py) requiere Python 3.10 o posterior con aserciones habilitadas.
El [registro](intervalos_de_parejas.log) es una verificación de ejemplos.

Se tomaron de uno a tres intervalos contiguos y tres transiciones.
Cada demanda podía ser positiva, negativa o ausente.
Cada frontera interna podía estar disponible o no.
Se compararon las cláusulas con la enumeración directa de fronteras para cada orientación.
Las elecciones admisibles se intersectaron sobre las tres transiciones.
Se obtuvieron 1.265.571 sistemas y 1.047.267 compatibles.
Son datos formales sin restricciones geométricas.

En el §5 se variaron los primeros cuatro pesos independientemente entre nueve y doce.
Se dio peso uno al último centro.
Se usaron las inversiones de los dos rectángulos iniciales.
Los tres primeros pasos probaron las fronteras disponibles entre cero, cuatro y siete.
En el último se probaron ambos extremos.
Para 170 de las 256 elecciones de pesos se obtuvo alguna solución.
Se reconstruyeron las filas y se verificaron las ventanas en 1280 pilas completas.
En 110 el primer centro pudo moverse después de quedar fijo temporalmente.
