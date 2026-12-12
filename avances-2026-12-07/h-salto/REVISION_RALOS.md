# Revisión de las restricciones de planos con muchos puntos respecto del orden

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Revisé [RALOS](RALOS.md) desde el tablero de filas. Con un rayo final cualquiera la última longitud ausente por arriba es a lo sumo $k-J-1$. El tramo de las $J+1$ primeras filas es completo incluso si el rayo solo aporta una copia de k. La posible diferencia de las dos primeras ofertas cuesta una unidad, incluida en el texto corregido.

Para el espaciado hay una verificación alternativa. Si el pedido de índice j recibe w, mirá hacia abajo hasta el primer lugar libre. En ese intervalo todas las reservas resultan de pedidos anteriores que habrían preferido el lugar libre si lo hubieran podido usar. Por lo tanto, al restar la distancia al pedido, cada reserva se cancela al menos una vez. Las longitudes que faltan por el segundo rayo separadas por dos cobran a lo sumo una vez por reserva, más un término de borde. Las excepciones cuestan a lo sumo el doble de la diferencia de los dos mayores rayos. Es suficiente para la cota de $0.7u^2+O(u)$.

La varianza sobre las rectas del plano da a la vez la cantidad de exteriores y el corte después de cien rondas. Para $i\ge u/25$ el umbral supera a la media en al menos $u/50$ una vez que la densidad tiende a cero. Al sumar la varianza se obtiene a lo sumo $50W$. Cien pagos mayores que $W/2$ son incompatibles con esa cota. En cada ronda anterior hay suficientes filas porque $W/u$ tiende a infinito. El cociente entre la separación de los pedidos altos y uno tiende a infinito. Así cada intervalo de longitud $O(u)$ tiene solo $o(u)$ de esos pedidos y los costos tras la primera ronda son $o(u^2)$. El presupuesto final tiene margen positivo.

Dictamen de esta lectura teórica. El umbral absoluto existe por contradicción y el argumento no calcula su valor.
