# Muchas cadenas para emparejamientos perfectos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. El límite del método

Sean $Q$ un conjunto de $2q$ puntos y $T$ otro de $2q-1$ centros, con $q\ge2$.
En $Q$ no hay rectas largas.
A cada centro le corresponde un emparejamiento perfecto de $Q$.
Los emparejamientos particionan todas las parejas de $Q$.
Cada pareja y su centro forman una terna.
Podemos elegir las rectas internas de $T$ por separado.
Las rectas indicadas y las parejas ordinarias restantes definen una geometría de rango tres.
En efecto, cada pareja queda en una única recta.
Las ternas de puntos de $Q$ son independientes.
El intercambio de bases se verifica como en [Tres rayos](ASIGNAR_TRES_RAYOS.md), §3.

Cada punto tiene un peso entero positivo.
Una fila de un centro es una ordenación de las $q$ masas de sus parejas.
Los cortes de una fila son las sumas parciales, incluidos cero y total.
Una cadena de filas usa una de las dos reglas siguientes.

* En sentido positivo, cada corte $c$ encuentra otro en $[c,c+d]$ en la fila siguiente.
* En sentido negativo, se exige lo mismo en $[c-d,c]$.

El sentido es fijo dentro de cada cadena.
La amplitud $d$ puede cambiar en cada transición, sin superar el mayor peso de centro.
Se pueden permutar libremente los centros y los bloques de cada fila.
Se permite elegir cadenas de un solo centro.

**Teorema candidato MCPX1.** Para cada $q\ge2$ existen emparejamientos y pesos
que exigen al menos $\lceil q/3\rceil$ cadenas para cubrir los centros.
Los $4q-1$ pesos pueden ser todos distintos, con razón máximo a mínimo arbitrariamente próxima a uno.
La cota vale también para cadenas de prefijos monótonos de igual índice, sin cota de salto.
En particular una cadena puede fallar con ocho puntos en $Q$.
Dos cadenas pueden fallar desde catorce.

**Refuerzo candidato MCPX2.** Se pueden elegir esos pesos de manera que el perfil determine
cada emparejamiento en su centro, incluso permitiendo listas virtuales de parejas.
El §4 precisa qué sustituciones se consideran.

El resultado trata la partición dada en $T,Q$.
Afecta la comparación de filas de [Dos caras](DOS_CARAS_ARBOL.md), §2,
y las dos listas de [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md), §2.
No descarta otras particiones, cambios de sentido dentro de una cadena ni otros certificados.
Tampoco contradice [Centros alternados](CENTROS_ALTERNADOS.md), donde se usan sentidos alternados.
No es una obstrucción a Stanley.

## 2. Los emparejamientos

Escribamos $Q=(\mathbb Z/q)\times\{0,1\}$.
Tomemos siempre representantes $0\le a<q$ de las primeras coordenadas.
Reservemos $q$ centros, indexados por $h\in\mathbb Z/q$.
En la fila $h$ usemos las parejas siguientes.

* Si $a\ne h-a$ en $\mathbb Z/q$, unamos $(a,e)$ con $(h-a,e)$.
  Se toma cada pareja una sola vez.
* Si $2a=h$, unamos $(a,0)$ con $(a,1)$.

La aplicación $a\mapsto h-a$ es una involución.
Así se obtiene un emparejamiento perfecto, también para $q$ par.
Las parejas de una misma capa $e$ aparecen en la única fila de su suma.
Cada pareja entre copias de un mismo residuo aparece en su fila de suma doble.
Faltan solo las parejas entre capas de residuos distintos.
En los $q-1$ centros restantes usemos los emparejamientos
$$
                  (a,0)\ \longleftrightarrow\ (a+j,1),
                     \qquad j=1,\ldots,q-1 .
$$
Esto completa la partición de las parejas.

## 3. Solo tres filas reservadas por cadena

Supongamos que, en $Q$, dos parejas con sumas enteras distintas de primeras coordenadas
se ordenan por esas sumas al comparar sus masas.
Supongamos también que cada peso de centro es menor que toda masa de pareja.
Por ejemplo, sirven los pesos
$$
             w_{a,e}=M+3a+e,\qquad w_t=M+3q+t
                 \quad (0\le t<2q-1)
$$
para cualquier numeración de los centros y $M\ge5q$.

En cada transición, las ventanas de cortes distintos de origen son disjuntas.
En efecto, entre cortes sucesivos hay una masa de pareja, mayor que $d$.
Los cortes elegidos para las ventanas forman una inyección creciente.
Ambas filas tienen $q+1$ cortes.
Así el testigo de cada corte tiene necesariamente su mismo índice.
Por tanto los prefijos de cada índice son monótonos a lo largo de la cadena.

Restrinjamos la cadena a los centros reservados.
Invirtamos el orden de las filas si los prefijos eran no crecientes.
Las comparaciones de prefijos se conservan en la subsucesión.
En la primera pareja la masa no decrece.
En la última no aumenta, por el prefijo de índice $q-1$ y el total común.

En la fila $h$ toda suma entera de primeras coordenadas pertenece a $\{h,h+q\}$.
Esto incluye las parejas entre copias de un mismo residuo.
Dos filas reservadas distintas tienen disjuntos esos conjuntos.
Así la suma de la primera pareja aumenta estrictamente entre filas reservadas.
La suma de la última disminuye estrictamente.
La diferencia de ambas sumas enteras aumenta estrictamente y solo vale
$$
                              -q,\quad 0,\quad q.
$$
Por tanto cada cadena contiene a lo sumo tres centros reservados.
Esto demuestra MCPX1.
El argumento desde la restricción de la cadena solo requiere monotonía de prefijos.
Al crecer $M$ la razón de pesos extremos tiende a uno. $\square$

## 4. El perfil impide redistribuir las ternas

Conservemos los pesos, los conjuntos $T,Q$ y las geometrías internas.
Consideremos sustituciones que cuentan las ternas mixtas por su corrección respecto de las parejas ordinarias.
Es el mecanismo de las listas virtuales de [Reducción de pesos](REDUCCION_PESOS.md), §2.
Cada terna virtual consta de un centro y dos letras de $Q$.
Se permiten repeticiones entre filas y emparejamientos parciales.
En el perfil de [Polígonos truncados](POLIGONOS_TRUNCADOS.md), la corrección de pesos $x,y,z$ es
$$
         [x+y+z]-[x+y]-[y+z]-[z+x]+[x]+[y]+[z].
$$
Aquí $[s]$ es un símbolo por masa, no una suma geométrica.

Pongamos $n=4q-1$, $L=4^n$.
Asignemos a todos los puntos índices distintos $i(p)$ de cero a $n-1$.
Definamos $b(p)=a$ para $p=(a,e)$, y $b(p)=0$ en los centros.
Usemos
$$
                  w_p=M+L b(p)+4^{i(p)},\qquad M>3qL.
$$
Los pesos son todos distintos.
La suma de hasta tres potencias indicadas, con repeticiones, es menor que $L$.
Luego se cumplen las dos hipótesis del §3.
Además, toda suma de tres pesos supera las de una o dos letras.
Restando $3M$ de la suma y reduciendo módulo $L$ se recuperan las potencias sumadas.
Sus dígitos en base cuatro identifican exactamente el multiconjunto de los tres puntos.

En consecuencia, el coeficiente de cada símbolo de suma triple da su multiplicidad en las correcciones.
Basta incluso la igualdad de las series.
En efecto, los términos internos se cancelan y todas las masas de las correcciones son al menos tres.
Sea $N$ la masa total y sea $G(t)$ la serie del ideal.
Para $s\ge3$, el coeficiente de $t^{N-s}$ en $(1-t)^3 G(t)$
determina el coeficiente del símbolo $[s]$ con signo opuesto.
La contribución constante del numerador se cancela al comparar.
Así la igualdad fuerza las mismas ternas mixtas con las mismas multiplicidades.
En particular todas las filas vuelven a ser emparejamientos perfectos.
Esto demuestra MCPX2. $\square$

## 5. Ejemplos en sistemas de Steiner

Para $q=7$ se puede tomar un sistema de ternas de Steiner en los trece centros.
En $\mathbb Z/13$ usemos las traslaciones de $\{0,1,4\}$ y $\{0,2,7\}$.
Las diferencias dirigidas de las dos ternas recorren los doce residuos no nulos sin repetirse.
Quedan veintisiete puntos en total.
Con los pesos del §3 y $M=35$ ya fallan dos cadenas.

Para $q=2^j$, $j\ge2$, usemos en $T$ los puntos no nulos de $\mathbb F_2^{j+1}$.
Sus ternas son $\{x,y,x+y\}$ con $x\ne y$.
Cada pareja de centros pertenece a una sola terna.
Las demás parejas se cubren exactamente una vez por el §2.
Así se obtienen sistemas de Steiner que requieren una cantidad no acotada de cadenas.

## 6. Comprobación auxiliar

El [programa](muchas_cadenas_de_parejas.py) solo requiere la biblioteca estándar de Python.
Reproducí el [registro](muchas_cadenas_de_parejas.log) con Python 3.12 y aserciones activas.

~~~sh
python3 -B muchas_cadenas_de_parejas.py | diff - muchas_cadenas_de_parejas.log
~~~

* Para $2\le q\le64$ reconstruí las parejas y comprobé ambos esquemas de pesos.
  Para $2\le q\le16$ probé la distinción de 197 190 sumas triples, separando tamaños.
* Para $q=4,7,8,10$ enumeré las secuencias de extremos de filas reservadas.
  Permití incluso el mismo bloque en ambos extremos, como relajación.
  Solo exigí masas no decrecientes al principio y no crecientes al final.
  En los cuatro tamaños el máximo fue tres.
* Para $q=4,5$ enumeré todas las ordenaciones distintas de masas de cada fila.
  Usé los pesos del §3 y la amplitud del centro de origen.
  Comparé 9 576 y 567 000 transiciones positivas, respectivamente.
  En todos los casos coincidieron la regla de ventanas y la comparación por índice.
* Verifiqué la cobertura exacta por las ternas de Steiner del §5
  para 15, 27, 31, 63, 127 y 255 puntos.

Las pruebas candidatas a mano no dependen de estos ensayos.
