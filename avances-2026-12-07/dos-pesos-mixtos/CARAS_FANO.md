# Las dos caras en el plano de Fano

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Extensión

En el corolario de [Dos caras, §5](DOS_CARAS_ARBOL.md) se admiten además bolsas de siete puntos con siete ternas. En particular, cada bolsa de cuatro a siete puntos puede tener **cualquier** sistema de ternas. Se conservan las hipótesis de la cadena y los pesos arbitrarios.

En efecto, las siete ternas usan los veintiún pares de puntos, lo cual da un plano de Fano. Basta construir para cada rotulación y cada elección de pares disjuntos $L,R$ un certificado en los ejes $x,y,z$ que tenga una cara por $x$ para $L$ y otra por $z$ para $R$, ambas respecto de la altura $y$. Las palabras de las caras deben ser listas de los pesos de los puntos individuales de los respectivos complementos. Las dos piezas finales son vacías porque los pares tienen rango dos. Si se obtienen los ejes en orden contrario se intercambian $x,z$.

## 2. Condiciones para los dos órdenes de ejes

Sea $D$ la masa de la bolsa. Si $W$ es una palabra del complemento de $L$, la condición de cara por $x$ se expresa así. Para cada punto del ideal debe haber un corte $q$ de $W$ con
$$
 x<q\le D-y-1.
$$
En efecto esta desigualdad fuerza $x<d_W$ y $E_W(x)\le q\le D-y-1$ en la notación de Dos caras. Recíprocamente se puede tomar $q=E_W(x)$. Para $z$ se usa el mismo criterio con el otro par.

Usamos [pilas reales](../../RESULTADO.md) con filas en orden de inserción. Si una fila contiene bloques de masa total $P$ y su centro pesa $u$, la escalera de esa fila ocupa el intervalo de espesores $[D-P-u,D-P)$ sobre el eje elegido. Dentro de la escalera cada corte propio $t$ de la palabra da un rectángulo de lados $t,P-t$. Cuando no hay cortes propios la fila es vacía.

**Primer método, con los espesores en $x$.** Comenzamos por los dos puntos de $L$. Esto da la cara por $x$ con la lista de las letras restantes en orden inverso de inserción, como en Dos caras. Usamos $z$ para las longitudes de prefijos y $y$ para sus complementos. Por anidamiento, la proyección sobre $z,y$ es exactamente la escalera de la última fila. Para su centro de peso $u$ tenemos $P=D-u$. Basta una palabra $W$ del complemento de $R$ que para cada corte propio $t$ de esa fila tenga un corte en
$$
 [t,t+u].
$$
En el extremo del rectángulo tenemos $z=t-1,\ y=P-t-1$ y el intervalo es precisamente el exigido. El mismo corte sirve para todo ese rectángulo. No se fija el centro final ni su último bloque. También se prueba el método empezando por $R$ e intercambiando los pares.

**Segundo método, con los espesores en $y$.** Se permite cualquier orden de inserción. Dentro de cada fila el prefijo se mide por $x$ y el sufijo por $z$. Denotemos por $t_1,t_*$ el primer y el último corte propio de esa palabra. Se omiten las filas vacías. El mayor $x$ de la fila es $t_*-1$, el mayor $z$ es $P-t_1-1$ y el mayor $y$ es $D-P-1$. Así basta que las dos palabras $W_L,W_R$ de los complementos tengan sendos cortes en
$$
 [t_*,P]\quad\text{y}\quad [P-t_1,P].
$$
Los cortes pueden variar de fila en fila, pero las dos palabras deben conservarse a través de todas las filas.

## 3. Control finito

El [programa para las caras del plano de Fano](verificar_caras_fano.py) enumera todos los sistemas de siete ternas sin pares repetidos en siete puntos rotulados por peso no decreciente. Para cada elección no ordenada de dos pares disjuntos intenta los dos métodos del §2. En el primero ensaya como par inicial, primero, el que contiene el menor índice entre los cuatro y, si hace falta, el otro.

En ambos métodos se prueban los centros y todas las permutaciones de los bloques de cada fila. Se exige la ventana entre filas consecutivas para asegurar el anidamiento. Cada desigualdad entre masas de conjuntos se prueba por comparación de sus cardinalidades en todas las colas del orden de pesos. Esto basta porque todo vector de pesos no decrecientes es una combinación no negativa de los indicadores de las colas. En el primer método se enumeran al final las permutaciones del complemento del segundo par. En el segundo método se conserva para cada par el conjunto de permutaciones de su complemento que satisfacen todas las pruebas hasta esa fila. Son dos elecciones independientes, cada una codificada por una máscara de bits. Se acepta una rama completa solo si ambos conjuntos finales son no vacíos.

| Sistemas rotulados | Elecciones de pares | Primer método, primer sentido | Primer método, segundo sentido | Segundo método |
|---:|---:|---:|---:|---:|
| 30 | 3 150 | 3 115 | 16 | 19 |

Cada caso se cuenta en el primer ensayo que lo cubrió. Estos certificados dan las dos caras necesarias. Aplicando directamente el pegado de Dos caras queda demostrada la extensión. $\square$
