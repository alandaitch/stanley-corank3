# Tres órdenes acíclicos y pseudobosques con pesos libres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos resultados

**Lema de tres proyecciones.** Sea $S$ un uniforme de rango tres con
pesos enteros positivos. Fije tres órdenes de sus puntos, para los planos
$xy,yz,zx$ en ese orden de las coordenadas. Suponga que ningún par de
puntos está en el mismo orden relativo en las tres listas. Existe un
ideal puro para el vector $h$ del dual de la expansión cuya proyección
en cada plano está contenida en la escalera del orden indicado.

Se usan los órdenes **individuales**. La conclusión no permite fusionar
sin más dos letras adyacentes de una lista. Sí permite prescribir de
antemano los tres órdenes individuales, sin cota de pesos.

**Teorema candidato a mano.** Sea $N$ un matroide simple de rango tres
con núcleo uniforme $S$ y otros puntos $Q$. En $Q$ se da un grafo simple
con a lo sumo un ciclo por componente. A cada arista $uv$ le corresponde
un color $c\in S$, distinto para aristas incidentes. Todas las rectas de
tres o más puntos son las ternas $uvc$ así indicadas. Fije órdenes sobre
$S$ como en el lema. Para cada ciclo se exige que en alguno de los órdenes
se cumpla lo siguiente.

- En el intervalo cerrado desde el menor hasta el mayor color del ciclo
  no aparece ningún color de una arista que sale del ciclo hacia un árbol.
  Solo se consideran las aristas con un extremo en el ciclo y otro fuera.

Entonces el vector $h$ del dual de la expansión es una O-sucesión pura
con **todos** los pesos enteros positivos. Cada ciclo puede usar un
orden distinto entre los tres. En particular, si el conjunto de colores
usados en los ciclos es disjunto del de sus aristas salientes, basta
un orden con los primeros colores al comienzo.

Cuando bastan uno o dos órdenes no se requiere comprobar la condición de
pares, pues se puede elegir otro orden como el inverso del primero. En
estos casos también se puede usar la pila con dos órdenes del §2 de
[Cuatro centros ponderados](CUATRO_CENTROS_PONDERADOS.md), simplificada
al no haber fusiones. Con un solo orden basta cualquier núcleo que admita
la proyección sobre ese orden, incluso si tiene rectas largas propias.
En este último caso las ternas indicadas son todas las rectas de tres o
más puntos fuera del núcleo.

## 2. Del borde del triángulo al uniforme

Escriba $a_i$ para los pesos y $n=\sum a_i$. La escalera de un orden
en $xy$ es la unión de los rectángulos de lados $(t,n-t)$ desde el
origen, donde $t$ recorre las sumas parciales propias de ese orden.
Usamos exponentes desde cero y lados superiores excluidos.

Por [Ardila y Ceballos, teorema 4.2](https://arxiv.org/pdf/1111.2966#page=9)
hay una teselación del triángulo de lado $|S|$ por triángulos unitarios
de la misma orientación y rombos unitarios, con los órdenes de colores
dados al recorrer los tres lados. Tomamos las coordenadas baricéntricas
de suma $|S|$ sobre la retícula. En el lado $z=0$ se lee al aumentar
$x$, en $x=0$ al aumentar $y$ y en $y=0$ al aumentar $z$. Esto recorre
el borde en un sentido cíclico. Según el coloreo de la subdivisión mixta
en el §3 del mismo trabajo, hay un triángulo de cada color, sus tres
lados llevan su color y en cada rombo los lados opuestos comparten color.

Multiplique el vector de cada arista de color $i$ por $a_i$. El contorno
de cada pieza sigue cerrando, luego la integración de los vectores da
posiciones para los vértices. En efecto, todo ciclo es suma de contornos
de piezas con signos. Fijado un extremo del triángulo, el borde recorre
el triángulo de suma $n$. Los interiores de las piezas no se superponen.
Para un punto fuera de todas las aristas la suma de los índices de los
contornos es el índice del borde por cancelación. Cada pieza mantiene
su orientación y es convexa. La suma es uno en el interior y cero fuera.
Esto da el recubrimiento por finitud y cierre. En un punto interior de
una arista compartida las dos piezas originales cubren los dos lados
localmente. No puede aparecer allí un vértice de otra pieza. En un
vértice se conservan los ángulos de las piezas incidentes y llenan su
entorno en el triángulo, lo cual también excluye identificaciones nuevas.
Así se tiene de nuevo una subdivisión cara a cara.

Para comprobar la cuenta de pares se puede variar independientemente cada
peso positivo en esta construcción. En unidades del área de un triángulo
unitario resulta
$$
             (\sum_i a_i)^2=\sum_i a_i^2+2\sum_{R}a_{i(R)}a_{j(R)},
$$
donde $R$ recorre los rombos y se toman sus dos colores. Por comparación
de coeficientes hay exactamente un rombo por par de puntos distintos.

Apliquemos [Polígonos truncados](POLIGONOS_TRUNCADOS.md), §1. Cada
triángulo aporta $[a_i]$. El rombo de $i,j$ se obtiene como suma de dos
segmentos de distinta dirección, salvo traslación. Sus truncamientos
positivos son $a_i,a_j$ y aporta $[a_i+a_j]-[a_i]-[a_j]$. No hay lados
subdivididos. Sumando se obtiene
$$
           \sum_{i<j}[a_i+a_j]-(|S|-2)\sum_i[a_i],
$$
exactamente el perfil del uniforme. El ideal se construye con los
vértices interiores $v$ y las cajas de lados $v_x,v_y,v_z$.

Para la proyección en $xy$, desde cada vértice interior se puede ir por
una arista que disminuya $z$. En efecto las aristas incidentes rodean el
vértice. El paso no reduce ni $x$ ni $y$, ya que las aristas son paralelas
a los lados del triángulo. Iterando se alcanza $z=0$ sin llegar antes a
otro lado. Se obtiene una suma parcial propia $t$ en ese borde con
$v_x\le t$ y $v_y\le n-t$. El mismo argumento sirve en los otros dos
planos y prueba el lema. $\square$

## 3. Un orden para una componente

Usamos [Ciclos de colores libres](CICLOS_DE_COLORES_LIBRES.md), abreviado
CL, y [Bosques por postorden](POSTORDEN_BOSQUES.md), abreviado BP.
Se fija en todo este apartado el orden de los colores de $S$.
Al insertar un punto se forma la palabra de los grupos de la contracción
sobre los anteriores. Una pareja se cierra al insertar el segundo extremo
de una arista. Si el pivote, es decir el punto de la fila anterior, pesa
$P$, cada corte previo requiere un corte nuevo con avance en $[0,P]$.
Se pueden abrir todos los grupos de la fila previa para comprobar esto.
Los espacios entre colores consecutivos, también con otras letras dentro,
se llamarán huecos.

Sea $v_1,\ldots,v_m$ el orden cíclico y $c_i$ el color de $v_iv_{i+1}$
elegidos por el lema del §3 de CL. Use $h=v_1$, $B=c_m$ y el índice $j$
de ese lema. Por reflexión suponga $c_1<B$. Se tiene
$$
        c_j\le c_1<B,\qquad w(v_j),w(v_{m-1})\ge w(h).
$$
Suprima provisionalmente la arista de $h$ a $v_m$ y enraíce el árbol
resultante en $v_m$. Se procesa en postorden como en BP. En particular
cada $v_i$ anterior a $v_m$ es hijo de $v_{i+1}$. El pivote de la fila
de cada progenitor es su hijo de mayor peso, elegido como último hijo.
En la raíz se hace esta elección sin contar a $h$, que igualmente no
supera el peso del pivote por la desigualdad anterior.

Recordamos la regla de BP con algo de detalle.

1. Para un progenitor con pivote de color de arista $C$, cada otro hijo
   de color $D$ se guarda en el hueco inmediato de $D$ hacia $C$. Se lo
   coloca al aparecer en una palabra, justo después de su propia fila.
   Esa nueva fila es de una hoja por el postorden. No tiene fusiones,
   por lo que se puede introducir la letra en cualquier posición.
2. En la fila del progenitor, cada hijo guardado pasa dentro de su hueco
   junto a $D$ para formar pareja. Los tramos de movimiento son disjuntos.
   Si $D<C$, el tramo $D\ I\ u$ se vuelve $[D,u]\ I$ y los cortes
   afectados avanzan $w(u)$. A la derecha de $C$ vale el reflejo y se
   incluye el desplazamiento por la inserción del pivote, que se fusiona
   con $C$. Allí los avances son $P$ o $P-w(u)$. Las demás letras
   pendientes no salen de su hueco.

La arista suprimida exige cerrar también $[h,B]$ en la raíz. Para ello
bastará que, al llegar a la raíz, $h$ esté pendiente en el hueco de $B$
hacia el color $C_*$ del pivote de la raíz. Su masa ya es admisible.
Hay una excepción si se hace el traslado y el cierre en un mismo paso,
tratada abajo.

## 4. Trasladar la primera letra

En la fila de $v_2$ la pareja de $h$ con $c_1$ se abre al pasar a la
siguiente fila, pudiendo dejar $h$ inmediatamente después de $c_1$.
Si el paso siguiente es ya el traslado, usamos esa apertura en la
comparación. Hasta el traslado $h$ se conserva en ese hueco. Aunque se
entrecrucen allí pagos de otros subárboles, por BP no la sacan de él.

**Caso 1.** $v_j$ no es el último hijo de $v_{j+1}$. Tras la fila de
$v_j$ se entra a una hoja. Se puede colocar a $v_j$ en su hueco
prescrito y a la vez mover a $h$ hacia la derecha hasta el hueco de $B$
hacia $C_*$. Si $h$ ya está en ese hueco no hace falta moverla. En otro
caso se coloca a $v_j$ antes de la posición vieja de $h$, posible por
$c_j\le c_1$. Si coincide el hueco se coloca primero a $v_j$.
Los avances son cero, $w(v_j)$ o $w(v_j)-w(h)$. Tras este paso $h$
se trata como hijo pendiente adicional de la raíz. No coincide su color
con ningún otro de los hijos de la raíz.

**Caso 2.** $v_j$ es el último hijo de $v_{j+1}$. En esa fila se agranda
$c_j$ con $v_j$. Las demás parejas nuevas salvo el posible cierre del
ciclo corresponden a aristas salientes del ciclo. Sus colores quedan
fuera del intervalo de los colores del ciclo. En particular, los tramos
de BP de esos hijos se sitúan a la izquierda de $c_j$ o a la derecha
de $B$. Se puede mover $h$ hacia la derecha en el mismo paso.

Si $j<m-1$, se la mueve al hueco de $B$ hacia $C_*$. Si el hueco está
a la derecha de $B$, se la pone justo después de $B$, antes de cualquier
tramo de BP de ese lado. Si está a la izquierda se la pone justo antes
de $B$, o se la deja si ya estaba en el hueco. Los únicos cortes que
reciben $w(v_j)-w(h)$ en vez de $w(v_j)$ quedan entre la posición vieja
de $h$ y la nueva. No se alteran los avances de los tramos de BP, ni
siquiera cuando uno de ellos usa letras del hueco inmediato a la derecha
de $B$, pues empieza en su hijo y este se deja después de $h$.
Así se prepara el pago de $h$ en la raíz.

Si $j=m-1$, el pivote de la raíz es el propio $v_j$. Se lleva $h$ desde
su posición entre $c_j$ y $B$ hasta cerrar $[h,B]$ por la segunda
variante del §2 de CL. Los otros tramos están fuera de la zona de ese
movimiento. Esto cubre los dos casos.

La primera hoja recibe la proyección del núcleo en el orden elegido.
Al comenzar otra componente con el mismo orden se abren las parejas
viejas y se agrega el último punto en cualquier lugar, pues se comienza
en una hoja. Para componentes sin ciclo se usa directamente BP.
Esto da la afirmación con un orden.

## 5. Tres ejes

Asigne cada componente a uno de los órdenes que le sirve y trabaje
sucesivamente sobre $xy,yz,zx$, con losas en el eje ausente. Al agregar
un punto de peso $a$ por el eje $z$, una proyección antigua en $yz$ se
conserva dentro de la escalera obtenida al poner el punto al final de
esa lista. En efecto, los cortes viejos ganan $a$ de altura para cubrir
el traslado. El último corte antes de la letra nueva cubre la losa, pues
en ella $z<a$ y $y$ es menor que la masa anterior. En $zx$ se pone el
nuevo punto al comienzo por la misma razón. Las otras dos inserciones
funcionan por rotación.

Los puntos agregados a una lista que aún no se ha usado quedan en los
extremos y no cambian ningún intervalo entre colores del núcleo. Al
procesar la lista, todos estos puntos son individuales en las nuevas
contracciones, porque no hay aristas entre componentes. Se aplica la
construcción anterior en cada eje y queda probado el teorema. $\square$

## 6. Una familia que usa los tres órdenes

Para seis colores $0,1,\ldots,5$ use
$$
          012345,\qquad351402,\qquad425031 .
$$
Por inspección de los quince pares ningún par tiene el mismo sentido en
las tres listas, y los quince pares aparecen exactamente una vez como
vecinos. Para cada par $a,b$ ponga una componente de cuatro vértices en
ciclo con colores alternados $a,b$. De cada vértice salen cuatro aristas
a cuatro hojas propias, una de cada uno de los demás colores. En el
criterio del §1, $a,b$ deben ser vecinos en alguna lista, porque cualquier
otro color es de arista saliente. Con dos órdenes se cubren a lo sumo
diez pares. Esta separación solo se refiere a la hipótesis del teorema.

Se pueden concatenar bloques de seis colores en un mismo orden de bloques
en las dos primeras listas y en el inverso en la tercera. Para cada par
vecino de alguna lista, incluso entre bloques, se usa la misma receta,
con una hoja de cada otro color por vértice. La aciclicidad se comprueba
dentro de cada bloque o por el orden relativo de los bloques. El número
de colores y el de pesos diferentes pueden crecer sin límite.

### 6.1. Hasta cuatro colores sin condición de intervalos

**Corolario.** Con un núcleo uniforme de a lo sumo cuatro puntos, el
teorema vale para cualquier pseudobosque con aristas coloreadas como en
el §1, sin exigir la condición de intervalos.

Para cuatro colores tomamos los órdenes
$$
                       0123,\qquad0321,\qquad1320 .
$$
Son acíclicos y los seis pares aparecen como primera o última pareja de
alguna lista. Para menos colores se eliminan las letras que sobran.
En rango menor que tres se usa el núcleo vacío como ideal.

En cada ciclo elija como $h$ un vértice de peso mínimo. Los dos colores de
las aristas incidentes en $h$ aparecen en un extremo de una lista.
Asigne la componente a esa lista. Por reflexión local podemos suponer que
son los dos últimos, $A,B$ en ese orden. Recorrer una palabra al revés
refleja las ventanas por complementos. Si la componente se procesa tras
otras, puede haber letras adicionales en los extremos, pero ninguna es
un color del ciclo o de sus árboles. El orden de los colores sigue siendo
el indicado.

Recorra el ciclo desde $h$ empezando con la arista de color $A$ y
dejando para el final la de color $B$. Aplique el postorden del §3.
Al abrir la pareja $[A,h]$ deje $h$ inmediatamente a la derecha de $A$.
Ya está en el hueco de $B$ hacia el color del pivote de la raíz, pues
todos los demás colores están antes de $B$. El pivote pesa al menos
lo que pesa $h$. Así en la raíz se puede hacer la fusión pendiente
sin traslado a través de colores intermedios. Se aplican el §3 y el
pegado del §5. $\square$

## 7. Control

El [programa](control_tres_ordenes_y_pseudobosques.py) con Python 3 y
aserciones activas da el [registro](tres_ordenes_y_pseudobosques.log).
Se ensayaron 880 ciclos de longitud entre tres y trece, con árboles
adjuntos, en los que se comprobaron 1 276 849 ventanas entre filas.
En 423 de los ciclos el paso de traslado fue hacia una hoja.

Para el ejemplo de seis colores se empleó un núcleo explícito. El
programa enumera asignaciones de los seis pesos a los tres ejes mediante
desigualdades de diferencias en tres variables. En la lista de sitios
cada cadena de seis dígitos indica los ejes asignados a los seis colores
en el orden $0,\ldots,5$, donde los dígitos $0,1,2$ indican $x,y,z$.
Se construyeron las losas de los tres ejes y se volvió a calcular la
serie del ideal final por alturas de columnas. En tres ensayos con masa
306, 611 y 899 coincidió con el numerador matroidal en todos los grados.
En cada caso hay 306 puntos, 300 ternas y 46 060 sitios. El control no
interviene en las pruebas.
