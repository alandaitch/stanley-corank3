# Una cota por dos rayos para cualquier geometría de rango tres

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres, con pesos enteros positivos $a_p$. Elegimos un primer punto $p_0$ de peso arbitrario. Ordenamos todos los demás por peso no creciente, rompiendo los empates una sola vez. Escribimos $U_q$ para los puntos estrictamente posteriores a $q$ en ese orden. No se incluye a $p_0$.

Para cada $p\ne q$, con $q\ne p_0$, repartimos $U_q\setminus\{p\}$ por las rectas que pasan por $p$. Sea $C(p,q)$ la suma de las dos mayores masas de esos grupos. Se cuentan los pesos de los puntos repartidos. Se completa con ceros si hace falta.

**Teorema.** Si para todos esos pares se tiene
$$
 C(p,q)\le 2a_q+1, \tag{1}
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. Se obtiene una pila de contracciones reales en un eje y se puede empezar por $p_0$.

**Corolario.** Sin mirar ninguna incidencia, basta que los pesos $a_1\ge\cdots\ge a_m$ de los puntos distintos de $p_0$ cumplan
$$
 \sum_{j>i} a_j\le 2a_i+1\qquad (1\le i\le m). \tag{2}
$$
En particular, basta $a_i\ge 3a_{i+1}/2$ para todo $i<m$. Si toda recta tiene a lo sumo $h$ puntos, en (2) puede limitarse la suma a los $2(h-1)$ términos siguientes. Para rectas de hasta tres puntos basta una razón de $27/20$ entre pesos consecutivos, con el mayor arriba.

En efecto, dos rectas por $p$ usan a lo sumo $2(h-1)$ puntos distintos de $p$. La serie geométrica de razón $2/3$ a partir de su primer término positivo de índice uno suma dos. Para $20/27$ la suma de las cuatro primeras potencias positivas es menor que dos.

La prueba es a mano. Se usa el criterio de [los dos extremos](../../continuacion-ponderada/hall/NUEVE_CON_POCAS_TRIPLES.md), con una elección del próximo punto que depende de los rayos. No se fijan todos los borrados por orden de peso.

## 2. Los extremos de una contracción

Borramos un punto $p$ de un conjunto de rango tres. La contracción da como partes las masas de los grupos de puntos restantes sobre las rectas por $p$. Ordenamos las partes con la mayor al principio y la segunda mayor al final. En el medio usamos un orden cualquiera. El piso tiene espesor $a_p$ y lleva la escalera de esa composición.

Si el resto ya tiene rango dos terminamos. De lo contrario, sea $q$ el siguiente punto a borrar y $b=a_q$. Llamamos $P_1\ge P_2\ge\cdots$ a las masas del piso de $p$ ordenadas por tamaño, y $R_1\ge R_2\ge\cdots$ a las del piso de $q$. Ambos tienen al menos dos partes. Basta
$$
 P_1\le b+R_1,\quad P_2\le b+R_2,\quad P_j\le b+1\quad(j\ge3). \tag{3}
$$
En efecto, si $W$ es la masa del primer piso, todo corte propio $l$ del segundo cumple $R_1\le l\le W-b-R_2$. El primer corte del primero no supera $l+b$. Su último corte es al menos $l$. Los saltos intermedios son de a lo sumo $b+1$. Por integralidad hay un corte en $[l,l+b]$.

Para verificar (3) basta dar a cada parte que exceda $b+1$ una parte distinta del segundo piso que mida al menos el exceso sobre $b$, usando a lo sumo dos partes del primero. Ordenar los dos máximos de cada lista solo mejora esas cotas.

## 3. Elección del siguiente punto

Supongamos elegido $p$ y sea $S$ el resto después de borrarlo. Suponemos que $S$ tiene rango tres. Sea $x$ el primero de $S$ en el orden inicial y $b=a_x$. Llamamos $X$ al grupo por $p$ que contiene a $x$. Los grupos de $S$ después de quitar a $x$ están incluidos en los que usa (1) para $p,x$. En particular, la suma de las masas de cualesquiera dos es a lo sumo $2b+1$. A lo sumo un grupo distinto de $X$ pesa más que $b+1$.

**Primera posibilidad.** Borramos a continuación $x$. El grupo $X$ tiene como testigo a $X\setminus\{x\}$ si este no es vacío. Es un grupo completo de la contracción por $x$, por la recta $px$. Para el posible grupo $Y\ne X$ de masa $M>b+1$, sea $c$ el mayor peso de un punto suyo. Si $M\le b+c$, sirve el grupo de la contracción por $x$ que contiene ese punto. Es distinto del testigo de $X$, pues un punto de $Y$ no está en $px$. Por §2 esto resuelve el paso si no hay $Y$ o si se cumple esa desigualdad.

**Segunda posibilidad.** Queda $M>b+c$. Sea $y$ el primer punto de $Y$ en el orden inicial, de peso $c$. Ahora elegimos a $y$ para el próximo borrado. El grupo $Y\setminus\{y\}$ es su propio testigo en la recta $py$. Hace falta controlar todos los demás con la ventana menor de ancho $c$.

Al aplicar (1) a $p,y$, la masa $M-c$ está contenida en un único grupo de puntos posteriores a $y$. Por eso
$$
 b+c+1\le M\le3c+1,\qquad b\le2c.
$$
Al aplicar (1) a $p,x$ junto con $Y$, cada uno de los demás grupos, después de quitar a $x$, tiene masa a lo sumo
$$
 2b+1-M\le b-c\le c.
$$
Así fuera de $Y$ solo $X$ puede requerir un testigo y su masa no excede $b+c$. En la contracción por $y$ le sirve el grupo de $x$, de masa al menos $b$. Es distinto de $Y\setminus\{y\}$ porque $x$ no pertenece a $py$. Se verificó (3) con el nuevo ancho $c$.

La elección vale en cada restricción que queda. El orden de las dos partes extremas del piso actual no depende del punto que se elegirá después. Por eso se pueden concatenar todos los pasos. Las ventanas dan el cierre por divisores, las esquinas al final de cada espesor tienen grado total igual a la masa original menos tres y la serie se obtiene por borrado y contracción hasta la recta final. Véase la [construcción de la pila real](../../RESULTADO.md). Esto prueba el teorema. $\square$

## 4. Por qué importa cambiar el punto

Consideremos un punto $p$ y otros seis puntos con pesos $81,54,36,24,16,10$. La única recta larga pasa por $p$ y los cinco de pesos menores que 81. La sucesión satisface (2) y la razón mínima de $3/2$. El primer piso tiene dos partes, de masas 140 y 81. Si después de $p$ se borra el de peso 81, el siguiente piso tiene cinco partes individuales, todas de peso a lo sumo 54. Haría falta un extremo de al menos $140-81=59$. En cualquier orientación falla la ventana. En cambio, el borrado siguiente de peso 54 deja la parte de masa 86 sobre la recta y el punto de peso 81. Son los testigos de §3.

Este ejemplo descarta un orden prescrito, no la existencia de una pila. Cuando tres grupos pesan más que el ancho de la ventana más uno, la comprobación por dos extremos puede dejar de alcanzar. El resultado no trata todos los perfiles de pesos.

[Revisión independiente](REVISION_DOS_RAYOS.md).
