# Ancho por incidencias y separación de varios grupos por franjas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Suficiencia del ancho por incidencias

Trabajamos con [Suavizado por colores](SUAVIZADO_POR_COLORES.md), §§1–4.
En un matroide simple $N$ de rango tres hay al menos dos centros de pesos enteros positivos arbitrarios y $n\ge2$ exteriores de un peso entero positivo común.
Ninguna recta por un exterior contiene dos centros.
Si los centros tienen rango tres, suponemos dada la certificación con orden de pesos y proyección del §4 de esa nota.

Tomamos todas las rectas de la restricción exterior $Q$, incluidas las parejas.
Cada recta tiene como base el peso de su centro si lo tiene en $N$, o cero.
Una base positiva se identifica por el valor numérico del peso, aunque haya varios centros que lo tengan.
Partimos las rectas en grupos de base constante.
Se permiten varios grupos de la misma base.
No se exige que las rectas del grupo estén asignadas a centros distintos o coincidentes de un modo particular.

Para cada grupo $g$ no vacío ponga
$$
       I_g=\sum_{L\in g}|L|,\qquad H_g=\max_{L\in g}|L|-1 .
$$
Elija enteros
$$
                         m_g\ge\lceil I_g/n\rceil .                             \tag{1}
$$
Para cada base positiva la suma de los anchos elegidos no debe superar el número de centros de ese peso.
Si se forma un solo grupo por base positiva el ancho mínimo siempre cabe, por disjunción de las rectas exteriores de un mismo centro.
Para la base cero los anchos son libres.

El grupo $g$ pide $m_g$ columnas, con una entrada de cada valor $1,\ldots,|L|-1$ por recta, en conjunto.
Sobran sitios para completar con ceros por (1).
Sea $c_{g,j}$ la cantidad pedida de valor $j$.
Para $j\ge1$ es la cantidad de rectas de tamaño al menos $j+1$ del grupo.

**Lema candidato a mano.**
La condición de masa de Suavizado siempre vale sobre las filas $r=0,\ldots,n-1$ con estado inicial nulo y estado final $r$.

**Prueba.**
Fije los topes $j_g\in[0,H_g]$ enteros de la condición de masa.
Para una recta del grupo $g$ de tamaño $l$ defina
$$
         x_L=\min(1,j_g/(l-1)),\quad M_L=\binom l2,\quad
         \phi_l(x)=x\left(2-\frac1l-\left(1-\frac1l\right)x\right).
$$
El pedido de la recta tras recortar cada entrada en $j_g$ vale $M_L\phi_l(x_L)$.
Como $0\le x_L\le1$ y $l\le n$, se tiene $\phi_l(x_L)\le\phi_n(x_L)$.

Las masas $M_L$ suman $\binom n2$.
Sea $\bar x$ la media de $x_L$ ponderada por estas masas.
Por concavidad el pedido total recortado es a lo sumo
$$
                  \binom n2\phi_n(\bar x)
                  =\frac{z(2n-1-z)}2,\qquad z=(n-1)\bar x .
$$
Por (1) se tiene
$$
          z=\frac1n\sum_L |L|\min(j_{g(L)},|L|-1)
                 \le\sum_g m_g j_g .
$$
La función $z(2n-1-z)/2$ crece en $[0,n-1]$ y en los enteros del intervalo coincide con $\sum_r\min(r,z)$.
Podemos elevar $z$ al tope entero $\min(n-1,\sum_g m_g j_g)$.
Resulta la condición pedida. $\square$

En particular, en el §4 de Suavizado se pueden elegir los anchos por (1), reemplazando todas las asignaciones de rectas a columnas, incluso para la base cero.

## 2. Elegir varios grupos para el primer tramo

Elegimos un conjunto de grupos iniciales.
Los demás quedan para el segundo tramo.
Para cada grupo inicial use la construcción de [Diseños uniformes, §2](DISENOS_UNIFORMES.md) con $h=m_g$, $H=H_g$ y sus frecuencias $c_{g,v}$.
En detalle, para cada nivel $j$ se reparten
$$
                          b_{g,j}=\sum_{v\ge j}c_{g,v}
$$
unidades en $m_g$ longitudes.
Se toman tantos enteros positivos distintos como sea posible y se eligen lo más próximos entre sí según el §2 citado.
Se completa con ceros.
Exigimos que al concatenar los bloques en orden creciente de $j$ las longitudes sean menores que $n$ y decrezcan estrictamente hasta los ceros terminales.
Se asignan por posición del bloque a las columnas de ese grupo.
Esta condición es automática si $m_g=1$, porque los $b_{g,j}$ entonces decrecen estrictamente y $b_{g,1}\le n-1$.

Llame $X$ al multiconjunto de todas las longitudes positivas de esos grupos.
Retenemos en cada columna sus longitudes con la asignación anterior.
Un salto de longitud $x$ agrega uno en las últimas $x$ filas.

Cuando hay dos longitudes iguales $x$, se permite reemplazarlas por $x-1,x+1$ y omitir el cero.
Se llama disparo a este paso.
Se puede llegar por disparos a un conjunto $S$ sin repeticiones.
Esto se prueba en el §3 y no se alcanzará la posición $n$.

Necesitamos una realización del primer tramo que termine en el estado
$$
                        A_r=\#\{x\in S:x\ge n-r\}.
$$
Sirve cualquiera de los dos criterios siguientes.
El orden de las columnas y el del tramo restante deben respetar, después de reinsertar las columnas nulas, el orden de pesos requerido si los centros tienen rango tres.

- **Franjas.** Elija una ejecución de disparos completos sobre $X$ hasta obtener $S$.
  Pida que en cada intervalo cerrado entre longitudes consecutivas de una misma columna haya una posición donde nunca se disparó.
  Entonces se realiza el primer tramo en cualquier orden de sus columnas.
- **Inserciones sucesivas.** En el orden deseado de las columnas, parta de un conjunto vacío.
  Para cada longitud $x$ de la columna siguiente tome los lugares libres $L\le x\le R$ más próximos, incluyendo el cero como siempre libre.
  Pida $R<n$ e intervalos $[L,R]$ disjuntos dentro de esa columna.
  Si $x$ está libre, agréguelo.
  En otro caso sustituya $L+R-x$ por $L,R$ omitiendo el cero.
  Haga este cambio para todas las longitudes de la columna y continúe.

En el primer criterio se aplica [Bandas de saltos](BANDAS_SALTOS.md), §§1–2, a la construcción por intervalos, antes de tratar cualquier resto binario.
En efecto se cortan intervalos en posiciones que nunca dispararon.
Tales posiciones no transfirieron fichas y a lo sumo recibieron una.
Cada intervalo conserva la suma, sus longitudes finales distintas mayorizan a las iniciales y solo la franja inferior puede perder fichas por el cero.
Ninguna columna tiene dos longitudes positivas en la misma franja.
Así el lema de bandas realiza los márgenes y el estado $S$.
En el segundo criterio se usa [Dos pilas de saltos](DOS_PILAS_DE_SALTOS.md), §3.
Cada inserción resulta de disparos y tiene soporte binario que contiene las últimas $L$ posiciones y está contenido en las últimas $R$.
La disjunción de intervalos da anidamiento dentro de una columna.
En ambos criterios se conserva el histograma de cada grupo.

## 3. Las condiciones de masa que quedan

**Lema candidato a mano.**
Cualquier estado $A$ procedente de una estabilización de $X$ como en el §2 deja válidas las condiciones de masa de los grupos restantes con hueco $d_r=r-A_r$.

**Prueba.**
Por el §1 y el §2 de Suavizado existe una tabla agregada con los grupos iniciales primero.
Cada columna agregada $V$ de esta tabla es no negativa, empieza en cero y tiene pasos en $\{-1,0,1\}$, por ser la diferencia de dos estados.
Para su propio grupo cumple
$$
                  \sum_r(V_r-jm_g)^+\le\sum_{v>j}(v-j)c_{g,v}.
$$
Sea $A'$ el estado al terminar todos los grupos iniciales en esa tabla agregada.

En cada grupo inicial, la columna agregada ordenada que resulta de sus bloques antes de disparar mayoriza a $V$.
En efecto, para todo entero $k\ge1$ con $\sum_r(V_r-k)^+>0$ hay una fila con $V_r=k$, porque los pasos ascendentes son de uno y se parte de cero.
Esta es la única propiedad de los estados usada en la comparación por segundas diferencias en Diseños uniformes, §2, además de las cotas en los múltiplos de $m_g$ y la igualdad de masas.
La comparación da que para cada $v$ la suma de las últimas $v$ posiciones de la columna ordenada domina la suma de las $v$ mayores de $V$, incluso si $V$ tiene descensos.

Sumando sobre los grupos iniciales se obtiene
$$
             U(v):=\sum_{x\in X}\min(v,x)
                      \ \ge\ \sum_{r=n-v}^{n-1}A'_r\qquad(0\le v\le n).         \tag{2}
$$
Un disparo en $x$ baja solo $U(x)$ en uno.
Antes del disparo la segunda diferencia $2U(x)-U(x-1)-U(x+1)$ es al menos dos.
La misma diferencia en el lado derecho de (2) es a lo sumo uno por ser $A'$ un estado.
Así la comparación era estricta en $x$ y se conserva después del disparo.

No se puede crear una longitud $n$.
En efecto en $v=n-1$ el lado derecho ya es toda la masa por $A'_0=0$, y el izquierdo sería menor si hubiera una longitud $n$.
Además la suma de los $U(v)$ baja en cada paso, luego todo proceso que dispare mientras queden coincidencias termina.
Esto justifica la estabilización del §2.
Al terminar, (2) afirma que $A$ mayoriza a $A'$.

Por lo tanto $r-A'_r$ mayoriza a $r-A_r$, pues ambos son no decrecientes.
El primer hueco cumple la condición de masa para todos los grupos restantes, como se deduce de las desigualdades de exceso de cada columna agregada restante.
En efecto, al recortar en $j_g$ el pedido del grupo se obtiene un número a lo sumo igual a la suma de su columna recortada en $m_gj_g$.
En cada fila las cantidades así recortadas suman a lo sumo el hueco recortado en $\sum_g m_gj_g$.
Al pasar al segundo hueco ninguna de las sumas de huecos recortados disminuye por mayorización.
Esto prueba el lema. $\square$

## 4. Conclusión y familia

Use cualquiera de las dos condiciones del §2.
Ponga $S_0=\sum_g H_g$ sobre los grupos restantes y $d_r=r-A_r$.
Para cada uno de esos grupos, sea $W_g$ la suma de las $m_g+S_0-2$ mayores frecuencias de los valores positivos distintos de $d$.
Complete con ceros cuando haga falta.

**Teorema candidato a mano.**
Si
$$
                    c_{g,j}\ge W_g\quad(1\le j<H_g)
$$
en cada grupo restante, vale Stanley en este marco.
También basta reemplazar $W_g$ por $m_g+S_0-2+|S|$.
En efecto $d$ se detiene en exactamente $|S|$ pasos.

Por el §3 se cumple la condición de masa y por el §3 de Suavizado se completa la tabla.
Si no quedan grupos, el estado del primer tramo es el final por igualdad de masas.
Agregue las columnas nulas requeridas.
La tabla conserva los multiconjuntos por base y los prefijos cumplen la regla de estados.
Se concluye como en el §4 de Suavizado. $\square$

**Ejemplo.**
En un plano afín de orden $t$ tome $p$ direcciones con $p\ge2$ y $t\ge2p+2$.
Elija $c$ con $2p\le c<t$.
Coloque un nuevo centro por dirección elegida, incidente con $c$ rectas arbitrarias de ella.
Los centros están en una recta común y tienen pesos propios arbitrarios.
Los puntos afines tienen un peso común arbitrario.
De las direcciones no elegidas conserve enteras al menos $p+2$.
En cada otra dirección no elegida se permite sustituir todas sus rectas por todas sus parejas.
Complete las incidencias restantes por parejas.
Cada par de puntos está en una única recta y dos rectas largas comparten a lo sumo un punto.
Esto define una geometría simple de rango tres.

Cada dirección elegida forma un grupo inicial de ancho uno y da los saltos $c,2c,\ldots,(t-1)c$.
Al insertar las $p$ columnas, después de $i$ de ellas hay $i$ posiciones ocupadas cerca de cada múltiplo, a distancia a lo sumo $i-1$ cuando $i>0$.
Las siguientes posiciones libres quedan a distancia a lo sumo $i$.
Los intervalos resultan disjuntos pues $2i<c$ para $i<p$.
Todos quedan dentro de $1,\ldots,t^2-1$.
Se obtiene $|S|=p(t-1)$.

Agrupe las rectas sin centro de tamaño $t$ y, aparte, sus parejas si las hay.
La cantidad $D$ de las de tamaño $t$ alcanza $t(p+2)$ y es a lo sumo $t(t+1)$.
Para las largas use ancho $\lceil D/t\rceil\le t+1$ y para las parejas el de (1).
Entonces $S_0\le t$ y
$$
       m_g+S_0-2+|S|\le 2t-1+p(t-1)<t(p+2)
$$
para el grupo de rectas largas.
Los centros quedan cubiertos aun cuando todos sus pesos son distintos.
En ese caso la condición simultánea del §3 de Suavizado aplicada desde el inicio falla en los centros, pues tienen solo $c<t$ copias de cada valor interno y hay por lo menos $p+1$ grupos de altura $t-1$.

## 5. Control

El [programa](control_ancho_por_incidencias.py) produce el [registro](ancho_por_incidencias.log).
Tomé listas de tamaños $l$ con suma de $\binom l2$ igual a $\binom n2$ para $3\le n\le12$ y varias reparticiones en grupos.
No se exige realización geométrica.
Se verificaron 7.386 perfiles de grupos con todas las elecciones de topes de la condición de masa.
En 2.819 casos se cumplieron las hipótesis sobre las longitudes de los bloques al apartar el grupo final.
Se comprobaron la estabilización y las condiciones de masa para el hueco resultante, incluso en 2.697 casos con disparos.
En los casos que admitieron las respectivas construcciones se armaron las tablas del primer tramo y se comprobaron los prefijos y las cargas por columna.
Se realizaron 209 construcciones por inserciones y 144 por franjas.

También se ensayaron 292 elecciones de parámetros de la familia afín de órdenes $7,8,9,11,13,16,17$.
Se comprobaron las dos construcciones del primer tramo, la condición de masa del resto y la cota de frecuencias.
Estos cálculos no intervienen en la prueba.
