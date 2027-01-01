# Revisión independiente del orden B,A,A,A

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## Dictamen

La prueba de [ORDINARIO](ORDINARIO.md) cubre `A>B` y `V>d`. Revisé desde las sumas de clase la financiación, la devolución de las cargas, los cortes de ambos bordes y la comparación con la pared. La lectura de [TABLA_B](TABLA_B.md) identificó dos precisiones que se detallan abajo. Esta revisión fue teórica.

## Financiación y pared

`U+2V≤3d` con `V>d` deja `U≤d−2` y `V≥3`. Al conservar un solo máximo de tipo 2 quedan a lo sumo `m−1` marcas reales y se liberan al menos cuatro parejas AB. Se usan tres de ellas en la primera B. En esa fila cada ficha A tiene su propia clase y una queda en el extremo. El corte A+B de la pared cubre la altura B con exceso A. Las alturas A+B y 2A+B son cortes exactos. Para 3A+B el exceso es B, disponible en la tercera fila A. Entre los siguientes índices solo faltan `3,5,…,2P+1`; corresponden a filas ordinarias entre la segunda y la `2P`-ésima que siguen al bloque A.

La primera columna h con carga q da al menos `q−1` filas ordinarias activas después de retirar el eventual uso de Y. Si la reserva `b+S` es menor que `max(b,2P+1)`, ambos términos valen P. En esa situación, el máximo BB entre las otras marcas es `⌊(m−1)/2⌋` y la carga total exige un donante positivo de tipo 0. La cuenta conserva por separado las parejas verdaderas y prestadas, incluso si Y toma una ficha del donante cuando `b=0`. Hacer que un donante pesado sea la primera clase mantiene el ancho B después de agotar la carga. Cuando `b=0` y Y usa el donante, la pared pide cero exceso en todas las filas posteriores y se puede mantener h antes del donante.

La columna derecha puede tener una carga positiva propia. Si ninguna marca salvo h la tiene, alcanza absorber una columna fuera de las marcas, porque la carga total excede q. El bloque derecho preserva sus bordes. Desde la derecha, en la tercera A se alcanza el primer corte pedido `c+B` en `c+v+B` con exceso v. Cuando se agota la ficha, se cubre c con `c+B`. Esto incluye los pesos cero, omitiendo sus clases. Los cortes complementarios convierten esos excesos en testigos con ventana B. La cuenta utiliza una ficha del donante en Y y exactamente `r−1` en las filas inferiores.

## Comparación de Y con la primera A

Al desplegar las bases, Y puede moverse de la marca izquierda a su donante inmediatamente posterior o de la última marca a su propio donante posterior. Ambos movimientos preservan el orden `X_i≤Y_i≤X_(i+1)`. Los donantes retirados provisionalmente no reciben una segunda ficha en Y. En cada borde de columna, las fichas A asociadas a las AA de la primera A tienen una réplica suelta en Y, y la ficha A inicial aporta la diferencia A. Las cuentas B reducen esa diferencia en cero o B.

En una apertura inferior `B,v+εA`, si la diferencia de borde ya vale A, el borde superior previo sirve con exceso `A−B`. Si vale `A−B`, la ficha Y atrasada está en esa misma marca, así que el final de su clase base con B sirve con exceso `A−B+v∈[0,A]`. La ficha A suelta de esa columna va después de la base y no afecta ese testigo. Una apertura en la fila superior conserva el final. Con una marca nula se omite la clase de peso cero. Las paredes tienen cortes anidados y cada petición de proyección encuentra el ancho de clase ya verificado.

## Lema de la tabla

El hueco terminal aporta una unidad exclusiva de Y. En final compartido, reservar una columna positiva distinta de e para Y en el último hueco ordinario evita duplicar e. Las transferencias de una marca entre huecos adyacentes se pueden asignar en filas disjuntas. Cuando se necesita la reserva y se ajusta el grupo doble, los intercambios conservan una columna positiva no terminal. Después del flujo Y ocupa todos los huecos y queda entrelazada por detrás de M. El suavizado posterior se aplica solo a las filas inferiores y conserva las cotas de prefijos con primera fila M.

En `m=3` con h aislada queda `N=0`. La tabla consta de Y en h y en el terminal, una fila inferior con el uso restante en h y la indicadora M. El caso no aparece desde ORDINARIO, donde `P=b=0` y la carga de h es a lo sumo uno.

En el argumento del mínimo `l≥y`, una marca individual de carga cero podría quedar sin recibir columna. Si ocurriera, el mínimo sería cero durante todo el reparto. Los individuales positivos no habrían recibido más carga y el doble con reserva seguiría a lo sumo en `2K−1`. La suma regular sería a lo sumo `NK−1`, por debajo de la media exigida. Descartado el cero, bajo `l<y` el único mínimo posible es h sin aislar, tal como usa la cota final del argumento.
