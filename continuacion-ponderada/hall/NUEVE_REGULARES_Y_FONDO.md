# Nueve clases excepcionales con tres triples internas por clase

Sea A un conjunto de nueve clases ponderadas de masa entera al menos dos.
Sea B un fondo arbitrario de clases unitarias.
Cada recta incidente en A contiene a lo sumo tres clases.

**Teorema computacional.** Supongamos que cada clase excepcional pertenece exactamente a tres triples enteramente excepcionales.
Entonces su h-vector dual admite un ideal puro.

## Clasificación

Cada vértice excepcional consume seis de sus ocho parejas excepcionales en las tres triples.
Las parejas restantes forman un grafo simple con grado dos en cada vértice.
Sus componentes son ciclos de longitud al menos tres.
Las posibles particiones de nueve son 9, 6+3, 5+4 y 3+3+3.

Fijemos un representante etiquetado por tipo de grafo.
El [enumerador independiente](../geometry/rev_nueve_regulares.cpp) considera cada triángulo del complemento.
Su recursión cubre la primera arista pendiente con todos sus posibles triángulos.
Las ramas terminadas producen todas las particiones admisibles, sin omisiones ni duplicados.
El tipo 5+4 carece de partición.
Los otros tipos dan 3.360, 30.240 y 40.320 sistemas etiquetados, según la tabla siguiente.
También se puede generar cada órbita concreta mediante [permutaciones de puntos](nueve_tres_regular.cpp).

## Construcción y cobertura

Las nueve parejas sobrantes pueden estar marcadas por una triple con una clase del fondo.
Cada sistema debe cubrir 512 decoraciones.
El orden de las etiquetas indica el orden creciente de los pesos, permitiendo empates.
Aplicamos íntegramente la [construcción por prefijos excepcionales y colas](NUEVE_CON_DIEZ_TRIPLES.md).
Cada fila ordena los grupos excepcionales verdaderos, seguidos por las partes unitarias simples o dobles.
Cada pila verifica los cortes internos y los desfases posibles de la costura.
Se usan comparaciones universales de sufijos o la exclusión de huecos entre cortes consecutivos.
Esta prueba depende de las parejas disponibles y cubre cualquier cantidad de clases unitarias.
Las rectas internas del fondo pueden tener cualquier longitud.

| Ciclos | Sistemas | Decoraciones totales | Pilas | Tabla comprimida |
| --- | ---: | ---: | ---: | --- |
| 3+3+3 | 3.360 | 1.720.320 | 89.767 | [Tabla](nueve_3c3_compacto.cert.gz) |
| 6+3 | 30.240 | 15.482.880 | 725.886 | [Tabla](nueve_c6c3_compacto.cert.gz) |
| 9 | 40.320 | 20.643.840 | 914.686 | [Tabla](nueve_c9_compacto.cert.gz) |

La suma comprende 37.847.040 decoraciones.
El ideal inicial procede del caso simple; las filas dan las extensiones sucesivas.
Así se obtiene el ideal puro para todas las ponderaciones y fondos requeridos. □

## Certificados reproducibles

Cada línea codifica las nueve triples por máscaras y lista sus pilas con enteros positivos o cero.
El residuo módulo 9! codifica el orden de centros por rango lexicográfico.
La parte restante codifica las permutaciones de grupos en bases factoriales sucesivas.
Para la fila con m grupos, el dígito correspondiente está en base m!.
Los grupos se ordenan primero por su máscara binaria creciente.
El dígito selecciona luego su permutación lexicográfica.

El [expansor](expandir_regulares_9.cpp) recupera todas las filas.
Evalúa las 512 posibilidades y asigna cada decoración a su primera pila válida.
El [verificador independiente](../geometry/rev_nueve_regulares.cpp) usa las salidas extensas.
La [búsqueda original](nueve_tres_regular.cpp) acepta los modos 7,8,9, en orden de la tabla.
Pasar argumentos MODO 0 1 escribe las pilas por salida estándar.
El [compresor](compactar_regulares_9.cpp) lee ese formato estándar.
El expansor recibe las tablas factorizadas descomprimidas por entrada estándar.
Cada herramienta C++ se compila con C++17 y optimización.

La expansión de las tres tablas coincidió byte por byte con las originales.
Cada pareja de hashes SHA-256 quedó registrada. [Registro](expandir_regulares_9.log).
El control independiente reconstituyó 73.920 sistemas y 30.016 grafos residuales.
Comprobó 659.211.125 ventanas usando 1.730.339 pilas. [Registro](../geometry/rev_nueve_regulares.log).

El [reproductor por flujo](revisar_nueve_compactos.py) expande cada certificado durante la verificación independiente.
Sólo requiere espacio temporal para ambos ejecutables.
