# Un número fijo de centros y cualquier geometría exterior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

**Teorema.** Para cada entero $r\ge2$ existe $n_0(r)$ con la propiedad siguiente. En un matroide simple de rango tres se marcan $r$ puntos de una recta $L$. Sus pesos enteros positivos son arbitrarios. Los otros $n$ puntos tienen un peso entero positivo común. Si $n\ge n_0(r)$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Los pesos de los centros pueden coincidir entre sí o con el común. Se permite cualquier posición de los demás puntos, incluso sobre $L$. El umbral no depende de los pesos.

## 2. Prueba a mano

Supongamos que no hay tal umbral para cierto $r$. Habría ejemplos fallidos con $n\to\infty$. Escribimos $n=k+d$, con $k$ puntos fuera de $L$ y $d$ no marcados sobre ella. Hay al menos un exterior por el rango.

Para cada marcado $v$ sea $h_v$ el máximo de $g-1$ entre sus rayos distintos de $L$, donde $g$ cuenta los exteriores. Si $d\ge\max(2k+1,k-1+\sum_v h_v)$ basta [RECTA_LARGA, §1](../h-salto/RECTA_LARGA.md) con la propia $L$ y sin excepciones fuera. En particular, como $h_v\le k-1$, los fallos tendrían $d=O_r(k)$ y $k\to\infty$.

Cada recta que evita los marcados contiene un par de exteriores o un par formado por un exterior y un no marcado de $L$. Su cantidad $e$ satisface
$$
 0\le e\le\binom{k}2+dk=O_r(k^2).
$$
Por subsucesión $e/k^2$ tiene límite finito. Si es cero, contradice [TORRES_DISPERSAS](TORRES_DISPERSAS.md). Si es positivo, contradice [MT_COMPARABLE](MT_COMPARABLE.md). En ambas ramas la contradicción vale para secuencias con pesos variables. Esto prueba la uniformidad anunciada. $\square$

Las tres pruebas producen una pila con las demandas de [RECTA_TRANSVERSAL, §1](RECTA_TRANSVERSAL.md). En particular, si $d=0$, el último piso contiene solamente los $r$ pesos individuales. En la rama de pocas rectas hay que contar también la salida por una segunda recta grande de RECTA_TRANSVERSAL.

## 3. Alcance

Con dos marcados se recupera el resultado de [DOS_ASINTOTICO](DOS_ASINTOTICO.md). Al subir a tres importa la hipótesis de colinealidad. En el balance de las torres, cada recta distinta de $L$ toca a lo sumo un marcado. Una recta que contenga dos marcados y un exterior pediría una parte con los dos pesos juntos. Las dos torres separadas no producen esa parte.

No se obtiene un valor de $n_0(r)$. Tampoco se trata con esta prueba una cantidad arbitrariamente creciente de marcados. Para una condición independiente de $r$ sobre una segunda recta grande se dispone de [TRANSVERSAL_SIMULTANEA](TRANSVERSAL_SIMULTANEA.md).

[Revisión independiente](REVISION_CENTROS_FIJOS.md).
