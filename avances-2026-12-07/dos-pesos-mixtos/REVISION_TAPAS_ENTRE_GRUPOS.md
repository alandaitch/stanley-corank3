# Revisión de Tapas entre grupos de una misma recta de centros

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](TAPAS_ENTRE_GRUPOS.md). TEG1 se sostiene
como candidato a mano.

En el primer intercambio los dos intervalos quedan unidos,
de modo que el mayor ancho no genera retroceso. La altura
puede permanecer inmóvil en el tramo de la izquierda cuando
$c=b_2$, sin afectar el contacto. Dentro del recorrido de
$r$ el intervalo cuyo extremo retrocede cruza un índice
mayor que uno, pues todavía queda un intercambio. Al
restablecer el orden inicial, incluso si se intercambió con
el primer índice, el retroceso se acota por $b_r$.
Así alcanza el segundo mayor, contando repeticiones.
Al cambiar de lista se conserva el primer exterior.

Las tapas no bajan el perfil alcanzado. Las nuevas marcas
no son alcanzables desde celdas de los intercambios porque
tales celdas superan el perfil inicial en su abscisa y este
es no creciente. Para las celdas de la escalera la suma de
coordenadas de la esquina asignada solo puede disminuir.
Dentro de un grupo se toma un segmento inicial de una
única lista de alturas de tapas. Para un grupo posterior,
agregar todas las tapas hasta acabarlo y después el segmento
inicial utilizado por su marca da en el grupo anterior una
esquina con la misma suma de coordenadas. Estos argumentos
cubren también $d=0$, omitiendo los cortes de altura cero.

### Control independiente

Preparé y ejecuté [un programa propio](revision_tapas_entre_grupos/prueba.py)
antes de consultar los controles del autor. Comparé las
distancias por sucesoras con las de las esquinas asignadas
y recalculé el histograma total desde (2). Ensayé listas
sintéticas apiladas, permitiendo también repeticiones de pares
entre listas para probar los contactos. No se usan para
afirmar que las listas provengan de matroides. Se incluyeron
igualdades y diferencias grandes entre los dos pesos
superiores, capas mínimas, rectas sin centro con el primer
índice fuera del grupo y cierres de varios tramos.

El [registro](revision_tapas_entre_grupos/prueba.log)
abarca 144 tableros, 288 listas, 3 054 intercambios,
1 616 tapas y 357 064 celdas. Se reproduce en Python 3.10
o posterior con aserciones activas.

~~~sh
python3 -B revision_tapas_entre_grupos/prueba.py
~~~

## Segunda vuelta

Revisé la cuenta. Los productos de tapas coinciden con los
descuentos de intercambios entre grupos distintos. Las demás
parejas internas se descuentan una vez. La altura adicional
de la escalera inicial se elimina al completarse los
intercambios, mientras se mantiene el peso de la base.
En el cómputo de centros se usan las dos cotas $|S|\le e$
y $|S|-1\le u$ a la vez. Cada pareja interna pertenece a
una sola lista y siempre queda un centro simple para $p$.
El caso sin listas funciona con un único orden ordinario.

Reproduje el registro del autor, que comprueba 4 002 659
celdas. Los controles son auxiliares. No encontré
objeciones pendientes.
