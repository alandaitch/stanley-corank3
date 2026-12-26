# Rachas intercaladas de centros en orden de peso

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Partes de una fila

Sea una geometría de rango tres con pesos enteros $0<a_0\le\cdots\le a_{m-1}$.
La fila $i$, con $1\le i<m$, inserta el centro $i$.
Sus rayos agrupan los puntos anteriores según la recta que forman con $i$.
Llamemos ligero a un rayo de masa a lo sumo $a_{i-1}+1$.

Fije una partición ordenada de los puntos en partes $U$.
Su orden puede diferir del orden de los pesos.
Pedimos que cada rayo de cada fila esté contenido en alguna parte.
El centro puede estar fuera de ella.

Para cada $U$ marque rachas de filas consecutivas $[r,s]$.
Dentro de $U$ separe dos rachas por al menos una fila sin marcar.
Partes distintas pueden marcar simultáneamente.
Fuera de sus rachas todos los rayos de $U$ deben ser ligeros.

En cada racha de $U$ elija un conjunto $C\subseteq U\cap[0,s)$.

1. En cada fila marcada de la racha, clasifique los rayos de $U$.
   Cada uno debe quedar dentro de $C$ o ser ligero y disjunto de $C$.
   Los de $C$ tienen uno o dos puntos.
2. Si $r>1$, cada punto de $C\cap[0,r-1)$ está suelto en la fila $r-1$.
3. Para tres o más filas se exige $[r,s)\subseteq C$ y $|C|\le8$.
   Para una o dos filas omitimos ambas restricciones.

**Teorema candidato.**
Estas condiciones dan un certificado de Stanley para el dual de la expansión ponderada.
Se respeta el orden de inserción indicado.
Basta a lo sumo una herencia por racha de tres o más filas.
Las rachas cortas no requieren herencia.
Con rachas largas usamos el resultado asistido de [Puente con herencia](PUENTE_CON_HERENCIA.md), §§1–3.

## 2. Uniones y cambios de origen

Usamos los intervalos de la referencia, §2.
Cada lista va de $[0,0]$ a $[W,W]$, siendo $W$ su masa.
La edad de $[x,q]$ es $q-x$.
Los huecos son las diferencias $q_j-x_{j-1}$.
Una lista pura usa los cortes puntuales entre rayos ordenados, incluyendo ambos extremos.

Concatenamos listas trasladando cada una por la masa acumulada.
Identificamos los extremos comunes.
Una lista de masa cero solo aporta el extremo común.
El balance entre huecos, masas de rayos y edades positivas se suma bajo concatenación.
Solo aplicamos la fórmula de la serie después de formar la fila completa.

En el paso $i\to i+1$ ponga $b=a_i$.
Cada intervalo interior $[x,q]$ necesita un intervalo nuevo contenido en $[x,q+b]$.
Podemos usar extremos locales para esta comprobación.
En efecto, $0<x\le q<M_i=\sum_{j<i}a_j$ para un intervalo interior global.
Esto incluye las degeneraciones de la referencia por sus máscaras no vacías y propias.
Los extremos globales nuevos quedan fuera de la ventana.

En una partición fija, exactamente una parte recibe la letra $i$.
Su masa aumenta en $b$ y conserva el origen.
Las demás conservan su masa y desplazan el origen en cero o $b$.
En particular las uniones de listas conservan sus ventanas.

**Destino ligero.**
Una lista nueva pura de rayos ligeros cubre todas las ventanas anteriores.
Aquí se admiten los tres cambios de masa y origen recién descritos.
Mida $[x,q]$ desde el antiguo origen.
Con origen fijo, tome el primer corte nuevo de abscisa al menos $x$.
A lo sumo llega a $x+b$, por integralidad y huecos de tamaño máximo $b+1$.
Con origen desplazado, tome el último corte local $z\le q$.
Se tiene $q-z\le b$, luego $x\le z+b\le q+b$.
Ambos argumentos incluyen los extremos.

## 3. Listas dentro de una racha

En cada fila de la racha coloque primero $C$, después el exterior $U\setminus C$.
Solo cuentan las letras anteriores al centro de la fila.
El exterior recibe listas puras en cualquier orden.
El §2 resuelve sus ventanas internas a la racha.
El mismo análisis del origen vale al subdividir $U$.

Para una sola fila ordene arbitrariamente los rayos de $C$.
Para dos filas use [Filas sueltas](FILAS_SUELTAS.md), §2, Lema 3.
Los rayos internos son dos emparejamientos con sueltas.
Si entra $r$ en $C$, aplique la versión con letra nueva de peso $a_r$.
Si no entra, los emparejamientos usan las mismas letras.
Cada peso es a lo sumo $a_r$.
Con origen fijo esto da directamente las ventanas.
Con origen desplazado en $a_r$, invierta los dos órdenes.
En efecto, con masa común $W$, de $x\le z\le x+a_r$ se sigue
$$
 W-x\le W-z+a_r\le W-x+a_r .
$$

Para tres o más filas forme un sistema auxiliar sobre $C\cup\{s\}$.
Use exclusivamente las ternas dadas por parejas internas y sus centros durante la racha.
Ninguna pareja se repite entre ternas.
Dos ternas que la compartiesen pertenecerían a la misma recta.
En la fila del último centro habría tres letras anteriores en ese rayo.
Esto contradice la primera condición.
En una misma fila las parejas son disjuntas.

El sistema auxiliar tiene a lo sumo nueve puntos.
Aplique [Puente con herencia](PUENTE_CON_HERENCIA.md) en el orden inducido.
Todas las filas auxiliares anteriores a $r$ tienen solo sueltas.
Por tanto la primera fila utilizada carece de herencia.
Si su masa es cero se usa únicamente el extremo formal.
Cada fila desde $r$ hasta $s$ reproduce los rayos internos pedidos.
El centro final $s$ puede estar fuera de $U$.
Su peso nunca cuenta como letra en estas listas.
Para $r\le i<s$ la letra insertada es exactamente $i\in C$.
El origen de $C$ no cambia dentro de la racha.
Así las ventanas y la procedencia de la eventual herencia se conservan globalmente.

## 4. Preparación de la primera fila

La primera lista de $C$ en la racha es pura.
Sus huecos ordenan los rayos internos, asignando libremente los empates de masa.
Para $r=1$ no hay transición de entrada.
Suponga $r>1$ y ponga $g=r-1$, $b=a_g$.
En la fila anterior de $U$ coloque primero $C$, después su exterior.
Esta fila no está marcada en $U$.
Sus rayos son ligeros, luego recibe cualquier orden por el §2.
Los anteriores de $C$ están sueltos.
El exterior no corta $C$ y recibe listas ligeras en la fila $r$.

Para ordenar las sueltas, expanda cada pareja nueva en dos letras.
Elimine $g$ si aparece.
Use esa palabra en la fila anterior.
Si el origen queda fijo y $g$ no aparece, cada corte alcanza el extremo derecho.
En efecto, un corte interno a una pareja dista a lo sumo $b$ de él.
Con desplazamiento $b$, use el extremo izquierdo de esa pareja y trasládelo en $b$.
Los cortes ya presentes siguen sirviendo con cualquiera de los dos desplazamientos.

Si $g$ aparece, el origen queda fijo.
Antes de la inserción, un corte $x$ sigue en $x$ entre letras.
Si queda dentro de una pareja, avance hasta su final.
Un corte posterior aparece en $x+b$ entre letras.
Si queda dentro de una pareja, retroceda hasta su comienzo.
Ambos movimientos cuestan a lo sumo una letra de peso a lo sumo $b$.
En el lugar mismo de la inserción sirve cualquiera de las dos reglas.

Cada preparación prescribe únicamente el orden local de una parte sin marcar.
No hay conflicto entre preparaciones simultáneas.
Las transiciones restantes reciben listas ligeras o son internas a una racha.
Quedan verificadas las tres reglas de Puente, §2. $\square$

## 5. Sistemas de ternas intercalados

Suponga ahora que todas las rectas tienen a lo sumo tres puntos.
Cada terna debe estar dentro de alguna parte de la partición.
Marque en $U$ exactamente las filas con centro en $U$.
Use sus rachas maximales y tome $C=U\cap[0,s)$ en cada una.
Antes de empezar una racha, el centro precedente es exterior o no hay fila.
En particular se cumple el requisito de sueltas.

Basta entonces que cada parte tenga a lo sumo nueve puntos.
La intercalación de las partes en el orden por peso es arbitraria.
También valen tamaños arbitrarios si ninguna parte presenta tres centros seguidos.
En este segundo caso la construcción es pura y no requiere enumeración.

**Separación de la condición de Puente, §4.**
Tome $h\ge2$ copias disjuntas del plano de Fano, sin ternas mixtas.
Inserte un punto de cada copia por ronda, siempre en el mismo orden.
Use pesos $a_j=7h+1+j$.
Toda pareja pesa más que el máximo peso más uno.
Las últimas $h$ filas son consecutivas y tienen tres parejas cada una.
Ninguna puede iniciar un bloque de Puente, §4.
Un solo bloque debe contener todas esas filas.
Su soporte debe incluir todos sus centros y todos los integrantes de sus parejas.
Son $7h>9$ puntos.
Aquí bastan rachas de longitud uno, incluso con pesos arbitrarios en ese orden.

## 6. Comprobaciones auxiliares

El [programa](control_rachas_intercaladas.py) requiere Python 3.10 o posterior con aserciones habilitadas.
El [registro](rachas_intercaladas.log) comprueba ejemplos de la construcción.
Ninguna deducción usa ausencia de respuestas en este programa.

Se tomó el Fano $T_2$ de [Dos núcleos](DOS_NUCLEOS.md), §4.
Se añadió una copia disjunta de su restricción a los primeros cinco puntos.
Se probaron las 792 intercalaciones y ambos órdenes de las partes.
El programa busca listas internas por permutaciones de huecos y edades.
Prueba primero edades nulas.
Después prepara las filas precedentes y concatena las listas.
Verifica el orden, el balance, las herencias y las ventanas en las filas completas.

- Con pesos consecutivos de 4 a 15 se usó una herencia en 138 casos.
- Con pesos consecutivos de 13 a 24 se usó una en 504 casos.
- Con todos los pesos dos se usaron listas puras en los 1584 casos.

Además se probaron dos rachas simultáneas en ocho órdenes de partes.
Seis usan ciclos de emparejamientos con ambos centros exteriores.
Dos usan una recta de cuatro puntos y un rayo ligero de masa $a_{i-1}+1$.
