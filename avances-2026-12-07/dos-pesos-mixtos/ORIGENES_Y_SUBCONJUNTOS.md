# Orígenes de las cajas y reparto de los subconjuntos generadores

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Tres afirmaciones

Llamamos M-partición de un ideal de orden a una partición en intervalos
cuyos extremos superiores son maximales del ideal. Si además hay un orden
de las cajas en que la unión de cada prefijo es un ideal de orden, usamos
el nombre M-descomposición ordenada. Véanse las definiciones y referencias
de [Siete cajas sin prefijos](SIETE_CAJAS_SIN_PREFIJOS.md).

**Resultados candidatos a mano.**

1. Toda M-partición de un ideal de orden puro en tres variables proviene
   de un árbol ternario de [Árboles y cajas](SECCION_ARBOL.md), §2.
   No se requieren prefijos.
2. Para el vector de una matroide de corrango tres, si la suma de los
   pesos admite una única representación en ellos, las etiquetas por
   subconjuntos del §5 de Árboles y cajas son necesarias. Cada nodo
   interno reparte su conjunto en tres colores. Todo conjunto generador
   del dual simplificado aparece con los tres colores en un único nodo.
   Ningún otro conjunto aparece así.
3. Para una simplificación fija se puede decidir si hay M-particiones
   para **todos** los pesos por un número finito de pruebas. Lo mismo
   vale si se piden prefijos. Basta un ensayo por cámara de comparaciones
   de sumas de subconjuntos. Damos una cota de pesos para esos ensayos.

El último criterio decide dos condiciones suficientes para Stanley.
No sabemos que alguna de ellas sea necesaria para la conjetura.

## 2. Recuperar el árbol sin prefijos

Trabajamos en exponentes enteros no negativos. Cada caja es
$[b,p)=\prod_i[b_i,p_i)$ con lados $t_i=p_i-b_i>0$. El extremo superior
como intervalo de monomios es $p-\mathbf1$. Su grado común es $n-3$,
luego $|p|=n$, donde las barras suman las coordenadas. Los orígenes $b$
son distintos por disjunción. Una única caja tiene origen cero.

Sea $G$ el ideal de orden, finito y no vacío, y sea $X^v$ el monomio
trivariado de exponente $v$. En
$$
  1-\prod_{i=1}^3(1-X_i)\sum_{v\in G} X^v
   =1-\sum_{[b,p)} X^b\prod_{i=1}^3(1-X_i^{t_i})                    \tag{1}
$$
el coeficiente de cada monomio de $G$ es cero. En efecto, el lado
izquierdo es el producto de los tres factores por la serie de los
ausentes. Ningún ausente divide un monomio de $G$.

Cada origen no nulo aporta un término negativo al lado derecho.
Para cancelarlo solo sirven los exponentes $b'+t_i'e_i$ de otra caja,
pues los demás términos positivos son los sitios de suma $n$ y la
constante. Elija una de esas ocurrencias. Exponentes de origen distintos
no pueden elegir la misma. Dibuje un enlace desde la otra caja, en su
posición $i$, hasta la caja de origen $b$. La suma del origen crece en
el enlace. Por tanto desde cada caja se vuelve siguiendo los padres a
la única de origen cero. Complete las posiciones libres con hojas de
origen $b'+t_i'e_i$. Queda el árbol buscado. No se afirma unicidad.

Ponga $M_v=n-|b_v|$ en todo vértice $v$. En un nodo interno $M_v$ es
la suma de sus lados. En una hoja es la suma de dos lados de su padre.
Tras cancelar los enlaces y la raíz en (1), igualar las variables a
$s$ y usar $H(s)=\sum_{v\in G}s^{|v|}$, resulta
$$
 1-(1-s)^3 H(s)=
 \sum_{f\text{ hoja}}s^{n-M_f}
 -\sum_{v\text{ interno},i}s^{n-t_{vi}} + T s^n ,                   \tag{2}
$$
donde $T$ cuenta las cajas. Cada maximal queda en una caja y tiene
que ser el extremo superior de esa caja, luego $T$ cuenta los maximales.

## 3. De lados enteros a subconjuntos

Sea $E$ el conjunto de $m$ puntos de una geometría simple de rango tres.
Se cuentan todas las rectas $L$, incluso las de dos puntos. Escriba
$f_p$ para el número de rectas que contienen $p$. Sean $a_p$ pesos
enteros positivos, $w(S)=\sum_{p\in S}a_p$ y $n=w(E)$. Se busca $H$
para el dual de la expansión por estos pesos. Por
[Diferencias](DIFERENCIAS.md), §2, o por el numerador de
[Árboles y cajas](SECCION_ARBOL.md), §§2 y 5, (2) exige, en símbolos
independientes por entero positivo,
$$
 \sum_{f\text{ hoja}}[M_f]-\sum_{v\text{ interno},i}[t_{vi}]
       = \sum_L [w(L)]-\sum_{p\in E}(f_p-1)[a_p].                   \tag{3}
$$
El número de cajas es $T=1-m+\sum_L(|L|-1)$.

**Cada lado es una suma de pesos, con posibles repeticiones.**
En efecto, si el lado no es un peso, en (3) se necesita al menos una
hoja de la misma masa. La hoja es suma de dos lados estrictamente
menores. La afirmación sigue por inducción en la longitud. Este paso
no requiere hipótesis aritméticas adicionales.

Supongamos ahora
$$
       k\in\mathbb Z_{\ge0}^E,\qquad \sum_p k_pa_p=n
                \quad\Longrightarrow\quad k_p=1\text{ para todo }p. \tag{4}
$$
En particular cada suma de subconjunto tiene representación única,
pues se puede sumar el complemento. Exprese los tres lados de la raíz
en pesos. Por (4) forman una partición de $E$. Al hijo $i$ le queda la
unión de las dos partes distintas de $i$. Repitiendo se obtiene una
etiqueta $S_v$ en cada vértice y tres partes no vacías $A_{vi}$ de
$S_v$ en cada nodo interno. En el hijo $i$ la etiqueta es
$S_v\setminus A_{vi}$. Cada coordenada del origen es la suma de las
partes excluidas en ese eje durante el camino. En el sitio se suma
además la parte correspondiente de la última caja. Las tres coordenadas
del sitio son así masas de una partición de $E$.

En (3) podemos ahora usar símbolos independientes por **subconjunto**,
pues sus masas son distintas. Se obtiene
$$
  \sum_f[S_f]-\sum_{v,i}[A_{vi}]
       =\sum_L[L]-\sum_{p\in E}(f_p-1)[\{p\}].                      \tag{5}
$$
En particular el balance deja de depender de los pesos. Queda por
comprobar el cierre por divisores y la disjunción cuando se cambian.

## 4. Reparto de los generadores

Para cualquier árbol etiquetado como en el §3, el balance (5) equivale a
la regla siguiente. Decimos que un nodo interno recibe $D\subseteq E$
si $D\subseteq S_v$ y $D$ corta las tres partes de $v$.

- Si $D$ tiene rango tres, lo recibe exactamente un nodo.
- Si $D$ tiene rango menor que tres, ninguno lo recibe.

En efecto, use una indeterminada $z_p$ por punto y ponga
$Y_S=\prod_{p\in S}(1+z_p)$. En el producto de cada nodo las partes
son disjuntas. Al sumar se cancelan los hijos internos y queda
$$
 \sum_v\prod_{i=1}^3(Y_{A_{vi}}-1)
       =Y_E-\sum_fY_{S_f}+\sum_{v,i}Y_{A_{vi}}-T .                 \tag{6}
$$
Por (5) esto es
$$
             Y_E-\sum_LY_L+\sum_p(f_p-1)Y_{\{p\}}-T .               \tag{7}
$$
El coeficiente de $\prod_{p\in D}z_p$ a la izquierda de (6) cuenta los
nodos que reciben $D$. En (7) se anula para el vacío por la fórmula de
$T$, para un punto por su número de rectas y para conjuntos de rango
dos porque determinan una única recta. Para los demás vale uno.
Recíprocamente, la regla da (6) igual a (7), usando en (7) el valor
$1-m+\sum_L(|L|-1)$ para el último término. Cambiar a las variables
$1+z_p$ es invertible. Comparar las constantes y los monomios no
constantes en esas variables da el número de nodos internos y (5).

Así las bases se reparten en familias formadas tomando un punto de cada
parte, sin que ninguna recta corte las tres partes de un nodo. La regla
incluye los conjuntos mayores. Por ejemplo, dos nodos distintos no
pueden tener la misma etiqueta $S_v$ porque ambos la recibirían.
Más aún, para dos nodos internos la intersección de sus etiquetas tiene
que evitar al menos una parte de alguno de los dos.

**Ensayo local en la raíz.** La raíz da una coloración con tres colores
no vacíos y ninguna recta tricolor. Su hijo que omite un color tiene
caja exactamente cuando la unión de los otros dos colores tiene rango
tres. En efecto, si no tiene ese rango no admite caja, y si lo tiene
solo ese hijo puede recibir la unión. La raíz no la recibe y todo
descendiente estricto de cualquier hijo omite al menos un punto más
que ese hijo. En las otras dos ramas falta un color de la unión.

## 5. Ensayos finitos y pesos con empates

Dentro del ortante positivo considere las cámaras abiertas obtenidas
por las comparaciones de todas las sumas de dos subconjuntos distintos.
Es decir, se retiran los hiperplanos $w(B)=w(C)$ con $B\ne C$ y se
toman las componentes conexas. Se comparan también subconjuntos que
se cortan, lo que equivale a cancelar primero la intersección.

Suponga que para un peso de la cámara con (4) existe una M-partición
del vector pedido. Tome el árbol y las etiquetas ya recuperadas.
Al cambiar los pesos por otros enteros positivos en la clausura de la
cámara, recalcule los orígenes y lados mediante las mismas etiquetas.
Cada extremo en cada eje sigue siendo una suma de subconjunto.
Las desigualdades débiles entre extremos se conservan, incluidos los
ceros. Los lados siguen positivos.

Para ver con detalle la conservación del ideal, en cada eje liste sin
repeticiones todos los extremos, incluido el cero. Parta el intervalo
desde cero hasta el último extremo en tramos semiabiertos consecutivos.
Los productos de tres tramos son celdas. Cada una está en una única
caja o en ninguna, y el conjunto de índices de las ocupadas es un ideal
de orden. En efecto todos los tramos tienen al menos un entero y la
unión de cajas lo es. Al cambiar los pesos, los tramos conservan su
orden y algunos pueden contraerse a longitud cero. Se eliminan esos
índices. Las celdas restantes conservan la caja que las ocupa, o siguen
vacías. Al restringir un ideal de índices al producto de las tres
sublistas se conserva el cierre hacia abajo en ese producto. Por tanto
las cajas siguen disjuntas y forman un ideal. El argumento vale también
para cada prefijo cuando se dispone de ellos.

Los sitios siguen teniendo suma igual al nuevo total. Por disjunción
dan maximales distintos, y (5) evaluada con los nuevos pesos da (3).
Luego (2) da la serie correcta. Esto demuestra la transferencia a la
clausura. Todo vector positivo está en la clausura de alguna cámara
porque se han retirado solo finitos hiperplanos.

**Cota de un punto de ensayo.** Numere los puntos de cero a $m-1$ y
ponga
$$
    D=\left\lceil(m-1)^{(m-1)/2}\right\rceil,\qquad B=m^2D+3 .
$$
Cada cámara contiene pesos con (4) y con
$$
                    a_i\le B^m mD+B^{m-1}.                          \tag{8}
$$
En efecto, el cono cerrado de la cámara es de dimensión $m$ y está en
el ortante no negativo. Corte por $\sum x_i=1$. Se obtiene un politopo
de dimensión $m-1$, acotado, con $m$ vértices afínmente independientes.
El rayo de cada vértice anula $m-1$ filas independientes de las
desigualdades homogéneas. Esas filas tienen entradas $0,1,-1$.
El vector de menores con signos da en cada rayo, eligiendo el signo
global, un vector entero no nulo con coordenadas entre cero y $D$
por la desigualdad de Hadamard.

Sume esos $m$ vectores para obtener $A$. Es interior porque no hay
hiperplano de apoyo que contenga los $m$ rayos independientes.
Así $1\le A_i\le mD$. Tome
$$
                      a_i=B^m A_i+B^i .
$$
El término añadido a cualquier suma de subconjunto es menor que $B^m$.
Los órdenes estrictos se conservan y $n/\min_i a_i<m^2D+1<B$.
En cualquier representación del total todos los coeficientes son
menores que $B$. Al reducir módulo $B^m$ se leen los $m$ dígitos, que
deben ser todos uno. Esto prueba (4) y (8).

Por tanto basta ensayar un punto de este tipo en cada cámara. Es un
procedimiento finito, incluso enumerando en cada ensayo todos los sitios
y orígenes posibles. También se pueden enumerar los árboles con $T$
nodos internos y sus particiones en tres partes, aplicar el §4 y ensayar
las celdas usando solo las comparaciones de la cámara. En este segundo
procedimiento no se construyen las cajas unidad por unidad. El argumento
no da una cota uniforme para el número de puntos de las geometrías que
hay que tratar.

## 6. El criterio de cámaras vale en cualquier corrango

Se puede prescindir del árbol para obtener el reparto y la transferencia.
Se recuperan los orígenes por medio de las fibras de cada eje.

**Teorema candidato a mano.** Sea $N$ una simplificación de rango
$q\ge1$, con $m$ puntos. Para decidir si el vector del dual de su
expansión admite un ideal puro con M-partición para todos los pesos
positivos enteros, basta un peso que cumpla (4) por cámara. Sirve la
cota (8) si $m\ge2$. Lo mismo vale si se piden prefijos.
Para un solo punto basta el peso uno.

El ideal se escribe en $q$ variables. En efecto, su cantidad de
variables usadas es $h_1$ si el grado final es positivo y cero en otro
caso. Es a lo sumo $q$, pues en el complejo del dual la cantidad de
vértices no supera $n$ y el rango es $n-q$. Se pueden agregar variables
con exponente siempre cero.

Sea $\mathcal G$ el conjunto de subconjuntos de puntos que generan $N$.
Su expansión tiene $n$ elementos individuales. Para cada subconjunto $U$
de elementos que la genera, el complemento es independiente en el dual,
y así se obtienen todos los independientes. La expansión de $N$ no tiene
lazos, así que el dual no tiene colazos. Por tanto el vector llega al
grado $n-q$ con coeficiente positivo, por la recurrencia
de eliminación y contracción. En efecto, en rango cero el vector es
uno. Un lazo se elimina sin cambiar el vector y un colazo se contrae
añadiendo un cero final. Para un elemento ordinario la serie es la de
la eliminación más $s$ por la de la contracción, al separar los
independientes que lo contienen. Esto da coeficientes no negativos
por inducción y positividad en el último grado si no hay colazos,
ya que la contracción en ese caso tampoco tiene colazos. Por definición del vector
del complejo de independencia,
$$
 H(s)=\sum_{U\text{ generador}}s^{n-|U|}(1-s)^{|U|-q}.
$$
Entonces
$$
 t^n(1-t^{-1})^q H(t^{-1})
    =\sum_{D\in\mathcal G}\prod_{p\in D}(t^{a_p}-1)
    =\sum_{\text{cajas }v}\prod_{i=1}^q(t^{t_{vi}}-1).             \tag{9}
$$
En la primera igualdad se agrupa por soporte usando
$\sum_{j=1}^a\binom aj(t-1)^j=t^a-1$. La segunda se obtiene de la
serie por cajas porque $|b_v|+\sum_i t_{vi}=n$.

Todo lado es una suma de pesos. Si no, considere el menor lado que
no lo sea. En el exponente correspondiente, el primer miembro con
productos en (9) da cero. En el segundo las sumas de dos o más lados
no pueden contribuir pues usarían solo lados menores. Cada aparición
del lado da el mismo signo $(-1)^{q-1}$, una contradicción.

Ahora fije una caja y un eje. Fije las otras coordenadas en el origen
de la caja. La intersección del ideal con esta fibra es un intervalo
de enteros desde cero, partido sin huecos por las cajas que corta.
Cada tramo tiene longitud igual al lado de su caja en ese eje.
Luego también la coordenada de origen es suma de pesos, admitiendo
la suma vacía.

Bajo (4), las $q$ coordenadas del origen y los $q$ lados se obtienen
por conjuntos disjuntos que reparten $E$, pues en total suman $n$.
Los $q$ conjuntos de los lados son no vacíos. Cada exponente de (9)
proviene de un subconjunto y se le puede asignar su propio símbolo.
Ponga en su lugar $Y_S$ como en el §4. Queda
$$
       \sum_{D\in\mathcal G}\prod_{p\in D}z_p
               =\sum_{\text{cajas }v}\prod_{i=1}^q(Y_{A_{vi}}-1).
$$
Por tanto, para cada caja se toman los subconjuntos de la unión de
las partes de sus lados que cortan todas esas partes. Se reparten así,
sin repeticiones, exactamente todos los generadores.
La recíproca es válida poniendo $z_p=t^{a_p}-1$. La identidad vale
para todos los pesos y el procedimiento por tramos del §5 conserva
el ideal para los de la clausura. Esto prueba el teorema.

Para $m=1$ la única caja es una cadena de longitud $a_1$. Para
$m\ge2$, al usar la cota (8) con $q$ arbitrario se mantiene la prueba
del §5 porque solo interviene el número de puntos. $\square$

**Consecuencia para la conjetura de Chari.** Para buscar una falla en
un corrango fijo y con un número fijo de puntos en el dual simplificado,
basta buscar entre pesos hasta (8) que cumplan (4). En efecto, quite
primero los colazos del original, que solo agregan ceros finales.
Si el ensayo de cada cámara tuviese una M-descomposición ordenada,
la obtendrían también todos los pesos positivos por transferencia.
No se obtiene una cota análoga para la conjetura de Stanley sin
demostrar que se puede pasar a particiones o encontrar otra forma de
transportar los ideales.

En particular, si se usa un certificado concreto de
[Coordenada libre](COORDENADA_LIBRE.md) que tiene una entrada no
representable, el ideal de ese certificado no admite una M-partición.
La exclusión se refiere al ideal, no a su sucesión.

## 7. Comprobaciones auxiliares

El [programa](control_origenes_y_subconjuntos.py) con aserciones activas
produce el [registro](origenes_y_subconjuntos.log).

En cuatro puntos se usan el uniforme y las cuatro opciones de terna
colineal. Para cada división de la raíz admisible por colores se usan
los hijos que determina el §4, con todas las permutaciones de sus tres
lados. Se comprueba el reparto. Entre pesos crecientes de uno a 16 se
obtienen 14 órdenes estrictos de sumas. Se ensaya un representante de
cada uno. Para cada árbol que da una partición se recuperan los enlaces
del §2 y se ensaya también el peso común uno, aunque no siempre pertenezca
a la clausura de la cámara.

Para el uniforme de rango $q$ sobre $q+1$ puntos se ensaya una familia
de $q$ cajas desde $q=2$ hasta $q=8$. El programa comprueba la regla
de generadores, los prefijos y dos evaluaciones de (9) en cada prueba.
Ningún paso de la demostración depende de estos ensayos.
