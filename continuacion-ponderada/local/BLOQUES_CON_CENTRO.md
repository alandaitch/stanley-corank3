# Bloques sobre rectas de un fondo ponderado

Partamos de una geometría inicial $F$ con pesos enteros positivos arbitrarios.
Los puntos agregados se reparten en bloques sobre rectas designadas distintas.
Cada recta designada sólo contiene su bloque y puntos del fondo.
Fuera de ellas, ninguna recta larga contiene dos puntos agregados.
Las rectas que sólo tocan el fondo no tienen restricciones.

**Teorema de extensión.** Sea $G_i$ la masa de $F$ en la recta del bloque $i$.
Ordenemos los bloques por $G_i$ decreciente y completemos uno antes del siguiente.
Dentro de cada bloque podemos escoger cualquier orden.
Suponemos compatible la primera contracción con algún certificado de $F$.
Si $F$ tiene rango menor que tres, esta condición desaparece.
Después de insertar $q$ de peso $w$, consideremos la contracción del punto siguiente.
Cada grupo del fondo fuera de su recta designada debe tener masa máxima $w+1$.
Entonces el espacio ponderado final admite un ideal puro para su dual.

**Demostración.** Usemos las siguientes filas de contracción en todas las etapas.
Los puntos de bloques terminados van primero, individualmente, en su orden de inserción.
Sea $S$ su masa. El bloque actual ya contiene masa agregada $h$.
A continuación va la parte de masa $h+G_i$, omitiéndola si es nula.
Finalmente van los grupos restantes del fondo, con cualquier orden de sus partes.
Todas son particiones verdaderas por las hipótesis sobre rectas.
La compatibilidad inicial se pide para una fila de la forma indicada.

Los cortes del prefijo de masa $S$ se mantienen en la fila siguiente.
Tras consumir $q$, el nuevo prefijo tiene masa $S$ si continuamos en el bloque.
En caso de cambio tiene masa $S+h+w$.
Cualquier corte viejo fuera del prefijo vale $c=S+h+u$, con $u\ge G_i$.
En el mismo bloque, su traslado $c+w$ alcanza el comienzo del tramo final.
Al cambiar, $c+w=S+h+w+u$ también llega al tramo final, pues $G_{i+1}\le G_i$.
Si $c+w$ es un corte, sirve inmediatamente.
Si queda dentro de un grupo final, lo redondeamos hacia abajo.
La pérdida es como máximo la masa de ese grupo menos uno, por tanto hasta $w$.
Por consiguiente encontramos un corte nuevo en la ventana $[c,c+w]$.
Ese corte es propio. En efecto, no supera $c+w$, menor que el nuevo total.
Además lo precede o bien el prefijo completo, o bien la parte que acaba de recibir $q$.
Ambos casos dejan una frontera positiva.

Cuando $F$ tiene rango bajo, empezamos en la primera inserción que alcanza rango tres.
El punto nuevo es coloop de esa restricción simplificada.
Su contracción tiene como individuales todas las clases anteriores.
La escalera admite el orden prescrito y su prisma inicia la construcción.
Después las inclusiones anteriores justifican la pila.
La [identidad de eliminación y contracción](../raiz/MARCAS.md) demuestra el resultado. $\square$

## Una clase compartida y cualquier cantidad de bloques

Sea ahora $F=Q\cup\{p\}$ con pesos unitarios en $Q$ y peso $a$ en $p$.
Las rectas designadas pueden pasar por $p$ o evitarlo, en cualquier combinación.
Cualquier recta no designada que toque un bloque debe ser ordinaria o triple.
Una de esas triples contiene un punto agregado y dos clases del fondo.
Puede contener $p$ como una de ellas.
La geometría de $Q\cup\{p\}$ es arbitraria.

**Corolario.** Supongamos que cada punto agregado pesa al menos $a$.
Con $a=2$, el dual tiene un certificado puro sin hipótesis adicional.
Para cualquier $a$, basta que D″ del [tablero de rayos](../raiz/TABLERO_DE_RAYOS.md) termine en $F$.
Si $F$ tiene rango menor que tres, no se necesita ningún tablero.
Cuando $p$ sólo está en rectas ordinarias fuera de las designadas que encuentran bloques,
basta que cada peso agregado alcance $\max(1,a-1)$.

En efecto, ningún grupo final de fondo tiene masa superior a $\max(a+1,2)$.
Cuando $p$ siempre va solo fuera de las designadas, el máximo baja a $\max(a,2)$.
Así se cumple la condición entre todas las filas. Sólo resta la semilla de rango tres.

Sea $W=|Q|$, $N=a+W$, y $r$ la mayor cardinalidad de un rayo de $p$.
Si la primera recta designada contiene $p$, tiene masa $a+g$ con $g\le r$.
La semilla de rayos cumple $Z\le W-r$, y por tanto $Z\le N-a-g$.
Su fila empieza con $a+g$. Los demás grupos pesan hasta dos.
Cualquier ventana $[X,N-Z]$ tiene dos enteros y alcanza el tramo posterior al primer grupo.
Así contiene un corte propio.

Si la primera recta evita $p$, escribamos $g$ para su número de puntos unitarios.
En la contracción, coloquemos primero su grupo y último el de $p$.
Este grupo final contiene $d\le1$ puntos unitarios y pesa $a+d$.
Las demás partes pesan uno o dos. Se necesitan las cotas
$$ X\le W-d,\qquad Z\le N-g.$$
La semilla del tablero de rayos las satisface tras permutar sus ejes.
En efecto, antes de permutar cumple $Z_0\le W-r$ y $X_0\le N-K$.
Aquí $K$ es la mayor exterior y alcanza $g$. También $r\ge d$.
Las dos desigualdades garantizan solapamiento de la ventana con el tramo intermedio.
Si sólo alcanza su extremo, ese extremo es un corte; dentro rigen los saltos de dos.
Si $g=0$, el extremo cero nunca pertenece a la ventana.
En rango tres, la escala tiene al menos dos grupos.

Cuando $a=2$, la [semilla de una clase doble](RECTA_MAS_UN_CENTRO.md) también sirve en ambas orientaciones.
Tiene dos ejes simultáneamente acotados por los complementos de las dos mayores masas de rectas.
En el caso P basta uno de ellos. En el caso N se asignan a sus dos grupos extremos.
Así el resultado con una clase doble vale en cualquier geometría del fondo. $\square$

El [generador](bloques_con_centro.py) construye filas auténticas y comprueba sus coeficientes.
Incluye bloques de ambas clases y triples que contienen al centro compartido. [Registro](bloques_con_centro.log)

La [auditoría por geometrías proyectivas](../geometry/rev_bloques_centro.py) controló dos órdenes de los bloques.
Reconstruyó 9.379.729 monomios en 90 geometrías. [Registro](../geometry/rev_bloques_centro.log)
