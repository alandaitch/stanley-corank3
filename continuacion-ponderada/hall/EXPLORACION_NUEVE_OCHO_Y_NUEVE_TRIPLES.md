# Sistemas no regulares de nueve clases con ocho o nueve triples internas

El fondo tiene masa unitaria y todas las rectas que tocan excepcionales tienen tamaño ≤3.
El [teorema para siete triples](NUEVE_CON_POCAS_TRIPLES.md) deja estas dos densidades intermedias.
Las nueve triples regulares ya están [demostradas y controladas](NUEVE_REGULARES_Y_FONDO.md).

## Dominio

Usamos la comparación de los dos extremos para todas las etiquetas crecientes de peso.
Con ocho triples quedan exactamente 137.952 sistemas etiquetados sin esa prueba.
El [clasificador](clasificar_ocho_internas.cpp) tomó cada residuo de la enumeración completa.
Generó las órbitas de las entradas de sistemas_triples_9.txt y comprobó su unión.
Todas las entradas fueron retractadas de la lista residual al encontrar su órbita.
Los trece tipos resultantes aparecen en el [registro](clasificar_ocho_internas.log).
Una etiqueta puede tener cualquier ponderación entera creciente desde dos, incluidos empates.
Así las búsquedas cubren los conos numéricos enteros mediante comparaciones simbólicas.

## Procedimiento para las etiquetas residuales

Ponemos primero todos los grupos excepcionales, luego las partes unitarias de tamaño uno o dos.
Una pareja ordinaria del sistema excepcional puede contaminarse mediante una unidad.
Quedan doce parejas disponibles con ocho triples, o nueve con nueve triples.
Denotemos esta cantidad por f.
La [construcción de prefijos](NUEVE_CON_DIEZ_TRIPLES.md) recibe 2^f máscaras por etiqueta.
Verifica por separado los desplazamientos de las fronteras y los cortes propios.

Al fijar una máscara, cada posición anterior c debe excluir las brechas nuevas.
Para formar una composición, agregamos un grupo al subconjunto actual de grupos usados.
Son los extremos de esa nueva brecha.
Comprobamos todos los c correspondientes en ese momento y descartamos los pasos imposibles.
Al agregar la primera parte, también exigimos que su extremo no supere c+u.
Al agregar la última, el extremo total debe alcanzar c.
La equivalencia con el test de brechas sigue de su orden monótono.
Un corte testigo fijo ya descarta cada brecha, pues queda completamente a uno de sus lados.
Cada camino aceptado genera un certificado, aun cuando la búsqueda pueda omitir otros.
Las máscaras de contaminación se recorren mediante subcubos locales sobre los vértices pertinentes.
Una pila se conserva si cubre alguna máscara aún pendiente.

El [generador combinado](pilas_pendientes_nueve.cpp) omite las etiquetas resueltas por dos extremos.
Lee los representantes de sistemas_triples_9.txt, indexados desde cero.
Se compila con C++17, optimización y PAREJAS_LIBRES=12 u 9.
Los argumentos son índice del representante, límite de etiquetas (cero significa todas) e impresión binaria (1).
El [codificador](codificar_pilas_nueve.cpp) lee su salida completa y recibe f como argumento.
Emite sólo las permutaciones requeridas, representadas por un entero por pila.
El [decodificador](decodificar_pilas_nueve.cpp) recupera toda la salida, usando el mismo valor compilado de f.
Se comprueban otra vez todas las máscaras y todos los pasos de la pila.
El [ensayo geométrico](rev_pilas_compactas_reales.py) reconstruye los grupos y los volúmenes para pesos concretos.

## Alcance de esta nota

Cada familia parcial debe recibir una revisión independiente antes de anunciar un nuevo resultado.
El registro particular de cada tipo indica cuántas etiquetas y decoraciones se resolvieron.
Un registro vacío, incompleto o con fallos no certifica esa órbita completa.
Las dos verificaciones se completaron posteriormente.
Las pruebas finales figuran en [ocho triples](NUEVE_OCHO_TRIPLES_Y_FONDO.md) y [nueve triples](NUEVE_TRIPLES_NO_REGULARES.md).

## Ensayo con el punto distinguido del Fano

En uno de los sistemas, una triple externa comparte exactamente un punto v con un Fano.
Intentamos fijar v como primer centro del bloque del Fano.
Las otras dos clases de la triple ocupaban extremos opuestos.
La [búsqueda restringida](fano_dos_puntas.py) sólo obtuvo 10.188 de 13.440 firmas.
[Registro](fano_dos_puntas.log).

El [ensayo numérico](fano_puntas_sonda.py) comprobó una obstrucción concreta para dicha restricción.
Tomó pesos 2,6,20,65,201,607,1900 y v con etiqueta 6.
En la máscara 15, ninguna ordenación permitida cubre todas las ventanas.
El registro especifica las siete triples utilizadas.
Este testigo sólo excluye esa posición inicial para esa construcción. [Registro](fano_puntas_sonda.log).
