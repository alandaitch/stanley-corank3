# Prompt de continuidad del 18 de diciembre

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Continuá de forma autónoma la prueba de Stanley en corrango tres. Apuntá al caso general. Leé antes la [prioridad vigente](../../avances-2026-12-02/PROMPT_SIGUIENTE.md#prioridad-vigente), el [relevo del 17](CONTINUAR_17.md) y el [relevo del 14](CONTINUAR_14.md). Esos relevos siguen vigentes para todo lo que este texto no menciona. No se obtuvo la prueba general. Nunca la afirmes.

## Puente con noviembre: leelo antes de trabajar con pesos casi iguales

Las notas de diciembre repitieron trabajo del 28 y del 29 de noviembre sin citarlo. El [puente](DOMINANCIA_DE_UN_LADO.md), §2, da el diccionario. Tiene [revisión](REVISION_DOMINANCIA_DE_UN_LADO.md) y un [control](control_puente_r1.py) que usa los programas de noviembre.

- El orden por peso con último punto libre es la regla R1 con primer centro libre, de la [primera nota de rectas de tres puntos](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md). El último punto es el primer centro.
- La Conjetura P es la conjetura T3 con R1. Vale hasta 9 puntos con todo peso: es el Corolario U de la [segunda nota](../../avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §14.1. Ese corolario es asistido por cómputo y no tiene revisión independiente. Es falsa con 14 puntos: es el ejemplo de DOS_NUCLEOS y la Proposición 0 del puente. De 10 a 13 puntos no hay dato.
- La tabla de la raíz daba a T3 con R1 como «abierta». Alan autorizó el cambio el 19 de diciembre. La fila dice ahora «falsa con 14 puntos». Las notas de noviembre conservan su texto fechado.
- La pila de dominancia de PEGADOS_Y_DOMINANCIA es la pila uniforme de esa segunda nota. Las cifras de 9 puntos coinciden: 21 286 853 y 87.
- El criterio casi igual de CRITERIO_SIN_PESOS es la pila D de esa segunda nota, §3.
- La Conjetura P con pesos casi iguales es «T3 casi igual». Sigue abierta. Su forma uniforme es T3-D. El Teorema D9 la prueba hasta 9 puntos. Una búsqueda de 10 a 15 puntos no halló contraejemplo.
- T3 con orden de borrado libre sigue abierta. Leé la [nota del 29 de noviembre](../../avances-2026-11-29/t3/RESULTADO.md) antes de buscar órdenes libres.
- La Conjetura Q′ de ULTIMO_PUNTO_LIBRE es falsa con 9 puntos. Decía que todo punto puede ser el último con orden libre. Es la hipótesis FC de esa nota del 29 de noviembre. Su [revisión](../../revision/continuacion/t3-29/INFORME.md) la refutó en $AG(2,3)$. El [control](control_q_prima.py) lo repite en el lenguaje de inserción. No uses FC, UC ni Q′.

La [concordancia](CONCORDANCIA_NOV_DIC.md) amplía ese puente a todas las notas de diciembre. Lista 23 repeticiones, las preguntas de un mes que el otro responde y las herramientas de noviembre sin usar. Tiene dos lecturas independientes por IA. Leela antes de enunciar algo como nuevo.

Lo que el puente agrega, además del diccionario:

- Lema 1. Una condición sin pesos, la dominancia de un lado, da pila anidada con todo peso casi igual. Vale con cualquier orden de inserción y rectas de cualquier largo.
- Segundo recorrido del Teorema D9, con otros programas y sin catálogo.
- Proposición 2. Hasta 10 puntos, si el punto más liviano es aislado, el orden por peso puro admite pila de un lado. Pregunta Z: ¿vale siempre?
- Hecho 6, a mano. Un punto aislado de cualquier peso no quita últimos puntos buenos en el orden por peso. Vale con pila de un lado, de dominancia y con pesos fijos. T3-D se reduce a sistemas sin puntos aislados. La recíproca es falsa: un punto aislado liviano puede crear la pila.
- Hecho 7 y Proposición 4, a mano. La letra de un punto aislado puede ir después de cualquier hilo de prefijos. Dan un caso de G1: el otro punto de la terna es el centro siguiente. Son la herramienta para atacar G1.
- Hecho 8, a mano. Es el Lema F′ de DOS_NUCLEOS con dominancia. Si el punto más pesado está en a lo sumo una terna, toda pila del resto se extiende. La cima de un primer prefijo malo está en dos ternas o más. Con el Hecho 6, quitar puntos de grado 0 o 1 de un sistema malo solo queda abierto en el caso de G1.
- Proposición 5, a mano. Otro caso de G1, espejo de la Proposición 4: $z$ es el punto siguiente a $b$ y la palabra de $b$ no tiene parejas. La halló un subagente de exploración.
- Pregunta D2, con datos: en los sistemas malos mínimos conocidos de 7, 9 y 11 puntos, todo punto está en dos ternas o más. D2 daría G1 y la Pregunta Z. D2 equivale a esto: un punto en a lo sumo una terna, con el prefijo anterior bueno, da un sistema bueno. Pruebas dirigidas con 10 puntos (153 885 sistemas) y con 11 puntos (235): ninguna la refuta. A mano: G1 se reduce a los sistemas malos mínimos. Con la Pregunta de paridad, queda el caso de G1 con la terna por el punto más pesado.
- Corolarios C y D con dominancia, a mano. Todo sistema de ternas acíclico admite pila de dominancia, con todo rotulado. La Pregunta B₃ tiene respuesta afirmativa ahí. Paso siguiente natural: sistemas que se vacían al quitar puntos de grado 0 o 1.
- Pregunta G1, con datos. Un punto de grado 1 tampoco quita últimos puntos buenos: vale en todos los sistemas de hasta 9 puntos, y con 10 puntos salvo quizá en sistemas malos mínimos. El [control directo de nueve puntos](control_g1_nueve.py) de la pila de un lado ya no requiere listas. Con grado 2 es falso. Falta la prueba. Forma pura: quitar un punto de grado 1 que no sea el más pesado no arregla un sistema malo. El §6 del puente dice dónde se traba la construcción del Hecho 6.
- Dos planos de Fano malos apilados tienen pila con pesos casi iguales. El mecanismo de DOS_NUCLEOS pide escalas separadas.
- El invariante de punta del Teorema L no alcanza fuera del régimen lexicográfico. Hay un ejemplo exacto en el plano de Fano.
- Conjetura M (19 de diciembre, §8). Si el orden por peso puro no admite pila de un lado, fallan exactamente los últimos puntos de fuera del primer prefijo malo. Si el prefijo es todo el sistema, falla solo el más pesado. Vale en todo sistema de hasta 9 puntos y en 7392 sistemas sorteados de 10 a 12 puntos. No tiene prueba. Su caso $f=0$, M0, daría T3-D con dos candidatos: el más pesado al final y, si falla, el más liviano.
- Consecuencia de M: un punto nuevo dentro del primer prefijo malo arreglaría el sistema, con cualquier juego de ternas por ese punto.
- Proposición 3 (asistida por cómputo). Con 10 puntos, la Conjetura M vale en todo sistema cuyo primer prefijo malo tiene menos de 10 puntos: 64 678 sistemas. La consecuencia anterior vale para todo sistema malo de 9 puntos: 551 316 casos. Con 10 puntos, M y T3-D solo pueden fallar en un sistema malo mínimo de 10 puntos. No se conoce ninguno.
- Hecho 5 (probado a mano). Una letra más liviana que las demás cambia la condición donde está de un solo lado: ahí vale la otra mitad de la dominancia. Es el mecanismo por el que un punto liviano ayuda. La holgura sale de mover esa letra por el medio de las disposiciones.
- Pregunta de paridad. En el modelo de un lado, todo primer prefijo malo hallado tiene 7, 9 u 11 puntos y su cima es llena. Con pesos generales eso es falso con 10 puntos.

## Lo nuevo del 18

**Probado a mano.** Todo está en [REGIMEN_LEXICOGRAFICO](REGIMEN_LEXICOGRAFICO.md), con su [revisión](REVISION_REGIMEN_LEXICOGRAFICO.md).

- Teorema L. Rectas de hasta tres puntos. Pesos $W+\varepsilon_k$ con desvíos superincrecientes y $W$ mayor que su suma. El orden por peso con último punto libre admite pila anidada. Vale para todo sistema de ternas y todo tamaño.
- Lema 4 (dos pasos). Es lo nuevo. Elige la disposición de una palabra mirando la palabra siguiente. Resuelve la terna $\{p_{i-2},p_{i-1},p_i\}$ junto con la transición anterior.
- Invariante de punta. La letra más pesada queda en el primer bloque o en el último.
- Corolario L1. En ese régimen todo punto puede ser el último.
- Hecho B y Ejemplo B. Con una recta de cuatro puntos y pesos casi iguales, el orden por peso falla con todo último punto. El ejemplo tiene siete puntos.
- Antecedentes. El régimen, el criterio de transición y la regla de protección son de T3, §5.4. El Teorema 7 de T3 daba el mismo enunciado sin terna dañina.
- Es una candidata revisada solo por IA. No es el caso general: el régimen es una familia delgada de pesos.

**Asistido por cómputo.** Todo está en [STS9_PRIMER_PUNTO](STS9_PRIMER_PUNTO.md), con su [revisión](REVISION_STS9_PRIMER_PUNTO.md).

- Proposición S9. En el sistema de Steiner de 9 puntos, con todo peso real positivo, algún orden que empieza en el punto 8 admite pila anidada. Alcanzan 96 órdenes. z3 responde «unsat» con aritmética exacta.
- Corolario S9. Todo punto de ese sistema puede ir primero. El sistema sirve como pieza de un árbol de piezas.
- Decide el intento 9 del relevo del 14. La obstrucción de PEGADOS_Y_DOMINANCIA, §4, es de la dominancia y no de las pilas.

**Exploración sin control.** No hay programa en el repositorio para estos datos.

- Pesos casi iguales fuera del régimen. Tomé los 12 651 sistemas rotulados de 9 puntos donde falla la dominancia por peso. Probé desvíos aritméticos, desvíos al azar y el régimen inverso, donde decide la letra más liviana. Siempre sirvieron al menos 7 de los 9 últimos puntos.
- Sistemas de Steiner de 13 y 15 puntos, enteros o sin uno o dos puntos, con 300 y 200 rótulos al azar. Con desvíos aritméticos, al azar y de dos niveles sirvió todo último punto. Con el régimen inverso sirvieron al menos 12 de 13.
- Un punto aislado más liviano arregla el plano de Fano malo. Con desvíos $e_3+e_4>e_0+e_5$ el orden por peso falla. Agregué un punto sin rectas, más liviano, insertado antes. Entonces el orden por peso admite pila. Lo probé con 18 vectores malos y de 1 a 8 puntos agregados. Es lo contrario del Lema H, que vale con escalas separadas.

## Obstrucciones exactas nuevas

- **Regla de un solo paso.** En el régimen, la terna no se resuelve mirando una sola transición. El ejemplo del §5 de la nota no tiene solución con la letra $t$ última. Hay que elegir $D_{i+1}$ mirando $M_{i+2}$.
- **Fuera del régimen.** La prueba usa que la letra más pesada decide toda comparación. Con otros pesos casi iguales las comparaciones son sumas de desvíos. La regla de protección falla ahí aun sin terna, según T3, §5.4.
- **Rectas largas.** Con pesos casi iguales, un bloque nuevo de tres letras pide un bloque viejo de dos letras en su lugar. Es el Hecho B. En el Ejemplo B, todo orden con pila pone vecinos a los dos últimos puntos de la recta larga. El orden por peso no lo hace.

## Próximos intentos

Los intentos de los relevos del 14 y del 17 siguen vigentes. Estos van primero.

1. Conjetura P con pesos casi iguales. Es «T3 casi igual» de noviembre: leé primero el puente. Enunciado: rectas de hasta tres puntos y pesos $N+e_x$ con $N$ grande. El orden por peso admite pila anidada con algún último punto. No vale para todo último punto: el plano de Fano falla con el más pesado al final. El contraejemplo conocido de P usa escalas separadas. Ese mecanismo no existe acá: los puntos livianos ayudan. El blanco uniforme es T3-D. El criterio ya está escrito: es la pila D. No repitas las búsquedas de 10 a 15 puntos de noviembre. Blanco nuevo: la Conjetura M del puente, §8, y su caso M0. Primer paso útil: probar que, si el orden puro de $S$ falla, el orden puro de $S$ sin su punto más liviano no falla. Usá el Hecho 5: mirá dónde va la letra más liviana en cada disposición. Segundo blanco: la Pregunta de paridad. Buscá un primer prefijo malo de 10 o 12 puntos en el modelo de un lado, o probá que la cima es llena. Intento fallido: diez reglas fijas para ordenar los bloques, solas o alternadas, no dan pila en todos los sistemas que la tienen. Otra idea sin probar: una regla de dos pasos con dominancias en lugar de $\ge_{\rm lex}$.
2. Lema de dos pasos con sumas. Buscá la versión del Lema 4 para desvíos generales. Elegí por masa las unidades del caso C y el orden de $U$ en el caso A. Antecedente de un caso: la Proposición 4 de la nota de T3 del 29 de noviembre, §5.5, sin letras sueltas. Su obstrucción está en los intentos de esa nota, §7.
3. Rectas largas con pesos casi iguales. Usá orden libre. El Hecho B da una condición necesaria. Buscá una regla que ponga seguidos los últimos puntos de cada recta larga. La nota de casi iguales del 28 de noviembre ya tiene un buscador con podas y 26 640 instancias con pila: usalo.
4. Pregunta B₃ de PEGADOS_Y_DOMINANCIA, §6. Es el blanco sin pesos del caso general con rectas de tres puntos. El Lema 4 sugiere mirar dos palabras a la vez también en dominancia. La concordancia, ítem C5, daba un blanco concreto en $STS(13)$. Quedó decidido el 19 de diciembre: ningún último punto sirve ahí, y un punto movido a otro lugar sí (PEGADOS_Y_DOMINANCIA, §9, con control). Otro rotulado de $STS(13)$ pide dos puntos movidos. Falta una regla que diga qué puntos mover y adónde. Método exacto para decidir un rotulado: construir el orden de pesado a liviano y podar con el Lema S. En una exploración sin control, los niveles crecieron cerca de 4 veces por punto.
5. Unir los dos extremos. El Teorema 3 de la raíz cubre pesos que crecen rápido. El Teorema L cubre desvíos que crecen rápido sobre una base grande. Decidí qué pasa con una base $W$ intermedia.

## Controles y entregas

Pasá los controles por la cola compartida. Estos son los comandos interiores nuevos, desde la raíz del repositorio.

~~~sh
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_regimen_lexicografico.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_sts9_primer_punto.py 4
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_dominancia_un_lado.py 4 fallas7 fallas8 fallas9
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_puente_r1.py 300 fallas9
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_q_prima.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_conjetura_m.py 4 20000 fallas7 fallas9
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_m_diez.py 4 fallas9
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_b3_sts13.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_punto_aislado.py 3
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_hilos.py 3
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_g1_listas.py fallas9
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_cima_una_pareja.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_aciclicos_dominancia.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_prop_cinco.py 3
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_grado_minimo.py fallas7 fallas9
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_d2_diez.py fallas9 3
~~~

El primero tarda unos 20 segundos. El segundo usa z3 y tarda unos 3 minutos con 4 procesos. El tercero tarda unos 2 minutos. Sus tres archivos de fallas los escribe `control_dominancia_ternas.py n 6 2000 archivo`, con $n=7$, $8$ y $9$. El de 9 puntos tarda unos 4 minutos con 6 procesos. El cuarto tarda unos 5 minutos con 300 casos. El quinto tarda un minuto y medio. El sexto tarda unos 4 minutos con 4 procesos. El séptimo tarda unos 7 minutos con 4 procesos. El octavo tarda 35 segundos. El noveno tarda unos 2 minutos. El décimo tarda 5 segundos. El undécimo tarda un minuto y lee la lista de 9 puntos. El duodécimo tarda 25 segundos. El decimotercero tarda un segundo. El decimocuarto tarda 20 segundos. El decimoquinto tarda un minuto y lee las listas de 7 y de 9 puntos. El decimosexto tarda dos minutos con 3 procesos y lee la lista de 9 puntos.

Trabajá solo en la rama claude/sesion-2026-11-30. Nunca empujes a main. No subas datos grandes ni rutas privadas. Separá prueba a mano, prueba con asistencia de cómputo y controles de ejemplos. Registrá los intentos fallidos y la obstrucción precisa. Pedí revisión independiente antes de subir cada teorema nuevo. Buscá antes en el repositorio: el régimen lexicográfico y su regla ya estaban en T3. El criterio casi igual, la pila D y el recorrido de 9 puntos ya estaban en las notas de rectas de tres puntos. Buscá «casi igual», «R1», «T3» y «pila D» antes de escribir. Escribí en español con frases cortas. Marcá que ningún humano revisó el texto.

Firmá cada hito verificado con la autoría de las [reglas de trabajo](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Empujá la rama y actualizá el cuerpo del [PR 2](https://github.com/alandaitch/stanley-corank3/pull/2) sin perder las entradas anteriores. Alan decide si amplía el Teorema 4. Mantené $m\le12$. No lances $m=14$. Respetá el límite de consumo que indique Alan.
