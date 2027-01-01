# Sitios de los centros elegidos desde la última fila

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Centros con marcas de un mismo peso

Sea $N$ simple de rango tres sobre dos conjuntos no vacíos $T,Q$.
En $T$ hay $n$ puntos de peso común $a$.
La restricción a $T$ es arbitraria.
En $Q$ hay $m$ centros con pesos propios $w_i$.
Los pesos son enteros positivos.

Cada recta de al menos tres puntos que toca $Q$
es una terna con dos centros y un punto de $T$.
Llamamos marca de la arista de esos centros al punto de $T$.
Las marcas de aristas incidentes en un centro son distintas.

Ordene los centros $q_1,\ldots,q_m$ con
$w_1\le\cdots\le w_{m-1}$ y $w_m$ libre.
Sea $F_t$ el conjunto de índices $i<t$ tales que $q_iq_t$ lleva marca.
Una coloración de los índices $i<m$ debe distinguir
los miembros de cada $F_t$.

**Teorema candidato SHATX1.**
Si existe tal coloración con $n$ colores,
el vector $h$ del dual de la expansión es una O-sucesión pura.
No se compara ningún $w_i$ con $a$.

Por ejemplo, basta $m\le n+1$.
También basta $n\ge1+d(h_0-1)$ para $h_0=\max_t|F_t|\ge1$,
donde $d$ cuenta el máximo número de filas que contienen un mismo índice en $F_t$.
En efecto, cada índice comparte fila con a lo sumo $d(h_0-1)$ índices.
Se colorea vorazmente.

La condición de coloración procede de [Sitios unitarios](SITIOS_UNITARIOS.md).
Allí se admiten además ternas con un solo centro.
Se pide $w_i\ge a$ para $i<m$, también en
[Un sitio más](N_MAS_UN_SITIOS.md), que admite $n+1$ colores.
Aquí desaparece ese umbral cuando no hay ternas de un solo centro.

El orden depende de los pesos.
En [Cilindros por color](CILINDROS_POR_COLOR.md), CPCOX3,
un solo orden admite las ventanas con todas las elecciones de pesos
para los grafos de intervalos.
SHATX1 admite también grafos sin esa representación.
Por ejemplo, tome un ciclo par de longitud al menos cuatro
y alterne dos marcas entre tres disponibles.
Se tiene $n=3$, $h_0,d\le2$ en cualquier orden y basta la cota anterior.
En una representación por intervalos cerrados,
los dos vecinos del intervalo de menor extremo derecho compartirían ese extremo.
Falta esa arista en el ciclo.

## 2. Pesos propios en el núcleo

Sea $\beta_1,\ldots,\beta_n$ una lista de los pesos de $T$.
Para una lista de masa $M$ usamos la escalera de cajas
$(x,M-x)$ en todos los cortes interiores $x$ de la lista.
Las cantidades son anchuras, de modo que una anchura $b$
admite exponentes desde cero hasta $b-1$.

**Teorema candidato SHATX2.**
Conserve las hipótesis de SHATX1 salvo el peso común en $T$.
Suponga las dos condiciones siguientes.

1. Para $T$ se dispone de un certificado puro
   con proyección en la escalera de la lista $\beta$.
   En rango menor que tres se usa el vacío.
2. Se dispone de colores $c(i)\in\{1,\ldots,n\}$ como antes.
   Para $i\in F_t$ la marca de $q_iq_t$ pesa $\beta_{c(i)}$.

Entonces se obtiene la misma conclusión.

Por certificado se entiende un ideal de monomios cerrado hacia abajo
de serie requerida, con máximos de grado igual a la masa menos tres.
Para $T$ uniforme la primera condición vale en cualquier orden de los pesos,
por [Reducción de pesos](REDUCCION_PESOS.md), §5.
Si $T$ tiene peso común, el certificado monocromo dilatado por $a$ sirve,
como en [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md), §5.
En efecto, a peso uno cada caja tiene tres anchuras positivas de suma $n$.
Su proyección cabe en la escalera de $n$ partes de tamaño uno.
Al dilatar, las inclusiones se conservan.
Por tanto SHATX2 implica SHATX1.

## 3. Construcción en sentido inverso

Insertaremos los centros en orden creciente de índice.
En la fila $t$ se necesitan los rayos por $q_t$
sobre $T$ y los centros de índice menor que $t$.
Hay $n$ sitios en orden fijo.

En el sitio $j$ se coloca la letra de peso $\beta_j$
junto con todos los centros anteriores de color $j$.
Si hay un $i\in F_t$ de ese color,
se une $q_i$ a la letra en un bloque indivisible.
Lo llamaremos activo.
Así hay un bloque distinguido por sitio, con o sin activo.
Los otros centros del sitio van sueltos, antes o después del bloque.
Las masas son las de los rayos reales.
En efecto, las marcas activas se asignan a sus sitios, todos distintos.
Las letras restantes completan la lista de pesos en cualquier orden compatible.

Para cada transición de la fila anterior a la nueva,
el centro entrante en la palabra es $g=q_{t-1}$, de peso $W=w_{t-1}$.
Cada corte anterior $x$ debe tener un corte nuevo en $[x,x+W]$.
Los demás centros de la palabra nueva pesan a lo sumo $W$.
Las palabras se eligen **desde la última hasta la primera**.

En la última se distribuyen los centros sueltos arbitrariamente.
Dada la nueva, construiremos la anterior.
Sea $k=c(t-1)$ el sitio que recibe a $g$.
En los sitios $j<k$ lea desde la izquierda.
En los sitios $j>k$ lea desde la derecha.
En $k$ elija el sentido en que $g$ queda después del bloque distinguido,
si está suelto.
Si $g$ está activo, elija cualquiera.

En cada lectura, el sitio comienza a la misma distancia
del extremo elegido en ambas palabras.
Para obtener la fila anterior quite $g$ y forme el bloque distinguido
con el activo anterior, si lo hay.
Distribuya los centros sueltos de la fila anterior según dos reglas.

- Un centro suelto en ambas filas conserva su lado del bloque.
- El activo nuevo, si estaba suelto en la anterior,
  va **después** del bloque en la anterior, en el sentido elegido.

El orden entre centros sueltos de un mismo lado es libre.
Cada sitio se vuelve a escribir de izquierda a derecha.

## 4. Verificación de las ventanas

En cada lectura elegida sean $L,L'$ las distancias desde el extremo
hasta el comienzo del bloque anterior y del nuevo en el sitio $j$.
Sean $b,b'$ los pesos de sus activos, cero si faltan.
Tenemos
$$
                  L\le L'\le L+b,\qquad b'\le W.                \tag{1}
$$
En efecto, todo centro anterior que precede al bloque sigue precediéndolo.
Se suman sus pesos, sin exigir el mismo orden entre ellos.
El activo nuevo no podía preceder al bloque anterior por la segunda regla.
El entrante $g$ tampoco precede al bloque nuevo por el sentido elegido.
Solo el activo anterior podría añadirse al prefijo.

En la lectura elegida, un bloque nuevo de masa $H$ que empieza en $s$
excluye los cortes anteriores en $(s,s+H-W)$.
En efecto, la ventana falla exactamente si queda dentro
de un intervalo abierto entre cortes nuevos consecutivos.
Los centros sueltos no excluyen nada por su peso.
Para el bloque distinguido, (1) da
$$
       (L',L'+\beta_j+b'-W)\ \subseteq\ (L,L+\beta_j+b).
$$
Este último intervalo no tiene cortes anteriores.
Al invertir la lectura el avance de un corte se cambia en $W$ menos ese avance.
Así la exclusión comprobada en cada sitio vale en la lectura común.
Todos los cortes anteriores tienen la ventana pedida.

La primera palabra es la lista $\beta$.
La hipótesis de entrada y las ventanas bastan para apilar,
como en [Centros alternados](CENTROS_ALTERNADOS.md), §3.
En cada inserción se toma una losa de espesor $w_t$
con la escalera de la palabra real y se traslada el ideal anterior
en ese espesor por la tercera coordenada.
La ventana incluye la proyección anterior en la nueva escalera.
Los cortes interiores usan cortes interiores porque la masa crece en $W$.
La serie se obtiene por borrado y contracción.
Mientras no se alcance rango tres se usa el vacío,
pues en tal caso la palabra presenta un único rayo.
Las cajas no vacías tienen suma de anchuras igual a la masa acumulada.
Esto prueba la pureza y concluye la demostración. $\square$

## 5. Controles finitos

[Programa](sitios_hacia_atras.py) y [registro](sitios_hacia_atras.log).
Se reconstruyen las masas de los rayos desde las rectas dadas.
Se verifican los cortes de cada transición y la suma de anchuras.
Se compara la serie de la unión de cajas por barrido
con la de la geometría por coeficientes de puntos y rectas.

| Familia | Series | Cajas | Ventanas |
|---|---:|---:|---:|
| Todos los grafos rotulados de cinco centros, cinco marcas comunes | 2048 | 57344 | 55296 |
| Ciclos rotulados de cuatro, seis y ocho centros, tres marcas comunes | 2583 | 92010 | 109959 |
| Árboles de siete centros con un padre de índice mayor por cada centro salvo el último | 1440 | 79200 | 76968 |
| Ocho centros y una sola marca | 12 | 306 | 393 |

En la primera y tercera familias se toman tanto núcleo uniforme como colineal.
En la tercera, las seis marcas tienen pesos distintos.
En la segunda, los ciclos se recorren una vez sin orientación.
Las elecciones de pesos, marcas y colores se fijan en el programa.
Estos controles ilustran la construcción y no intervienen en la prueba.
