# Lo que determina un solo eje de un certificado

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres sobre $m$ puntos.
Denote por $K$ el mayor número de puntos en una recta.
El punto $p$ tiene peso $a_p>0$ y está en $f_p$ rectas.
Ponga $w_L=\sum_{p\in L}a_p$, $n=\sum_p a_p$ y $h=1-m+\sum_L(|L|-1)$.

Para pesos enteros, un certificado es un ideal de orden puro con la serie del dual de la expansión.
Los $h$ maximales dan sitios $(x,y,z)$ al sumar uno a cada exponente.
Los sitios son positivos, distintos y de suma $n$.
Fije un eje, digamos $z$.
Sea $d$ su cantidad de alturas distintas.
En los resultados sobre números reales se pide la misma identidad de numeradores por inclusión y exclusión, con potencias reales de $t>0$, sin interpretar los sitios como monomios.

**Teorema candidato a mano.**

1. Con pesos enteros, si los sitios son reales y todas las alturas de un eje son enteras, todos los sitios son enteros.
   Más generalmente, para cada eje es el mismo el grupo aditivo generado por sus alturas, $n$ y los pesos.
   En un certificado para los pesos multiplicados por $q$ basta comprobar la divisibilidad de las alturas de un eje por $q$ para que los propios sitios desciendan por división.
2. Con pesos enteros, tome cualquier subgrupo aditivo de los reales que contenga $n$ y las alturas de un eje.
   Todos los puntos cuyos pesos están fuera del grupo son colineales si hay alguno.
3. Para pesos reales positivos suponga
   $$
   0\ne u\in\mathbb Z^m,\quad \|u\|_\infty\le m! (h+1)^m
             \quad\Longrightarrow\quad u\cdot a\ne0.                   \tag{1}
   $$
   Entonces $d\ge m-K$ en cada eje.
   En caso de igualdad, el eje determina una recta inicial de $K$ puntos y un orden de inserción de los exteriores.
   Los espesores son exactamente los pesos de esos exteriores en ese orden.
   Cada fila tiene los grupos reales de la contracción y una parte por cada esquina heredada, de masa igual a su edad.
   Con pesos enteros, aunque se haya empezado con sitios reales, todos resultan enteros en el caso de igualdad.

Así, bajo (1), alcanzar el mínimo en un eje equivale a admitir el modelo de [Secciones impuras](SECCIONES_IMPURAS.md) con una recta inicial de tamaño máximo.
El teorema no afirma que siempre se alcance el mínimo ni exige secciones puras.

## 2. Un eje y las clases aditivas

Para cualesquiera sitios de suma $n$, sea $U(t)$ el numerador de sus cajas sobre $(1-t)^3$.
Agrupe las secciones por los intervalos de alturas consecutivas $[s,s+b)$, empezando en cero y terminando en la altura máxima.
En el intervalo use las proyecciones maximales de los sitios con $z\ge s+b$.
Escriba sus esquinas en orden de $x$ creciente e $y$ decreciente.
Si son $(x_i,y_i)$ para $1\le i\le l$, ponga $x_0=y_{l+1}=0$.
La contribución de la capa al numerador es
$$
 (t^s-t^{s+b})\left(1+\sum_{i=1}^l t^{x_i+y_i}
                   -\sum_{i=1}^{l+1}t^{x_{i-1}+y_i}\right).
$$
Es la suma telescópica de los rectángulos de anchos sucesivos.
También vale con datos reales directamente por inclusión y exclusión, pues para cada intersección se descompone su altura mínima en intervalos sucesivos.

Sea $G$ un subgrupo aditivo que contiene $n$ y las alturas de ese eje.
Las constantes y las esquinas solo aportan exponentes de $G$ porque $x_i+y_i=n-z_i$.
Cada hueco aporta $-t^v+t^{v+b}$ con $v=s+x_{i-1}+y_i$.
Sus exponentes están en la misma clase módulo $G$ y $b>0$.
En cada clase distinta de la nula la suma de coeficientes es cero.
Si hay algún hueco fuera de $G$, el menor comienzo fuera de $G$ tiene coeficiente negativo y el mayor final tiene coeficiente positivo.

Por tanto, si $G$ contiene los exponentes de coeficiente negativo de $U$, o si contiene los de coeficiente positivo, todos los $x_{i-1}+y_i$ pertenecen a $G$.
Se recuperan $y_1,x_1,y_2,x_2,\ldots$ por restas sucesivas con las sumas de las esquinas.
Cada sitio es esquina en la capa que termina en su altura.
De lo contrario otro sitio lo dominaría en las tres coordenadas, contra la igualdad de sumas y la distinción.

Para la geometría pedida,
$$
 U(t)=1-\sum_L t^{n-w_L}+\sum_p(f_p-1)t^{n-a_p}-h t^n .              \tag{2}
$$
Esto prueba la primera parte del teorema.
Para la divisibilidad use $G=q\mathbb Z$ y luego sustituya $t^{1/q}$ en la identidad.
Para sitios racionales y pesos enteros, el mínimo común múltiplo de denominadores de cada eje coincide con el de todos los sitios.
En particular si en una cámara de [Isometría](ISOMETRIA_MASAS.md), §3, se cuentan menos de tres duraciones no enteras, todas las coordenadas son enteras.
En efecto en algún eje todas las duraciones son enteras, y se suman por caminos para recuperar las alturas.
El argumento se aplica a la clausura con las formas de la cámara.

## 3. El conteo de incidencias en un grupo

Asigne a cada punto un elemento $v_p$ de un grupo abeliano, con suma cero.
Suponga que en cada clase no nula las sumas de las rectas aparecen tantas veces como los $v_p$ contados con multiplicidad $f_p-1$.
Escriba $S=\{p:v_p\ne0\}$, $s=|S|$.
Por la suma total si $s>0$ entonces $s\ge2$.
Al contar las incidencias con $S$ y restar las rectas de suma no nula resulta
$$
 s=\sum_{L\cap S\ne\varnothing}(|L\cap S|-1)
     +\#\{L:L\cap S\ne\varnothing,\ \textstyle\sum_{p\in L}v_p=0\}.
$$
Si $S$ no es colineal, el primer sumando es al menos $2s-3$.
Comience por tres puntos no colineales, que aportan tres.
Cada punto adicional aumenta la cuenta al menos en dos, por las rectas distintas que lo unen a los anteriores.
Luego $s=3$.

En ese caso escriba $a,b,c$ para los tres elementos no nulos.
Las rectas que tocan a un solo punto de $S$ aportan $f_p-2$ copias de su elemento.
Las otras tres aportan $-a,-b,-c$.
Así $\{a,b,c\}=\{-a,-b,-c\}$ como multiconjuntos.
Dos elementos opuestos en posiciones distintas dejarían al tercero nulo.
Por tanto los tres son distintos y de orden dos.
Esto es imposible en un grupo sin torsión o si los elementos generan un grupo cíclico.

Aplique lo anterior a las clases de los pesos módulo $G$ del §2.
La igualdad de conteos en clases no nulas resulta de (2), cambiando el signo de la clase.
Los pesos enteros generan en el cociente un grupo cíclico.
Queda probada la segunda parte.

## 4. Caminos de masas y rango de una matriz

Ordene las $d$ filas desde las alturas mayores hacia las menores como en [Secciones impuras](SECCIONES_IMPURAS.md), §§2–4.
Sea $b_j$ el espesor de la fila $j$, o sea la diferencia entre dos alturas consecutivas contando el cero.
Ponga $B=n-\sum b_j>0$ y $M_j=B+\sum_{i<j} b_i$.
En cada fila use las esquinas del §2.
Sea $u=M_j-x_{i-1}-y_i$ la masa de cada hueco.
La edad de una esquina es $M_j-x_i-y_i$ y su duración $\ell$ es la suma de los espesores donde se mantiene como esquina.
Son filas consecutivas porque las secciones crecen por inclusión y una proyección dominada no vuelve a ser maximal.
Hay una duración por sitio.

En símbolos $[v]$ que distinguen todas las masas $v>0$, la suma de las capas del §2 y (2) dan
$$
 \sum_L[w_L]+\sum_{\text{sitios}}[\ell]
 = [B]+\sum_p(f_p-1)[a_p]+\sum_{\text{huecos}}([u+b_j]-[u]).        \tag{3}
$$
En efecto, cada esquina nace con edad cero, que se omite, y la sucesión de sus edades telescopa.
La fórmula es la de Secciones impuras, (5).
La prueba vale para datos reales, pues las potencias reales distintas son independientes como funciones de $t>0$.

Trace una flecha decreciente de $u+b_j$ a $u$ por cada hueco de la fila $j$.
Por (3) las apariciones de $w_L$ y de $\ell$ son fuentes, y las de $B$ y de los $a_p$ con sus multiplicidades son destinos.
En cada valor empareje las llegadas y las fuentes con las salidas y los destinos.
No hay ciclos por el descenso estricto.
Se obtienen caminos que usan todas las flechas, incluidos caminos de longitud cero si corresponde.
Cada fuente iguala su destino más los espesores de su camino con repeticiones.

Estas igualdades y la del total forman un sistema
$$
                    A a = C (B,b_1,\ldots,b_d)^\top .                   \tag{4}
$$
Usamos $a$ como columna.
En cada fila de $A$ se toma el indicador de la recta de origen si la hay y se resta el del punto de destino si lo hay.
La fila adicional es la de unos.
Por tanto las entradas de $A$ tienen módulo a lo sumo uno.
En $C$ se cuentan las flechas de cada fila del camino, se añade $B$ si es el destino y se resta la duración si es la fuente.
Se tiene $|C_{ij}|\le h+1$, pues en una capa hay a lo sumo $h+1$ huecos y en una duración cada espesor aparece a lo sumo una vez.

Sea $V$ el espacio racional de filas de $A$.
En $\mathbb Q^m/V$ use como $v_p$ la clase del vector unitario $e_p$.
La suma es cero por la última fila.
Los caminos identifican las clases de las fuentes con las de sus destinos, tomando cero para duraciones y $B$.
Se aplica el §3 en un grupo sin torsión.
Fuera del conjunto $S$ de puntos de clase no nula todos los vectores unitarios pertenecen a $V$.
Si $S$ no es vacío, es colineal y su indicador pertenece también a $V$.
Así
$$
                       \operatorname{rg} A\ge m-K+1.                   \tag{5}
$$

Tome cualesquiera $s\le m$ filas independientes de $A$.
Sus correspondientes en $C$ son independientes.
De lo contrario elija entre estas últimas una dependencia mínima con $l\le s$ filas.
Los cofactores de $l-1$ columnas independientes dan una relación entera no nula con coeficientes de módulo a lo sumo $(l-1)!(h+1)^{l-1}$, incluyendo el caso $l=1$.
Aplicando la relación a las filas de $A$ resulta un vector no nulo ortogonal a $a$ por (4).
Cada entrada tiene módulo a lo sumo $l!(h+1)^{l-1}$, contradiciendo (1).
Se concluye $d+1\ge\operatorname{rg} A\ge m-K+1$.

## 5. Rigidez en la igualdad

Suponga $d=m-K$.
Las dos matrices tienen rango $d+1$.
Toda relación entre las filas de $C$ es relación entre las de $A$.
En efecto, fije $d+1$ filas independientes en $C$ y agregue de a una las demás.
Cada relación obtenida por cofactores tiene longitud a lo sumo $d+2\le m$ y la misma cota del §4.
Una imagen no nula contradiría (1).
Estas relaciones generan todas.

Se obtiene así un isomorfismo del espacio de filas de $C$ al de $A$ que lleva cada fila a la correspondiente.
Por el §4 hay exactamente $K$ puntos de clase no nula.
Forman una recta máxima $L$.
El espacio $V$ tiene como base los unitarios exteriores y el indicador de $L$.
En el cociente los puntos de $L$ solo tienen la relación de suma cero y sus clases son distintas entre sí.

En lo que sigue expresamos los unitarios exteriores y el indicador de $L$ en la base de las formas $B,b_1,\ldots,b_d$ mediante el isomorfismo inverso.
Con esto las ecuaciones de los caminos son identidades de formas.
Al evaluarlas en los datos iniciales dan los pesos correctos por (4).
Escriba $A_x$ para la forma del peso de un exterior $x$.

**Rayos.**
Cada recta distinta de $L$ que pasa por $p\in L$ tiene su clase, luego termina en una copia de $a_p$.
Se agotan así las $f_p-1$ copias.
Por tanto la suma de $A_x$ en cada uno de los rayos exteriores por $p$ es una combinación entera no negativa de los $b_j$ sin $B$.
Para cada $p$ esos rayos particionan el exterior.

**Integridad.**
Todas las formas $A_x$ son combinaciones enteras de los $b_j$ sin $B$.
La suma exterior total es combinación entera de los espesores por los rayos.
Así el indicador de $L$ tiene forma $B$ más una combinación entera de los espesores.
Use ahora el subgrupo generado por $B,b_1,\ldots,b_d$ con coeficientes enteros.
Cada destino exterior cuya forma está fuera de este grupo requiere una fuente fuera del grupo.
Solo pueden servir rectas disjuntas de $L$ que toquen a uno de esos exteriores.
Para el conjunto $H'$ de tales puntos hay a lo sumo $\sum_{x\in H'}(f_x-K)$ fuentes, pues cada $x$ está en $K$ rectas distintas que tocan $L$.
Se necesitan $\sum_{x\in H'}(f_x-1)$.
Así $H'$ es vacío.

Para eliminar el coeficiente de $B$, denote ese coeficiente en $A_x$ por $v_x$.
La suma en cada rayo es cero y en $L$ el coeficiente es uno.
En el balance de los caminos, sume valores absolutos de los coeficientes de $B$ en las fuentes y en los destinos de clase nula.
Las duraciones y los espesores no aportan.
Se obtiene
$$
 1+\sum_{x\notin L}(f_x-1)|v_x|
 =1+\sum_{M\cap L=\varnothing}\left|\sum_{x\in M}v_x\right|
 \le1+\sum_{x\notin L}(f_x-K)|v_x|.
$$
De ahí $v_x=0$ para todos, como se quería.
En particular $L$ tiene que ir a $B$.

**Signos.**
Fije $j$ y denote por $c_x$ el coeficiente de $b_j$ en $A_x$.
La suma $q=\sum_{x\notin L} c_x$ es no negativa por la partición en rayos.
El coeficiente en la masa de $L$ es $1-q$ por el total y es no negativo por el camino de $L$ a $B$.
Así $0\le q\le1$.

Si $K=2$, cada rayo es unitario y $c_x\ge0$.
Para $K\ge3$, suponga que el coeficiente mínimo es $c_x=-u<0$, con $u$ entero positivo.
En cada una de las $K$ rectas por $x$ que tocan $L$, los demás exteriores suman al menos $u$ por la condición de los rayos.
Toda recta por $x$ disjunta de $L$ tiene por destino un exterior, pues ya se agotaron $B$ y los puntos de $L$.
Su coeficiente es al menos $-u$, pues se suman pasos no negativos al coeficiente de ese destino.
Quitando $x$ queda una suma no negativa.
Las rectas por $x$ particionan a los demás puntos al quitar $x$.
Por tanto
$$
                       q+u\ge Ku ,
$$
imposible para $q\le1$, $u\ge1$ y $K\ge3$.

La matriz de coeficientes de las formas exteriores sobre los $b_j$ es cuadrada de orden $d$ e invertible por la independencia de los unitarios exteriores.
Sus entradas son enteras no negativas y cada columna suma a lo sumo uno.
Es una matriz de permutación.
Se tiene $B=w_L$ y los espesores son los pesos exteriores en algún orden.

## 6. Recuperar los grupos de cada fila

Las igualdades de los caminos son ahora identidades entre vectores indicadores de subconjuntos de puntos.
En efecto, las masas de rectas y los pesos simples ya lo son, $B$ corresponde a $L$ y las duraciones son sumas de pesos exteriores consecutivos.
Al recorrer cada camino al revés, desde el destino a la fuente, se agregan unitarios no negativos.
Como la fuente es un indicador, también lo es cada etapa intermedia.
Así los huecos y sus sumas con el espesor se leen como subconjuntos, sin repeticiones al añadir el punto nuevo.
Esto da (3) en símbolos de subconjuntos, sin necesitar la unicidad de representación del total de Secciones impuras.

Para explicitar el paso restante, antes de la fila $j$ sean $P$ los puntos ya insertados, incluyendo $L$, y $v$ el punto de esa fila.
Por inducción los huecos anteriores solo han usado puntos anteriores a sus respectivas filas.
Para $p\in P$ cuente en (3) los conjuntos que contienen a $p,v$.
Cada hueco de esta fila que contiene a $p$ aporta uno por la flecha correspondiente.
Las filas posteriores no aportan nada neto por no insertar ni $p$ ni $v$.
La recta por $p,v$ cuenta una vez.
Una duración contiene ambos si y solo si su esquina está heredada en esta fila y su edad contiene a $p$.
Por tanto los huecos de la fila contienen a $p$ una vez más que las edades.
Multiplique por $a_p$ y sume en $P$.
Las masas de $P$ suman $M_j$ y las edades son de puntos de $P$.
La suma de huecos es $M_j$ más la de las edades por telescopaje en la fila.
Por positividad ningún hueco usa puntos fuera de $P$.

Repita la cuenta para cada conjunto no vacío $Y\subseteq P$ junto con $v$.
El número de huecos que contienen $Y$ es el número de rectas por $v$ que contienen $Y$ más el número de edades que contienen $Y$.
Las cuentas de superconjuntos, por resta desde los mayores, recuperan exactamente los grupos reales y las edades positivas.
La recíproca es [Secciones impuras](SECCIONES_IMPURAS.md), §3.
Para datos reales sirve la misma suma telescópica del §2 y (3).
Para los pesos enteros se aplica además el §2 porque todas las alturas son sumas de espesores enteros.
Esto termina la prueba. $\square$

## 7. Alcance y controles

El mínimo se alcanza, por ejemplo, en geometrías uniformes con el orden ordinario de inserción de puntos, dejando los dos primeros en la recta inicial.
Cada fila usa como grupos los pesos anteriores en el mismo orden.
Se conservan los cortes de la fila anterior, con los extremos incluidos en sus ventanas.
Hay pesos enteros que satisfacen (1), como potencias sucesivas de una base mayor que $m!(h+1)^m+1$.

El resultado admite un certificado con más alturas que el mínimo.
Aunque no exista una pila de secciones puras, en el mínimo se permiten esquinas heredadas.
El [programa](control_descenso_por_fracciones.py) y su [registro](descenso_por_fracciones.log) controlan los argumentos con datos finitos.
La [revisión](REVISION_DESCENSO_POR_FRACCIONES.md) incluye pruebas de recuento por clases y otro programa.
