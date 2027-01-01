# Intercambiar marcas de una recta sobre grupos de cuatro exteriores

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Una tabla de marcas crecientes

En la simplificación $N$ de rango tres del dual, tome una recta
$T=\{t_1,\ldots,t_n\}$ con $n\ge3$.
Fuera de ella hay $m\ge1$ puntos $q_1,\ldots,q_m$ sin tres colineales.
Una pareja exterior $q_i,q_j$ con $i<j$ está marcada
si su recta contiene un punto $t_{k_{ij}}$.
La marca $k_{ij}$ es un índice en $1,\ldots,n$.
En cada punto exterior las marcas incidentes son distintas.

**Teorema candidato R4EX1.**
Suponga que en el orden producto de parejas de índices se tiene
$$
         (i,j)<(i',j')\quad\Longrightarrow\quad k_{ij}<k_{i'j'}     \tag{1}
$$
cuando ambas parejas están marcadas.
Aquí menor significa menor o igual en cada índice con al menos una desigualdad estricta.
Entonces existe un tipo universal.
En particular, el vector $h$ de independencia del dual de la expansión
es una O-sucesión pura para todos los pesos enteros positivos.

La condición admite omitir arbitrariamente marcas de una tabla que la cumple.
Si todas las parejas están marcadas, equivale a
$k_{ij}<k_{ih}<k_{jh}$ para cada $i<j<h$.
En efecto, para comparar dos parejas distintas ordenadas basta aumentar
primero el segundo índice y luego el primero.

**Demostración.**
Escriba $\theta_{ij}=k_{ij}$ en las parejas marcadas.
En una pareja sin marca tome como $\theta_{ij}$ el máximo
de las marcas estrictamente anteriores en el orden producto, más $1/2$.
Si no hay ninguna, use $1/2$.
La tabla es no decreciente y entre parejas comparables distintas
solo se puede repetir un semientero no entero.
Defina además $\theta_{0,j}=0$ y $\theta_{i,m+1}=n+1$ en los bordes usados abajo.

Para $0\le i<j\le m$, tome los enteros $k$ con
$$
         \lfloor\theta_{ij}\rfloor\le k<\lceil\theta_{i+1,j+1}\rceil .
                                                                    \tag{2}
$$
Coloree los exteriores en orden, con color uno hasta $i$,
dos desde $i+1$ hasta $j$ y tres después de $j$.
En $T$ use color uno hasta $k$ y tres después.
Descarte los casos sin los tres colores.

Todas las transversales son bases.
En efecto, $T$ no tiene el color dos.
Si una terna marcada de exteriores $x<y$ y marca $s$ tuviera los tres colores,
se daría uno de dos casos.
Con los exteriores en colores uno y dos,
$x\le i$, $y\le j$ y $s\le\theta_{ij}$, por lo que $s\le k$.
La marca no podría tener color tres.
Con los exteriores en colores dos y tres,
$x\ge i+1$, $y\ge j+1$ y $s\ge\theta_{i+1,j+1}$,
por lo que $s>k$ y la marca no podría tener color uno.

Las coloraciones son compatibles.
Los cambios en los exteriores solos no forman ciclos dirigidos.
En efecto, tanto la lista de partida como la de llegada son no decrecientes.
Tomar una letra por flecha de un ciclo simple daría dos listas crecientes
distintas con los mismos colores.
Para comparar cortes $(i,j,k)$ e $(i',j',k')$ suponga $k<k'$,
pues el caso opuesto se obtiene invirtiendo las flechas.
En $T$ solo hay cambios de tres a uno.
Un ciclo exigiría un camino de uno a tres en los exteriores.
Esto fuerza $i'<i$ y $j'<j$.
Como $(i'+1,j'+1)\le(i,j)$, las cotas de (2) dan
$$
       k'\le\lceil\theta_{i'+1,j'+1}\rceil-1
          \le\lfloor\theta_{ij}\rfloor\le k,
$$
contradicción. Si $k=k'$ ya bastan los exteriores.

Sea $e$ la cantidad de parejas exteriores sin marca.
El número de opciones de (2) antes de los descartes es
$$
    \sum_{0\le i<j\le m}
      \left(\lceil\theta_{i+1,j+1}\rceil-\lfloor\theta_{ij}\rfloor\right)
             =m(n+1)+e.
$$
Las diferencias son no negativas.
En efecto, entre entradas interiores en esa diagonal hay aumento estricto
o igualdad en un semientero no entero.
Cada entrada interior contribuye al total con su techo menos su piso.
Se descartan $m$ opciones con $i=k=0$ y otras $m$ con $j=m,k=n$.
Son distintas y estaban incluidas en (2).
Quedan $m(n-1)+e$ coloraciones distintas.

Este es el cardinal requerido por [FTUPX2](FIBRAS_DE_TIPOS.md).
En efecto, el uniforme sobre $n+m$ puntos tiene cardinal
$\binom{n+m-1}{2}$.
La recta $T$ resta $\binom{n-1}{2}$
y cada una de las $\binom m2-e$ ternas marcadas resta uno,
por la fórmula $1-(n+m)+\sum_L(|L|-1)$ sobre las rectas.
Así la compatibilidad y las transversales verificadas prueban R4EX1. $\square$

## 2. Un cambio que permite todos los pesos distintos

Elija cuatro exteriores en orden creciente y numérelos localmente de uno a cuatro.
Use índices locales de uno a cinco para cinco puntos de $T$ en orden creciente.
Suponga que las seis marcas iniciales y las seis finales son las siguientes.

| Pareja | 12 | 13 | 14 | 23 | 24 | 34 |
|---|---:|---:|---:|---:|---:|---:|
| Inicial | 1 | 2 | 3 | 3 | 4 | 5 |
| Final | 3 | 2 | 5 | 5 | 2 | 3 |

Se parte de una tabla global que satisface (1).
Se necesitan las seis marcas iniciales indicadas.
Después del cambio solo se requiere que las marcas incidentes
en cada punto exterior sigan siendo distintas.
Así se mantiene una geometría de rango tres.
En efecto, la recta $T$ y las ternas indicadas cubren cada pareja
a lo sumo una vez.
Se completan las rectas de dos puntos con las parejas restantes.

**Teorema candidato R4EX2.**
Para los cuatro exteriores y las cinco marcas, en los órdenes dados,
use los pesos
$$
  (a,b,a+b,d),\qquad
  (K+a+b+d,\ K+2a+d,\ K,\ K+a+b,\ K+a+d),                         \tag{3}
$$
con $a,b,d,K$ enteros positivos.
Todos los pesos restantes son libres.
Entonces el vector $h$ buscado para la tabla final es una O-sucesión pura.
Se pueden aplicar varios cambios en conjuntos disjuntos de exteriores
y de marcas, con parámetros propios.
Con $0<a<b<a+b<d<K$ los nueve pesos locales son distintos.
Si se hizo al menos un cambio, la tabla final no admite tipo universal.

**Demostración.**
Usamos el certificado de la tabla inicial.
Demostraremos que las dos series requeridas coinciden.
Por la [fórmula por soportes](TIPOS_EN_TODO_RANGO.md), §4,
para pesos de suma $W$, una terna generadora de pesos $u,v,w$
aporta al numerador de la serie
$$
                 t^W(t^{-u}-1)(t^{-v}-1)(t^{-w}-1).
$$
Solo cambia qué ternas generan.
En efecto, cualquier conjunto de cuatro o más puntos
que no esté en $T$ genera en ambas geometrías.
Así basta comparar la suma de esos productos sobre las ternas excluidas
por cada grupo de cuatro exteriores.

Escriba $X=t^{-1}$, $F_u=X^u-1$ y suprima el factor $t^W$.
Al restar las ternas excluidas finales de las iniciales,
los términos independientes de la marca se cancelan por pareja.
Extraiga $X^K$ y use $F_{K+d}=F_K+X^K F_d$.
Queda
$$
\begin{aligned}
  D={}&F_a F_b F_{a+b+d}
       + F_{a+b} F_d F_{a+d}\\
     &+ F_b F_d(F_{a+b}-F_{2a+d})
       -(F_a F_d+F_b F_{a+b})F_{a+d}.
\end{aligned}
$$
Aquí $13$ se cancela porque su marca se conserva.
Para comprobar $D=0$, ponga $M=a+d$.
Se tiene $F_{a+b}-F_a=X^a F_b$.
Entonces
$$
\begin{aligned}
 D/F_b
  &= F_a F_{M+b}+(X^a F_d-F_{a+b})F_M
                        +(X^{a+b}-X^{M+a})F_d\\
  &= X^M F_a F_b+(X^M-X^{a+b})(F_M-F_d)-X^M F_a F_d\\
  &= X^M F_a(F_b+X^d-X^b-F_d)=0.
\end{aligned}
$$
En la segunda igualdad usamos $X^a F_d-F_{a+b}=X^M-X^{a+b}-F_a$
y $F_{M+b}-F_M=X^M F_b$.
La tercera usa $F_M-F_d=X^d F_a$.
Esto prueba la igualdad de series, también al sumar varios cambios.

Los cuatro exteriores y las tres marcas finales $2,3,5$
inducen el plano de Fano.
En efecto, las tres marcas reparten las seis parejas en tres emparejamientos perfectos.
En coordenadas binarias se pueden tomar como exteriores
los cuatro vectores con primera coordenada uno
y como marcas las tres sumas no nulas de dos de ellos.
Cada suma da uno de esos emparejamientos.
Por [TPLNX1](TRIANGULOS_EN_PLANOS.md) el plano no admite tipo universal.
La universalidad se heredaría por restricción según
[TUPX](TIPOS_POR_RESTRICCION.md), §2.
Esto excluye una sola familia para todos los pesos de la geometría final,
sin afectar al certificado en (3). $\square$

## 3. Una familia con muchos planos interiores

Para $s\ge1$ use $m=4s$, $n=12s-7$ y los enteros auxiliares
$$
              u_i=i+2\left\lfloor (i-1)/4\right\rfloor .
$$
Tome $k_{ij}=u_i+u_j-2$ antes de los cambios.
La tabla satisface (1) y sus extremos son uno y $n$.

En el grupo de exteriores $4g+1,\ldots,4g+4$,
con $0\le g<s$, se usan las cinco marcas locales
$12g+1,\ldots,12g+5$.
Una arista que sale del grupo usa un índice menor que $12g+1$
o mayor que $12g+5$.
En efecto, los valores $u_i$ del grupo van desde $6g+1$ hasta $6g+4$.
Los demás son a lo sumo $6g-2$ o al menos $6g+7$.
Por tanto los $s$ cambios simultáneos no repiten ninguna marca en un exterior.
Se obtienen $s$ restricciones disjuntas de Fano
y se conservan todas las ternas entre exteriores de grupos distintos.

La geometría tiene $16s-7$ puntos y $8s^2-2s$ ternas mixtas.
En los $s$ grupos pueden elegirse independientemente cuatro parámetros.
Los $7s-7$ puntos restantes de la recta tienen pesos libres.
En particular se admiten pesos todos distintos
eligiendo los parámetros de cada grupo suficientemente grandes
respecto de los grupos anteriores y luego los pesos libres.

## 4. Controles

[Programa](recta_con_cuatro_exteriores.py) y
[registro](recta_con_cuatro_exteriores.log).
Se usan Python 3.12 y aserciones activas.

Para $3\le n\le5$ y $1\le m\le4$
se recorrieron todas las tablas parciales que cumplen (1).
En las 1207 tablas se obtuvieron 19943 coloraciones.
Se comprobaron las transversales y las 161678 parejas de coloraciones.
Por tabla se comparó el numerador de las cajas mediante barrido
con el numerador de la geometría para una elección de pesos positivos.

En R4EX2 se compararon directamente los productos de las seis ternas
en cuatro variables, usando exponentes formales para los coeficientes de $a,b,d,K$.
Ambos polinomios coinciden y tienen 23 términos no nulos.

Se ensayaron también los sistemas completos del §3 con $1\le s\le6$.
Para cada uno se asignaron pesos distintos como en (3)
y se comprobó que los dos numeradores coinciden con el de las cajas.
El mayor ensayo tiene 89 puntos, 276 ternas mixtas y 1536 sitios.
Estos cálculos no intervienen en las pruebas.
