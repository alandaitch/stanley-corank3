# Rectas de masa hasta seis alrededor de los puntos ponderados

**Teorema.** Supongamos que cada recta que contiene algún punto no unitario pesa hasta seis.
Las rectas constituidas exclusivamente por puntos unitarios pueden tener cualquier longitud.
El vector $h$ del dual es una O-sucesión pura.

**Generalización.** Elijamos un fondo de puntos, todos con multiplicidad entera positiva $b$.
Sea $a$ la multiplicidad mínima de los puntos restantes.
Cada recta que toca esos puntos pesa hasta $2a+2$.
Pedimos que el primer punto añadido tenga tercer rayo de hasta cuatro puntos del fondo.
Alcanza $a+2<5b$ para asegurar esa condición con cualquier orden de eliminación.
No imponemos ninguna condición sobre las rectas internas del fondo.

Con fondo vacío, la condición inicial es automática.
Si todos los puntos pertenecen al fondo, basta dilatar el teorema simple.
El primer enunciado se deduce tomando el fondo de todas las clases unitarias.
Si la menor multiplicidad restante es dos, aplicamos directamente la generalización.
Si es mayor, se puede usar el mismo argumento con umbral $a=2$ y ninguna etapa mínima.
La primera clase de peso al menos tres tiene rayos de hasta tres unitarios.

## Una escalera inicial prescrita

Sea $Q$ una geometría simple y $p$ un centro adicional.
Supongamos que, aparte de los dos mayores, sus rayos contienen hasta cuatro puntos de $Q$.
Reservemos para el final un rayo máximo. Leamos los otros por tamaño decreciente.
Entonces $Q^*$ admite un ideal puro con proyección en la escalera de ese orden.

Para rango dos en $Q$, la primera incorporación que alcanza rango tres da directamente el prisma.
Para rango tres, escribamos $H$ para la máxima longitud de una exterior por fuera de $p$.
Los [teoremas de las exteriores hasta seis](SEIS_EXTERIORES.md) admiten cualquier orden si $H\le6$.
Si hasta dos rayos alcanzan cuatro, sirve el [teorema del tercer rayo tres](TERCER_RAYO_TRES.md).
Su orden lateral es exactamente el prescrito; su construcción por triángulos admite cualquier orden.
Con tres o más rayos de cuatro y $H\ge8$, aplica la [prueba del tercer rayo cuatro](TERCER_RAYO_CUATRO.md).
Su rama lateral usa ese mismo orden. Los triángulos caben en cualquier escalera con ese rayo máximo.

Resta $H=7$ con tercer rayo de cuatro. Sean $r,B$ los mayores tamaños.
Sean $n$ los rayos de al menos cuatro y $s$ la cantidad total.
Si la prueba lateral falla, las únicas obstrucciones pendientes tienen tamaño cuatro.
Si $7\ge r$, retiremos una exterior máxima. Pongamos $T=\sum_{L\ne L_0}(|L|-3)^+$ y $U=|Q|-7$.
El fallo y la transversalidad dan $T\le3n-r-4$ y $U\ge r+B+3n-8+s-7$.
El lema de triángulos del mismo teorema empaqueta las exteriores de tamaño cuatro o superior.
Para las secundarias, $\binom\ell2\le6(\ell-3)$ cuando $4\le\ell\le7$.
Cada punto externo a $L_0$ determina al menos seis parejas transversales con ella.
Por tanto las cantidades $e_2,e_3$ de exteriores ordinarias y triples verifican
$$e_2+3e_3\ge6U-6T\ge6(2r+B-4+s-7)>3(s-1).$$
Si $r>7$, la principal es el rayo mayor y $T$ incluye todas las exteriores.
Tenemos $T\le3n-7$ y $V=W-r\ge4(n-1)$.
Las parejas transversales suman al menos $rV$ y quedan $e_2+3e_3\ge rV-6T$.
Como $(r-3)V\ge20(n-1)>6(3n-7)$ y $V\ge s-1$, vuelve a quedar el presupuesto.
El [lema de marcas exteriores a los triángulos](TRIANGULOS_DISJUNTOS.md) completa esa escalera.
Esto demuestra el enunciado sobre la semilla. Su dilatación permite cualquier multiplicidad común $b$.

## Reservar la última parte

Trabajemos primero con el fondo y todos los puntos de multiplicidad mínima $a$.
Pongamos $D=a+2$. Para cada punto elegible $q$, contemos los grupos de peso $D$ en su contracción.
Eliminemos sucesivamente un punto que minimice esa cantidad. Incorporaremos los puntos en orden inverso.
Usamos el [lema del mínimo de grupos máximos](../local/MASA_SEIS_COMPLETA.md).
Repasamos su argumento, pues necesitamos otra permutación de las filas.

Sea $q$ un centro eliminado y $p$ el inmediatamente siguiente en la eliminación.
Sean $t,t'$ los conteos registrados, respectivamente.
Quitar $q$ sólo afecta una recta de $p$. Por eso $t'\ge t-1$.
Si $t'=t-1$, esa recta tenía peso $2a+2$ antes de quitar $q$.
En la contracción posterior de $p$ deja una parte de peso dos.

En cada fila reservemos una parte máxima para el final.
Pongamos todas las demás en orden de peso decreciente.
La fila de $p$ suma $W$; la de $q$ suma $W+a$.
Cada corte viejo propio $s$ debe encontrar uno nuevo en $[s,s+a]$.

Si $t=0$, todo salto nuevo es hasta $a+1$ y esa ventana contiene un corte.
Los extremos de la ventana están entre uno y $W+a-1$, luego el corte es propio.
Con $t>0$, la fila nueva empieza con $h=t-1$ grupos de peso $D$ y termina con otro.
La vieja empieza con $h'=\max(t'-1,0)$ grupos así cuando tiene alguno.
En ambos prefijos comunes los cortes coinciden.
Si $h'<h$, necesariamente $t'\ge1$, $t'=t-1$ y $h'=h-1$.
La fila antigua tiene una parte de peso dos y conserva una parte de peso $D$ al final.
Por tanto su primera parte después del prefijo pesa al menos dos.
El único entero interior sin alcanzar el siguiente múltiplo de $D$ era $Dh'+1$.
Este entero no es corte antiguo.

Las brechas interiores restantes de la fila nueva miden hasta $a+1$.
La última brecha de tamaño $D$ empieza en $W+a-D=W-2$.
Todo corte antiguo es hasta $W-2$: su última parte pesa $D$ si $t'>0$.
Si $t'=0$, entonces $t=1$ y la parte antigua máxima pesa al menos dos.
Así ningún corte antiguo entra en el interior de la brecha final.

Las cajas correspondientes a los cortes quedan anidadas por esa comparación.
En la primera etapa de rango tres, la semilla prescrita sirve porque el fondo tiene tercer rayo hasta cuatro.
Cuando el fondo tiene rango menor, usamos el prisma en la primera etapa de rango tres.
Desde allí cada nueva escalera contiene la proyección de las cajas anteriores.
El [pegado por contracción y eliminación](../raiz/MARCAS.md) da el polinomio ponderado correcto.
Además, todas las anchuras normales son al menos la multiplicidad recién insertada.

Ahora agreguemos los centros restantes, de pesos mayores que $a$, en cualquier orden.
Los grupos incidentes en cada uno pesan hasta $a+1$.
Una caja anterior de anchuras $(x,y,z)$ tiene $z\ge a$ y $x+y+z=W$.
Su ventana $[x,W-y]$ contiene al menos $a+1$ enteros interiores a $[0,W]$.
Encuentra un corte propio en cualquier orden de esos grupos.
El mismo pegado completa la prueba. $\square$


El [generador de espacios y de ideales](fondo_libre_masa_seis.py) reconstruyó cien incidencias.
Incluyeron 134 rectas unitarias largas, hasta trece puntos cada una.
Verificó 4.489.097 monomios durante los pegados y 136 bajadas críticas. [Registro](fondo_libre_masa_seis.log)
La [revisión independiente](../hall/rev_maximo_ultimo.cpp) verificó 45.774.714 pares de filas.
Entre ellos, 7.270.415 exigían la comparación del incremento crítico. [Registro](../hall/rev_maximo_ultimo.log)

## Permitir una recta ponderada de masa arbitraria

**Corolario.** Permitamos también una recta designada $L$ con pesos completamente libres.
Sólo las rectas distintas de $L$ que contienen no unitarios deben pesar hasta seis.
Basta que exista una clase de multiplicidad al menos tres.
También basta que todas las clases no unitarias pertenezcan a $L$.

Si $L$ no contiene clases ponderadas, ya sirve el teorema anterior.
Empecemos con el fondo de todas las unidades e incorporemos sólo los no unitarios de $L$.
Denotemos por $F$ la masa que entonces queda fuera de $L$. Permanece fija durante este bloque.
Por cada centro de $L$, toda parte exterior pesa hasta cuatro.
La colección de esas partes no cambia al agregar otros centros de $L$.

Ordenemos los centros de $L$ por cantidad $t$ no creciente de partes exteriores de cuatro.
Dejemos al final una clase de peso al menos tres, si existe en $L$.
Eso es posible porque tal clase tiene $t=0$.
En la fila de cada centro reservemos el mayor grupo al final.
Ante empate preferimos el grupo de $L$. Las demás partes van en orden decreciente.
En la primera fila sólo el grupo de $L$ podría tener más de cuatro unidades.
El lema de la semilla proporciona la escalera solicitada.

Sean $g$ la masa dentro de $L$ antes de incorporar $p$ y $g'=g+w_p$.
La fila antigua suma $F+g$. Sus cortes son hasta $F$, pues su última parte alcanza $g$.
Si $g'\le3$, los cuatros sólo son exteriores.
Su cantidad no aumenta y vale la prueba de los prefijos y extremos anterior.
Si $g,g'\ge4$, ambas filas terminan en $L$. Sus prefijos contienen todos los cuatros exteriores.
Ningún corte antiguo penetra en la última brecha nueva, que comienza en $F$.
Los cortes del prefijo nuevo también pertenecen al antiguo.
Más adelante alcanzan el siguiente corte nuevo en hasta dos pasos.

Resta $g\le3<g'$. La fila nueva termina en $L$.
Si $w_p\ge3$, la ventana cubre incluso las brechas exteriores de cuatro.
En caso contrario $w_p=2$ y necesariamente $g\ge2$.
El prefijo antiguo puede tener, a lo sumo, un cuatro menos que el nuevo.
Esto sólo ocurre si la fila antigua reservó un cuatro exterior en su extremo final.
Su parte de masa $g\ge2$ quedó entonces dentro de la lista decreciente.
La parte inmediatamente posterior al prefijo antiguo pesa, por tanto, al menos dos.
Nuevamente evitamos el único entero peligroso de la brecha de cuatro.
Esto completa el bloque de $L$, incluso si el rango tres se alcanza mediante un prisma intermedio.

Si no quedan excepciones exteriores, ya terminamos.
Cuando algún centro de $L$ pesaba al menos tres, todos los maximales terminan con espesor normal tres o mayor.
Cuando todos los no unitarios de $L$ pesaban dos, el espesor normal es al menos dos.
En este último caso, agreguemos ahora un exterior de peso al menos tres, que existe por hipótesis.
Cada grupo por él pesa hasta tres, pues su recta es distinta de $L$.
Las ventanas de longitud dos contienen tres enteros consecutivos, por tanto alcanzan un corte propio.
Ya disponemos de espesor al menos tres. Si el rango todavía es menor, iniciaremos mediante el primer prisma.

Añadamos los dobles exteriores restantes con el orden de eliminación mínima del teorema.
Podemos calcular ese orden con todo el bloque de $L$ presente.
Las rectas incidentes en esos dobles pesan hasta seis.
En la primera de sus filas, cada grupo pesa hasta cuatro.
Por eso la caja previa encuentra un corte mediante su espesor de al menos tres.
Después sirven las comparaciones anteriores, seguidas de los demás exteriores mayores.
Si hubiera que iniciar recién en rango tres, la primera fila admite el prisma del núcleo colineal.
Así terminamos todas las incorporaciones. $\square$

El [programa del corolario](recta_grande_masa_seis.py) construyó ochenta incidencias y comprobó 4.467.315 monomios.
La masa de $L$ alcanzó veintitrés. Su población inicial de unidades varió entre cero y diez.
Se agregaron rectas enteramente unitarias de longitudes entre siete y once. [Registro](recta_grande_masa_seis.log)
La [auditoría independiente](../local/rev_recta_libre_masa_seis.cpp) examinó 444.067 pares y 4.046.411 ventanas.
Hubo 47.008 transiciones críticas de espesor dos. [Registro](../local/rev_recta_libre_masa_seis.log)

La [auditoría independiente](../local/rev_recta_libre_masa_seis.cpp) verificó 444.067 pares de filas.
Incluyó 47.008 cruces de espesor dos y 4.046.411 ventanas. [Registro](../local/rev_recta_libre_masa_seis.log)

## Una obstrucción en masa siete

El orden vertical de las clases ponderadas puede fallar cuando sus rectas pesan siete.
Tomemos dos rejillas racionales $4\times5$, cuyas abscisas y ordenadas sean disjuntas entre rejillas.
Añadamos los puntos del infinito de las horizontales y las verticales, ambos de peso dos.
Los cuarenta puntos de las rejillas pesan uno.
El [programa racional](obstruccion_masa_siete.py) da coordenadas con exactamente dieciocho rectas no ordinarias.
La conjetura de Stanley vale aquí por el [teorema de dos dobles](../local/DOS_CLASES_DOBLES.md).

Consideremos exclusivamente una pila que primero construye el fondo y después añade los dos dobles verticalmente.
En un orden todos los cortes antiguos son múltiplos de cinco.
Los nuevos se forman con diez cuatros y un dos.
La ventana $[5,7]$ sólo encuentra el corte seis, posterior al dos.
Desde allí todos los cortes valen dos módulo cuatro. La ventana $[35,37]$ queda vacía.

En el otro orden todos los cortes antiguos son múltiplos de cuatro.
La fila nueva consta de ocho cincos y un dos.
La ventana $[16,18]$ sólo encuentra el corte diecisiete, posterior al dos.
Desde allí todos los cortes valen dos módulo cinco. La ventana $[28,30]$ queda vacía.
El [registro](obstruccion_masa_siete.log) comprueba las veinte posiciones posibles.
Un [segundo espacio racional](../local/OBSTRUCCION_MASA_SIETE.md) produjo la misma obstrucción.
