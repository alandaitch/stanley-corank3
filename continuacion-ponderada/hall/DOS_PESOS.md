# Dos pesos sin rectas mixtas con dos puntos pesados

Sea $N$ una matroide de rango tres sin lazos.
Particionemos su simplificación en dos clases no vacías $H$ y $M$.
Los puntos de $H$ pesan $A$, y los de $M$ pesan $b$, con $A\ge b\ge1$.
Las rectas contenidas en una sola clase pueden tener cualquier longitud.
Supongamos que toda recta mixta con al menos tres puntos contiene un único punto de $H$.
Escribamos $k$ para la cantidad de puntos de $M$ sobre esa recta.
Pedimos $k\le1+\lfloor A/b\rfloor$.
Pedimos además que algún punto de $H$ sólo pertenezca a rectas mixtas con $k\le2$.
Las rectas mixtas ordinarias siempre tienen $k=1$.

**Teorema.** El vector $h$ del dual de $N$ es una O-sucesión pura.

En particular, sobre una simplificación con rectas de hasta tres puntos alcanza excluir un tipo.
Podemos tener rectas triples totalmente pesadas, totalmente livianas o con un único pesado.
Se excluyen solamente triples con exactamente dos puntos pesados.
El tamaño de la simplificación y los valores $A,b$ quedan libres.

## Dos identidades utilizadas

Para un polinomio dual de rango original tres y peso total $n$, invertimos grados respecto de $n-3$.
Denotamos esa inversión por $H^\vee(t)=t^{n-3}H(1/t)$.
Para rango original dos usamos el exponente $n-2$.

En el uniforme ponderado de rango tres quitamos las relaciones entre puntos diferentes de una recta.
La diferencia inversa entre el uniforme y la matroide es
$$H_U^\vee-H_N^\vee=\sum_{L:|L|\ge3}H_{U_{3,L}}^\vee.$$
A la derecha se toma el uniforme ponderado de rango tres sobre los puntos de $L$.
En efecto, los generadores perdidos tocan al menos tres puntos distintos de una recta única.
El peso exterior se cancela al invertir. La prueba completa está en RELAJACION.md.

Usamos también la fórmula exacta por intervalos de PRIVADAS.md.
Sea $P_i$ el prefijo ponderado, con índices de puntos desde cero.
Para un conjunto $K$ de ápices retenidos, pongamos
$$
 h_{ij}=P_j-P_i-\max\bigl(\{P_d-P_c:i\le c<d\le j,\ (c,d)\in K\}\cup\{0\}\bigr).
$$
Cada ápice eliminado $(i,j)$ contribuye la pérdida inversa
$[w_i]_t[h_{ij}]_t[w_{j+1}]_t$.
Aquí $[s]_t=1+\dots+t^{s-1}$, y $[0]_t=0$.

## Construcción

Ordenemos primero los $h$ puntos de $H$, terminando con el punto especial.
Después coloquemos los $l$ puntos de $M$ en cualquier orden.
En cada bloque conservemos los ápices de un certificado de su matroide restringida.
Cuando la restricción tiene rango a lo sumo dos, no conservemos ningún ápice interno.

Justifiquemos esta elección para cualquier bloque de rango tres.
Al ignorar el peso, su simplificación tiene certificado por el teorema del dual simple.
Todos los monomios maximales son del grado superior, tamaño del bloque menos tres.
Las tres variables pueden incluir variables ficticias de exponente cero.
Los ápices uniformes unitarios recorren todas las ternas de ese grado.
Tras multiplicar por el peso común, se dilata cada celda cúbica.
Los anchos de cada caja maximal se multiplican por el peso común.
Se obtiene un subconjunto de los ápices uniformes del bloque ponderado.
Su serie geométrica coincide con la dilatación matroidal, por la fórmula de rectas.

Las decisiones fuera de un bloque no afectan las pérdidas de sus celdas internas.
En efecto, cualquier subintervalo de un intervalo interno sigue dentro del bloque.
En rango tres, las pérdidas internas son las relajaciones de las rectas restringidas.
En rango dos, todo el bloque pertenece a una sola recta,
y eliminar todos sus ápices realiza la pérdida uniforme completa.
Para bloques de tamaño a lo sumo dos, no hay ápices internos.

Fijemos una fila $i$ correspondiente a un punto pesado $v_i$.
Las rectas mixtas por $v_i$ particionan los $l$ puntos livianos en partes de tamaños $k$.
Simulemos esas partes consecutivas en una copia del sufijo liviano.
Este orden de tamaños puede cambiar entre las filas.
Un grupo ocupa posiciones globales $r,r+1,\ldots,r+k-1$, todas al menos $h$.
Eliminemos los ápices $(i,j)$ con $r\le j\le r+k-2$.
Para $k=1$ no se elimina ninguno.
Entre dos grupos queda retenido un corte separador.
Conservemos todos los demás ápices fuera de los bloques.

## Cómputo de las pérdidas mixtas

Para $r\le j\le r+k-2$, afirmamos que $h_{ij}=(j-r+1)b$.
Sea $t=j-r+1$. Manteniendo $i$, el primer intervalo retenido termina en $r-1$.
Su coste respecto del original es $tb$.
Si $r-1=i$, dicho intervalo es vacío y la alternativa tiene longitud cero.
En ese caso $i=h-1$, $r=h$ y $P_j-P_i=tb$.
El separador $(i,r-1)$ no es interno a ninguno de los dos bloques.
En particular, para $r=h$ su clase terminal es la primera liviana.

Cualquier intervalo que empiece después de $i$ cuesta al menos $w_{i+1}$.
Si $i<h-1$, ese peso vale $A$, y $tb\le(k-1)b\le A$.
Si $i=h-1$, vale $b$, y el supuesto especial garantiza $t\le1$.
La fórmula por intervalos da exactamente la pérdida afirmada.

La aportación conjunta de ese grupo es
$$
 [A]_t[b]_t\sum_{j=1}^{k-1}[jb]_t.
$$
La escalera uniforme de rango dos sobre sus $k$ puntos livianos tiene bandas de altura $b$.
Sus anchuras son $(k-1)b,(k-2)b,\ldots,b$.
Cada esquina tiene igual grado, luego su perfil inverso es $[b]_t\sum_{j=1}^{k-1}[jb]_t$.

Consideremos la recta mixta $L$ y relajémosla a rango tres.
La eliminación del pesado deja el uniforme ponderado sobre esos $k$ puntos.
Su contracción deja el uniforme ponderado de rango dos sobre los mismos puntos.
Para $k\ge3$, eliminación y contracción en grados directos da
$$H_{U_{3,L}}=t^A H_{U_{3,k}}+[A]_tH_{U_{2,k}}.$$
Al invertir, el primer término se convierte en $H_{U_{3,k}}^\vee$.
El segundo se convierte en $[A]_t H_{U_{2,k}}^\vee$.
Cuando $k=2$, sólo existe ese segundo término.
Para $k=1$, la recta ordinaria no produce ninguna pérdida.

Si $k\ge3$, los puntos livianos de $L$ forman una recta entera de la restricción a $M$.
Por tanto, el bloque liviano ya pagó $H_{U_{3,k}}^\vee$ exactamente una vez.
La fila del pesado paga la contribución restante, como se acaba de calcular.
Por hipótesis, ninguna recta mixta con al menos tres clases contiene dos pesados.
Sumar todas las contribuciones reproduce íntegramente la fórmula de relajación.
El conjunto retenido de ápices uniformes tiene así la serie deseada.
Todos sus elementos maximales tienen grado $n-3$.
Con esto queda demostrado el teorema. $\square$
