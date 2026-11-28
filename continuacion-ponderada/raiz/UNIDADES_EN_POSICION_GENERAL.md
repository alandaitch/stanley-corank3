# Agregar puntos unitarios en posición general

Sea $S$ un espacio lineal finito de rango tres.
Cada punto $p$ tiene peso entero positivo $a_p$.
Una extensión libre conserva todas las rectas antiguas.
Cada pareja que contiene un punto nuevo forma una recta de dos puntos.
Los nuevos puntos tienen peso uno.

**Teorema.** Sea $M$ el mayor peso antiguo.
Supongamos que cada entero entre dos y $M$ aparece como peso.
Entonces toda extensión libre suficientemente grande satisface Stanley para su dual.
El tamaño necesario puede calcularse a partir del núcleo $S$.

Se permiten pesos ausentes con la condición numérica demostrada abajo.
Los pesos pueden tener multiplicidades distintas.
La conclusión también admite una dilatación común de la geometría final.

## Datos al agregar $r$ unidades

Fijamos una recta antigua de peso máximo $K$.
Sea $J+2$ el peso de la segunda recta más pesada, contando empates.
Denotamos por $k_0$ la masa exterior a la recta elegida.
Cada punto admite dos rectas antiguas distintas, ambas más pesadas que él.
Por eso $J+2\ge M+1$.
Las rectas nuevas pesan hasta $M+1$.
En consecuencia, $K,J$ permanecen fijos y $k=k_0+r$.

Usamos las demandas firmadas $R_i$ y la reserva $b'$ del
[criterio de cobro](../hall/criterio_firmado.md), para $1\le i\le J$.
Sea $h_i=\#\{p:a_p>i\}$, y $u=\#\{p:a_p=1\}$.
Se tiene
$$
R_i(r)=R_i(0)+r h_i,\qquad
b'(r)=b'(0)+ur+\binom r2 .
$$
En efecto, cada conexión nueva con $p$ suma $(a_p-i)^+$ a $R_i$.
El aumento del grado de $p$ resta $(a_p-i-1)^+$.
La diferencia es $[a_p>i]$.
Las rectas entre puntos nuevos aportan cero a esa demanda.
En la reserva, cada conexión con un punto antiguo pesado se cancela.
Quedan las conexiones con las unidades antiguas y las parejas nuevas.

Para $2\le i\le J$ escribimos $\delta_i=R_{i-1}-R_i$.
Entonces $\delta_i(r)=\delta_i(0)+r\,\#\{p:a_p=i\}$.
La condición generalizada del teorema pide
$$
\delta_i(0)\ge h_i
\quad\text{si } 2\le i\le \min(J,M) \text{ y falta el peso }i.
$$
Para los pesos presentes, la misma desigualdad se cumple aumentando $r$.
Como $R_J$ sólo cuenta rectas secundarias máximas, es positivo.
En efecto $a_p\le J+1$ impide cualquier corrección puntual en ese nivel.
Para $i>M$, sólo quedan rectas en $\delta_i$.
Cuando $R_i>0$, alguna de ellas asegura $\delta_i\ge1$.
Para $i=M$, si existe tal nivel, la pendiente positiva garantiza también $\delta_i\ge1$.
Así las demandas son no crecientes y no negativas.
Para cualquier nivel con demanda positiva, $i\ge2$, obtenemos
$\delta_i\ge\max(1,h_i)$ al elegir $r$ suficientemente grande.

## Cuántos pagos regulares caben

Sea $t$ el número de puntos antiguos y $C=(J+1)(t+3)$.
Pongamos $d_i=R_i(0)-h_i k_0$, luego $R_i=h_i k+d_i$.
Elegimos $k> (t+1)C+\max_i|d_i|$, además de $k>J$.
Si $J=0$ el espacio es simple y se aplica directamente el resultado simple.

En las primeras $t+1$ rondas, toda oferta existente vale al menos $k-C$.
En efecto, cada ronda anterior quita hasta $J+1$ filas regulares.
Las reservas quitan hasta $J+1$ filas en total, pues cada nivel sale una vez.
Para obtener la oferta actual se consulta hasta la fila restante número $J+1$.
Antes de las eliminaciones, las primeras $K$ filas tienen capacidad $k$.
Cada paso posterior desciende una sola unidad.
Los límites anteriores implican la cota $k-C$, incluso sin usar el exceso inicial $K$.
También garantizan que quedan suficientes filas para formar dichas ofertas.

Fijemos un nivel $i$ antes de una salida con resto positivo.
Si ya hubiera recibido $h_i+1$ pagos regulares, todos caerían en sus primeras $h_i+1$ rondas.
Un nivel nunca vuelve a entrar después de salir.
Como $h_i\le t$, los pagos sumarían al menos $(h_i+1)(k-C)>R_i$.
Por consiguiente hubo hasta $h_i$ pagos regulares anteriores.
Esto vale para cualquier ronda alcanzada mientras subsistan las reglas de cobro.

## Orden, disponibilidad y terminación

Consideremos dos niveles vecinos $i-1,i$ con resto inferior positivo.
Si hubo alguna ronda anterior, ambos fueron regulares en todas ellas.
En la primera cobraron exactamente $k$, porque $K\ge J+2$.
En las restantes, sus ofertas difieren en cero o uno.
Su diferencia de restos es al menos
$\delta_i-\max(0,h_i-1)\ge1$.
Esto incluye la primera ronda, donde la diferencia todavía es $\delta_i$.
Así, todo resto positivo tiene un vecino superior estrictamente mayor cuando corresponde.

Finalmente elegimos $r$ para que
$b'(r)\ge\lfloor k/2\rfloor+\binom J2+J-1$.
Es posible por el término cuadrático de $b'$.
La identidad de área y la amortización de reservas se demostraron en el
[criterio firmado](../hall/criterio_firmado.md).
Esas dos partes sólo usan la reserva, el orden de restos y las ofertas anteriores.
La desigualdad cuadrática específica sobre $R_i$ sólo servía allí para demostrar dicho orden.
Aquí lo proporciona el argumento precedente.
Por inducción cada ronda dispone de sus ofertas y reservas.
Cada pago reduce una necesidad entera positiva.
Al terminar, la conversión de cadenas del mismo criterio construye el ideal puro requerido.
La dilatación común se obtiene con la [sustitución de cajas](../README.md). $\square$

**Límite.** Cuatro puntos en posición general, todos de peso diez, dan $\delta_2=-3$.
Ninguna cantidad de unidades nuevas modifica ese número.
En efecto hay cinco secundarias y los cuatro puntos tienen grado tres.
El criterio firmado falla en esa familia. La conjetura permanece independiente de esta obstrucción.

El [control](unidades_en_posicion_general.py) comprueba crecimientos sobre extensiones explícitas.
Luego cobra las demandas para un umbral certificado de cada núcleo. [Registro](unidades_en_posicion_general.log)

La [auditoría con coordenadas racionales](../hall/rev_genericos_sucesivos.py) construyó 200 núcleos.
Calculó 248 extensiones grandes y 2.308 rondas.
Incluyó 38 salidas positivas con tamaño ausente y pagos anteriores. [Registro](../hall/rev_genericos_sucesivos.log)
