# Revisión de Reservas por configuraciones de columnas

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](RESERVAS_POR_CONFIGURACIONES.md).
RPC1 y RPC2 se sostienen como candidatos a mano.

En RPC2 la desigualdad de ancho para $d>c$ da lugar a
$\lfloor(d-2)/2\rfloor+2$ parejas. Bastan para los dos signos
del pulso de PDP. El paso del funcional al retículo conserva
las bandas extremas. Para $c=2$ y $d>2$ están disponibles
las alturas dos y tres para completar los múltiplos de $c+d$.
Para $c=d=2$ se usa el cambio de suma cero hasta dos de PDP.
En el caso $a=1$ el bloque que incluye la preparación de PET2
sí cumple la cota de la fila superior, para ambos signos.

Verifiqué (5) tanto con $d$ mayor que el índice como cuando
la truncación por $w$ desaparece. En los rellenos del §3
las edades altas se conservan porque el siguiente grupo
empieza más arriba en suma de coordenadas tras la traslación.
Con $d=0,1$ el lado derecho conserva todas las diagonales
que se necesitan. El caso $d=1$ pide además un déficit por
recta. En el §4 para $c=3$ las fórmulas se mantienen en
$F=5$, donde no se necesita la cuenta constante cuatro.

### Control independiente

Preparé y ejecuté [un programa propio](revision_reservas_por_configuraciones/prueba.py)
antes de consultar el programa y el registro del autor.
Calculé distancias mediante sucesoras en bandas para centros
no simples, rectas sin centro o con centro unitario, piezas
del §4 y contactos entre las tres zonas de un tramo.
Usé el ajuste ordinario en la zona derecha del tramo.
Recalculé los repartos de cantidades con fracciones, incluido
el uso repetido de un índice en la segunda configuración del
segundo ejemplo. El [registro](revision_reservas_por_configuraciones/prueba.log)
abarca 2 517 753 celdas y 54 repartos. Se reproduce en
Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_reservas_por_configuraciones/prueba.py
~~~

## Segunda vuelta

Revisé las divisibilidades y los contactos de los §§5 y 6.
La igualdad de áreas se deduce de (7), y por (8) el ajuste
residual en grados bajos no crece con $U$. La reserva del
índice $i_0$ tiene margen estricto por la cota de $t$.
Cada paquete cabe en cualquier tramo con capacidad positiva
que no se haya agotado. Al nivel del ajuste, la franja de
ancho $s$ protege la parte conservada del tramo. A su vez la
salida por la derecha de esa franja pasa por un borde con
edad a lo sumo uno. La cota de los cambios de edades por encima
de $D$ es independiente de $\gamma$, así que se pueden fijar
los parámetros en el orden indicado.

Reproduje el registro del autor, con 745 653 celdas y
600 asignaciones. Los controles son auxiliares.
No encontré objeciones pendientes.
