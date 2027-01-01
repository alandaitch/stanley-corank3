# Revisión de Redondeo de permutaciones y criterio por flujo

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Una condición exacta para elegir la lista intermedia

Usamos las notaciones de [Redondeo de permutaciones](REDONDEO_DE_PERMUTACIONES.md), §§1–3.
Las listas $x,y$ tienen longitud $k$ y total común.
Es importante mantener $x$ en el orden dado.
Para un subconjunto $A$ de los $k$ índices escriba $x(A)=\sum_{i\in A}x_i$ y defina
$$
 r(A)=\#\{i<k:i\in A,\ i+1\notin A\},\qquad
 t(A)=\#\{i<k:i\notin A,\ i+1\in A\}.
$$
Son las salidas de $A$ hacia la derecha y hacia la izquierda, respectivamente.

**Criterio candidato a mano.**
Sean $l,u\ge0$ reales.
Existe $z\preceq y$ con
$$
               -l\le Z_j-X_j\le u\qquad(0\le j\le k)                 \tag{1}
$$
si y solo si para todo $A$ se tiene
$$
             x(A)-S_y(|A|)\le l\,r(A)+u\,t(A).                       \tag{2}
$$
Con datos $x,y,l,u$ enteros se puede tomar $z$ entera.

**Necesidad.**
Ponga $p_j=X_j-Z_j$.
Entonces $p_0=p_k=0$, $-u\le p_j\le l$ y $x_i-z_i=p_i-p_{i-1}$.
Al sumar sobre $A$ quedan solo las salidas, con signos respectivos positivo y negativo.
Use además $z(A)\le S_y(|A|)$.

**Suficiencia y construcción.**
Tras sumar a ambas listas una constante común podemos suponerlas no negativas.
Al final se resta la constante a $z$.
Reordene $y_1\ge\cdots\ge y_k$ y defina $b_j=y_j-y_{j+1}$ poniendo $y_{k+1}=0$.
Forme esta red con fuente y sumidero.

- La fuente alimenta el índice $i$ por un arco de capacidad $x_i$.
- Entre índices consecutivos ponga arcos de capacidad $l$ hacia la derecha y $u$ hacia la izquierda.
- De cada índice a cada nivel $j$ ponga una capacidad $b_j$.
- De cada nivel $j$ al sumidero ponga una capacidad $j b_j$.

El total ofrecido $M$ es también $\sum_j j b_j$.
Para un corte con índices $A$ del lado de la fuente, la elección más barata del lado de cada nivel da capacidad
$$
 M-x(A)+l\,r(A)+u\,t(A)+\sum_j b_j\min(j,|A|).
$$
La última suma es $S_y(|A|)$ por telescopado.
Por (2) todos los cortes alcanzan $M$.
El teorema de flujo máximo y corte mínimo da un flujo de valor $M$, entero para capacidades enteras.
Tome como $z_i$ el monto enviado por el índice $i$ a los niveles.
Para cualquier $A$ su aporte al nivel $j$ se acota tanto por $|A|b_j$ como por $jb_j$.
Resulta $z(A)\le S_y(|A|)$, con igualdad de los totales.
La suma de los balances de índices hasta $j$ da $X_j-Z_j$ igual al flujo neto hacia la derecha por la frontera $j$.
Así se obtiene (1). $\square$

## 2. Elección de los márgenes en tiempo cuadrático

Sean $x,y$ enteras, $R=\max y-\min y$ y $0\le c\le g$ enteros.
Buscamos algún $z\preceq y$ con (1) para márgenes que cumplan
$$
                l\le c,\qquad u\le g-c,\qquad R+l+u\le g+1.           \tag{3}
$$
Por el §3 de la nota, esto basta para permutar $y$ de modo que $0\le c+Y_j-X_j\le g$ en cada prefijo.
El criterio presente decide exactamente la existencia de $z$ con (3).
No se afirma que sea necesario para la permutación final.

Ponga $K=\min(g,g+1-R)$.
Si $K<0$ las condiciones (3) son imposibles.
En caso contrario, se pueden aumentar los márgenes hasta $l+u=K$ sin exceder los máximos individuales, pues suman $g$.
Así partimos de
$$
              \max(0,K-g+c)\le l\le\min(c,K),\qquad u=K-l .
$$
Cada prueba de (2) se escribe ahora
$$
     x(A)-K\,t(A)-S_y(|A|)
             \le \big(\mathbf1_{1\in A}-\mathbf1_{k\in A}\big)l.       \tag{4}
$$
En efecto, al recorrer la palabra indicadora de $A$ sus bajas menos sus subidas dan la diferencia de los extremos.
Por tanto cada prueba añade una cota inferior entera, una superior entera o una comprobación sin incógnita.

Para cada prefijo de índices, cada cardinalidad y cada par de bits inicial y final, calcule el máximo de $x(A)-K\,t(A)$ restringiendo los cambios de bit a ese prefijo.
El primer índice contribuye su valor si se incluye y cero si no.
Al añadir $i$ con bit $b$ a una palabra que termina en $a$, agregue
$$
                      b x_i-K(1-a)b .
$$
Aumente la cardinalidad en $b$, conserve el bit inicial y maximice entre predecesores.
Se omiten estados inalcanzables.
En longitud $k$, reste $S_y(|A|)$ de cada máximo e imponga (4).
Basta para todos los conjuntos con esos datos porque el miembro derecho es el mismo.

En total son $O(k^2)$ operaciones y se pueden guardar solo dos longitudes consecutivas.
Si queda un intervalo no vacío admite un entero $l$.
Para obtener $z$ basta entonces un flujo del §1.
El tiempo cuadrático es para decidir y elegir los márgenes, sin contar la construcción por flujo.

**Ejemplo que mejora el recorte.**
Tome $x=(1,3,1)$, $y=(1,2,2)$, $g=1$, $c=0$.
La pérdida de mayoración es uno.
El recorte del §3 de la nota da $(3/2,2,3/2)$, cuyo segundo prefijo retrocede medio respecto de $x$.
Sin embargo, $z=(2,2,1)$ admite $l=0,u=1$ y ya es una permutación con los avances requeridos.
Los perfiles se realizan sobre cuatro puntos de pesos $1,1,1,2$.
En la primera lista empareje un peso uno con el dos, y en la segunda empareje los otros dos pesos uno.

Para el uso de un $c$ intermedio, la parte central de masa fija en el último párrafo del §4 de la nota puede usar directamente (3).
Sus cortes cambian por la suma del incremento $c$ del origen y la diferencia de prefijos internos.
En las partes de los extremos, el primer corte suficiente en la izquierda y la regla reflejada en la derecha alcanzan el margen $g$ porque todo hueco nuevo tiene longitud entera a lo sumo $g+1$.
Para la parte que recibe una letra de peso $g$ se puede añadir esa masa a $x$ y usar el mismo criterio con $c=0$, rellenando la lista más corta con ceros.

## 3. Lecturas de la nota

Conforme en dos vueltas con los §§1–6 de Redondeo de permutaciones.

- En una fusión estricta, la mayoración residual se prueba comparando las sumas de los $j$ mayores antes y después de retirar la demanda.
  Si entre los dos intervalos activos quedaron huecos, sus índices ya fueron emitidos.
  Tomar la envolvente no afecta a otra ficha.
  Cada elección de representante entre los dos originales cumple una de las dos cotas estrictamente.
  Al ser su distancia a lo sumo la amplitud de la envolvente, la regla indicada cumple las dos cotas y la estricta superior.
  La suma de restos es el exceso del prefijo emitido.
  La aplicación a las listas negadas invierte el extremo estricto.
- Los umbrales del recorte existen por comparación con la media.
  Las sumas de los mayores entre dos longitudes de soporte constante interpolan sus extremos y no superan la función cóncava de la otra lista.
  La oscilación de los prefijos del recorte se acota por la suma de las correcciones de un solo signo.
  Aunque el recorte sea fraccionario, el redondeo estricto usa al final la integralidad de los prefijos de las dos listas originales.
- La comparación por ventanas admite ceros auxiliares.
  Un corte interior viejo no puede usar el cero ni el total nuevo porque la masa total crece exactamente en el margen.
  La frontera entre las listas de la base y las de los centros se mantiene, tanto con centros independientes de alineaciones triples como con centros colineales.
- Para la unión de los dos mínimos se aplica el [Lema 3 de Filas sueltas](FILAS_SUELTAS.md).
  Con emparejamientos perfectos la diferencia de dos letras en cada ciclo se acota por la amplitud de los pesos.
  En el recorrido desde la unión hacia el inicio se debe invertir el signo de la diferencia de prefijos.
  En la proyección inicial de [Reducción de pesos, §5](REDUCCION_PESOS.md) cada caja usa un par de cortes distintos, por lo que al abrir las parejas de la lista elegida la escalera correspondiente contiene esa proyección.
- En el uso de [Intervalos de parejas](INTERVALOS_DE_PAREJAS.md) se eligen primero las fronteras de inserción, evitando el interior de los intervalos aún protegidos.
  El signo de la unión se resuelve por reflexión simultánea de las dos listas mínimas.
  La construcción hacia los extremos permite elegir independientemente los demás signos.
  La preparación al comienzo del intervalo acepta la primera lista así definida.

## 4. Controles independientes

Preparé y ejecuté los programas propios antes de consultar los del autor.
Reproduje los tres registros propios y los dos del autor sin diferencias.
Se usa Python 3.10 o posterior con aserciones habilitadas.

- [Compresiones](revision_redondeo_de_permutaciones/prueba.py) y [registro](revision_redondeo_de_permutaciones/prueba.log).
  Se recorren 10 676 pares de listas con mayoración según las longitudes y máximos del registro.
  Para cada uno se prueban parámetros espaciados por media unidad en todo el intervalo, con cada extremo estricto por separado.
  Se obtienen 126 064 ejecuciones.
  Se comprueban los índices originales consumidos, las cotas por ficha activa, la mayoración pendiente y la suma firmada de restos en cada prefijo.
  Se agregan 512 casos seudoaleatorios con promedios de permutaciones y entradas de cualquier signo.
- [Flujo y recorte](revision_redondeo_de_permutaciones/flujo.py) y [registro](revision_redondeo_de_permutaciones/flujo.log).
  Sobre 1786 listas emparejadas por su total, con entradas entre cero y el máximo indicado, se prueban 15 996 elecciones de $c,g$.
  Se comparan todos los márgenes admitidos por la programación dinámica con enumeración de listas enteras $z$.
  Se comprueba la condición por $\delta$ en 11 520 casos, la del recorte efectivo en 12 796 y la del flujo en 13 620.
  Se obtiene un flujo por caminos aumentantes para cada caso favorable de este último criterio y se comprueban directamente las ventanas tras redondear.
- [Emparejamientos](revision_redondeo_de_permutaciones/emparejamientos.py) y [registro](revision_redondeo_de_permutaciones/emparejamientos.log).
  Se prueban 19 704 pares de emparejamientos con pesos, de tres a seis puntos, incluidos 702 con ambos perfectos.
  En la familia de grupos para $m=2,\ldots,9$ se separan los índices pares e impares en dos cadenas, se verifican las ventanas con centros sueltos y colineales y, hasta $m=7$, se comprueban también los 126 patrones de signos locales.

## Verificación adicional del criterio por flujo

El autor de Redondeo hizo dos lecturas de los §§1 y 2 de la revisión.
En la primera comprobó que los signos del flujo neto son los de $X_j-Z_j$ y que el coste $K$ de cada subida de bit deja como coeficiente de $l$ solo la diferencia de los bits primero y último.
En la segunda verificó la construcción entera, la maximización y los extremos del intervalo de márgenes admisibles.

El [control adicional](control_flujo_prefijos.py), escrito antes de leer los programas de la revisión, compara la decisión de cortes y la recurrencia con todas las listas enteras intermedias.
Véase el [registro](flujo_prefijos.log).
Se tomaron entradas de cero a tres, longitudes de uno a cinco y todos los valores enteros de $K$ de cero a tres, sin distinguir órdenes de $y$.
Las listas intermedias no necesitan otras entradas porque sus extremos están acotados por mayoración.
Se obtuvo coincidencia en los 25.776 pedidos, incluidos todos los márgenes enteros válidos.
