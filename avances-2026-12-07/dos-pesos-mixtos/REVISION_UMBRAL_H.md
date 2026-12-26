# Revisión del umbral efectivo para H

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Verifiqué a mano la reducción de [UMBRAL_H](UMBRAL_H.md). Si H falla, se cumplen simultáneamente las cotas del teorema, en particular $4\le B\le J<2025$. El control no decide los casos que quedan en ese intervalo.

## 1. Hipótesis y listas

Por [SALIDAS_H](SALIDAS_H.md) y [EXTERIOR_H](EXTERIOR_H.md) basta considerar $Q$ de rango tres, $H\ge4$ y $H_2\ge B+2$. Hay al menos $H$ rayos. La [dilatación](../h-salto/ASINTOTICO.md) permite trabajar con peso exterior uno.

En el primer tablero distingo dos casos.

- Si $A\ge H$, se usa [FINAL_RAYOS](FINAL_RAYOS.md) con $A$ copias de $W-A$. La lista conserva todas las exteriores. Aquí $M=H$ y $L=H_2$.
- Si $A<H$, se quita una exterior máxima y se incorpora $A$ a la lista. Para $A=1$ se puede contar como dato formal de aporte cero. Quedan al menos $H-1$ copias de $W-H$. Aquí $M=\max(A,H_2)$ y $L=\min(A,H_2)$.

En ambos casos hay $J+1=M-1$ filas superiores suficientes de longitud $W-K$. La lista tiene máximo $M$ y dos entradas de tamaños $M,L$, contando empates. Esto es lo que requiere la separación de las salidas. Una tercera exterior podría superar a $L$ cuando $A<H_2$.

Los Corolarios 18 y 19 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) son aplicables con el primer rayo. En el segundo caso $\theta=M-1$ alcanza los tres mínimos exigidos. Para $i\le b$ se cumple la segunda alternativa por $D_i\ge W-K$. Para fallar la primera tienen que quedar dos rayos de tamaño al menos $i+2$ fuera del primero. Por tanto algún $b<i\le M-3$ exige $C\ge b+3$. Con $b=0$ terminaban todas las salidas. Así $1\le b\le B-3$ y $B\le H_2-2\le J$.

En el cuarto tablero $g_4\le B<H_2$. Se reemplaza $H$ o $A$ de la primera lista por $g_4$. Las demandas no crecen y $W-H\ge W-K$. Resulta $1\le b_4\le b$ bajo fallo y $B\le J_4\le J$.

## 2. Restricciones de los tableros

El cambio de EXTERIOR_H requiere $g_f\le H$, incluso si $A>H$. Se cumple en ambos usos. La cadena forzada retira también $z_1$, con desperdicio $z_1-z_2$. El margen es $e-1+[g_f\ge2]$. Si $z_1=W-H$, solo baja la multiplicidad superior. Para la lista reducida, las incidencias fuera de la exterior quitada dan la cota de los créditos. La unión de esa exterior, el mayor rayo distinto de $f$ y una recta máxima de la lista da $k\ge h+J'$ con los parámetros de EXTERIOR_H. En un fallo con $p'$ niveles y una copia libre de $k$ quedan al menos $p'-1$ filas menores. Por tanto no hay dos copias libres de $k$. La cuenta del área sigue siendo válida.

Dentro de cada tablero las filas del primer prefijo regular tienen igual longitud. El primer salto estricto solo puede aparecer después de la primera ronda. Para un prefijo $b'$ hay a lo sumo $\lceil\sqrt{b'\beta_1}\rceil-1$ de esos saltos por [SALIDAS_H, §3](SALIDAS_H.md). Esto compensa la posible unidad perdida del margen. Como $\beta_1\le e$, podemos usar $\sqrt{be}$ en la desigualdad estricta de fallo. En efecto, para enteros $e,T$, de $e<T+\lceil v\rceil$ resulta $e<T+v$. El redondeo se quita antes de pasar a las cotas reales.

El primer tablero tiene a lo sumo $u=B-1$ huecos. En el cuarto los $A-B$ inferiores carecen de una fila menor. La cota común $\Phi_b(u)\le J^{3/2}/2$ se obtiene maximizando $Js-2s^3/3$ sobre $s\ge0$.

## 3. Las dos cotas de fallo

En el primer tablero el segundo y el tercer rayo dejan a lo sumo $B-C$ huecos iniciales seguidos de huecos separados por al menos dos. Se obtiene $Z(j)\le\min(u,B-C+1+j)$. Ordenar las salidas iniciales para calcular su costo es válido por intercambio. Entre los pedidos crecientes hay a lo sumo $y$ diferencias de uno, pues el descenso $D_i-D_{i+1}$ cuenta al menos dos entradas para $i\le L-2$.

En el intervalo máximo $[a,w)$ de la prueba de SALIDAS_H, las $s$ reservas corresponden a pedidos distintos de al menos $a$ y menores que $\rho$. Así $\rho-a\ge2s-y$. Como $w-a\le 2s+B-C+1$, resulta $w-\rho\le B-C+1+y$. Con $s\le j$ y la cota de $Z(j)$ se descuenta $(b+1-\min(j,y))^+$ del costo $u$. El descuento básico sobre todos los índices suma $\binom{b+2}2$. El adicional en las primeras $n=J-b$ salidas es $G_y\ge G_0-ny$, con
$$
 G_0=\sum_{j=0}^{n-1}\min(j,b+1)
 =\binom n2-\binom{(n-b-1)^+}2 .
$$
Después del costo inicial, todas las reservas juntas agregan a lo sumo $nb+\binom b2=bJ-\binom{b+1}2$. Esto da (3).

En el cuarto tablero la diferencia entre la primera y la segunda cota de $Z(j)$ en §4 es $(b+3-C)/2\le0$. El cargo de reservas crece al cambiar $b_4$ por $b$ porque $b<J_4$. Si $H_2=M$, vale $A\le K-y$. Si $H_2<M$, entonces $H_2=L$, $A\ge M$ y $J_4=J-y$. Cada término añadido para $j\ge J_4\ge B$ vale $A-1+(j-u+b)/2\ge J$. Se descuentan al menos $Jy$ al extender la suma. Resulta (4).

## 4. Cancelación y umbral

Las secantes entre dos exteriores, tras excluir una posible intersección, se distinguen por sus extremos. A lo sumo $M-1$ pasan por el punto distinguido. Si una recta es el primer rayo, todas esas secantes son exteriores. En ambos casos $e\ge e_0+Jx$. De (3) se deduce $e<3J^2$, ya que para $e\ge3J^2$ el cociente de la cota gruesa por $e$ es a lo sumo $1/\sqrt{12}+1/12+1/2<1$.

Al sumar $F_1+2F_4$ se cancelan los términos en $u$. De $3U+3J^2+3J/2+2Jx$ se resta
$$
 3b+1+(J-2b)^2/2+G_y+2Jy .
$$
Podemos cambiar los últimos dos términos por $G_0$. Si $2b\le J$, el cuadrado cubre el binomio negativo de $G_0$. Queda al menos $\binom{J/2}2$. Si $2b>J$, usamos
$$
 \tfrac12((J-2b)^2+(J-b)^2)
 =\tfrac52(b-3J/5)^2+J^2/10 .
$$
En ambas ramas $(J-2b)^2/2+G_0\ge J^2/10-J/4$.

Sea $\delta=e-e_0\ge Jx$. Como $b\le J-3$, se tiene $be_0\le J^3$. Para $J\ge2025=45^2$ la tangente de la raíz da
$$
 3U\le\tfrac92J^{3/2}+\tfrac{3}{2\sqrt J}\delta\le J^2/10+\delta/3.
$$
Sustituir en la suma de fallos daría $3e<3J^2+7J/4+7\delta/3$. El lado izquierdo supera al derecho en $5J/4+6+2\delta/3>0$. Así $J<2025$. Finalmente $Jx<2J^2-J-2$ implica incluso $K\le3J$. Por RY, Lema 11(ii), $W\le e+H-1<3J(J+1)$.
