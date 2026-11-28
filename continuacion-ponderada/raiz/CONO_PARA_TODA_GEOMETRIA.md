# Una región de pesos válida para cada geometría de rango tres

Sea $S$ cualquier espacio lineal finito de rango tres.
Elijamos una recta terminal $L$ y enumeremos sus exteriores como $v_1,\ldots,v_s$.
No hace falta ordenar sus pesos. Escribamos $a_i=w_{v_i}$.
Sea $c$ el mayor peso de un punto de $L$.
Sea $r$ el máximo tamaño de una recta distinta de $L$, menos uno.
Para cada $i\ge2$ pongamos
$$d_i=\gcd\{w_x:x\in L\cup\{v_i,\ldots,v_s\}\}.$$
Formemos la lista $(c,a_{i+1},\ldots,a_s)$.
Sea $B_i$ la suma de sus $r$ mayores entradas o de todas, si hay menos.

**Teorema.** Supongamos $a_i+d_i\ge B_i$ para $2\le i\le s$.
El vector $h$ del dual admite un ideal puro.
El primer peso $a_1$ es completamente libre.
Admitimos cualquier cantidad de puntos y cualquier incidencia genuina en $S$.

**Prueba.** Eliminemos los exteriores en el orden enumerado, terminando en $L$.
En la transición siguiente sea $v_i$ el próximo centro.
Un grupo ajeno a su grupo pertenece a una recta que contiene $v_{i-1}$.
Esa recta difiere de $L$ y tiene a lo sumo $r$ puntos posteriores.
Contiene a lo sumo un punto de $L$ y ninguno puede ser $v_i$.
Su peso está acotado por $B_i$. El divisor posterior es $d_i$.
Se aplican así todas las hipótesis del [criterio de filas sucesivas](GRUPO_SIGUIENTE.md).
La última fila es el producto del intervalo de $v_s$ y la escalera de $L$.
Si $s=1$, ese producto basta desde el principio. $\square$

**Consecuencia sin recta elegida.** Ordenemos todos los puntos salvo uno como $v_2,\ldots,v_n$.
El punto omitido inicia la eliminación. Su peso puede ser cualquiera.
Sea $r$ el tamaño máximo de una recta, menos uno.
Supongamos que los pesos restantes son decrecientes.
Si $a_i\ge\sum_{h=1}^{\min(r,n-i)} a_{i+h}$ para $i\ge2$, existe una pila pura.
En efecto, cada grupo que evita $v_i$ contiene hasta $r$ de esos puntos posteriores.
La construcción termina en cuanto el resto sea colineal.

En particular, si cada peso duplica al siguiente, sirve cualquier geometría.
Para rectas de hasta tres puntos basta que cada peso sume los siguientes dos como mínimo.
También basta un cociente sucesivo de al menos $(1+\sqrt5)/2$.
En efecto, su inversa $u$ cumple $u+u^2=1$.
El margen del máximo común divisor permite más pesos en las desigualdades originales.

Los pesos muy separados sirven para descartar el molde de un único orden uniforme.
La pila aquí construida realiza la misma conjetura para esos pesos.
[Obstrucción del molde](../hall/PESOS_SEPARADOS.md)
