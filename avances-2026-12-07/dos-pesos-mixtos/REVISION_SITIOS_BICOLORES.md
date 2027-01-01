# Revisión de Sitios de dos colores

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Coloración y ventanas interiores

Hice la revisión sin leer programas del autor. La condición de color es solo por fila. No se requiere que un vértice mantenga la misma marca en filas distintas. La incidencia de un centro con una letra de la base usa un punto no usado por las parejas ordinarias del mismo centro, por disjunción en el emparejamiento de la fila. Por tanto en cada color hay capacidad para los $m$ sitios al restar el inventario ordinario mediante $H$. La cota de grado de la unión de las cliques sigue al sumar hasta $h-1$ vecinos por cada aparición en un $F_i$. Si los dos lados usan colores hay que contar las dos paletas.

La masa inicial del sitio no varía si se inserta después, e invirtiendo ambas palabras la misma afirmación vale si se inserta antes. En el propio sitio ambos extremos están disponibles en el sentido correspondiente. Con la pareja de masa $P+u$ en el extremo de referencia se pierde a lo sumo el intervalo abierto $(0,P+u-W)$, porque los demás bloques pesan a lo sumo $W$. La igualdad $P=W$ tampoco excluye el corte antiguo de masa $u$. Se usan los extremos individuales que requiere el argumento incluso al pasar de cero a un centro y de uno a dos. Desde la situación excepcional de pareja con $B$ y única $C$ opuesta comprobé las posibilidades siguientes.

- Si se repite la pareja con el único centro, se puede conservar la palabra aun al cambiar la orientación.
- Si cambia a $C$, basta cualquiera de los dos extremos.
- Si desaparece la pareja, todos los bloques nuevos son pequeños.
- Añadiendo allí el segundo centro se puede usar el extremo de la antigua pareja y dejar el nuevo centro no emparejado, o emparejar al nuevo y dejar el antiguo al otro extremo.

A partir de dos centros solo se necesita que ambos extremos pesen al menos $\beta$. El peso del último centro no se usa en las comparaciones. Para el núcleo de dos tamaños al menos dos, el signo por lado coincide con el requerido por Exteriores con pesos propios, §3. Cuando se igualan los índices, abrir o cerrar puras admite los dos signos. Para un tamaño cero o uno, las formas de §5 también admiten ambos signos. Al cambiar la mixta se redondea el primer corte que ésta borra hacia el origen o al final de la mixta. Todo otro corte borrado corresponde a una pura.

## Ronda 2. Entrada y descenso

En los paquetes dobles $BBCC$ hacia $BCBC$ la única diferencia interna que requiere elección es el corte de masa $2\beta$. Sirven $\beta+\gamma$ y $2\beta+\gamma$ a cada lado. El desplazamiento global de $\beta$ empieza justamente al acabar el núcleo. Para $q\ge2$, $k>0$, se puede tomar el mayor $k_0$ positivo de la paridad de $k$ no superior a $\min(k,q)$. Si $k>q$, de $k-m\le q$ y la paridad de $m$ resulta $k_0\ge k-m$. Para $q=1$, $k$ positivo par, $c_0$ impar, el cambio de $XX$ a $BXC$ paga la mixta que pasa al núcleo. Las dos sueltas quedan fuera del núcleo y los cortes de $BXC$ son de $BCBC$.

Revisé en §5 los límites $k=0$, $k=m$, $k=m+1$ cuando es admisible, y $b_0=c_0=0$. En $b_0\le1$ con sitio adicional, el tramo de $C$ a continuación de $B$ admite puras que crucen la separación nominal. Si el tramo tiene una suelta y $k>0$ se puede mover el sitio antes de las mixtas como indica el texto. En $c_0=1$, $b_0\ge2$, $r$ impar y destino con mixta, $CCB$ alcanza $CBX$ con avance $\beta$, y desde $CCBB$ ya se puede conservar la masa antes de cerrar puras. En $c_0=0$, $b_0\ge2$, $r$ impar, la única $C$ residual está junto a las mixtas si las hay. Estas comprobaciones aseguran los máximos de puras y el contacto que requiere Exteriores con pesos propios, §5, para iniciar el descenso. Se conserva el argumento de serie porque cada fila superior usa exactamente las masas de sus rayos reales.

## Ronda 3. Comprobación finita adicional

El [control independiente](rev_sitios_bicolores.py) recorre $b,c\ge1$, $b+c\le12$, $1\le m\le\min(b,c)$, $\min(b,c)-m\le1$, todos los índices $k$ admisibles y cada tipo superior de §5. Para 511 elecciones comprobé inventario y existencia del emparejamiento máximo con contacto. Verifiqué 3622 ventanas dejando abiertas las puras de origen y probando todas las posibilidades de cierre en el núcleo de destino. El criterio exige que los incrementos en cantidad de $B$ y en longitud total pertenezcan a $\{0,1\}$, válido simultáneamente para todos los pesos permitidos.

Dictamen favorable sin objeciones pendientes. El control finito es auxiliar.
