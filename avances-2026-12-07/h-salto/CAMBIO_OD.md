# Reiniciar D original después de rondas comprimidas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Usamos T de [RY, §6](../../avances-2026-11-29/rayos/RESULTADO.md) y D original de [OD](../../avances-2026-11-29/algoritmo-t/TEOREMA_OD.md). El reinicio no necesita que alguna ronda comprimida haya sido también una ronda de D original.

## Lema finito

Partí de un tablero con una fila de cada longitud inferior al tope salvo los huecos, y cualquier cantidad de copias del tope. Sean J la cantidad inicial de niveles y e la holgura inicial. Supongamos que C rondas válidas de T dejaron P niveles de demanda positiva, después de recortar los ceros finales. Si `P=0`, el problema ya está pago. Para `P>0`, sean `ν₁>⋯>ν_P>0` las necesidades actuales. Sea M la longitud de la mayor fila libre y sea `Z_C` el conjunto de longitudes menores que M que faltan. Escribí `h_C=|Z_C|` y `V_C` para el desperdicio de las C rondas, con el nivel uno contado doble.

**Hipótesis para el reinicio.**

1. `M≥h_C+P+1` y se cumple (OD-0) en el tablero residual, con tope M, niveles P, huecos `Z_C`, demandas ν y holgura `e−V_C`.
2. Para cada `2≤i≤P`, definí `c_i` como el mayor entero c no negativo tal que `c+(i+1)binom(c,2)≤ν_i−1`. Se cumple

   $$\nu_{i-1}-\nu_i\ge 1+c_i+h_C+(P-i).\tag{*}$$

Entonces D original puede pagar todas las demandas restantes. Las cadenas anteriores y posteriores usan filas distintas y forman un solo certificado con los niveles originales.

### Tablero y holgura del reinicio

Cada pago regular de T retira un prefijo de filas mayores. No deja longitudes retiradas regularmente por debajo de M. Las longitudes de `Z_C` son exactamente los huecos originales y las reservas de T menores que M. Como el nivel uno sigue activo, ninguna salida retiró dos filas y se crearon a lo sumo `J−P` reservas. En particular `h_C+P≤h+J`, donde h es el número de huecos originales. La identidad de área deja holgura `e−V_C`: se restan del área todos los retiros, y de la demanda ponderada todos los pagos, incluso el del nivel uno con peso dos.

El tope residual se toma de las filas reales. Si es menor que el tope original, tiene multiplicidad uno. Por eso ni las cadenas de T ni las cadenas de D pueden usar dos veces un largo igual a ese tope residual dentro de una cadena. Los únicos empates posibles siguen siendo los permitidos en el tope original.

### Descenso y salidas de D

Para completar la inducción desde la **primera** ronda de D, fijá un nivel `i≥2` con demanda todavía positiva al comienzo de una ronda. Hasta entonces pagó regularmente en todas las rondas de D anteriores. Cuando `f_i=M`, también `f_(i−1)=M` y la diferencia de demandas no baja. En las otras rondas regulares, disminuye por `f_(i−1)−f_i`. Si hubo c de estas rondas, de la primera a la última, cuando quedan d de ellas todavía por ejecutar hay al menos `(i+1)d` filas libres: cada una retira al menos i+1. Pero `f_i<M` y las longitudes menores que M son distintas, así que en esa ronda hay a lo sumo `i+f_i` filas libres. Luego `f_i≥1+(i+1)(d−1)`. Al sumar resulta que esos pagos totalizaron al menos `c+(i+1)binom(c,2)`, y por positividad actual esto es a lo sumo `ν_i−1`. Por tanto `c≤c_i`. Este argumento no descuenta un pago a tope y sirve incluso en la primera ronda de D.

Cada diferencia `f_(i−1)−f_i` de esas c rondas cuenta una unidad más los huecos y reservas estrictamente intermedios. Los intervalos usados son disjuntos, pues se retira `f_i<M` y toda fila libre posterior es menor que esa longitud. Llamá S al conjunto de esos obstáculos. Por (*) la diferencia actual de demandas es al menos uno, tomando en cuenta `|S|≤h_C+P−i`. Esto excluye un cero interior seguido de una demanda positiva. Tras recortar los ceros finales, el descenso estricto y la validez de las rondas previas permiten aplicar la garantía de filas de OD-1 con (OD-0). Si hay salidas, sea F la primera fila libre asignable a una salida después del retiro regular, o sea `f_(q+1)`. Llamá U a los obstáculos anteriores de longitud menor que F. Los conjuntos S y U son disjuntos. Entre los dos cuentan a lo sumo `h_C+P−i` elementos, porque desde el reinicio solo pudieron salir niveles mayores que i. Por (*) la diferencia actual de demandas es entonces al menos `1+|U|`.

La primera salida tiene resto estrictamente menor que F y puede usar esa fila; si es el nivel uno también usa `f₀`. Mientras las filas de las salidas siguientes midan M, cada una basta porque sus restos son menores que el de la primera salida. En cada una de las demás salidas, el intervalo desde su resto hasta el resto del nivel precedente, excluido este último, tiene longitud a lo sumo F y contiene al menos una fila libre: su longitud supera la cantidad de obstáculos allí. Esos intervalos son disjuntos y quedan debajo de F. Se obtiene una asignación de filas distintas a todas las salidas. Elegir la menor suficiente preserva la factibilidad por el intercambio de OD. Las etiquetas de los pagos regulares decrecen salvo empates en M, y la primera salida está estrictamente por debajo del último pago regular. Esto completa la inducción. ∎

## Aplicación asintótica para r fijo

En MT, sea Q la restricción sin marcados, W su cantidad de puntos, K el tamaño máximo de sus rectas y r una cantidad fija de marcados. Tomá una escala `u=√b` tal que `W/b→γ>0` y `K≤(1+o(1))u`. Se puede usar como b la cantidad de rectas de Q menos uno o la cantidad e de remanentes, si se verifican esas dos hipótesis con la escala elegida. Sean `E_i` las demandas iniciales de las rectas remanentes y `β_i=E_i−E_(i+1)`. Tenemos `E_i≤Kβ_i`, `J≤K` y `h≤rK`. En efecto, cada rayo de un marcado tiene a lo sumo K puntos externos y aporta a lo sumo `K−1` huecos. El largo k del perfil de MT es `W−u₀=(γ+o(1))u²`, pues `u₀≤K`.

Para cualquier entero fijo C, en las primeras C rondas de T las ofertas son al menos `k−O_C(u)`. Inicialmente están disponibles todas salvo `O(u)` longitudes debajo de k, y cada ronda retira a lo sumo `J+1=O(u)` filas. Entre las `O_C(u)` longitudes superiores quedan siempre suficientes para las primeras `J+1` filas. Esto vale aunque falten unas pocas longitudes inmediatamente bajo k o aunque `u₀=0`. En este último caso se usa la mayor fila real como tope; su diferencia con k es `O(u)` y no tiene copias.

Las primeras C rondas de T son válidas sin requerir las filas consecutivas de (N2) de RY. Inicialmente las demandas positivas decrecen. Si el primer nivel de salida no alcanza su oferta, los restos posteriores, que bajan al menos uno por nivel, también son menores que sus respectivas ofertas, que bajan a lo sumo uno. Pueden usar sus filas propias, incluyendo la fila adicional si sale el nivel uno. Los pagos regulares dan una cadena de la forma exigida. Entre dos niveles que acaban de pagar, la diferencia baja a lo sumo uno por ronda. Cualquiera de esos niveles tiene `E_i≥k−O_C(u)`, y por ello `β_i=Ω(u)`. Esto mantiene el descenso estricto después del pago, con la única posibilidad de un cero al final. El mismo argumento se itera hasta C o hasta la terminación.

Si subsisten P niveles después de C rondas, cada uno pagó en todas ellas. Así `β_i≥Cγu/2` para u grande y la diferencia residual de los niveles `i−1,i` es al menos `β_i−C`. Para `Cγ≥16(r+2)` se cumple (*) automáticamente para u grande. En efecto, `K≤2u`, `β_i≥6K`, y para `i≥2`

$$
c_i\le1+\sqrt{2K\beta_i/(i+1)}\le1+\beta_i/3.
$$

También `h_C+P≤h+J≤2(r+1)u`. Con las cotas anteriores, `(2/3)β_i≥2(r+1)u+C+2` para u grande. Por tanto la única desigualdad de terminación que resta verificar es (OD-0) con la holgura residual.

## Separar reservas previas de huecos originales en OD-0

Escribí `Z_C=Z_0⊔R`, donde `Z_0` son los huecos originales menores que M, y R las reservas de T menores que M. Sea `z=|R|≤J−P`. El P-ésimo no-hueco para `Z_C` no excede el `(P+z)`-ésimo no-hueco para `Z_0`. Además

$$c_{\max}(Z_C,s)\le z+c_{\max}(Z_0,s+z),$$

porque un intervalo con a lo sumo `s−1` no-huecos de `Z_C` tiene a lo sumo `s+z−1` no-huecos de `Z_0`. En el lado derecho de (OD-0) las reservas de T cuestan a lo sumo `pz+(P−p)z=Pz`. Si para parámetros hasta J los huecos originales bajos y `c_max` son `o(u)`, el lado derecho de (OD-0) queda acotado uniformemente por

$$\binom P2+Pz+o(u^2)\le PJ-P^2/2+o(u^2).$$

Aquí `κ₀≤√ν₁=O(u^(3/2))`. La cota se puede contrastar directamente con `e−V_C`.

## Ejemplo finito de reinicio

Con k nominal 20, sin filas de largo 20 y con huecos 18 y 19, las filas reales tienen longitudes 1 a 17. Con cap 17, las demandas `(26,21,7)` dan en la primera T los pagos `(16,15,7)`. El regular usa las filas 17, 16 y 15 y la salida usa 7. Quedan las filas 1 a 14 salvo 7, demandas `(10,6)` y holgura residual 72. Con `c₂=2`, la diferencia 4 satisface (*) con igualdad. (OD-0) vale. En D salen ambos niveles: 10 usa las filas 10 y 11, y 6 usa la fila 6. Las dos cadenas suman las demandas originales. El control de este ejemplo es aritmético y no requiere un programa.
