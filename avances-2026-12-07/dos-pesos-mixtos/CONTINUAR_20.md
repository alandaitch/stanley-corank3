# Continuación del 20 de diciembre

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

No hay prueba general. Siguen vigentes el [relevo del 19](CONTINUAR_19.md), el [del 18](CONTINUAR_18.md) y la [concordancia](CONCORDANCIA_NOV_DIC.md), salvo los cambios que siguen. Las revisiones son de otras instancias de IA.

## Diez puntos completos en el modelo de un lado

[Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md) clasifica los 4 392 750 641 sistemas de ternas rotulados de 10 puntos. El modelo es el del [puente](DOMINANCIA_DE_UN_LADO.md): orden por peso puro y pila de un lado.

- Hay 64 678 sistemas malos. Todos tienen un prefijo malo de 9 puntos o menos. Ningún sistema de 10 puntos es malo mínimo.
- Con la Proposición 3 del puente, la Conjetura M vale en todo sistema de hasta 10 puntos.
- T3-D, en la forma de un lado, vale hasta 10 puntos. La Pregunta G1 tiene respuesta afirmativa hasta 10 puntos.
- Ningún primer prefijo malo tiene 8 ni 10 puntos.
- Es un resultado asistido por cómputo. Otra instancia de IA lo repitió con un programa propio: [registro de revisión](REVISION_DIEZ_PUNTOS_POR_CAPAS.md).

## El método de capas

- El [control](control_capas.cpp) no recorre los sistemas uno por uno. Separa una base de $N-3$ puntos y los tres emparejamientos de arriba. Tacha rectángulos en tablas de bits. La nota, §2, tiene el lema y su prueba.
- Con 10 puntos tarda 3 segundos. El recorrido directo previsto pedía unas 10 horas de seis núcleos.
- El programa tiene dos modos: `uno` (pila de un lado) y `dos` (dominancia de PEGADOS_Y_DOMINANCIA, §6).
- Probá este método antes de lanzar un recorrido largo de sistemas. Sirve cuando la pregunta depende solo de las palabras de arriba y de las disposiciones alcanzables.

## Once puntos y la Conjetura M (tercera entrega del 20)

- Nota: [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md). [Revisión](REVISION_ONCE_PUNTOS_POR_CAPAS.md).
- **La Conjetura M es falsa con 11 puntos.** El contraejemplo está en el §2 de la nota. Tiene tres comprobaciones independientes.
- El método de capas con cuatro emparejamientos clasificó los 2 100 400 533 176 sistemas de 11 puntos: 30 375 915 malos y 21 687 827 malos mínimos.
- Esa lista depende de un solo programa. El revisor la comparó con su búsqueda directa por muestra. Falta un recuento con otro programa: pide horas de seis núcleos. Pedí permiso a Alan antes de lanzarlo.
- Según la lista: T3-D de un lado, M0, la cima llena, D2 y G1 valen hasta 11 puntos. M falla en 59 762 casos, siempre con $S^{f\uparrow}$ malo mínimo.
- Dato nuevo, la *criticidad*: quitar un punto del primer prefijo malo deja siempre un sistema bueno. Reemplaza a M junto con M0. Vale hasta 11 puntos, según la lista.
- **Lema R (a mano; §5 de la nota).** Si la criticidad vale con menos de $n$ puntos, una falla con $n$ puntos en un sistema no mínimo da un sistema malo mínimo de $n-1$ puntos con una forma precisa. El control de filas la busca en las listas con $n=12$ y no la halla. La criticidad vale entonces con 12 puntos en todo sistema malo no mínimo.
- **Doce puntos.** Si no hay sistemas malos mínimos de 12 puntos, la Conjetura M original, M0 y T3-D de un lado valen con 12 puntos. Falta decidir si los hay. Un sistema de 12 puntos no puede tener la cima llena.
- Dato nuevo: dos sistemas malos mínimos de 11 puntos con el mismo prefijo de 10 puntos comparten una terna por la cima. Hay más: una terna común a todos los que comparten ese prefijo. No tiene prueba.
- Ventanas: el Lema V de la nota y ninguna ventana mala de 12 puntos. Las tres palabras de arriba no deciden con 11 puntos.
- Intento fallido: la cima llena no sale de un argumento de un paso. El §7 de la nota da la obstrucción.

## Cima, doce puntos y dos pasos (cuarta entrega del 20)

- Todo está en la misma nota: [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §5 y §7.
- **Lema C (a mano).** Quitar ternas por el punto más pesado de un sistema bueno deja un sistema bueno. Las cimas malas de una fila forman una familia cerrada hacia arriba. No vale para ternas bajas: la nota da el ejemplo.
- **Buscar sistemas malos mínimos de 12 puntos pide solo cimas maximales.** Sale del Lema C y del Hecho 8 del puente. El [control](control_doce_muestra.cpp) lo hace con una búsqueda general: 2303 filas buenas de 11 puntos, 129 868 cimas maximales, ninguna mala. Es una muestra. Una corrida mayor sin registro público dio 235 067 filas buenas y ninguna cima mala.
- **Segundo intento fallido: dos pasos.** Con dos parejas en la palabra de arriba, cambiar solo la disposición anterior no alcanza. Falla desde 8 puntos: 16 casos con $c=7$, 144 con $c=8$, 1152 con $c=9$. El ejemplo `046 156 017 237` pide elegir bien tres palabras antes del final. No sabemos si alguna profundidad fija alcanza.
- No presentes como nuevo el caso de una pareja: es el Hecho 8 del puente, del 19 de diciembre.

## Dos parejas por la cima (quinta entrega del 20)

- Todo está en [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7.
- **Lema P (a mano).** Si la palabra de arriba tiene exactamente dos parejas, no separadas por peso, toda disposición anterior continúa. Dos parejas están separadas si las dos letras de una son más livianas que las dos de la otra. Con parejas separadas hay continuación, salvo quizás si los bloques de la pareja pesada están estrictamente entre los de la liviana.
- **Consecuencia.** La cima de un primer prefijo malo está en tres ternas o más, o en dos ternas de parejas separadas. Antes se sabía «dos o más».
- **Método de la prueba.** Se parte la disposición vieja en una lista de letras. Se mueven solo las parejas y la letra nueva. Cuatro reglas dicen cuándo sirve el prefijo nuevo. La cuenta mira tramo por tramo. Sirve para otros lemas de un paso.
- **Familia $F$ (dato hasta $c=9$).** Las fallas de dos pasos con dos parejas son una familia exacta: 16, 144 y 1152 casos. El archivo [dos_pasos_fallas.txt](dos_pasos_fallas.txt) las tiene. Con $c=10$ ya no es exacta: leé la sexta entrega.
- **Reducción (a mano).** Si las fallas de dos pasos son la familia $F$, vale el lema de tres pasos con dos parejas. Hasta $c=9$ vale. La conjetura para todo $c$ era falsa: leé la sexta entrega.
- **Qué falta para «la cima en tres ternas o más».** Una vía para las parejas separadas. La vía «las fallas de dos pasos son la familia $F$» está cerrada: leé la sexta entrega.

## La familia F no alcanza con c = 10 (sexta entrega del 20)

- Todo está en [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7.
- **Corrección.** La conjetura de la quinta entrega es falsa. Con $c=10$ hay 9744 fallas de dos pasos con dos parejas: las 9600 de $F$ y 144 más. Las 144 tienen $W_8$ sin parejas, $W_9$ con $\{1,4\},\{5,6\}$ o $\{0,4\},\{5,6\}$, y $W_{10}$ con $\{0,1\},\{2,3\}$. El archivo [dos_pasos_fallas_c10.txt](dos_pasos_fallas_c10.txt) las tiene.
- **Tres comprobaciones de las 144.** El control fino, las funciones del control del puente y un programa propio del revisor.
- **Tres pasos.** El lema de tres pasos con dos parejas no tiene fallas hasta $c=10$. El control [control_tres_pasos_fino.cpp](control_tres_pasos_fino.cpp) recorre las 22 ternas de palabras con fallas de dos pasos: 455 904 casos. En las 20 de $F$ vale además la reducción a mano. En las dos nuevas son 54 144 casos; el revisor los repitió con un programa propio.
- **Programa nuevo.** [control_dos_pasos_fino.cpp](control_dos_pasos_fino.cpp) recorre $c=10$ en 17 minutos con 6 hilos. No guarda continuaciones y usa el Lema P como atajo. De $c=9$ a $c=10$ el tiempo creció 330 veces. Con $c=11$ pediría días de seis núcleos: no lo lances sin permiso.
- **Lección.** Una familia exacta en tres valores de $c$ no es un patrón. Ya pasó con la Conjetura M: datos completos hasta 10 puntos y falla con 11.
- **Qué sigue.** Probar el lema de tres pasos sin clasificar las fallas, o hallar una falla de tres pasos. Rasgos comunes de las fallas conocidas: $W_{c-2}$ sin parejas, y $W_c$ con la pareja $\{0,1\}$ y otra más pesada.

## Los Lemas S y S′: palabra del medio con a lo sumo una pareja (séptima y octava entrega del 20)

- **Lema S, a mano** ([nota](ONCE_PUNTOS_POR_CAPAS.md), §7). Si $W_{c-1}$ no tiene parejas y $W_c$ tiene exactamente dos, toda disposición de $W_{c-2}$ llega a $W_c$ en dos pasos.
- **Prueba.** $B$ es una lista de letras. Si hace falta, una letra de la pareja liviana cambia de lugar con la letra nueva y pasa después de $x$. Después se usa el punto 2 del Lema P.
- **Consecuencia 5.** En un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra alguna terna.
- **Lema S′, a mano (octava entrega).** Lo mismo vale si $W_{c-1}$ tiene exactamente una pareja. La prueba usa tres disposiciones y mueve una sola letra más. Control: [control_lema_s_una_pareja.py](control_lema_s_una_pareja.py).
- **Consecuencia 6.** En un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra al menos dos ternas. Coincide con los datos: todas las fallas conocidas tienen dos parejas en $W_{c-1}$ y ninguna en $W_{c-2}$.
- **Límite.** Con tres parejas arriba y una pareja en $W_{c-1}$ hay disposiciones sin cadena desde $c=6$: 92 con $c=6$ y 1620 con $c=7$.
- **Control.** [control_lema_s.py](control_lema_s.py), hasta $c=8$. El revisor buscó la cadena con un programa propio hasta $c=8$.
- **Qué sigue.** Queda $W_{c-1}$ con dos parejas o más. Ahí dos pasos no alcanzan: hacen falta tres. Los movimientos de la prueba del Lema S′ sirven de base: una letra suelta entre las dos letras de una pareja se mueve hacia antes sin condición.

## Listas universales y tres pasos (novena entrega del 20)

- **Proposición U, a mano** ([nota](ONCE_PUNTOS_POR_CAPAS.md), §7). Si $W_{c-2}$ no tiene parejas, toda disposición de $W_{c-3}$ continúa en la lista $U_j$: las letras $0,\ldots,c-4$ en orden creciente, con la letra $c-3$ en el lugar $j$.
- **Consecuencia 7.** Con $W_{c-2}$ sin parejas, el lema de tres pasos pide solo que alguna $U_j$ tenga cadena hasta $W_c$. No depende de $W_{c-3}$ ni de la disposición inicial.
- **Datos.** Hasta $c=10$ las fallas de dos pasos están en 42 ternas de palabras, todas con $W_{c-2}$ sin parejas. En las 42, toda $U_j$ con $j<c-3$ tiene cadena. Control: [control_listas_universales.py](control_listas_universales.py), 15 segundos.
- **Pregunta U.** En una terna de palabras con fallas de dos pasos, ¿alguna lista universal tiene siempre cadena? En las 42 conocidas sirve $U_0$. Es el blanco más corto hacia el lema de tres pasos. Sin esa restricción la respuesta es no: el revisor halló 360 ternas de palabras con $c=8$ sin cadena desde ninguna lista universal; no tienen fallas de dos pasos.
- **Aviso.** No conjetures un patrón de las fallas. «La letra $c-3$ está en una punta de $C$» vale en toda falla hasta $c=10$ y falla con $c=11$ en una exploración sin control público.
- **Qué sigue.** Describir a mano las $B$ que siguen a $U_0$: sus prefijos son $\{c-3\}\cup\{0,\ldots,k-2\}$. Buscar entre ellas una con letra libre. Probar además que toda falla de dos pasos tiene $W_{c-2}$ sin parejas.

## B₃ con 10 puntos (segunda entrega del 20)

- Nota: [B₃ con 10 puntos](B3_DIEZ_PUNTOS.md). [Revisión](REVISION_B3_DIEZ_PUNTOS.md).
- B₃ con 10 puntos ya estaba desde el 30 de noviembre: fase 1 de [diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md), §3.1. PEGADOS_Y_DOMINANCIA no la citaba. Buscá en esa nota antes de afirmar algo nuevo sobre 10 puntos.
- Lo nuevo es la Proposición U10: con 10 puntos alcanza un punto movido. El orden puro falla en 1 782 752 sistemas. Un último punto falla en 797. Un punto movido a otro lugar sirve en los 797.
- Con dos lados hay sistemas malos mínimos de 8 y de 10 puntos. La paridad es propia del modelo de un lado.
- La Pregunta G1 con dos lados es falsa con 9 puntos. Con un lado no tiene excepciones.
- Controles: `control_capas.cpp` en el modo `dos`, `control_listas_malos.cpp` y `control_b3_diez.py`.

## Cambios en los relevos anteriores

- El recorrido completo de ternas de 10 puntos ya no hace falta para decidir M, T3-D de un lado, G1 y la paridad con 10 puntos. La regla de cómputo sigue: pedí permiso a Alan antes de un cómputo de horas.
- T3-D de un lado y la Conjetura M quedan abiertas desde 11 puntos. Corrección de la tercera entrega: M es falsa con 11 puntos. T3-D de un lado queda abierta desde 12 puntos.
- En el modelo de un lado, la lista de 9 puntos del control previo está completa: dos programas independientes cuentan 1920 sistemas malos.

## Por dónde continuar

1. Hecho en la tercera entrega: el método de capas con 11 puntos. Falta el recuento independiente de la lista de 11 puntos. Con 12 puntos el método pide unas 300 horas de seis núcleos: no es el camino.
2. Buscar una prueba a mano de C10 y de la cima llena. El dato de las tres últimas palabras vale con 7 y 9 puntos y es falso con 11: no sirve como lema general. Blancos nuevos, con datos completos hasta 11 puntos: la criticidad y M0. Por el Lema R, la criticidad son dos enunciados sobre sistemas malos mínimos: leé su «Lectura». Blanco concreto con 12 puntos: decidir si hay sistemas malos mínimos de 12 puntos. Si no los hay, M y T3-D de un lado valen con 12 puntos. Blanco chico: probar que dos cimas malas de una misma fila comparten una pareja. Con el Lema P (quinta entrega) queda solo el caso de dos parejas separadas. La familia $F$ no lo resuelve (sexta entrega). Primer caso abierto de la cima llena: la cima en dos ternas. Un lema local de uno o dos pasos no lo da (nota de once puntos, §7). Para buscar sistemas malos mínimos de 12 puntos usá filas buenas de 11 puntos con sus cimas maximales: el control de la cuarta entrega ya lo hace.
3. Hecho el 20 de diciembre: el modo `dos` y la Pregunta B₃ con 10 puntos. Leé la sección «B₃ con 10 puntos» de este relevo.
4. Las líneas del [relevo del 19](CONTINUAR_19.md) siguen abiertas.

## Entregas

Seguí las [reglas del proyecto](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Conservá la rama de trabajo. Mantené el tope de doce del Teorema 4. Separá pruebas a mano, cómputos y ejemplos. Pedí revisión independiente antes de publicar teoremas.

## La geometría hace falta para la cima llena (décima entrega del 20)

- **Dato nuevo** ([nota](SUELTAS_SIN_GEOMETRIA.md)). El enunciado «si cada palabra tiene una letra suelta, hay cadena» es falso sin geometría, con nueve letras. Hay una sucesión sin cadena de dominancia. Hay otra sin cadena con pesos casi iguales concretos.
- **Alcance.** Ninguna de las dos viene de un sistema de ternas. No son contraejemplos de T3-D ni de la cima llena.
- **Regla violada.** Si $\{x,y\}$ es una pareja de $W_c$, con $x<y<c$, la letra $x$ está suelta en $W_y$. Es una condición necesaria. No sabemos si agregarla alcanza.
- **Intento descartado.** Poner las parejas de cada fila en orden monótono por peso no alcanza con 10 puntos. Es dato de una muestra, de un solo programa, sin control público.
- **Línea de las filas sueltas.** [FILAS_SUELTAS](FILAS_SUELTAS.md) resuelve una clase dominante con $a\ge6S+4$. El blanco siguiente, sin prueba: con $r$ pesos y rectas de hasta tres puntos, que alcance con que la clase más pesada tenga $M(r)$ puntos o más. Con tres pesos ya vale ([DOS_PRIMERAS](DOS_PRIMERAS.md)).
