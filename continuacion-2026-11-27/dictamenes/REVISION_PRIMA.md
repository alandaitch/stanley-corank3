# Dictamen independiente sobre la variante comprimida

Revisé la definición y la demostración de D′.
Reimplementé ofertas, reservas, cobros y construcción de monomios.
El programa no importa código del repositorio ni del autor de D′.
La revisión es de otra instancia de IA. Falta revisión humana.

## Puntos críticos

1. **Compresión.** Una fila física del bloque puede recibir una oferta menor que k.
   Esto importa para la pérdida entre las ofertas cero y uno.
   El primer incremento exige h₁<k y fₚ<k.
   Desde fₚ quedan hasta fₚ filas, contando fₚ.
   Hay p filas anteriores, luego quedan hasta p+fₚ=h₁+1≤k.
   Cada incremento consume dos filas diferentes. La pérdida acumulada es hasta ⌊k/2⌋.

2. **Vida.** Supongamos que al nivel i le quedan d rondas regulares comprimidas.
   Entonces faltan al menos (i+1)d retiros distintos.
   En esa ronda quedan hasta hᵢ+i filas.
   Por tanto hᵢ≥1+(i+1)(d−1).
   La suma triangular deja menos rondas comprimidas que βᵢ.
   Usamos Rᵢ−k≤C(βᵢ,2), por unión de las rectas correspondientes.
   Esto garantiza orden estricto cuando el segundo resto es positivo.

3. **Filas del mismo largo.** Sólo las filas de longitud k pueden repetirse.
   Un cargo a una reserva necesita una fila estrictamente mayor.
   Así, una reserva de longitud k nunca recibe cargos.
   Al cobrar compresión, sólo cuentan longitudes estrictamente intermedias.
   Las repeticiones del extremo superior disminuyen los largos intermedios libres.
   La cantidad mínima de reservas cobrables sigue siendo fᵢ−hᵢ.

4. **Primer cruce de una reserva.** Antes del cruce, sólo hubo cargos de reservas posteriores.
   Cada uno corresponde a una reserva posterior distinta.
   Incluimos las creadas dentro de la propia ronda donde nació la reserva.
   Después del cruce, cada cargo retira una fila mayor que seguía libre.
   Las filas mayores que sobreviven hasta la escasez hipotética nunca recibieron ese cargo.
   Sus pares pendientes pueden sumarse a los cargos efectivamente cobrados.
   Juntos tienen la misma cota J−ℓ para la reserva número ℓ.

5. **Escasez.** Si quedan m≤p filas, ninguna puede medir k.
   En caso contrario quedarían al menos k−z≥p+1 filas.
   Cada longitud menor ausente debajo de una fila libre identifica una reserva.
   Así, la suma de longitudes es C(m+1,2) más los pares pendientes.
   La cota combinada de cargos y pares fuerza demanda ponderada hasta uno.
   Una necesidad positiva implica necesidad positiva del nivel uno.
   Su contribución ponderada por sí sola alcanza dos.

6. **Finales.** Después del primer déficit, las ofertas bajan como máximo una unidad.
   Los restos positivos bajan al menos una.
   Cada salida positiva cabe estrictamente debajo de su oferta.
   La fila física propia sirve para cada nivel.
   Cuando sale el primero, también permanece su fila duplicada de índice cero.
   El intercambio justifica elegir siempre la menor fila suficiente.

7. **Cadena a monomios.** En el piso s, cada cadena conserva
   uno más la cantidad de etiquetas mayores o iguales a s.
   Cuando conserva sólo uno, se vuelve una unidad ordinaria.
   Entre pisos cada bloque marcado baja hasta una unidad para s<k.
   Los bloques menguantes, salvo el último, desprenden una unidad adicional.
   El último sólo decrece. Los nuevos cortes coinciden con anteriores o sus predecesores.
   Si ningún bloque decrece, se elimina una unidad ordinaria.
   Existe por capacidad en el siguiente piso.
   La capacidad adicional garantiza dos o más partes en cada piso.
   Es la construcción de los teoremas 8–9 y el corolario 9 del repositorio.

## Cómputo

Para la prueba numérica usamos B₀ calculado por el área.
Exigimos S2 y monotonía de los B.
Sólo exigimos Rᵢ−k≤C(Bᵢ,2) desde i=2.
Esto permite perfiles sin realización geométrica.
Enumeramos 3≤K≤10, 2≤k≤16 y 1≤J≤min(K−2,k−1,5).
Las secuencias B₁,…,Bⱼ bajan desde un máximo de min(14,⌊área/3⌋).
Se verificaron 329.381 perfiles de esta caja.

Además construimos 1.150 espacios mediante incidencias.
Otros 27 casos provienen de planos afines primos y restricciones.
Se revisaron 956.817 rondas en total.
Hubo 23.471 unidades de pérdida por compresión de ofertas.

En 257 espacios construimos explícitamente todos los monomios.
Verificamos divisores inmediatos y grado de cada maximal.
Contamos independientes del dual mediante sus complementos en el espacio original.
Transformamos ese conteo al vector h y comparamos grado por grado.
Todos los controles terminaron correctamente.

El argumento revisado demuestra H para un dual simple.
La regla original D conserva ofertas distintas.
La revisión no permite transferirle la prueba de terminación.
