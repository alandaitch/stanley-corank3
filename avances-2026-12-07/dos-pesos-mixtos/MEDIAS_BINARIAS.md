# Dos mitades en cada bloque binario

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. Una bandera sin empates obligatorios

Numere los vectores de $\mathbb F_2^r$ en una base ordenada mediante los enteros de $0$ a $2^r-1$.
Escriba $\oplus$ para sumar vectores, es decir, sumar los bits módulo dos sin acarreo.
Use los puntos no nulos, con todas las ternas de suma cero como rectas.
Es la geometría binaria truncada a rango tres para $r\ge3$.
Los pesos $w_i$ son enteros positivos y corresponden a multiplicidades paralelas.

**Teorema candidato MBEX1.**
Suponga que se puede elegir la base de modo que, para cada $n=2^d$ con $2\le d<r$, se tenga
$$
 w_n\le w_{n+1}\le\cdots\le w_{2n-1},\qquad
 \min_{2\le t<n}w_t \ \ge\ \frac n4 (w_{2n-1}-w_n).                    \tag{1}
$$
Entonces el vector $h$ de independencia del dual de la expansión es una O-sucesión pura.

No se pide ningún orden relativo entre estratos distintos.
El peso $w_1$ es libre.
Se admiten todos los pesos distintos.
Por ejemplo, si $M\ge 2^{2r}$, basta elegir $w_i=M+i$.
En §4 las cotas pasan a ser individuales y dependen solo de algunas sumas de diferencias.

En [Banderas de hiperplanos](BANDERAS_DE_HIPERPLANOS.md) se admiten pesos libres en el último estrato, con condiciones sobre las repeticiones de pesos interiores.
Aquí la prueba empieza en cada paso con el estrato exterior y agrega después los centros interiores.

## 2. El paso que se repite

Sea $n=2^d\ge4$.
Los centros $H=\{1,\ldots,n-1\}$ y los puntos exteriores $A=\{n,\ldots,2n-1\}$ tienen masas $S,D$, respectivamente.
Escribimos los exteriores como $\bar i=n+i$ para $0\le i<n$ y $a_i=w_{\bar i}$.
Son un uniforme de rango tres.
Los pesos $a_i$ son no decrecientes.
Cada $h$ de $H$ define en $A$ el emparejamiento perfecto
$$
                               i\longleftrightarrow i\oplus h .
$$
Las ternas mixtas reúnen un centro con una de sus parejas.
Ninguna recta de dos centros toca $A$.

Para una lista de bloques de masa total $T$, sus cortes son las masas de los prefijos.
La escalera de la lista es la unión de rectángulos de anchuras $(c,T-c)$ para los cortes $c$.
Las anchuras empiezan en exponente cero.

**Hipótesis interior.**
Para $H$ dispongamos de un ideal de orden puro de la serie requerida,
cuya proyección en $(x,y)$ cabe en la escalera de $w_1,\ldots,w_{n-1}$ en ese orden.
En rango inferior a tres se usa el ideal vacío.

**Paso candidato MBEX2.**
Bajo la hipótesis interior y (1) a este nivel,
existe un ideal de la serie requerida para $H\cup A$, puro de grado $S+D-3$,
cuya proyección en $(x,y)$ cabe en la escalera de $w_1,\ldots,w_{2n-1}$.
Para este paso la geometría interna de $H$ puede ser cualquiera que cumpla la hipótesis interior.

Al empezar en $n=4$ los tres puntos de $H$ son colineales.
Por tanto la iteración de MBEX2 prueba MBEX1.

## 3. Listas de emparejamientos

Daremos una fila $F_h$ por cada $1\le h<n$.
Los cortes tras la misma cantidad de parejas son no decrecientes al crecer $h$.
En la construcción de los ideales usaremos luego las filas en orden inverso y con cada lista invertida.

Sea $b$ la mayor potencia de dos con $b\le h$.
Divida $0,\ldots,n-1$ en bloques consecutivos de longitud $2b$.
Escriba los bloques en ese orden.
Dentro de cada bloque las parejas del centro $h$ unen la primera mitad con la segunda.

Numere los bloques desde cero.
En los de número par, ordene las parejas por índice creciente del punto de la **primera mitad**.
En los de número impar, ordénelas por índice creciente del punto de la **segunda mitad**.
Esa mitad ordenada se llama fija en la cuenta siguiente.
La otra mitad se llama variable.

Para un intervalo $B$ de $2u$ índices consecutivos, con índice central derecho $m$,
ponga
$$
       P_B(q)=\sum_{i=0}^{q-1}(a_{m+i}-a_{m-1-i}),\qquad 0\le q\le u .
$$
Es no decreciente entre cero y $u\Delta$, donde $\Delta=a_{n-1}-a_0$.

### Al pasar de $F_{t-1}$ a $F_t$ sin cambiar $b$

Escriba $u$ para la mayor potencia de dos que divide a $t$.
Aquí $t$ no es potencia de dos y $2u\le b$.

En cada mitad fija, divida sus $b$ índices en subbloques de $2u$.
Los compañeros de un subbloque ocupan, en ambas filas, el mismo intervalo $B$ de $2u$ índices de la mitad variable.
En efecto, $t-1$ y $t$ coinciden en los bits superiores a los de $2u-1$.
Cada subbloque aporta la misma masa total en ambas filas.

Dentro del subbloque los $2u$ índices fijos se leen en orden creciente.
Numere independientemente el subbloque fijo y el intervalo $B$ en la mitad variable, ambos desde cero.
Pueden ocupar posiciones relativas distintas en sus respectivas mitades.
Los compañeros en $B$ se leen en estos órdenes.
$$
\begin{array}{c|cc}
 &\text{primera mitad}&\text{segunda mitad}\\
 F_{t-1}&u-1,\ldots,0&2u-1,\ldots,u\\
 F_t&u,\ldots,2u-1&0,\ldots,u-1
\end{array}
$$
En los bits inferiores, $t-1$ invierte los de $u-1$ y $t$ invierte solo el de $u$.
Por tanto las primeras $q$ parejas aportan un aumento de $P_B(q)$ para $0\le q\le u$.
Las últimas $q$ pierden la misma cantidad.
Como el total no cambia, el avance de cada corte está entre cero y $P_B(u)$.

### Al pasar de $F_{t-1}$ a $F_t$ cuando $t$ es potencia de dos

Considere cada bloque $B$ de $2t$ índices.
Antes eran dos bloques consecutivos, el primero de número par y el segundo impar.
Use índices locales $0,\ldots,2t-1$.

En el primero se fijaban las posiciones de la mitad inicial.
Su lista anterior comenzaba con $(0,t-1),(1,t-2),\ldots$.
Las primeras $q$ parejas, para $0\le q\le t/2$, usan
$$
                  [0,q)\ \cup\ [t-q,t) .
$$
En la nueva lista las parejas son $(i,t+i)$ por $i$ creciente, independientemente de cuál mitad se fije.
Las primeras $q$ usan $[0,q)\cup[t,t+q)$.
Su avance es exactamente $P_B(q)$.

En el segundo bloque anterior se fijaban las posiciones de la mitad final.
Sus últimas $q$ parejas usan $[t,t+q)\cup[2t-q,2t)$.
Las últimas $q$ de la nueva lista usan $[t-q,t)\cup[2t-q,2t)$.
La pérdida es también $P_B(q)$.
Esto cubre todos los cortes porque hay $t$ parejas en $B$.
Los demás bloques no alteran la diferencia.

## 4. Cotas para los centros

Defina $g_t$ para $2\le t<n$ con los intervalos usados en §3.

* Si $t$ no es potencia de dos, $g_t$ es el máximo de $P_B(u)$ sobre los subbloques de las mitades variables.
* Si $t$ es potencia de dos, $g_t$ es el máximo de $P_B(t/2)$ sobre los bloques de longitud $2t$.

**Variante de MBEX1 y MBEX2.** Manteniendo el orden no decreciente de los $a_i$, basta
$$
                                    w_t\ge g_t .                       \tag{2}
$$
En efecto, en el primer caso $2u\le b\le n/2$.
En el segundo, $t\le n/2$.
Por ello $g_t\le(n/4)\Delta$ en ambos casos y (1) implica (2).

Escriba $M_h$ para $F_h$ leída de derecha a izquierda.
Pasaremos de $M_t$ a $M_{t-1}$.
El corte después de $k$ parejas se obtiene por complemento del corte después de $n/2-k$ de la fila original.
Los dos cambios de sentido dejan el avance entre cero y $g_t$.
Es el signo y la cota requeridos para una inserción en el orden de centros $n-1,\ldots,1$.

## 5. Dos proyecciones del uniforme exterior

Escriba $m=n/2$.
La primera lista que usaremos es
$$
       M_{n-1}=\big((m-1,m),(m-2,m+1),\ldots,(0,2m-1)\big).
$$
Buscamos un ideal puro del uniforme $A$ que cumpla dos inclusiones.

* En $(z,y)$ su proyección debe caber en la escalera de $M_{n-1}$.
* En $(x,y)$ debe caber en la escalera de las letras individuales $0,\ldots,n-1$ en ese orden.

Usaremos una pila del uniforme, como en el lema de [Cuatro centros sin condiciones de componentes](CUATRO_SIN_COMPONENTES.md), §2.
El orden físico inicial es el de la lista desplegada que acabamos de escribir, con el índice menor primero en cada pareja.
Los dos índices que conservaremos hasta el final son $m$ y $2m-1$.

Borre primero $m-1$.
Borre luego todos los índices no reservados que quedan, de menor a mayor.
En cada paso, después de borrar la letra, ponga en $(z,y)$ la escalera de las letras restantes en el orden físico.
Apile las losas en $x$ desde cero, con el peso borrado como espesor.
Las escaleras están anidadas porque todo corte posterior ya existía igual o aumentado por el peso borrado.
Cada contracción da las letras individuales de un uniforme.
Por borrado y contracción se obtiene el ideal requerido, puro de grado $D-3$.

La primera escalera cabe en la de $M_{n-1}$.
Para cada corte tras una pareja desplegada, el corte de bloques añade $a_{m-1}$.
Para cada corte en medio de una pareja posterior a la primera, use la frontera de bloques anterior.
Añade $a_{m-1}$ menos el peso del primer índice de la pareja, cantidad entre cero y $a_{m-1}$.
En la primera pareja solo queda $m$.
Esto demuestra la primera inclusión.

Para la segunda, en la losa donde la masa acumulada borrada es $s$ se tiene
$$
                               x<s,\qquad y<D-s-a_m
$$
porque el índice $m$ queda siempre primero.
Basta un corte del orden natural en $[s,s+a_m]$.

Mientras se están borrando el pivote inicial y los índices menores que él, se cumple
$s\le a_0+\cdots+a_{m-1}$.
El primer corte natural que alcanza $s$ lo supera a lo sumo en $a_{m-1}$.
Después, los índices borrados son un prefijo natural sin el índice $m$.
El extremo de ese prefijo tiene masa $s+a_m$.
En ambos casos el corte es propio porque quedan los dos reservados.
Esto prueba la segunda inclusión.

## 6. Inserción de los centros y regreso al orden natural

Aplique [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md), §2,
con la sola lista de centros $n-1,\ldots,1$.
Recordemos la construcción.

Reemplace temporalmente la geometría interna de $H$ por una recta.
Inserte los centros en el orden indicado.
Para $h$ use en $(z,y)$ la palabra $M_h$ y agregue al final todos los centros precedentes como un bloque si los hay.
Añada la losa de espesor $w_h$ y traslade el ideal anterior en ese espesor por $x$.
La primera inclusión del §5 permite empezar.
Las ventanas del §4 garantizan las inclusiones siguientes.
El extremo de masa $D$ se conserva y el extremo total aumenta en el espesor anterior.
Así se obtiene la serie pedida para los centros colineales y un ideal puro de grado $S+D-3$.

Ponga $s_h=w_1+\cdots+w_h$, $s_0=0$.
La losa del centro $h$ ocupa $s_{h-1}\le x<s_h$.
En ella se tiene $y<S-s_h+D$.
Por tanto su proyección en $(x,y)$ cabe en la escalera del orden natural completo, usando el corte $s_h$.
La pieza original del uniforme se trasladó $S$ en $x$.
La segunda inclusión del §5 permite usar los cortes naturales de los exteriores aumentados en $S$.
Esto cubre toda esa pieza en la misma escalera.

Queda recuperar la geometría de $H$.
No hay puntos con $z\ge D$ y la sección $z=D-1$ es la escalera de $w_1,\ldots,w_{n-1}$.
En la losa $h$ el único corte que puede alcanzar esa sección con anchura positiva en $y$ es el de masa $D$.
Deja exactamente la anchura $S-s_h$ en $y$, incluso si es cero.
El uniforme no alcanza esa altura por su grado.

Agregue el ideal de la hipótesis interior trasladado $D$ en $z$.
La sección descrita garantiza cierre por divisores.
Los maximales de ambas piezas tienen grado $S+D-3$.
La serie agregada es exactamente la diferencia entre las dos geometrías.
Solo cambia la condición de generar de los soportes contenidos en $H$.
Su contribución nueva omite las $D$ copias de $A$, por lo que lleva el factor $t^D$.
Esta es la cuenta del §2 de la referencia citada.

La proyección de la pieza agregada en $(x,y)$ sigue dentro de la escalera interior, que a su vez cabe en la del orden natural completo.
Con esto se prueba MBEX2 y se completa la inducción.

## 7. Control auxiliar

El [programa](medias_binarias.py) comprueba los avances, las proyecciones y el numerador por incidencias frente al de las cajas generadas.
Incluye 52 ejemplos de dimensiones tres a siete, con 140 extensiones y 51 168 sitios contando todos los niveles.
En algunos centros se usa (2) sin la cota uniforme de (1).
Véase el [registro](medias_binarias.log).
Los ejemplos no intervienen en la prueba.

Para reproducirlos use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B medias_binarias.py | diff - medias_binarias.log
~~~
