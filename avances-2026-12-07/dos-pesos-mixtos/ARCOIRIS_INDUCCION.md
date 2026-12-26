# Una cara de emparejamiento en cada paso de la inducción por colores

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ simple de rango tres. Ordenamos los puntos en clases no vacías $Q_1,\ldots,Q_r$ de pesos enteros positivos $b_1\le\cdots\le b_r$. Se permiten pesos iguales. Escribimos $m_i=|Q_i|$, $T_i=Q_1\cup\cdots\cup Q_i$.

Suponemos que cada recta de al menos tres puntos que toca varias clases es una terna con un único punto en la clase de mayor índice de los tres. Los dos inferiores pueden ser de la misma clase. Para $q\in Q_i$ las ternas con punto superior $q$ dan un emparejamiento $F(q)$ en $T_{i-1}$. Cada par se fusiona en una parte de peso igual a la suma. Se conservan también las letras sueltas.

Elegimos un punto $q_i$ en cada clase $i\ge2$. Ponemos $N_i=F(q_i)$. Para el último paso usamos $N_{r+1}$ sin parejas sobre $T_r$.

En la clase $Q_i$ usamos una pila monocroma en unidades, con pisos de masas $m_i-1,\ldots,1,0$. Los pisos tienen escaleras anidadas y realizan la serie interna. En rango menor que tres la serie interna se toma vacía. Para $m_i\ge2$ sea $h_i$ el número de partes unitarias del primer piso. Pedimos poder reordenar ese piso con las unidades al final, adaptando los demás pisos. Sirve [D′](../../continuacion-2026-11-27/informe.md), con partes únicas en los pisos posteriores a la recta máxima. En una clase colineal sirven partes únicas en todos los pisos positivos. También se puede usar un [primer piso libre](GIRO_EXTERIORES.md#2-una-pila-con-el-primer-piso-libre), que da $h_i=m_i-1$.

**Teorema.** La serie del dual de la expansión admite un ideal puro en tres variables bajo las siguientes condiciones para $2\le i\le r$.

1. Para cada $q\in Q_i$ distinto de $q_i$, toda pareja de $F(q)$ tiene masa a lo sumo $b_i+1$.
2. Si $m_i\ge2$, se pide que a lo sumo $h_i+1$ puntos de $Q_i$ participen en parejas de $N_{i+1}$.
3. Si $m_i=1$, toda pareja de $N_{i+1}$ que evita $Q_i$ tiene masa a lo sumo $b_i+1$.

En la condición 2 se pueden contar los dos puntos de una misma pareja. No hay límite de masa para las parejas de $N_{i+1}$ en ese caso. Las condiciones 2 y 3 son vacuas en el último paso.

**Corolario.** Sean los puntos individuales en orden no decreciente de peso. Si todas las rectas tienen hasta tres puntos, basta pedir en cada terna con índices $j<l<i$ que
$$
 l=i-1\quad\text{o bien}\quad b_j+b_l\le b_{i-1}+1 .
$$
Por ejemplo, basta $b_{i-3}+b_{i-2}\le b_{i-1}+1$ para todo $4\le i\le r$. En efecto, aplicamos el teorema con clases de un punto. La terna con índices $1,2,3$ ya tiene $l=i-1$. El corolario admite rectas solapadas y no pone condición de divisibilidad en los pesos.

## 2. La cara que se transmite

Para una composición $P$ de masa $D$ usamos la escalera $E(P)$ en $(z,y)$. Sus rectángulos son $[0,t)\times[0,D-t)$ para los cortes $t$ de la lista, incluidas las sumas parciales cero y $D$. Si una lista de masa $D-b$ tiene cada corte $l$ respaldado por uno de $P$ en $[l,l+b]$, su escalera está en $E(P)$. Una lista $P$ de partes de a lo sumo $b+1$ respalda así todos los cortes enteros de cualquier lista de masa $D-b$.

Probaremos por inducción que $T_i$ admite un ideal con la serie pedida, puro de grado igual a su masa menos tres o vacío en rango menor. Además su proyección en $(z,y)$ cabe en $E(P)$ para algún orden de $N_{i+1}$ cuya última parte mida al menos $b_i$. El último requisito se usa en los pasos con clase unitaria.

En $T_1$ todas las letras miden $b_1$. Para cualquier orden de $N_2$ las partes miden $b_1$ o $2b_1$. En el ideal de D′ dilatado por $b_1$ se tiene
$$
 (z+1)+(y+1)\le(m_1-1)b_1.
$$
En unidades, entre $\lfloor z/b_1\rfloor+1$ y $m_1-1-\lfloor y/b_1\rfloor$ hay al menos dos enteros consecutivos, por el grado unitario $m_1-3$. Alguno es corte de la lista de unos y doses. Esto da la proyección. Si $r=1$, usamos la lista individual final.

## 3. Apilar la clase nueva

Fijamos $i\ge2$ y escribimos $b=b_i$, $m=m_i$, $T=T_{i-1}$, con masa $D$. Ordenamos los puntos de $Q_i$ dejando $q_i$ al final. Sea $F_j$ la composición de parejas y letras sueltas del punto en posición $j$. En $F_m$ tomamos el orden dado por la inducción, por lo que la última parte mide al menos $b_{i-1}$ y
$$
 \operatorname{pr}_{zy}G_T\subseteq E(F_m).
$$
Sean $B_j$ las composiciones de la pila monocroma de $Q_i$, multiplicadas por $b$. Tienen masa $(m-j)b$. La última es vacía.

Para $(j-1)b\le x<jb$ usamos la escalera de una intercalación $C_j$ de $B_j$ y $F_j$. Se agregará $G_T+mb\,e_x$. Siempre $C_m=F_m$. Una vez verificadas las ventanas, hay cierre por divisores y cada maximal tiene grado $D+mb-3$. En efecto, la esquina superior de cada rectángulo no vacío en el extremo del piso tiene ese grado. Los maximales de la pieza trasladada también.

Para la serie usamos la variable $t$ y $[l]=1+\cdots+t^{l-1}$ para $l>0$, $[0]=0$. La serie de escalera no depende del orden de las partes. Podemos contar poniendo primero $B_j$ y luego $F_j$. Resulta
$$
 H_{E(C_j)}=[D][(m-j)b]+t^D H_{E(B_j)}+t^{(m-j)b}H_{E(F_j)} .
$$
Al sumar con factores $t^{(j-1)b}[b]$ y agregar la última pieza queda
$$
 [D]H_{E(b^m)}+t^D H_{Q_i}+t^{(m-1)b}[b]\sum_{j=1}^m H_{E(F_j)}+t^{mb}H_T .
$$
La notación $b^m$ representa $m$ letras de peso $b$. La cuenta por soportes de [COLORES, §2](COLORES.md) da la serie requerida. Un soporte mixto con al menos dos puntos nuevos genera. Si usa solo uno, se cuentan los que generan al contraerlo. Ese es el papel de $F_j$. Las otras dos piezas son las contribuciones internas. En rango menor la cuenta da cero.

Si $m=1$, elegimos cualquier orden de $P=N_{i+1}$ que termine en la parte que contiene el punto de peso $b$. Esa parte mide $b+a$, con $0\le a\le b_{i-1}$. Los cortes de $C_1=F_m$ son $D$ y cortes a lo sumo $D-b_{i-1}\le D-a$. El primero alcanza el total $D+b$. Los demás están antes del tramo final de $P$ o en su comienzo y alcanzan un corte por la condición 3. Esto da la cara pedida. El descenso al ideal anterior se cumple por la elección de $F_m$.

## 4. Cuando hay al menos dos puntos nuevos

En los pisos $j\ge2$ usamos $C_j=(B_j,F_j)$, con cualquier orden en los $F_j$ salvo el ya fijado en $F_m$. Para el paso de $j$ a $j+1$ con $2\le j<m$ los cortes de $B_{j+1}$ se respaldan por los de $B_j$. En un corte de $F_{j+1}$ de posición local $l$ basta un corte de $F_j$ en $[l-b,l]$, porque la masa de las letras de $B_j$ disminuye en $b$. Lo da la condición 1.

En $B_1$ ponemos todas las partes no unitarias primero. Su masa es $L=(m-1-h_i)b$. En $P=N_{i+1}$ podemos poner al comienzo $m-1-h_i$ letras sueltas de $Q_i$ por la condición 2. Así cada corte de $B_1$ hasta $L$ aparece en $P$.

En la masa posterior a $L$ las dos listas deben usar los puntos de $T$ y respectivamente $h_i$ y $h_i+1$ letras nuevas. La primera, que completa $C_1$, lleva las parejas de $F_1$. La segunda, que completa $P$, lleva las parejas restantes de $N_{i+1}$. Hay que ordenar ambas con la ventana del primer piso hacia $P$. En estas dos listas todas las letras individuales miden a lo sumo $b$.

Añadimos provisionalmente a la primera lista la letra de peso $b$ que le falta. La dejamos suelta. En la unión de los dos emparejamientos las componentes son caminos, ciclos pares o puntos aislados. La componente de la letra agregada es un camino con esa letra como extremo, o un punto aislado. La ponemos al final y la leemos terminando en ella. En cada camino leemos ambas listas en el mismo orden de vértices, fusionando las parejas que corresponde. Cada corte de la primera lista aparece en la segunda o alcanza el siguiente avanzando una letra de peso a lo sumo $b$.

En un ciclo empezamos por un vértice de peso mínimo $v_1$ y recorremos primero una arista de la primera lista. Si los pesos sucesivos son $v_1,\ldots,v_{2s}$, en la primera se agrupan los pares $1,2$ hasta $2s-1,2s$. En la segunda se agrupan $2,3$ hasta $2s,1$ en ese orden cíclico. La suma de la segunda después de $j<s$ pares supera o iguala la de la primera en $v_{2j+1}-v_1\le b$. Al final coinciden. Esto incluye una pareja repetida. Es el argumento de [REDUCCION_PESOS, §3](REDUCCION_PESOS.md).

Quitamos la última letra provisional de la primera lista. No se crea ningún corte. La segunda termina en una parte de masa al menos $b$ porque contiene esa letra. Concatenamos las listas de los tramos inicial y final. Así se obtiene $E(C_1)\subseteq E(P)$.

Falta pasar de $C_1$ a $C_2$. Un corte de $C_2$ entre $(m-2)b$ y $L$, cuando el intervalo no es vacío, alcanza $L$ porque $L\le(m-1)b$. Los cortes de $B_2$ hasta $L$ se respaldan por $B_1$. Si su testigo original supera $L$, basta el propio $L$. Todo corte posterior a $L$ alcanza un corte de $C_1$ porque cada parte de ese tramo mide a lo sumo $b+1$ por la condición 1. Con esto se completa la inducción.

## 5. Alcance

El argumento de caminos y ciclos no da por sí solo el paso de una clase unitaria. Allí la primera lista ya tiene un orden fijado por el ideal anterior. Obligar a que su última parte sea grande permite reservar el extremo para la nueva letra y su pareja.

Tampoco basta insertar letras inferiores entre las partes de un primer piso arbitrario. Una parte de dos unidades de la clase nueva puede dejar posiciones sin respaldo al cambiar el orden del segundo piso. Por eso se exigen suficientes unidades iniciales para los puntos que tienen pareja en la cara siguiente. Si ninguna letra de $Q_i$ se empareja en esa cara, no hace falta ninguna unidad. El teorema no cubre todos los órdenes de pesos e incidencias.

[Revisión independiente](REVISION_ARCOIRIS_INDUCCION.md).

[Revisión independiente](REVISION_ARCOIRIS_INDUCCION.md).
