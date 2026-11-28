# Un rayo con tres séptimos de los puntos exteriores

Consideremos un centro de peso arbitrario y $W$ puntos exteriores de peso común arbitrario.
Sean $r,B$ los tamaños mayores de los rayos por el centro.
Sea $V=W-r$. Denotemos por $e$ la cantidad de rectas exteriores.
Escribamos $H$ para su longitud máxima y $J=H-2$.
La simplificación tiene rango tres. Por tanto existen al menos dos rayos.

**Teorema.** Basta $7r\ge3W$ para obtener un ideal puro con el polinomio requerido.
Más generalmente, basta
$$rV\ge V^2/2+B(V-B)-1.$$

**Prueba.** Para $H=2$, todas las marcas del tablero tienen distancia cero.
Para $H\ge3$, fijemos un rayo de tamaño $r$.
Sea $A=\sum\binom{g}{2}$, recorriendo todos los rayos restantes.
Llamemos incidentes a las exteriores que tocan el rayo elegido.

Las incidentes contienen en total $rV$ parejas atravesando dicho rayo.
Cada incidente de longitud $\ell$ aloja $\ell-1$ parejas de esa clase.
Los $V$ puntos exteriores al rayo tienen tres clases de parejas.
Hay $A$ parejas en rayos. Las incidentes contienen $\binom{\ell-1}{2}$ parejas cada una.
Las exteriores que evitan el rayo contienen $\binom\ell2$ parejas cada una.
Toda pareja determina una única recta.
Al sustituir ambas cuentas obtenemos la identidad
$$
 e=rV-\binom V2+A+
 \sum_{\mathrm{incidentes}}\binom{\ell-2}{2}
 +\sum_{\mathrm{restantes}}\left(\binom\ell2+1\right).
$$
Aquí $\binom02=\binom12=0$.
Una exterior máxima aporta al menos $\binom J2$ en las dos últimas sumas.
Además, cada exterior toca los dos rayos mayores en hasta un punto por rayo.
Por tanto $J\le V-B$.

Apliquemos la [banda residual sin asignaciones](BANDA_DE_RAYOS.md), incluyendo su lema de bloque angosto.
El ancho residual $r-B+1$ es positivo.
El presupuesto disponible es $e+A-V(B-1)$.
El presupuesto requerido es $\lfloor V/2\rfloor+\binom J2+J-1$.
Siempre $J<V$. Esto también se deduce de $J\le V-B$.
Usando la identidad, $2A\ge B(B-1)$ y $\lfloor V/2\rfloor\le V/2$, el saldo es
$$
\begin{aligned}
\text{disponible}-\text{requerido}
&\ge V(r-V/2)-B(V-B)+(V-B-J)+1 \\
&\ge V(r-V/2)-B(V-B)+1.
\end{aligned}
$$
Así alcanza la condición anunciada.
Como $B(V-B)\le V^2/4$, también basta $4r\ge3V$.
Esta última desigualdad equivale a $7r\ge3W$.
El teorema de la banda construye la pared unitaria.
Su dilatación admite los dos pesos independientes. $\square$

El [control numérico](rayo_tres_septimos.py) construyó 540 restricciones de planos afines.
Reconstruyó 3.335 pisos y sus polinomios graduados. [Registro](rayo_tres_septimos.log)
La [revisión independiente](../hall/rev_rayo_tres_cuartos.py) verificó 444.866 parejas en 222 espacios. [Registro](../hall/rev_rayo_tres_cuartos.log)

**Alcance del presupuesto.** El factor $3/7$ es asintóticamente óptimo para este presupuesto.
Para verlo, usemos rayos de tamaños $r$ y $m$, más $m$ rayos individuales.
Los $m$ puntos individuales forman una exterior máxima.
Para cada pareja $(b_i,z_j)$ del segundo rayo y los individuales, formemos una triple.
Su tercer punto es $r_{(i+j)\bmod m}$ del primer rayo, con $r\ge m$.
Cada pareja aparece en hasta una de las rectas prescritas.
Completamos con rectas ordinarias y agregamos el centro de los rayos.
Es un espacio lineal genuino para $m\ge4$.

En este espacio $V=2m$, $B=H=m$.
La cuenta da $e=2rm-m^2+1$.
El saldo del presupuesto es $2rm-3m^2+2m+1$.
Tomando $r=\lfloor3m/2\rfloor-2$, el saldo es negativo para $m\ge4$.
La proporción $r/W$ tiende a $3/7$ por debajo.
Esta familia admite una pared por tener una única exterior de longitud superior a tres.

## Agregar pesos independientes en otra recta

En esta extensión los $W$ puntos iniciales exteriores pesan uno.
Sea $L$ una recta futura que evita $p$.
Podemos añadir cualquier cantidad de clases sobre $L$, con pesos independientes.
Pedimos que cada secante nueva, salvo $L$ y el rayo por $p$, contenga hasta dos puntos iniciales.
Basta cualquiera de los presupuestos de la banda anterior, sin asignaciones previas.

**Prueba.** En la banda residual, la primera cadena tiene una etiqueta por nivel hasta $J$.
Esto resulta directamente de la primera ronda: todas las demandas iniciales son positivas y estrictamente decrecientes.
Sus salidas finales también cuentan en esa cadena.
Coloquémosla última al ordenar las partes iniciales de la banda residual.
El desprendimiento de partes mantiene última esa cadena cuando disminuye.
La última disminución de cada piso nunca deja detrás una unidad.
Las otras bajas quitan una unidad suelta, o una parte que ya alcanzó tamaño uno.
La última parte tiene entonces tamaño al menos $H-v$ en el piso $v$.
En efecto, comienza con tamaño $J+1=H-1$ y decrece hasta uno por piso.
Cuando $H=2$, cualquier última parte ya cumple la cota.

La banda destinada a los rayos sigue primera, como requiere su construcción.
Un corte $c$ en el piso $v$ satisface así $c\le W-H$.
Las cajas del núcleo unitario tienen anchuras $(c,W-v-c,v)$.
Para insertar $p$ usamos la pared en las últimas dos coordenadas.
Elegimos el rayo mayor extremo, de modo que la tercera anchura queda hasta $W-r$.
Sea $a$ el peso de $p$. En las cajas anteriores, la primera anchura pasa a $a+c$.
En las cajas nuevas esa anchura mide $a$.
Por tanto, después del pegado, tenemos simultáneamente $X\le a+W-H$ y $Z\le W-r$.
Son las dos hipótesis exactas del [pegado sobre otra recta](../local/RECTA_MAS_UN_CENTRO.md).
La inserción ordenada de todos los centros de $L$ concluye la demostración. $\square$

El [ensayo de inserciones ponderadas](rayo_y_recta_pesada.py) verificó 144 inserciones en 50 espacios.
Reconstruyó las cajas y todos los coeficientes, incluyendo 644 secantes no triviales. [Registro](rayo_y_recta_pesada.log)
La revisión de las orientaciones empleó la prueba de dos cotas del informe enlazado.
El [control independiente de las dos cotas](../hall/rev_banda_pared_doble.py) verificó 38.145 cajas.
Cubrió 120 geometrías, incluyendo 24 cercanas al umbral. [Registro](../hall/rev_banda_pared_doble.log)
