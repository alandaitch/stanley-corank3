# Intentos descartados y causa del fallo

| Construcción ensayada | Qué impide usarla en general |
|---|---|
| Fijar la recta de cuatro como semilla en los nueve puntos. | Esa búsqueda dejó 317 representantes pendientes. El certificado final permite otras semillas y órdenes. [Clasificación](local/NUEVE_CON_CUATRO_COLINEALES.md) |
| Aplicar sólo el primer cobro a las masas intermedias. | Se necesitaron 4.660 testigos alternativos en la subdivisión completa de masa nueve. [Certificados](raiz/TRES_DOBLES_MASAS_INTERMEDIAS.md) |
| Exigir filas para la ronda posterior al supuesto primer fallo. | Un fallo puede ocurrir antes de formar esa ronda. Las cotas publicadas exigen únicamente rondas anteriores. [Cronología](raiz/SUBDIVISION_DE_DEMANDAS.md) |
| Cobrar todo núcleo ponderado después de agregar puntos genéricos. | Cuatro puntos de peso diez conservan una demanda firmada negativa. [Cálculo](raiz/UNIDADES_EN_POSICION_GENERAL.md) |
| Fijar un orden común para cualquier conjunto de símbolos dobles. | Tres símbolos del cuadrado cíclico de orden seis impiden los 720 órdenes. [Ejemplo](local/SIMBOLOS_ESPECIALES_EN_REDES.md) |
| Reemplazar toda geometría ponderada por otra simple con iguales tamaños efectivos. | El plano de Fano duplicado pide 105 parejas. Sólo existen 91. [Conteo](raiz/LEVANTAR_A_UN_ESPACIO_SIMPLE.md) |
| Suponer que todas las placas de dos columnas se pueden marcar. | Una grilla racional parcial con 36 puntos impide ciertos tamaños pares. [Clasificación](local/DOS_TAMANOS_EN_DOS_COLUMNAS.md) |
| Exigir que el cobro comprimido financie cada histograma. | Falla en 78.883 perfiles del barrido con segunda masa siete. Anticipar cobros y construir ideales cubrió los restantes. [Demostración](raiz/HISTOGRAMAS_DE_TRES_DOBLES.md) |
| Generar una relación monomial por cada recta | El plano de orden tres necesita al menos dieciséis generadores. Sólo tiene trece rectas. [Cota y revisión](raiz/GENERADORES_Y_RECTAS.md) |
| Fijar ambas guardas como primera pareja en sus paredes | Incluso con diez exteriores quedan orientaciones imposibles. Las permutaciones completas sí alcanzan. [Enumeración](local/sonda_guardas_iniciales.log) |
| Proyectar siempre una rejilla sobre dos rectas | Un ejemplo de once puntos agota las tres proyecciones. [Pesos y enumeración](raiz/REJILLA_DOS_RECTAS.md) |
| Un único molde con anchos afines en todos los pesos | Fano exige ocho monomios finales. Sus seis cajas permitidas resultan insuficientes. [Demostración](local/MOLDE_FANO.md) |
| Tres direcciones con un orden de borrado prescrito | Fallan las 365 maneras de distribuir siete borrados entre los ejes. [Prueba y ejemplo positivo](raiz/OBSTRUCCION_C.md) |
| Dominancia para cada orden de pesos | Ninguna cuarta fila sobrevive en un ejemplo de diez puntos. [Recuento completo](raiz/OBSTRUCCION_DOMINANCIA.md) |
| Bandas ordenadas por un centro | Trece centros de un plano fallan para los mismos pesos. [Ejemplo y pila alternativa](hall/BANDAS.md) |
| Escoger monomios entre los del uniforme con un orden fijo | En Fano ninguna de 16.216.200 selecciones consideradas da el vector buscado. [Obstrucción completa](hall/PRIVADAS.md) |
| Heredar cualquier certificado dilatado redondeando sus lados | Once cajas compiten por sólo diez ternas enteras. [Ejemplo racional](geometry/DESCENSO.md) |
| Acortar una coordenada de cada caja del certificado canónico | Ninguna de 177.147 asignaciones sirve en el ejemplo de siete puntos. [Prueba](local/RECORTE.md) |
| Fijar por incidencia los extremos de las tres escaleras | Un núcleo de Fano exige volumen 56. Los candidatos fijados quedan por debajo. [Ejemplo y relajación](raiz/PAREDES_PONDERADAS.md) |
| Convertir los pesos en una configuración simple por truncamiento | Un coeficiente del numerador impide producir el mismo vector. [Cálculo](local/LIMITES_DE_REDUCCION.md) |
| Estirar cada coordenada del certificado simple | Ninguna de las 38 opciones alcanza el volumen requerido. [Cálculo](local/LIMITES_DE_REDUCCION.md) |

Las pruebas negativas afectan a las construcciones ensayadas.
Cada ejemplo deja disponibles otros ideales posibles.
El [registro de la primera continuación](../continuacion-2026-11-27/intentos-y-limites.md) cubre los intentos anteriores.

## Tres grupos grandes en una fila fijada

Un ejemplo de siete puntos deja una ventana entre 28 y 43.
El mayor primer corte posible vale 27. El menor segundo corte vale 44.
Ese orden anterior impide continuar, aunque el cálculo permite otras elecciones iniciales.
[Incidencias y enumeración completa de los cortes](raiz/DOS_GRUPOS_EXTREMOS.md)

## Tableros sin condiciones geométricas

La conservación del número total de parejas admite perfiles imposibles.
Algunos agotan las filas disponibles antes de terminar.
Eliminar rayos o una recta máxima revela exceso de parejas en los puntos restantes.
[Ejemplos y restricciones necesarias](raiz/TABLERO_DE_RAYOS.md)

## Reservar una recta larga

Después de reservarla, las proporciones universales por etiqueta dejan residuos de borde.
El certificado incorpora veintiocho palabras adicionales en cinco tamaños.
El cálculo finito usa incidencia de rayos y pares exteriores a dos rectas.
[Prueba del prefijo](raiz/EXCEPCION_CINCO.md) · [Segunda enumeración](geometry/REVISION_PREFIJO_CINCO.md)

## Extensiones en varias rectas

Agrupar indistintamente cualquier recta en una misma dirección no da la inclusión necesaria.
El lema probado usa distintas direcciones para hasta tres rectas.
Para incorporar la cuarta, la construcción inicial coloca primero sus puntos en tres paredes compatibles.
[Construcción](hall/CUATRO_RECTAS.md)

## Tres pesos y tres centros

Un núcleo uniforme de seis puntos con pesos 2,2,3,3,4,4 impide el método de dos cortes.
Se revisaron todos sus órdenes. La configuración completa tiene una realización racional.
Un núcleo distinto de diez ápices realiza el vector y admite todos los pesos centrales.
[Obstrucción y solución alternativa](local/TRES_MASAS_OBSTRUCCION.md)

La rejilla inicial tampoco resolvía todas las ponderaciones sobre dos rectas y un punto exterior.
La incorporación simultánea por parejas resuelve la familia completa. [Demostración](raiz/DOS_RECTAS_COMPLETO.md)

## Fijar la última recta en Fano

Una recta prefijada puede impedir todas las pilas que intentan terminar allí.
Con los pesos indicados, existen exactamente cuando dos masas exteriores coinciden.
Dos programas verificaron la clasificación. [Prueba y parámetros](local/RESTO_FANO.md)

## Quitar ápices de un único orden uniforme

Con pesos muy separados, cada triple exige dos puntos consecutivos del orden elegido.
Un sistema con más triples que parejas consecutivas impide este método.
La pila de otra construcción sí resuelve la conjetura para esos mismos pesos.
[Obstrucción](hall/PESOS_SEPARADOS.md) · [Construcción alternativa](raiz/CONO_PARA_TODA_GEOMETRIA.md)

## Cinco pesos excepcionales

Probamos dos formas de agregar dos clases a un cubo terminal.
La primera usa un eje común. La segunda utiliza ejes distintos.
En 5.000 geometrías auténticas quedaron 63 casos sin el testigo buscado.
En 62 casos aparecían dos triples enteramente excepcionales.
El programa exige desigualdades simultáneas para todo un orden de pesos.
Estos fallos sólo afectan esas búsquedas.
[Código](raiz/cinco_excepciones.cpp) · [Registro con semilla fija](raiz/cinco_dos_ejes.log)

Una prueba posterior de empates detectó una elección inestable dentro de un ciclo.
El constructor ahora desempata por peso e índice, siguiendo el orden fijo de la demostración.
La corrección permite reproducir la unión de 312 bloques con pesos repetidos.
[Constructor corregido](local/ciclo_sin_inicio.py) · [Control de integración](raiz/unir_certificados.log)

## El tablero firmado con dos puntos dobles

Nueve puntos unitarios colineales y dos dobles genéricos hacen fallar este tablero.
Cada otra pareja determina una recta ordinaria.
El método de dos cotas de proyección construye un ideal en esa misma geometría.
[Ejemplo reproducible](local/sonda_dos_dobles.py) · [Demostración para dos dobles](local/DOS_CLASES_DOBLES.md)

## Puntos de diferentes pesos sobre la misma recta

Asignar una cadena separada a cada recta consumió demasiadas plazas en 198 perfiles.
Agrupar etiquetas del mismo nivel rebaja el umbral suficiente.
Hay ejemplos racionales donde tampoco caben las primeras partes bajo ese umbral.
La obstrucción queda demostrada para el tablero con esa elección de centros.
[Cadenas y perfiles](raiz/PARTES_DISTINGUIDAS_EN_RECTA.md) · [Ejemplos de frontera](local/UMBRAL_EN_LA_RECTA.md)

## Tres puntos dobles y el tablero firmado

El muestreo geométrico documentó nueve fallas del tablero.
En esos nueve ejemplos, las cotas de dos paredes permitieron ordenar las inserciones.
La prueba del umbral 240 usa un barrido exhaustivo de parámetros necesarios.
Quedaron parámetros que ambas cotas de incidencias admiten.
[Geometrías y registro](raiz/tres_dobles_geometrias.log) · [Alcance del barrido](raiz/TRES_DOBLES_REDUCCION.md)

## La fracción para el mayor rayo

Una familia cíclica hace fallar el presupuesto apenas debajo de tres séptimos.
Cada ejemplo tiene geometría explícita. La obstrucción afecta esta desigualdad auxiliar.
[Construcción y límite](geometry/RAYO_DE_TRES_SEPTIMOS.md) · [Control sobre 43 ejemplos](hall/rev_rayo_tres_cuartos.log)

## Hacer pasar todos los pesos por una misma construcción sobre una recta

Siete puntos racionales generan seis secantes triples con direcciones diferentes.
El tablero ensayado requiere doce plazas en una fila de seis.
Otra construcción cubre todos los pesos de esa geometría.
[Prueba y dos verificaciones independientes](local/OBSTRUCCION_COLUMNAS_MODULARES.md)

## Cotas de empaquetado para la masa cinco

El tablero de paridades admitió cambios locales que preservan el número de monomios superiores.
Quedaron inventarios aritméticos donde los cupos calculados no garantizaban esos cambios.
Se obtuvo una prueba completa mediante otro procedimiento, incorporando una clase por vez.
[Construcción completa y revisión](hall/MASA_LINEAL_CINCO.md)

## Dos grillas en el paso de seis a siete

Cuarenta puntos racionales forman dos grillas. Se agregan dos puntos dobles en el infinito.
Las filas de cuatro o cinco unitarios impiden apilar ambos centros sobre un mismo eje.
Se comprobaron ambos órdenes y todas las ubicaciones posibles del corte restante.
La conjetura sí se cumple para esa geometría por el teorema de dos dobles.
[Obstrucción y enumeración](local/OBSTRUCCION_MASA_SIETE.md) · [Control independiente](geometry/obstruccion_masa_siete.log)

## Devolver un rayo completo usando una placa rectangular

En una grilla racional de cinco por siete, la construcción exigiría 36 filas.
La placa tiene 35. La prueba recorre todos los marcados posibles.
Esto descarta un paso del método. La conjetura general sigue abierta.
[Obstrucción y clasificación para todas las grillas](hall/RECTANGULO_DE_DOS_COLUMNAS.md)
