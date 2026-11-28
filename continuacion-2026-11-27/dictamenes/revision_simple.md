# Revisión independiente de D′

Revisé la variante que ofrece \(h_i=\min(k,f_p+p-i)\).
Revisé también la implicación desde sus cadenas hasta el polinomio h.
La conclusión favorable comprende duales simples de rango tres.
La revisión fue realizada por otra instancia de IA.

## Diferencias y salidas

Si \(h_i<k\), quedan a lo sumo \(p+f_p=i+h_i\) filas.
Cada ronda regular para i retira por lo menos \(i+1\) filas.
Para d rondas restantes de ese tipo, resulta \(h_i\ge(i+1)d-i\).
Los pagos de c rondas suman al menos \(c+(i+1)\binom c2\).
La primera ronda paga k separadamente.
Si el nivel conserva necesidad positiva, la cota de unión implica \(c<\beta_i\).
La diferencia de necesidades consecutivas vale \(\beta_{i-1}-c>0\).
El primer nivel impagable tiene resto menor que su oferta.
Los restos descienden estrictamente hasta cero.
Las ofertas descienden a lo sumo uno por nivel.
Así, cada resto positivo cabe estrictamente debajo de su oferta.
Asignarle su propia fila certifica el emparejamiento.
El nivel uno recibe dos filas.
El intercambio habitual permite elegir las menores suficientes.

## Auditoría de los cargos

Cada exceso de compresión se distribuye entre reservas anteriores de estricta longitud intermedia.
Las filas libres intermedias son hasta \(p-i-1\).
Las demás longitudes intermedias corresponden a reservas anteriores.
El retiro ordinario siempre quitó un prefijo superior.
Cada exceso de salida se distribuye análogamente entre longitudes desde el pago.
Inventariamos cada unidad mediante su reserva anterior y su fila retirada.
Dicho par se usa una sola vez.
Dos cargos a la misma reserva retiran filas distintas, estrictamente mayores.

Numeremos las reservas desde uno y fijemos la número ℓ.
Tomemos la primera ronda posterior con hasta p filas mayores que esa reserva.
Antes, ningún cargo de compresión pudo tocarla.
Tal cargo requiere \(f_p\) estrictamente menor que la reserva.
Los cargos previos vienen exclusivamente de reservas posteriores.
Si hay z reservas al comienzo de esa ronda, hubo hasta \(z-\ell\) cargos.
Desde entonces quedan hasta p filas mayores.
Cada cargo futuro utiliza una diferente.
Al suponer agotamiento, agregamos como cargos pendientes las filas mayores todavía libres.
La suma total para ℓ queda acotada por \(z-\ell+p\le J-\ell\).
Una ronda de agotamiento siempre cumple la condición elegida.
Ninguna ronda posterior a la salida del nivel uno necesita comprobarse.
Así queda justificada la cuenta aun con la última reserva doble.

El término adicional \(h_0-h_1\) suma hasta \(\lfloor k/2\rfloor\).
En su primer incremento quedan hasta k filas.
Cada incremento consume al menos dos filas.
Las identidades del área y (S2) dan contradicción ante un eventual agotamiento.

## Construcción independiente del ideal

Conservo las cadenas originales para construir las composiciones.
En altura \(s-1\), una cadena activa tiene tamaño
\[
 1+\#\{i:t_i\ge s\}.
\]
Para \(s<k\) pierde a lo sumo una unidad entre alturas.
Las únicas etiquetas repetidas permitidas son k.
Cada cadena que decrece desprende una unidad, salvo la última modificada.
Cuando ninguna decrece, quitamos una unidad suelta.
La desigualdad de ocupación garantiza suficientes unidades.
Los cortes entre composiciones consecutivas difieren por cero o uno.
Por eso las escaleras forman un ideal.
Cada maximal de la altura \(s-1\) tiene grado total \(n-3\).
Las cantidades de partes por tamaño coinciden con la transformación del polinomio de Tutte.
Verifiqué algebraicamente las identidades del Teorema 8 y el Corolario 9 del repositorio.

El control independiente construyó 188 espacios por incidencias.
Materializó 128 ideales, con 128.273 monomios.
Cada monomio pasó controles de divisibilidad y maximalidad.
La cuenta independiente usa conjuntos independientes del dual.
Sus complementos generadores tienen al menos tres puntos.
Cada complemento no generador pertenece a una única recta.
El cambio de base desde el vector de caras reproduce el polinomio h.
Verifiqué 200 unidades de compresión y 231 unidades de salida.

Ejecutá `python3 revision_simple.py` junto a `geometry.py`.
