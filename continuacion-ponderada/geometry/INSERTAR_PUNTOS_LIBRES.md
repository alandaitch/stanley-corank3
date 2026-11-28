# Insertar puntos genéricos en un testigo cúbico

Usamos las tres composiciones de [TRES_PAREJAS.md](TRES_PAREJAS.md).
La lista exterior ordenada tiene masas $w_1,\ldots,w_m$ y prefijos $P_i$.
Escribimos $W=P_m$, $N=w_1$ y $M=w_m$.
Un exterior genérico no pertenece a ninguna triple.
Su peso puede ser distinto de todos los anteriores.

**Teorema.** Supongamos que la composición $XZ$ tiene un corte propio exactamente en algún $P_k$.
Aquí $1\le k\le m-1$.
Pueden agregarse arbitrariamente muchos puntos genéricos, con pesos positivos independientes.

**Prueba.** Sea $a_1,\ldots,a_l$ la lista de masas agregadas, con total $T$.
Insertemos esa lista después de $P_k$ en el núcleo.
El primer peso sigue siendo $N$, y el último sigue siendo $M$.
Los grupos nuevos en cualquier pared son individualmente esos pesos.

En $XZ$ agregamos todos los grupos inmediatamente después del corte $P_k$.
Los cortes anteriores allí permanecen.
Las ventanas posteriores y sus cortes se desplazan $T$.
Cada prefijo nuevo intermedio recibe un corte en su propia posición.

En $XY$ tomamos un corte $c\in[P_k,P_k+M]$.
Si $k=m-1$, permitimos el extremo provisional $W$, pues $P_k+M=W$.
Agregamos los grupos nuevos inmediatamente después de $c$.
Así los nuevos cortes incluyen $c$ y todas sus sumas parciales trasladadas.
Si $c=W$, el viejo extremo total se vuelve un corte propio.

Un prefijo viejo $P_i\le P_k$ conserva su testigo si éste no se desplaza.
Si su testigo era mayor que $c$, ahora sirve $c$.
En efecto, $P_i\le P_k\le c$ y $c$ no supera el antiguo testigo.
Un prefijo viejo posterior y su testigo se desplazan conjuntamente salvo que el testigo sea anterior a $c$.
En ese caso, sirve $c+T$, porque $P_i\le c\le P_k+M\le P_i+M$.
Cada nuevo prefijo $P_k+S$, con $S$ parcial de la lista agregada, usa $c+S$.
La espera sigue siendo $c-P_k\le M$.
La única posibilidad de usar el nuevo extremo total es $c=W$, $S=T$.
Entonces $k=m-1$ y ese prefijo es penúltimo, cuya ventana $XY$ nunca se exige.

Para $ZY$ hacemos exactamente lo mismo en el orden inverso.
El prefijo correspondiente es $W-P_k$, la anchura es $N$ y los grupos se insertan en orden inverso.
Si $k=1$, el antiguo extremo $W$ sirve como corte provisional.
Por tanto se preservan las tres proyecciones, y el pegado cúbico completa la prueba. $\square$

**Cuándo existe el corte.** Sean $r$ las parejas exteriores del color de $XZ$.
Esa escalera tiene $m-r-1$ cortes propios, y debe cubrir $m-2$ ventanas consecutivas.
Si $r\ge2$, un corte sirve en dos ventanas.
Como sus interiores son disjuntos, ese corte es un prefijo exacto del núcleo.
Si $r=0$, ordenemos los grupos como el propio núcleo.
En cualquier construcción que coloque las parejas de $XZ$ contiguamente, sus cortes ya son prefijos exactos.

Con $r=1$ y un orden fijo puede faltar esa coincidencia.
Tómense los pesos $(1,3,8,32)$ y emparéjense los extremos en $XZ$.
La composición $(3,8,33)$ cubre sus ventanas usando $3,11$.
Ningún subconjunto de esos grupos suma $1,4$ o $12$.
Así ningún reordenamiento de esa pared da la coincidencia para ese orden exterior.

**Variante cuantitativa.** Sea $c_A$ un corte propio dentro de una ventana de $XZ$.
Sea $P_k$ cualquiera de los dos extremos de esa ventana.
Basta que todas las masas agregadas valgan al menos $|P_k-c_A|$.
Insertemos los grupos nuevos después de $c_A$ en $XZ$ y conservemos el procedimiento precedente en las otras paredes.
Si $c_A\ge P_k$, cada ventana nueva interior contiene su corte desde la izquierda.
Su desplazamiento es $c_A-P_k$, a lo sumo la longitud de esa ventana.
La siguiente ventana vieja contiene el corte $c_A+T$ en su posición trasladada.
No se alteran las ventanas estrictamente anteriores ni posteriores.
Para $c_A\le P_k$ usamos los cortes de los extremos derechos de las ventanas nuevas.
La ventana vieja inmediatamente anterior todavía contiene $c_A$.
El resto de la prueba no cambia. $\square$

**Aplicación.** Todos los testigos de TRES_PAREJAS.md satisfacen el criterio del corte exacto.
También lo satisfacen los de [DOS_DESVIOS.md](DOS_DESVIOS.md).
En efecto, su búsqueda completa puede requerir un corte propio de $XZ$ igual a un $P_i$.
El archivo dos_desvios_ancla.log conserva el resultado de las 25.831 verificaciones reforzadas.
Dentro de una cámara, esta igualdad entre sumas de subconjuntos fuerza identidad de ambas formas lineales.
Si no fueran idénticas, la igualdad estaría en la frontera de la cámara.
Por continuidad también se mantiene en la clausura.
El paso inductivo de dos puntos comunes agrega además el corte $2b$.

**Controles.** insertar_genericos.py comprueba directamente 909 inserciones y 4.942 puntos adicionales.
Hubo 161 usos del extremo provisional y 350 inserciones con desplazamiento no nulo.
