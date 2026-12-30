# Rango cuatro sin torsión en la cota de alturas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Puntos libres y etiquetas en un grupo

Sea $N$ simple de rango $q$, con conjunto de puntos $E$. Escriba
$$
          P_N(Y)=\sum_{D:\ r(D)=q}\prod_{x\in D}(Y_x-1).
$$
Sea $G$ un grupo abeliano aditivo cualquiera. Usamos el anillo de grupo
sobre los enteros con símbolos $X^g$, de modo que $X^0=1$.
Sea $F\subseteq E$ un conjunto de puntos libres. Deje $Y_f$ como
indeterminadas independientes para $f\in F$ y sustituya $Y_x=X^{g_x}$
para $x\notin F$. Llamamos $S$ al conjunto de puntos fuera de $F$
con $g_x\ne0$.

**Teorema candidato a mano.** Si $P_N$ se anula después de esta
sustitución, se cumplen las siguientes condiciones.

1. Cuando $q\le2$, el conjunto $F\cup S$ no genera.
2. Cuando $q=3$, vale lo mismo si $F$ es no vacío o si $G$ no
   contiene un subgrupo de Klein.
3. Cuando $q=4$, vale lo mismo si $|F|\ge2$, o si $|F|\ge1$ y
   $G$ no contiene un subgrupo de Klein.

En estos casos basta también esa condición para la anulación, por
la definición de $P_N$. Si $F$ es un hiperplano, se deduce $S=\emptyset$.
Esto vale sin pedir que el hiperplano tenga muchos puntos.

La restricción de dos puntos en el tercer caso se usa para grupos
arbitrarios. El §3 trata un solo punto libre.

## 2. Demostración

Suponga que $F\cup S$ genera. Restrinja a ese conjunto, lo que no
cambia el polinomio evaluado. Elija $J\subseteq F$ de modo que una
base de $S$ junto con $J$ forme una base total. Tome el coeficiente
de $\prod_{f\in J}(Y_f-1)$, sin los demás factores libres, en las
variables $Y_f-1$. Es el polinomio de la restricción a $S$. En efecto,
para cada $D\subseteq S$ se tiene $r(J\cup D)=|J|+r(D)$ por la
elección de $J$. Así debería anularse $P_{N|S}$.

Para una restricción simple de rango a lo sumo tres con todas las
etiquetas no nulas, calculamos el coeficiente en el neutro.

- En rango cero se obtiene uno. En rango uno se obtiene $X^g-1$.
- En rango dos con $v$ puntos se obtiene
  $X^{g(S)}-\sum_{x\in S} X^{g_x}+v-1$, donde $g(S)$ suma las
  etiquetas. El coeficiente en el neutro es positivo.
- En rango tres se usa el cálculo de
  [Elección de un lado](ELECCION_DE_UN_LADO.md), §2, sin necesidad
  de un reparto. El coeficiente en el neutro es
$$
                    -T-z+[g(S)=0],\qquad
              T=1-|S|+\sum_L(|L|-1),
$$
  donde $z$ cuenta las rectas de suma nula. Es no positivo y solo
  puede ser cero si los tres puntos de una base forman toda la
  restricción, sus etiquetas suman cero y ninguna pareja suma cero.
  En efecto, $T\ge |S|-2$, empezando con una base y agregando los
  demás puntos, cada uno en al menos dos rectas con los anteriores.

En esta última excepción, el polinomio en el anillo de grupo es
$\sum_{x\in S}(X^{g_x}-X^{-g_x})$. Para
que se anule, la multilista de etiquetas debe ser invariante por
negación. Ningún par de posiciones puede llevar etiquetas opuestas.
Por tanto cada etiqueta tiene orden dos y las tres son distintas.
Como suman cero, forman la parte no nula de un subgrupo de Klein.

**La contracción de un punto libre.** Si $f\in F$, el coeficiente
de $Y_f-1$ como polinomio en esa variable es el polinomio de la
contracción $N/f$ con las sustituciones restantes. También se anula.
En cada clase paralela de la contracción reemplace los valores $Y$
por su producto. En efecto, sumar sobre las elecciones no vacías
de la clase da ese producto menos uno. Así se pasa a una simplificación.
Cuando una clase contiene alguna variable libre el producto se trata
como variable libre. Esta sustitución es inyectiva porque los grupos
de variables son disjuntos y los factores $X^g$ son invertibles.
Para las otras clases, sus etiquetas son las sumas en el grupo.

Si $q=3$ y queda el caso de Klein, $S$ es una base de tres puntos
y $F$ no es vacío. Contraiga cualquier $f\in F$. Ninguna clase
contiene los tres puntos, que ya tenían rango tres. En las clases
no libres, un punto de $S$ o dos dan suma no nula. En consecuencia
los puntos libres y los de suma no nula generan la contracción.
Esto contradice el cálculo en rango dos.

**Rango cuatro con dos o más puntos libres.** Ya se resolvió
$r(S)\le2$. Si $r(S)=3$, contraiga un $f\in F$ ajeno a la clausura de
$S$. La restricción a $S$ sigue siendo simple de rango tres, así que
cada clase que la toca es libre o de suma no nula. Además queda al
menos un punto libre. Se contradice el resultado de rango tres.

Suponga ahora $r(S)=4$. Para cada $f\in F$ la simplificación de $N/f$
tiene rango tres y conserva algún punto libre. Por lo demostrado, sus
puntos libres y los de suma no nula no generan. Por tanto para cada
$f$ existe un hiperplano de $N$ que contiene a $F$ y que contiene a
todas las clases con suma no nula en la contracción.

Para $f\in F$ volvamos a la restricción a $S$, poniendo todas las
variables libres restantes en uno después de contraer $f$. Obtenemos
$$
   0=P_{(N/f)|S}-P_{N|S}
    =\sum_{H}P_{N|H},                                               \tag{1}
$$
donde $H$ recorre los hiperplanos de $N|S$ que no tienen a $f$ en su
clausura en $N$. En efecto, al contraer aparecen como generadores
adicionales precisamente los subconjuntos de $S$ de rango tres cuya
clausura evita a $f$. Se agrupan por la clausura en $S$.

Cada sumando tiene coeficiente no positivo en el neutro por el cálculo
de rango tres. Luego **cada** uno de esos hiperplanos tiene exactamente
tres puntos y sus etiquetas suman cero.

Elija $e,f$ distintos en $F$. Para la contracción por $e$, sea $W$
el hiperplano que contiene a $F$ y a las clases de suma no nula.
Tome $x\in S\setminus W$. La recta $ex$ encuentra a $S$ en una clase
de suma cero y tiene fuera de $e$ al menos dos puntos de $S$. No
contiene a $f$, pues $ef\subseteq W$. Dos de sus puntos de $S$ forman
con $f$ un conjunto independiente que se puede extender a una base
con un punto de $S$. Así la clase completa queda en un hiperplano $H$
del tipo de (1) para $f$. Este hiperplano debe tener tres puntos,
dos de la clase y el tercero fuera de ella. Las etiquetas de esos dos
ya suman cero, así que la tercera debería ser nula. Contradicción.

## 3. Un único punto libre en rango cuatro

Si $G$ no contiene un subgrupo de Klein, ya vimos que debe cumplirse
$r(S)=4$. Para el único $f\in F$ vuelva a usar (1). Toda base de
$(N/f)|S$ es una terna de rango tres en $N$ que genera uno de los
$H$ de (1). Como $|H|=3$, esa terna es $H$. Recíprocamente cada $H$
es una base de la contracción restringida.

En dos bases que difieren por un cambio de punto, los puntos
intercambiados llevan la misma etiqueta porque las dos ternas suman
cero. Por intercambio de bases se pasa de una base a otra mediante
esos cambios. Así todos los sumandos de (1) son el mismo producto de
tres factores. El producto no es cero por el cálculo de rango tres
sin subgrupo de Klein. Como el anillo de grupo sobre los enteros no
tiene torsión aditiva, su suma tampoco puede anularse. $\square$

**Ejemplo de la excepción.** En dimensión cuatro tome una base
$f,e_1,e_2,e_3$ y los siete vectores
$f,e_i,e_i+f$ para $1\le i\le3$, sobre los racionales. Deje libre
a $f$. Etiquete cada pareja $e_i,e_i+f$ con un mismo elemento no
nulo del grupo de Klein, uno distinto para cada pareja. En la
contracción las tres clases tienen suma cero. Cada base de la
contracción toma un punto por pareja y ya es cerrada en $S$. Los
ocho sumandos de la derecha de (1) se anulan por separado. Así se
anula $P_N$ como polinomio en la variable libre, aunque $S$ genera.

## 4. Dos consecuencias integrales

**Lados.** Para una simplificación de rango cuatro use un reparto
de los generadores en filas de cuatro lados, como en
[Impares en cualquier rango](IMPARES_EN_CUALQUIER_RANGO.md), §1.
Escoja un lado en cada fila. Suponga que todos los escogidos evitan
un hiperplano $F$. Sus indicadores generan sobre los enteros todo
el retículo coordenado exterior a $F$.

En efecto, tome el cociente del retículo exterior por el subgrupo
generado y asigne a cada punto exterior la clase de su vector unitario.
Por [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), §6,
$P_N$ es la suma sobre las filas de los productos de los cuatro
factores $\prod_{x\in A}Y_x-1$, uno por lado $A$. El factor escogido
se anula, con $F$ libre. El teorema obliga a que cada clase exterior
sea cero. En particular, en el mínimo de alturas de una M-partición
bajo las hipótesis de Impares, §4, la matriz de indicadores distintos
sobre el exterior tiene determinante $1$ o $-1$. En efecto genera el
mismo retículo que los lados de su eje, por el argumento de las fibras
de ese apartado.

**Alturas sin M-partición.** En corrango cuatro y bajo cualquiera de
las dos hipótesis de separación de [Alturas por paridad](ALTURAS_POR_PARIDAD.md),
§§2–3, suponga que un eje tiene el mínimo de $m-K$ alturas, donde
$m=|E|$ y $K$ es el tamaño máximo de un hiperplano. Los pesos exteriores
al hiperplano recuperado son combinaciones **enteras** de esas alturas.

Recordemos el paso formal de la [revisión de Alturas](REVISION_ALTURAS_POR_PARIDAD.md),
§2. Use las alturas como base formal. Cuando los pesos son racionalmente
independientes, las alturas generan el espacio racional exterior y son
una base de él. Considere las clases de los vectores de los pesos
exteriores módulo el retículo de esa base. En la identidad por mínimos
de Alturas, (4), cada producto se anula al pasar al grupo de exponentes
módulo el retículo de alturas, por su factor en el eje elegido.
Las clases de los exponentes del miembro matroidal se distinguen
entonces por la intersección del subconjunto con $F$ y por la clase
de la suma exterior. En efecto, los pesos en $F$ siguen siendo libres.

Para la separación entera finita, en el sistema formal (6) de Alturas
las filas de $B$ son nulas en $F$ y las diferencias de dos sumas
exteriores de la misma componente son combinaciones enteras de las
alturas, dadas por las filas de $R$. La suma de coeficientes en cada
componente es cero. Por tanto sigue siendo cero al reunir por
intersección con $F$ y por clase exterior en la base formal.

En ambos casos $P_N$ se anula en el anillo de grupo con $F$ libre.
Por el teorema cada clase exterior es cero, como se pedía.
La conclusión expresa los pesos en alturas. No demuestra que los
espesores sean una permutación de los pesos exteriores.

## 5. Control auxiliar

El [programa](control_rango_cuatro_sin_torsion.py) expande el
polinomio por subconjuntos generadores y agrupa por los puntos
libres y la suma de las etiquetas. Prueba los uniformes de rangos
dos, tres y cuatro con cinco, seis y seis puntos, respectivamente,
el plano de Fano, el ejemplo del §3 y el plano de Fano con un colazo.
Usa los grupos cíclicos de órdenes dos, tres y cinco y el de Klein,
omitiendo el orden cinco para siete puntos y los órdenes cuatro y
cinco para ocho. Recorre todas las asignaciones con el número de
puntos libres admitido en el teorema, incluidas las etiquetas cero.
El [registro](rango_cuatro_sin_torsion.log) da 310 543 asignaciones,
26 956 anulaciones y una verificación aparte del ejemplo. Se reproduce
con Python 3 y las aserciones activas. El control no interviene en la
prueba.
