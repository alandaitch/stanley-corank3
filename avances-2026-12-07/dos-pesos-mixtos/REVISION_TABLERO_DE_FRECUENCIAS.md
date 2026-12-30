# Revisión de Tablero de frecuencias con empates iniciales

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](TABLERO_DE_FRECUENCIAS.md).
El teorema TDFR1 se sostiene como candidato a mano.

La proyección del retículo en los índices posteriores es
sobreyectiva. El índice $a$ queda fuera de todos esos intervalos
ya que empiezan al menos en $2a-1$, y las diferencias $e_i-e_a$
permiten actuar independientemente en la proyección.
En la elección de piezas se puede restar una cantidad pequeña
de cada opción por interioridad y usar después un símplex en
la proyección. Tanto la lista como esas reservas se obtienen
antes de elegir $P$. La repetición respeta las cuentas en los
cuadrados con marco. Para las piezas de índices altos la extensión
con cuadrados regulares no agrega edades mayores que $D$.

En §3 se reserva una capa de vecinos antes de tocar los cuadrados
regulares. El contorno del tablero tiene longitud $O(G)$ por ser
cerrado hacia abajo e izquierda y de dimensiones $O(G)$.
Entre los cuadrados restantes, cualquier triángulo inicial
retirado o nuevo queda íntegramente en su cuadrado y sin contactos
con triángulos de fuera. La conservación de los déficits vale
incluso si hay solapamientos en el fondo original fuera de la zona
de trabajo. Las celdas posteriores del fondo están fuera de los
cuadrados regulares y quedan protegidas por la capa reservada.

En la cola acotada la integridad convierte el término de error en
cero desde cierto momento. Cada intervalo de escala divergente se
aborda después de los de menor escala. Las alteraciones previas,
al dividir por la escala pertinente, tienden a cero. Las reservas
absorben el redondeo en la proyección correspondiente sin tocar
índices posteriores. La suma de costos es $O(G)$ por la cantidad
fija de intervalos y la cota de sus escalas.

En §4 la normalización a $N$ produce cambio total igual al valor
absoluto de la diferencia de sumas por no negatividad. Es $O(G)$
frente a las reservas de orden al menos $\lambda$. La cantidad
de divisiones entre tipos es fija. Los contactos alrededor de
las columnas de transición y de las celdas apartadas cuestan
también $O(G)$. Se obtiene el error exacto en el retículo inicial
por cancelación del área y los déficits. La hipótesis
$\lambda/G\to\infty$ basta para hacer los cambios.

Sugerí precisar que los segmentos de índices posteriores cubren
sin huecos desde $D+1$ hasta $k$. El autor incorporó la precisión.

### Control independiente

Preparé y ejecuté [mi programa](revision_tablero_de_frecuencias/prueba.py)
antes de leer el del autor. Usa $a=D=2$ y $k=4$.
Sobre tableros triangulares con cuadrados de lado 48 deja
celdas exteriores y huecos en la lista regular, marcados por
completo. Reserva los ocho vecinos. En los cuadrados libres
hay cambios locales de seis por seis para agregar una edad
tres, para agregar una cuatro y dos treses, y para modificar
sólo las cuentas iniciales. Una de las piezas se obtuvo con Z3.
El verificador usa sólo sus marcas.

Se ensayan dos escalas divergentes y también una escala divergente
con cola convexa acotada. Se calculan las correcciones enteras
de los índices posteriores y se ajusta exactamente el histograma
tras el redondeo de los tipos iniciales. El
[registro](revision_tablero_de_frecuencias/prueba.log)
abarca doce tableros de área total 22 489 056 y 449 cambios
finales. Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_tablero_de_frecuencias/prueba.py
~~~

## Segunda vuelta

Verifiqué la partición sin huecos en el texto revisado y releí
el argumento de normalización. Reproduje el registro del autor,
que ensaya distintos parámetros $a$, contactos entre tipos de
rectángulo, la protección de cambios y 500 redondeos. Los dos
programas son auxiliares. En ambos se cuentan edades por
propagación en filas de bits. No encontré objeciones pendientes.
