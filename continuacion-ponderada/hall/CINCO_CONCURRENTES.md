# Cinco rectas con concurrencias triples

**Teorema.** Supongamos que existen cinco rectas no ordinarias en el dual simplificado.
Si tres concurren en un punto, todas las multiplicidades pueden elegirse libremente.
El vector $h$ admite un ideal puro.

Con cuatro concurrentes usamos el [lápiz con transversal](../raiz/LAPIZ_TRANSVERSAL.md).
Para cinco concurrentes sirve el haz ponderado.
Supongamos entonces que toda concurrencia tiene multiplicidad máxima tres.
Dos ternas concurrentes distintas comparten exactamente una recta.
En efecto, comparten alguna por tener cinco rectas disponibles.
Compartir dos obligaría a que ambos puntos de concurrencia fueran iguales.
Después de numerarlas como $123,145$, no cabe una tercera terna.
Ésta necesitaría tres índices sin repetir dos de ninguna terna anterior.
Sin el índice $1$, sólo podrían elegirse dos índices, uno de cada pareja.
Con el índice $1$, ninguno de los otros cuatro índices estaría disponible.
Quedan los dos casos siguientes.

## Cómo conservaremos tres paredes

Sean tres puntos independientes $s,q,p$, con ejes respectivos $X,Y,Z$ y pesos $a_s,a_q,a_p$.
Al quitar esos puntos queda un núcleo $Q$ de masa $W$.
Usamos [el cubo de tres centros](../raiz/PAREDES_PONDERADAS.md).
Recordamos las condiciones cuando algunos extremos no corresponden a la recta prescrita.

Para cada centro $i$ elegimos una escalera $E_i$ de su contracción sobre $Q$.
Cada proyección del ideal del núcleo debe entrar en la escalera correspondiente.
Para la pareja $i,j$, llamemos $g$ a la masa de $Q$ sobre su recta.
El diagrama de doble contracción es el intervalo de longitud $W-g$ sobre el eje restante.
Las secciones de $E_i,E_j$ en ese eje deben tener anchura como máximo $W-g$.
Si $g>0$, pedimos igualdad para al menos una escalera.
Cuando $g=0$, el intervalo alcanza el grado total sin prolongación.

La construcción separa ocho regiones por los tres umbrales de pesos.
Bajo un umbral usamos su intervalo inferior, sobre él restamos ese peso.
El resto pertenece al diagrama de los centros cuyos índices están bajos.
Los diagramas son núcleo, escaleras, intervalos y un punto, según la cantidad de índices bajos.
El cubo tiene la serie correcta por partición de los soportes generadores.
Bajar una coordenada entre regiones aplica una de las inclusiones anteriores.
Los posibles máximos con dos índices bajos tienen déficit $g$.
Si éste es positivo, la escalera con igualdad los prolonga un paso.
La región con tres índices bajos se prolonga en cualquier intervalo no vacío.
Todas las demás regiones tienen máximos de grado $W+a_s+a_q+a_p-3$.

Asignaremos cada lado $ij$ a un eje distinto, perteneciente a un extremo $i$.
Sea $r$ el vértice opuesto. Orientemos $E_i$ con prefijos en $r$.
Cuando $Q$ tenga puntos sobre $ij$, exigimos su grupo completo al final de esa lista.
Sin puntos de $Q$ sobre $ij$, no se exige ningún extremo.
La escalera para una futura extensión principal de $ij$ se forma así.
Primero ponemos $r$. Después refinamos los grupos de $E_i$ fuera de $ij$ en individuales.
Terminamos con todos los puntos del lado, incluyendo $i,j$.

Para coordenadas $r,j$ sobre sus umbrales, la proyección está dentro de $E_i$ trasladada.
Esto sigue de las regiones sin índices bajos y con únicamente $i$ bajo.
Cada antiguo corte $c$ tiene ahora el corte $a_r+c$.
Si $r$ es bajo, el primer corte $a_r$ cubre la proyección.
Si $j$ es bajo, la anchura en $r$ es como máximo $a_r+W-g$.
Eso resulta de la cota de $E_j$ y del intervalo de doble contracción.
Se usa el último corte $a_r+W-g$, cuya otra anchura incluye todo el intervalo bajo de $j$.
Así los [tres lados pueden prolongarse](../raiz/EXTENDER_TRES_RECTAS.md) con pesos arbitrarios.

## Una concurrencia triple

Denotemos por $A,S,T$ las tres rectas por el punto $p$.
Las dos restantes son $B,U$.
Por ahora suponemos presentes todas las intersecciones. Son distintas salvo las tres identificadas en $p$.
Tomemos $s=S\cap U$ y $q=T\cap U$.
El triángulo de $s,q,p$ tiene lados $S,U,T$.
Al comienzo conservamos esos vértices y todos los puntos sobre $A$ o $B$.
Tras retirar los vértices quedan las dos rectas residuales sobre $Q$.
Llamaremos masas $X,Y$ a sus puntos propios, excluyendo también $p$.
Su intersección pesa $d$, así que $W=X+Y+d$.

Escribamos $u,v,t,w$ para los pesos de $A\cap U,B\cap U,B\cap S,B\cap T$.
Elija $A,U$ para que $u$ sea máximo entre los seis cruces del haz con las exteriores.
Entonces $u\ge t$. La masa del núcleo sobre $U$ es $g=u+v$.
Sobre $S$ pesa $t$, y sobre $T$ pesa $w$.

En [la rejilla de dos rectas](../raiz/REJILLA_DOS_RECTAS.md), ordenemos $A$ empezando por $u$.
Ordenemos $B$ empezando por $v$ y terminando por $t$.
Aquí los pesos designan también sus clases cuando indicamos posiciones.
Para sumas parciales $x_i,y_j$, las cajas tienen anchuras $(x_i,y_j,W-x_i-y_j)$.
Una pared con prefijos en $Y$ contiene su proyección lateral si alcanza $[y_j,y_j+u]$.
Análogamente, las ventanas para prefijos en $X$ son $[x_i,x_i+v]$.
El rectángulo horizontal queda en una pared con corte en $[X,X+d]$.

Elegimos las composiciones sobre el núcleo de la siguiente manera.

| Centro | Ejes, primero el prefijo | Orden de las partes |
| --- | --- | --- |
| $s$ | $Y,Z$ | Primero $g$. Siguen los puntos de $B$ salvo $v,t$, en su orden. Luego los restantes. Último $t$. |
| $q$ | $X,Z$ | Primero $g$. Siguen todos los demás puntos propios de $A$ en su orden. Luego los restantes. Último $w$. |
| $p$ | $X,Y$ | Primero un grupo de masa $X+d$. Siguen los puntos propios de $B$, dejando $w$ último. |

Las partes son exactamente los rayos de cada centro sobre $Q$.
En la tercera fila, todos los puntos de $A$ están sobre una misma recta con $p$.
En las dos primeras solamente se agrupan los dos puntos de $U$.

Para $y_j<Y$, la primera fila ofrece el corte $y_j+u$.
Su último prefijo requerido usa $Y-t+u$, dentro de $[Y,Y+u]$.
La segunda ofrece $x_i+v$ para todos los prefijos, incluyendo $X$.
La tercera ofrece $X+d$ por su primer grupo.

En el lado $U=sq$, ambas paredes tienen anchura $W-g$ sobre $Z$.
En efecto, ambas comienzan con $g$.
Para $S=sp$, la primera pared tiene anchura $W-t$ sobre $Y$, por terminar en $t$.
La tercera tiene anchura $Y\le W-t$, pues $X\ge u\ge t$.
Para $T=pq$, la segunda y tercera terminan en $w$, con anchura $W-w$ sobre $X$.
El cubo cumple todas sus condiciones.

Para extender $S$, usemos el eje $s$: su pared termina en $t$ con prefijos en $Y=q$.
Para $U$, usemos el eje $q$. Invertida hacia $Z=p$, su pared termina en $g$.
Para $T$, usemos el eje $p$, cuya pared termina en $w$ con prefijos en $X=s$.
Son tres ejes distintos, como requiere la extensión simultánea.

## Dos concurrencias triples

Sean $p,q$ esos puntos y $T=pq$ su recta común.
Escojamos $S$ por $p$ y $U$ por $q$. Sea $s=S\cap U$.
Llamemos $A$ a la otra recta por $p$, y $B$ a la otra recta por $q$.
Vuelven a quedar $A,B$ como residuales, con masa conjunta $W=X+Y+d$.
Escribamos $u=w(A\cap U)$ y $t=w(B\cap S)$.
Podemos suponer $u\ge t$ intercambiando los dos puntos triples y sus familias.
Los lados $S,U,T$ contienen masas del núcleo $t,u,0$ respectivamente.

En la rejilla ordenemos $A$ empezando por $u$ y $B$ terminando por $t$.
Las composiciones son las siguientes.

| Centro | Ejes, primero el prefijo | Orden de las partes |
| --- | --- | --- |
| $s$ | $Y,Z$ | Primero $u$. Luego los puntos propios de $B$, salvo $t$, en su orden. Después los restantes. Último $t$. |
| $q$ | $X,Z$ | Primero todos los puntos propios de $A$, comenzando por $u$. Al final un único grupo de masa $Y+d$. |
| $p$ | $X,Y$ | Un primer grupo de masa $X+d$. Luego los puntos propios de $B$ en cualquier orden. |

La primera fila cubre los prefijos intermedios por $y_j+u$, y $Y$ por $Y-t+u$.
La segunda tiene cada $x_i$ como corte. La tercera contiene el corte horizontal $X+d$.
Para $U$, las dos primeras comienzan con $u$ y alcanzan la cota $W-u$ sobre $Z$.
Para $S$, la primera termina en $t$ y la tercera tiene anchura $Y\le W-t$.
El lado $T$ no requiere igualdad, porque su masa exterior es cero.

Asignemos $S$ al eje $s$, $U$ al eje $q$ y $T$ al eje $p$.
Son los extremos efectivos de las dos primeras filas, con orientación invertida para $q$.
La tercera no necesita extremo reservado porque $T\cap Q$ es vacío.
Otro uso de las extensiones principales completa la construcción.

## Restricciones, rango y registros

Podemos completar cada intersección binaria ausente por un nuevo punto de peso temporal uno.
En ambas configuraciones se preserva la unicidad de la recta por pareja.
Si hace falta, agregamos puntos auxiliares individuales sobre las residuales, fuera de toda otra recta.
Así cada lista residual tiene por lo menos dos clases y todos los intervalos requeridos son positivos.
Los puntos adicionales de los tres lados son extensiones principales en su respectivo lado.
Después incorporamos los puntos fuera de las cinco rectas usando una pared final refinada en individuales.
Finalmente especializamos los pesos auxiliares a cero como en [el caso de cuatro rectas](CUATRO_RECTAS.md).
La etiqueta $u$ se puede elegir para todos los factores de dilatación suficientemente grandes.
Hay finitas posibilidades, o equivalentemente se pueden ordenar lexicográficamente las pendientes y constantes.
Esto conserva el rango de la restricción verdadera y demuestra el teorema.

cinco_concurrentes.py reconstruye los rayos, las ocho regiones, todas las extensiones y el vector por incidencias.
Comprueba cierre por divisores y pureza sobre todos los monomios de sus ejemplos.
