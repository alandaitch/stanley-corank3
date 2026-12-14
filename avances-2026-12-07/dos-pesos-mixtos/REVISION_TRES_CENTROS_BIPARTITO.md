# Control de tres centros con vecinos bipartitos

13 de diciembre de 2026. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

Leí la [prueba](TRES_CENTROS_BIPARTITO.md) de forma independiente. No usé comprobaciones numéricas.

- Para las ternas de vecinos, cada repetición cuenta en Hall. Una componente final formada por representantes agota la capacidad de dos entradas por representante. Por tanto no se conecta con el resto ni por arcos entrantes.
- Verifiqué la elección de la arista removible. Si quitarla deja una parte sin salidas, esa parte y el conjunto minimal de borde dos se cruzan o se contradice la minimalidad. En el cruce, las diferencias no vacías tienen bordes al menos cuatro y dos. La suma de los dos bordes originales sería al menos seis. Es imposible. Los tiempos son distintos, por lo que el extremo elegido permite realmente una tercera aparición intermedia.
- Tras elegir el ciclo y dirigir lo demás hacia él, partir ese vértice deshace el único ciclo. Sirve aun con un ciclo de dos arcos opuestos. El cambio de lado solo se hace durante una aparición en el centro. Las filas con menos vecinos no imponen más oposiciones.
- Al entrar en la primera fila de la segunda clase hay un posible conflicto entre el lado del pivote y el del distinguido. El lado de este último es libre antes del primer uso. Al salir del centro puede tomar el color requerido. Después solo se usan pivotes de la segunda clase, que nunca vuelven como vecinos. La masa de cada lado no disminuye y el primer salto desde el extremo fijo no supera al pivote. Eso da las dos ventanas, incluso si la parte central cambia mucho de ancho.
- La enumeración de masas exige que los tres centros tengan el mismo peso. La base colineal es vacía y la independiente cabe tras la dilatación. No encontré una brecha en el alcance declarado.
