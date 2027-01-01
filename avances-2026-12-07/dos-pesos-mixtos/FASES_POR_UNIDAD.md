# Transferencias de fase entre anchos distintos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. No hay prueba general.
Ningún humano revisó este texto.

## 1. Enunciado

Trabajamos con un matroide $N$ de rango tres sin lazos.
Los puntos de su simplificación pesan sus multiplicidades.
Fijemos una recta $A$. Sus puntos son los centros.
Los $e\ge6$ puntos restantes son los exteriores.
Sus pesos serán los anchos, con repeticiones.

**Teorema candidato FPUX1.** Sean $c\ge2$ y todos los anchos mayores que $c$.
Supongamos que algún ancho $p$ aparece al menos tres veces.
Escribamos $D=\gcd(p,c)$.
Pedimos una de las condiciones siguientes.

1. Para algún $k\ge1$, cada ancho $x$ cumple $kc<x\le(k+1)c$ y $\gcd(x,c)=D$.
2. El ancho $p$ es máximo y $D$ divide cada ancho.

Entonces bastan suficientes centros de peso $c$ para realizar el vector $h$ de independencia
de $N^*$ mediante un ideal de orden puro.
La cantidad suficiente depende solo de $c$ y de los anchos.
Los demás centros tienen pesos arbitrarios.
No se acotan las incidencias ni las caídas.

Por ejemplo, para todo primo $c\ge7$ podemos elegir tres copias de $c+1$.
Los demás anchos pueden ser cualesquiera entre $c+1$ y $2c-1$.
La segunda condición admite, por ejemplo, $c=10$ con anchos $12,20,26,34,34,34$.

Seguimos [Dos bloques](DOS_BLOQUES_DE_COLUMNAS.md), DBCO.
Con anchos distintos, los intercambios de alturas cambian el histograma.
La prueba contabiliza esos cambios y construye una compensación exacta.

## 2. El tablero y las listas

Escribimos $[x]=1+z+\cdots+z^{x-1}$ y $[0]=0$.
Un centro es simple si cada recta suya distinta de $A$ tiene dos puntos.
A lo sumo $\binom e2$ centros no son simples.
Elegimos un centro simple como pivote.
Apartamos $R$ centros simples de peso $c$ para la construcción.

Usamos [Marcas](../../continuacion-ponderada/raiz/MARCAS.md)
como en [Puentes](PUENTES_DE_PESOS_DIVISIBLES.md), PPDV, §2.
El orden final de las columnas de anchos $x_i$ termina en tres copias de $p$.
La altura final de cada columna debe ser
$$
                  H_i=H+\sum_{j>i}x_j ,
$$
donde $H$ suma los pesos de los centros distintos del pivote.
La edad es la distancia mínima a una marca dominante, subiendo o avanzando a la derecha.
Solo falta realizar el histograma prescrito.

Cada centro simple adicional de peso $d$ aporta $[d]\sum_i[x_i]$.
Antes de usar la reserva ponemos los demás centros simples en capas horizontales.
Cada capa de alto $d$ lleva las marcas en las esquinas superiores derechas de sus partes.
Por encima usaremos rectángulos ordinarios de alto $c$ en cada columna, con marca de esquina.
Cuando las alturas están desfasadas estos rectángulos conservan sus cuentas.
Desde el borde derecho cuesta a lo sumo $c-1$ subir a la marca propia.
Cruzar hasta otra marca ordinaria requiere más de $c$ pasos.

Hay una lista por centro no simple de peso $d$.
Sus rectas distintas de $A$ particionan los exteriores.
También hay una lista de base $d=0$ por recta que evita todos los centros.
Esta última usa como grupo los exteriores de la recta.
Se completa con grupos de un punto.
En cada grupo mantenemos el orden final de sus índices.
Sea $t_i$ la suma de los anchos posteriores del mismo grupo.
La lista aporta al histograma
$$
                        \sum_i[x_i][d+t_i].                         \tag{1}
$$
Es la fórmula (3) de PPDV, sin dividir las alturas.
Cada pareja exterior pertenece a un grupo en exactamente una lista.
Por tanto la suma de los $t_i$ de todas las listas es $\sum_{j>i}x_j$.
Hay a lo sumo $\binom e2$ listas.

## 3. Dos operaciones y su costo

La fase de una columna es su altura alcanzada módulo $c$.
Las fases siempre están en una misma clase módulo $D$.
La clase común solo cambia al sumar una base $d$.
Entre operaciones dejamos tramos ordinarios suficientemente altos.
Basta separarlas en altura por más de $10(c+\sum x_i)$ filas ordinarias comunes.
Una lista de base alta se separa midiendo desde su extremo superior.
Las alturas ordinarias se aumentan por múltiplos de $c$.

Para un paso que sube una columna de ancho $X$ en $h$ filas
llamamos cuenta de referencia a $(h/c)[X][c]$.
Solo usamos esta referencia en la reserva, fuera de (1).
Admitimos coeficientes racionales en la contabilidad.
Los cambios de orden asociarán cada ancho con su propia continuación.

Tomemos columnas vecinas $X,Y$, con fases $a,b$ de izquierda a derecha.
Para $r\in\{0,D,2D,\ldots,c-D\}$ definimos
$$
                 U_r=[r]-\frac r c[c].
$$
Cada operación transfiere $r$ de izquierda a derecha.
Esto significa que las fases quedan en $a-r,b+r$ módulo $c$.
Si $r=0$ no se hace nada.
En ambos casos el histograma menos la referencia total vale
$$
                           ([Y]-[X])U_r.                            \tag{2}
$$

Usamos abscisas $1-X,\ldots,0$ y $1,\ldots,Y$.
La base derecha es cero tras una traslación vertical.
Si hay columna siguiente, de ancho $Z$, sea $h$ su primera marca ordinaria positiva.
Aquí $h$ indica la ordenada entre uno y $c$.

### Operación de alturas

Tomamos $r=(a-b)\bmod c$.
En [Intercambiar alturas](INTERCAMBIAR_ALTURAS.md), IAL, §2,
sustituimos el ancho común por $Y$ y cambiamos solo la extensión izquierda.
Para $r>0$ sean $s=(a-b-Y)\bmod c$ y $V=Y+s=mc+r$.
La base izquierda vale $V-c$, la cima izquierda $mc$ y la derecha $V$.
Ponemos marcas
$$
             (Y,V),\qquad (j,V-j)\quad(j=r,r+c,\ldots,V-c).
$$
La izquierda aporta $z^r[X][c-r]$.
La derecha aporta $[Y]([r]+m[c])$ por la cuenta de IAL.
Los incrementos de altura son $c-r,V$.
Al restar las dos referencias obtenemos (2).

Para el contacto derecho basta $Z+h\ge V$.
En efecto la esquina derecha tiene suma $Y+V$.
A la derecha de la pareja los destinos alcanzables tienen suma al menos $Y+Z+h$.
Los destinos aún más a la derecha requieren otro ancho mayor que $c$.
Los demás contactos siguen la prueba de IAL.
En particular la diagonal tiene suma $V$.
Las esquinas de las bases tienen sumas $V-c$ e $Y$, ambas a lo sumo $V$.
Desde las columnas anteriores, la primera marca nueva dista horizontalmente más de $c$.
No se exige contacto derecho cuando la pareja es final.

### Operación de etiquetas

Solo la necesitamos en las dos últimas columnas.
Ahora $r=(a-b-Y)\bmod c$.
Para $r>0$ tomamos $m=\lceil(Y-r)/c\rceil$ y $v=mc+r-Y$.
La base izquierda vale $Y+r-c$ y las cimas son $Y+c,Y+v$.
Usamos las marcas de [Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md),
IFC, §3, con el mismo cambio de extensión izquierda.
Son $(0,Y+c),(Y,Y+v)$ y $(r+jc,Y)$ para $0\le j<m$.
La izquierda aporta $[X]([c]+z^r[c-r])$ y la derecha $[Y]([r]+m[c])$.
Los incrementos son $2c-r,mc+r$, lo que da (2).
Las comparaciones de IFC dentro de la pareja usan las mismas sumas de coordenadas.
Las columnas anteriores siguen protegidas por $X>c$.

## 4. Control de las fases y del orden

Supongamos que la última columna tiene ancho $Y$ con $\gcd(Y,c)=D$.
En la pareja final podemos alcanzar todas las fases con suma fija
dentro de la clase común módulo $D$.
La de alturas permuta las fases.
La de etiquetas las transforma en $(b+Y,a-Y)$.
Primero etiquetas y después alturas da $(a-Y,b+Y)$.
Como $\gcd(Y,c)=D$, la iteración basta.

Consideremos sufijos terminados en dos copias de $p$.
Podemos permutar arbitrariamente los anchos anteriores a esas copias dentro del sufijo.
Además podemos imponer cualquier vector de fases de la clase común conservando su suma módulo $c$.
Probamos ambas afirmaciones por inducción en la longitud del sufijo.
La pareja final da el caso inicial.
Para las tres últimas columnas $X,p,p$ ajustamos las dos últimas con suma fija.
Imponemos $a-b\equiv p$ en la primera pareja.
La operación de alturas transfiere $p\bmod c$ con $V=p$.
El contacto se cumple sin condición adicional.
La repetición fija la primera fase, pues $\gcd(p,c)=D$.
Luego ajustamos de nuevo la pareja final.

Con cuatro columnas o más, primero resolvemos el ajuste para un orden fijado.
Usamos la inducción sobre el sufijo sin la primera columna.
Bajo la primera condición mantenemos el orden.
Bajo la segunda ordenamos temporalmente los anchos restantes de menor a mayor.
Las dos últimas copias de $p$ quedan al final.
Elegimos la segunda fase igual a $a-D$ y la tercera igual a la segunda.
Compensamos la suma en otra columna.
La operación de alturas transfiere $D$, salvo el caso trivial $D=c$.
Aquí $V$ es el menor entero desde $Y$ congruente con $D$ módulo $c$.
La igualdad de fases da $h=c$.
Bajo la primera condición $V\le(k+1)c+D\le Z+c$.
Bajo la segunda $V<Y+c\le Z+c$.
Fijamos así la primera fase en un número acotado de repeticiones.
La inducción restaura el orden y ajusta las fases restantes.

Para permutar, igualamos todas las fases del sufijo salvo la última.
Esta absorbe el ajuste de la suma.
Elevamos esas columnas de igual fase hasta una altura común.
En el prefijo anterior a las dos copias finales aplicamos
[Rotaciones](ROTAR_POR_DIAGONALES.md), RPDG3.
Cada banda usa alturas iguales a $c$ hasta alcanzar el ancho que se mueve.
Su altura vale a lo sumo $(k+1)c$ bajo la primera condición.
Bajo la segunda vale menos de $p+c$.
El borde derecho queda protegido por la penúltima columna, de ancho $p$.
Su primera marca ordinaria añade $p+c$ a la suma de la esquina inferior derecha.
Por la izquierda las abscisas locales de las marcas son al menos $c$.
El contacto inferior y superior lo da RPDG3, (3).
La rotación realiza exactamente la referencia y las fases alineadas siguen iguales.
Una sucesión de esas rotaciones realiza cualquier permutación del prefijo.
Ajustamos de nuevo las fases en el nuevo orden como acabamos de probar.
Esto cierra la inducción.
Cuando todas las columnas están alineadas, RPDG3 también permite permutar el ancho completo.

## 5. Colocación de una lista

Llamamos especiales a las tres copias finales de $p$ en el orden fijado.
Para cada lista colocamos físicamente el último índice especial en la primera columna.
Su incremento $t_i$ es cero.
Quedan dos especiales en las dos columnas finales.
Ordenamos estos dos por incremento decreciente.

Entre ellos y la columna primera ponemos los índices no especiales.
Los agrupamos por los grupos de la lista.
Los grupos se ordenan por cantidad creciente de especiales.
Dentro de cada grupo conservamos el orden fijado.
Estas permutaciones están permitidas por el §4.
Los índices de igual ancho se pueden reasignar libremente.

Igualamos todas las fases salvo la primera, que absorbe la suma restante.
Elevamos las columnas salvo la primera a una misma base.
La primera llega a la menor altura compatible que alcance esa base.
El desnivel es menor que $c$.
Colocamos los rectángulos de (1) con marcas en sus esquinas superiores derechas.
Omitimos los de altura cero, manteniendo sus esquinas formales en las comparaciones.

De un índice al siguiente del mismo grupo no especial,
el incremento baja exactamente el ancho siguiente.
El último no especial de un grupo con $j$ especiales termina con incremento $jp$.
El primer no especial del grupo siguiente tiene incremento al menos $jp$.
Sea $J$ el máximo número de especiales en un grupo.
Los dos especiales finales comienzan con incremento $(J-1)p$.
Retiramos la entrada de la última especial, cuyo incremento es cero.
Las tres posibilidades de multiplicidades son $3$, $2+1$ y $1+1+1$.
Los incrementos de la pareja final son respectivamente $(2p,p),(p,0),(0,0)$.
Por tanto al llegar a la pareja final y dentro de ella se baja a lo sumo $p$.

La primera columna tiene incremento cero y su base baja menos del ancho siguiente.
Así las sumas de coordenadas de las esquinas nunca disminuyen hacia la derecha.
Las bases no crecen hacia la derecha.
Como en DBCO, §3, no se alcanzan marcas ordinarias anteriores de las columnas posteriores.
Las marcas posteriores a la lista tienen suma mayor que su propia esquina.
Desde el borde de una columna ordinaria cuesta menos de $c$ subir a su marca.
Cruzar hasta otra marca de la lista requiere más de $c$ pasos horizontales.
Esto justifica (1), también con base $d$ arbitrariamente grande.

## 6. Cerrar las cuentas

Después de las listas volvemos al orden final.
Ajustamos las fases a las de las alturas $H_i$.
La suma requerida se conserva módulo $c$ por el §2.
Las alturas finales pertenecen a la clase común por $D\mid x_i$.
Podemos por tanto hacer el ajuste del §4.

Para cada ancho distinto $x$ y cada $0<r<c$ divisible por $D$
registramos el entero $n_{x,r}$ de transferencias recibidas menos las enviadas.
Se cuentan las dos operaciones del §3.
Las rotaciones conservan las fases de los anchos que cambian de sitio.
Por (2) la diferencia total de histogramas respecto de la referencia es
$$
                     \sum_{x,r} n_{x,r}[x]U_r.
$$
Se cumplen
$$
              \sum_x n_{x,r}=0,\qquad \sum_r r n_{x,r}\equiv0\pmod c.  \tag{3}
$$
La primera identidad vale por definición.
Para la segunda sumamos las alturas por ancho, siguiendo cada ancho en las rotaciones.
Sumamos las capas simples iniciales, las bases comunes y los incrementos de las listas.
Esto ya da las alturas finales módulo $c$ en cada ancho, por el §2.
La reserva solo añade múltiplos de $c$ a cada altura de referencia final.
El resto de la variación viene de las transferencias.
Esto prueba la congruencia, aun cuando se reasignen copias de un mismo ancho.

### Compensación previa

Insertaremos operaciones antes del trabajo principal, empezando y terminando alineados.
Podemos entonces usar rotaciones en el ancho completo para elegir cualquier sufijo.
Fijemos $x\ne p$.

**Envíos de $x$ a $p$.**
Con sufijo $x,p,p,p$ se puede enviar cualquier multiconjunto de cantidades $r$
cuya suma sea cero módulo $c$.
Para cada envío ajustamos las tres fases finales por el §4.
Fijamos la segunda de las cuatro fases en $a-r$ y la tercera igual a ella.
La cuarta compensa.
La operación de alturas en la primera pareja tiene $V< p+c$ y $h=c$.
Por tanto se admite cualquier $r$ pedido.
Al terminar, la primera fase recuperó su valor inicial.
Realineamos las tres finales por el §4.
Los ajustes internos entre copias de $p$ no dejan ningún registro neto.

**Envíos de $p$ a $x$ bajo la primera condición.**
Con pareja final $p,x$ empezamos alineados.
Repetimos etiquetas y después alturas, en ese orden, $c/D$ veces.
Al inicio de la repetición de índice $j$ desde cero,
las fases relativas al inicio son $-jx,jx$ módulo $c$.
Las cantidades enviadas son, módulo $c$,
$$
                        -(2j+1)x,\qquad (2j+2)x.
$$
La pareja vuelve a su fase inicial.
Todo múltiplo positivo de $D$ menor que $c$ aparece.
Si $c/D$ es impar, los índices pares bastan.
Si es par, los índices pares e impares cubren las dos paridades.
Se usa $\gcd(x/D,c/D)=1$.
Denotemos por $m_r$ las multiplicidades positivas de este recorrido.
Su suma ponderada $\sum_r r m_r$ es cero módulo $c$.

Elegimos $l\ge0$ de modo que $n_{x,r}+lm_r\ge0$ para todo $r$.
Hacemos $l$ recorridos de $p$ a $x$.

**Envíos de $p$ a $x$ bajo la segunda condición.**
Supongamos $D<c$. Escribamos $q=c/D$ y $t=p\bmod c$.
Tomemos el sufijo $p,x,p,p$ con fases inicialmente iguales.
Para cada $r$ no nulo divisible por $D$ y menor que $c$, hacemos lo siguiente.
Restamos la fase inicial común para dar las fases relativas.

Enviamos $t$ desde $x$ a la primera copia siguiente de $p$ tantas veces como haga falta.
Usamos el procedimiento para tres columnas del §4.
Sean $j$ los envíos, con $0<j<q$ y $jt\equiv r\pmod c$.
Ajustamos la última pareja hasta obtener $(0,-r,-r,2r)$.
Aplicamos la operación de alturas a la primera pareja con cantidad $r$.
Resulta $(-r,0,-r,2r)$.
Ajustamos la última pareja para obtener $(-r,0,0,r)$.
Una segunda operación de alturas envía $c-r$ y deja $(0,-r,0,r)$.
Ambas operaciones cumplen el contacto, pues $h=c$ y $V<x+c\le p+c$.
El ajuste final entre copias de $p$ recupera $(0,-r,-r,2r)$.

Repetimos esta pareja de envíos $l$ veces en total.
Con otros $q-j$ envíos de cantidad $t$ desde $x$ restauramos su fase inicial.
Ajustamos las dos últimas y terminamos alineados.
Al recorrer todos los $r$, cada cantidad se recibe $2l$ veces.
Esto incluye $r=c/2$ si corresponde.
Solo se envía desde $x$ la cantidad $t$, exactamente $q(q-1)$ veces.
Elegimos $l$ suficientemente grande para obtener registros no negativos en $x$.

**Conclusión común.**
En ambos casos llamemos $n'_{x,r}$ al registro actualizado.
Como cada recorrido termina alineado, sigue valiendo (3).
Enviamos $n'_{x,r}$ veces cada $r$ desde $x$ a $p$ por el primer procedimiento.
La congruencia de (3) autoriza el multiconjunto.
El efecto sobre el registro de $x$ es $-n_{x,r}$.
Realineamos por alturas ordinarias tras cada recorrido y tras los envíos.
Repetimos para cada $x\ne p$.
Por (3) también se anula el registro de $p$.
Cuando $D=c$ no hay transferencias y se omite toda la compensación.

### Alturas disponibles

Planificamos primero el trabajo principal sin compensación.
Su plan de fases depende solo de residuos y órdenes.
La compensación termina alineada y con un incremento común múltiplo de $c$.
Restauramos el orden inicial mediante RPDG3.
Por ello el mismo plan sigue siendo válido al trasladarlo.
Las cantidades de operaciones están acotadas según $c$ y la lista de anchos.
En efecto las inducciones solo usan permutaciones y residuos de listas de longitud fija.
Cada paso de ajuste en una pareja requiere a lo sumo $c$ repeticiones.
Hay a lo sumo $\binom e2$ listas.
Así los registros y la compensación también están acotados.
En cada paso elegimos las menores traslaciones que dejen los tramos de separación pedidos.
El costo vertical fuera de las bases $d$ está acotado en función de los mismos datos.
Todos los $d$ se usan uniformemente en todas las columnas.

Al terminar, las alturas alcanzadas no exceden $H-Rc+C$ para una constante de esos datos.
Elegimos $R$ suficientemente grande y completamos hasta los $H_i$ con rectángulos ordinarios.
El orden final es decreciente en altura y todas las fases son las requeridas.
Los últimos rectángulos mantienen sus edades por los anchos mayores que $c$.
Al seguir cada ancho, su crecimiento total fuera de listas y capas simples iniciales
es $Rc$ por copia en promedio, por la cuenta de parejas del §2.
Las rotaciones respetan esta contabilidad porque parten y terminan con alturas alineadas en las columnas de la banda.
La referencia total es exactamente $R[c]\sum_i[x_i]$.
Los registros compensados garantizan esa misma contribución real.
El criterio de Marcas prueba FPUX1. $\square$
