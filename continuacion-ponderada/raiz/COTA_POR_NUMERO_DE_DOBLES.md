# La segunda recta y la cantidad de clases dobles

Sea $t≥1$ el número de puntos dobles. Todos los demás puntos son unitarios.
Las dos mayores masas de recta son $K$ y $J+2$ en rectas distintas $A,B$.
Sea $e$ el número de rectas unitarias, entendiendo rectas sin clases dobles.

**Teorema.** Si $J≥16t$, hay un ideal puro para el dual.
No hay cota para el número de puntos ni se requiere representabilidad.

**Lema.** Siempre que $J+1≥2t$,
$$e≥(J+1)(J+1-2t).$$

**Prueba.** Sea $Z=J+1$.
Escribamos $a,b$ para los números de dobles sobre las dos rectas.
Quitamos de cada una sus dobles y su eventual intersección unitaria.
Si restan $u,v$ unitarios, las $uv$ parejas cruzadas determinan rectas distintas.
Cada doble exterior a ambas invalida a lo sumo $\min(u,v)$ parejas.
Si hay $d$ dobles exteriores, la cota $uv-d\min(u,v)$ crece al aumentar ambos lados cuando $\max(u,v)≥d$ y $\min(u,v)≥0$.
Más precisamente, para una coordenada variable la pendiente es la otra coordenada, o ésta menos $d$ en el tramo inferior.
En este último tramo la otra coordenada es el máximo.
Podemos sustituir ambas masas por la menor $J+2$ antes del cálculo.
En los valores reducidos, el lado mayor tiene al menos $Z-2\min(a,b)≥d$.
Esto sigue de $Z≥2t$ y $d≤t-\min(a,b)$, con $\min(a,b)≤t$.

Por simetría en los lados reducidos, supongamos $a≥b$.
Sin doble común usamos el peor caso, retirando también una unidad por la intersección.
Obtenemos
$$(Z-2a)(Z-t-b+a).$$
Al restar $Z(Z-2t)$ queda $Z(t-a-b)+2a(t+b-a)≥0$.
Si comparten un doble, ambos lados tienen una unidad más y $d=t-a-b+1$.
Entonces la cota es $(Z+1-2a)(Z-t-b+a)$.
Si $a+b≤t$, domina la cota previa.
Si $a+b=t+1$, ya no hay doble exterior.
El producto alcanza $Z(Z-2t)+(2a-1)(2b-1)$, completando el lema. □

**Demostración del teorema.** Usamos los [conteos de incidencia y el tablero firmado](REGIMENES_PARA_CLASES_DOBLES.md).
Sea $k$ la masa fuera de $A$.
El caso $J=k$ tiene soporte en dos rectas. En adelante $k>J$.
Cuando $J≥16t$, hay un unitario exterior y $e>(7/8)J^2≥224t^2$.
El conteo por $A$ da $K≤e+2t$ y
$$k≤2t+e(J+1)/(J+2-2t)≤2t+8e/7.$$
Las secundarias de masa al menos tres son hasta
$$\delta_2≤e+t(K+k)≤e(1+15t/7)+4t^2.$$
Luego $\delta_2/e^2≤(1+15/7)/224+4/224^2<(3/25)^2$.
Las rondas contadas satisfacen
$$T≤(k+1+\sqrt{\delta_2})/3≤(8/21+1/224+1/25)e.$$
Además $\binom J2≤4e/7$ y $\binom t2≤e/448$.
La suma $8/21+1/224+1/25+4/7+1/448$ es estrictamente menor que uno.
Así $e-\binom t2≥T+\binom J2$, suficiente para el presupuesto firmado. □

El [control sobre geometrías auténticas](tres_dobles_geometrias.py) incluye tipos de intersección y planos afines.
Las búsquedas adicionales para exactamente tres dobles compararon la pila lateral y el tablero firmado.
[Registro](tres_dobles_geometrias.log)

El [control independiente](../geometry/rev_dieciseis_dobles.py) verificó 114.432 geometrías con tres tipos de intersección.
También comprobó la suma racional de las cinco constantes. [Registro](../geometry/rev_dieciseis_dobles.log)
