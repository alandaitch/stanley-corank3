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
