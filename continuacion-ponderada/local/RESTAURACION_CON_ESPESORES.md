# Restaurar puntos del mismo rayo con pesos independientes

Sea $p$ de peso positivo $a$. Los puntos antiguos pueden tener pesos arbitrarios.
Los puntos nuevos $x_1,\ldots,x_m$ quedan en un mismo rayo por $p$.
Sus pesos respectivos son $w_i>0$. Escribamos $R=\sum_iw_i$.
La masa antigua exterior a $p$ es $V$. La masa antigua fuera del rayo es $k$.

Supongamos que el núcleo antiguo admite un diagrama planar marcado $E$.
Debe realizar la contracción antigua y las distancias exteriores del [criterio de marcas](../raiz/MARCAS.md).
Pedimos además que cada $(y,z)\in E$ satisfaga $z<k$.
En particular, basta una escalera cuyo último grupo pese al menos $V-k$.
Esto permite escoger como último cualquier grupo de peso máximo.

Las secantes por $x_i$ distintas del rayo particionan los puntos ajenos al rayo.
Ordenemos sus masas formando una composición de $k$, con conjunto de finales $C_i$, incluido $k$.
Sea $D_i(z)=\min\{c-1-z:c\in C_i,\ c>z\}$.

**Teorema.** Supongamos que cada $c\in C_{i+1}$ tiene algún $b\in C_i$ con
$$c\le b\le c+w_{i+1}.$$
Se obtiene un testigo puro cuando, para cada $i$, se cumple
$$a+\sum_{h>i}w_h\ge\max(\text{partes de }C_i)-1.$$
Si en la última composición todas las partes pesan a lo sumo dos,
queda además un nuevo diagrama planar marcado válido para cualquier $a\ge1$.

**Prueba.** Construyamos un rectángulo de anchura $R$ y altura $k$.
La banda $i$ tiene anchura $w_i$. En su borde derecho marcamos las alturas $c-1$, $c\in C_i$.
Desde una casilla a desplazamiento horizontal $u$ dentro de esa banda,
la distancia noreste es exactamente
$$w_i-1-u+D_i(z).$$
En efecto, la desigualdad sobre cortes implica $D_i(z)\le w_{i+1}+D_{i+1}(z)$.
Al cruzar la primera frontera desde el borde derecho se paga precisamente esa anchura adicional.
Dentro de una banda, el candidato satisface las desigualdades en dirección norte y este.
Se alcanza siguiendo su fila hasta el borde propio y subiendo a su marca.
Luego cada grupo de masa $t$ aporta el polinomio $[w_i][t]$.

Esto es exactamente el incremento requerido en la recta correspondiente.
En una recta con masa antigua $t$, agregar una clase nueva de peso $w_i$
aumenta su polinomio dual inverso en $[w_i][t]$.
En efecto, borrado y contracción dan $H_{\rm nuevo}=u^{w_i}H_{\rm viejo}+[w_i][t]$.
Al invertir los grados según la nueva masa, el primer término recupera el viejo inverso.
El segundo es simétrico de grado $t+w_i-2$, por lo cual queda idéntico.
Con una sola clase antigua el viejo término es cero. Cada recta afecta una sola banda nueva.

Prolonguemos $E$ en la coordenada $x$ y el rectángulo en $y$.
Su solape es $[0,R)\times E$, porque $z<k$ en $E$.
El numerador de la unión en denominador $1-u$ es $u^R H_E+[R][k]$.
Corresponde a la contracción nueva: aumentar en $R$ la masa de un grupo de tamaño $V-k$
da esa identidad con el numerador usual de rango dos.
Si el grupo era vacío, se agrega como nueva clase de rango dos.
Esta igualdad sólo usa la masa del grupo, independientemente de su posición en el diagrama.

Las cajas nativas conservan toda su intersección pues su longitud normal alcanza $a+R$.
Para la banda $i$, la primera coordenada $y$ eliminada vale
$$a+V+\sum_{h>i}w_h-1-z-D_i(z).$$
Un punto de la intersección tiene $y+z\le V-2$.
La condición sobre las masas garantiza que esta coordenada eliminada supera $y$.
Así los cilindros pueden recortarse independientemente, sin cambiar su solape.
La identidad de distancias da el polinomio correcto por el [lema de colas](../raiz/ANCLA.md).
Las cajas tienen suma de lados $a+V+R$, lo cual garantiza la pureza.

**Pared reutilizable.** Aceptemos ahora cualquier placa marcada, con el mismo inventario correcto.
Supongamos que desde su borde derecho se alcanza alguna marca de la propia placa en hasta un paso.
Esto ocurre en la construcción anterior cuando las partes de la última banda pesan hasta dos.
A la derecha del rectángulo peguemos $E$ desplazada horizontalmente por $R$.
La unión es un diagrama, porque $E$ sólo utiliza alturas $z<k$.
Su polinomio es otra vez $[R][k]+u^RH_E$.
Las distancias de $E$ permanecen iguales, pues sus caminos no van al oeste.
Desde el rectángulo, cualquier salida hacia $E$ pasa primero por su borde derecho.
Salir desde allí exige al menos un paso, y dentro ya alcanza una marca en hasta uno.
Por tanto las distancias del rectángulo tampoco cambian.
Esto conserva ambos polinomios del criterio planar y permite usarlo nuevamente. □

**Consecuencias.** Si cada composición tiene un tamaño $M$ o partes de peso a lo sumo $h+1$,
pongamos primero las partes de peso $M$ en cada banda.
Ordenemos las bandas por cantidad no decreciente de tales partes hacia el este.
Cada corte oriental coincide con uno occidental en el prefijo de grupos grandes compartido.
Después del prefijo occidental, se alcanza un corte en hasta $h$ unidades.
Así basta $w_j\ge h$ en todas las bandas salvo la primera.
Las masas sobre el centro no influyen en esta verificación.

En particular, si las demás partes pesan uno o dos, todos los $w_j$ son libres.
Una banda final adicional con partes hasta dos y $w_j\ge M-1$ mantiene el resultado planar.
Si se trata de longitudes unitarias hasta cuatro y todos los $w_j\ge2$,
ordenar por cantidad de partes de cuatro da la misma construcción para $a\ge3$.

El [control](bandas_con_espesores.py) genera los puntos antiguos con multiplicidades distintas.
Construye además rectas que unen dos puntos antiguos y uno nuevo.
Verifica las ventanas ponderadas, cada distancia y el polinomio completo. [Registro](bandas_con_espesores.log)
