# Pesos internos libres y una desigualdad de soporte

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué se puede relajar

Use un multigrafo plano con vértice exterior $*$ y tres arcos de salidas, como en [Flujos débiles](FLUJOS_DEBILES.md), §1.
Los demás vértices son nodos y las aristas que no tocan $*$ son internas.
Se permiten ceros.
Se dan listas de enteros no negativos $M,d$, con tantas entradas como nodos y aristas internas respectivamente sin contar las parejas adicionales que se indican abajo, y un entero positivo $n$.
Los datos cumplen
$$
              \sum M-\sum d=n,\qquad \|M\|^2-\|d\|^2=n^2.              \tag{1}
$$
La norma es euclídea.
También se admiten $c$ nodos adicionales y $c$ aristas internas adicionales, incluidos en el mismo grafo.
Para ellos fije una lista $\tau$ de $c$ enteros no negativos, con $c=0$ permitido.
Use $M^+=(M,\tau)$ para la lista completa de masas objetivo.

Deje libres estas variables reales no negativas.

- La masa $\mu$ de los nodos, en la envolvente convexa de las permutaciones de $M^+$.
  Puede usarse una variable por permutación, con suma uno.
- Los pesos $x$ de las aristas internas de la lista $d$.
  Las aristas adicionales llevan los pesos $\tau$ en el orden indicado.
- Las cantidades de las salidas, con suma $n$ en cada arco.

Pida a cada arista interna peso a lo sumo igual a la masa de cada extremo.
Pida los tres repartos de Flujos débiles, o equivalentemente sus desigualdades de corte junto al balance total $\sum x=\sum d$.
Estas condiciones son lineales.
No se pide el segundo momento a las variables.
En particular no se pide de antemano que $x$ sea entero, tenga una cantidad dada de entradas positivas ni sea una permutación de $d$.

**Teorema candidato a mano.**
Siempre se tiene
$$
  2\big(\|d\|^2-d\cdot x\big)\ \ge\
          \|d-x\|^2+\|M^+\|^2-\|\mu\|^2\ \ge\ 0.                      \tag{2}
$$
Basta, por tanto, agregar una sola desigualdad lineal
$$
                              d\cdot x\ge\|d\|^2.                     \tag{3}
$$
En toda solución se tiene $x=d$ y $\mu$ es una permutación de $M^+$.
En un mismo grafo con la misma asignación de las aristas y los mismos arcos, ese vector $\mu$ es único.
Existen entonces salidas y repartos enteros.

**Prueba.**
El primer momento para las variables resulta del balance de un color.
El lema de área de Flujos débiles, §2, da
$$
                    \|\mu\|^2-\|x\|^2-\|\tau\|^2\ge n^2 .
$$
El argumento algebraico del lema vale para entradas reales no negativas.
Se omiten las incidencias de peso cero.
También se puede pasar por densidad de los racionales en el poliedro racional y continuidad, tras dilatar para usar el lema entero.
La desigualdad y (1) dan
$$
                     \|d\|^2-\|x\|^2\ge\|M^+\|^2-\|\mu\|^2 .
$$
Si $\mu$ es una combinación convexa de permutaciones $m$ de $M^+$, la diferencia de la derecha es el promedio con esos coeficientes de $\|m-\mu\|^2$.
Al sumar $\|d-x\|^2$ se obtiene (2).
Bajo (3) toda permutación con coeficiente positivo coincide con $\mu$.
Si hubiera dos soluciones con masas distintas su promedio sería otra solución y no podría dar igualdad de normas.

Quedan pesos de aristas internas y masas de nodos enteros.
En cada color por separado use un nodo de oferta por arista interna, que puede enviar su cantidad a cualquiera de sus extremos.
Agregue una sola oferta de tamaño $n$ que puede enviar a cualquier nodo con una salida en ese arco.
Las demandas son las masas de los nodos.
Hay flujo real por hipótesis y por tanto entero, por integridad del flujo máximo.
Repártase el envío de la oferta nueva por las salidas disponibles del color en cada nodo, admitiendo ceros.
Los tres problemas son independientes. $\square$

**Promedios entre grafos.**
Se puede usar en (3) el promedio convexo de los vectores $x$ de una lista finita de soluciones de las restricciones anteriores a (3).
Se admiten distintos grafos, distintas listas de cancelación $\tau$ y distintos órdenes de las aristas identificadas con $d$, siempre para los mismos $M,d,n$.
Cada término de coeficiente positivo dará entonces por sí mismo la solución exacta, pues ninguno supera el valor de la derecha de (3).
Con déficit medio $\varepsilon=\|d\|^2-d\cdot\overline x$ al menos un término cumple $\|d-x\|\le\sqrt{2\varepsilon}$.
Una aproximación numérica sin control del déficit no basta.

## 2. Una formulación finita para toda geometría

Sea $n$ la suma de pesos de una geometría de rango tres y
$$
              \sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}
                 =\sum_j t^{M_j}-\sum_i t^{d_i}
$$
con los dos signos simplificados por completo.
Se cuentan las multiplicidades.
Ponga $h=1-\#M+\#d$, el número de maximales requerido.
Se cumplen (1) por la cuenta de puntos y parejas.
Fije cualquier orden para $d$.

**Criterio.**
Hay certificado de Stanley si y solo si en alguno de los programas del §1 se alcanza (3).
Basta usar $\#d+c\le 3h$ aristas internas, entradas de $\tau$ enteras de uno a $n-1$ y a lo sumo una salida de cada color por nodo.
Se permiten todas las asignaciones de las aristas internas a las posiciones de las listas.

En efecto, de un certificado pase al disco de [Flujos de caras](FLUJOS_DE_CARAS.md), §5.
Las aristas internas son a lo sumo $3h$.
La mayor masa de nodo es menor que $n$, por desigualdad estricta en las incidencias y por el perfil.
Al cancelar términos iguales se obtiene precisamente una lista $\tau$ de las masas sobrantes que coincide con la de pesos internos sobrantes, contando multiplicidades.
En cada arco se pueden juntar en la primera salida de un nodo todas las salidas de ese nodo para ese color, eliminando las demás.
Conserva la planitud, el orden de los arcos y los balances.
Este programa alcanza (3).
En sentido contrario el §1 recupera enteros con los dos momentos exactos y el perfil pedido.
Se aplica Flujos débiles, §1.

**Margen suficiente.**
Escriba $r=\#M+c$, $q=\#d$ y sea $b$ el número de salidas del programa.
Defina $p=r+q+b$.
Incluso basta una solución real de las restricciones anteriores a (3) que satisfaga
$$
                         \|d\|^2-d\cdot x<p^{-p/2}.                   \tag{4}
$$
La solución exacta se obtiene en un óptimo del mismo programa.
La cota es independiente de los tamaños de los pesos.

En efecto, use los cortes y el balance total en vez de los repartos.
Para la envolvente de permutaciones pida la suma total y, para cada subconjunto de nodos, masa a lo sumo la suma de las entradas más grandes de $M^+$ en ese número.
Estas restricciones describen la envolvente.
Para verlo, ordene los coeficientes de cualquier forma lineal de mayor a menor.
Por diferencias sucesivas queda una combinación no negativa de sumas de prefijos más un múltiplo de la suma total.
La permutación que asigna las mayores masas a los mayores coeficientes alcanza simultáneamente esas cotas.
Esto prueba la igualdad de los dos conjuntos convexos compactos por separación.

Todas las restricciones tienen ahora coeficientes en $\{0,1,-1\}$ y términos independientes enteros.
En el corte cada lazo interno se cuenta solo una vez.
El poliedro es acotado por las sumas de las masas y de cada color y las cotas de las incidencias.
En un vértice elija $p$ filas activas independientes.
Por la desigualdad de Hadamard y la regla de Cramer hay un denominador común a lo sumo $p^{p/2}$.
Todo déficit positivo en un vértice es por tanto al menos $p^{-p/2}$, pues $d$ es entero.
Tome un vértice que maximice $d\cdot x$.
Por (4) y (2) el déficit es cero. $\square$

El criterio no elimina la búsqueda del grafo ni la integridad de las masas de cancelación.
En particular no se infiere una solución entera a partir de cancelaciones racionales arbitrarias.

## 3. Inserción sin prescribir los pesos de los enlaces

Parta del disco auxiliar de [Inserción por contactos](INSERCION_POR_CONTACTOS.md), §2, incluidos los desdoblamientos de aristas que hagan falta.
La masa total de sus marcas distintas es $n$, hay $s\ge2$ marcas y los momentos de partida son $n,n^2$.
Aumente cada masa marcada en el mismo entero $f>0$.
Mantenga los pesos internos anteriores.
En el grafo con $*$ permita nuevos enlaces internos, de pesos reales no negativos $z_j$, preservando la planitud.
Se pueden elegir de nuevo las salidas.
Pida los tres repartos con suma $n+f$ por arco y que toda incidencia interna tenga peso a lo sumo la masa de su nodo.

**Proposición.**
Hay por lo menos $s-1$ enlaces nuevos de peso positivo.
Si hay exactamente $s-1$, todos pesan $f$.
En tal caso la construcción certifica la inserción.
No se exige que los enlaces conecten las marcas.

En efecto, por el primer momento y por el lema de área,
$$
   \sum_j z_j=(s-1)f,\qquad
   (n+f)^2\le n^2+2nf+sf^2-\sum_j z_j^2 .
$$
Para $k$ enlaces positivos queda
$$
           (s-1)^2f^2\le k\sum_j z_j^2\le k(s-1)f^2 .
$$
Por Cauchy esto da lo afirmado con igualdad solo para pesos iguales.
Entonces las masas son enteras y hay repartos enteros como en el §1.
El cambio de perfil es el de Inserción por contactos, §1, y sirve Flujos débiles.
La conclusión solo concierne a inserciones con las masas y los pesos anteriores especificados. $\square$

**Una condición necesaria para la elección de enlaces.**
Suponga que hay exactamente $s-1$ enlaces positivos, de peso estrictamente menor que la masa de sus dos extremos.
Fije todas las salidas de los nodos con sus pesos actuales.
Llame ajustado a un corte $U$ de color $i$ si
$$
                  \sum_{F\in U}\mu_F-D(U)=B_i(U),
$$
donde $D$ cuenta todas las aristas internas contenidas en $U$, viejas y nuevas, y $B_i$ suma las salidas del color desde $U$.

Para cada par ordenado de enlaces positivos distintos $e,l$ debe existir un corte ajustado de algún color que contenga los dos extremos de $e$ pero no los dos de $l$.
Si no, transfiera de $l$ a $e$ una cantidad positiva suficientemente pequeña.
No se viola ningún corte, por finitud y porque todo corte que pierde margen tenía margen positivo.
Se mantienen las cotas de incidencias y el primer momento.
Los cortes dan otra vez los tres repartos.
Contradice la proposición.

Más generalmente, sobre los $s-1$ enlaces positivos, toda lista real $v$ que satisfaga
$$
            \sum_e v_e=0,\qquad
            \sum_{e\text{ dentro de }U}v_e\le0
                     \quad\text{en cada corte ajustado}
$$
es nula, por el mismo argumento aplicado a un múltiplo pequeño de la lista.
Por tanto los vectores indicadores de los cortes ajustados sobre esos enlaces, junto con el vector de unos, generan el espacio entero como espacio vectorial real.
De lo contrario habría un vector no nulo ortogonal a todos.

## 4. Controles

El [programa](control_enlaces_libres.py) y su [registro](enlaces_libres.log) comprueban las desigualdades y la separación por cortes en ejemplos pequeños.
Véase también la [revisión independiente](REVISION_ENLACES_LIBRES.md).
Las pruebas son a mano.
