# Dos rectas grandes y ternas de ambos colores

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Conservamos las hipótesis de [Reparto global de incrementos](REPARTO_GLOBAL_DE_INCREMENTOS.md), §1, sobre pesos y centros.
Sea $N$ simple de rango tres. Los $m\ge2$ centros tienen peso común $a$.
Los $n\ge1$ puntos exteriores forman $Q$ y tienen peso común $w$.
Ambos pesos son enteros positivos sin cota relativa.
Ninguna recta que toque $Q$ contiene dos centros.
En $Q$ una recta tiene color uno si su extensión contiene un centro y cero en otro caso.
Sea $b$ el número de rectas de $Q$, incluidas las parejas, y $b_1$ el de color uno.
Se pide $m\ge\min(n-1,b_1)$.

**Teorema candidato.** El vector $h$ del dual de la expansión es una O-sucesión pura si se cumple al menos una de estas condiciones.

1. Hay a lo sumo dos rectas con cuatro o más exteriores. No hay cota sobre sus tamaños, la cantidad de ternas ni los colores.
2. Hay a lo sumo 18 exteriores. En este caso no se restringen los tamaños de las rectas ni sus colores.

La prueba del caso 2 es asistida por cómputo.
La del caso 1 es a mano para $n\ge19$ y usa el caso 2 para tamaños menores.
El paso de una tabla o de cadenas al certificado es el de Reparto, §§2–3.
Usamos sólo sus condiciones suficientes, sin imponer la desigualdad de su §1.

## 2. Dos cadenas que comparten posiciones

Damos un complemento al §3 de Reparto.
Suponga que hay al menos una cadena ordinaria y además dos cadenas de una sola etiqueta,
$u,v$ positivas, en colores $A,B$ distintos, respectivamente.
Se piden las mismas sumas por nivel y color.
Para las dos últimas cadenas juntas basta reservar **dos** capacidades distintas
de valor al menos $u+v+1$. Las demás cadenas conservan sus exigencias.
Además, por cada color pedimos tantas rectas como cadenas suyas
y una recta adicional en el color $B$.

En lugar de esos dos bloques, a la izquierda de todos los demás colocamos un bloque de tamaño dos hasta la fila $s=u+v+1$.
Usamos el orden de filas decreciente en masa, $s=1,\ldots,n$.
En sus dos posiciones ponemos

- $(2,0)$ en las primeras $u$ filas,
- $(1,1)$ en la fila siguiente,
- $(0,2)$ en las $v$ que siguen.

La primera columna tiene color $A$ y la segunda, color $B$.
Las dos transiciones internas pierden cero o una unidad en cada prefijo.
A la salida del bloque dejamos un uno en la segunda columna.
Como antes, si no es el último bloque que pierde en ese paso, la unidad retirada va a una columna auxiliar a su derecha.
Esa columna auxiliar queda inmediatamente después de las otras dos.
Si es el último en perder, se elimina la unidad.
Desde entonces son unidades sueltas. La segunda columna se mantiene en su color mientras esté activa, salvo a lo sumo un cambio después del primer uno final.
El resto se construye como en Reparto.

Se han fijado un uno del primer color y dos del segundo.
Son justamente las obligaciones adicionales a las cadenas ordinarias.
Al distribuir los demás unos, el último intervalo de la segunda columna puede cambiar una vez de color.
Si ese cambio requiere desdoblarla, la parte anterior, incluido el uno de la transición interna, queda en la columna del segundo color.
La otra está vacía durante las transiciones internas.

**Cantidad de columnas de color uno.**
En las dos posiciones iniciales, incluidos los desdoblamientos, y la auxiliar
se usan a lo sumo tres de ese color.
En efecto, la primera posición queda fija y la segunda y la auxiliar
usan a lo sumo una columna de color uno cada una.
Para recuperar la cota de $n-1$ basta una posición ordinaria siempre vacía.
Existe porque hay alguna cadena ordinaria.
En cualquier paso con una pérdida ordinaria, el último bloque afectado es ordinario.
Al eliminar su unidad deja una posición auxiliar que nunca usará.
Como cada columna de color uno utilizada tiene un uno, también se conserva la cota $b_1$.

## 3. Control exhaustivo de las cadenas para hasta 18 exteriores

Basta tratar los perfiles con alguna recta de tamaño al menos tres en cada color.
Los otros cumplen Reparto. En particular $n\ge5$ y $Q$ tiene rango tres.

[Programa C++17](control_perfiles_colores.cpp) y [registro](perfiles_colores.log).
Compile con aserciones activas.

~~~sh
clang++ -O3 -std=c++17 control_perfiles_colores.cpp -o verificar_perfiles
./verificar_perfiles
~~~

**Cobertura.** La función `visitar` añade tamaños $l\ge3$ en orden no creciente.
Cada tamaño descuenta $\binom l2$ del saldo inicial $\binom n2$.
En cada nodo se completan los pares restantes con parejas y se considera ese perfil.
El primer tamaño $K$ es menor que $n$. Los demás son a lo sumo $n+1-K$
por la intersección con una recta máxima.
Para el segundo tamaño $M$ se pide
$$
 b\ge n,\qquad b\ge(K-1)(M-1)+2,\qquad
 \sum_{C\ne C_0}\binom{|C|-1}2\le\binom{n-K}2 ,
$$
donde $C_0$ es la recta máxima apartada.
Las primeras dos cotas son las de Reparto, §5.
La última cuenta pares fuera de $C_0$.
Son necesarias y no se supone que sean suficientes para la realizabilidad.

La función `repartir` recorre todas las multiplicidades por color de cada tamaño desde tres.
Se permite renombrar los colores para que el primer máximo sea al menos el segundo.
Cuando coinciden se recorren ambas orientaciones de los perfiles distintos.
No se necesita fijar el color de las parejas porque sólo aumentan los unos disponibles
y el argumento de posiciones vale en ambos colores.

**Certificado.** La función `probar` busca cadenas por §4 de Reparto.
Atiende una vez cada color, luego prioriza el de más niveles pendientes
y en empate el de mayor suma pendiente. En igualdad completa usa el primero.
Si falla con máximos iguales prueba también invertir el orden de las dos primeras rondas.
Cuando quedan menos de cuatro capacidades y un nivel por color intenta usar §2.

La parte final de `probar` verifica por separado las cadenas halladas.
Comprueba los pagos positivos estrictamente decrecientes de cada cadena,
las sumas por nivel iniciales y las cantidades de unos forzados.
Forma la lista de capacidades requeridas, con la primera etiqueta duplicada.
Para §2 comprueba que existe alguna cadena ordinaria y sustituye las dos últimas
por el pedido doble común.
Al ordenar los pedidos de mayor a menor, el de índice $j$ desde cero
debe ser a lo sumo $n-1-j$. Esto da una asignación inyectiva explícita.
No se necesitan afirmaciones de éxito del algoritmo fuera de la enumeración.

Se verificaron 6 026 177 perfiles con orientación y multiplicidades de tamaños desde tres.
En 660 se utilizó el bloque compartido.
En uno con 17 exteriores se utilizó el segundo orden.
Las cifras por tamaño figuran en el registro.

## 4. Huecos con dos colores

En adelante ordenamos las filas por suma creciente, de $r=0$ a $r=n-1$.
Un estado es una lista que empieza en cero y crece por saltos de cero o uno.
Cada prefijo debe ser un estado. Dados dos estados $A\le B$, queda un hueco $d=B-A$.

Recordemos un caso de [Capas del hueco](CAPAS_DEL_HUECO.md), §1.
Si se disponen de $p\ge n-1$ unos de un color y se desean $x$ doses de ese color,
con $2x+p\le\sum d_r$, se pueden colocar los doses gastando a lo sumo $p$ unos.
Mientras falten doses, avance desde el estado actual $U$ a $\min(B,U+2)$
si las filas que recibirían dos no superan el pedido.
Si lo superan llegue sólo a $\min(B,U+1)$ y tome en la segunda capa
exactamente tantos aumentos como doses falten. Esto forma una sola columna.

Para ver que se puede tomar una capa parcial, ordene las filas que suben una unidad.
Entre vecinas iguales suba primero la de índice mayor.
Entre vecinas de valores distintos suba primero la de índice menor.
Es una orientación de aristas de un camino, sin ciclos.
Si una sola de las vecinas debe cambiar, ambos extremos verifican la relación.
Así cualquier prefijo de un orden compatible sirve.

Cada fila gasta a lo sumo un uno, pues al gastarlo se agota o se termina la etapa.
Si no quedan filas de altura dos y faltan doses, el coste inicial del hueco
sería a lo sumo dos veces los doses puestos más $n-1$.
En efecto, cada fila positiva restante no gastó todavía un uno.
Eso contradice la hipótesis de masa.
La etapa reduce el máximo del hueco al menos en uno por columna.

Podemos aplicar la etapa sucesivamente a dos colores con al menos $n-1$ unos cada uno.
Al final colocamos los unos de los dos colores por capas de altura uno.
Una capa puede partirse en dos columnas por el orden anterior si cambia el color.
Por tanto en total se usan a lo sumo $\max d_r$ columnas **de cada color**.
Cada columna puesta contiene un uno, porque empieza en cero y sus cambios tienen valor absoluto a lo sumo uno.

## 5. Dos rectas de tamaños arbitrarios

Sea $n\ge19$.
Si hay a lo sumo una recta de tamaño al menos tres, sirve Reparto.
Si todas tienen a lo sumo tres, se tiene $J=3$ para dos colores y basta $b\ge n$ en su criterio.
En adelante apartamos dos de tamaños máximos $K\ge M\ge3$, con $K\ge4$.
Las demás son parejas y ternas.

Una recta de tamaño $l$ se puede pagar con la columna de su color
$$
                       (r-n+l)^+,\quad 0\le r<n .
$$
Coloque una a la izquierda y la otra a la derecha.
Escriba $A$ para la columna izquierda, $B$ para el estado $r$ menos la derecha.
Ambos son estados. Con $k=n-K$, $j=n-M$ se tiene
$$
 d_r=B_r-A_r=r-(r-k)^+-(r-j)^+ .
$$
El hueco crece de uno en uno hasta $k$, queda constante hasta $j$
y decrece de uno en uno hasta $u=n+1-K-M\ge0$.
Si no quedan ternas basta llenarlo con los unos, como en §4.

**Incidencias.** Si quedan ternas, $u\ge1$, pues en la unión de las dos rectas
cada otra recta contiene a lo sumo dos puntos.
También $k\ge M\ge3$. Probamos $b\ge2n-1$.

- Si $3\le k\le n/2$, hay $Kk$ pares que unen una recta máxima con su exterior.
  Las repeticiones al contar sus rectas cuestan a lo sumo $\binom k2$.
  Una recta que la corta en un punto y tiene $c$ exteriores repite $c-1\le\binom c2$.
  Luego $b\ge1+k(n-k)-\binom k2$. Esta cota cóncava en $k$
  alcanza $2n-1$ o más en ambos extremos para $n\ge19$.
- Si $K<n/2$ y $K\le6$, aparte las dos rectas.
  Las demás cubren a lo sumo tres pares cada una. Así $b\ge2+(\binom n2-30)/3\ge2n-1$.
- Si $7\le K<n/2$, cuente de nuevo los $K(n-K)$ pares mixtos.
  Salvo la segunda recta, cada otra cubre hasta dos. La segunda cubre hasta $M-1$.
  Así $b\ge1+(K(n-K)-(K-3))/2$. La cota es cóncava en $K$
  y alcanza $2n-1$ o más en $7$ y $n/2$.

Entre las rectas restantes cada color proporciona tantos unos como rectas suyas
y tantos doses como ternas suyas. Algún color tiene al menos $n-1$ unos porque
$b-2\ge2n-3$. Si ambos los tienen sirve §4.
Si sólo uno los tiene, llámelo abundante.
Al otro le quedan $p\le n-2$ unos y $x\le p$ doses.
Basta colocar estos $x$ doses con a lo sumo $p$ unos.
Después colocaremos los doses abundantes por §4 y los unos de ambos colores.
Las igualdades de masa están garantizadas porque cada recta paga $\binom l2$.

**La columna adicional.** Con $x=0$ no hace falta.
Si $x>0$ y $p\ge2$, use la recta de tamaño $K$ a la izquierda y ponga
$$
       f=\min(k,n-1-x),\qquad g=f+x-1.
$$
Si $x=n-2$, use en cambio $f=2$, $g=n-1$.
Esta excepción exige $u\ge2$. Con $u=1$ queda a lo sumo un punto fuera de la unión
de las dos rectas y toda terna restante debe pasar por él y por un punto
de la segunda recta. Por tanto habría a lo sumo $M<n-2$ ternas restantes.

Ahora $2\le f\le k\le g$. Coloque inmediatamente después de la primera columna
una de valor dos en $f,\ldots,g$, uno en $f-1$ y, si existe, en $g+1$,
y cero en las demás filas. Cabe en el hueco porque $d_r\ge2$ en $2,\ldots,n-2$,
$d_r\ge1$ en las filas positivas y en la excepción $d_{n-1}\ge2$.
Las subidas llegan hasta $k$, donde $A$ es constante.
Las bajadas son posteriores, cuando $A$ sube de uno en uno.
El nuevo prefijo es un estado. Se gastaron uno o dos unos.

**Un único uno y un único dos.** Si $p=x=1$ y alguna recta apartada tiene ese color,
póngala a la izquierda. Escriba $k'=n-l$ para esa recta de tamaño $l$.
En su columna reemplace los valores de $k',k'+1$ por uno y dos.
Eran cero y uno. El cambio neto añade sólo el dos. El uno del color escaso queda para la etapa binaria.
Se conserva el estado y cabe porque $d$ es positivo en ambas filas.

Si ambas apartadas tienen el color abundante, agrupe sus entradas positivas en una
sola columna no decreciente al final de las filas, con ceros al principio.
Hay $K+M-2\le n-2$ entradas y están representados todos los valores desde uno hasta $K-1$.
Es un estado. La columna opuesta se dedica a la terna del otro color, con uno y dos en las dos últimas filas.
El hueco es no negativo. Sólo hay que comprobar esas filas y la suma allí
es a lo sumo $K+1\le n-2$ porque $n\ge K+M$.
Para los doses restantes siguen disponibles al menos $n-1$ unos abundantes.

**Número de columnas.** En el esquema original $\max d_r=n-K\le n-4$.
Al insertar una columna o ampliar la izquierda el hueco sólo disminuye.
Con las dos exteriores y a lo sumo una adicional, §4 usa a lo sumo $n-1$ por color.
En la variante agrupada hay dos columnas exteriores y la derecha aporta
uno y dos en las dos últimas filas. El hueco tiene máximo a lo sumo $n-3$.
Cada columna utilizada tiene un uno, así que también rige la cota por $b_1$.
Se completa con las columnas nulas de color uno necesarias. Esto prueba el caso 1.

## 6. Revisión

[Informe de las dos vueltas](REVISION_DOS_RECTAS_Y_TERNAS.md).
La revisión por otra instancia de IA repitió la enumeración finita con un programa propio.
También reconstruyó 15 074 tablas de los casos compartidos y verificó la construcción
de §5 en 17 528 868 combinaciones para 19 y 20 exteriores.
Estos dos últimos controles no intervienen en la prueba.
