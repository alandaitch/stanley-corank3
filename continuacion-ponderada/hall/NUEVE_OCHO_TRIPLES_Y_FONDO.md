# Nueve clases ponderadas con ocho triples internas

**Teorema.** En la familia descrita abajo, el h-vector dual admite un ideal puro.

Sean nueve clases excepcionales, de pesos enteros mayores o iguales a dos.
El resto tiene peso uno.
Toda recta incidente en una clase excepcional tiene hasta tres puntos simplificados.
Las rectas enteramente unitarias tienen tamaño arbitrario.
Suponemos exactamente ocho triples dentro del conjunto excepcional.

Las ocho triples consumen 24 parejas excepcionales distintas, entre las 36 posibles.
Quedan doce parejas donde puede incorporarse alguna unidad.
Asignamos una máscara de doce bits que registra exactamente dichas incorporaciones.
Si una máscara viola incidencias globales, puede incluirse igualmente en una prueba suficiente.
La construcción sólo se aplica finalmente a las geometrías que existen.

Ordenamos las clases según sus pesos con desempates libres.
El [clasificador de etiquetas](dos_extremos_exhaustivo_9.cpp) recorre las triples sin repetir ninguna pareja.
Así aparecen 4.974.480 sistemas etiquetados.
Como cada sistema termina con sus doce parejas ordinarias, ya determina un espacio lineal genuino.
El [criterio de dos extremos](NUEVE_CON_POCAS_TRIPLES.md) funciona directamente en 4.836.528 sistemas.
Quedan 137.952 etiquetas repartidas en trece órbitas. [Registro](clasificar_ocho_internas.log).

| Tipo | Etiquetas por certificar |
| ---: | ---: |
| 73 | 240 |
| 99 | 720 |
| 100 | 360 |
| 114 | 19.260 |
| 115 | 7.560 |
| 116 | 8.400 |
| 117 | 5.040 |
| 118 | 5.400 |
| 119 | 2.700 |
| 120 | 38.520 |
| 121 | 18.072 |
| 122 | 24.120 |
| 158 | 7.560 |

Para el tipo 158, las ocho triples son una configuración regular sobre ocho clases.
La novena clase no pertenece a ninguna triple puramente excepcional.
El [lema del ancla aislada](ANCLA_AISLADA_DE_PESO_LIBRE.md) admite cualquier peso para dicha clase.
Acepta también todas sus mezclas con clases unitarias y los otros ocho centros.
Se aplica sobre la [pila regular de ocho centros](OCHO_REGULARES_Y_FONDO.md).

En los otros doce tipos usamos las [pilas de prefijos](NUEVE_CON_DIEZ_TRIPLES.md).
Delante van los grupos con alguna clase excepcional previamente incorporada.
La cola admite los grupos puramente unitarios de tamaño uno o dos.
Para cada máscara se buscan comparaciones entre las sumas prefijas de filas vecinas.
Sus diferencias son afines en los pesos; sus pendientes se comprueban sobre las diferencias sucesivas.
El verificador además puede descartar una brecha completa entre dos cortes consecutivos.
El criterio incluye las costuras entre los dos segmentos de la fila.
Cada comparación vale simultáneamente para todos los pesos crecientes, incluso con empates.
El lema de pegado convierte las filas compatibles en un ideal puro del grado correcto.

La [descripción de los diccionarios](AUDITAR_NUEVE_INTERMEDIAS.md) permite recuperar cada orden sin el buscador.
La auditoría compara todas las máscaras y todas las etiquetas pendientes.
El [ensayo en geometrías completas](incidencias_diccionario_nueve.py) compara los coeficientes y los volúmenes.
Para reproducirlo, ver [los comandos](../REPRODUCIR_NUEVE_INTERMEDIAS.md).


El [control de claves](claves_ocho_internas.log) agotó exactamente las 137.952 etiquetas residuales.
Las doce tablas aportan 130.392 etiquetas y 534.085.632 máscaras.
El lema geométrico del ancla aislada cubre las otras 7.560 etiquetas.
La [implementación independiente](../local/rev_nueve_intermedias.cpp) aceptó 3.362.214 pilas.
Examinó 772.947.741 ventanas, incluyendo 87.140.693 controles de brechas adaptativos.
El [segundo clasificador](../local/rev_nueve_claves.cpp) verificó todas las claves de cada tabla.
Esto completa la demostración. □

## Corolario para nueve clases

Tomemos cualquier sistema con nueve excepcionales y hasta tres clases por recta incidente.
Entre las nueve clases hay de cero a doce triples, por unicidad de parejas.
Las familias con [hasta siete](NUEVE_CON_POCAS_TRIPLES.md) ya tienen demostración.
El teorema anterior prueba las ocho triples.
El [caso de nueve triples](NUEVE_TRIPLES_NO_REGULARES.md) cubre la siguiente densidad.
Las [tres densidades mayores](NUEVE_CON_DIEZ_TRIPLES.md) también admiten ideales puros.
Así cualquier sistema con nueve excepcionales cumple la conjetura bajo las condiciones indicadas.
Se mantienen los tamaños arbitrarios de las rectas contenidas en el fondo unitario.
Una dilatación común de todos los pesos también conserva la conclusión.
