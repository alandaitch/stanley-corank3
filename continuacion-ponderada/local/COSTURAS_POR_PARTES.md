# Caminos de partes y cuotas compartidas

Partimos de las composiciones simples de un certificado por pisos.
La recta principal $A$ tiene $n-k$ puntos, sobre $n$ totales.
El piso $s$ tiene masa $n-s$, para $s=1,\ldots,k$.
Sus cortes propios son las sumas parciales interiores de la composición.
Cada corte $c$ del piso siguiente encuentra un corte previo en $\{c,c+1\}$.

Los puntos marcados están sobre $A$. Los demás tienen peso común positivo $b$.
Las marcas de un peso común $a$ forman una clase de marcas.
En cada piso asignamos a cada marca una parte distinta; su longitud simple es $l$.
Reemplazamos esa longitud por $b(l-1)+a$. Las partes restantes miden $bl$.
Cada piso pasa a tener espesor $b$.

## Grafo de partes

En una fila, una parte ocupa las posiciones enteras $[L,R)$.
Un corte $c$ queda después de esa parte exactamente cuando $c\ge R$.
Para una parte antigua $[L,R)$ y una nueva $[L',R')$ trazamos una arista bajo dos condiciones.

1. Si $L'$ es corte propio, algún predecesor suyo es menor o igual a $L$.
2. Si $R'$ es corte propio, algún predecesor suyo es mayor o igual a $R$.

Cada predecesor debe ser un corte antiguo entre $c,c+1$.
Las condiciones son necesarias y suficientes para conservar el indicador de **cada** corte nuevo.
En efecto, alcanzan para los extremos propios.
Si $c<L'$, entonces $c+1\le L'\le L$, usando la primera condición.
Por tanto sirve cualquier predecesor disponible.
Si $c>R'$, entonces $c\ge R'+1\ge R$, usando la segunda condición.
No existen cortes estrictamente interiores a una parte.

Las aristas no invierten dos partes distintas cuando sus destinos también son distintos.
En efecto, supongamos que el destino izquierdo proviene de la parte antigua derecha.
Sea $c$ un corte que separa los destinos.
La antigua derecha debería terminar hasta $c+1$.
La antigua izquierda debería empezar desde $c$.
Esto es imposible porque las dos partes antiguas son disjuntas, ordenadas y positivas.

Una arista levanta cualquier átomo antiguo $v$ a un átomo fuerte nuevo.
En efecto, los extremos satisfacen $L'\le L$ y $R'\ge R-1$.
Para las partes extremas esto resulta también de las masas totales consecutivas.
Si $v<R'$, podemos conservar $v$. El único corte nuevo sensible sería $c=v$.
Entonces $v=L'=L$, y el corte antiguo $v$ sirve siempre que sea propio.
Si $v=R'$, tomamos $v-1$. Ahora $R=v+1$.
Si $v$ es corte nuevo propio, su predecesor antiguo $v+1$ existe.
Así todos los caminos disjuntos admiten átomos fuertes, por inducción.
Recíprocamente, cada camino atómico fuerte cumple ambas condiciones sobre extremos.
El grafo de partes comprime exactamente la búsqueda atómica fuerte.

**Teorema.** Elijamos caminos disjuntos de partes, uno por marca.
Para cada peso $a$, sumemos los tamaños visitados por **todos** sus caminos.
Pedimos el siguiente multiconjunto agregado.
Cada recta $L\ne A$ incidente a una marca de ese peso aporta $1,\ldots,|L|-1$.
Bajo esta condición, los pisos deformados certifican el vector dual ponderado.
Pesos diferentes no requieren una relación de divisibilidad ni un orden de magnitudes.

**Anidamiento.** Fijemos un corte nuevo $c$ y todos sus posibles predecesores.
Cada camino conserva su indicador con algún predecesor.
Si hay dos predecesores, son consecutivos y encierran una parte antigua unitaria.
Sólo esa parte distingue ambos indicadores.
Al estar los caminos en partes distintas, existe un mismo predecesor para todas las marcas.
Los cortes deformados difieren entonces en cero o en $b$.
Esto da el anidamiento entre los pisos de espesor $b$.
Cada vértice maximal tiene grado total igual al peso total menos tres.

**Polinomio.** Sea $N$ la masa ponderada total.
Una parte de longitud ponderada $u$ aporta
$$t^{N-u}-t^{N-u-b}$$
al numerador de Hilbert sobre $(1-t)^3$.
En efecto, su piso tiene masa $N-sb$.
El numerador planar contiene el término $-t^{N-sb-u}$.
El piso se extiende en las alturas $(s-1)b,\ldots,sb-1$.
Multiplicar su serie por el tercer factor $1-t$ produce la diferencia indicada.

Para una secundaria de longitud $h$ incidente en una marca, sumemos sus tamaños asignados.
Las partes sin modificar daban $t^{N-b}-t^{N-bh}$, por telescopado.
Las partes reasignadas dan $t^{N-a}-t^{N-a-b(h-1)}$.
El segundo monomio cuenta precisamente la recta con su nuevo peso.
El primero traslada la corrección puntual de $b$ a $a$.
En efecto, cada marca tiene tantas secundarias incidentes como rectas incidentes menos uno.
Ninguna secundaria toca dos marcas. Todas están sobre la principal $A$.
La principal sigue contribuyendo $-t^{bk}$, igual a $-t^{N-w(A)}$.
La suma de los restantes términos no cambia, expresada respecto del mismo $N$.
El numerador coincide con el conteo ponderado por rectas.
El telescopado sólo utiliza el multiconjunto **por peso** y concluye la prueba. □

También podemos mezclar marcas fuertes con las livianas de [las costuras por átomos](../raiz/COSTURAS_EN_UNA_RECTA.md).
Para las livianas, conservemos el paso unitario de sus átomos.
En un corte dado, sólo puede importar el átomo situado entre los posibles predecesores.
Si pertenece a una marca fuerte, elegimos su predecesor compatible.
Si pertenece a una liviana, la corrección tiene tamaño entre cero y $b-1$.
El argumento de costuras livianas coloca entonces ambas diferencias dentro de $[0,b]$.

## Un ejemplo racional distingue las cuotas

Tomemos tres exteriores afines $(0,0),(1,0),(0,1)$.
En el infinito tomemos las direcciones horizontal, vertical y de pendiente dos.
Estos últimos tres puntos forman la recta principal.
Las únicas secundarias triples son la horizontal y la vertical que pasan por $(0,0)$.
Marquemos sus puntos del infinito con un mismo peso $a$.
Los otros cuatro puntos pesan $b$.

Las siguientes tres composiciones realizan la pila simple:
$$ (2,1,1,1),\quad (2,1,1),\quad (1,1,1). $$
En efecto, sus masas son cinco, cuatro y tres.
Sus dos partes de tamaño dos corresponden a las dos triples secundarias.
Cada corte encuentra abajo el mismo entero o el inmediatamente posterior.
Ambas primeras partes forman un camino fuerte, y ambas segundas también, incluyendo el tercer piso.
Sus multiconjuntos de tamaños son $(2,2,1)$ y $(1,1,1)$.
La suma pedida contiene dos doses y cuatro unidades. Se cumple exactamente.

En cambio cada marca geométrica pide individualmente $(2,1,1)$.
Sólo hay una parte de tamaño dos en cada uno de los dos primeros pisos.
Ambas deberían visitarse. La primera no puede pasar al segundo grupo del piso siguiente.
El corte nuevo dos quedaría antes de ese grupo y después de la parte antigua.
Sus dos predecesores disponibles, dos y tres, quedan después de la antigua.
Por tanto el camino que visita el primer dos también debe visitar el segundo.
Ninguna de las dos asignaciones nominales satisface sus cuotas.
El ejemplo prueba la diferencia entre ambos criterios en esa pila fija.

## Cálculo exacto para marcas de un solo peso

Demos al vértice correspondiente a una parte de tamaño $j$ la variable $X_j$.
El peso de un camino es el producto de las variables visitadas.
Para conjuntos iniciales y finales ordenados de igual cardinal, formemos la matriz de caminos.
Su entrada $ij$ suma los pesos de los caminos entre el inicio $i$ y el final $j$.

Su determinante enumera las familias disjuntas con esos extremos.
Para probarlo, expandamos el determinante en familias de caminos.
En cada familia con intersecciones, elijamos el primer vértice compartido en un orden fijo.
Intercambiemos las colas de los dos primeros caminos incidentes, identificados por sus orígenes.
Las visitas previas y el vértice elegido permanecen iguales.
La transformación es involutiva, conserva el monomio e invierte el signo.
Por tanto estas familias se cancelan.
En cada familia restante, el orden de los extremos se conserva por el lema anterior.
Sólo sobrevive la permutación identidad, de signo positivo.

Sumando sobre conjuntos iniciales y finales se admiten extremos libres.
Un coeficiente positivo del inventario requerido equivale exactamente a los caminos buscados.
Es la identidad de caminos disjuntos de Lindström y Gessel–Viennot, demostrada aquí.
El [control por programación dinámica](costuras_por_partes.py) usa directamente los estados disjuntos.
Contrasta también cada arista con todos los cortes e identifica separaciones de cuotas. [Registro](costuras_por_partes.log)

## Cuotas entre pesos distintos relacionados

Mantengamos los caminos fuertes, admitiendo desviaciones respecto de los inventarios individuales.
Sea $m_{pj}$ la frecuencia visitada por $p$ en partes de tamaño $j$.
Sea $n_{pj}$ su frecuencia geométrica prescrita.
Definamos
$$D_p(z)=\sum_{j\ge1}(m_{pj}-n_{pj})z^{j-1}.$$
Entonces el polinomio ponderado es correcto **si y sólo si**
$$\sum_p(y^{a_p}-y^b)D_p(y^b)=0.$$
La prueba compara el telescopado anterior con el telescopado ideal de cada marca.
Cada unidad de exceso produce una diferencia proporcional a
$$y^{a_p+b(j-1)}-y^{bj},\qquad y=t^{-1}.$$
El factor común es $t^N(1-t^{-b})$, no nulo en polinomios de Laurent.
Podemos cancelarlo. Esto prueba ambas implicaciones.
Para un único peso excepcional distinto de $b$, la cuota necesaria sigue siendo exacta.

Tomemos tres pesos $a,a+b,2b$, con $a,b$ enteros positivos libres.
Los tres desvíos
$$D_1=z-z^2,\qquad D_2=z-1,\qquad D_3=1-z$$
satisfacen el criterio. En efecto,
$$D_1+zD_2=0,\qquad D_1+D_2=(z-1)D_3.$$

Damos una incidencia racional que realiza exactamente esos desvíos.
Tomemos cinco puntos afines
$$(0,1),(2,2),(4,2),(1,1),(3,1).$$
Agreguemos cinco direcciones al infinito, en este orden,
$$ (1,0),(0,1),(1,1),(1,-1),(2,1). $$
La recta principal reúne las cinco direcciones.
Marquemos la primera, segunda y cuarta, con pesos $a,a+b,2b$, respectivamente.
Sus cuotas $(n_{p1},n_{p2},n_{p3})$ son $(2,2,1),(5,0,0),(4,1,0)$.
Esto resulta midiendo pendientes entre los cinco puntos afines.
La única dirección con tres puntos en una recta afín es la horizontal.

Usaremos estos pisos simples, escritos de abajo hacia arriba.
$$
(1,3,1,1,1,2),\ (1,2,1,1,1,2),\ (1,2,1,1,1,1),\ (2,1,1,1,1),\ (2,1,1,1).
$$
Los cortes se anidan por inspección.
Aparte de la principal hay una cuádruple y cinco triples.
Las demás rectas se obtienen completando los pares restantes.
Los tamaños y las cantidades de partes realizan exactamente ese inventario.

Enumeremos las partes de cada piso desde cero.
Sigamos marcas en orden $a,2b,a+b$ con estas posiciones sucesivas,
$$ (2,3,4),\ (2,3,5),\ (1,2,5),\ (0,1,4),\ (0,1,3). $$
Las dos condiciones sobre extremos prueban directamente que todos los pasos son fuertes.
Las cuotas obtenidas en orden $a,a+b,2b$ son $(2,3,0),(4,1,0),(5,0,0)$.
Sus desvíos coinciden con los tres polinomios anteriores.
Por tanto funciona cualquier evaluación positiva de $a,b$.

En cambio, la única parte de tamaño tres está en el primer piso.
Quien la visita debe avanzar por la parte de tamaño dos en cada piso posterior.
En efecto, en cada paso ese es el único intervalo con
$L'\le L$ y $R'\ge R-1$.
Esa marca visitaría cuatro doses.
Sólo la horizontal admite un tres, pero su cuota contiene apenas dos doses.
Las cuotas individuales resultan imposibles en esta pila.

El [código de control](costuras_afines.py) reconstruye las rectas por determinantes.
Comprueba además la identidad simbólica y seis ideales completos. [Registro](costuras_afines.log)
