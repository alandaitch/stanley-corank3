# Posiciones fijas para las partes mayores con rectas de hasta tres puntos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Cada recta tiene a lo sumo tres puntos. Hay $n$ ordinarios de peso entero positivo común $w$ y $r\ge1$ marcas de pesos enteros múltiplos de $w$, mayores que $w$. Dividimos por $w$ y escribimos $a_1\ge\cdots\ge a_r\ge2$ y $A=\sum a_i$.

**Teorema.** Si $n\ge4A+r$, el vector $h$ del dual de la expansión es una O-sucesión pura. No se restringen las ternas internas de marcas, su cantidad ni sus intersecciones. La prueba es a mano. El umbral es explícito.

Por ejemplo, se permiten pesos $1,2$ con cualquier geometría de ternas cuando hay al menos nueve puntos de peso uno por cada punto de peso dos. Con peso ordinario uno, los pesos de las marcas pueden ser enteros cualesquiera dentro del presupuesto total.

Basta el caso normalizado. Al dilatar cada exponente en un bloque de lado $w$ en los tres ejes, la serie $H(t)$ pasa a $[w]_t^3H(t^w)$, que es la pedida por el [cambio de escala](../h-salto/MT_DENSO.md). Las esquinas de un ideal puro de grado $D-3$ quedan en grado $wD-3$.

## 2. Preparar unidades en todas las contracciones de marcas

Tomamos $T=2A$. La palabra de pivotes empieza con $T$ ordinarios, sigue con todas las marcas en orden de índice y termina con los $n-T$ ordinarios restantes, salvo los dos últimos. Cada piso tiene el espesor del pivote y la masa de los puntos posteriores. Usamos el [balance por recta de IM, §2](INTERCALAR_MARCAS.md). La pieza final sobre los dos puntos es vacía.

En esta geometría cada terna pide una sola fusión de dos letras en el piso de la tercera. Se puede elegir qué letra actúa como pivote. Por (2) de IM la variación de serie para una terna de pesos $x,y,z$ es
$$
 -t^{D-x-y-z}[x]_t[y]_t[z]_t,\qquad D=n+A .
$$
Así basta pagar una vez cada terna, usando masas de letras posteriores sin repetir ninguna dentro de un piso. Para las de tres marcas usamos su primera marca como pivote. Para las de dos marcas y un ordinario usamos la primera de las marcas, fusionando la otra con una unidad. Cada piso de marca tiene suficientes unidades para ello porque $n-T\ge2A+r$ y cada marca posterior aparece a lo sumo en una de las ternas por el pivote.

Para cada marca $i$, sean $d_i$ la cantidad de ternas de esa marca con otra marca y un ordinario, y $f_i$ la de ternas de esa marca con dos ordinarios. Por disjunción de rayos,
$$
 d_i\le r-1,\qquad 2f_i+d_i\le n .
$$
Ponemos $u_i=\min(T,f_i)$. Pagamos $u_i$ de esas últimas ternas en los primeros $u_i$ pisos del prefijo, con pivote ordinario y fusión de la marca $i$ con una unidad. Las $f_i-u_i$ restantes piden parejas de unidades en el piso de la propia marca. Las elecciones de las distintas marcas son independientes por el balance. Solo las ternas de tres ordinarios quedan pendientes.

En el piso de la marca $i$ llamamos marcadas a las partes que llevan una o dos marcas posteriores. Cada una es una marca sola, una marca con una unidad o dos marcas reunidas. El número de partes unitarias ordinarias sueltas es al menos
$$
 n-T-d_i-2(f_i-u_i)\ge T . \tag{1}
$$
Si $f_i\ge T$, se usa $2f_i+d_i\le n$. Si $f_i<T$, se usa $n\ge2T+r$. Las demás partes puramente ordinarias miden dos.

## 3. Las posiciones

En cada piso de marca ordenamos sus partes marcadas de mayor a menor tamaño $P_1\ge\cdots\ge P_l$. Para cada $j$ fijamos el comienzo de $P_j$ en
$$
 s_j=2\sum_{h<j}a_h .
$$
En efecto, $P_j\le2a_j$. Las primeras $j$ partes usan marcas distintas y cada una contiene al menos una de peso no menor que la mitad de su tamaño. Los intervalos prescritos caben en las primeras $2A$ unidades de masa. Rellenamos los huecos entre ellos con unidades, disponibles por (1), y después ponemos el resto de partes puramente ordinarias. No necesitamos que $l$ sea el mismo en dos pisos.

Sea $b$ el peso de la marca siguiente. La ventana para un corte nuevo $x$ es $[x,x+b]$. Una parte anterior de tamaño $h$ que empieza en $s$ prohíbe únicamente los cortes estrictamente en $(s,s+h-b)$. En efecto, una ventana sin testigo queda estrictamente dentro de una parte. Como los cortes son enteros, para $h\le b+1$ no hay prohibición.

Si $P_j>b+1$, cada una de las primeras $j$ partes marcadas es una pareja de marcas, pues ningún peso restante supera $b$. Cada miembro de esas parejas pesa al menos $P_j-b$. Después de borrar la siguiente marca quedan al menos $2j-1$ de esos miembros. En el piso nuevo cada parte contiene a lo sumo dos marcas. Hay por tanto al menos $j$ partes marcadas de tamaño $P_j-b$ o mayor. En particular la de índice $j$ empieza en $s_j$ y llega al menos a $s_j+P_j-b$. Cubre todo el intervalo prohibido por $P_j$.

Esto verifica simultáneamente la ventana para todas las partes en cada transición entre marcas. No se fijan las identidades de las marcas de una posición a otra. La última marca deja solo unidades y parejas, de modo que admite como piso siguiente cualquier composición entera de la masa requerida al borrar una unidad.

## 4. Los pisos de pivote ordinario

En el piso $s=1,\ldots,T$ del prefijo reservamos para cada marca $i$ un intervalo fijo de tamaño $a_i+1$, en el orden de índices. Se usa como una sola parte si $s\le u_i$ y como dos partes $a_i,1$ en caso contrario. El resto son $n-s-r$ unidades, antes de las fusiones de parejas ordinarias. Tras las marcas borradas, en cada piso del sufijo solo hay unidades antes de esas fusiones.

Sea $V$ el número de ternas enteramente ordinarias. Se tiene $3V\le\binom n2$. La suma de las cantidades de unidades libres de prefijo y sufijo es $\binom n2-rT-1$, pues en el sufijo se llega hasta dos letras. En cada fila caben tantas parejas como la mitad entera de las unidades libres. Hay $n-2$ filas de pivote ordinario. La pérdida por paridad es a lo sumo una unidad por fila. Excluimos también la única pareja del último piso de masa dos para conservar dos partes en él. Por tanto la capacidad es al menos
$$
 \frac{\binom n2-rT-n-1}{2}.
$$
Basta $rT+n+1\le n(n-1)/6$. Se tiene $r\le A/2$, $T=2A$ y $n\ge4A+r\ge9$. Así $rT\le A^2\le n^2/16$ y $n^2/16+n+1\le n(n-1)/6$ desde $n\ge12$. Para $n=10,11$ se tiene $A=2,r=1$ y sirve directamente $rT=4$. En $n=9$ también $A=2,r=1$. Las cantidades libres son $7,6,5,4,4,3,2$ y aun excluyendo la última pareja dan trece posiciones, suficientes para $V\le12$.

Hacemos las $V$ parejas dentro de las porciones libres de esas filas, sin solapamientos. Los pasos de pivote ordinario dentro del prefijo o del sufijo cumplen la ventana. Una parte de tamaño dos no prohíbe cortes enteros. Los intervalos de marcas no cambian sus extremos. Si se abre uno, su corte interior alcanza el extremo anterior en una unidad. Al pasar del prefijo al primer piso de marca, toda parte anterior mide a lo sumo $a_1+1$, así que no se prohíbe ningún corte entero.

En el prefijo y los pisos de marca hay al menos dos partes por (1) o por $n-T-r\ge2A$. En el sufijo solo se usan unidades y parejas, sin fusionar las dos últimas unidades en el piso final.

De este modo se completan las ventanas y la serie. Las esquinas al final del espesor de cada piso no vacío tienen grado $D-3$. El ideal es puro. $\square$

## 5. Qué falla sin reservas

Ordenar directamente las partes marcadas sin dejar huecos no garantiza el mismo argumento. Si en un piso hay varias parejas de marcas y en el siguiente se abren, el inicio de la parte $j$ puede retroceder más de lo necesario para cubrir el intervalo prohibido anterior. Las unidades reservadas permiten fijar esos comienzos de antemano. Si los pesos de las marcas no son múltiplos de $w$, una ventana de ancho $b$ sí puede caer estrictamente en una parte de ancho $b+w$ cuando cambia el residuo de los cortes. Aquí se usa la divisibilidad.

[Revisión independiente](REVISION_POSICIONES_FIJAS.md).
