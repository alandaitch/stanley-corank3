# Revisión independiente de MT en restricciones densas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## Dictamen

[MT_DENSO](MT_DENSO.md) pasa la revisión teórica. Contrasté la construcción con [MT y MT-Tablero](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md), las condiciones (OD-0) y (D-gen) de [OD](../../avances-2026-11-29/algoritmo-t/TEOREMA_OD.md) y el [balance (N)](../../avances-2026-11-28/estrategia/PROPUESTA.md). La demostración cubre el fondo común independiente, incluso cuando algunos pesos marcados son menores que el fondo, y el borde sin unidades en L. No encontré un error que invalide la proposición ni el corolario uniforme.

## Escalado y cambio de ancho de las torres

Una dilatación en los tres ejes sustituye cada monomio de exponente e por las celdas `we+v` con `0≤v_i<w`. Esto conserva clausura y pureza y transforma la serie en `[w]_y³ H_N(y^w)`. La misma transformación sale de la suma sobre soportes generadores: cada punto de un soporte elegido aporta `Σ_(j≥1) binom(w,j)(y⁻¹−1)^j=y⁻ʷ−1`. El denominador de rango tres da el factor `[w]_y³`. Por lo tanto el balance (N) ya vale en el uniforme, incluso en masas que provienen de 1 o 2 después del escalado.

Al sustituir en cada piso `w+w j_s(v)` por `a_v+w j_s(v)`, la masa del piso y la total cambian en la misma constante. Las torres siguen positivas, la arena conserva su tamaño y el itinerario de pérdidas se mantiene porque depende de las diferencias de j. Una precisión al enunciar la transición: si muere una cadena, su parte `2w` se descompone en dos arenas de ancho w. Si es la última afectada se borra la última de esas arenas. Una torre nunca muere. Es la misma regla de MT y conserva los cortes con ventana w. En ausencia de afectados, la desigualdad de capacidad del piso siguiente garantiza una arena borrable. Las dos torres garantizadas por `r≥2` dan al menos dos partes positivas aun con `a_v<w`.

Por cada rayo de g puntos fuera de L, los valores de j aportan los niveles `g−1,…,0`. La diferencia de conteos de su torre telescopa a una masa `a_v+wg` con signo positivo y una masa `a_v` con signo negativo. Eso reproduce exactamente la contribución de la recta ajena a L y la porción correspondiente de `d_v−1` del punto marcado. Ninguna recta ajena a L contiene dos marcados. La masa final cambia por la misma cantidad en ambos lados de (N). Los otros términos, incluido el número de partes y el término de espesor, siguen con los valores del uniforme. No hace falta restringir el orden de los pesos marcados respecto de w.

## Huecos, escalera y capacidad

Los q rayos fuera de L de cada centro particionaban los `q²` puntos externos y sus faltantes suman D. Hay a lo sumo `D/q` rayos vacíos por centro. Así el máximo hueco original es a lo sumo `k−q+D/q`. Cuando `q−c>2D/q`, los rayos de tamaño a lo sumo c son menos de la mitad, por lo que el descenso de `z_c` supera `q/2`. Los índices restantes son a lo sumo `1+2D/q` por centro. Esto prueba la cota local de huecos con multiplicidades.

Al desplazar vorazmente, la posición del j-ésimo hueco ordenado es `max_(i≤j)(m_i+j−i)`. La cota local en `[m_i,m_j]` da desplazamiento `O(B)` porque `r/q→0`. El total es `O(rqB)=O(r²(q+D))=o(q²)`. Todos los huecos quedan por debajo de `k−1`: la distancia inicial al extremo es `q−D/q`, y `D/q=o(q)` y `B=o(q)`. La misma cota local vale después del desplazamiento, ampliando cada intervalo por `O(B)`.

La identidad de área de MT-Tablero solo cuenta pares fuera de L o entre un punto externo y una unidad de L. Por eso sigue dando el mismo resultado con `u₀=0`. En ese caso OD usa `k′=k−1`, una sola fila de ese largo y la escalera perforada debajo. Una cadena nunca empata en `k′`, porque cada etiqueta gasta una fila distinta y la primera gasta dos. En el piso k, tanto la ocupación como la capacidad valen cero. En los otros pisos el desplazamiento de huecos solo reduce la capacidad artificial. Se concluyen (M1) y (M2) y (M3) se cumple por las dos torres.

## OD-0, primera ronda y descenso

Si un intervalo contiene H huecos y a lo sumo J enteros libres, su longitud es a lo sumo `H+J` y la cota local da `H=O(B+r(H+J)/q)=O(B)`. Esto controla los máximos de OD-0, tanto el conteo de huecos bajos como el de huecos en intervalos con un número dado de posiciones libres. El gasto total está acotado por `binom(J,2)+O(q^(3/2)+rq+qB)`, frente a holgura `q²(1−o(1))`. La condición de cantidad de filas (N1) también vale para `k′` cuando `u₀=0`.

La suma de pérdidas sobre las rectas distintas de L es a lo sumo `(q+1)(D+q)`. Una recta que no alcanza i+2 puntos ha perdido al menos `q−i`. Si `q−i≥8(1+D/q)`, quedan `Ω(q²)` rectas aportantes tras quitar las `rq` de marcados. Si falta esa separación y `E_i≥q²/2`, se usa `E_i≤(q−i)β_i` y resulta `β_i/(rq)≥q/(16B)→∞`. Así, en todos los niveles de demanda alta, la diferencia de demandas domina cualquier salto entre ofertas consecutivas de la primera ronda, de orden a lo sumo `rq`. Esto prueba el descenso estricto dentro del prefijo regular y, fuera de él, la factibilidad de asignar a cada salida su fila del índice correspondiente. Cuando la demanda ya cayó debajo de `q²/2`, toda oferta hasta el índice J la supera. La asignación voraz preserva esa factibilidad.

Tras retirar el prefijo `P₁∼q`, el techo puede sobrevivir solo en índices `i=o(q)`. Si el indicador del techo en la definición de `c₂(i)` vale uno, en ese rango la demanda inicial es `Ω(q³)` y alcanza para descontar la primera oferta y el techo. Si vale cero, basta la positividad residual. Con `i≤q/2`, `c₂(i)=O(q^(3/2))` frente a `β_(i−1)∼q²`. Con `i>q/2`, `c₂(i)=O(q)` y `β_(i−1)/(rq)→∞` para todo nivel residual. Como `h₂=O(rq)`, se verifica (D-gen) de OD-2 de manera uniforme. Estos pasos permiten usar OD sin una simulación de las rondas restantes.

## Corolario uniforme

La hipótesis `r²(q+D)≤q²/m` obliga `q≥mr²≥4m`, porque D es no negativo. Si ningún c positivo sirviera, una elección de contraejemplos para cada m cumpliría `q→∞` y `r²(q+D)/q²→0`. Contradice la proposición. El argumento funciona con cualquier elección permitida de los borrados sobre L y no requiere fijar o acotar los pesos del contraejemplo, ya que las construcciones son uniformes en ellos.
