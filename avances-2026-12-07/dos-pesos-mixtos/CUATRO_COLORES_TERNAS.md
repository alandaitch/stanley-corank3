# Cuatro colores y todas las ternas de tres colores distintos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

**Teorema.** Sea $N$ simple de rango tres sobre cuatro clases no vacías $A,B,C,D$ de tamaños $a,b,c,d$. En cada clase el peso es entero positivo y constante. Las únicas rectas de más de dos puntos son ternas con puntos de tres clases distintas. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Se permiten las cuatro combinaciones de tres clases simultáneamente, con cualquier frecuencia realizable. Un par de clases puede aparecer con dos clases terceras distintas. Se admiten empates de pesos. La prueba es a mano. No se admiten rectas largas internas de una clase.

Reordenemos las clases de modo que los pesos sean $\alpha\ge\beta\ge\gamma\ge\delta$. Los pivotes se borran en ese orden de clases. Usamos listas virtuales. Una terna se paga fusionando la pareja de pesos de sus otras dos clases en un piso de su primera clase. Solo hay que reproducir las frecuencias y cumplir las ventanas. La justificación de la serie se recuerda en §5.

## 2. Repartir las tres frecuencias superiores

Para $e=BC,BD,CD$, sea $X_e$ el número de ternas formadas por $A$ y las clases de $e$. Escribimos
$$
 X_e=a k_e+r_e,\qquad 0\le r_e<a .
$$
Reservamos $k_e$ parejas de tipo $e$ en **todos** los pisos de $A$. Estas parejas usan letras distintas y se mantienen fijas. En efecto, para cada clase $V$ entre $B,C,D$,
$$
 \sum_{e\ni V}X_e\le a|V|
$$
por los pares de puntos de $A$ y $V$. Tras reservar las parejas fijas quedan $n_V=|V|-\sum_{e\ni V}k_e$ letras de $V$ y se cumple $\sum_{e\ni V}r_e\le an_V$.

Para cada $r_e>0$ dibujamos una arista opcional de tipo $e$ sobre esas letras restantes. En cada clase usamos extremos distintos para sus aristas si se puede. Solo se comparte un extremo si hay dos aristas y $n_V=1$. Dos aristas que compartan extremo se deben activar en pisos distintos. Sus restos suman a lo sumo $a$.

El grafo de las aristas opcionales tiene hasta tres aristas y grado a lo sumo dos. Si no hay ciclo, es unión de caminos. Podemos elegir $r_e$ pisos para cada arista sin activar juntas dos con extremo común. En cada camino avanzamos desde una punta, evitando los pisos elegidos para la arista inmediatamente anterior.

Si hay ciclo es un triángulo y $n_B=n_C=n_D=1$. En cada contracción real por un punto de $A$ hay un emparejamiento de letras de $B,C,D$. Por tanto
$$
 \sum_e X_e\le a\left\lfloor\frac{b+c+d}{2}\right\rfloor
 =a\left(\sum_e k_e+1\right).
$$
Así la suma de los restos es a lo sumo $a$. Activamos a lo sumo una arista por piso. Ponemos primero los pisos sin arista opcional y al final los que activan $CD$, que son al menos uno.

## 3. Preparar al mismo tiempo el paso a $B$

Necesitamos conservar la posibilidad de formar $\min(c,d)$ parejas entre $C,D$ al borrar el primer punto de $B$. Usaremos solo las que pida la frecuencia inferior.

**Caso de caminos.** Tomamos los caminos opcionales, las parejas fijas como caminos de una arista y todas las letras sueltas. Cada componente se escribe por orden del recorrido, en el sentido que elijamos. Marcamos para el paso siguiente todas las aristas $CD$, fijas u opcionales, incluso si no se activan en el último piso de $A$. Sus extremos son distintos.

Consideremos las letras de $C,D$ aún sin marcar. Son extremos de caminos o están aisladas, porque una letra de grado dos de esas clases tiene necesariamente una arista $CD$. Además, cada componente contiene a lo sumo una letra de esas sin marcar, con una posible excepción.

- Sin arista $CD$, un camino con dos letras sin marcar debe ser $C,B,D$. El punto de $B$ es común a las dos aristas opcionales.
- Con arista $CD$ quedan como máximo dos aristas más. Si se enlaza una nueva letra a la arista marcada, la letra añadida es de $B$. Para alcanzar una letra más de $C,D$ hay que usar las dos aristas restantes. No pueden quedar dos letras sin marcar en ese camino.

Si está la componente excepcional $C,B,D$, designamos esa letra de $B$ como primer pivote de su clase. Tras borrarla marcamos también el par $C,D$ de ese camino, que queda consecutivo. Si no está, elegimos cualquier primer pivote de $B$.

Para las demás letras sin marcar emparejamos tantas de $C$ con otras de $D$ como sea posible. Por cada pareja colocamos consecutivas sus dos componentes, orientando los caminos para reunir a sus extremos correspondientes. No hay competencia porque cada componente usada tiene una sola letra pendiente. Concatenamos estos pares de componentes y las otras componentes en cualquier orden. Se obtiene una palabra en la que todas las aristas requeridas arriba son consecutivas. Al borrar la letra designada de $B$ quedan consecutivas también todas las parejas marcadas para abajo. Hay $\min(c,d)$ de estas últimas porque siempre se marcaron letras de $C,D$ de a dos, una de cada clase.

**Caso del triángulo.** Las tres letras opcionales forman un intervalo propio. En los pisos con una arista activa ponemos primero la pareja activa y última la letra sobrante en ese intervalo. En los pisos sin arista usamos tres letras sueltas en cualquier orden. El último piso usa $CD$ seguido de $B$. Marcamos las parejas fijas $CD$ y esa pareja final. Las letras restantes de $C,D$ sin marcar pertenecen a parejas fijas con $B$, con una sola letra pendiente por componente. Las reunimos como antes. Se designa cualquier primer pivote de $B$.

## 4. Las ventanas de la pila

En cada piso de $A$ usamos las listas anteriores con sus parejas activas fusionadas. Ponemos las letras de $A$ pendientes al final. Entre pisos consecutivos de $A$ desaparece la última letra. En los caminos, cada corte nuevo antes de esas letras estaba presente o abre una pareja de la palabra. En el segundo caso alcanza su final a distancia a lo sumo $\alpha$. Los cortes entre letras de $A$ se conservan hasta la última que queda.

En el triángulo hay que verificar además el cambio interno del intervalo. Si antes estaba todo abierto, los saltos no superan $\alpha$. Si había una pareja, sigue habiendo pareja y hay un solo corte interno en ambas listas. Cuando la pareja nueva pesa a lo sumo lo que pesaba la anterior, alcanza el corte viejo porque dos parejas del triángulo comparten una letra y la diferencia no supera $\alpha$. Si la nueva pesa más, el corte nuevo alcanza el final del intervalo porque sobra una sola letra de peso a lo sumo $\alpha$. Los extremos del intervalo no cambiaron.

Para los pisos de $B$ abrimos la palabra final y suprimimos el primer pivote designado. En los $b$ pisos podemos activar cualesquiera subconjuntos de las parejas marcadas, pues se conservan consecutivas al borrar las demás letras de $B$. Si $Y$ es la cantidad de ternas de tipo $BCD$, vale $Y\le b\min(c,d)$ y repartimos exactamente $Y$ activaciones. Seguimos luego con $C,D$ sin fusiones. Se detiene la construcción al quedar solo dos letras si no quedan más cortes propios.

Desde la salida de $A$ basta la ventana de una sola palabra, con la letra borrada de peso máximo $w$ entre las presentes. En efecto, un corte nuevo de coordenada $l$ tiene en la palabra anterior abierta una posición $l$ antes de la letra borrada o $l+w$ después. Si la posición era corte sirve. Si dividía una pareja en el primer caso se usa su final y en el segundo su inicio. La distancia a la posición dividida es a lo sumo $w$. El corte en el sitio del borrado puede usar cualquiera de las dos posiciones correspondientes. Esto da un corte en $[l,l+w]$ incluso si cambian las parejas activadas. La ventana de un corte propio no alcanza los extremos exteriores anteriores.

## 5. Serie, pureza y límite

Cada piso tiene el espesor de su pivote y la masa de las letras posteriores. Para evitar cualquier convención de terminación podemos continuar hasta vaciar la palabra. Las últimas listas sin cortes propios aportan cero. Partiendo de todas las letras sueltas se tiene la serie del uniforme ponderado por borrado y contracción. Al fusionar una pareja de pesos $u,v$ en un piso de peso $w$ se resta del polinomio de Tutte $[u]_x[v]_x[w]_x$, por la [corrección por parejas](../virtual-extension/APLICACION.md). Esa es exactamente la resta por terna real, como en [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md). Ninguna terna usa dos letras de una misma clase. Los repartos de §§2 y 4 cubren cada tipo. Al invertir grados se obtiene la serie buscada. Las ventanas dan cierre por divisores y las esquinas al final de cada espesor tienen grado igual a la masa total menos tres. Esto prueba el teorema. $\square$

No siempre se puede poner todas las aristas opcionales en una sola palabra. Con tres puntos en $A$ y uno en cada una de $B,C,D$, asignemos a cada punto de $A$ una pareja distinta de esos tres puntos. Son tres ternas válidas. Los restos valen uno y las tres parejas formarían un triángulo de adyacencias en la palabra. El cambio de lista de §3 resuelve esa obstrucción.

Con cinco clases puede quedar un vértice opcional de grado tres, y ya no se deduce una unión de caminos y ciclos. Tampoco se justifica abrir las parejas si las rectas mixtas tienen más de tres puntos.

[Revisión independiente](REVISION_CUATRO_COLORES_TERNAS.md).
