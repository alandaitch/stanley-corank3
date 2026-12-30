# Alturas por paridad sin exigir una partición en cajas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Ceros del polinomio de los generadores

Sea $N$ simple de rango $q\ge1$ con conjunto $E$ de $m$ puntos.
Sea $K$ el máximo cardinal de un hiperplano, es decir, el tamaño
máximo de un conjunto que no genera. Definimos
$$
                P_N(Y)=\sum_{D:\ r(D)=q}\prod_{p\in D}(Y_p-1).
$$
Para $v\in\mathbb Q^E$ escriba $\exp v=(\exp v_p)_{p\in E}$.

**Teorema candidato a mano.** Sea $V$ un subespacio racional de
$\mathbb Q^E$ tal que $P_N(\exp v)=0$ para todo $v\in V$.
Se tiene $\dim V\le K$. La igualdad se da exactamente para los
subespacios coordenados $\mathbb Q^F$ de los hiperplanos $F$ con
$|F|=K$. Se entiende $\mathbb Q^F$ dentro de $\mathbb Q^E$ con ceros
fuera de $F$.

Por ejemplo, se puede anular el polinomio poniendo $Y_p=1$ fuera
de un hiperplano y dejando libres las demás coordenadas.
El teorema dice que ningún sistema de igualdades entre monomios
consigue más parámetros independientes al anularlo, y caracteriza
los casos de dimensión máxima que pasan por $Y=(1,\ldots,1)$.

**Prueba.** Escriba $P_N(Y)=\sum_{D\subseteq E}\mu_D Y^D$ con
$Y^D=\prod_{p\in D}Y_p$. Para cada clase de indicadores que inducen
la misma forma sobre $V$ se tiene
$$
                          \sum_{D\text{ en la clase}}\mu_D=0.        \tag{1}
$$
En efecto, tome una dirección racional de $V$ en la que las formas
distintas tomen valores distintos. Basta evitar finitos subespacios
propios. Al aplicar la hipótesis en sus múltiplos enteros no negativos
se tiene un sistema de Vandermonde con bases positivas distintas,
que da (1). Esto también vale en dimensión cero con una sola clase.

Ponga $\Lambda=V\cap\mathbb Z^E$ y $d=\dim V$. La reducción módulo dos
de $\Lambda$ tiene dimensión $d$. En efecto $\Lambda$ tiene rango $d$
por eliminación de denominadores y es saturado. Si todas las
coordenadas de un elemento son pares, su mitad sigue en $\Lambda$.
Así la reducción induce una inyección desde
$\Lambda/2\Lambda\simeq\mathbb F_2^d$.

Para $u\in\Lambda$ sea $S$ el soporte de su reducción módulo dos.
Por (1) se puede cambiar de signo en $S$ manteniendo la anulación.
Más precisamente, para todo $v\in V$ y todo $t$ real,
$$
                   P_N\big(((-1)^{u_p}\exp(t v_p))_p\big)=0.       \tag{2}
$$
En cada clase de (1) coinciden tanto la suma de los $u_p$ como la de
los $v_p$. En $t=0$ la expresión se reduce a la suma de $(-2)^{|D|}$
sobre los generadores contenidos en $S$. Si $S$ generara, sería
$(-2)^q T_{N|S}(1,-1)\ne0$ por
[Impares en cualquier rango](IMPARES_EN_CUALQUIER_RANGO.md), §2.
Luego $S$ no genera.

Elija $F$ de tamaño $d$ tal que la proyección de la reducción módulo
dos sobre $F$ sea biyectiva. El vector con todos unos en $F$ se levanta
a un soporte que no genera. Por tanto $d\le K$.

### La derivada en un hiperplano

Suponga $d=K$. Si un soporte $S$ como arriba tiene tamaño $K$,
es un hiperplano. Derive (2) en cero. Solo pueden contribuir
generadores con un único punto $p$ fuera de $S$. Los demás factores
deben venir de un conjunto que genere $S$, y cualquier generador de
$S$ junto con cualquier $p\notin S$ sirve. Se obtiene
$$
       (-2)^{q-1}T_{N|S}(1,-1)\sum_{p\notin S}v_p=0.
$$
El primer factor con el valor de Tutte es no nulo, aun para el
hiperplano vacío de rango cero. Por tanto
$$
               \sum_{p\notin S}v_p=0\qquad(v\in V).                 \tag{3}
$$

El soporte del levantamiento de todos los unos en $F$ es exactamente
$F$. Cada coordenada exterior, como forma binaria de las coordenadas
en $F$, tiene por tanto un número par de términos. Si alguna depende
de $i\in F$, al apagar únicamente el bit $i$ en $F$ se enciende esa
coordenada exterior, digamos $p$. No se puede encender otra pues
el nuevo soporte no supera $K$. Así $(F\setminus\{i\})\cup\{p\}$
también es un hiperplano de tamaño $K$ alcanzado por (2).
Por (3) para los dos hiperplanos, $v_i=v_p$ para todo $v\in V$.
Esto contradice la paridad opuesta en un levantamiento de todos los
unos en $F$. Luego fuera de $F$ la reducción es idénticamente cero.

### De la paridad a las formas racionales

Si dos indicadores coinciden como formas en $V$, se evalúan igual
módulo dos sobre todos los elementos de $\Lambda$. Puesto que la
reducción recorre exactamente $\mathbb F_2^F$, los dos subconjuntos
tienen la misma intersección con $F$. Por eso siguen coincidiendo
como formas al pasar de $V$ a $V+\mathbb Q^F$. La suma nula por clase
en (1) demuestra que $P_N$ se sigue anulando tras exponenciar este
espacio mayor. Por la cota de dimensión ya probada,
$V=\mathbb Q^F$. La recíproca se sigue de la definición de $P_N$.
$\square$

## 2. Alturas de sitios sin ninguna condición aritmética

Asigne al punto $p$ un peso real positivo $a_p$ y sea $n$ su suma.
Considere $h$ sitios positivos en $q$ ejes, todos de suma $n$. Para
un subconjunto no vacío $I$ de sitios, sea $b_{Ij}$ el mínimo de sus
coordenadas en el eje $j$. Exija la identidad
$$
 P_N((X^{a_p})_p)=
 \sum_{\emptyset\ne I\subseteq[h]}(-1)^{|I|+1}
          X^n\prod_{j=1}^q(1-X^{-b_{Ij}}).                          \tag{4}
$$
Los símbolos $X^\alpha$ se multiplican sumando exponentes.
La igualdad puede interpretarse también como igualdad de funciones
en $X>0$, por independencia de las potencias con exponentes distintos.
Para pesos enteros y un certificado de Stanley del dual de la expansión,
los maximales con sus exponentes aumentados en uno dan estos sitios.
En efecto el lado derecho se obtiene por inclusión y exclusión de las
cajas de divisores, y el izquierdo por el recuento por soportes de
[Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), (9).
No se usan intervalos disjuntos ni un orden de inserción.

Fije un eje y denote por $z_1,\ldots,z_d$ sus alturas distintas.
Ponga $Z=\operatorname{span}_{\mathbb Q}\{z_1,\ldots,z_d\}$
y $A=\operatorname{span}_{\mathbb Q}\{a_p:p\in E\}$ como subespacios
de los reales.

**Corolario candidato.**
$$
                \dim A-\dim(A\cap Z)\le K.                           \tag{5}
$$
Si se da la igualdad, para algún hiperplano $F$ de tamaño $K$ se
cumple $a_p\in Z$ para todo $p\notin F$ y los $K$ pesos de $F$ son
independientes en el cociente por $Z$. En particular si los pesos son
racionalmente independientes hay al menos $m-K$ alturas en **cada**
eje. Si se alcanza ese mínimo, sus alturas forman una base racional
del espacio de los pesos exteriores a un hiperplano máximo.

**Prueba.** Pase en (4) a exponentes en el grupo aditivo
$(A+Z)/Z$. En el desarrollo del segundo miembro se agrupan primero
los términos que tienen el mismo exponente real, o bien se toma como
grupo inicial el generado por todos los exponentes de (4) antes de
dividir por $Z$. En cada sumando con $I$ fijo se anula el factor del
eje elegido. Así, en cada clase de subconjuntos de la misma masa
módulo $Z$, los coeficientes $\mu_D$ suman cero.

Para cada funcional racional $\phi:(A+Z)/Z\longrightarrow\mathbb Q$
forme el vector $v_p=\phi(a_p+Z)$. Estos vectores forman un subespacio
de dimensión $\dim A-\dim(A\cap Z)$, pues los pesos generan el cociente.
Los exponentes iguales en el cociente se evalúan igual en todo $v$.
Se aplica el §1 y, en caso de igualdad, se obtiene el subespacio
coordenado de $F$. Esto da todas las conclusiones. $\square$

Con pesos enteros se tiene además un criterio directo. Si todas las
alturas de un eje son enteros pares y los sitios son enteros, los
puntos de peso impar no generan $N$. Basta $X=-1$ en (4). Más
generalmente se puede usar cualquier homomorfismo al grupo de dos
elementos que anule las alturas del eje y esté definido en el grupo
generado por esas alturas y los pesos. En efecto el mismo argumento
de clases del párrafo anterior vale con el subgrupo aditivo entero
generado por las alturas en lugar de $Z$.

## 3. Una cota finita para pesos enteros separados

Sea
$$
              U=(h+1)^q,\qquad C=m!\,U^m.
$$
Suponga que $u\cdot a\ne0$ para todo vector entero $u\ne0$ con
$\|u\|_\infty\le C$. Esto permite relaciones más largas.
En cada eje se tiene $d\ge m-K$. Si $d=m-K$, para algún hiperplano
$F$ de tamaño $K$ las alturas son una transformación lineal racional
invertible de los pesos exteriores a $F$. Aquí la afirmación de
invertibilidad es entre los vectores de datos, no una afirmación de
independencia racional de números enteros.

**Prueba.** En cada sumando de la derecha de (4) empareje los términos
al elegir o no la altura del eje fijado. Cada par da una arista entre
dos exponentes reales separados por una altura $z_j$. La suma de los
coeficientes es cero en cada componente del grafo. Todos los vértices
son de la forma $n$ menos una suma en que por cada eje se elige cero
o la altura de algún sitio. Por tanto hay a lo sumo $U$ vértices.

Agregue como vértices aislados los exponentes de la izquierda que no
aparecen en la derecha. Por (4), en cada componente la suma de los
$\mu_D$ también es cero, incluyendo los empates de masas.
Para cada par de subconjuntos $D,D'$ con exponentes en una misma
componente use un camino simple entre esos exponentes, vacío en caso
de igualdad. Se obtiene una fila del sistema
$$
           B a = R z,\qquad
           B_{D,D'}=\mathbf1_D-\mathbf1_{D'},\qquad
           |R_{ij}|\le U.                                           \tag{6}
$$
Los coeficientes de $R$ cuentan los pasos con sus signos.
El espacio racional $\ker B$ satisface la hipótesis del §1, pues los
exponentes de cada componente coinciden en toda dirección del núcleo.
Luego $\operatorname{rg} B\ge m-K$.

Si $d>m-K$ ya está. En otro caso elija $k$ filas independientes
maximales de $R$ y $k$ columnas que den un menor no nulo.
Para cualquier otra fila la relación de dependencia que se obtiene
por cofactores usa a lo sumo $k+1$ filas, con coeficientes de módulo
a lo sumo $k!U^k$. La misma combinación de filas de $B$ se anula,
pues por (6) anula a $a$ y sus entradas tienen módulo a lo sumo
$(k+1)!U^k\le C$. Aquí $q\ge2$ da $K\ge1$. Para $q=1$ hay un solo
punto y cada sitio tiene única coordenada $n$, así que se cumple el
resultado directamente. Se acepta también $k=0$ usando el menor vacío.

De aquí $\operatorname{rg} B\le\operatorname{rg} R\le d$, y las tres
cantidades son $m-K$. Por el caso de igualdad del §1,
$\ker B=\mathbb Q^F$ para algún hiperplano máximo. Las columnas de
$B$ en $F$ son nulas y las demás dan rango completo. Como las
relaciones entre filas de $R$ y $B$ son las mismas, en (6) basta
usar $m-K$ filas independientes de $R$. Ambas matrices cuadradas,
tras omitir en $B$ las columnas de $F$, son invertibles. $\square$

En rango tres [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md)
da una cota de separación menor y recupera también el orden de inserción
cuando hay igualdad. Aquí la cota vale en todo rango. No se afirma que
la transformación racional obtenida determine tal orden.

## 4. Comprobaciones auxiliares

El [programa](control_alturas_por_paridad.py) comprueba el caso de
igualdad del §1 en cinco ejemplos. Usa los uniformes de cinco puntos
y rangos dos a cuatro y dos geometrías de rango tres sobre seis puntos.
Una tiene tres ternas largas y la otra una recta de cinco puntos.
Para cada una elige todas las proyecciones a $K$ coordenadas y expresa
las restantes mediante formas de coeficientes en $\{-1,0,1\}$.
Prueba (1) en 410 103 presentaciones y encuentra solo los 29 subespacios
coordenados correspondientes a hiperplanos máximos.

También evalúa (4) por inclusión y exclusión en siete uniformes de rango
$q$ sobre $q+1$ puntos para $2\le q\le8$. Toma potencias sucesivas de
$C+2$ desde la potencia cero, con $h=q$. Cada sitio se obtiene reuniendo
dos pesos consecutivos en una coordenada y dejando los demás en orden.
El primer eje tiene exactamente dos alturas. Los ejemplos satisfacen la
separación del §3 por el desarrollo en base $C+2$.
El [registro](alturas_por_paridad.log) se reproduce con Python 3.12
y las aserciones activas. Los controles no son parte de la prueba.
