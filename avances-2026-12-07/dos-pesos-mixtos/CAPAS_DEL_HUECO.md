# Capas para completar un hueco entre dos estados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Columnas de alturas libres

Un estado de [Columnas de rayos](COLUMNAS_RAYOS.md) se representa por sus sumas de fila $A_0,\ldots,A_{n-1}$.
Se tiene $A_0=0$ y $A_i-A_{i-1}\in\{0,1\}$ para $1\le i<n$.
Fijemos dos estados $A\le B$ coordenada a coordenada.
Un paso de $A$ a $A'$ coloca la columna $A'-A$ y requiere $A\le A'\le B$.
Los prefijos serán estados precisamente cuando se conserve la condición (P) de esa referencia.

Ponga $d_i=B_i-A_i$.
Se dan enteros $c_j\ge0$ para $1\le j\le H$, con
$$
                           \sum_i d_i=\sum_{j=1}^H j c_j .
$$
En todas las columnas juntas se piden exactamente $c_j$ entradas de valor $j$.
Las demás entradas son nulas.
Una tabla vacía sirve para coste cero.

**Teorema candidato a mano.**
Basta que
$$
                      c_j\ge\#\{i:d_i\ge j\}\qquad(1\le j<H).                        \tag{1}
$$
No hay exigencia de este tipo para $c_H$.
Se usan a lo sumo $\min(c_1,\max_i d_i)$ columnas.
Si $H=2$, en lugar de (1) basta y es necesario que
$$
                       c_1\ge\#\{i:d_i\text{ es impar}\}.                            \tag{2}
$$

**Recorrer una capa.**
Para estados $U\le B$ y cada entero $l\ge0$,
$$
                        V_i(l)=\min(B_i,U_i+l)
$$
es un estado.
En efecto es el mínimo de dos sucesiones cuyos incrementos son cero o uno, y en el origen vale cero.
Se puede pasar de $V(l)$ a $V(l+1)$ por aumentos de una unidad en una fila por vez, preservando los estados en todo momento.
Las filas que deben subir son las que satisfacen $B_i-U_i\ge l+1$.

Para dos filas consecutivas que deben subir, cuando sus valores son iguales suba primero la de índice mayor.
Cuando difieren suba primero la de índice menor.
Estas precedencias orientan aristas de un camino y admiten un orden compatible.
Si entre dos filas vecinas solo una cambia, ambos estados extremos ya comprueban su relación.
Así se puede tomar cualquier cantidad inicial de aumentos en la capa.
Este recorrido también permite hacer un único paso desde $U$ hasta el estado parcial obtenido, sumando todo lo que recibió cada fila.

**Prueba de (1).**
Empiece en $U=A$.
Para $h=H,H-1,\ldots,2$ trabaje hasta agotar las copias restantes de $h$.
Se descuentan las copias de todos los valores en cuanto se colocan.
Escriba $d'_i=B_i-U_i$ para el hueco actual y $r_h$ para el número de copias restantes de $h$.

Si $0<\#\{i:d'_i\ge h\}\le r_h$, avance hasta $V(h)$ en un solo paso.
Se consumen $\min(h,d'_i)$ unidades en la fila $i$.
Si la cantidad de tales filas supera $r_h>0$, vaya hasta $V(h-1)$ y tome exactamente $r_h$ aumentos de la siguiente capa.
Coloque todo esto en **una** columna, que termina la etapa $h$.
En ambos casos actualice $U$ al estado obtenido.

Antes de comenzar la etapa $j$, cada fila pudo gastar como mucho una copia de $j$.
En efecto, al usar $j$ en una etapa superior se agota el hueco de esa fila, salvo si era el último paso parcial de la etapa $j+1$.
En ese caso no habrá otra etapa superior.
Además esa fila debía satisfacer $d_i\ge j$ al comienzo.
La misma cuenta sirve en cualquier paso intermedio anterior a la etapa $j$.
Así no se gasta más de lo disponible en ningún nivel inferior.

Mientras falten copias de $h$, alguna fila debe alcanzar $d'_i\ge h$.
De lo contrario mire cada fila con $d'_i=j>0$.
Esa fila todavía no pudo gastar una copia de $j$.
El gasto sin agotamiento solo se permitiría en el paso parcial que termina la etapa $j+1$, y esa etapa no ha terminado.
Para cada $j<h$ hay por tanto suficientes copias de $j$ para cubrir todas las filas con ese hueco exacto, por (1).
Sumadas ya alcanzan la masa restante.
Es imposible que también falten copias de $h$ por la igualdad de masas.

Al final solo quedan unidades, que se colocan avanzando en capas de uno.
El máximo del hueco baja al menos una unidad en cada columna.
Por otra parte, cada columna no nula empieza con un cero y sus diferencias sucesivas están en $\{-1,0,1\}$.
Debe contener un uno.
Esto prueba ambas cotas de cantidad de columnas.

**Prueba de (2).**
Cada fila impar necesita al menos un uno.
Recíprocamente, la capacidad de colocar doses es $\sum_i\lfloor d_i/2\rfloor$.
A pasos completos de altura dos esa capacidad baja exactamente en la cantidad de doses colocados.
Por (2) y la igualdad de masas se tiene $c_2\le\sum_i\lfloor d_i/2\rfloor$.
El último paso con doses puede ser parcial como arriba.
Lo que queda se cubre con unidades.
Valen las mismas cotas de cantidad de columnas. $\square$

## 2. Columnas binarias fijadas y parte libre

Además de las cantidades $c_j$, suponga que se piden columnas binarias de cargas $b_1\ge\cdots\ge b_l\ge0$.
Ponga $b=\sum_j b_j$.
Se tiene ahora
$$
             \sum_i d_i=b+\sum_{j=1}^H j c_j .
$$
Pida las desigualdades
$$
               \sum_{j=1}^t b_j\le \sum_i \min(t,d_i)
                                \qquad (1\le t\le l).                               \tag{3}
$$

Elija el mayor $L\le\max_i d_i$ con $\sum_i\min(L,d_i)\le b$.
Por el recorrido del §1, tomando $U=A$, construya un estado $A'$ desde $V(L)$ con tantos aumentos de la capa siguiente como falten para gastar $b$.
Si no falta nada tome $A'=V(L)$.
Parta el hueco como
$$
               d'_i=A'_i-A_i,\qquad d''_i=B_i-A'_i.
$$
Entonces siempre se pueden poner las columnas binarias hasta $A'$ en el orden que se elija.
Para la parte libre basta (1) o, si $H=2$, (2), usando $d''$ en lugar de $d$.

En efecto, las desigualdades de (3) siguen siendo ciertas para $d'$.
Para $t\le L$ tienen el mismo lado derecho, y para $t\ge L+1$ ese lado vale $b$.
El [lema del tramo binario](COLUMNAS_RAYOS.md) construye las columnas fijadas.
El teorema del §1 resuelve el resto.
En particular basta (1) con el $d$ original, pues $d''\le d$.
También basta $c_j\ge n-1$ para $1\le j<H$.

## 3. Rectas exteriores sin cota de tamaño

Considere una recta completa $T$ de un matroide simple de rango tres.
Sus puntos tienen pesos positivos enteros arbitrarios.
Los $n$ puntos de $Q$ fuera de $T$ tienen un peso común.
Use [Dos pilas de saltos](DOS_PILAS_DE_SALTOS.md) contando **solo las columnas de los centros en $T$**.
Las condiciones sobre las columnas no binarias de esa nota se comprueban solo en esos centros.
Incluimos sus alternativas del corolario de altura dos.
En particular, si los rayos de los centros tienen tamaños a lo sumo tres y los números de rayos no unitarios en los centros con ternas son distintos, no hace falta otra condición sobre los centros.

Trate como parte libre todas las rectas enteramente en $Q$.
Sean $c_j$ las cantidades de esas rectas de tamaño al menos $j+1$.
Si hay alguna, llame $H$ al mayor tamaño menos uno.
Esto prescribe $c_j$ apariciones **exactas** de $j$ porque cada recta de tamaño $u$ aporta una de cada valor entre uno y $u-1$.

**Corolario candidato a mano.**
Si se cumplen los criterios indicados sobre los centros, basta que, en caso de $H\ge2$, haya al menos $n-1$ rectas enteramente exteriores de tamaño al menos $H$.
Más generalmente basta la comprobación con $d''$ del §2.

En efecto, se arman los extremos con las columnas no binarias de los centros.
El hueco entre el estado izquierdo y el complemento del derecho tiene $d_i\ge0$ y
$$
                         \sum_i d_i\ge (n/2)\max_i d_i
$$
por [Dos pilas de saltos, §2](DOS_PILAS_DE_SALTOS.md).
Esta cuenta solo depende de las columnas de los extremos.
Como $b_j\le n/2$ para los centros binarios, resulta (3) por comparación con el máximo.
Las masas coinciden por conteo de pares de $Q$.
Se aplica el §2 a los centros binarios y a las entradas libres, con $c_j\ge c_{H-1}$ para $j<H$.
Si no hay rectas enteramente exteriores solo hace falta el tramo binario.

Las columnas libres tienen base cero y no se limita su cantidad.
El reparto conserva el multiconjunto global de partes positivas de base cero.
Se preservan también todas las entradas de base positiva de cada centro.
Esto da la serie, la ventana y el grado de los maximales por [Columnas de rayos, §2](COLUMNAS_RAYOS.md).
Por tanto vale Stanley en estos casos. $\square$

## 4. Control

El [programa](control_capas_del_hueco.py) generó el [registro](capas_del_hueco.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_capas_del_hueco.py
~~~

Se enumeraron todos los pares de estados hasta siete filas y los histogramas de coste positivo que satisfacen (1) o el criterio especial (2).
Hubo 5.603 pruebas, incluidas siete con altura máxima tres.
También se tomaron 80 tablas con 18, 40, 81 y 110 filas y cargas binarias fijadas.
Se completó el tramo binario por suavizado y se ensayaron 449 histogramas libres adicionales con alturas máximas entre dos y nueve.
En todos los casos se comprobaron las diferencias de prefijos, las dos cotas de cantidad de columnas libres, el histograma y el estado final.
Estos datos no intervienen en la prueba.
