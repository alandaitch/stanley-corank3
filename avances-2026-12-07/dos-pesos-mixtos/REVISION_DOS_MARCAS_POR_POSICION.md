# Revisión independiente de dos marcas por posición

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [DOS_MARCAS_POR_POSICION](DOS_MARCAS_POR_POSICION.md). Revisé a mano el presupuesto de espacio, las ventanas y el uso de [POSICIONES_PAREJAS](POSICIONES_PAREJAS.md), abreviada PP. No usé cómputo.

## 1. Reservas

En PP, §§2 y 3, la cota de peso total solo se usaba al llenar los huecos de aquella construcción. Las estimaciones previas de unidades y las de capacidad para ternas libres usan $n\ge3r$. En efecto, para $r\ge2$ se cumple $n\ge2T+r-1$ con $T=r-2$. El número de unidades en partes marcadas es $d'\le d_i$ y el de parejas ordinarias es $(f_i-T)^+$. Si $f_i\ge T$, la cota $d_i+2f_i\le n$ da $U\ge T$. Si $f_i<T$, basta $n-T-d'\ge T$.

Revisé también las capacidades de PP. Para $n\ge11$ se usa $n^2-9n-18\ge0$. En el intervalo de cinco a diez ordinarios, el caso de prefijo positivo solo añade $r=3$ con nueve o diez ordinarios. Las capacidades son trece y dieciocho. En el caso de una sola marca se incluye la excepción de PP, §3. Si $n=3$ y los tres ordinarios son colineales, se hace el producto de su escalera por el intervalo de la marca. No alcanza la capacidad ordinaria de parejas en esa excepción.

## 2. Cota del bloque incompleto

Sea $k$ la cantidad de parejas fusionadas de marcas en un piso. El número de bloques es
$$
 k+\left\lceil\frac{r-i-2k}{2}\right\rceil=\left\lceil\frac{r-i}{2}\right\rceil=l.
$$
La elección de la parte incompleta se hace entre todas las partes con una sola marca, contando en su tamaño la unidad adicional si la hubiera. La de menor masa no puede quedar antes que un bloque de dos partes. En efecto, la primera parte de este último pesa al menos lo mismo y tiene preferencia en el empate. Así, si la incompleta no es la última, detrás hay una pareja fusionada de masa al menos $2B$. Se deduce $2B\le M+1$, luego $B\le D+1$.

En $G+d'$ un bloque anterior al último contribuye $2(M+1)$ menos el peso de sus marcas. Con dos marcas el coste es a lo sumo $2(D+1)$. Con una sola es a lo sumo $2(D+1)+B\le3(D+1)$ por la implicación anterior. El último bloque aporta únicamente sus unidades adicionales, a lo sumo dos. Con $l\ge1$ resulta
$$
 G+d'+T\le(2l-1)(D+1)+2+r-2
 \le(D+2)r-(D+1).
$$
Si el incompleto queda último no hace falta ninguna cota de $B$ en función de $D$. Con $l=0$ no hay huecos. Para $l\ge1$ se cumple $l-1\le T$. Se pueden gastar primero las parejas en los huecos y pagar las paridades con $U$. Si se agotan las parejas ya basta el presupuesto de masa.

## 3. Ventanas

Si una parte previa mide $h>b+1$, no puede pertenecer a un bloque con dos partes. Es una fusión de dos marcas. Su índice $j$ en el orden de bloques obliga a que cada uno de los primeros $j$ empiece con una fusión de masa al menos $h$. Hay $2j$ marcas de peso al menos $h-b$ y sobreviven por lo menos $2j-1$ al borrar la siguiente. En la fila nueva ocupan por lo menos $j$ bloques distintos. En cada uno, incluso en el incompleto, la primera parte alcanza al menos $h-b$. Tras ordenar está cubierta por la primera parte del bloque $j$ la totalidad del intervalo abierto prohibido. Su corte interno, cuando existe, queda fuera del abierto.

Las demás partes, incluidas las parejas de ordinarios usadas en huecos, no impiden cortes de la retícula entera. La entrada y la salida de los pisos de marca siguen las de PP. No se fusionan las dos partes de un bloque por el hecho de compartir posición. Se conserva el balance y la dilatación final respeta las hipótesis de divisibilidad. El resultado no elimina esa condición.
