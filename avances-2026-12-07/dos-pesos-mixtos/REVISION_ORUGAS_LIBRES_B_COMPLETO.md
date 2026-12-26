# Revisión de Todas las marcas en orugas con tamaños impares

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel sin consultar programas ni registros. No hay prueba general de la conjetura.

Dictamen favorable para [Todas las marcas en orugas](ORUGAS_LIBRES_B_COMPLETO.md). Revisé la terminación del caso $b>c$ a partir de las palabras ya verificadas de [Dos cambios consecutivos](ORUGAS_LIBRES_B_DOS.md), en adelante DC.

## Ronda 1. Paso de $K$ a las hojas especiales

En las cuatro palabras $D$ de DC están todas las longitudes de residuo uno. Esto vale al comenzar por $CL$ y en las rachas $BX^{2e}$. Cada $BSB$ conserva su último corte, el segmento $BSCL$ conserva el corte tras la $C$ y las copias de $SL$ desde residuo tres conservan el corte tras la $S$. Los tramos finales no suprimen ninguna otra longitud de residuo uno. Es importante mantener cerradas las $L$ reales, pues los cortes presentes de residuo dos toman entonces solo el valor dos.

En la comparación negativa desde $K$, las longitudes internas de residuo cero con exceso dos pueden usar la misma con cero o la anterior con uno. En residuo uno se llega desde uno a uno o a menos uno. En residuo dos se retrocede desde cero a cualquiera de esas dos posibilidades. En residuo tres, si falta el corte propio de valor uno, existe el anterior de valor dos porque no faltan dos longitudes consecutivas. El final conserva su valor dos. Esto da el signo negativo desde cualquier origen $K$ sin relación entre índices de las dos hojas.

## Ronda 2. Las dos listas de hermanos

En el orden $y$, hojas de $x$, hojas de $y$, $z$, las dos aristas interiores son de marca $C$. El primer pago por $x$ se hace a izquierda en $y$, que usa el patrón $f$. Es una salida admitida desde el estado $Y$ porque $y$ recibe $C$. La primera hoja de $x$ usa el cambio positivo de marca con $x$ fijo a izquierda y deja a $y$ a derecha, tocando la parte activa. Las demás hojas de $x$ mantienen esa posición de $y$. Ninguna necesita fusionarse con él.

La comparación a la primera hoja de $y$ abre el pago de $x$ y agrega la última hoja de $x$ por izquierda. Sirve el signo negativo desde $K$ a $f$ o directamente a $D$ si hay una única hoja de $y$. En los dos casos se conserva el corte $M-\beta$ previo a la última $B$. El corte local $M$ que desaparece al fusionar $y$ solo podía servir al propio $M$ con signo negativo. Su sustituto tiene avance global $w-\beta$ en la ventana por $w\ge\beta$. Desde las hojas de $y$ se continúa con $y$ a derecha, hasta $z$ inclusive, y el último cambio de marca de $B$ a $C$ usa el signo positivo. La fila de $z$ tiene dos incidencias $C$ porque emite alguna. Así están disponibles las fórmulas de $Y$ de DC, §4.

## Ronda 3. Rachas, inversiones y cierre

Desde el patrón $K$ se puede recorrer la lista a izquierda, incluso si el progenitor es especial. Desde $f$ el tamaño impar de una racha exige consumir un especial antes de las parejas. Hecho esto, todo estado $Y$ que aún encuentre especiales tiene al menos dos por procesar. El primer paso de cada pareja es precisamente la salida a un hijo de marca $C$ requerida por $Y$. Si ya no quedan especiales, el progenitor alcanzado emite alguna $C$ y el argumento de DC, §4, conserva la misma salida, incluso adelantando a un interior con todas las salidas de marca $B$. Ese interior no es especial.

No queda ningún hijo pendiente al terminar una pareja. La inversión de lectura ocurre después de abrir el pago anterior y no cambia los centros exteriores ni la cola fija. El caso $c=1$ no tiene especiales y los otros dos órdenes de tamaños ya están tratados en las referencias. Las ventanas de entrada y los enlaces de componentes se mantienen. No quedan objeciones.
