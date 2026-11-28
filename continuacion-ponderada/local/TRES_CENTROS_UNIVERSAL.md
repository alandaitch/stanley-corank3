# Tres centros independientes y emparejamientos exteriores de pesos arbitrarios

**Teorema.** Sean tres clases independientes de una simplificación de rango tres.
Todas las demás clases forman un conjunto uniforme.
Cada recta no ordinaria contiene un centro y exactamente dos exteriores.
Entonces el vector $h$ del dual admite un ideal monomial puro.
Cada clase, central o exterior, puede tener cualquier peso entero positivo.
No se limita la cantidad de exteriores.

Las triples incidentes en cada centro definen un emparejamiento parcial sobre los exteriores.
Ninguna pareja real puede estar en dos emparejamientos, por unicidad de la recta entre dos puntos.
Fijemos un desempate y llamemos altos a los tres exteriores de mayor peso.
Con dos o menos exteriores se aplica directamente el [caso finito](../raiz/PILA_DE_TRES_PAREDES.md).
A partir de ahora hay tres altos positivos.

## El tablero y los ceros auxiliares

Para $n$ exteriores agreguemos $n$ etiquetas auxiliares de peso cero.
En cada color, asociemos cada exterior sin compañero a un auxiliar diferente.
Los auxiliares restantes son tantos como exteriores ya emparejados, y por tanto son pares en cantidad.
Agrupémoslos de dos en dos. Resultan tres emparejamientos perfectos.
Las parejas entre dos altos siguen siendo aristas verdaderas.
Cada grupo tiene la masa de un grupo original o masa cero.
Al suprimir grupos nulos se recuperan todas las escaleras originales.

Usaremos un color $A$ como pared horizontal y los otros dos, $B,C$, como verticales.
Elegiremos dos altos $a,c$ como guardas y un tercero $f$ como primer punto.
Las guardas se reservan hasta el final.
Cualquier punto distinto de esos tres pesa a lo sumo la menor de las guardas.
Esto sigue siendo cierto cuando $f$ supera el peso de ambas.

Sea $\tau$ un orden de eliminación de los restantes puntos, empezando en $f$.
Sea $\pi$ un orden horizontal de los supervivientes de $f$, empezando en $a$ y terminando en $c$.
En cada fila, usemos los supervivientes de $\tau$ con el orden inducido por $\pi$.
Para un prefijo eliminado de masa $P$ y un corte horizontal $s$, tomemos la caja
$$ (s,W-P-s,P), $$
donde $W$ es la masa exterior total.
El [lema de la pila uniforme](../raiz/PILA_DE_TRES_PAREDES.md) demuestra que estas cajas realizan el polinomio del núcleo.
Se omiten cajas de anchura cero. En particular, los pasos de altura cero no agregan ninguna fila.
En la especialización, un corte cero o total nunca certifica una caja con ambas anchuras positivas.

Las escaleras horizontales decrecen entre pisos: quitar una parte conserva el corte inferior o lo desplaza exactamente esa parte.
Por tanto basta alojar la primera escalera horizontal.
Para cada prefijo propio $s$ de $\pi$ alcanza un corte de $A$ en $[s,s+w_f]$.
Para las verticales basta un corte de grupos en $[P,P+g]$ por margen $g$.
En efecto, los extremos $a,c$ de $\pi$ viven mientras exista una fila.
La anchura máxima en la dirección lateral correspondiente es $W-P-g$.
Podemos intercambiar $a,c$ al construir la horizontal, según la asignación de márgenes.
El [pegado cúbico](../raiz/PAREDES_PONDERADAS.md) convierte esas tres inclusiones en el ideal pedido.

## Cuando la pared horizontal separa los tres altos

Supongamos que algún color $A$ no tiene pareja entre altos.
Los tres pertenecen entonces a grupos distintos en $A$.
Primero resolveremos las dos paredes verticales. Su unión alternante consta de ciclos pares.
Un par compartido de auxiliares puede dar un ciclo de longitud dos.

**Tres altos en un ciclo.** Dos ocupan la misma paridad. Tomémoslos como guardas.
Empecemos en el tercero.
El [barrido para distancia par](CICLO_CON_GUARDAS.md) aloja ambas paredes.
Recordemos sus comparaciones para permitir que $f$ supere a una guarda.
Entre guardas hay dos arcos abiertos impares.
En el arco que contiene $f$, cada corte inicial es una subcadena impar $K$ y uno de sus vecinos.
El prefijo impar ya contiene $f$.
Al agregar el vecino menor, ambas fronteras dominan el prefijo par.
Al alcanzar una guarda se congela ese extremo y se avanza por el otro de a dos.
El vecino bajo tiene peso hasta la guarda. Cada color conserva la guarda que finalmente alcanza.
En el otro arco los cortes sustituyen un extremo bajo por una guarda.
Todos sus extremos pesan hasta ambas guardas, pues $f$ ya pertenece al arco completo.
El argumento permite insertar en esa frontera cuantos ciclos libres queden.
Así cada estimación sigue válida con el $f$ más pesado.

**Dos altos juntos y uno en otro ciclo.** Usemos los dos juntos como guardas.
Empecemos en el tercer alto, dentro de un ciclo libre.
Recorramos primero ese ciclo y después los otros ciclos libres.
En cada uno expandimos subcadenas impares, agregando el menor de sus dos vecinos primero.
Sus cortes son la subcadena y un vecino de cada color.
En el primer ciclo el único punto que podría exceder un margen es el inicio.
Ya está en la subcadena, por lo que sólo los vecinos bajos entran en la comparación.
Al cerrar cada ciclo se suman masas iguales a ambos cortes y al prefijo puntual.

Queda el único ciclo de ambas guardas, sin primer punto prescrito.
Usemos el [barrido desde la antípoda de la guarda mayor](CICLO_CON_GUARDAS.md).
Para las subcadenas impares $K$ centradas allí, los cortes son $K+l,K+r$.
Nunca incluyen a la guarda mayor.
Si $K$ contiene la menor guarda, la sustituimos puntualmente por el máximo bajo todavía fuera de $K$.
Los prefijos impares quedan anidados. Entre ellos se agrega primero el menor punto nuevo.
El lema demuestra que ambas paredes caben con el margen de la guarda menor.
Los traslados por ciclos libres previos no cambian las ventanas.

**Tres ciclos distintos.** Reservemos los dos altos mayores y empecemos por el tercero.
Completemos todos los ciclos libres desde ese inicio.
En el ciclo de la guarda menor, recorramos el camino impar obtenido al quitarla.
Al completar ese camino, ambas paredes incorporan su guarda al corte.
En el ciclo de la mayor, recorramos desde el centro el camino que evita esa guarda.
Cada corte mantiene la guarda menor y reemplaza un extremo bajo del camino.
Los extremos entran en parejas con el mayor primero.
Es la [construcción para guardas separadas](CICLO_CON_GUARDAS.md).
El último corte sigue omitiendo una arista.

En los tres casos obtenemos los márgenes verticales y sabemos qué guarda requiere cada color.
Ordenemos ahora $A$ comenzando por el grupo de $a$ y terminando con el de $c$.
Al construir $\pi$, saquemos $f$ de su grupo.
Dentro de cada pareja anterior a su grupo, pongamos el mayor primero.
Dentro de cada pareja posterior, pongamos el menor primero.
Así $a,c$ son extremos: cualquier compañero exterior pesa hasta ambas guardas.
En una frontera de grupos sirve el mismo corte de $A$, o éste aumentado en $w_f$.
Antes del grupo de $f$, un corte interior se completa sumando el menor de la pareja.
Después, se alcanza la frontera anterior sumando $w_f$ y restando el menor de la pareja.
Ambos menores pesan hasta $w_f$, porque ninguna pareja reúne a dos altos.
La primera pared queda cubierta.

## Cuando cada color empareja dos altos

Cada color contiene exactamente una pareja entre altos.
Todas son verdaderas y las tres son distintas. Por tanto forman un triángulo.
Tomemos como $f$ un alto de peso máximo.
Sea $A$ el color que empareja entre sí a los otros dos, ahora guardas $a,c$.
Los dos colores verticales contienen el camino de dos aristas $a,f,c$.
Las guardas están en un mismo ciclo y tienen la misma paridad.
El primer barrido anterior funciona desde $f$ y permite insertar todos los demás ciclos.

Falta la pared horizontal, donde ahora las guardas están en la misma pareja.
Ordenemos los grupos de $A$ como $(a,c)$, las parejas ordinarias, y finalmente $(f,u)$.
Para $\pi$, pongamos $a$, ambas clases de cada pareja ordinaria, luego $u$, y al final $c$.
Esto admite cualquier orden de las guardas exigido por las dos verticales.
Si $S$ es la masa de las parejas ordinarias ya completas, existe el corte $w_a+w_c+S$.
En la frontera puntual $w_a+S$ su diferencia vale $w_c$.
Tras entrar al primer punto ordinario $v$ de la pareja siguiente, vale $w_c-w_v$.
Después de $u$, la última frontera anterior tiene diferencia $w_c-w_u$.
Todos esos desplazamientos pertenecen a $[0,w_f]$, pues $w_v,w_u\le w_c\le w_f$.
Esto cubre la primera escalera, incluso cuando no hay parejas ordinarias.

Las tres inclusiones en las escaleras quedan demostradas en todos los casos.
El certificado cúbico produce el vector del dual y maximales de grado común. $\square$

**Corolario.** Las tres rectas entre centros pueden prolongarse mediante extensiones principales.
Cada nueva clase admitida por esas extensiones puede recibir peso independiente.
Lo demuestra el [lema de prolongación simultánea](../raiz/EXTENDER_TRES_RECTAS.md), aplicado al certificado obtenido.

## Controles

El [programa constructivo](tres_centros_universal.py) generó 624 espacios de incidencia efectiva.
Incluyó 218 triángulos cromáticos y las tres distribuciones restantes entre ciclos.
Reconstruyó las proyecciones de 295.672 cajas y verificó 1.084.441 monomios por incidencias.
También ensayó pesos de hasta 999 en los controles de inclusión. [Registro](tres_centros_universal.log)

Una [revisión independiente](../geometry/rev_universal_tres.py) verificó órdenes y cortes por subconjuntos y umbrales.
Cubrió 832 orientaciones e incluyó 111 triángulos. [Registro independiente](../geometry/rev_universal_tres.log)
