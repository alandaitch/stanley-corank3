# Revisión de los tres regímenes asintóticos de H

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## Dictamen

Las pruebas de [RALO_GENERAL](RALO_GENERAL.md), [LAPIZ](LAPIZ.md) y [DENSO_GENERAL](DENSO_GENERAL.md) pasan por lectura independiente. Incluyo una cota explícita para la recta dominante y dos estimaciones cuantitativas para el caso ralo. El control fue teórico.

## Recta dominante y caso d=2

En un nivel regular i de la primera ronda, la demanda es al menos `f_i≥k−i>0`. Si `βᵢ=1`, la desigualdad de incidencias fuerza `E_i=k−i`. Con `g₁≥2`, tanto k como `W−1−i` exceden `k−i`, de modo que la oferta supera esa demanda. Con `g₁=1`, la única exterior aportante sería M, que califica porque `i≤K−2`. Su demanda es `K−1−i<k−i`. Por lo tanto `βᵢ>1` y

$$
0\le \binom{\beta_i}2-i(\beta_i-1)=(\beta_i-1)(\beta_i/2-i)
$$

da `βᵢ≥2i`. Entre las rectas aportantes distintas de M hay al menos `2i−1`. Cada una usa al menos `i+1` puntos fuera de M y esos pares son disjuntos entre rectas. Esto da `(2i−1)i(i+1)≤d(d−1)`.

Para `d=1` esa cota excluye todo prefijo positivo. Para `d=2` da `P≤1`. Si también `h=1`, los dos rayos mayores tienen exactamente dos puntos: cada uno consume un punto distinto fuera de M y puede contener solo un punto de M. La única secundaria que puede aportar a `E₁` es la recta de los dos puntos externos, con a lo sumo tres puntos. Por tanto `E₁≤K−2+1<k=K=f₁`. Queda excluido `P=h=1`.

### Umbral explícito

Cuando M es exterior se tiene `h≤⌊d/2⌋` y **`h+P≤5d/6`**. Para d de 3 a 11, la desigualdad de pares da los siguientes máximos de P. Los casos d=1,2 se trataron arriba.

| d | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P a lo sumo | 1 | 1 | 2 | 2 | 2 | 2 | 3 | 3 | 3 |

Para `d≥12`, si `i≥d/3`, entonces `(2i−1)i(i+1)≥d(2d−3)(d+3)/27>d(d−1)`. La desigualdad estricta se reduce a `d²−12d+9>0`. Luego `P<d/3`, lo que da la misma cota de `h+P`.

Sea e el número de exteriores. La cuenta de secantes a M y la de los rayos no unitarios dan `e≥Kd−d(d+1)/2`. También `E₁≤K+binom(d,2)`: M aporta menos que K, y una secundaria con c puntos fuera de M aporta a lo sumo `c−1≤binom(c,2)` cuando c es positivo. Los pares del complemento se cuentan en una sola recta. El presupuesto para una ronda, con `J=K−2`, es a lo sumo

$$
K(h+P)+Ph+\sqrt{E_1}+1\le 5Kd/6+d^2/4+\sqrt{K+\binom d2}+1.
$$

Si `K≥100(d+1)`, se tiene `√(K+binom(d,2))≤√K+d≤K/10+d`. Así la holgura menos el presupuesto es al menos

$$
Kd/15-3d^2/4-3d/2-1>0.
$$

Si M es un rayo, el presupuesto (N4) se acota por `2d²`, que también es menor que `e` cuando `K≥100(d+1)`. Si no hay demandas el tablero es de unidades y no se pide (N4).

En consecuencia **`K²≥201b` basta para H**. En efecto, la cuenta de incidencias da `K²d≤b(W−1)` y el supuesto implica `201d≤K+d−1`, luego `K≥200d+1≥100(d+1)` para `d≥1`. Con `d=1` se obtiene `K≥201`; el criterio no necesita descartar ese borde por tamaño asintótico.

La misma cuenta da el umbral más bajo **`K²≥19b`**. Basta `K≥18d`. Para `d≥3` se usa `√K≤K/4≤Kd/12` y `√(K+binom(d,2))≤√K+d`. El margen anterior es entonces al menos `Kd/12−3d²/4−3d/2−1≥3d²/4−3d/2−1>0`. Para `d=2`, `h+P≤1` y `Ph=0`, así que el presupuesto es a lo sumo `K+1+√(K+1)<2K−3≤e` si `K≥36`. Para `d=1` el prefijo es vacío en el caso exterior y no hay demandas en el caso rayo. En el caso rayo con cualquier d, `K≥18d` sigue dando `e>2d²`. Finalmente `K²≥19b` implica `19d≤W−1` y por tanto `K≥18d+1`.

## Caso ralo

Los primeros `J+1` tamaños están por encima de todos los huecos porque `z₁=k−t+1≤k−J−1`. Sus ofertas coinciden con sus longitudes. Después de retirar la parte regular, el intervalo máximo `[x,w)` anterior a la fila asignada a un pedido ρ contiene solo huecos y reservas. Si `x>1`, la fila `x−1` sigue libre, porque la parte regular retiró filas mayores. Las reservas del intervalo provienen de pedidos al menos x. Como se pueden procesar en orden creciente, llegan a lo sumo `min(j−1,ρ−x)` reservas de ese rango al pedido j. Esto da exceso a lo sumo h. Si quedan los dos rayos mayores, hay un tramo inicial de `g₁−g₂` huecos contiguos y luego distancia al menos dos. En un intervalo de longitud L esto da a lo sumo `(L+g₁−g₂+1)/2` huecos y exceso `j+g₁−g₂`.

Las desigualdades normalizadas `AB≤1`, `AD≤1`, `BD≤1` se obtienen de pares que recuperan sus puntos al intersectar las dos rectas de origen. Las familias de secantes de los dos rayos con una exterior máxima pueden coincidir en a lo sumo `g₁g₂` rectas. De aquí sale `1≥(A+B)D−AB`. Si `BD=1`, se obtiene `A=B=1` y `D=1`. Dejar los dos rayos fuera del rayo final da entonces costo inicial normalizado a lo sumo un medio. Si `BD<1`, basta elegir el mayor como final.

La exclusión de `βᵢ=1` de LAPIZ se aplica aquí también a cada nivel regular inicial. Si `g_f=1`, la exterior única tiene longitud a lo sumo `W−1=k` por el rango de Q; si `g_f≥2`, la oferta supera `k−i`. Por lo tanto `βᵢ≥2i`. Contar los pares de esas rectas da la cota efectiva `2i(i+1)(i+2)≤W(W−1)`, y de ahí `P₁=O(W^{2/3})`. Esto permite usar una sola ronda incluso si `W=o(u^{3/2})`.

Para la rama de cinco rondas, si `(i+2)^2≥2W`, las incidencias de las `βᵢ` rectas cumplen `I²≤W(β_i²+I)` y `β_i≤I/(i+2)`, luego `I≤2W`. Si todas las ofertas son mayores que `W/2`, tal nivel no sigue activo tras la quinta ronda. Esto da `P≤⌈√(2W)⌉`. Cada pedido posterior está separado del vecino por al menos `W/(2K)−5` en el régimen `W/K→∞`. En la franja superior de longitud `O(K)`, los huecos altos están separados por al menos `W/(2K)`, y sus reservas provienen de pedidos altos con la separación anterior. En las rondas posteriores, un obstáculo cobra a lo sumo a los pedidos que empiezan en una franja `O(K)` anterior a él. Así la diferencia `V₅−V₁` se puede acotar por `O(K+K³/W)` en este régimen. El presupuesto diferido tiene exceso `o(u²)` sobre `V₁` y cabe en el margen inicial.

## Caso denso y métrica del pegado

En la elección II de [DENSO_GENERAL](DENSO_GENERAL.md), la exterior final puede ser menor que otros rayos. La construcción de composiciones de C27 solo necesita que cada piso tenga dos partes o más. El ladrillo forzado, si tiene más de K unidades, lo hace en `s≤c_q`, donde el piso `W−s` tiene orden `u²` y el ladrillo tiene orden u. En el resto mide q y `q<K`. Los ladrillos de las demandas restantes miden a lo sumo `J+1<K`. Esto da la condición de dos partes en cada piso y deja colocar el ladrillo forzado al final.

La última parte real de la composición en el piso s tiene longitud `μₛ≥λₛ`. La torre mixta con umbral `q+1` satisface `jₛ≤λₛ` hasta k, y la altura de la cara es `W−s−μₛ`, a lo sumo la altura `W−s−jₛ` de la torre. Esto prueba (G1) de RY. Las esquinas defectuosas están dentro de `s≤z_(q+1)≤k`, donde `λₛ=jₛ≥2`. En esos pisos sigue vivo el ladrillo final y `μₛ=λₛ=jₛ`, así que la esquina está en la cara y vale (G2). Los otros maximales de la torre ya tienen el grado requerido. Esta comparación usa que `g_f≤K` para que el tablero de torre alcance los k pisos de la base.

El hueco adicional del salto cuesta a lo sumo dos por pedido en la cota espaciada del caso ralo. Las diferencias en ambos bordes del salto son de orden `u²` y admiten los testigos de (N3). Las dos normalizaciones de costo del texto se obtienen sumando el presupuesto diferido con `n≤J−P`. En I, `j≤1` y `y≤t` dan la desigualdad sobre `s=1−c`. En II el coeficiente de y es positivo porque `c>x₀`. Si el tercer rayo supera H, el coeficiente correspondiente es `j−x>0`. La desigualdad final se reduce a `F(t)≥0`. La derivada segunda está acotada por −1, y los valores en `t₀=13/25` dan `F(t)<−0,0005` en todo `[0,1]` mediante la parábola tangente. La prueba no exige que los límites en u sean uniformes al variar x o ε: para cada elección fija se toma primero la subsucesión geométrica, y luego se afinan las constantes.
