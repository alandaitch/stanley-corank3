# Nueve triples internas entre nueve clases ponderadas

**Teorema.** En la familia descrita abajo, el h-vector dual admite un ideal puro.

Sea A un conjunto de nueve clases excepcionales, de pesos enteros al menos dos.
Las demás clases tienen peso uno y forman un fondo arbitrario.
Toda recta incidente en A contiene dos o tres clases simplificadas.
Nos interesan los sistemas con exactamente nueve triples enteramente contenidas en A.

## Dominio finito

Hay treinta y seis parejas excepcionales; las nueve triples consumen veintisiete.
En las nueve restantes puede incorporarse una clase del fondo por pareja.
Obtendremos 512 firmas por sistema etiquetado.
Las etiquetas de cero a ocho indican pesos crecientes, admitiendo empates.

El [clasificador exhaustivo](dos_extremos_exhaustivo_9.cpp) agrega triples en orden lexicográfico y descarta parejas repetidas.
Así visita 1.434.720 sistemas etiquetados con exactamente nueve triples.
Sobre cada uno ensaya la condición de las [dos mayores partes](NUEVE_CON_POCAS_TRIPLES.md).
Los éxitos cubren simultáneamente todas las ponderaciones y todas las incidencias permitidas con el fondo.
Quedan 777.240 etiquetas tras esta primera prueba. [Registro](nueve_residuales_nueve.log).

Para clasificar el resto, el [clasificador por órbitas](clasificar_pendientes_nueve.cpp) comienza con todas esas etiquetas.
Después examina los representantes candidatos en [el inventario](sistemas_triples_9.txt).
Cada imagen obtenida por una permutación elimina de la lista la etiqueta correspondiente.
El algoritmo comprueba explícitamente que la lista queda vacía.
La exhaustividad proviene de la enumeración inicial de triples con parejas disjuntas.
Por ello no depende de suponer completo el inventario utilizado para nombrar las órbitas.

| Tipo del inventario | Etiquetas totales | Etiquetas pendientes tras dos extremos |
| ---: | ---: | ---: |
| 142 | 60.480 | 8.280 |
| 145 | 181.440 | 74.880 |
| 146 | 90.720 | 27.360 |
| 147 | 90.720 | 33.120 |
| 148 | 181.440 | 109.080 |
| 149 | 181.440 | 57.480 |
| 150, 151, 152 | 73.920 | 73.920 |
| 156 | 181.440 | 116.640 |
| 157 | 362.880 | 246.240 |
| 159 | 30.240 | 30.240 |

La suma de ambas columnas coincide con los totales anteriores. [Registro](clasificar_nueve_internas.log).
Los tipos 150,151,152 son las tres [configuraciones regulares ya certificadas](NUEVE_REGULARES_Y_FONDO.md).

## Construcción para las demás etiquetas

Usamos las [pilas de prefijos excepcionales](NUEVE_CON_DIEZ_TRIPLES.md).
Cada centro ordena primero los grupos que contienen alguna clase excepcional anterior.
Pone después los grupos puramente unitarios, de tamaños uno o dos.
Las parejas marcadas determinan cuántas unidades acompañan a cada grupo excepcional.
Por ello cada corte inicial es una suma de pesos seleccionados y una constante entera.
Cada recta mixta real queda incluida en la correspondiente máscara de parejas.

Entre filas consecutivas, los cortes iniciales y las costuras deben cumplir las ventanas del lema citado.
Cada obligación se certifica por un corte fijo o excluyendo todas las brechas.
Estas comparaciones valen en el cono completo de las etiquetas.
La cola unitaria siempre aporta el traslado exacto o el inmediatamente anterior.
El apilado por eliminación y contracción produce entonces la O-sucesión pura.
Por lo tanto, verificar las 512 máscaras por etiqueta demuestra el enunciado en esa etiqueta.

El [buscador](pilas_pendientes_nueve.cpp) prueba únicamente los etiquetados pendientes de cada órbita.
Las pilas que recupera son pruebas verificables por separado.
El [formato de diccionario](AUDITAR_NUEVE_INTERMEDIAS.md) indica cómo reconstruir centros, parte excepcional y cortes.
El [verificador independiente](../local/rev_nueve_intermedias.cpp) interpreta los diccionarios directamente.

Las nueve tablas no regulares cubren 703.320 etiquetados y sus 360.099.840 máscaras.
Los tipos regulares agregan 73.920 etiquetas y 37.847.040 máscaras.
En total, las pilas de prefijos certifican las 777.240 etiquetas residuales.
Las 657.480 restantes ya estaban resueltas por dos extremos.
Esto abarca todos los sistemas etiquetados de esta densidad. □

El [control de claves](verificar_claves_nueve.py) exige igualdad de conjuntos con la enumeración completa.
La [reproducción](../REPRODUCIR_NUEVE_INTERMEDIAS.md) incluye comandos y dependencias.

La implementación independiente revisó 10.004.133 pilas en los nueve tipos no regulares.
Probó 1.007.616.802 ventanas locales, incluyendo 81.121.954 controles de brechas adaptativos.
Los registros individuales acompañan cada diccionario.
El [auditor independiente de claves](../local/rev_nueve_claves.cpp) reconstruyó las etiquetas de cada órbita.
Coincidieron exactamente con las etiquetas que requerían una pila adicional.
