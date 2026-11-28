# Un peso excepcional arbitrario y muchos puntos

**Teorema.** Una clase $p$ tiene multiplicidad entera $a≥4$.
Las otras $W$ clases tienen multiplicidad uno.
Si $W≥256a^2$, el vector $h$ del dual es una O-sucesión pura.
También puede multiplicarse toda la ponderación por una constante entera positiva.

Usamos las notaciones y la poda D″ de [una clase triple](UNA_CLASE_TRIPLE.md).
La recta principal pesa $K$, el segundo mayor peso es $J+2$ y $k=W+a-K$.
Hay $e$ rectas exteriores. Los rayos tienen cardinalidades exteriores $g_u$.

## Dos refinamientos de la amortización

Supongamos $J<k$, y establecida la vida necesaria de los niveles.
El balance firmado vuelve a ser $b'=e$.
El desperdicio regular $T$ cuenta rondas con $h_0-h_1=1$ y prefijo no vacío.
La primera tal ronda empieza con hasta $h_1+1≤k$ filas restantes.
Entonces cada ronda contada consume al menos dos filas.
Si el prefijo tiene al menos dos niveles consume al menos tres.

Escribamos $δ_2=\#\{L\text{ exterior}:|L|≥3\}$.
La diferencia inicial de los niveles uno y dos vale $δ_2$.
Las ofertas regulares pueden disminuir esa diferencia, nunca aumentarla.
Cuando la segunda necesidad se agota en un prefijo regular, queda $ν_1≤δ_2$.
Si sale por insuficiencia, la oferta superior cubre estrictamente su necesidad.
También queda $ν_1≤δ_2$ después de esa transición.
Desde allí sean $v$ las rondas contadas, con prefijo unitario.
Cuando restan $b$ de ellas, hay al menos $2b$ filas.
Por $h_1<k$ quedan a lo sumo $h_1+1$ filas.
Así los pagos suman al menos $1+3+\cdots+(2v-1)=v^2$.
Contando también la transición, hay a lo sumo $1+\lfloor\sqrt{δ_2}\rfloor$ prefijos unitarios contados.
Con $J≥2$ resulta
$$T≤\min\left(\lfloor k/2\rfloor,\left\lfloor(k+1+\sqrt{δ_2})/3\right\rfloor\right).\tag{A}$$
En las aplicaciones con $a≥4$ hay dos rayos de masa al menos cinco, luego $J≥3$.

Otro descuento depende de $q$, el número de niveles regulares de la primera ronda.
Las $z_0=J-q$ reservas iniciales cobran exactamente las longitudes solicitadas.
Esto requiere necesidades positivas estrictamente decrecientes en la cola saliente.
Esa condición se verificará abajo.
La demostración de amortización considera una reserva fija en posición $b$.
Antes de su primera exposición, cobra únicamente de reservas posteriores.
Las $z_0-b$ restantes de su primera ronda no contribuyeron ningún cargo.
A partir de la exposición se mantiene el tope usual de filas mayores.
Así se descuentan $z_0-b$ al tope $J-b$ para cada $1≤b≤z_0$.
Sumando, desaparecen $\binom{z_0}{2}$ cargos.
Como en la prueba para una clase triple, basta entonces
$$ e≥ T+\binom J2-\binom{J-q}2.\tag{B}$$
Para el teorema asintótico ni siquiera necesitaremos el último descuento.

## Vida de todos los niveles cuando $k≥11a$

La demanda está dada por el [criterio firmado](../hall/criterio_firmado.md).
Para $i≥a$, la demostración de incidencia de la clase triple sigue vigente.
En la principal por $p$, cada intersección pesa hasta $a$.
Con $z$ secundarias de masa suficiente, se obtiene $R_i-k≤\binom z2-(i+1-a)z$.
Si $p$ es exterior a la principal, el exceso adicional es hasta $(a-1)(z-1)$.
Entonces $R_i-k≤\binom z2-iz+(a-1)(z-1)$.
En ambos casos sirve la vida ordinaria.

Fijemos ahora $2≤i<a$, con $i≤J$. Pongamos
$$δ=\#\{L\text{ exterior}:|L|≥i+1\},\qquad S=\sum_{L\text{ exterior}}(|L|-i-1)^+.$$
La diferencia firmada $R_{i-1}-R_i$ vale $δ$.
Además $R_i=k+S$.
En efecto, cada rayo aporta $g_u+a-i-1$ antes de excluir la principal.
Se resta $(a-i-1)(\#\text{rayos}-1)$ por la clase de $p$.
La principal aporta $K-i-1$. Sumando los términos se obtiene la igualdad.
Con $δ=0$, ambos niveles reciben exactamente $k$ al inicio y se agotan.
Cualquier empate inicial en una necesidad positiva tiene precisamente esa forma.
Así las salidas bajo $k$ decrecen estrictamente desde la primera ronda.

Supongamos $δ≥1$. La vida ordinaria sirve si $S≤δ+(i+1)\binomδ2$.
En caso contrario, queremos impedir $δ$ ofertas regulares inferiores a $k$ con necesidad aún positiva.
La primera ronda pagó $k$ en ese nivel.

Afirmamos que el prefijo regular inicial cumple $q≤δ+a-2$.
Para $j≥δ+a-1$ usamos $j+1-a≥δ$.
Cada rayo contribuye $g_u-\min(g_u,j+1-a)$.
Cada rayo contiene hasta $δ$ puntos de la unión de las exteriores contribuyentes.
Si la principal contiene $p$, se omite ese rayo.
Sobre los restantes, la suma de mínimos domina todos los puntos de la unión restante.
Cuando participan $v>0$ rectas, esa unión contiene al menos $\sum(|L|-1)-\binom v2$ puntos.
Ello supera estrictamente $\sum(|L|-j-1)$, pues $v≤δ$.
Sin participantes, algún otro rayo aporta un mínimo positivo.
En ambos casos $R_j<k$.
Si la principal es exterior, se la incluye en la unión.
Su masa $K$ supera su contribución $K-a$ en $R_j-k$.
Cada secundaria añade al menos $|L|-δ$ puntos, más que $|L|-j-1$.
La misma comparación prueba $R_j<k$.

Después de la primera ronda, las filas completas sobrantes reponen todas las reservas exactas iniciales.
Así la lista libre domina $k,k-1,\ldots,1$, como en la prueba para una triple.
La siguiente oferta en el nivel $i$ es al menos $k-i$.
Antes de la próxima ronda se retiran hasta $q+1$ filas.
Esa nueva oferta resulta al menos $k-i-q-1$.
Si ocurrieran $δ≥2$ rondas submáximas y siguiera alguna necesidad, entonces
$$ S≥(k-i)+(k-i-q-1)+(δ-2)+1≥2k-2i-a.\tag{C}$$
Cuando $δ=1$ basta la desigualdad $S≥k-i+1$.

Si la principal contiene $p$, la unión fuera de ella de las $δ$ exteriores da
$$S≤k+\binomδ2-iδ.$$
Para $δ=1$ esto contradice la última desigualdad.
Si $δ≥2$, haber excedido la vida ordinaria implica $k>(i+1)δ+i\binomδ2$.
Por (C), también $k≤\binomδ2-iδ+2i+a≤\binomδ2+a$.
Juntas dan $\binomδ2<a$ y $k<2a$, contradicción.

Si la principal es exterior, su longitud es $K$.
Fuera de ella, excluyendo $p$, hay $k-a$ puntos simples.
Las otras $δ-1$ exteriores de la cuenta pierden hasta una intersección con ella.
Resulta
$$ S≤K+k-a-1-iδ+\binom{δ-1}2.\tag{D}$$
Sea $t≥1$ la cantidad de rondas anteriores a la primera submáxima del nivel $i$.
Como en la clase triple, $K≤t(q+1)+q$.
La vida aritmética obliga $R_i≥tk+δ+(i+1)\binomδ2+1$.
Además, esa primera submáxima deja hasta $k+i-1$ filas disponibles antes del pago.
Cada ronda contada necesita al menos $i+1$.
Luego $k+i-1≥(i+1)δ$.
Al eliminar $K$ en (D) obtenemos
$$t(k-δ-a+1)≤2k-3-(i+1)δ-i\binomδ2.\tag{E}$$
Si $k≥11a$, el factor que multiplica $t$ es positivo.
En efecto, $δ≤(k+i-1)/(i+1)≤(k+a)/3$.

Si $t≥2$, (E) implica $i\binomδ2+(i-1)δ+5≤2a$.
Así $δ≤a$ y $\binomδ2≤a$.
Para $δ≥2$ usamos $i≥2$ y $2\binomδ2≥δ$.
Para $δ=1$ las dos conclusiones son inmediatas.
Como $k≥11a$, el miembro izquierdo de (E) con $t=3$ excede $2k$.
Por tanto $t=2$ y $K≤6a$.

Si $t=1$, obtenemos $k≥i\binom{δ+1}2+4-a$ y $K≤2δ+2a-3$.
Para $δ≥2$ combinemos estos datos con (C) y (D).
Se obtiene
$$(i-1)\binom{δ+1}2+iδ+7-2i≤3a.$$
De aquí $\binomδ2≤3a$ y $δ≤a$.
Para esta última afirmación, el miembro izquierdo alcanza $\binom{δ+1}2+2δ+3$.
Si $δ>a≥4$, esa cantidad supera $3a$.
Nuevamente ambas conclusiones son automáticas para $δ=1$.
Por tanto $K≤4a$ en esta rama.

Si $δ=1$, la única exterior involucrada es la principal.
Luego $k-i+1≤S≤K≤6a$, contradiciendo $k≥11a$.
Si $δ≥2$, en ambas ramas (D) da $S≤k+7a$.
En cambio (C) da $S≥2k-3a$. Otra vez es imposible.
Esto prueba todas las vidas cuando $k≥11a$ y $J<k$.

## Conclusión para $W≥256a^2$

Si $e≤W+1$ se aplica la [pared por grados](RECTAS_QUE_EVITAN_EL_CENTRO.md).
En lo restante $e≥W+2≥k+J+4-a$.
Para $J≥a-1$ tenemos también
$$e≥(J+2-a)^2.$$
En efecto, si ambas mayores contienen $p$, bastan sus pares cruzados.
Si ninguna contiene $p$, hay al menos $J(J+1)$ parejas generando exteriores distintas.
Si sólo una contiene $p$, escribamos $b=J+2-a≥1$.
Hay al menos $(b-1)(J+1)$ exteriores cruzadas, más la exterior escogida.
La suma excede o iguala $b^2$, pues la diferencia es $(a-2)(b-1)$.

Para $J≥10a$ se tiene $k≤e$ y $e≥(0.9J)^2$.
Para $x≥(0.9J)^2$ la función $2x-1-\sqrt x$ es creciente.
En el mínimo vale $1.62J^2-0.9J-1≥3\binom J2$.
Luego $3e≥k+1+\sqrt e+3\binom J2$, que asegura el presupuesto por (A).
Si $J<10a$, basta $T≤k/2≤(W+a)/2$ y $\binom J2<50a^2$.
Con $W≥256a^2$, su suma es menor que $e$.

Consideremos ahora $k<11a$.
Si la principal es exterior, tiene $K$ puntos y deja $k'=W-K=k-a$ fuera.
Cualquier otra exterior tiene hasta $k'+1$ puntos.
Si sólo hay una exterior grande, ya se aplica su criterio geométrico.
En los demás casos, sea $J'$ la segunda mayor longitud exterior menos dos.
Tenemos $J'≤k'-1$ y $K=W-k'≥k'+2J'$.
El [criterio de la exterior dominante](../local/DIAGONALES.md) proporciona el certificado.
Si alguna degeneración deja el núcleo exterior colineal, basta el producto.
Si la principal contiene $p$, el rayo máximo tiene tamaño $G=W-k$.
Las exteriores tienen longitud máxima $H≤k+1$.
Los demás rayos tienen tamaños hasta $k$, escribiendo $S_0$ para ese máximo menos uno.
Entonces
$$(H-1)(S_0+H/2)≤3k^2/2≤182a^2≤G.$$
En el último paso usamos $W≥256a^2$ y $k<11a$.
Sirve la [banda de rayos](BANDA_DE_RAYOS.md).

Finalmente supongamos $k≥11a$ pero $J≥k$.
Las dos mayores rectas se intersectan necesariamente en $p$.
Dejan hasta $a-2$ puntos en los demás rayos.
Llamemos $G≥B$ a sus cardinalidades exteriores y $u=k-B≤a-2$.
Tenemos $B≥10a$. La longitud exterior máxima es $H≤u+2$.
Las dos mayores originan $e≥GB$ exteriores distintas.
En la banda de rayos, con ancho residual $G-B+1≥1$, queda margen
$$e+\sum_{v\ne\mathrm{máx}}\binom{g_v}2-k(B-1)
   ≥\binom B2+B-u(B-1).$$
Como $B≥10a$ y $u≤a-2$, esta cantidad alcanza $B^2/3$.
A su vez $B^2/3≥(B+u)/2+\binom u2+u$.
Aplicamos la [versión de banda con cualquier ancho](BANDA_DE_RAYOS.md), sin pagos adicionales.
Con $H≤2$ todas las marcas son directas.
Esto cubre $J≥k$.
En el caso restante ya verificamos la vida completa y el presupuesto del algoritmo.
Su conversión y la dilatación concluyen. $\square$

**Control numérico.** El [programa](una_clase_moderada.py) construyó 324 espacios genuinos apuntados.
En 24 alcanzó el umbral $W≥256a^2$. [Registro](una_clase_moderada.log)
El mayor tenía 27.677 clases y el mayor peso ensayado fue nueve.
En 385 niveles fallaba la anterior cota de vida.
En 149 casos comparó todos los coeficientes con la cuenta por subconjuntos etiquetados.
Esas pilas contenían 7.527.334 monomios.

La [revisión independiente](../hall/rev_un_peso_asintotico.py) verificó 44 casos sobre el umbral.
También reconstruyó las rondas en geometrías genuinas y revisó las tres ramas de la demostración.
[Registro independiente](../hall/rev_un_peso_asintotico.log)
