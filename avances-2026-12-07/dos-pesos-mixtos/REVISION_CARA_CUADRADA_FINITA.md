# Revisión de La cara cuadrada en piezas finitas

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](CARA_CUADRADA_FINITA.md).
El resultado de interioridad real se sostiene como candidato a mano.

En §2 al sustituir los tres vectores en el funcional normalizado
se obtienen las desigualdades indicadas. Para $i>a/2$ se toma
$u=a-i$ en la tercera y para $i\le a/2$ se usa $u=i$ en la
segunda, con $G(a)=G(0)$. Se obtienen todas las desigualdades
de duplicación sin pedir que la duplicación sea biyectiva.
Una vez anuladas las coordenadas de índice al menos $a$,
la anulación en $R$ elimina el único coeficiente que queda en
el espacio de los empates. La prueba por compacidad se hace
en ese espacio, de dimensión fija.

En §3 la cota inferior de $Y_i$ resulta de que, si se necesita
recortar, el sobrante es estrictamente mayor que $Y_{i-1}-N-T$.
Cuando se refleja la división, basta volver a marcar las piezas.
En las cuadrículas de $S_u$ la marca de otra pieza alcanzable
tiene suma de coordenadas mayor que la de la segunda marca propia.

Verifiqué en §4 la edad en las $u$ filas extra de abajo.
Para $i\ge a$ basta la marca inmediatamente superior del mismo
índice, que da $(i-a)+j+h\le2a-2$. En la banda las salientes
alcanzan la franja inferior en las últimas $u$ columnas del
mismo índice. En el primer índice estas ya pertenecen al
ancho admitido por la franja inferior. Las dos escaleras
laterales tienen ancho total $O(K)$ y alturas $O(K)$.
Tras dividir por $KMw$ quedan los pesos $h$ y $2(N+T)$.

En §5 comprobé los tres intervalos de la tabla, incluidos los
recortes extremos. El triángulo de $C$ no pasa de la parte media
por $2u\le a$. En la parte media con $x\le-a$ e $y>u$, el
camino a $J$ tiene avances a lo sumo $a+u-1$ y $a-u-1$.
Los demás casos también dan la cota $2a-2$.
La unión en el contacto deja un intervalo de largo $w$,
desplazado $c$ a la izquierda por franja.
Las alturas de las franjas completadas suman $Kh+2b+u$.
Las ampliaciones laterales tienen ancho $O(K)$ y el
perímetro de la banda es $O(M+K)$. Así el error total dividido
por el área tiende a cero. El paso simultáneo a un mismo
cuadrado preserva los empates y permite el marco prescrito.

### Control independiente

Preparé y ejecuté [mi programa](revision_cara_cuadrada_finita/prueba.py)
antes de leer los controles del autor. En ambas familias de signo
negativo genera directamente las franjas terminadas por filas y
añade las marcas de los extremos. Comprueba cada triángulo y la
edad máxima. Calcula las distancias periódicas reduciendo los
destinos por los generadores y compara el perfil central con el
periódico celda a celda. Verifica que las discrepancias se limitan
al contorno, con una cota de orden $M+K$ para cada $a,u$.

El [registro](revision_cara_cuadrada_finita/prueba.log) abarca
120 bandas, con $2\le a\le9$, $1\le u\le a/2$, $K=2,3,5$
y $M=aK^2$. Se revisaron 7 789 120 celdas en total.
Se reproduce en Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_cara_cuadrada_finita/prueba.py
~~~

## Segunda vuelta

Releí las cuentas de cierre y de límite. El programa del autor
verifica además la igualdad de dominios en la unión de piezas
de $Q_u$, la familia $S_u$ y el argumento de separación para
valores finitos. Reproduje el registro con los 64 pares de
cada familia y la eliminación de funcionales para $2\le a\le40$.
Los controles son auxiliares. No encontré objeciones pendientes.
