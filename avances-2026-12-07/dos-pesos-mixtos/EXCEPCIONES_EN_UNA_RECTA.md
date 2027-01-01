# Excepciones de divisibilidad en una recta

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ un matroide de rango tres sin lazos, con los pesos de su
simplificación dados por las multiplicidades. Fijemos una recta
$A$ de centros y llamemos exteriores a los otros $e\ge2$ puntos.
Sus pesos son $b_i$ y $K=\sum_i b_i$. Sea $P=\binom e2$.

**Teorema candidato EXUR1.** Sea $c\ge1$ entero. Si todos los
exteriores de peso no divisible por $c$ están en una misma recta,
para que el vector $h$ de independientes de $N^*$ sea una
O-sucesión pura basta que en $A$ haya al menos
$$
                  P+1+P\big(\lfloor K/c\rfloor+K\big)               \tag{1}
$$
centros de peso $c$. No se limita el peso de los otros centros.
En particular se permiten siempre dos excepciones arbitrarias.

Partimos de [Rotar por diagonales](ROTAR_POR_DIAGONALES.md),
RPDG, y de [Puentes de pesos divisibles](PUENTES_DE_PESOS_DIVISIBLES.md),
PPDV. Dejaremos sin nivelar una lista entera como en
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), con un cierre
distinto que tiene en cuenta los productos ya usados en las demás
listas. La condición sobre las excepciones se usa tanto antes de
la última lista como en el contacto final.

## 2. Un orden para calcular los incrementos

Elegimos una recta $B$ que contiene las excepciones y al menos
dos exteriores. Si hay menos de dos excepciones basta agregar
exteriores a la elección hasta tener dos puntos y tomar su recta.

Se usan las listas de PPDV, §2. Un centro no simple da una
lista de base $d$ igual a su peso. Sus grupos son los conjuntos
de exteriores en las rectas distintas de $A$ por ese centro.
Los centros simples solo tienen grupos de un punto.
Una recta sin centro da una lista de base cero, con esa recta
como grupo y los otros puntos como grupos unitarios.
Se incluyen las rectas sin centro de dos puntos.
Hay a lo sumo $P$ listas porque los grupos reparten las parejas
exteriores. Hay a lo sumo $P$ centros no simples.

Sea $F$ la lista que contiene el grupo de exteriores de $B$.
Numeremos los exteriores de modo que los grupos de $F$ sean
intervalos consecutivos, el primero sea el de $B$ y dentro de él
las excepciones estén al principio. Con esta numeración pongamos
$$
    E_i=\sum_{j>i} b_j,\qquad
    u_{Li}=\sum_{\substack{j>i\\j\text{ en el grupo de }i
                                  \text{ en la lista }L}} b_j .
$$
Cada pareja contribuye una vez, así que $\sum_L u_{Li}=E_i$.
Para $L\ne F$ todo $u_{Li}$ es múltiplo de $c$ porque cada
excepción de un grupo tiene que ser su primer índice.
En efecto dos excepciones ya están juntas en $B$.

Tomemos un centro simple $p$ de peso $c$. El tablero con rayos
exteriores individuales y el rayo de los demás centros al final
tiene ancho $K$. La columna de ancho $b_i$ tiene altura $D+E_i$,
con $D$ la masa de los centros distintos de $p$.
En la notación $[a]=1+\cdots+z^{a-1}$ y $[0]=0$, el objetivo
del histograma de edades por lista es
$$
                \sum_i[b_i][d_L+u_{Li}].                          \tag{2}
$$
Cada centro simple de peso $d$, salvo $p$, pide $[d]\sum_i[b_i]$.
Es el criterio de [Transversales](TRANSVERSALES_ACOTADAS.md), §2,
desarrollando cada recta en el orden indicado y dejando el centro,
cuando lo hay, para el final.

## 3. Capas rectangulares y salida a la escalera

En cada $L\ne F$ tomemos $h_L=\max_i u_{Li}/c$.
Como en PPDV, §3, ordenamos las columnas por $u_{Li}$ no decreciente.
En la de índice $i$ ponemos una primera altura $d_L+u_{Li}$
y luego $h_L-u_{Li}/c$ alturas $c$. Omitimos toda altura cero.
Ponemos una marca en la esquina superior derecha de cada rectángulo.
La altura total es $d_L+ch_L$.

En la última lista usamos el orden de numeración y en la columna $i$
ponemos una primera altura $d_F+u_{Fi}$ y luego
$$
                          (E_i-u_{Fi})/c
$$
alturas $c$. Es un entero no negativo por el §2.
La altura total de esta parte en esa columna es $d_F+E_i$.
A través de todas las listas, la cantidad de alturas $c$
adicionales en cada columna es exactamente $\sum_{L\ne F}h_L$.
Por tanto se usan (2) y tantos centros simples de peso $c$
como indica esa suma.

**Contacto.** Para cada celda usemos la esquina de su propio
rectángulo. Como en RPDG basta comprobar que la suma de las
coordenadas de la esquina no disminuye al pasar a la derecha
o al subir. Al subir es inmediato. Antes de la lista final,
al pasar a la derecha desde una primera altura, la de la derecha
alcanza por lo menos la misma fila superior por el orden.
Desde una altura adicional $c$ no se puede perder altura, pues
todos los cortes son congruentes módulo $c$ en esa banda y las
filas de un rectángulo de altura $c$ superan su corte inferior.

En la lista final sean $i,i+1$ dos índices consecutivos.
Dentro de un grupo la diferencia de las primeras alturas es
$b_{i+1}$. Por tanto desde la primera altura de la izquierda
la pérdida vertical es a lo sumo el avance horizontal en las
abscisas de las esquinas. Al pasar a un grupo nuevo, la primera
altura de la izquierda es $d_F$ y la derecha es al menos $d_F$.
En ambos casos una altura inicial nula se omite, lo que solo
puede subir la primera esquina de la derecha si existe.

Al cruzar desde una altura adicional $c$ a la derecha, la
pérdida vertical es a lo sumo $c-1$. Si el ancho derecho es
menor que $c$, su punto es una excepción y ambos índices están
en el primer grupo. Entonces la pérdida es congruente con
$b_{i+1}$ módulo $c$ porque todos los cortes posteriores se
hacen cada $c$ filas. Tampoco en este caso supera $b_{i+1}$.
Basta comparar en filas donde existe la celda de la derecha.

Al entrar en cada lista las sumas de las esquinas alcanzan el
extremo derecho de la columna en coordenadas locales. Al salir
de una lista rectangular en su última fila se tiene ese extremo
más el alto total. Así se aplican los cambios de orden de RPDG3
antes de cada lista, incluida la final, con un máximo de $K$
centros simples de peso $c$ por cambio. Los centros simples
sobrantes van al pie en el orden inicial con bandas de sus pesos.
En total bastan los centros de (1) porque
$h_L\le\lfloor K/c\rfloor$. Las alturas alcanzadas son $D+E_i$ y
la cuenta es la pedida por el §2. Esto demuestra EXUR1. $\square$

## 4. Control auxiliar

El [programa](control_excepciones_en_una_recta.py) reutiliza los
grupos de PPDV y los movimientos de RPDG. En 252 tableros con
dos a cinco excepciones comprueba las alturas y la igualdad de
los histogramas, multiplicados por $(1-z)^2$, con los numeradores
de las rectas. En 133 casos la lista final tiene base cero.
Se recorren 6 635 164 celdas. El [registro](excepciones_en_una_recta.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_excepciones_en_una_recta.py | diff - excepciones_en_una_recta.log
~~~
