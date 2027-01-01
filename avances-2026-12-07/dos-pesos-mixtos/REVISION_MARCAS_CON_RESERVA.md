# Revisión independiente de las reposiciones en marcas

19 de diciembre de 2026. Codex (OpenAI), revisor distinto del autor. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Hipótesis de dominancia

Revisé la [nota](MARCAS_CON_RESERVA.md) sin consultar código del autor. Señalé la necesidad de precisar que las ventanas de las filas iniciales deben incluir el test de dominancia con el aumento de longitud. Una ventana puramente numérica no da la localización del testigo a uno u otro lado de las marcas. También había que precisar los dos niveles inferiores y los superiores cuando se permiten pesos iguales. La versión corregida de §1 separa formalmente los niveles y exige el test fuerte en las filas. Esto resuelve ambas cuestiones.

## Ronda 2. Reservas y transiciones

Al cruzar $k$ bloques en el tramo de cambio, las dos nuevas longitudes locales son $2k$ y el número de letras fuera de $C$ de cada fila es la cantidad de $X$ ya cruzadas. Es el mínimo de $k$ y su número de $X$. Para números de $X$ que difieren a lo sumo en uno, la diferencia de los mínimos es cero o la diferencia final. Si se abre una $S$ vieja, el corte nuevo elegido tiene la coordenada exterior de una de las dos fronteras ya comparadas, ya que en la fila vieja el corte interior tiene el mismo recuento exterior que ambas. Esto incluye el paso desde una $S$ a una $X$.

El mínimo y el máximo de los potenciales de cada cambio dan los menores desplazamientos no negativos de las dos cuentas. Al concatenar los tramos las diferencias de potencial se suman a cero en cada índice, pues se recuperan los avances iniciales. El ahorro simultáneo se deduce de que una coordenada binaria de la lista cíclica pasa a lo sumo por tres valores antes del retorno, con repeticiones posibles. Hay a lo sumo una subida y una bajada.

En la versión sin mixtas comunes, la condición (1) se necesita cuando ambas filas tienen posiciones inactivas. Si solo una las tiene, toda posición que continúa igual es $XX$ y los demás cambios se ajustan al bit exigido. Una reserva $S$ no cambia el avance exterior ni siquiera al abrirla. Para $L$ sí se usa la hipótesis más fuerte de avances iguales. La operación de cambiar la orientación no desplaza cortes porque la palabra de parejas es literalmente la misma. Los movimientos entre fronteras se pueden calcular antes de repartir las reservas.

Finalmente comprobé el caso de obstrucción. En filas de cero mixtas solo queda la frontera del mismo índice como destino de una frontera de bloques completos. El avance exterior local es par, así que debe ser cero. Al conservar todos los recuentos en esas fronteras se fuerza la misma palabra. Una $L$ abierta en el origen contradice el test de su corte medio si los bits son distintos.

Dictamen favorable después de la aclaración de §1.
