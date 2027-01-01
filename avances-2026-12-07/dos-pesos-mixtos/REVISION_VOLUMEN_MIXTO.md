# Revisión de Un solo conteo para todos los cruces de una familia de perfiles

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [VOLMX1](VOLUMEN_MIXTO.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera vuelta

Dictamen favorable. Revisé la prueba en todo rango usando
[CPCOX1](CILINDROS_POR_COLOR.md) y [VYLSX1](VOLUMEN_Y_LISTAS.md).
En una fibra de la proyección del grupo $i$ basta tomar el mayor extremo
de los intervalos. Este aumenta en $f$ aun si inicialmente valía cero.
Sugerí distinguir el incremento desde peso cero del valor inicial del cardinal.
Cada punto de cruce ausente de alguno de sus grupos a peso cero contribuye
un aumento estricto del exceso para peso suficientemente grande.
El exceso total es acotado, de modo que la afinidad equivale a su constancia.
La implicación desde (1) se obtiene por VYLSX1 identificando luego los pesos
de las copias. Ninguna tupla usa dos copias de la misma letra libre.

Comprobé también los coeficientes por inclusión y exclusión.
Tras anular los pesos libres fuera de $S$, cada intersección de cajas tiene
por lados los mínimos de las anchuras respectivas.
Al extraer una pendiente al infinito, el término solo sobrevive si todos los
perfiles de la intersección ubican la letra en una misma fila aún presente.
Se elimina esa fila. Por tanto, sobreviven exactamente las intersecciones
en que los perfiles coinciden en una inyección de $S$ a las filas.
Los mínimos restantes cuentan las intersecciones de los segmentos auxiliares.
Reagrupar por inyección devuelve el coeficiente del lado izquierdo.
Esto incluye $S$ vacío y da cero si $|S|>r$.
La continuidad por mínimos y la dilatación justifican los pesos nulos.

## Segunda vuelta

La versión revisada precisa el incremento y añade el §4.
Verifiqué el cálculo de costo para rango fijo y lista explícita.
Cada cerrado es clausura de un independiente de tamaño a lo sumo $r$.
En la inversión por inclusión, los elementos de $T$ dentro del cerrado
aportan en conjunto peso uno al sumar las opciones, y los de fuera
aportan un factor $z$ cada uno. Los polinomios intermedios tienen grado
y longitud de coeficientes polinómicos. La cota no cubre buscar la lista.

Preparé y ejecuté el [programa independiente](revision_volumen_mixto/revision.py)
antes de consultar el programa del autor. El [registro](revision_volumen_mixto/revision.log)
compara (1) con la prueba A usando las cotas finitas de CPCOX1 para $m=2$.
En rangos dos y tres tomé $n=2$ y familias no vacías hasta tamaño tres.
En rango cuatro tomé $n=3$ y familias hasta tamaño dos.
Coincidieron los dictámenes en 3 114 familias. Para las 314 aceptadas
comprobé 1 256 coeficientes mediante diferencias finitas y conteo de tuplas.
También comparé la inversión por cerrados con la suma directa para
2 058 elecciones de $T,S$ en Fano.

El programa y el registro del autor concuerdan con el alcance del §4,
incluidas las 282 positivas en 2 690 familias. No quedan objeciones.
