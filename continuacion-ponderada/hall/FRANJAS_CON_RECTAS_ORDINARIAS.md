# Una reserva cuadrática para franjas de cualquier ancho

Un centro tiene peso positivo arbitrario.
Todos los puntos exteriores tienen una misma multiplicidad positiva.
La dilatación permite trabajar con puntos exteriores de peso uno.
Sean H la máxima longitud exterior y e₂ la cantidad de exteriores con dos puntos.
Escribamos D=H−1 y S(r)=⌊r(r−1)/4⌋.

Una franja de ancho entero r y altura h debe alojar cadenas horizontales.
Cada cadena de longitud j aporta [j] al histograma de distancias.
Las demandas bⱼ cuentan cadenas de cada longitud.
Cada recta exterior aporta una cadena de cada longitud desde uno hasta ℓ−1.
Por ello b₁−b₂=e₂, salvo el caso trivial H=2 con b₂=0.

**Teorema.** Supongamos que todos los rayos admiten subdividir sus cardinalidades en anchos de un conjunto finito.
Denotemos por r₁,…,rₘ los distintos anchos usados en franjas con altura positiva.
Todos deben ser al menos D. Si
$$ e_2\ \ge\ \sum_{i=1}^m S(r_i)+(m-1)\binom H2, $$
el h-vector del dual es una O-sucesión pura.
En particular, con un divisor común d≥D basta e₂≥S(d).
Los anchos diferentes pueden ser primos entre sí.

## Una franja

Usamos las [costuras de franjas por mitades](../geometry/FRANJAS_POR_MITADES.md).
Un rectángulo de ancho r necesita área divisible por r.
Pedimos b₁≥⋯≥bᵣ₋₁ y una cantidad bᵣ arbitraria.
Para r≥5 exigimos además b₁−b₂≥S(r).
Basta que los cortes superiores encuentren un corte inferior en su posición o una casilla después.

Quitamos filas completas [r], y después las composiciones (i,r−i), por i creciente.
Hay bᵣ₋ᵢ de cada una, para 1≤i<r/2.
La monotonía asegura la disponibilidad de i.
Tras retirar estos pares quedan demandas ρⱼ hasta e=⌊r/2⌋.
Siguen decrecientes, excepto el último valor libre cuando r es par.
Además ρ₁−ρ₂≥b₁−b₂ para r≥5, leyendo las demandas emparejadas.
Para r=5 esta fórmula incluye el último tamaño residual.
Con r par, concatenamos dos mitades de ancho e.
Basta la inducción porque S(e)≤S(r).
Con r=2,3,4, los repartos directos de las [franjas pequeñas](FRANJAS_IMPARES_HASTA_QUINCE.md) bastan.

Supongamos r=e+f impar, f=e+1.
Sea h la altura restante, con área rh.
Para j≥2 y 0≤λ<1, definamos
$$ x_j=\lfloor e\rho_j/r+\lambda\rfloor,\qquad y_j=\rho_j-x_j. $$
Ambas secuencias son decrecientes desde j=2.
Fijamos x₁ mediante el área eh y ponemos y₁=ρ₁−x₁.
Sea Δ=ρ₁−ρ₂ y A(λ)=x₁−x₂. Entonces
$$
 A(\lambda)-e\Delta/r
   =\sum_{j=2}^e(j+\mathbf1_{j=2})(e\rho_j/r-x_j).
$$
A(λ) es entera y decreciente. Sus extremos rodean el valor proporcional eΔ/r.
Cada salto mide hasta ⅀ⱼ₌₂ᵉj+1=e(e+1)/2.

Queremos S(e)≤A(λ)≤Δ−S(f).
El intervalo contiene eΔ/r, pues e S(r)/r≥S(e) y f S(r)/r≥S(f).
Estas desigualdades siguen de S(r)≥r(r−1)/4−1 y ef≥6.
Además r(r−1)/4=e(e−1)/4+f(f−1)/4+ef/2.
Los pisos preservan la cota S(r)−S(e)−S(f)≥ef/2.
Por eso la longitud del intervalo admisible cubre cualquier salto.
Algún λ sirve. Ambas primeras demandas son entonces no negativas y conservan monotonía.
Las áreas respectivas son eh y fh. La inducción construye ambas franjas.
La costura central e alcanza el último corte de arriba.
Esto demuestra el lema del ancho arbitrario.

## Repartir entre anchos distintos

Juntemos todas las franjas de cada ancho en un único rectángulo.
Su área Aᵢ es múltiplo de rᵢ.
Por brevedad escribamos E=D(D+1)/2.

Para separar una primera área A del resto B, reservemos L=S(r₁) unidades para ella.
Sea K el presupuesto necesario para los anchos restantes.
Al resto le reservamos K+E unidades.
La hipótesis garantiza e₂≥L+K+E.
Si A≤L, llenémosla con unidades y continuemos sobre B.
Si B≤K+E, llenemos todas las franjas restantes con unidades.
Tras ellas conservamos la holgura de al menos L para la primera.
La divisibilidad de esas áreas ya estaba dada.
Con un único ancho usamos directamente el lema anterior.

Supongamos ahora A>L y B>K+E.
Descontemos ambas reservas exclusivamente de la primera demanda b₁.
La sucesión restante sigue decreciente.
Sean α=(A−L)/(A+B−L−K−E) y β=1−α.
Para j≥2 demos a la primera franja xⱼ=⌊αbⱼ⌋, dejando yⱼ=bⱼ−xⱼ.
Completemos ambas áreas corregidas con sus demandas unitarias.
Sea δ=Σⱼ₌₂ᴰ j(αbⱼ−xⱼ), que vale a lo sumo E−1.
El primer lado recibe δ unidades adicionales respecto del reparto proporcional.
El segundo pierde δ; además y₂ supera a βb₂ en menos de uno.
Por ello la holgura corregida del primer lado es no negativa.
En el segundo lado alcanza al menos −E.
Devolvamos L y K+E unidades reservadas.
Las holguras finales alcanzan L y K respectivamente, y ambas primeras demandas son no negativas.
Aplicamos inducción sobre el número de anchos.

Al cortar los rectángulos nuevamente, cada franja conserva sus filas consecutivas.
Su borde derecho está marcado en cada fila.
Ninguna ruta exterior mejora sus distancias. El [criterio de marcas](../raiz/MARCAS.md) completa la prueba. □

## Un ejemplo sin divisor común

En el plano afín sobre un cuerpo de q elementos, agreguemos p en la dirección vertical.
Borremos puntos, como máximo uno por vertical, preservando dos horizontales completas.
Reemplacemos esas dos rectas horizontales por las rectas ordinarias de cada par.
Se obtiene un espacio lineal porque cada pareja conserva exactamente una recta.
La modificación no presupone que el resultado admita coordenadas sobre el mismo cuerpo.

Las verticales restantes miden q−1 o q; todas las exteriores tienen longitud hasta q.
Las dos rectas reemplazadas aportan q(q−1) ordinarias.
En efecto,
$$ S(q-1)+S(q)+\binom q2\le q(q-1). $$
Por tanto, cualquier peso central y cualquier peso exterior común satisfacen el teorema.
Las direcciones de las restantes rectas pueden contener arbitrariamente muchas longitudes de orden q.
Se pueden escoger verticales de ambas longitudes, dando máximo común divisor uno.

El [programa](franjas_con_ordinarias.py) reconstruye todas las distancias después del reparto y las costuras.
El [registro](franjas_con_ordinarias.log) incluye 140 espacios, 134 con máximo común divisor uno.

Otro programa verificó 10.558 redondeos y 160 geometrías auténticas. [Registro independiente](../local/rev_reserva_franjas.log).
