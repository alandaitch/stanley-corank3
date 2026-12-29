# Dos cadenas de centros colineales con pesos comunes arbitrarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado geométrico y consecuencia para dos caídas

Sea $N$ de rango tres sin lazos. Los puntos de su simplificación se dividen en $u\ge3$ centros de peso común $a\ge1$, todos en una recta $A$, y $d$ puntos ordinarios de peso común $b\ge1$. Los pesos son enteros y no se pide orden entre ellos. En $A$ hay $g$ ordinarios y fuera de ella $s=d-g\ge1$. Denotemos por $h$ el vector del complejo de independencia del dual y por $r=ua+db-3$ su rango.

Cada centro induce una partición de los $s$ exteriores por los rayos que parten de él. Reunimos las partes de las $u$ particiones con repeticiones. Sean $T,C$ las cantidades de unos y doses. Para las partes largas, de tamaño $k\ge3$, y las rectas sin centros, definimos
$$
 H=\sum_{\text{largas }k}k,\qquad \delta=\sum_{\text{largas }k}(k-3),
 \qquad R=\sum_{L\text{ sin centros}} (|L|-2).
$$
Las longitudes $|L|$ cuentan puntos de la simplificación.

**Teorema candidato a mano.** Para que $h$ sea una O-sucesión pura basta
$$
                         H+\delta+C+2R\le2s .                          \tag{1}
$$

**Corolario.** Con $h_{-1}=0$, si $b\ge2$ y $h_{r-2}\ge h_{r-3}$, la conclusión vale sin otra hipótesis. En particular cubre todo número de unitarios colineales a partir de tres cuando los demás puntos son dobles. También cubre cualquier cantidad de centros de peso dos con los demás puntos de peso tres.

En efecto, escriba $n=r+3$, $a_p$ para el peso de un punto, $w_L$ para la masa de una recta y $f_p$ para el número de rectas por $p$. Del numerador matroidal se obtiene
$$
 h_{r-2}-h_{r-3}=n-4-\sum_L(w_L-4)_++\sum_p(f_p-1)(a_p-4)_+ .
$$
Esta expresión no cambia al truncar los pesos en cuatro. Cada recta que contiene un punto truncado sigue pesando al menos cuatro y su sumando baja en lo mismo que su masa. Escriba $a'=\min(a,4)$, $b'=\min(b,4)$. Tras descontar la recta $A$ quedan a lo sumo $b's$ unidades para las demás rectas. Multiplicamos por $2/b'$. Cada parte $k\ge2$ aporta al menos $2k-3$, pues $b'\ge2$ y $a'\ge1$. Cada recta sin centros de longitud $k\ge3$ aporta al menos $2k-4$. Se obtiene (1).

La prueba del teorema extiende [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md), que abreviamos TU. Primero se forman dos cadenas de refinamientos. Después se resuelven los casos de igualdad que agrega el presupuesto (1) respecto del de TU cuando $g=0$. Por último se insertan los centros en dos coordenadas, una por cadena.

## 2. Dos cadenas

Una partición refina a otra si se obtiene subdividiendo sus partes. Llamamos visible a la primera partición de cada cadena. Solo las dos visibles exigirán conos en las caras del núcleo simple. Siempre tenemos
$$
                            H+2C+T=us .
$$

**Lema.** Bajo (1), las partes se pueden redistribuir en $u$ particiones de $s$ que formen dos cadenas no vacías de refinamientos.

Para $u=3$ basta el lema del §2 de TU. Supongamos $u\ge4$. En particular
$$
                     T\ge(u-4)s+H+2\delta .                           \tag{2}
$$

Si $H\le s$, todas las partes largas caben en una fila. Si $H>s$, ponemos $q=H-s$ y $m=s-q-\delta\ge C$. Usamos la selección del §2 de TU. Solo intervienen $q,m,\delta$ y los tamaños largos. Si $m\ge2$, al llegar por primera vez a la suma $q$ o más la sublista mide a lo sumo $q+2+\delta\le s$. Si $m=0$ se toma la mitad de las partes largas. Si $m=1$ y $\delta>0$ se toma la mitad redondeada hacia abajo incluyendo una parte mayor que tres. En todos estos casos obtenemos una sublista de suma entre $q$ y $s$. Así las partes largas caben en dos filas.

Cuando $m=1$ y $\delta=0$ hay $2j+1$ treses, $s=3j+2$ con $j\ge1$, y a lo sumo un dos. Tomamos $j$ treses en cada fila visible. En una de ellas incluimos el dos si existe y la dejamos como cadena de un término. Tras la otra ponemos una fila con el tres restante y después filas de unos. Llenando los huecos con unos tenemos el refinamiento pedido. Esto resuelve la excepción.

En el caso de dos filas, para cada fila $i$ sea $p_i$ la paridad del espacio restante y $z_i$ la cantidad de partes largas impares. Completamos cada fila visible con $p_i$ unos y el resto doses. Elegimos la fila $U$ que minimiza $p_i+z_i$, con valor $M$. Usamos $U$ como comienzo de una cadena de $u-1$ filas. Todas las siguientes tienen $M$ unos y el resto doses. La primera de éstas se obtiene subdividiendo cada parte larga de $U$ en doses y, si corresponde, un uno. La otra fila visible $V$ queda sola.

Se necesitan en total $p_U+p_V+(u-2)M$ unos. Para $H\ge6$ alcanzan, pues $M\le s$ y
$$
 p_U+p_V+2M\le 2(p_U+p_V)+z_U+z_V\le4+H/3\le H.
$$
Así se puede usar (2). Para $H=3,4,5$ hay una sola parte larga. La fila sin partes largas da $M\le s\bmod 2$. Los tres valores de $p_U+p_V+2M$ son a lo sumo $3,4,3$, respectivamente. Para $H=0$ el mínimo requerido es $u(s\bmod 2)$ y está disponible porque los datos iniciales eran $u$ particiones de $s$.

El número de unos que falte por usar es par. Sustituimos doses por dos unos hasta gastarlo. Recorremos las filas desde el final de cada cadena, terminando una fila antes de pasar a la anterior. Las filas posteriores ya constan solo de unos cuando se cambia una anterior. Esto mantiene todos los refinamientos y prueba el lema. $\square$

## 3. Las dos caras del núcleo simple

Si la restricción a los ordinarios tiene rango menor que tres, usaremos el ideal vacío y no se necesita este apartado. En otro caso seguimos el §4 de TU con $d$ ordinarios. Las partes largas corresponden a rectas del núcleo simple de igual longitud, aun después de redistribuirlas. Una recta de longitud $k\ge3$ pide un cono de ancho $k-2$ y generador de grado $d-k$. Dos longitudes distintas o iguales de dos rectas diferentes siempre satisfacen $k+k'\le d+1$.

Para las dos filas visibles $U,V$ conservamos $Z_i,T_i,f_i,r_i$ de TU. Son la suma de partes largas, la suma de sus excesos sobre tres, el espacio $s-Z_i$ y el ancho máximo de sus conos, tomando cero si no hay. Escribimos $j$ para el número de lados activos, aquellos con $r_i>0$. Sea $B$ el ancho total de los conos libres. Incluye $R$ y los anchos de las partes largas de **todas** las filas no visibles. Sea $e$ la cantidad de estas últimas partes largas más $C$. Entonces
$$
 \sum_{i=U,V}(Z_i+T_i)+2B+e\le2s,\qquad
                       2(B+r_U+r_V)+j+e\le2s .                       \tag{3}
$$
En efecto, cada parte larga no visible cuesta una unidad más que el doble de su ancho. En cada lado activo $Z_i+T_i\ge2r_i+1$. Una segunda parte larga en ese lado da al menos tres unidades adicionales.

### Separación junto al vértice común

Con dos lados activos, para usar la disposición de TU basta
$$
                      g+f_U\ge r_V\quad\text{o}\quad g+f_V\ge r_U .    \tag{4}
$$
Si ambas fallan, como $r_i\le T_i+1$ resulta
$$
                 T_U+T_V+2B+e\le f_U+f_V\le T_U+T_V-2g.
$$
Por tanto $g=B=e=0$. Todas las particiones no visibles constan de unos. Si cada lado tuviera una sola parte larga, de longitudes $k,k'$, se tendría $s-k<k'-2$, imposible por $k+k'\le d+1=s+1$.

Elegimos entonces un lado con dos partes largas o más. Pasamos una menor de ellas a la segunda fila de su cadena, intercambiándola por la misma cantidad de unos. Si el lado formaba una cadena de longitud uno, primero le transferimos una fila de unos de la otra cadena, posible por $u\ge3$. La fila nueva refina a la visible porque en ésta queda una parte larga de tamaño al menos el transferido. Las filas siguientes son de unos. Ahora $e>0$ y (4) vale.

### Capacidad del lado libre

Si $B+r_U+r_V\le d-2$, aplicamos la colocación y la prueba de pureza de TU, §4, con (4) cuando los dos lados son activos. Si falla la desigualdad, distinguimos los siguientes casos.

- Si $j\ge1$, (3) da $g=0$ y $B+r_U+r_V=s-1$. Cada lado activo tiene exactamente una parte larga, por la mejora de tres unidades en (3) si tuviera otra. En un lado activo, digamos $U$, ponemos esa parte primera, junto al vértice de $Z$. En $V$ dejamos la parte larga, si existe, al final. Los conos libres se ponen consecutivos en $Z=0$, reservando el margen $r_V$ de TU. Caben porque $B+r_V\le s-2$. El cono del vértice tiene generador $Z^{d-k}$. Todo otro generador, incluido el de $V$ si existe, está en $Z=0$. El mínimo común múltiplo con el del vértice tiene grado $2d-k-k'\ge d-1$. Ningún par de estos conos se toca. Entre los demás conos vale la separación de TU por el margen $r_V$. La pureza se sigue también directamente. Si los tres productos de un monomio permitido $M$ estuvieran excluidos, $ZM$ tendría que caer en el cono del vértice. No podría tocar los otros dos por la cota del mínimo común múltiplo.
- Si $j=0$, tenemos $g\le1$, $B\le s$, y faltan una o dos posiciones en $Z=0$. No hay cono común. Si un cono libre tiene ancho al menos igual al faltante, lo ponemos en el vértice de $Z$ y el resto en $Z=0$ como antes.
- Queda $j=0$, $g=0$, $B=d$ y todos los anchos iguales a uno. Hay $d$ rectas de tres puntos, de modo que $3d\le\binom d2$ y $d\ge7$. Usamos $Z^{d-3}$ y $X^2 Z^{d-5}$ para dos de ellas. Las otras $d-2$ usan los monomios de grado $d-3$ en $X,Y$. Todos los generadores son distintos. Los dos primeros tienen mínimo común múltiplo de grado $d-1$ y su exponente de $Z$ es al menos dos, así que tampoco pueden tocar los demás en productos de un mismo monomio permitido. El argumento con $ZM$ da la pureza.

Esto completa el núcleo simple. Sus proyecciones caben en las escaleras de $g,U$ y $g,V$ por el argumento de ventanas del §5 de TU. Después de elegir los órdenes visibles ordenamos cada fila posterior subdividiendo las partes de la anterior. En todas las filas el grupo sobre $A$ irá primero.

## 4. Dilatación e inserciones

Sea $[m]_t=1+t+\dots+t^{m-1}$. Dilatamos el núcleo simple de modo que cada exponente vectorial $\alpha$ se sustituya por $b\alpha+\eta$ para todos los vectores $\eta\in\{0,\dots,b-1\}^3$. La serie se convierte en $[b]_t^3H_Q(t^b)$, como exige el numerador de rectas para el núcleo de pesos $b$. Llamemos $I$ a este ideal dilatado. Si el núcleo no tiene rango tres, tomamos $I$ vacío.

Insertamos la cadena de $U$ en la coordenada $X$ y después la de $V$ en la coordenada $Y$. Antes de cada paso sea $v$ el número de centros ya agregados y $D_v=bd+va$ la masa anterior. La composición nueva tiene el grupo inicial $bg+va$ y los grupos $bk$ de la partición exterior $P_v$. Se omite el grupo cero. La escalera $E_v$ tiene por esquinas $(c-1,D_v-c-1)$ para los cortes internos $c$.

La serie de un paso debe ser $t^a H_{\rm previo}+[a]_t H_{E_v}(t)$, por [Marcas](../../continuacion-ponderada/raiz/MARCAS.md). Esto incluye los casos de rango menor al requerido tomando la suma por generadores vacía, como en el §3 de TU. Para las particiones originales se obtiene
$$
 H(t)=t^{ua}H_I(t)+[a]_t\sum_{v=0}^{u-1} t^{(u-1-v)a} H_{E_v}(t),
 \qquad
 (1-t)^2 H_{E_v}(t)=1-t^{bs}
       +\sum_{k\in P_v}\left(t^{D_v}-t^{D_v-bk}\right).
$$
El exponente $(u-1-v)a+D_v=bd+(u-1)a$ es independiente de la fila. Luego la serie no cambia al redistribuir las partes entre las $u$ particiones.

En cada paso trasladamos el ideal anterior $a$ pisos en el eje de inserción y agregamos $a$ copias de la escalera debajo. Para el cierre basta verificar que la escalera cubre la proyección anterior.

1. En la primera inserción, de $U$, se usan las coordenadas $Y,Z$. Cada corte simple $c$ pasa a $bc$ y las esquinas dilatadas cubren la proyección de $I$.
2. En toda transición dentro de una cadena, la proyección anterior coincide con la última escalera agregada. Por refinamiento cada corte anterior figura aumentado en $a$ y el total también crece en $a$.
3. Al iniciar la segunda cadena en $Y$ se usan las coordenadas $X,Z$. La parte del núcleo trasladada $va$ posiciones en $X$ queda cubierta porque cada corte simple $c$ de $g,V$ pasa a $bc+va$ y el total a $bd+va$. Las demás capas tienen $X<va$ y $Z<bs$. En efecto en cada escalera anterior el corte inicial es al menos $bg+v'a$ para el número $v'$ de centros previos en ese paso. El primer corte de la nueva escalera, $bg+va$, cubre todas esas capas.

Esto da un ideal de orden con la serie pedida. Los maximales de cada escalera no vacía tienen grado $D_v-2$. Su último piso está en altura $a-1$ y alcanza grado $D_v+a-3$, el mismo que los maximales trasladados del paso anterior si existen. El resultado final es no vacío porque $s>0$ y el grupo inicial ya tiene masa positiva en el último paso. Es puro de grado $r$. $\square$

## 5. Controles

El [programa](control_cadenas_de_centros_colineales.py) usa el de [TU](control_tres_unitarios_colineales.py). Para reproducir el [registro](cadenas_de_centros_colineales.log) ejecutar `python3 -B control_cadenas_de_centros_colineales.py` con ambos programas en la misma carpeta.

Se probaron $28287$ listas de tamaños para $3\le u\le8$ y $1\le s\le14$. Para perfiles menores y ejemplos de siete exteriores se construyeron también los conos. Hubo casos de traslado entre filas, de desborde en las tres cantidades de lados activos y de dos conos aislados. Se compararon $59024$ coeficientes de $3396$ expansiones, obtenidos por el numerador de incidencias y por los divisores de los maximales. Se probaron pesos en ambos órdenes, incluidos valores mayores que cuatro. Se permiten perfiles artificiales. El cálculo no interviene en la prueba.
