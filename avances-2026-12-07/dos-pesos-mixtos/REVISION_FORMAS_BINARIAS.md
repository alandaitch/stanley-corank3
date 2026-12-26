# Revisión de formas binarias y pureza de las iniciales

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance de la primera lectura

Revisé [Formas binarias](FORMAS_BINARIAS.md).
Los argumentos de los §§1–4 para la exclusión con valuaciones y las comparaciones de iniciales son del autor.
Aporté al criterio ordinario y a la descripción de los grados en los §§5–6, incluidos en este control.
Esa parte requiere aparte una lectura de un tercero para considerarla revisada con independencia.
La lectura siguiente contempla las dos orientaciones de los términos, la posibilidad de una forma no plena y las valuaciones con desempate monomial.

## 2. Prefijos y valuaciones

**Serie y pivotes.**
Al reducir una relación módulo un factor binario, la coprimalidad basta para cancelar el producto de los demás.
Los coeficientes son por tanto múltiplos de sus propios factores.
Antes del grado $G_k$ se anulan.
En grado $G_k-1$ se alcanza exactamente la dimensión ambiente.
Esta cuenta no depende de la característica y da (1).
Para una regla de valor y desempate, una base con líderes distintos es suficiente en cada grado.
Al reescalar cada fila en una combinación se mantienen sus posiciones líderes.
La mejor posición entre esos líderes no puede quedar cancelada porque todo término no líder de cualquier fila presente es estrictamente peor.
En ausencia de desempate las formas de mejor valor se tratan por las mismas filas refinadas y eliminación de las columnas pivote.

**Consecutividad.**
Un grado máximo puro $G-2$ obliga a que las esquinas del ideal de monomios estándar estén sobre una misma diagonal.
De sus abscisas se obtienen los cortes y, del borde exterior, los generadores (2).
Los exponentes $G-g_i$ son distintos, de modo que el numerador identifica cada ancho sin permutaciones de iguales.
Para los $k$ primeros índices, todos los generadores iniciales correspondientes contienen el líder de $F_r/F_k$.
Su máximo común divisor mide $G$ menos el largo del menor intervalo que contiene los anchos elegidos.
Ya se necesitan $G_k$ posiciones en ese intervalo.
La divisibilidad obliga entonces a que no se interponga otro ancho.
Al insertar el nuevo generador, dividir por el líder común deja exactamente el monomio de extremo requerido en el prefijo.

**Restos valuados.**
En la división por grado usual, cuando el término de grado más alto del divisor es también el líder para la regla valorada, todos los términos introducidos al cancelar son de prioridad estrictamente menor que el término cancelado.
Esto preserva el líder si su grado es menor que el grado del divisor.
Si iguala el grado del divisor, el mejor término del cociente es el de grado cero.
Al comparar grados dominantes distintos no hay cancelación después del desempate.

En las congruencias (3) revisé las tres omisiones por separado.
El término que omite el último factor en cada prefijo tiene coeficiente escalar no nulo, pues los demás términos lo contienen y no pueden dar líder constante.
Reducir $Y$ módulo $B$ y usar $X$ da la primera congruencia.
Reducir $Z$ módulo $B$ y luego, por separado, módulo $C$ da las otras dos.
En $uZ-vDVY$ el término de grado dominante $b-c$ no puede coincidir con el del segundo sumando, que sería de grado al menos $d$.
La divisibilidad por $B$ obliga a alcanzar el grado dominante $b$.
Así los cocientes $S,T$ del §3 tienen ambos grado dominante cero.
La comparación módulo $D$ da los grados dominantes $b-c$ y cero de los respectivos restos.

Con todos los líderes puros, las primeras tres formas de una dirección tienen productos intermedios y previos de grado dominante cero en la carta elegida.
El efecto de los restos anteriores sería un grado dominante positivo y menor que $d$ frente a un resto con líder constante.
En el caso de $f_1$ de líder mixto la primera aparición de cada dirección exigiría el grado correspondiente o más en ese líder.
La suma sería al menos $2g_r$, imposible.
Si solo queda una dirección, la división de $A$ por $B$ da un cociente no nulo por $j\ge b$ y un resto de grado dominante cero.
Al sustituir $B$ por su resto módulo $D$, multiplicar por el cociente y sumar el resto, los dos términos dominan en grados distintos.
Se obtiene un grado dominante a lo sumo $a-c$ y, al multiplicar por los restos de $B,C$, un grado entre $b-c$ y $a+b-2c$.
La hipótesis $g_1+g_2<3g_r$ lo deja estrictamente por debajo de $d$.
Queda justificada la exclusión con valuaciones.

## 3. Criterio ordinario y grados

Si se quita una forma constante y se deshomogeneiza, el sumando que omitía esa forma es múltiplo del producto de todas las restantes del prefijo.
Las otras formas son plenas.
Después de absorber los escalares, la diferencia entre el lado izquierdo de (4) y la suma restante es de grado estrictamente menor que el de aquel producto.
Por tanto vale (4) exactamente en la lista reducida.

Para cada índice pleno $i<k$ cancelar las contribuciones comunes en las identidades de $k$ y $k-1$ módulo $f_i$ da (5).
Es escalar el cociente porque la diferencia tiene grado a lo sumo $g_i$.
Al iterar hasta $k-1$ y reducir módulo $f_k$, el coeficiente independiente de $f_i$ es producto de escalares no nulos.
La última igualdad fuerza un resto constante.
Esto no requiere el grado pleno de la primera forma si no es constante.
En ese caso se la trata al final por el producto del prefijo módulo $f_k$.

El telescopaje de la suficiencia inserta la identidad para $i$ solo cuando $R_i\ne0$.
Si $i=1$ basta 1, y toda constante posterior tiene $R_i=0$.
Las cotas de los coeficientes se suman para que sea posible la homogeneización.
Una constante en posición posterior produce el extremo opuesto de la escalera porque todas sus predecesoras son plenas.

Al pasar del criterio al espectro hay que permitir borrar cualquier índice.
Una vez elegida la forma no plena, los espacios $V_k$ satisfacen la recursión indicada porque cada $f_k$ se invierte como escalar módulo los factores posteriores.
La suma es directa por el grado positivo.
Los grados posibles se leen añadiendo sucesivamente los de los factores hasta el primer término constante, o hasta un factor final libre.
El recíproco construye esas posibilidades evitando un conjunto finito de valores en cada paso.
En los ejemplos de tres y cuatro formas los generadores propuestos tienen las posiciones y los grados indicados.

## 4. Segunda vuelta y control

Preparé el [programa](revision_formas_binarias/control.py) y [registro](revision_formas_binarias/control.log) antes de consultar los del autor.
El programa trabaja en los racionales con matrices de múltiplos homogéneos.
Usa valuación trivial o $3v_p$ y agrega un peso entero por unidad de exponente de $x$.
Se ensayan los dos desempates.
Después de obtener el pivote de una fila se elimina esa columna de todas las siguientes con operaciones enteras y reducción del contenido.

En el control abreviado solo se calculan los grados $G-g_i$.
Se prueba por todas las permutaciones si aparecen simultáneamente los $r$ generadores de alguna escalera de la serie (1).
Es un test exacto porque esa inclusión fuerza la igualdad de ideales iniciales por la serie de Hilbert.
En el control completo se calculan los generadores minimales grado a grado hasta $G-1$ y se cotejan sus esquinas adyacentes con el mismo test.

- En la exclusión se probaron 64 casos ordinarios, 1.536 con binomios valuados y 288 con productos densos de formas lineales con valuaciones.
- Para $3\le r\le5$ y grados distintos entre uno y nueve hay 336 listas.
  Se construyeron formas para las 256 que pasan el criterio de borrado.
  Se permiten todos los índices de borrado y también construir sin borrado si es posible.
  El criterio de restos y la prueba de las escaleras coincidieron en los 1.496 ensayos de órdenes sobre esas construcciones.
  Hubo además 784 comparaciones coincidentes con otras elecciones coprimas.
- Para $(14,9,6,5,4)$ falla borrar 14.
  Borrar el 6 permite $14=9+5$ y $9=5+4$.
  Al reponer $z^6$ se obtuvo la escalera de anchos $(4,5,9,14,6)$.
  La pureza se verificó además en todos los grados.

En la segunda vuelta comprobé la redacción de (4), los límites de los ejemplos y el §7.
La enumeración del autor sobre el cuerpo de dos elementos admite a lo sumo una forma divisible por $z$ y verifica las coprimalidades en la carta afín.
Los resultados de esa enumeración y de su control valuado concuerdan con el enunciado.
Reproduje ambos registros sin diferencias.
