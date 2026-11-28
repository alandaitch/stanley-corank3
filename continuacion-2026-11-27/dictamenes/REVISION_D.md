# Dictamen independiente sobre D original

Revisé el criterio mixto, la capacidad de incidencia y la reducción finita.
Usé los índices siguientes. El par considerado es (i−1,i), con i≥2.
Escribo B=βᵢ, j=i−1, d=J−j y c₀=B−J+i.
R es la necesidad inicial del nivel i.
Sólo importa R>k. Defino H=⌈R/k⌉−1, así que Hk<R≤(H+1)k.

## 1. Criterio mixto para las salidas

Sea p la cantidad de niveles activos. Hay hasta J−p reservas previas.
Dentro de cada prefijo regular salen las filas máximas.
Por eso un hueco entre dos filas libres sólo contiene filas reservadas.

Consideremos un par con el segundo resto positivo.
Durante sus rondas regulares perdió una unidad por cada ronda de escalera.
También perdió una unidad por cada reserva intermedia atravesada.
Las rondas atraviesan intervalos disjuntos, pues retiraron ambos extremos.
Sus reservas atravesadas superan en longitud a todas las filas actualmente libres.
Llamemos S a esas reservas. Llamemos N a las reservas menores que alguna fila libre.
Los conjuntos S y N son disjuntos.
Así, |S|+|N|≤J−p.

Supongamos que hubo menos de c₀ rondas regulares de escalera.
Entonces la diferencia de necesidades cumple

    Δ ≥ βⱼ−(c₀−1)−|S| ≥ J−i+1−|S| ≥ |N|+1.

Usamos βⱼ≥B y p≥i. Esta vía requiere c₀>0.
Otra vía cubre pares cuya segunda fila permaneció en el bloque hasta la salida.
En ese caso las diferencias regulares anteriores fueron cero y Δ=βⱼ≥1.
También está disponible la propia fila de largo k del nivel i.
Basta cualquier vía para cada par de salidas simultáneas con segundo resto positivo.

La primera necesidad impagable positiva siempre tiene su fila ofrecida.
Esto resulta del argumento de área, desperdicio y S2 del algoritmo original.
Los detalles se comprueban más abajo.
Tomamos su fila propia y duplicamos el pedido si corresponde al nivel uno.
Para un par cubierto mediante c₀, asignamos una longitud en el intervalo de restos.
El intervalo incluye el resto menor y excluye el mayor.
Todos esos largos están debajo de la primera fila impagable.
Cada fila ausente en ese intervalo estaba reservada.
Hay más largos que reservas anteriores en N. Sobrevive alguna fila.
Estos intervalos no se superponen.
Para un par cubierto mediante bloque, asignamos la fila de índice i y longitud k.
Es una fila diferente para cada índice.
Nunca coincide con una fila elegida por intervalo, de longitud menor que k.
Tampoco coincide con el prefijo regular ni con la primera fila impagable.
Queda una asignación inyectiva. La elección voraz preserva su existencia por intercambio.
Esto también demuestra el orden estricto requerido para las salidas positivas.
Una necesidad cero no puede preceder una positiva, por la correspondiente diferencia estricta.

## 2. Primera fila impagable

El desperdicio anterior a una ronda es W.
La diferencia entre área libre y demanda ponderada vale b−W.
Las parejas regulares desperdician una unidad por ronda con segunda fila escalonada.
Cada incremento consume dos filas, salvo el único cruce desde el bloque.
Así suman hasta ⌊k/2⌋.
Los saltos extra de esas parejas atraviesan reservas distintas.
Son hasta J−1. El retiro reservado número s desperdicia hasta s−1.
Las J−1 reservas anteriores desperdician en total hasta C(J−1,2).
Sumando obtenemos W≤⌊k/2⌋+C(J,2).
Por S2, b−W≥J−1.

Si falta la primera fila impagable, su índice es q+1.
Si q≥1 quedan exactamente q+1 filas.
La identidad de área da f₀−f₁≥1+b−W≥J.
Pero ese salto mide hasta 1+J−p≤J−1, pues p≥2.
Si q=0 y sólo queda una fila, ésta mide al menos J+1.
Todas sus filas menores fueron reservadas. Hay hasta J−1 reservas.
Una fila de largo inferior a k tendría hasta J unidades.
Una fila de largo k requiere k−1 reservas, pero k≥J+1.
Si faltan todas las filas, la identidad contradice demanda positiva y b−W≥0.
Queda demostrada la disponibilidad inicial.

## 3. Inflación de la capacidad de incidencia

Consideremos un nivel ℓ≥i con Rℓ≥hk y h≥1.
Sea s=βℓ≤B. En las s rectas elegidas hay al menos hk+ℓs incidencias exteriores.
Retenemos exactamente M=hk+ℓs. Esto sólo elimina incidencias.
Por unicidad de intersecciones, los k multiplicadores suman hasta C(s,2) pares internos.
La desigualdad de Cauchy implica M(M−k)≤ks(s−1).
Como M−k≥ℓs, resulta ℓM/k≤s−1.

Incrementemos las ℓ multiplicidades menores en una unidad cada una.
Hay al menos ℓ posiciones, por ℓ≤J<k.
La suma de sus valores originales es hasta ℓM/k.
Luego el nuevo coste entra en C(s+1,2).
El nuevo total es hk+ℓ(s+1). La inducción llega hasta s=B.
Esta inflación construye enteros auxiliares. El argumento jamás necesita realizar nuevas rectas.

Sea P el máximo total con coste hasta C(B,2) en k posiciones.
Se obtiene igualando multiplicidades hasta que difieran a lo sumo uno.
En efecto, acercar dos multiplicidades separadas por dos reduce su coste.
Si a satisface kC(a,2)≤C(B,2)<kC(a+1,2), entonces

    P=ka+⌊(C(B,2)−kC(a,2))/a⌋.

Cada mejora desde a hasta a+1 cuesta a. Aquí a≥1.
Resulta ℓ≤(P−hk)/B. El mismo argumento admite cualquier umbral entero superior a k.

## 4. El prefijo del bloque y las vidas

Sea Qₕ el mayor nivel ℓ≥i con Rℓ≥hk.
Para 1≤h≤H, existe porque R>Hk. Ponemos Q=Q₁.
Mientras i siga activo, toda ronda posterior a la primera usa hasta Q+1 filas regulares.
La primera ronda también usa Q+1. Sus salidas positivas reservan filas menores que k.
Sus largos iniciales son distintos y cada salida encuentra su largo exacto.

Para garantizar la ronda m dentro del bloque, alcanza

    m−1 + Q + Σ_{h=1}^{m−2} Qₕ + i+1 ≤ K,     m≥2.

Verificamos por inducción los prefijos completos de las rondas anteriores.
En rondas de bloque, los regulares de la ronda h son exactamente los niveles con Rℓ≥hk.
Si i sigue activo hasta la ronda m, esto vale para h<m.
Las rondas anteriores consumieron hasta Σ_{h<m}(Qₕ+1) filas regulares.
Desde la segunda ronda pudieron reservarse hasta Q−pₘ filas del bloque.
El último término Qₘ₋₁ se cancela con pₘ, su cantidad real, usando antes el conteo exacto.
Para la ronda m pedimos i+1 filas.
Para cada ronda h anterior bastaban pₕ+1 filas.
Eso cancela íntegramente el término −pₕ, y su coste es menor.
Estos conteos prueban la inducción, incluso si las reservas ocuparon filas máximas.

Si aplicamos esta cota con m=H+1, el nivel i sale dentro del bloque.
Si R es múltiplo de k, puede salir una ronda después con resto cero.
En tal caso ya no interviene en las salidas positivas.

En la ronda t≥2, una fila de índice i mide al menos

    max(1,k+1−(t−1)(Q+1)).

Los retiros regulares suman hasta (t−1)(Q+1).
Las reservas anteriores son hasta J−p.
La cantidad inicial con largo mínimo L es K+k−L, para 1≤L≤k.
Sustituyendo L=k+1−(t−1)(Q+1) quedan al menos p+1 por K≥J+2.
La primera oferta mide k.
Sumamos para obtener la cota de pagos tempranos del certificado.

Las c rondas anteriores de escalera cuestan al menos F(c)=c+(i+1)C(c,2).
Entre dos ofertas escalonadas consecutivas, la longitud cae al menos i+1.
En efecto, en la ronda siguiente hay i+1 filas distintas inferiores a la oferta retirada.
La cota también vale si hay otras rondas intermedias.
Cualquier m rondas iniciales de bloque aportan, además, mk.
Cuando mk+F(c₀)>R, hubo menos de c₀ rondas escalonadas.
Igualmente basta que m+c₀ regularidades cuesten en conjunto más que R.

## 5. Control de las cotas infinitas

Los multiplicadores enteros que realizan P cumplen, para todo t≥1,

    tP−kC(t+1,2) ≤ C(B,2).

Es la suma de (a−t)(a−t−1)≥0 en las k posiciones.
Como P≥Hk+iB, resulta

    H iB+kC(H,2) ≤ C(B,2).

Si H≥2, esto implica B−1≥2Hi.
Escribamos M como el coste suficiente anterior para m=H+1.
Al sustituir Qₕ≤(P−hk)/B, obtenemos

    M≤ H+1+i + [H P−k(C(H,2)+1)]/B
     ≤ H+1+i+(B−1)/2+(H−1)k/B
     ≤ H+1−i+(B−1)(1/2+1/H).

Si M>J+2, resulta

    c₀−1 > (B−1)(1/2−1/H)+2i−(H−1) ≥ H(i−1)+1.

La integralidad exige c₀≥H(i−1)+3.
Esto demuestra también B>J.

Para H=1, M>J+2 exige Q≥J−i+1.
Luego k≤(J+1−Q)B≤iB.
La cota de incidencia Q≤(B−1)/2 implica c₀≥(B+3)/2.
Para R>k resulta B≥2i+2≥6.
Por tanto F(c₀)≥(i+1)(B+3)(B+1)/8>iB≥R−k.
Esta pareja queda resuelta por la vida.

Para acotar B, una pareja aún problemática necesita B<3d.
En efecto, R−k<dB.
Si B≥3d, entonces c₀=B−d+1 y c₀−1≥2B/3.
Por tanto F(c₀)>3(c₀−1)²/2≥2B²/3>dB.
Luego k> B/3 por d≤J<k.

Si H≥16, P≥Hk y coste entero imponen B−1≥H(H−1)/3.
Se usa kC(H,2)≤C(B,2) y k>B/3.
Si falla M, entonces c₀−1>(B−1)/4.
En efecto, H−1≤3(B−1)/H en su desigualdad anterior.
Además P−k≤B(B−1)/H.
Para verlo, sumamos P−hk entre h=1 y H−1.
Esta suma supera o iguala H(P−k)/2, porque P≥Hk.
El coste entero con t=H−1 acota la suma por C(B,2).
Concluimos F(c₀)>3(B−1)²/32≥B(B−1)/16≥R−k.
También cierra la vida.

Para 3≤H≤15 y c₀<2H, la desigualdad para c₀ acota B−1.
Basta (B−1)(1/2−1/H)<3H−2.
El cociente correspondiente vale hasta 100 en esos trece enteros.
Así, B≤101 y J<B implica Hk<dB≤101².

Para 2≤H≤15 y c₀≥2H, bastan las primeras 2H+1 ofertas.
Si sus pagos mínimos caben en R≤(H+1)k, entonces

    k≤(2H+1)(Q+1)−2.

La suma usa ofertas k y k+1−h(Q+1) para h≥1.
Cauchy para las s=β_Q rectas con R_Q≥k da (k+Qs)Qs≤ks(s−1).
De aquí Q²<k.
Por tanto √k<2H+2 y k<1024.
Cuando H=2 ya sabemos c₀≥5. Así queda cubierto ese extremo.

En la caja restante, el certificado usa aritmética entera.
La cota superior cmax contiene todo c₀ posible, por 3C(c₀,2)≤Hk.
La primera altura Q satisface Q≤⌊√(k−1)⌋.
Como M≤H(Q+1)+i+1, el fallo impone B≤H(Q+1)+cmax.
Estas desigualdades explican la poda inicial del programa.
La comprobación aritmética independiente corresponde al segundo revisor.
No encontré un hueco en la reducción combinatoria ni en estos límites.
