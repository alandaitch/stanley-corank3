# Revisión de la obstrucción de registros y los paquetes móviles

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Leí [Obstrucción de registros](OBSTRUCCION_REGISTROS.md) y [Paquetes móviles](PAQUETES_MOVILES.md) sin leer programas del autor.

## Ronda 1. Alcance del modelo

Comprobé la posibilidad de elegir la raíz lejos del centro geométrico $R$. Antes de $R$ todas las emisiones están en una sola rama por conexión con la raíz elegida. Las aristas con sentido invertido respecto de $R$ se encuentran en el camino ya recorrido hasta él. Así, tras $R$, incluso en la rama inicialmente tocada, todo paso a $S$ exige un $G$ y todo paso a $G$ exige un $C$.

La segunda $S$ de una racha anterior a la última $G$ de un tramo necesitaría su $G$ guardado, por ser menor que todos los vértices de ese tipo. El $C$ de la última $G$ no puede emitirse de nuevo y desde ese paso los pesos previos hasta la última $G$ impiden recuperarlo. Lo mismo vale para $R$ hasta el último $C$. Es imposible con dos registros, incluso si tras cada emisión se pueden guardar otros vértices recuperables. Las cotas de cinco y nueve para las colas largas cuentan por separado una primera $S$ con un peso previo sin restricción y hasta cuatro por cada progenitor que se puede conservar después. Tras el último $C$ hay a lo sumo un paso con peso previo de ese nivel y luego solo quedan dos registros para emitir hasta $2d$ nietos adicionales. El exceso de hojas exigidas es al menos $3d^2-27d-18$, positivo ya para $d=10$ y creciente a partir de allí. El ejemplo excluye precisamente ese modelo.

## Ronda 2. Transporte de la parte

En el recorrido en profundidad, el centro anterior es el progenitor al ir al primer hijo y una hoja de otro subárbol al retornar. La reserva para el primer hijo no coincide con la marca entrante, pues se repetiría la pareja de esa marca y el centro. En el paso por movimiento del paquete, al mover $H$ antes de $I$, cualquier corte anterior interno a $H$ sirve con el final común de los dos tramos. La diferencia es $M-t$ aun si el primer o el último corte interior está pegado a una frontera. El final antiguo de $p$ puede saltar todo $H$ porque $M\le W$. En el resto, para un desplazamiento $\delta$ entre cero y $W$, el intervalo de posibles testigos contiene el corte local original como posición y tiene $W+1$ enteros. No puede estar en el interior de un salto de longitud a lo sumo $W+1$. Si sale del tramo incluye un extremo. Para un paquete individual sin cambio de cortes no hace falta una cota de longitud. Esto verifica el caso de marcas repetidas en ramas distintas.

## Ronda 3. Transporte del progenitor

Revisé la ampliación que usa el menor de los dos pesos. Para $P\le W$ mover $p$ al otro lado de $I$ y anteponer $W$ desplaza el tramo intermedio en $W-P$ y los tramos exteriores en $W$. El corte nuevo tras $W\,L$ sirve al inicio antiguo de $p$ con avance $W$ y al final con $W-P$. Si se inserta $p$ antes de $H$, el primer bloque antiguo en $H$ tiene peso al menos $u$. Por ello todo corte local positivo alcanza hacia atrás un corte local nuevo también positivo. El comienzo usa el corte previo a la fusión. Si se inserta $p$ después de $H$, el último bloque antiguo pesa al menos $u$ y todos los cortes locales anteriores a su final se redondean en el tramo de longitud $M-u$, con ambos extremos todavía disponibles. Esto incluye $M=u$. El final usa el final de la pareja. La preparación de la marca siguiente solo requiere ubicar un bloque en un extremo, compatible con la reserva actual aun cuando sean el mismo bloque. Si se refleja la comparación se invierte también el lado preparado y se puede volver a la orientación original sin modificar la palabra anterior.

En la entrada uniforme bastan las cajas de tres segmentos para la lista de sueltas y parejas. En la versión de rectas de un centro más largas hace falta la proyección indicada. Las palabras usan grupos reales, incluido el único progenitor en cada pago. La obstrucción de la primera ronda admite este segundo procedimiento al tomar marcas distintas pequeñas, sin contradicción.

Dictamen favorable a las dos notas.
