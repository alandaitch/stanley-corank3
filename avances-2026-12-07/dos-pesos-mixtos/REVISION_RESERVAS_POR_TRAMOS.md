# Revisión independiente de RESERVAS_POR_TRAMOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [RESERVAS_POR_TRAMOS](RESERVAS_POR_TRAMOS.md).

- Una terna $AAA$ consume tres pares internos reales y exige dos letras de reserva. Una $AAi$ consume un par interno y dos cruzados. Una $Aii$ usa dos pares cruzados. Esto da (1). En cada tramo (2) permite reservas disjuntas. Sumar las disponibilidades multiplicadas por $p_j$ cubre cada frecuencia por las definiciones de $T,L$.
- En la primera clase de peso $w$, dilatar el ideal unitario de grado $m_1-3$ deja $y+z\le(m_1-3)w+2(w-1)=D-w-2$. Si el rango es menor, la proyección inicial es vacía. En la separación, el primer corte posterior a $z$ alcanza a lo sumo $D-y-1$, de modo que es propio. Dentro de cada tramo, al insertar una letra se conserva el corte abierto o se desplaza exactamente en $\alpha$. Si divide una pareja alcanza el extremo requerido por el peso máximo. Por inclusión, la última escalera determina toda la proyección y restablece la cota para el próximo tramo.
- Las activaciones restan en Tutte el producto de los tres factores correspondientes. Solo importa la frecuencia total por tipo. El prefijo inicial de $\lceil\sqrt a\rceil$ letras sin reservas respeta la misma inclusión, no paga ternas y sus letras siguen disponibles. Se lo excluye correctamente de $L,T$ y se lo incluye en $s_j$.
- Con $K$ fijo, $p_j/a\to1/K$ y $s_j/a\to(j-1)/K$. Así $2T/a^2\to1-1/K$. La segunda cota antes del redondeo resulta de
$$
 P_i s_j/T+U_i/L\le
 \max\{a^2/(2T),a/L\}\,(2P_i+U_i)/a .
$$
La primera usa el mismo factor $a^2/(2T)$. Cada redondeo total cuesta a lo sumo $r+1$, incluidos los coeficientes dos. El margen lo absorbe uniformemente al crecer el mínimo de los tamaños, sin comparar sus proporciones.

La prueba da un resultado asintótico con margen fijo. No establece el caso de frecuencias arbitrariamente saturadas.
