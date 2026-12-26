# Máscaras por nivel y una cota cuadrática para dos pesos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con $m\ge2$ centros de peso común $a$ y
$n$ exteriores de peso común $w$. Ambos pesos son enteros positivos
arbitrarios. Ninguna recta por un exterior contiene dos centros.

**Teorema candidato a mano.** Si las rectas de la restricción exterior
tienen tamaño a lo sumo $K$, con $K\ge2$ entero y
$$
                               n\ge128K^2,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

No hay condición adicional sobre el número de centros.
Se admite rango tres en los centros.
Esto mejora el umbral de [Rectas acotadas por color](RECTAS_ACOTADAS_POR_COLOR.md).
La idea es permitir que un valor grande solo se use en una parte de las
columnas de su color. Así la condición de frecuencia de
[Suavizado por colores](SUAVIZADO_POR_COLORES.md) puede depender del
ancho utilizado en el nivel siguiente.

## 2. Interpolación con máscaras

Use los estados $A\le B$ del §1 de Suavizado, de longitud $n$,
con hueco $d_r=B_r-A_r$. Un estado empieza en cero y tiene pasos cero o uno.
Se piden columnas enteras no negativas que sumadas a $A$ den $B$ y
que produzcan un estado después de cada prefijo de columnas.

Cada grupo $g$ tiene altura $H_g$ y anchos enteros
$$
                      m_{g,1}\ge\cdots\ge m_{g,H_g}\ge1 .
$$
Hay $m_{g,1}$ columnas del grupo, llamadas letras. Se fija cualquier
orden de todas las letras, incluso intercalando los grupos.
La máscara del nivel $j$ de $g$ permite alcanzar valor $j$ solo en las
primeras $m_{g,j}$ letras del grupo en ese orden.

En cada grupo se piden $c_{g,i}$ entradas de valor $i$ para $1\le i\le H_g$,
completando con ceros. Sean $b_{g,j}=\sum_{i\ge j}c_{g,i}$ y
$P=\sum_g H_g$. Se pide igualdad de masas $\sum_{g,j}b_{g,j}=\sum_r d_r$.
Para cada conjunto $J$ de pares de grupo y nivel exija
$$
       \sum_{(g,j)\in J}b_{g,j}
         \le \sum_r\min\left(d_r,\sum_{(g,j)\in J}m_{g,j}\right).       \tag{1}
$$
Ahora se usan todos los subconjuntos, pues los anchos pueden ser distintos.

Para $j<H_g$ sea $W_{g,j}$ la suma de las $m_{g,j+1}+P-2$ mayores
frecuencias de valores positivos distintos de $d$, completando con ceros.
Pedimos
$$
             \frac{m_{g,j+1}}{m_{g,j}} b_{g,j}-b_{g,j+1}
                             \ge W_{g,j}.                            \tag{2}
$$

**Lema candidato a mano.** Con (1) y (2) existe la tabla con el orden y las
máscaras prescritos.

**Prueba.** La red de Suavizado, §3, tiene ahora solo $m_{g,j}$ aristas
de coste por fila hacia el destino $(g,j)$, una por letra permitida en
ese nivel, cada una de capacidad uno. Los cortes de la red sin aristas
auxiliares dan exactamente (1) al elegir el conjunto de destinos del lado
del sumidero. Por tanto pasa toda la masa.
Añada las aristas auxiliares entre niveles consecutivos de cada grupo
en orden creciente, con coste $-1$ y capacidad superior a la masa total.
Para la letra de posición global $a$ escoja el coste
$2(2M a^2+a)$ en todas sus aristas de entrada a destinos,
donde $M$ es el número total de letras.

En un flujo entero de coste mínimo, use las distancias residuales de
Suavizado para formar los precios de las copias de cada letra.
Cada fila elige $d_r$ copias de menor precio, admitiendo desempates.
Las copias de una letra siguen en orden estricto de nivel.
Sea $b'_{g,j}$ la cantidad de copias de nivel $j$ elegidas en el grupo $g$.
En un grupo fijo omitimos $g$ y escribimos
$$
                    F_j=\sum_{i>j}(b'_i-b_i) .
$$
Los dos extremos de $F$ son nulos y $F_j$ es el opuesto del flujo auxiliar
desde $j$ hasta $j+1$. Si hay mínimo negativo en $j$, se tiene
$b'_j\ge b_j$ y $b'_{j+1}\le b_{j+1}$, pues $b'_i-b_i=F_{i-1}-F_i$.

Solo $m_{j+1}$ de las letras de nivel $j$ poseen la copia siguiente.
Son precisamente las de menor precio entre esas $m_j$ letras a nivel
$j$, por la elección de costes. Reciben en total al menos
$(m_{j+1}/m_j)b'_j$ selecciones de ese nivel, por comparación con la media.
En efecto, si se elige en una fila una letra del nivel, en esa misma fila
se eligen todas las letras anteriores del grupo en ese nivel.

En las letras con ambas copias, sus precios de niveles $j,j+1$ distan
exactamente uno por el flujo auxiliar positivo.
La cuenta de intervalos de Suavizado da a lo sumo $W_{g,j}$
selecciones de la primera sin la segunda. En detalle, los
$m_{j+1}$ intervalos cerrados son disjuntos.
De cada uno de los $P-2$ índices ajenos al par entra como máximo una
copia en la unión, por las diferencias orientadas distintas y pares de
los costes. Una letra no intercala una de sus propias copias por el orden
estricto. Las letras sin copia siguiente tampoco intercalan su copia
de nivel $j$ pues los costes en ese nivel están separados por más de uno.
Así, incluso variando los desempates, hay a lo sumo $m_{j+1}+P-2$
longitudes de prefijo que separan algún par, y cada fila separa como máximo uno.

Se sigue que
$$
 b_{j+1}\ \ge\ b'_{j+1}
 \ \ge\ \frac{m_{j+1}}{m_j}b'_j-W_{g,j}
 \ \ge\ \frac{m_{j+1}}{m_j}b_j-W_{g,j}
 \ \ge\ b_{j+1}.
$$
Hay igualdad, de modo que los dos vecinos de $F_j$ tienen el mismo mínimo.
La propagación a un extremo es imposible. No hay flujo auxiliar y los
totales por índice son correctos.
Se ajustan los empates por clases de igual precio como en Suavizado, §3.
No se agregan copias a ninguna letra y se conservan los totales por copia.
La prueba de los estados usa únicamente el orden estricto dentro de cada
letra y el hecho de que el hueco varía a lo sumo una unidad. Se obtienen
así las máscaras y los histogramas. $\square$

## 3. Dos columnas apartadas

Como en [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md), §2,
necesitamos una tabla desde cero hasta el estado $r$, $0\le r<n$.
Una recta exterior de tamaño $h+1$ aporta una copia de $1,\ldots,h$.
Se pide el histograma total de las rectas marcadas, las que en $N$
contienen centro, en hasta $m$ columnas del color uno. Se completan con
columnas nulas. Las demás rectas dan el histograma del color cero,
sin límite de ancho.

Aparte una columna marcada $A$ al inicio y otra de color cero $C$ al final.
Cada una irá ordenada de menor a mayor con ceros iniciales.
Damos una regla por color. Sea $c_v$ el número de rectas de ese color con
al menos $v+1$ puntos exteriores, $1\le v<K$. Es la frecuencia solicitada.
Por disjunción de los rayos del mismo centro, para el color uno se tiene
$$
                           \sum_v c_v+c_1\le nm .                     \tag{3}
$$
Ponga $L=16K$ y $H=\max(\{0\}\cup\{v:c_v>L\})$.
En la columna apartada ponga todas las entradas de valor mayor que $H$ y
una entrada de cada valor desde uno hasta $H$. Use $f_v$ para las cantidades
apartadas y $c'_v=c_v-f_v$ para las restantes.
Este primer retiro deja $c'_v\ge L$ para $v\le H$ y nada por encima.
Pide menos de $K L$ posiciones positivas.
El color cero se detiene aquí.

En el color uno siga elevando $f$ por el procedimiento siguiente, manteniendo
$\sum f_v+f_1\le n$. Si $H=0$ o el máximo de $c'$ no supera $L$, termine.
En otro caso reste uno a **todas** las frecuencias máximas de $c'$ y añada
las entradas correspondientes a la columna apartada, salvo si la operación
viola la cota indicada, en cuyo caso termine antes de ella.
Esto conserva $c'$ no creciente y con $c'_v\ge L$ para $v\le H$.
También $f_1,\ldots,f_H$ siguen no crecientes, pues se agrega en un prefijo.
Se cumple
$$
                         \sum_v c'_v+c'_1\le n(m-1)+K                 \tag{4}
$$
en este color. Si se terminó por la cota de la columna, la operación omitida
aumentaba $\sum f_v+f_1$ en a lo sumo $K$ y basta (3). Si se terminó por
las frecuencias, el lado izquierdo no supera $K L<n$.

Ambas columnas son estados. En efecto las entradas apartadas incluyen
todos los valores hasta el máximo y hay lugar para al menos un cero,
también si algún color se omite.
Para cada columna apartada $X=A,C$ y cada $i$ se tiene
$$
                         2\sum_{r=0}^i X_r\le(i+1)X_i .               \tag{5}
$$
Hasta el nivel $H$ las frecuencias son no crecientes, incluidos los ceros.
Para un último nivel $v>H$ del prefijo, los niveles hasta $H$ aportan
al menos $n-KL$ términos de media a lo sumo $H/2$.
Hay a lo sumo $(v-H)L$ términos mayores, ninguno mayor que $v$.
Su exceso conjunto sobre la media $v/2$ no supera $(v-H)Lv/2$.
Basta el margen $(n-KL)(v-H)/2$ de los otros.

Entre $A$ y $B_r=r-C_r$ ponga $d_r=r-A_r-C_r$ y
$$
                  D=2\sum_r d_r/n\ge n-1-4K .
$$
Hasta el primer valor positivo de $C$, sin incluirlo, el hueco es no
decreciente. Desde allí se tiene $r\ge n-KL$ y $d_r\ge r/2$.
En particular el hueco es no negativo.

**Cota de exceso.** Se tiene $\max d_r\le D$ y
$$
         W(t)=\sum_r(d_r-t)^+\le\frac{n(D-t)(D+1-t)}{2(D+1)}
                       \qquad(0\le t\le D,\ t\ {\rm entero}).         \tag{6}
$$
Por (5) resulta $2\sum_{r<i}d_r\ge(i-1)d_i$.
Tome $i$ en un máximo. Después de $i$ cada valor es al menos $d_i/2$,
por monotonía mientras $C$ no empezó y por $r/2\ge d_i/2$ luego.
Sumando se obtiene la cota del máximo.

Para un umbral entero $t$ inferior al máximo, la primera fila activa
$d_i>t$ tiene $d_i=t+1$ e $i\ge t+1$. Por lo anterior las filas anteriores
suman al menos $it/2$. Cada fila inactiva posterior a $i$ tiene valor al
menos $t/2$. Se obtiene como en [Dos extremos](DOS_EXTREMOS_DE_SALTOS.md),
§3, la recurrencia
$$
              (t+2)W(t)\le n(D-t)+tW(t+1).
$$
Así vale (6) por descenso desde la parte entera de $D$.


## 4. Elección de las máscaras

Cada color restante da un grupo, omitiéndolo si $H=0$.
En cada uno tome $b_j=\sum_{v\ge j}c'_v$ y
$$
                 I_j=b_j+jc'_j\le K b_j .
$$
Esto representa las incidencias de las listas de alturas al menos $j$
al recomponer el histograma con $c'_h-c'_{h+1}$ listas de altura $h$,
poniendo $c'_{H+1}=0$. En particular $I_j$ no crece al subir $j$.

Para el color cero use $m_1=\lceil I_1/n\rceil$.
En el uno tome el menor entre ese valor y $m-1$.
Ponga $p_j=m_j/b_j$ y para $j<H$ use
$$
 m_{j+1}=\max\left(
     \min\big(m_1,\lceil I_{j+1}/n\rceil\big),
     \left\lceil\frac{p_j}{1-p_j}(b_{j+1}+4K)\right\rceil
                 \right).                                            \tag{7}
$$
Justificamos que es posible en todos los niveles y que los anchos no aumentan.

Se mantiene la siguiente alternativa
$$
       m_j\le8K\quad\text{o}\quad
       p_j\le \frac K n\left(1-\frac1{2K}\right)^{-j}<\frac{2K}n.      \tag{8}
$$
Aquí $(1-1/(2K))^K>1/2$ por Bernoulli estricta.
En el inicio, si $m_1>8K$, basta $m_1-1\le K b_1/n$.
Suponga que vale (8). Se tiene $m_j+4K\le c'_j$.
Para el ancho pequeño basta $c'_j\ge16K$.
En el otro caso $m_j\le2K b_j/n\le2K^2 c'_j/n\le c'_j/64$.
Así $p_j<1$. El segundo término del máximo de (7) es a lo sumo $m_j$
porque $b_j-b_{j+1}=c'_j\ge m_j+4K$. El primero también lo es por la
monotonía de $I_j$ y la construcción.

Si $m_{j+1}>8K$, también $m_j>8K$. Escriba
$Q=(K/n)(1-1/(2K))^{-j}$.
Por (7) se tiene
$$
       m_{j+1}\le\frac Q{1-Q} b_{j+1} + 2 ,
$$
pues $Q\le2K/n\le 1/(64K)$ y $4KQ/(1-Q)<1$.
Absorba el sumando dos usando $2/m_{j+1}<1/(4K)$.
Se obtiene $p_{j+1}\le Q/(1-1/(2K))$ porque
$(1-Q)(1-1/(4K))\ge1-1/(2K)$. Vale (8).

El hueco alcanza al menos $n-1-2K$ en la última fila y pasa por todos
los valores entre cero y ese valor.
Por tanto quedan hasta $2K$ repeticiones adicionales.
Como la suma de las alturas de los grupos es menor que $2K$,
la condición (2) se deduce de
$$
       (m_{j+1}/m_j)b_j-b_{j+1}\ge m_{j+1}+4K,
$$
que es exactamente la desigualdad garantizada por el segundo término
de (7). Por otra parte, para cada grupo en todos sus niveles
$$
                  m_j\ge I_j/n-K/n .                                 \tag{9}
$$
La corrección solo se necesita para el color uno, por (4) y la cota
$m-1$ en el primer nivel.

## 5. Cortes de masa y conclusión

Sea $J$ cualquier conjunto de índices de grupo y nivel.
Ponga $t=\sum_{(g,j)\in J} m_{g,j}$ y $S=nD/2$.
El caso $t=0$ es inmediato. Si $t\ge\max d_r$ hay capacidad total.
Suponga $0<t<\max d_r$ y escriba $v=t/D$.

Para cada lista recompuesta de altura $h$, sea $j'$ el número de índices
de $J$ en su grupo con nivel a lo sumo $h$.
Ponga $x_i=j'/h$ para esa lista $i$. Su aporte a la demanda del corte
es a lo sumo el de los primeros $j'$ niveles, puesto que las contribuciones
son $h,h-1,\ldots,1$. Por tanto no supera
$$
      \binom{h+1}2 G_h(x_i),\qquad
      G_u(x)=2x-x^2-\frac{x(1-x)}{u+1}.
$$
Sea $x$ la media de los $x_i$ con pesos $\binom{h+1}2/S$.
La demanda total dividida por $S$ es a lo sumo $G_{K-1}(x)$ por
monotonía en la altura y concavidad.
La capacidad dividida por $S$ es al menos $G_D(v)$ por (6).
Si $x\le v$ ya se tiene el corte, pues $D\ge K-1$.

Suponga $x>v$. Se tiene
$$
           Dx=\sum_{(g,j)\in J}I_{g,j}/n,
           \qquad D(x-v)\le \min(t,K)K/n .
$$
La igualdad suma cada incidencia de lista una vez por nivel elegido que
la toca. La cota usa (9), porque hay a lo sumo $K$ índices con corrección
y todo ancho es al menos uno. Se deduce
$$
            x-v\le vK/n,\qquad 1-v\le 2(1-x) .
$$
En efecto, $D(x-v)\le K^2/n<1/2$ y $D(1-v)=D-t\ge1$ por el máximo entero.
Entonces $G_D'(v)\le 2(1-v)+1/(D+1)\le3(1-v)$. Así
$$
 \begin{aligned}
 G_D(x)-G_D(v)
   &\le 6x(1-x)K/n\\
   &\le x(1-x)\left(\frac1K-\frac1{D+1}\right)
       =G_D(x)-G_{K-1}(x).
 \end{aligned}
$$
Esto prueba (1) aun con el déficit del ancho marcado.

La masa total del hueco coincide con el pedido porque cada recta de
tamaño $h+1$ aporta $\binom{h+1}2$ unidades antes de apartar las columnas,
y cada pareja exterior pertenece a una recta.
El §2 da los estados entre $A$ y $B$. El primer paso usa $A$ y el último
usa $C$. Queda la tabla del §3 con hasta $m$ columnas marcadas.
El criterio de Reparto global concluye. $\square$


## 6. Controles

[Programa](control_mascaras_por_nivel.py) y [registro](mascaras_por_nivel.log).
Se usó Python 3.12 con aserciones activas.

- Para el §2 se ensayaron seis pares de máscaras, con $3\le n\le7$,
  estado inicial nulo y final $r$. Se enumeraron todos los pedidos por nivel
  que cumplen (1), (2) y la igualdad de masas.
  En 64 de los 92 pedidos el primer grupo necesita su máxima altura.
  Se comprobó la realización por cadenas de estados, con cada orden de
  columnas, en 580 combinaciones de pedido y orden.
- Se probaron 378 perfiles numéricos, contando repeticiones, con
  $2\le K\le8$ y $n$ entre $128K^2$ y $128K^2+K-1$.
  El programa ejecuta varias igualaciones de frecuencias en un solo paso
  hasta el siguiente empate o hasta agotar el espacio.
  Comprueba la cota de los prefijos, los anchos, (2) y todos los cortes
  por subconjuntos de niveles, 266.574 en total.
  En 414 grupos el último ancho fue menor que el inicial.
  En 20 casos fue necesario admitir el déficit de (9).
  Los perfiles usan el balance de parejas y las incidencias, sin hipótesis
  de realización geométrica.

Estos datos no intervienen en los argumentos a mano.

[Revisión independiente](REVISION_MASCARAS_POR_NIVEL.md).
