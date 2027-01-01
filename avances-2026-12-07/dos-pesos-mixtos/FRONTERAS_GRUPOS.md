# Conservar una letra de cada pareja en el borde de un grupo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Datos

Sea $N$ simple de rango tres con rectas de hasta tres puntos y pesos enteros positivos arbitrarios. Elegimos libremente el primer punto. Después borramos siempre un punto de peso máximo hasta quedar en una recta. Usamos la pila de contracciones reales de [GIRO_CICLOS](GIRO_CICLOS.md). Llamamos letras a los puntos que quedan en cada piso después de borrar su pivote.

Las ternas todavía completas cuando se borra el pivote dan un emparejamiento $F_i$ entre las letras de ese piso $i$. En la lista de letras de cada piso los miembros de una pareja deben ser consecutivos. Se los fusiona en una sola parte. Las otras letras forman partes individuales.

Si hay un piso siguiente, $q$ es la letra que se borra para pasar a ese piso y $b$ su peso. Todas las letras del piso actual pesan a lo sumo $b$. Una pareja es pesada si su masa $h$ alcanza $b+2$. En el último piso no hay parejas que se consideren pesadas.

## 2. El criterio

Partimos las letras del primer piso en grupos ordenados $U_1,\ldots,U_d$. En cada piso las letras de cada grupo que aún no se borraron forman una lista. Concatenamos las listas en el orden de los grupos. Un grupo puede vaciarse. El orden dentro de cada grupo puede cambiar. Usamos las siguientes reglas.

**Parejas entre grupos distintos.** Si una pareja de $F_i$ tiene letras $x\in U_j$ e $y\in U_k$ con $j<k$, los grupos estrictamente intermedios deben estar vacíos. Pedimos que $x$ sea última en $U_j$ y que $y$ sea primera en $U_k$ en el piso actual. Si la pareja es pesada hacemos además un pedido para el piso siguiente.

- Si $q$ pertenece a $U_k$ o a un grupo posterior, $x$ debe seguir última en $U_j$.
- Si $q$ pertenece a $U_j$ o a un grupo anterior, $y$ debe seguir primera en $U_k$.

**Parejas dentro de un grupo.** Una pareja pesada interna a $U_j$ elige una de las dos opciones siguientes, según dónde está $q$.

- Si $q$ pertenece a $U_j$ o a un grupo posterior, podemos poner la pareja en los dos primeros lugares de $U_j$. Elegimos como primera una letra distinta de $q$. Esa letra debe seguir primera en $U_j$ en el piso siguiente.
- Si $q$ pertenece a $U_j$ o a un grupo anterior, podemos poner la pareja en los dos últimos lugares de $U_j$. Elegimos como última una letra distinta de $q$. Esa letra debe seguir última en $U_j$ en el piso siguiente.

Para una pareja interna que no sea pesada solo pedimos la adyacencia en su propio piso.

**Teorema.** Si hay grupos y elecciones que permiten cumplir todos los pedidos simultáneamente, existe una pila real anidada en el orden indicado. El vector $h$ del dual de la expansión es una O-sucesión pura.

Los pedidos solo fijan extremos y adyacencias. No requieren comparar las sumas de masas de listas distintas. En §4 damos familias donde se pueden cumplir con muchas parejas pesadas en la misma componente. En particular no se acota la cantidad de parejas pesadas ni la cantidad de aristas incidentes a una misma letra. La prueba es a mano.

### Cómo verificar los pedidos ya elegidos

En cada piso y en cada grupo anotamos las posiciones prescritas por las parejas actuales y por los pedidos del piso anterior. Solo pueden ocupar la primera o la última posición o los dos primeros o los dos últimos lugares. Se descarta el caso de posiciones incompatibles, incluida una misma letra exigida en dos lugares distintos.

Si una pareja interna sin posición prescrita por su propia regla tiene una letra ya exigida en un extremo, su compañera debe ser la vecina interior. Anotamos también esa posición y comprobamos las mismas incompatibilidades. No surgen cadenas de otras vecindades forzadas porque las parejas son disjuntas. En particular, una letra exigida en la segunda posición por una pareja pesada interna ya tiene su propia compañera. Las letras no asignadas ocupan el intervalo de posiciones libres. Sus parejas internas siguen completas y se colocan juntas en cualquier orden. Así se comprueba la compatibilidad sin buscar permutaciones del interior.

## 3. Ventanas

Sea $s$ el inicio de una parte de masa $h$ en el piso anterior. Solo impide cortes del nuevo en
$$
 (s,s+h-b).
$$
En efecto, una ventana cerrada $[l,l+b]$ sin corte anterior quedaría estrictamente dentro de una parte. Los cortes son enteros. Basta tratar las parejas pesadas, pues para las demás partes el intervalo abierto no contiene enteros.

En una pareja pesada entre $U_j$ y $U_k$ escribimos $a_x,a_y$ para los pesos en orden de izquierda a derecha. Si $q$ está en $U_k$ o después, el peso total de los grupos hasta $U_j$ inclusive se conserva. La letra $x$ sigue última en $U_j$ y ocupa en el piso nuevo el mismo intervalo desde $s$ hasta $s+a_x$. Como $a_y\le b$,
$$
 s+h-b\le s+a_x.
$$
No hay corte dentro de la letra, aunque se fusione con otra. Si $q$ está en $U_j$ o antes, la masa anterior a $U_k$ disminuye en $b$. La letra $y$ queda primera allí. Su nuevo intervalo va desde $s+a_x-b\le s$ hasta $s+h-b$. Esto vuelve a cubrir la prohibición.

Una pareja pesada al principio de su propio grupo se trata con la primera letra. El inicio del grupo no cambia porque $q$ no lo precede. Para una al final se usa la última letra, pues el final del grupo retrocede en $b$. Las opciones exigen que sobreviva la letra que usamos. Estas comparaciones cubren todas las parejas pesadas simultáneamente. Los demás cortes no requieren decisión.

La ventana garantiza el anidamiento. La serie sale por borrado y contracción hasta la recta final. Las esquinas máximas de las losas tienen grado igual a la masa original menos tres, como en [DOS_RAYOS](DOS_RAYOS.md), §§2 y 3. Esto prueba el teorema. $\square$

## 4. Aplicaciones

### 4.1. Centros y hojas

Elegimos algunas letras como centros y les damos un orden fijo. Cada una forma un grupo de una letra. Repartimos las demás, llamadas hojas, entre los huecos exteriores y los que separan centros consecutivos. Cada hueco forma un grupo.

Si cada pareja activa une un centro con una hoja de un hueco vecino, basta verificar dos tipos de pedidos en cada hueco. Una hoja emparejada con el centro de la izquierda va primera. Una emparejada con el de la derecha va última. Para una pareja pesada se impone además conservar la posición de la hoja en el piso siguiente si $q$ está del lado del centro, incluido el centro mismo. Si $q$ está en el hueco o más allá de la hoja, alcanza con que se conserve el centro, que ya forma un grupo de una letra.

Una misma hoja puede compartir parejas en pisos distintos con los dos centros vecinos. Si otra hoja pide simultáneamente el mismo extremo del hueco, el criterio falla para esa asignación.

### 4.2. Componentes estrella

Recuperamos las estrellas de [COMPONENTES_FUTURAS](COMPONENTES_FUTURAS.md), §4. Supongamos que cada componente del grafo conjunto de parejas es una estrella o un vértice aislado. Mantenemos separadas las componentes en cualquier orden fijo. Para cada estrella tomamos tres grupos en orden, las hojas izquierdas, su centro y las hojas derechas. Para cada aislado usamos un grupo propio.

Cada hoja participa en una sola pareja, pues no se repite una pareja en dos pisos. Le asignamos su lado al llegar a ese piso, solo para definir los grupos de antemano. Si $q$ es de otra componente, ubicamos la hoja del mismo lado del centro que esa componente. Si $q$ es otra hoja de la misma estrella, su lado ya quedó decidido. En efecto, su arista tuvo que aparecer antes, ya que se la borra en el paso actual y no puede compartir con la hoja actual la única arista de la estrella en este piso. Usamos el lado de $q$. Si $q$ es el centro o la propia hoja, o no hay un paso siguiente, elegimos cualquier lado.

En todos los pasos con una pareja pesada, salvo si $q$ es el centro, se conserva el centro y no se pide mantener ninguna hoja. Si $q$ es el centro, no habrá más aristas de esa estrella tras borrarlo. La hoja pedida puede quedar en el extremo correspondiente. Esto cumple las reglas.

### 4.3. Muchas parejas pesadas conectadas

Sean $t\ge3$ centros $c_1,\ldots,c_t$. Hay hojas $u_1,\ldots,u_t$, otras $v_1,\ldots,v_{t-1}$ y tres pivotes iniciales $p_0,p_1,p_2$. Damos peso diez a los tres pivotes y nueve a las otras letras. Usamos exactamente las ternas
$$
 p_0c_ju_j\quad(1\le j\le t),\qquad
 p_1c_jv_j,\quad p_2v_jc_{j+1}\quad(1\le j<t).
$$
No se repite un par y completamos las demás rectas por pares. El grafo de todas las parejas sobre centros y hojas es conexo. Los centros interiores tienen grado tres. En el primer piso hay $t$ parejas pesadas en esa componente. En cada uno de los otros dos pisos iniciales hay $t-1$.

Después de cada centro $c_j$ para $j<t$ ponemos un grupo con $u_j,v_j$. Después de $c_t$ ponemos a $u_t$. Los pivotes $p_1,p_2$ forman sendos grupos al final. El primer piso pide $u_j$ primera en su grupo y el segundo pide $v_j$ primera. Es compatible porque en ambos pasos se conserva el centro correspondiente, al estar el pivote siguiente a la derecha. En el tercer piso $v_j$ pasa al último lugar para formar pareja con $c_{j+1}$. Al salir de allí ya no hay parejas. Se puede satisfacer cualquier pedido de conservar $v_j$ última. Luego se sigue sin pedidos. Esto da una familia sin tope de parejas pesadas por componente.

## 5. Obstrucción de un orden fijo de centros

Tomemos un centro $c$ y dos hojas $u,v$ a su derecha en un mismo grupo. En dos pisos consecutivos se piden $cu$ y $cv$. Supongamos pesada la primera pareja y situado el siguiente pivote a la izquierda de $c$. Entonces $u$ debe seguir primera en el grupo y a la vez $v$ debería ser primera. Se realiza con dos pivotes iniciales de peso diez, con centro y hojas de peso nueve, y solo las ternas $p_0cu,p_1cv$. El conflicto es de la asignación de lados. En §4.2 se evitan esos pedidos incompatibles eligiendo el lado de cada hoja según el pivote correspondiente.

[Revisión independiente](REVISION_FRONTERAS_GRUPOS.md).
