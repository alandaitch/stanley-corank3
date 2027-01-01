# El último pivote y los cortes del abanico

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué se permite girar

Use la construcción de [Árboles ternarios](SECCION_ARBOL.md), §5.
Sea $p$ el último punto insertado, es decir, el primer centro al desarmar el árbol desde la raíz.
Escriba $P$ para su peso.
Sus rayos son las rectas por $p$ sin $p$.
Denote por $d_1,\ldots,d_k$ las masas de los rayos y por $M$ su suma, con $k\ge2$.

Elija un árbol binario de hojas los $k$ rayos, una vez cada uno.
Llame **abanico** al conjunto de cajas definido así.

- La raíz tiene origen $b=(0,0,0)$.
- En cada bifurcación separe los rayos locales en los dos grupos de sus hijos, de masas $A,B$.
  Asigne los lados $P,A,B$ a los tres ejes en cualquier orden, independientemente en cada nodo.
  En la raíz tome $P$ sobre $x$ por permutación global.
  Con el vector de lados $t$ forme el sitio $s=b+t$ y la caja de exponentes enteros $[b,s)$.
- El hijo que conserva el grupo de masa $A$ incrementa su origen en $B$ sobre el eje asignado a $B$.
  El hijo que conserva el otro grupo actúa del mismo modo, intercambiando $A,B$.
  Las hojas no aportan cajas.

El hijo ternario que excluye $p$ queda fuera del abanico.
En la construcción citada solo puede aportar cajas en la primera bifurcación.
Allí su origen es $(P,0,0)$.

Para una lista $U$ de masas positivas de suma $m$, escriba $L(U)$ para la escalera en $y,z$ formada por los rectángulos
$$
 [0,c)\times[0,m-c)
$$
de todas las sumas parciales interiores $c$ de $U$.
Con un solo término es vacía.

**Proposición candidata a mano.**
Suponga que los subconjuntos de la lista indexada $(P,d_1,\ldots,d_k)$ tienen sumas distintas.
Recorte cada caja del abanico a $x<P$.
Pida que las cajas recortadas sean disjuntas y su unión sea un ideal de orden.
Entonces la sección de la unión en $x=P-1$ está contenida en $L(U)$ para algún orden $U$ de los $k$ rayos.

La hipótesis de ideal se impone solo al recorte completo.
No se piden límites recursivos, prefijos que sean ideales ni restricciones sobre las partes con $x\ge P$.
La distinción de sumas se refiere a rayos enteros y al pivote.
No hace falta distinguir sumas de puntos dentro de un rayo.

## 2. Cotas dadas por los ancestros

Etiquete las contribuciones a los orígenes y sitios con los conjuntos de rayos correspondientes.
El pivote tiene una etiqueta aparte.
Los tres conjuntos de un origen reparten los rayos ya excluidos del camino.
Las tres etiquetas del sitio reparten todos los rayos y el pivote.

En cada eje, toda etiqueta de sitio sin el pivote aparece una sola vez en el abanico.
Para verlo, compare dos bifurcaciones.

- Si una es ancestro de la otra, suponga que la etiqueta del ancestro sobre ese eje no lleva el pivote.
  Llame $A$ al grupo asignado a ese eje.
  Si el camino excluye $A$, la nueva coordenada de origen ya contiene toda la etiqueta.
  El sitio descendiente añade algo más.
  Si el camino conserva $A$, el sitio descendiente omite en ese eje al menos un rayo de $A$.
  En efecto, todavía reparte los rayos locales entre dos lados no vacíos de ejes distintos.
- En ramas diferentes tome la bifurcación que las separa.
  En un eje asignado a un grupo, una rama lo excluye por entero y la otra conserva ese grupo.
  Se aplica la comparación anterior.
  En el eje asignado al pivote, dos sitios sin pivote sobre ese eje añaden al origen de la bifurcación sendos conjuntos no vacíos de rayos de ramas disjuntas.

Una etiqueta con pivote tampoco puede ser igual a otra sin él.
Por distinción de sumas, vale la misma unicidad para los valores numéricos.

Descarte los recortes vacíos.
Escriba $\bar s=(\min(s_x,P),s_y,s_z)$ para el sitio recortado.
Si $b_i>0$, el vecino de coordenadas $b_i-1$ y $\bar s_j-1$ para $j\ne i$ pertenece al ideal.
La caja que lo cubre tiene sitio recortado $\bar q$ con
$$
 \bar q_i=b_i,\qquad \bar q_j\ge\bar s_j\quad(j\ne i).
$$
En efecto, si sobrepasara $b_i$, habría intersección con la caja considerada.
Si $i=x$, como $b_x<P$, la igualdad tampoco puede provenir del truncamiento a $P$.
El valor $b_i$ es la coordenada del sitio del último ancestro que incrementó ese eje.
No lleva el pivote porque cada paso excluye un grupo de rayos.
La unicidad identifica la caja testigo con ese ancestro.

Por tanto, al pasar de un nodo al hijo que incrementa el eje $i$, **todos** los sitios recortados de esa rama cumplen las dos cotas del padre en los ejes distintos de $i$.
Basta encadenar los ancestros indicados para $i$, hasta volver al padre.
Todo ancestro de un recorte no vacío tiene recorte no vacío.

## 3. Inducción con una masa auxiliar

Use dos propiedades de las escaleras.

1. Refinar una entrada en una lista de la misma suma conserva todos los cortes anteriores.
2. Para listas $U,V$ de masas $a,b$, la escalera de su concatenación es la unión de
   $[0,a)\times[0,b)$, la escalera de $U$ trasladada en $b$ sobre $z$ y la de $V$ trasladada en $a$ sobre $y$.

Ambas se leen en las sumas parciales.
Intercambiar $y,z$ corresponde a invertir la lista.

Considere un subárbol de masa local de rayos $m$ y origen $(\delta,b_y,b_z)$ con $\delta<P$.
Reste $(b_y,b_z)$ a las coordenadas transversales de toda la rama.
Mantenga la sección en el valor global $x=P-1$.
Si $\delta>0$, suponga que **todos** los sitios recortados no vacíos de esa rama, en las coordenadas transversales locales, satisfacen una misma pareja de cotas
$$
 (y\le P,\ z\le m)\qquad\text{o}\qquad(y\le m,\ z\le P).                 \tag{1}
$$
Para $\delta=0$ no pedimos esas cotas.

Probamos por inducción que la sección local cabe en una escalera de sus rayos con una entrada adicional $\delta$ si $\delta>0$.
En una hoja la sección es vacía.
En la raíz $\delta=0$, de modo que esta afirmación da la proposición.

**Pivote transversal.**
Por simetría tome los lados $(A,P,B)$, con $A+B=m$.

Si $\delta+A<P$, la caja no llega a la sección.
La rama que incrementa $z$ tampoco llega, por la cota de $x$ del §2.
Solo queda la que incrementa $x$.
Su origen tiene primera coordenada $\delta+A$.
Conserva los rayos de masa $B$ y cumple $y\le P,\ z\le B$ por el §2.
Aplique la inducción y refine la entrada $\delta+A$ en los rayos de masa total $A$ y la entrada $\delta$ si es positiva.

Si $\delta+A\ge P$, desaparece la rama que incrementa $x$.
La caja actual aporta $[0,P)\times[0,B)$.
La rama que incrementa $z$ conserva los rayos de masa $A$.
Tiene $y\le P$ por el §2.
Para $\delta>0$, necesita también $z\le A$ después de restar $B$.
La primera pareja de (1) lo da directamente.
Con la segunda pareja, el propio sitio actual exige $P\le m$ porque su coordenada $y$ vale $P$.
Así $z\le P-B\le A$ en las nuevas coordenadas.
Aplique la inducción a esa rama.
Concatene la lista obtenida, de suma $A+\delta$, con los rayos de masa $B$ en cualquier orden.
El rectángulo del corte $A+\delta$ cubre la caja actual.
La primera escalera queda trasladada en $B$ sobre $z$, como se requiere.

**Pivote sobre $x$.**
Tome los lados $(P,Y,Z)$, con $Y+Z=m$.
Para $\delta=0$, ambas ramas conservan $\delta=0$.
Concatene la lista de la rama que conserva $Y$ con la de la rama que conserva $Z$.
La segunda propiedad de las escaleras da el resultado.

Para $\delta>0$ elija por simetría la primera pareja de (1).
El sitio actual da $Y\le P$, y en realidad $Y<P$ por distinción de sumas.
En la rama que incrementa $z$, los sitios recortados cumplen $y\le Y$ por el §2.
También cumplen $z\le m-Z=Y$ después del traslado local.
El pivote solo puede estar sobre $x$ en cualquier bifurcación de recorte no vacío de esa rama.
Los incrementos son entonces transversales, por lo que toda bifurcación de la rama tiene recorte no vacío y participa en la sección.
Se obtiene exactamente la escalera de alguna lista de los rayos de masa total $Y$, sin masa auxiliar.
Esto se ve concatenando desde las hojas, por la segunda propiedad.

En la rama que incrementa $y$, los sitios cumplen localmente $y\le P-Y\le P$ por (1) y $z\le Z$ por el §2.
La inducción da una lista de los rayos de masa $Z$ con la entrada $\delta$.
Concáténela después de la lista de masa $Y$.
El corte $Y$ cubre el rectángulo de la caja actual.
La segunda escalera queda trasladada en $Y$ sobre $y$.
La primera queda trasladada en $Z+\delta$ sobre $z$.
Como la escalera completa es un ideal, cubre también la traslación menor en $Z$ que se necesitaba.
Queda probada la inducción.

## 4. Consecuencia para la última inserción

Suponga que al abanico se añade un conjunto $(P,0,0)+G$ con $G\subset\mathbb N^3$.
Pida disjunción de todas las partes y cierre por divisores de la unión.
En $x<P$ solo están los recortes del abanico y forman un ideal.
Por cierre de la unión, toda la proyección $\pi_{yz}(G)$ está en su sección en $x=P-1$.
Bajo la distinción de sumas, la proposición da
$$
 \pi_{yz}(G)\subseteq L(U)
$$
para algún orden real de los rayos.

Suponga además que $G$ es un certificado puro de la eliminación del pivote, o el vacío si esa eliminación tiene rango dos.
Se puede mantener $G$ y reemplazar todo el abanico por $[0,P)\times L(U)$.
La proyección permite el cierre por divisores.
La pureza se deduce de la suma $M$ de las anchuras de cada esquina de $L(U)$ y del grado $M-3$ de los maximales de $G$ cuando no es vacío.
La identidad de [Inserción por dos ejes](INSERCION_DOS_EJES.md), §1, da la serie.
Recíprocamente, toda inserción por un eje se realiza por un abanico sin giros del pivote, por concatenación.

Por tanto, **para el último pivote y un certificado anterior fijo trasladado entero por un solo eje**, permitir todos estos giros equivale en existencia a la inserción por un eje.
En particular basta el caso de un eje del criterio de dos ejes.
La condición conocida de proyección era suficiente.
Aquí también es necesaria para esta forma de girar las cajas.

El argumento no supone que la sección original sea ya una escalera real.
Tampoco deduce que un conjunto anterior arbitrario sea un ideal por sí solo.
Cambiar el abanico puede cambiar las proyecciones que se necesitarían en otros pasos.
La conclusión no elimina los giros de una construcción entera ni trata el traslado de distintas partes de $G$ por ejes diferentes.

## 5. Cuándo la inclusión es estricta

Si la sección coincide con una escalera real, contiene sus $k-1$ esquinas maximales de grado $M-2$.
Cada caja que aporta una esquina cumple $s_x\ge P$.
Como $s_x+s_y+s_z=M+P$, las otras dos coordenadas suman a lo sumo $M$.
Luego deben sumar $M$ y la esquina tiene que ser $(s_y-1,s_z-1)$.
Una caja aporta a lo sumo una esquina.
El abanico tiene exactamente $k-1$ cajas, por lo que todas cumplen $s_x=P$.
Por distinción de sumas, su etiqueta en $x$ es el pivote solo.
En particular, ningún nodo movió el pivote fuera de ese eje.

Recíprocamente, si el pivote permanece siempre sobre $x$, ya vimos en el §3 que la sección es una escalera real.
En consecuencia, cualquier giro del pivote da una inclusión estricta en la proposición.

## 6. Control finito

El [programa](control_cortes_del_abanico.py) produce el [registro](cortes_del_abanico.log).
Ejecute con Python 3 y aserciones activas.

~~~sh
python3 -B control_cortes_del_abanico.py
~~~

Para cada $k$ se toman los $k+1$ pesos $2^{k+1}-2^i$, $0\le i\le k$.
Sus sumas de subconjuntos son distintas.
En efecto, la suma de todas las potencias es menor que $2^{k+1}$, y cada suma de potencias distintas determina sus términos.
Se usan todas las elecciones del pivote y todos los árboles binarios de rayos etiquetados.
Se asignan los ejes en cada bifurcación, dejando fijo el eje del pivote en la raíz.
El orden de los dos hijos se toma según el de sus ejes para evitar repeticiones.

Se comprueba la disjunción de los recortes.
Por inclusión y exclusión se compara su volumen con el del cierre por divisores.
Para cada caso válido se busca un orden de los rayos que cubra la sección.
Se cuenta si hay al menos un giro del pivote en una caja de recorte no vacío y si en la sección aparece una caja con $\delta>0$.
El área de toda escalera real es $\sum_{i<j}d_i d_j$, por suma de las franjas entre cortes consecutivos.
Así se detectan las inclusiones estrictas.

| Rayos | Árboles | Válidos | Con giro | Con masa auxiliar en la sección | Inclusiones estrictas |
|---|---:|---:|---:|---:|---:|
| 2 | 6 | 6 | 0 | 0 | 0 |
| 3 | 144 | 144 | 96 | 0 | 96 |
| 4 | 5400 | 4760 | 4160 | 560 | 4160 |
| 5 | 272160 | 187680 | 177600 | 27840 | 177600 |

El control no interviene en la prueba.
