# Siete cajas sin prefijos, incluso al cambiar de ideal

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Separación numérica

**Teorema candidato a mano.** Hay una O-sucesión pura con primer término
de grado uno igual a tres y último término igual a siete que cumple lo
siguiente.

1. Es la sucesión por grados de un ideal de orden puro M-particionable.
2. No es la sucesión por grados de ningún ideal de orden puro M-shellable.

El ejemplo no es un vector $h$ de matroide. Esto se comprueba en el §6.
No es un contraejemplo a la conjetura de Stanley ni a la de Chari.

Usamos las definiciones 5.3 y 5.4 y la conjetura 5.5 de
[Merino, *The Chip Firing Game and Matroid Complexes*](https://dmtcs.episciences.org/articles/2278/download).
Un intervalo de monomios entre dos monomios comparables es una caja.
Una M-partición reparte el ideal de orden en intervalos con extremo
superior maximal. Una M-descomposición ordenada (*M-shelling*) pide además
que la unión de cada prefijo de intervalos sea un ideal de orden.
Merino da un ejemplo de multicomplejo donde las condiciones se distinguen.
Aquí se excluye la segunda para **todos** los multicomplejos con la misma
sucesión. El problema del orden aparece también en
[Árboles ternarios, identidad de incidencia y cajas](SECCION_ARBOL.md).

Trabajamos en exponentes. Una caja $[b,p)$ usa $b_i\le x_i<p_i$ en los
tres ejes. El sitio $p$ representa al maximal de exponentes $p-\mathbf1$.
Todas las sumas de los sitios serán $n$ y el grado final será $n-3$.

## 2. La familia y su partición

Se numeran los ejes $0,1,2$. Para cada $i$ escriba $j=i+1$, $h=i+2$
módulo tres. Tomamos doce enteros en el siguiente orden. La tabla indica
sus valores de referencia.

| Parámetros | Índice 0 | Índice 1 | Índice 2 |
|---|---:|---:|---:|
| $c$ | 80 | 240 | 50 |
| $g$ | 100 | 30 | 40 |
| $k$ | 20 | 10 | 10 |
| $d$ | 20 | 20 | 33 |

Para un entero $B\ge1000$ ponga $M=B^{12}$. Al valor de referencia $v$
en la posición $r$ de la tabla, leída por filas desde $r=0$, le corresponde
el entero $vM+B^r$. En comparaciones de tamaños usaremos como unidad $M$.
En particular cada parámetro dividido por $M$ difiere de su valor de
referencia en a lo sumo $1/1000$. Para igualdades cortas podemos tratar
los doce parámetros como indeterminadas. Si una combinación entera nula
tiene todos sus coeficientes de valor absoluto menor que $B$, reducir
módulo $B$ y dividir sucesivamente por $B$ da todos los coeficientes nulos.

Ponga
$$
 n=c_0+c_1+c_2,\quad
 a_i=g_i+k_i,\quad l_i=c_j-a_i,\quad
 w_i=c_h+k_i,\quad s_i=c_h-d_i .
$$
La primera caja tiene origen cero y lados $(c_0,c_1,c_2)$.
Se agregan simultáneamente dos cajas por eje. En cada fila las coordenadas
se leen en orden $i,j,h$.

| Caja | Origen | Lados | Sitio |
|---|---|---|---|
| $P_i$ | $(c_i,0,0)$ | $(g_i,l_i,w_i)$ | $(c_i+g_i,l_i,c_h+k_i)$ |
| $Q_i$ | $(c_i,l_i,0)$ | $(d_i,a_i,s_i)$ | $(c_i+d_i,c_j,c_h-d_i)$ |

Todas las longitudes son positivas. Las tres coordenadas de cada sitio
suman $n$. Para cada $i$, las dos cajas tienen coordenada $i$ al menos
$c_i$ y coordenada $j$ menor que $c_j$. Esto separa las tres parejas
cíclicamente y las separa de la central. Dentro de cada pareja separa el
corte $l_i$.

Basta examinar los vecinos inferiores de las caras inferiores de cada
caja que no están en los planos coordenados. En $Q_i$ lo que baja por
$i$ cae en la central y lo que baja por $j$ cae en $P_i$ por $d_i\le g_i$.
En $P_i$ solo hay que bajar por $i$. Hasta coordenada $h$ menor que $c_h$
se cae en la central. Para $c_h\le x_h<c_h+k_i$ se cae en $P_h$ si
$c_i-1<l_h$, y en $Q_h$ en otro caso. En efecto
$$
                 k_i\le d_h\le g_h,\qquad l_i\le c_j-d_h .
$$
Estas desigualdades se leen en la tabla. Así la unión es un ideal de orden.
Tiene los siete maximales indicados y contiene las tres variables.

## 3. Recuperar los lados a partir de los grados

Sea $H(t)$ la serie de la unión. Cada caja con lados $e,f,g$ aporta a
$-(1-t)^3H(t)$, tras invertir los exponentes respecto de $n$, el polinomio
$$
          t^{e+f}+t^{e+g}+t^{f+g}-t^e-t^f-t^g-t^{e+f+g}+1 .
$$
Aquí invertir significa reemplazar $t^b$ por $t^{n-b}$. Para nuestras siete
cajas el resultado total es
$$
  7-t^n+\sum_{p\in\mathcal P}t^p-\sum_{r\in\mathcal R}t^r ,               \tag{1}
$$
con las siguientes listas sobre los tres índices $i$.
$$
\begin{aligned}
 \mathcal P &: \quad l_i+w_i,\quad l_i+g_i,\quad a_i+d_i,\quad a_i+s_i,\\
 \mathcal R &: \quad g_i,\ l_i,\ w_i,\ d_i,\ a_i,\ s_i .
\end{aligned}
$$
En efecto las sumas de dos lados de la central cancelan los totales de
$P_i$. La suma $w_i+g_i$ cancela el total de $Q_i$, y $d_i+s_i$ cancela
$c_h$. Los 30 valores de las listas son distintos por sus coeficientes
en los doce parámetros.

**Las sumas que se pueden formar.** Ningún elemento de $\mathcal R$ es
suma de dos o más elementos de $\mathcal R$. Cada elemento de
$\mathcal P$ tiene como única expresión en sumandos de $\mathcal R$ la
pareja indicada, salvo orden. Se permiten repeticiones en este ensayo.

En efecto, todo sumando es mayor que $9M$ y los objetivos son menores
que $300M$. Con menos de 34 términos la comparación formal es válida.
Asigne grado auxiliar dos a cada $c_i$, uno a $g_i,d_i$ y cero a $k_i$.
En $\mathcal R$ solo $w_i$ tiene grado dos, los restantes tienen grado uno.
El coeficiente de $k_i$ menos el de $g_i$ es positivo solo en $w_i$.
Esto obliga a usar $w_i$ para formar tanto $w_i$ como $l_i+w_i$, y da
la afirmación para ellos. Los demás objetivos de $\mathcal P$ tienen
grado dos. El coeficiente negativo de $k_i$ obliga a usar $l_i$ en
$l_i+g_i$. El signo del coeficiente de $d_i$ obliga a usar $d_i$ en
$a_i+d_i$ y $s_i$ en $a_i+s_i$. El sumando que falta queda determinado.

## 4. Rigidez de una posible M-descomposición ordenada

Suponga que algún ideal puro con esta misma serie admite una partición
por intervalos cuyos prefijos son ideales. Debe usar tres variables pues
hay tres monomios de grado uno. Sus siete maximales tienen grado $n-3$.
Toda caja de la partición contiene un solo maximal y todo maximal debe
ser extremo superior de la caja que lo contiene.

La primera caja tiene origen cero. Para cada caja posterior, su origen
$b$ es un ausente mínimo del prefijo anterior. En efecto está ausente
y cada vecino inferior existente debe estar en el prefijo anterior.
El monomio de exponente $b$ tiene por tanto coeficiente uno en
$$
  1-(1-X)(1-Y)(1-Z)H_{\rm anterior}(X,Y,Z).
$$
Para verlo, escriba ese numerador como el producto de los tres factores
por la serie de los ausentes. No hay ningún ausente estrictamente menor
que $b$ en el orden coordenado. En la expansión por cajas, los términos
positivos no constantes, salvo posibles sitios, son los orígenes anteriores
más un lado en su propio eje. Los sitios suman $n$ y $|b|\le n-3$.
Así $n-|b|$, la suma de los lados de la nueva caja, cancela la suma de
una pareja de lados de una caja anterior. Orígenes distintos usan
ocurrencias distintas porque el argumento es multigraduado.

Invierta como en (1). Tras esas seis cancelaciones y dejando aparte
$7-t^n$, quedan 15 parejas con signo positivo y 21 lados con signo
negativo. Por (1) son exactamente $\mathcal P,\mathcal R$ más una misma
multilista de tres valores en ambos lados. Por tanto cada lado adicional
es suma de una pareja de lados estrictamente menores. Por inducción en
el valor, todos los lados son sumas de elementos de $\mathcal R$, y los
adicionales necesitan al menos dos sumandos.

Por el §3, cada pareja de $\mathcal P$ usa los dos lados indicados de
$\mathcal R$. Hay una única ocurrencia de cada uno. Las dos parejas que
comparten $l_i$ deben por ello ir en una misma caja, y lo mismo vale para
las dos que comparten $a_i$. Quedan forzadas las seis ternas de lados de
$P_i,Q_i$, sin fijar sus orientaciones. Sus totales son menores que $n$
y por ello los tres lados adicionales forman la caja inicial.
Sean $b_0',b_1',b_2'$ dichos lados. Al repetir la cuenta de (1) dejando
la primera caja como incógnita queda la igualdad de multiconjuntos
$$
        \{n-b_i'\}_i\ \cup\ \{c_i\}_i
            =\{n-c_i\}_i\ \cup\ \{b_i'\}_i .
$$
Ningún $n-c_i$ es uno de los $c_j$. Luego los lados iniciales son los
$c_i$ y podemos fijarlos en sus ejes originales.

## 5. Imposibilidad de ordenar y orientar las cajas

En lo que sigue $x,y,z$ son las coordenadas en orden $0,1,2$. La posición
de una caja posterior puede ser distinta de la del §2. Solo se conocen sus
lados. Además de la ausencia del origen $b$, se usa la condición siguiente
para cada coordenada con $b_i>0$. Si $p$ es el sitio de la nueva caja,
hay un sitio anterior $q$ con
$$
                    q_i=b_i,\qquad q_j\ge p_j,\quad q_h\ge p_h.          \tag{2}
$$
En efecto debe cubrir el vecino inferior de la esquina más alta de la
cara inferior $i$, y $q_i>b_i$ cubriría $b$. Esta es la condición de
[Árboles ternarios](SECCION_ARBOL.md), §3.

Para facilitar las comparaciones damos los tamaños de referencia. En la
segunda columna se lee la suma de las coordenadas del origen, obtenida
restando de $n$ la suma de los lados. Los errores de la tabla en unidades
$M$ son inferiores a $0{,}01$.

| Caja | Suma del origen | Lados sin orientar |
|---|---:|---|
| $P_0$ | 80 | 100, 120, 70 |
| $Q_0$ | 200 | 20, 120, 30 |
| $P_1$ | 240 | 30, 10, 90 |
| $Q_1$ | 250 | 20, 40, 60 |
| $P_2$ | 50 | 40, 30, 250 |
| $Q_2$ | 80 | 33, 50, 207 |

Las sumas exactas de los orígenes son $c_i$ para $P_i$ y $c_i+l_i$ para
$Q_i$. En particular las dos entradas cercanas a 80 son distintas.

Demostraremos por inducción que solo se pueden usar dos franjas después
de la caja central, con los siguientes invariantes para los sitios.
En las comparaciones numéricas sobreentendemos la unidad $M$.

- En la franja $y\ge c_1$ solo se han colocado $P_1$ y luego $Q_1$,
  o un prefijo de ellas. Los sitios tienen $x\le c_0,\ z\le c_2$.
  Si $z=c_2$ se tiene $x<25$.
- En la franja $z\ge c_2$ solo se han colocado $P_2$ y luego $Q_2$,
  o un prefijo de ellas. Sus sitios tienen $x\le c_0,\ y<c_1$
  y $\min(x,y)<45$.

**Elección de franja.** El origen de la caja siguiente está fuera de la
central. Si su abscisa es al menos $c_0$, debe ser $(c_0,0,0)$ porque
ese exponente sigue ausente. Por la suma exacta tocaría $P_0$. Sus dos
lados transversales superan 69 y ningún sitio anterior con $x=c_0$
alcanza ambos, por los invariantes. Esto contradice (2).

Si el origen tiene $y\ge c_1$ o $z\ge c_2$, todo vecino inferior que
se mantenga en esa franja debe venir de una caja de la propia franja.
No puede tener a la vez $y\ge c_1$ y $z\ge c_2$ porque al bajar por $y$
se exigiría un sitio de la segunda franja con $y\ge c_1$.

Sea $i=1$ o $2$ el eje de la franja. Si está vacía, el único origen
posible en ella es $c_i e_i$, que exige $P_i$. Si solo se usó $P_i$
en ella, los ausentes mínimos en la franja, vista por separado, son
$c_i e_i$ más uno de sus tres lados en el eje correspondiente. La suma
del origen exige $Q_i$ con desplazamiento $l_i$. En efecto para $i=1$
las sumas de referencia son 270, 250 y 330, y para $i=2$ son 90, 80
y 300. Ninguna otra caja sirve, por la distinción de las dos entradas
cercanas a 80.

Una franja que ya recibió sus dos cajas no puede recibir otra. Para la
primera basta la cota inferior 240 de referencia. Para la segunda, la
suma de cualquier nuevo origen en ella se expresa como $c_2$ más una
suma de lados de $P_2,Q_2$. En efecto, en coordenadas trasladadas por
$c_2 e_2$, cada coordenada positiva del origen debe ser una coordenada
del sitio de alguna caja de la franja por (2). Los sitios relativos son
sumas de lados en sus respectivos ejes. Como ninguno de los seis lados
contiene $c_2$ en su expresión formal, la suma lleva coeficiente uno en
$c_2$. Entre las cajas restantes esto solo podría ocurrir para $Q_1$,
de suma $c_1+c_2-g_1-k_1$. Pero ningún lado de $P_2,Q_2$ contiene $g_1$.
Estas comparaciones usan coeficientes de valor absoluto menor que 20.

**Comprobación de los invariantes.** Al entrar $P_1$ por $y$, su lado
de tamaño 90 debe ir sobre $y$. No puede ir sobre $x$ por el límite
$c_0$ de los sitios que pueden dar (2). Tampoco puede ir sobre $z$,
pues la segunda franja no tiene sitios con $y=c_1$. Quedan 10 y 30
sobre $x,z$ en algún orden. Al entrar $Q_1$ se mantienen los límites
$x\le c_0,\ z\le c_2$ por (2) en $y$. Para llegar a $z=c_2$ debe
comenzar con $z=l_1$ y usar el lado $a_1$ sobre $z$ por la tabla.
La condición (2) en $z$ usa $P_1$, que alcanza solo 30 sobre $x$.
Así en $x$ debe usar el lado de tamaño 20 y se tiene $x<25$.

Al entrar $P_2$ por $z$, su lado de tamaño 250 debe ir sobre $z$.
No puede ir sobre $x$ y para ponerlo sobre $y$ haría falta un sitio
anterior con $z=c_2$, $y>c_1$ y $x>29$, imposible en la primera franja.
Quedan 30 y 40 sobre $x,y$. Al entrar $Q_2$, sus lados superan 32, así que
(2) en $z$ exige $x\le c_0$ e $y\le c_1$ por el mismo argumento.
No se alcanza $y=c_1$ porque ninguno de 33, 50 y 207, ni esos valores
más 30, alcanza exactamente 240. Finalmente el desplazamiento $l_2$
se dio sobre $x$ o $y$. Por (2) en ese eje el otro eje horizontal no
supera el lado de $P_2$ de tamaño 40. Así $\min(x,y)<45$.

Esto cierra la inducción. Nunca se pueden poner las siete cajas y queda
demostrada la separación. $\square$

## 6. Alcance y controles

El ejemplo no es un vector $h$ de matroide. Si lo fuera, quite lazos y
colazos. El primer término de grado uno impone corrango tres y el grado
final impone rango $n-3$ porque el matroide sin colazos tiene coeficiente
final positivo. En el dual de rango tres, el perfil de rectas menos puntos
de [Diferencias](DIFERENCIAS.md), §2, coincide con (1) al quitar $7-t^n$.
Los coeficientes negativos en $w_2$ y $l_0$ obligan a puntos de esos pesos,
cercanos a 250 y 120. Su recta ya excede el mayor exponente positivo de
$\mathcal P$, que es menor que 300. Una recta de masa máxima nunca se
cancela porque supera todos los pesos puntuales. Esto es imposible.

El [control](control_siete_cajas_sin_prefijos.py) y su
[registro](siete_cajas_sin_prefijos.log) comprueban la partición, el
perfil, las representaciones formales y la imposibilidad de una colocación
por prefijos para ejemplos de la familia. No intervienen en la prueba.

El control del autor identifica dos prefijos si tienen los mismos sitios
y las mismas cajas pendientes. Para $B=1000,1001,16384$, con los ejes de
la central fijados, obtiene $1,4,10,12,9,0,0$ estados por longitud de uno
a siete. Se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_siete_cajas_sin_prefijos.py | diff - siete_cajas_sin_prefijos.log
~~~
