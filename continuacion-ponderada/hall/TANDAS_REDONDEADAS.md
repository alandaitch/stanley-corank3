# Tandas que reparten exactamente sus longitudes

Sea un rectángulo de ancho impar $o=2m+1$ y altura $h>0$.
Queremos dividir sus filas en cadenas horizontales.
Cada cadena termina en una marca.
Pedimos también una marca superior en la columna $m$ o $m+1$, contando desde uno.

**Lema.** Prescribamos $c_j$ cadenas de longitud $j$, para $1\le j\le J$.
Supongamos $\sum j c_j=oh$ y $c_j\ge h$ para cada $j$.
Existe una división realizando el histograma de distancias noreste correspondiente y la marca superior pedida.

**Prueba.** Ordenemos las cadenas por longitud creciente.
Anteponemos menos de $h$ piezas ficticias de longitud cero hasta completar tandas de $h$.
Cada tanda contiene a lo sumo dos longitudes consecutivas.
En efecto, entre dos longitudes separadas por dos hay $h$ ejemplares intermedios.
Por la misma razón, dos posiciones separadas por $h$ difieren en hasta uno.
Las medias consecutivas $\alpha_i$ difieren entonces en hasta uno.
La primera media vale hasta uno y la suma de medias vale $o$.

Las sumas de subconjuntos de medias, ordenadas, tienen saltos de hasta uno.
Probémoslo por inducción. Supongamos que las sumas actuales alcanzan $A$.
La siguiente media satisface $\alpha_i\le1+\alpha_{i-1}\le1+A$.
Unimos el conjunto anterior y su copia trasladada por $\alpha_i$.
Si sus envolventes se separan, su distancia es hasta uno.
Si se solapan, cada hueco queda contenido en un hueco anterior o uno trasladado.
Así la propiedad se conserva. El primer paso usa $\alpha_1\le1$.

Elegimos un subconjunto cuya suma pertenece a $[m,m+1]$ y usamos esas tandas primero.
Numeremos las filas desde $j=0$ abajo hasta $j=h-1$ arriba.
Para toda masa acumulada $S$ de tandas pongamos un corte en
$$P_j(S)=\left\lceil\frac{S-j}{h}\right\rceil.$$
Los extremos inicial y final son cero y $o$.
Suprimimos los cortes repetidos y el corte inicial.
La suma de los $P_j(S)$ vale $S$, por división euclidiana.
Al agregar una tanda de masa $B$, cada incremento vale $\lfloor B/h\rfloor$ o $\lceil B/h\rceil$.
Su suma vale $B$. Esto reconstruye exactamente las dos multiplicidades originales de esa tanda.

Cualquier corte superior tiene un corte inferior alineado o desplazado una posición a la derecha.
Si $P_j(S)>0$, ese corte inferior resiste la supresión de repeticiones.
Sea $d(x,y)$ la distancia horizontal a la primera marca desde una celda.
Pasar a la fila superior disminuye $d$ a lo sumo uno, por dicha propiedad.
Moverse hacia la derecha tampoco la reduce en más de uno.
Por tanto la distancia noreste a una marca coincide con $d(x,y)$.
Finalmente $P_{h-1}(S)=\lfloor S/h\rfloor$ asegura la costura superior para el subconjunto elegido. □

El lema también vale sin monotonía de las cantidades $c_j$.
Para un perfil decreciente, basta comprobar $c_J\ge h$.
Si cada línea produce exactamente el prefijo $1,\ldots,J$, basta $J(J+1)/2\le o$.

## Una familia perforada en órdenes cuadrados

Tomemos $s$ potencia impar de primo, $q=s^2$ y el cuerpo $F$ con $q$ elementos.
Los $q+1$ grupos del diseño transversal corresponden a $F\cup\{\infty\}$.
Cada grupo contiene los $q$ valores de $F$.
Una exterior de parámetros $(a,b)$ contiene $(x,ax+b)$ y el punto $(\infty,a)$.
Dos puntos de grupos distintos determinan una única exterior, por interpolación.
Agregamos el centro común de los grupos.
Borramos $(x,x^s)$ para todo $x\in F$, y además $(\infty,0)$.

**Corolario.** El centro admite cualquier multiplicidad positiva.
Todos los puntos restantes pueden recibir cualquier multiplicidad común positiva.

**Demostración.** La aplicación $x\mapsto x^s-ax$ es lineal sobre $\mathrm{GF}(s)$.
Tiene núcleo no trivial exactamente para pendientes $a=x^{s-1}$ con $x\ne0$.
El grupo multiplicativo cíclico de $F$ da $s+1$ pendientes distintas.
Cada núcleo correspondiente contiene $s$ elementos.
En esas pendientes hay $s$ fibras no vacías, cada una con $s$ puntos.
Las demás pendientes dan biyecciones; la pendiente cero suma el punto del infinito.
Las cantidades de borrados son así $0,1,2,s$ por exterior.
Hay $q$ exteriores con dos y $s(s+1)$ exteriores con $s$.

Aplicamos los [techos para grupos perforados](../geometry/TECHOS_ENTRE_RAYOS.md).
La corrección vale $2q-3$ cadenas de cada longitud $j<q$.
El [plegado](LONGITUDES_PLEGADAS_CORTAS.md) resta los tamaños complementarios, cancelando esa corrección.
Cada exterior con $t$ borrados deja exactamente el prefijo $1,\ldots,t-1$ si $t\ge2$.
En efecto $s\le(q+1)/2$, así ese prefijo no rebasa la media franja.
El área es $\binom{q+1}{2}$ porque cada pareja de borrados determina una única exterior.
Su altura vale $h=(q+1)/2$ y $c_{s-1}=s(s+1)\ge h$.
El lema realiza todo el rectángulo residual.
Los techos y la dilatación de las masas comunes completan el ideal puro. □

El [programa](tandas_redondeadas.py) reconstruyó los campos cuadráticos para seis primos distintos.
También contrastó 1.577.735 distancias en 800 perfiles independientes. [Registro](tandas_redondeadas.log).

Otro programa contrastó 328.947 distancias en 366 perfiles, incluidos seis diseños. [Registro independiente](../geometry/rev_tandas_redondeadas.log).
