# Revisión independiente de TRES_CENTROS_PREPARACION

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [TRES_CENTROS_PREPARACION](TRES_CENTROS_PREPARACION.md), tanto el criterio de intervalos como la condición directa.

## Masa y ventanas

Cada contracción admite las asignaciones de los tres separadores porque los vecinos de un mismo pivote requieren centros distintos y todos los centros pesan igual. La masa que se controla en cada lista lateral incluye las letras fusionadas con su extremo. Al entrar un nuevo distinguido se retira a lo sumo una de esas letras. El pivote anterior disponible para cubrir esa baja tiene peso suficiente. Si el distinguido nuevo es ese mismo pivote no hay baja. El que sale del centro puede ir a cualquiera de los lados sin quitar masa a ninguno.

Si hay a lo sumo un vecino podemos dejar el centro vacío y usar el pivote para reponer una letra trasladada. Para imponer oposición a dos miembros que ya estaban en listas, un único traslado alcanza. Si uno o ambos ingresan desde fuera de las listas no hace falta traslado.

La ventana de [TRES_CENTROS_BIPARTITO](TRES_CENTROS_BIPARTITO.md), §4, solo requiere que ninguna masa lateral disminuya. Desde cada extremo de las tres letras activas, el primer corte tiene exceso a lo sumo el peso del pivote previo. Los saltos siguientes tienen esa misma cota y se alcanza el final de cada lista anterior. Las posiciones desde la derecha dan la ventana correcta porque la masa total aumenta en ese peso. El prefijo adicional fijo conserva sus cortes. La base y la serie son las de [TRES_CENTROS_CAMBIOS](TRES_CENTROS_CAMBIOS.md), §2.

## Preparaciones simultáneas

En una preparación con dos vecinos se distingue un miembro de la pareja nueva y alcanza con fijar su lado para cuando vuelva a alguna lista. Incluso si el otro miembro es el pivote entrante y debe cubrir la baja, primero se pone ese pivote en el lado obligatorio y luego se reserva el lado opuesto para el distinguido. Con tres vecinos ya hay una pareja de llegada en lados opuestos. La nueva debe ser esa pareja o contener al distinguido actual. Las dos opciones se realizan sin mover de lado a ninguna letra que deba seguir en lista.

Un miembro de una pareja todavía vigente puede pasar por el centro en una fila intermedia. Al regresar no provoca una baja. La condición de disjunción excluye que otra preparación le exija un cambio de lado mientras dure la reserva. Tampoco puede necesitarse para una reserva previa el pivote que acaba de entrar, por los índices admitidos. Si los intervalos solo se tocan, primero se satisface la pareja entrante y luego se guarda la nueva. Los tres vecinos de la fila de llegada quedan así distribuidos uno por cada separador.

Para la condición directa se toma $r_i=i-1$. Al descartar el posible pivote recién incorporado quedan al menos dos candidatos anteriores. Con dos vecinos en la fila previa hay al menos uno común y con tres hay al menos dos comunes por (1). Los intervalos unitarios no se solapan. Esta reducción no requiere que el grafo de vecinos sea bipartito. No se demuestra que siempre exista una familia de preparaciones.
