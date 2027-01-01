# Compensar los cambios de símbolo con dos columnas o dos filas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos el marco de [ROTACION_CUADRADOS, §4.1](ROTACION_CUADRADOS.md). En rango tres simple las únicas rectas de más de dos puntos son ternas de una fila de $P$, una columna de $X$ y un símbolo de $Y$. Cada una de las $s\ge2$ filas empareja perfectamente las $t\ge2$ columnas con los $t$ símbolos. Puede haber puntos sin ternas fuera de estas clases. Los pesos son enteros positivos. Escribimos $v_1\le\cdots\le v_t$ para los pesos ordenados de los símbolos. Sean
$$
 \Delta=v_t-v_1,\quad
 C=\sum_{j=1}^{\lfloor t/2\rfloor}(v_{t+1-j}-v_j),\quad
 K=\min\left\{C,\ \Delta\big(1+\sqrt{(t-2)\log(2st)}\big)\right\}
$$
con logaritmo natural. Para dos subconjuntos de símbolos de igual cardinal, la diferencia entre las sumas de pesos tiene módulo a lo sumo $C$. En efecto para cardinal $j$ basta restar los $j$ menores de los $j$ mayores. El máximo está en la mitad.

**Teorema.** En cada uno de estos casos el vector $h$ del dual de la expansión es una O-sucesión pura.

1. Hay dos columnas cuyos pesos difieren en $d\ge K$. Todas las filas salvo a lo sumo una pesan al menos $d+K$.
2. Hay dos filas de pesos $a,a+d$ con $a\ge C$ y $d\ge C$. Las demás, salvo a lo sumo una, pesan al menos $d+C$.
3. Hay una fila de peso $d\ge C$. Las demás, salvo a lo sumo una, pesan al menos $d+C$.

No hay cota para la amplitud total de las columnas. En 2 y 3 todos sus pesos son libres. La prueba es a mano. Basta usar $C$ en lugar de $K$ para prescindir de §3. Por ejemplo, para símbolos de pesos $10,11,12,13,14$ se tiene $C=6$. Dos filas de pesos $30,36$ bastan si las otras tres pesan $1,12,13$. Las columnas pueden pesar $1,100,10^4,10^6,10^8$.

## 2. Intercambiar dos columnas

Borramos las filas en un orden fijo poniendo la posible excepción primero. En filas alternas usamos una lista alta y una baja. En la alta van primero la columna más pesada de las dos elegidas y al final la menor. En la baja se intercambian. Las demás columnas se ponen en el mismo orden en todas las filas. Cada columna lleva unido el símbolo de esa fila. Añadimos al final los puntos sin ternas ajenos a las tres clases, siempre iguales.

En cada prefijo interior de las $t$ parejas, la diferencia de masas de columnas entre alta y baja vale $d$. La diferencia de símbolos está en $[-C,C]$. En §3 veremos que se puede escoger el orden común interior para que esté en $[-K,K]$ en todas las comparaciones consecutivas. Así la diferencia total, alta menos baja, está entre cero y el peso del siguiente pivote. Los prefijos exteriores a esos cortes no cambian. Vale el lema de [ROTACION_CUADRADOS, §2](ROTACION_CUADRADOS.md), con el pivote al final al pasar de alta a baja y al principio en el sentido contrario. Se obtiene la conclusión.

## 3. Acotar los cambios en todas las filas a la vez

Sean $n=t-2$. Podemos suponer $n>0$ y $\Delta>0$. Permutamos al azar las $n$ columnas interiores con distribución uniforme, usando la misma permutación en todas las filas. Para una comparación consecutiva, la diferencia de símbolos tras la primera columna y $j$ interiores es
$$
 Z_j=e+\sum_{k=1}^j D_{\pi(k)},\qquad 0\le j\le n.
$$
Aquí $e$ es la diferencia entre los símbolos iniciales. Cada $D_l$ es la diferencia en una columna interior. Están en $[-\Delta,\Delta]$. Los valores $Z_0$ y $Z_n$ también lo están, pues el último es el opuesto de la diferencia de símbolos finales. La esperanza de $Z_j$ interpola linealmente entre ellos.

Para $0<j<n$ y $u>0$ probamos
$$
 \Pr\big(|Z_j-\mathbb E Z_j|\ge u\big)\le 2\exp(-u^2/(n\Delta^2)).
$$
Podemos trabajar con la suma de las primeras $j$ entradas o con la de las $n-j$ últimas cambiada de signo, pues la suma completa es fija. Sea $m=\min(j,n-j)$. Revelamos en orden las $m$ entradas elegidas. En el paso $k$ el cambio en la esperanza condicional de la suma es
$$
 \frac{n-m}{n-k}(D-\bar D),
$$
con $D$ el valor revelado y $\bar D$ la media pendiente antes de revelarlo, usando los signos correspondientes. La fórmula sale de reemplazar la media pendiente de los $m-k$ términos futuros. El cambio tiene media condicional cero y recorre un intervalo de longitud a lo sumo $2\Delta$.

Para un cambio $W$ así, el logaritmo de la media condicional de $\exp(\lambda W)$ vale cero en cero y tiene derivada cero allí. Su segunda derivada es la varianza con probabilidades proporcionales a las originales multiplicadas por $\exp(\lambda W)$. Es a lo sumo $\Delta^2$, por el error cuadrático respecto del centro del intervalo. Por integración se obtiene la cota $\lambda^2\Delta^2/2$ para el logaritmo. Iteramos la cota exponencial condicionando desde el último paso. La probabilidad de superar $u$ en un sentido es a lo sumo
$$
 \exp(-\lambda u+m\lambda^2\Delta^2/2)
$$
para $\lambda>0$. Tomamos $\lambda=u/(m\Delta^2)$ y usamos $2m\le n$. Sumamos los dos sentidos.

Con $u=\Delta\sqrt{n\log(2st)}$ el fallo por comparación y prefijo tiene probabilidad a lo sumo $1/(st)$. Hay menos de $st$ pruebas. Por tanto existe una misma elección que sirve en todas las filas. Esto da la cota del §2 junto a la cota determinista $C$.

## 4. Intercambiar dos pivotes futuros

Para el caso 2 llamamos $A,B$ a las filas de pesos $a,a+d$. Las borramos en ese orden al final. Antes van las demás, con la posible excepción primero. Ordenamos las columnas por **peso creciente del símbolo en la fila $A$**. Usamos ese orden en todas las filas. La lista de parejas de $A$ tiene por tanto cada prefijo de masa menor o igual a los correspondientes de cualquier otra fila. La diferencia es a lo sumo $C$. También se usa esta cota en módulo entre dos filas cualesquiera. Incorporamos los puntos libres al final de cada lista de parejas, como en §2. A esta lista ampliada la llamamos núcleo.

En los pisos anteriores al de $A$ ponemos
$$
 (B,\ \text{núcleo},\ A)\quad\text{en los altos},\qquad
 (A,\ \text{núcleo},\ B)\quad\text{en los bajos}.
$$
Se alternan y el último de estos pisos es alto. Las dos listas tienen la misma masa total. Entre una alta y una baja consecutivas, los prefijos desde el primer pivote incluido hasta antes del último difieren en $d$ más el cambio del núcleo. Así, alta menos baja está en $[0,d+C]$. Las demás filas futuras, distintas de $A,B$, se insertan en los extremos como en §2. Esto es exactamente la comparación de ROTACION_CUADRADOS, §2, aplicada a las listas que ya contienen a $A,B$. Su prueba solo usa las sumas parciales y que las filas por insertar sean partes individuales.

Al pasar del último alto al piso de $A$ desaparece $A$ del extremo derecho. Se conserva $B$ a la izquierda y luego se pone el núcleo de $A$. Los cortes nuevos tienen a distancia entre cero y $C\le a$ por encima los anteriores de igual índice. Al pasar al piso de $B$ desaparece $B$ del extremo izquierdo. El núcleo nuevo gana entre cero y $C$ respecto del de $A$. Por tanto los cortes viejos tras $B$ quedan a distancia entre $a+d-C$ y $a+d$ por encima de los nuevos. Si solo hay dos filas basta este último paso. Después se termina como en ROTACION_CUADRADOS, §2, borrando un máximo del conjunto restante.

## 5. Un solo pivote futuro

Para el caso 3 dejamos la fila de peso $d$ para el final. Ordenamos las columnas por peso creciente del símbolo en la **penúltima** fila. En las filas anteriores a la última alternamos la lista alta con ese pivote al principio y la baja con él al final. La penúltima es alta. Para comparar prefijos usamos un cero al final de la alta y otro cero al comienzo de la baja. En el tramo central la diferencia alta menos baja es $d$ más el cambio del núcleo. Los extremos dan cero. Valen las mismas inserciones anteriores con cota $d+C$. Al borrar la última fila se usa la comparación desde la penúltima, cuyos prefijos del núcleo son mínimos. Alcanza $d\ge C$. Esto completa la prueba. $\square$

## 6. Por qué se eligió el orden de salida

Intercambiar las reservas y conservar un orden cualquiera de columnas puede fallar en la salida. Sean tres columnas de peso 100 y tres símbolos de pesos $1,2,3$. Usemos las filas cíclicas $(1,2,3),(2,3,1),(3,1,2)$ y pivotes de pesos $4,5,7$. Aquí $C=2$. En el último alto antes de la fila de peso 5 tenemos a la izquierda el pivote de peso 7. El primer corte después de una pareja vale 108. En la fila siguiente vale 109. Su ventana $[109,114]$ no contiene corte anterior. Ordenar según la fila de peso 5 evita este problema.

[Revisión independiente](REVISION_DIFERENCIA_CUADRADOS.md).
