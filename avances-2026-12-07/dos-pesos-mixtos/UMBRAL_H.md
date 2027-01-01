# Reducción efectiva de H a tamaños acotados

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Alcance

Mantenemos la notación de [EXTERIOR_H](EXTERIOR_H.md). El punto distinguido de $N$ tiene peso entero positivo arbitrario. Los $W$ puntos de $Q$ tienen un peso común entero positivo. Los tamaños de los rayos sin el punto distinguido son $A=g_1\ge B=g_2\ge C=g_3\ge\cdots$. Las $e$ exteriores tienen dos mayores tamaños $H\ge H_2$. Estudiamos H, la afirmación de Stanley para el dual de esa expansión.

[EXTERIOR_H](EXTERIOR_H.md) y [SALIDAS_H](SALIDAS_H.md) dejan solo $H\ge H_2\ge B+2$. En ese caso sean
$$
 K\ge M\ge L
$$
los tres números $A,H,H_2$ ordenados con repeticiones. Ponemos $J=M-2$, $x=K-M$ e $y=M-L$.

**Teorema.** Si H falla, necesariamente
$$
 4\le B\le J<2025,\qquad J(J+1)+2+Jx\le e<3J^2,\qquad
 K\le3J+1,\qquad W<3J(J+1).
$$
La prueba es a mano. La reducción no verifica los casos acotados. La existencia abstracta de un umbral ya se obtuvo en [ASINTOTICO](../h-salto/ASINTOTICO.md).

Dos rectas exteriores de tamaños $K,M$ dan al menos $(K-1)(M-1)-(M-1)+2$ exteriores. Quitamos la intersección si existe y en cada recta conservamos $K-1$ y $M-1$ puntos, respectivamente. Las secantes de uno y otro conjunto son distintas y a lo sumo $M-1$ son rayos. Además se cuentan las dos rectas iniciales. Si una de las dos es un rayo, sirven los $(K-1)(M-1)$ pares sin intersección y se suma la exterior inicial. En ambos casos
$$
 e\ge e_0+Jx,\qquad e_0=J(J+1)+2. \tag{1}
$$

## 2. Los dos tableros

Si $A\ge H$, en el primer tablero usamos el algoritmo ordinario de [FINAL_RAYOS](FINAL_RAYOS.md) con el primer rayo como final. Si $A<H$, usamos [EXTERIOR_H](EXTERIOR_H.md) con ese mismo rayo y quitamos la mayor exterior. En los dos casos quedan demandas $D_i$ de una lista de máximo $M$ que contiene dos entradas distintas de tamaños $M,L$. Se admite el tamaño formal $A=1$, de aporte cero. Tenemos $J$ niveles y el prefijo inicial termina en
$$
 b=\max\big(\{0\}\cup\{i:D_i\ge W-K\}\big).
$$
En efecto, las $J+1$ filas superiores son de largo $W-K$.

Si $b=0$ termina el algoritmo. En caso contrario, aplicamos los Corolarios 18 o 19 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) con primer rayo final, tomando $\theta=M-1$ en el segundo caso. Hay que comprobar índices hasta $M-3$. Para $i\le b$ la demanda ya alcanza $W-K$. Si $i>b$ e impide el pegado, hay dos rayos de tamaño al menos $i+2$ entre los distintos del primero. Así, bajo la hipótesis de fallo,
$$
 C\ge b+3,\qquad 1\le b\le B-3,\qquad B\le J . \tag{2}
$$

En el cuarto rayo usamos siempre [EXTERIOR_H](EXTERIOR_H.md) con final $f=4$. El mayor tamaño de la lista es $H_2$, de modo que $J_4=H_2-2\ge B$. Los tamaños de su lista son los de las exteriores salvo la mayor, más $g_4$ si es al menos dos. Sus demandas no superan las del primer tablero y el primer pago regular alcanza $W-H\ge W-K$. Por eso su prefijo inicial tiene longitud $b_4\le b$. Si es cero, termina el algoritmo.

Ponemos $u=B-1$. Como en [SALIDAS_H, §3](SALIDAS_H.md), en ambos tableros basta la cota de pérdida regular por huecos $\Phi_b(u)$, pues en el primero hay a lo sumo $u$ huecos y en el cuarto los $A-B$ inferiores nunca se cobran en fronteras regulares. El término común para la pérdida regular, salvo los cargos de reservas, se acota por
$$
 U=\sqrt{be}+\Phi_b(u)\le\sqrt{be}+J^{3/2}/2.
$$
Se omite el techo de la raíz en las comparaciones individuales con $e$ porque los otros términos son enteros. Al usar cotas reales más gruesas, la necesidad de superar a $e$ en cada fallo individual se mantiene.

## 3. Salidas del primer tablero

En el primero, entre los rayos restantes están el segundo y el tercero. Por eso
$$
 Z(j)\le\min(B-1,B-C+1+j)\le u-(b+1-j)^+ .
$$
Separamos los $n=J-b$ pedidos de salida de la primera ronda. Leídos en orden creciente son $D_J,\ldots,D_{b+1}$. Entre dos pedidos sucesivos hay una diferencia de al menos dos cuando el índice menor de los dos es $\le L-2$, gracias a esas dos entradas. Hay a lo sumo $y=M-L$ excepciones con salto uno.

Para un pedido $\rho$ de índice $j$ desde cero, sea $w$ la longitud asignada. En el intervalo $[a,w)$ sin filas disponibles de la prueba de (4) en SALIDAS_H sean $s$ las reservas anteriores. Se tiene $s\le j$. Los $s$ pedidos anteriores de esas reservas valen al menos $a$ y menos de $\rho$. Por la separación,
$$
 \rho-a\ge 2s-y .
$$
Hay a lo sumo $B-C+1+s$ huecos en el intervalo. Resulta $w-\rho\le B-C+1+y$. Junto con la cota $Z(j)$ de la misma prueba basta cobrar $u-(b+1-\min(j,y))^+$ por cada una de esas primeras salidas. Para las posteriores y las filas finales se mantiene la cota de $Z(j)$.

En el total de los $J$ índices, descontamos de $Ju$ al menos
$$
 \binom{b+2}2+G_y,\qquad
 G_y=\sum_{j=0}^{n-1}\big((b+1-\min(j,y))^+-(b+1-j)^+\big).
$$
Se tiene
$$
 G_y\ge G_0-Jy,\qquad
 G_0=\binom{J-b}2-\binom{(J-2b-1)^+}2 .
$$
Sumando además $nb+\binom b2=bJ-\binom{b+1}2$ por las reservas, un fallo exige
$$
 e<F_1=U+Ju+bJ-\binom{b+1}2-\binom{b+2}2-G_y . \tag{3}
$$
En particular $e<\sqrt{Je}+J^{3/2}/2+3J^2/2$, pues $Ju\le J^2$ y $bJ-b^2/2\le J^2/2$. Esto excluye $e\ge3J^2$: al dividir por $e$ el lado derecho sería como máximo $1/\sqrt{12}+1/12+1/2<1$ por $J\ge4$.

## 4. Salidas del cuarto tablero

Por la separación de los tres mayores rayos, la cota (5) de SALIDAS_H implica
$$
 Z(j)\le A-B+1+(j+B-C)/2
 \le A-1-(u+b-j)/2 .
$$
Conservamos aquí el $b$ del primer tablero por (2). También aumentamos el costo de las reservas del cuarto tablero desde $b_4 J_4-\binom{b_4+1}2$ hasta $b J_4-\binom{b+1}2$, pues $b_4\le b<J_4$. Resulta necesario para el fallo que
$$
 e<U-\binom{b+1}2+\sum_{j=0}^{J_4-1}\big(A-1-(u+b-j)/2+b\big).
$$

Si $H_2=M$, entonces $J_4=J$ y $A\le J+2+x-y$. Si $H_2<M$, entonces $H_2=L$, $J_4=J-y$ y $A\ge M$. En ese caso al extender la suma hasta $J-1$ añadimos $y$ términos de al menos $J$ cada uno, pues $j\ge J_4\ge B$. Usamos también $A\le J+2+x$. Así en ambos casos
$$
 e<F_4=U-\binom{b+1}2+J(J+1+x-y)-J(u+b)/2+J(J-1)/4+bJ . \tag{4}
$$

## 5. Sumar tres desigualdades

Sumamos una vez (3) y dos veces (4). Se elimina $u$. Como $G_y+2Jy\ge G_0$,
$$
 3e<3U+3J^2+3J/2+2Jx-3b-1-
 \left((J-2b)^2/2+G_0\right).
$$
El paréntesis es al menos $J^2/10-J/4$. Si $b\le J/2$, el cuadrado alcanza a pagar el segundo binomio de $G_0$ y queda al menos $\binom{J/2}2$. Si $b>J/2$, ese segundo binomio es cero y
$$
 ((J-2b)^2+(J-b)^2)/2\ge J^2/10
$$
por minimización en $b$. Basta restar $(J-b)/2\le J/4$.

Supongamos $J\ge2025$. Por $b\le J-3$ se tiene $be_0\le J^3$. Por concavidad de la raíz,
$$
 3U\le \tfrac92 J^{3/2}+\tfrac{3}{2\sqrt J}(e-e_0)
 \le J^2/10+(e-e_0)/3 .
$$
Se deduce
$$
 3e<3J^2+7J/4+2Jx+(e-e_0)/3
 \le 3J^2+7J/4+7(e-e_0)/3,
$$
que contradice $e\ge e_0$.

Finalmente, (1) y $e<3J^2$ dan $K\le3J+1$. El Lema 11(ii) de RY da $W\le e+H-1$. Se obtiene $W<3J(J+1)$. $\square$

## 6. Límite de las estimaciones

La cota $2025$ se debe a pagar $3U$ con $J^2/10$. No se pretende que sea óptima. Cobrar $Z(j)$ sin usar las dos entradas de tamaños $M,L$ perdería $G_y$. Sin él, la resta cuadrática sola se anula en $J=2b$. En el tramo finito queda por acotar mejor las pérdidas o por justificar la cobertura con certificados.

[Revisión independiente del umbral](REVISION_UMBRAL_H.md).
