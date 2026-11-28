# Una clase arbitraria sobre un núcleo con rectas de peso hasta cuatro

Sea $N$ una matroide de rango tres, sin lazos.
Sea $p$ una clase paralela de peso arbitrario $A\ge1$.
Supongamos que $Q=N-p$ tiene rango tres.
Exigimos que cada recta de $Q$ tenga peso total hasta cuatro.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura.

Las clases de $Q$ pueden tener pesos distintos.
La incidencia de las rectas que pasan por $p$ admite cualquier partición compatible.

## Núcleo con pesos uno o dos

Usamos las notaciones de RECTAS_PESO_CUATRO.
En particular, $W$ es el peso de $Q$, $d=W-3$ y $e=W\bmod2$.
Eliminamos $u$ monomios de grado $d-1$.
Además eliminamos sus $3u$ múltiplos y otros $v$ monomios de grado $d$.
Aquí $u,v$ cuentan las rectas de $Q$ con pesos cuatro y tres.

Sea $G$ la partición exterior en las rectas por $p$.
Un grupo con dos puntos distintos es una recta de la eliminación $Q$.
Cada parte de $G$ pesa hasta cuatro.
Las partes de pesos tres y cuatro contienen al menos dos puntos distintos.
Sus cantidades son, respectivamente, hasta $v$ y hasta $u$.

Ordenemos primero todas las partes de peso cuatro.
Para la escalera $E$ de esta partición, consideremos los cortes internos.
Un punto $(x,y)$ queda fuera cuando $[y+1,W-x-1]$ carece de cortes.
Ese intervalo está dentro de $[1,W-1]$ al estudiar grados hasta $d$.
Para $x+y\le d-2$ tiene al menos cuatro enteros. Siempre contiene un corte.

En grado $d-1$, el intervalo tiene tres enteros.
Falta un punto por cada parte de peso cuatro.
Si la parte comienza después del prefijo $b$, sus exponentes son $(d-1-b,b)$.
Como esas partes van primero, sus prefijos son $0,4,8,\ldots$.
Por tanto todos esos incumplimientos exigen huecos inferiores en paridad $(e,0,0)$.
Elegimos esa paridad para los huecos inferiores e incluimos todos los exigidos.
El argumento de cupo se conserva permutando ejes.

En grado $d$, el intervalo tiene dos enteros.
Cada parte de peso cuatro exige dos huecos en el plano.
Son los dos múltiplos horizontales del hueco inferior correspondiente. Ya están cubiertos.
Cada parte de peso tres exige solamente $(d-b,b)$ en ese plano.
Estos últimos puntos tienen una de las dos paridades horizontales del grado $d$.
Ambas se alcanzan desde $(e,0,0)$, multiplicando por la primera o segunda variable.
Si $e=0$, las dos tienen cupo $L$ cada una.
Si $e=1$, sus cupos son $L+m$ y $L$, en la notación anterior.
Luego podemos elegir precisamente esas dos clases para los $v$ huecos extras.
Incluimos todos los exigidos que no estaban en las sombras.
Hay hasta $v$ exigencias y cupo total para $v$.
Completamos los huecos arbitrariamente dentro de esas dos clases permitidas.

La prueba de pureza del teorema anterior funciona sin cambios.
Todo monomio de la sección $z=0$ pertenece ahora a $E$.
Con $W=3$ usamos $\{1\}$ directamente. Su sección también pertenece a $E$.
El pegado de $A$ capas de $E$ demuestra el resultado.

## Núcleo con una clase triple

Sea $q$ la clase de peso tres. Es única.
Los demás puntos de $Q$ pesan uno.
Sea $S=Q-q$, con $T$ puntos. Su rango es dos o tres.
Cada recta de $Q$ por $q$ contiene sólo un punto de $S$.

Primero construimos $C=N-q$, agregando $p$ a $S$.
Si $S$ tiene rango tres, usamos el caso anterior, aplicado al núcleo simple $S$.
La construcción de sus capas asegura la cota horizontal $x\le T-2$.
En efecto, la escalera inferior tiene grado máximo $T-2$.
La parte desplazada proyecta dentro de ella.

Si $S$ tiene rango dos y $C$ rango tres, $p$ queda fuera de su recta.
El ideal de $C$ es la escalera de $S$ en $A$ alturas consecutivas.
Tiene la misma cota horizontal.
Si $C$ tiene rango dos, usamos directamente un prisma al agregar $q$.
El grado y la identidad de este prisma figuran en la sección 6.2 del informe inicial.

Queda el caso de $C$ de rango tres.
En la contracción por $q$, el grupo que contiene $p$ pesa $g=A+j$.
Aquí $j\in\{0,1\}$ cuenta sus puntos de $S$.
Los otros grupos son unitarios. Coloquemos ese grupo primero.
Los cortes internos son todos los enteros desde $g$ hasta $A+T-1$.
El grado máximo del certificado de $C$ es $A+T-3$.
Cada proyección tiene $x+y\le A+T-3$.
Además $x\le T-2\le A+T-g-1$.
Entonces $[y+1,A+T-x-1]$ contiene algún corte interno.
La sección de $C$ cabe en la escalera.
El pegado de tres capas al agregar $q$ concluye la construcción.

## Rango dos y dilatación del núcleo

Más generalmente, si $N-p$ tiene rango dos, la multiplicidad de $p$ da un prisma.
No hace falta contar rectas en esa eliminación.

También se pueden multiplicar todos los pesos del núcleo por un entero $b\ge1$.
En el caso de pesos iniciales hasta dos, dilatamos la sección certificada y su escalera.
La inclusión se mantiene en las dos coordenadas horizontales.
El peso nuevo de $p$ todavía puede ser cualquier entero.
También funciona si inicialmente había una clase triple.
En la construcción intercambiada, la primera pared dilata la escalera sobre $S$.
Queda dentro de la dilatación del triángulo de grado $T-2$.
Al agregar $q$, la escalera inferior tiene primera parte $A+jb$.
Las otras partes pesan $b$. Aquí $j$ vale cero o uno.
Partamos de la escalera con $T$ partes iguales a $b$.
Si $j=1$, agregar $A$ al primer grupo desplaza todos sus cortes en $A$.
Si $j=0$, insertamos un grupo de peso $A$ al inicio.
De nuevo reaparecen todos los cortes previos desplazados en $A$.
Los anchos de sus rectángulos quedan iguales. Sus alturas aumentan en $A$.
Esa escalera contiene la dilatación del triángulo, como hacía falta.
El prisma de rango dos también admite directamente esos pesos.
El pegado final usa $3b$ capas.

## Controles

pegado_cuatro.py construye las incidencias, el ideal del núcleo y el ideal pegado.
En 170 espacios aparecieron 265 grupos de peso cuatro y 169 de peso tres.
centro_tres.py controla separadamente el intercambio de centros.
Verificó 60 ejemplos, incluyendo 21 bases colineales y 40 dilataciones.
El programa de cada grupo recalcula el vector $h$ mediante independientes del dual.
