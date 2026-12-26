# Tres cadenas para los sectores del ortante

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado candidato a mano

Fije los datos de [Sectores múltiples](SECTORES_MULTIPLES.md).
Incluya en los datos la elección de todos los centros.
Se puede decidir en tiempo polinómico en la masa $D$ si existen sectores monótonos del ortante que realizan la construcción.
Se puede pedir el primer paso o pedir también el inflado.
El algoritmo devuelve los sectores en caso afirmativo.

Usaremos dos resultados auxiliares.

- En una caja entera toda partición monótona se obtiene intercalando tres cadenas.
- Para que varios centros puedan estar simultáneamente en el complemento de la imagen basta y hace falta que no haya tres centros con máximos estrictos en ejes distintos, en el sentido preciso del §3.

El segundo punto trata solo de colocar los centros.
Para la inserción todavía hay que verificar las condiciones de cierre y pureza.
Los dos resultados auxiliares valen en cualquier dimensión con el número correspondiente de cadenas y de ejes.

## 2. Palabras

Use $c$ ejes, con $c\ge2$.
En una caja entera $[0,L]^c$ una etiqueta $s(t)=i$ debe conservarse al subir por el eje $i$ o bajar por cualquiera de los otros.
Cada partición de la caja con esa propiedad se extiende al ortante.
Basta truncar cada coordenada en $L$ antes de leer la etiqueta.

Para cada eje $i$ escriba las letras
$$
                      (i,L),(i,L-1),\ldots,(i,0)
$$
en ese orden.
Intercale las $c$ cadenas sin alterar su orden interno.
Para una posición $t$ elija la primera de las letras $(i,t_i)$ de la palabra.
Su eje será $s(t)$.
Esta regla respeta la monotonía, pues subir una coordenada adelanta su letra.

**Recíproca.**
En la caja restante llame $b$ a la esquina mayor.
Elija $i=s(b)$.
Toda la cara $t_i=b_i$, con $t\le b$, tiene esa misma etiqueta.
Anote la letra $(i,b_i)$ y quite la cara.
La caja restante tiene esquina $b-e_i$.
Al vaciarse la caja, complete la palabra con las letras pendientes en cualquier orden compatible con sus cadenas.
Cada posición se quitó al encontrar la primera de sus letras.
Esto prueba la representación.

En particular, cualquier lista de restricciones puntuales sobre $s(t)$ se puede verificar al quitar la cara que contiene a $t$.
No se necesitan las letras anteriores para saber qué posiciones se quitan en este paso.
El mismo argumento admite cajas con límites distintos por eje.

## 3. Centros en el complemento de la imagen

Sea $A$ un conjunto finito de centros en la caja.
Ponga $\psi(v)=v+e_{s(v)}$ y llame $Y$ al complemento de su imagen en el ortante.
Para $\alpha\in A$ se pide
$$
       s(\alpha-e_i)\ne i\quad\text{para todo }i\text{ con }\alpha_i>0.
                                                                    \tag{1}
$$
Esta es exactamente la condición $\alpha\in Y$.

**Criterio.**
Existe una partición que cumple (1) si y solo si no hay $c$ centros $\alpha^1,\ldots,\alpha^c$ con
$$
                   \alpha^i_i>\max_{j\ne i}\alpha^j_i
                   \quad\text{para cada }i.                           \tag{2}
$$

En efecto, si existen, tome $b_i=\alpha^i_i-1$.
Para cada $i$ se tiene $\alpha^i-e_i\le b$, con igualdad en $i$.
Cualquier color de $b$ contradice (1) al bajar por los otros ejes.

Si no existen, en cada caja restante retire cualquier cara que no vulnere (1) en las posiciones que quita.
De no haber tal cara, para cada $i$ habría un centro $\alpha^i$ con $\alpha^i_i=b_i+1$ y $\alpha^i_j\le b_j$ para $j\ne i$.
Estos centros satisfarían (2).
Por tanto la retirada siempre puede completarse.
Extienda al ortante la palabra obtenida. $\square$

## 4. Decisión de la inserción para centros fijados

Vuelva a $c=3$.
Use $d=D-3$, $L=d+1$, los ausentes anteriores $F$, el conjunto central $C$ y la prescripción $J$ de Sectores múltiples.
Ya se han verificado los grados y las condiciones de disjunción de los centros.
Llamaremos exterior a una posición fuera de $C$.
Exija (1) mientras se retiran caras.
Bajo este requisito $\psi$ conserva exteriores.

Un estado guarda la esquina actual $b$ y, para cada eje $i$, la esquina $p^i$ inmediatamente anterior a la última retirada por $i$.
Si todavía no se usó $i$, guarde un símbolo vacío.
En cada transición se elige un eje $i$, se comprueban las reglas siguientes y se sustituye $p^i$ por $b$.
Luego se baja $b_i$ una unidad.
Se recorren las palabras completas, incluso las letras posteriores al vaciado.
Para una caja vacía se admite $-1$ en cada coordenada agotada.
Una cara retirada después del vaciado no contiene posiciones nuevas, pero puede haber una prueba pendiente.

**Condición A.**
Escriba $P$ para la cara que se retira en una transición con eje $i$.
Para cada $v\in F\cap P$ exterior de grado menor que $d$, examine $j\ne i$ con $v+e_i+e_j$ exterior.
Exija $v_j<b_j$.
Esta es exactamente la condición A.
En efecto, $s(v+e_j)=i$ equivale a que $v+e_j$ también se retire ahora.
Si su letra en $j$ ya pasó, ganaría $j$.
El índice $j=i$ no impone restricción por la monotonía.

**Condición B.**
Para una retirada por $i$ con $p^i$ no vacío, escriba $p=p^i$.
Examine la cara anterior
$$
               P'=\{v:0\le v\le p,\ v_i=p_i\}.
$$
Se tiene $p_i=b_i+1\ge1$.
Vamos a probar B para sus puntos $v\in F$ exteriores.
Se sabe que $s(v)=i$.
Para cualquier $u$ de etiqueta $i$ con $u_i=p_i$, la única preimagen posible de $u$ es $u-e_i$.
Esa posición tiene etiqueta $i$ precisamente si $u-e_i\le b$.
En efecto, en esta transición se retira la letra $(i,p_i-1)$.
Si una coordenada de $u-e_i$ supera a $b$, su letra ya pasó.
Esta regla vale incluso cuando la caja se haya vaciado.

Para $u$ exterior como arriba, de grado a lo sumo $d+1$, se deduce
$$
     u\in J\quad\Longleftrightarrow\quad
               u-e_i\not\le b\quad\text{o}\quad u-e_i\in G.           \tag{3}
$$
La posición $u-e_i$ es exterior porque divide a $u$.
Use (3) para saber si $v\in J$.
En caso negativo, no hay nada que pedir.
En caso afirmativo el sucesor por $i$ está ausente, pues es $\psi(v)$.
Para cada $j\ne i$ con $u=v+e_j$ exterior hay dos casos.

- Si $v_j<p_j$, sigue ganando $i$.
  Pruebe $u\in J$ mediante (3).
- Si $v_j=p_j$, gana $j$ en $u$.
  La única preimagen posible es $v$, pero tiene etiqueta $i$.
  Por tanto $u\in J$ y su etiqueta difiere de la de $v$.

Exija al menos un sucesor que sirva.
Para B con etiqueta use solo el primer caso.

Si se retira por $i$ la letra $(i,0)$, su cara no recibirá examen posterior.
Examine inmediatamente también esa cara.
Sus puntos de etiqueta $i$ no tienen preimagen, por lo que (3) se sustituye por pertenencia automática para cualquier exterior de etiqueta $i$ con coordenada $i$ nula.
Las dos pruebas de sucesores siguen siendo las mismas.

**Corrección y costo.**
Cada posición se examina al retirar su cara y, para B, a más tardar al retirar la cara siguiente del mismo eje.
Todas las comparaciones se hacen dentro de la caja original, pues $L=d+1$.
Las decisiones dependen solo del estado y la letra elegida.
Por tanto dos prefijos que alcanzan el mismo estado admiten las mismas continuaciones válidas.
Al retener los estados alcanzables y un predecesor por estado se decide la existencia y se recupera una palabra.
Los estados se procesan por longitud de prefijo.

**Mejora de la cota por la revisión independiente.**
Hay $O(D^6)$ estados.
En efecto, ordene los ejes usados según su última aparición, del más reciente al más antiguo.
En $p^i$ la coordenada $i$ se deduce de $b_i$.
Para un eje $j$ usado antes por última vez, o nunca usado, se tiene $p^i_j=b_j$.
Solo quedan libres las coordenadas de ejes más recientes que $i$.
Son a lo sumo $0+1+2=3$ coordenadas libres en total, además de las tres de $b$.
Los órdenes y los símbolos vacíos aportan un factor constante.

Cada estado tiene a lo sumo tres transiciones.
Con tablas de pertenencia, cada transición cuesta $O(D^2)$ operaciones al recorrer dos caras.
Así se obtiene una primera cota de $O(D^8)$.

También bastan $O(D^6)$ operaciones con tablas acumuladas.
Para cada eje y nivel, separe las posiciones de la cara por los siguientes datos fijos.

- Las prohibiciones de (1), el grado menor que $d$, igual a $d$ o mayor, y las pertenencias a $F$ y $C$.
- Para cada $j\ne i$, las pertenencias a $C$ de $v+e_j$ y $v+e_i+e_j$.
- Las pertenencias a $G$ de $v-e_i$ y de $v+e_j-e_i$ cuando existen.

Es una cantidad acotada de patrones.
Para cada patrón tabule cuántos puntos suyos hay en cada rectángulo inicial de la cara.
Por diferencias se cuentan los de cualquier rectángulo en tiempo constante.
Las tablas requieren $O(D^3)$ operaciones y entradas.
Las pertenencias previas se pueden calcular también con ese costo, propagando los conos por pasos positivos y los divisores por pasos negativos.

Cada prueba en una cara solo depende del patrón y de las comparaciones de las dos coordenadas libres con $b_j,p_j$ o sus vecinos inmediatos.
Divida la cara según cada resultado posible de esas comparaciones.
Se obtienen a lo sumo una cantidad constante de rectángulos.
En cada uno consulte si hay algún punto de un patrón prohibido.
Así el costo por transición es constante en operaciones sobre enteros de $O(\log D)$ bits.

El costo es polinómico en $D$, que puede ser mayor que el tamaño de la entrada en representación binaria.
La prueba de [Sectores múltiples](SECTORES_MULTIPLES.md) da la propiedad buscada para las palabras aceptadas.
No se afirma que sea necesario usar este procedimiento para construir un certificado de Stanley.

## 5. Control del autor

[Programa](control_tres_cadenas.py) y [registro](tres_cadenas.log).
Se implementó la versión directa por caras y se comparó con la búsqueda por todas las etiquetas que inducen las palabras hasta el grado $d+1$.
La segunda búsqueda verifica directamente los divisores de los maximales y la condición de inflado.
Se cotejaron 139 casos para $d=1$ y 156 para $d=2$.
Los ideales previos y los centros se muestrearon sin exigir procedencia matroidal.

En dimensión $c=2,3,4$ se ensayaron todos los conjuntos de uno a $c+1$ centros en el cubo binario.
Se comparó el criterio (2) con la retirada sucesiva de caras permitidas.
Los controles no intervienen en la prueba.
