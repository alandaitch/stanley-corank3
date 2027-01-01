# Reservar espacio para dos marcas en cada posición

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con rectas de hasta tres puntos. Hay $n$ ordinarios de peso entero positivo común $w$ y $r\ge1$ marcas de pesos múltiplos de $w$, mayores que $w$. Después de dividir por $w$, los pesos de las marcas están entre $B$ y $M=B+D$ inclusive, con $B\ge2$ y $D\ge0$ enteros.

**Teorema.** Basta que
$$
 n\ge\max(3r,(D+2)r)
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura. La prueba es a mano. No se restringen las ternas. En particular con $n\ge3r$ se admiten pesos de marcas $Bw,(B+1)w$ con $B$ arbitrariamente grande.

La cota usa la amplitud de los pesos mayores. El paso clave es que una posición común puede alojar dos partes sucesivas, con un corte entre ellas, cuando se deshace una pareja de marcas.

## 2. Las filas

Usamos [POSICIONES_FIJAS](POSICIONES_FIJAS.md) con el prefijo de [POSICIONES_PAREJAS](POSICIONES_PAREJAS.md). Para una sola marca ya basta el mismo procedimiento con $T=0$ y $n\ge3$, pues no hay que reservar posiciones. Si $n=3$ y los tres ordinarios son colineales, se usa el producto de POSICIONES_PAREJAS, §3. En adelante $r\ge2$.

Normalizamos por $w$. Ponemos $T=r-2$ pivotes ordinarios, luego todas las marcas por pesos no crecientes y por último los demás ordinarios salvo dos. Conservamos las fusiones de esas notas. Solo cambiamos el orden de partes en cada piso de marca. Cada parte marcada contiene una marca, una marca y una unidad, o dos marcas. En el piso de la marca de índice $i$ hay $r-i$ marcas en esas partes y $n-T$ unidades en total. Escribimos $d'$ para la cantidad de unidades en partes marcadas. Quedan $H$ parejas ordinarias y $U$ unidades sueltas, donde
$$
 2H+U=n-T-d',\qquad U\ge T .
$$
La segunda desigualdad y la capacidad para las ternas ordinarias del prefijo y sufijo son las de POSICIONES_PAREJAS, §§2 y 3. Allí solo necesitan $n\ge3r$.

### Agrupar sin fusionar

Cada parte con dos marcas forma un bloque por sí sola. Agrupamos de dos en dos las partes con una marca. Si hay un número impar de ellas queda un bloque incompleto con una sola parte de una marca. En los bloques con dos partes ponemos primero la de mayor masa. **Conservamos el corte interno de cada uno**. No hay fusiones adicionales.

Ordenamos los bloques por masa no creciente de su primera parte, dejando el incompleto al final de los empates de esa masa. Si hay $l=\lceil(r-i)/2\rceil$ bloques, ponemos sus comienzos en
$$
 s_j=2(M+1)(j-1),\qquad 1\le j\le l .
$$
Ninguno mide más de $2(M+1)$. Completamos los huecos entre bloques usando las parejas ordinarias y unidades sueltas.

Para comprobar el espacio supongamos $l\ge1$. Sea $G$ la suma de los huecos. Al sumar $G+d'$ se descuenta en cada uno de los primeros $l-1$ bloques solo el peso de sus marcas respecto de la anchura $2(M+1)$. El último bloque aporta a lo sumo dos unidades al cómputo de $d'$. Por cada bloque completo anterior al último, la diferencia es a lo sumo $2(D+1)$. Si el incompleto no está en último lugar, su primera parte mide al menos $2B$ cuando se ha elegido como incompleta la de menor masa entre todas las partes con una sola marca. En efecto, todos los demás bloques de dos partes empiezan con una masa al menos igual, con preferencia sobre él en los empates. Luego hay un bloque de dos marcas fusionadas detrás. Así $B+D+1\ge2B$ y $B\le D+1$. Para ese bloque incompleto la diferencia es a lo sumo $2(D+1)+B$. Elegimos siempre la parte incompleta como se acaba de indicar.

Por tanto
$$
 G+d'\le (2l-1)(D+1)+2\le (r-1)(D+1)+2\le n-T.
$$
En efecto $2l-1\le r-1$ y $(r-1)(D+1)+2+T\le(D+2)r$. Como hay a lo sumo $r-2$ huecos, basta gastar tantas parejas como quepan en ellos y completar con unidades. Si se agotan las parejas alcanza por masa. Si no se agotan, solo hay que pagar una unidad por cada hueco impar. Las partes que quedan se colocan al final. Para $l=0$ todo es ordinario.

## 3. La ventana

Al pasar al piso de la marca siguiente, de peso $b$, solo las partes anteriores de masa estrictamente mayor que $b+1$ pueden prohibir algún corte entero. Si una de ellas mide $h$, ha de ser una pareja fusionada de marcas, pues todas las marcas presentes pesan a lo sumo $b$. Ocupa por sí sola un bloque, digamos el de índice $j$. Por el orden de las primeras partes, los $j$ primeros bloques son parejas fusionadas de masa al menos $h$.

Cada una de sus $2j$ marcas pesa al menos $h-b$. Siguen presentes al menos $2j-1$ en la composición nueva. Puesto que **cada bloque** nuevo contiene a lo sumo dos marcas, hay al menos $j$ bloques nuevos con alguna marca de ese peso o mayor. En cada uno de ellos la primera parte pesa al menos $h-b$, pues si hay dos partes hemos colocado la mayor primero. Al ordenar, la primera parte del nuevo bloque $j$ cubre desde $s_j$ hasta al menos $s_j+h-b$. No hay ningún corte en el intervalo abierto prohibido. Esto incluye los cortes internos conservados.

Las demás transiciones de POSICIONES_PAREJAS siguen sin cambio. En la primera entrada desde el prefijo basta que las masas anteriores sean a lo sumo el peso de la primera marca más uno. La última marca deja solo unidades y parejas. El balance no se alteró y todas las esquinas tienen el grado pedido. La dilatación por $w$ termina la prueba. $\square$

## 4. Límite

Dentro de un bloque con dos partes el orden importa. Con $b=10$, una pareja anterior de pesos diez y nueve deja un intervalo prohibido de longitud nueve. Si en el mismo comienzo se ponen primero dos y después nueve como partes distintas, el corte tras dos viola la ventana. Al poner primero nueve ese corte queda en el extremo permitido. La masa total del bloque no basta como criterio.

Tampoco se elimina aquí la hipótesis de divisibilidad. Una parte de tamaño $b+w$ puede impedir cortes en un intervalo abierto de longitud $w$. Solo sabemos que ese intervalo no tiene cortes posibles cuando los comienzos y los cortes pertenecen a la misma retícula de paso $w$.

[Revisión independiente](REVISION_DOS_MARCAS_POR_POSICION.md).
