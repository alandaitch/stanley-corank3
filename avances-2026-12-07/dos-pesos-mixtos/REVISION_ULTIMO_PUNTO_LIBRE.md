# Revisión independiente de ULTIMO_PUNTO_LIBRE

14 de diciembre de 2026. Revisión hecha por otra instancia de Claude (modelo Opus), sin acceso al razonamiento del autor. Ningún humano revisó este texto.

## 1. Dictamen de la primera ronda

Favorable con correcciones.

El revisor siguió paso a paso las pruebas del §3: Lema A y su consecuencia, Lema B, Lema C, Corolario, Lema D y Observación E. No halló errores en las pruebas. Halló huecos chicos de justificación. Los errores estaban en el resumen y en las secciones de datos. Varias frases afirmaban más de lo que el control comprueba. Una era falsa.

El revisor corrió el control en escala 1. Terminó sin error y coincidió con el registro.

## 2. Objeciones de la primera ronda

1. §4, Parte 2. La frase sobre $T_2$ malo era falsa con empates. Contraejemplo: $\varepsilon=(0,1,2,2,8,9,10)$ cumple la desigualdad y tiene pila. Gravedad: error.
2. §4, Parte 3. La nota decía que la regla del tercero "falla pocas veces" en sistemas al azar. El registro de escala 1 mostraba cero fallas. Gravedad: error.
3. §1, viñeta del Lema D. Faltaban tres hipótesis del enunciado. Sin ellas la frase es falsa. Gravedad: error.
4. §1 y §7. "Con rectas largas la inserción por peso falla" contradice la Parte 4, donde casi siempre sirve. Gravedad: error.
5. §5. La columna "sin pila" no es evidencia nueva: el Teorema 2 de RESULTADO ya cubre hasta 9 clases. Gravedad: encuadre.
6. §8 y §1. P y Q no son casos particulares de la Conjetura A. Son refuerzos que la implican para su clase. Gravedad: redacción con contenido.
7. §8. "Dual simple con multiplicidades" es contradictorio. Gravedad: redacción.
8. §8. "El orden debe seguir las rectas" afirma más que el Lema D. Gravedad: afirma de más.
9. §7, punto 2. Hay seis disposiciones, no cinco. El espejo de $(60,72,15)$ tampoco es alcanzable. La frase de obstrucción no estaba en el control. Gravedad: error de conteo.
10. §7, punto 3. La frase sobre la pareja en el segundo lugar no estaba en el control. La palabra "valle" tenía dos sentidos. Gravedad: afirma de más.
11. §1. "Ninguna regla fija" afirma de más: se probaron tres. Gravedad: afirma de más.
12. §6. El control no calcula todas las cimas. Decide cinco formas canónicas por par. Gravedad: afirma de más.
13. §5. El orden libre del ejemplo estaba comprobado con un solo vector de pesos. Gravedad: afirma de más.
14. §3, Observación E. La prueba no muestra que haga falta una rotación del Lema B. Muestra que el orden de letras debe cambiar. Gravedad: afirma de más.
15. §3, Corolario. Faltaba excluir los ciclos de dos letras. Gravedad: hueco menor.
16. §3, Lema C, caso $c>\sigma$. Faltaba decir que $u\ne g$. Gravedad: hueco menor.
17. §3, Lema B. Tres frases ambiguas: "letras distintas de $B$", la suma vacía de $t_0$ y el espejo. Gravedad: redacción.
18. §2. Faltaban la definición de $N$ y el paso a la pila de RESULTADO. "Pesos enteros" y "pesos reales" se mezclaban. Gravedad: hueco de redacción.
19. §4. "Sistemas máximos" no es exacto: son maximales. Los seis tipos de pesos no estaban listados. Gravedad: redacción.
20. §4. "Esa letra repara el encadenamiento" es una interpretación sin control. Gravedad: afirma de más.
21. §6 y §7. "Lema local" nombra algo que no es un lema. "Los grupos" no estaba definido. Gravedad: redacción.
22. Enlaces y metadatos. Faltaban este archivo y el registro de escala 30. El control decía "pocos minutos" y tarda menos de uno. Gravedad: redacción.

## 3. Verificaciones propias del revisor

El revisor escribió código propio, sin usar las funciones del control.

- Decisor de pila propio. Coincidió con el del control en 400 casos al azar.
- Lema B: 55 520 aplicaciones al azar, con empates y con $a_g$ menor que las letras. Sin fallas.
- Lema C: 178 218 aplicaciones, 104 574 con $g$ que no es la más pesada. Sin fallas. Sin la hipótesis falló en 86 104 casos.
- Corolario: 100 000 emparejamientos al azar con $a_g$ máximo. Sin fallas. Con $a_g$ al azar falló en 7073 de 20 000.
- Lema D: 300 espacios de 5 y 5 puntos y 150 de 5 y 6. Ninguno tuvo pila por peso. Sin la hipótesis de sumas, 191 de 200 tuvieron pila. Con rectas de 4 y 5 puntos, 62 de 100.
- Observación E: fuerza bruta sobre los 5040 órdenes del plano de Fano. Ninguno tiene orden único.
- $T_2$ malo, el ejemplo de 6 puntos y el ejemplo de 7 puntos: confirmados.
- Cifras de los §4 a §6: coinciden con el registro, salvo las objeciones 2, 9, 10 y 13.

## 4. Respuesta del autor a la primera ronda

Aceptamos las 22 objeciones.

1. Agregamos "$\varepsilon$ distintos" y la referencia al dato de CRITERIO_SIN_PESOS. El control usa pesos distintos y vuelve a comprobar cada caso.
2. Reescribimos la frase con las cifras de las dos escalas.
3. La viñeta del §1 lleva ahora las hipótesis del Lema D.
4. Cambiamos "falla" por "puede fallar (Lema D)" en el §1 y en el §7.
5. El §5 presenta la columna como control de consistencia. Declara que el dato nuevo es la frecuencia.
6. El §1 y el §8 dicen que cada conjetura implica la Conjetura A para su clase.
7. Corregimos la frase: "cuyo dual tiene una simplificación con rectas de hasta tres puntos".
8. Corregimos la viñeta: el Lema D descarta, el Teorema 5 sugiere.
9. Corregimos el conteo. El control comprueba ahora que ningún centro anterior es compatible con $(60,72,15)$.
10. Definimos "valle amplio". El control comprueba ahora los centros y la forma de los predecesores.
11. Corregimos: "ninguna de las tres reglas fijas probadas".
12. Corregimos: "decidimos si ciertas disposiciones canónicas son cimas alcanzables".
13. El control comprueba el orden libre con los dos vectores.
14. Corregimos la frase final de la Observación E.
15. Agregamos la exclusión de ciclos de dos letras.
16. Agregamos la frase sobre $u\ne g$.
17. Corregimos las tres frases del Lema B. La masa del tramo se llama ahora $M_0$.
18. Agregamos $N$, $M$ y un párrafo sobre el paso a la pila de RESULTADO. Unificamos "pesos enteros".
19. Cambiamos a "maximales" en la nota y en el control. Listamos los seis tipos.
20. Marcamos la frase como lectura sin control.
21. Cambiamos a "propiedad local". Cambiamos "grupos" por "parejas".
22. Este archivo existe. El registro de escala 30 existe. Corregimos el texto del control.

Después de la primera ronda agregamos la regla estrella: la definición del §4, su fila en la tabla de reglas, la Parte 7 del control y la Conjetura P\*. La segunda ronda revisa esos agregados.

## 5. Dictamen de la segunda ronda

Favorable con correcciones.

La misma instancia revisora leyó la nota corregida y los agregados. Siguió paso a paso las pruebas del Lema Z y del Lema S. Las dos son correctas. Revisó el código nuevo del control: restringe, primer_prefijo_malo, regla_estrella, extiende, dos_fanos y las Partes 1, 7 y 8. No halló errores de lógica. De las 22 objeciones de la primera ronda, 20 quedaron resueltas. La 5 y la 21 quedaron a medias. La 22 dependía del registro de escala 30.

## 6. Objeciones de la segunda ronda

1. §5. "Más del 95 %" era falso para $m=9$ en escala 1: da 93,9 %. Gravedad: error.
2. §3, comentario del Lema S. Decía que el Lema B usa anfitriones sin letras de la pareja. Es falso: el anfitrión contiene una letra de la pareja. Gravedad: error.
3. §3, Lema S. No cubría las parejas con $g$ que el Lema C sí trata. Gravedad: hueco.
4. §2, anfitrión. Faltaba decir que los intervalos son reales y dar la condición con extremos. Gravedad: redacción.
5. §2, Lema Z. Repite el Lema 1 de PARES_SATURADOS_POR_DOBLES. Gravedad: redacción.
6. §3, Lema S. La condición es suficiente, no necesaria. El lema no cubre bloques de tres letras o más. Gravedad: redacción.
7. §1. "Una letra conserva su anfitrión" era impreciso. Gravedad: redacción.
8. §4, colinealidad. La corrida de escala 30 citada no tenía ese contador. Gravedad: afirma de más.
9. §1 y §4. "No falló en ningún caso" debe decir "en ningún caso probado". En la escala 1 la regla estrella coincide con la regla del tercero. Gravedad: encuadre.
10. §8. "Casi todos planos de Fano" refleja el sorteo dirigido de la Parte 7. Gravedad: afirma de más.
11. §4, Parte 7. Algunas extensiones no agregan puntos o agregan puntos aislados. Faltaba la composición de los núcleos. Gravedad: redacción.
12. §4, Parte 8. El punto extra tiene índice 11 y puede quedar sin ternas. Las Partes 7 y 8 estaban antes de la Parte 3. Gravedad: redacción.
13. §4 y §8. Con empates, faltaba decir cuáles son los dos más pesados. Gravedad: redacción.
14. §8. Sugerencia: decir que P\* es falsa si existe un núcleo malo con sus dos puntos más pesados no colineales.

## 7. Verificaciones propias del revisor en la segunda ronda

- Decisor rápido propio. Coincidió con su decisor por fuerza bruta en 300 casos.
- Regla estrella. Muestra dirigida con $T_2$ malo en 7 posiciones al azar, de 8 a 11 puntos: 127 831 casos, 5183 con prefijo malo propio. La regla estrella no falló. La regla del tercero falló en 5067. El punto más pesado falló en los 5183.
- Caso de falla segura. El argumento es correcto. Buscó núcleos malos de 7 a 9 puntos con los dos puntos más pesados no colineales: 2 688 261 intentos, ninguno hallado.
- Parte 8. Construyó el segundo plano por otra vía. En 60 casos con $T_2$ malo, los últimos puntos válidos fueron exactamente $0,\dots,6$.
- Lema Z. 200 000 casos al azar. La ventana, las zonas y los anfitriones coincidieron siempre.
- Lema S. 200 000 transiciones al azar, con bloques de $B$ de 1 a 3 letras. Los tres casos tuvieron 24 679, 24 913 y 93 431 aplicaciones, sin fallas. Con la condición rota hubo casos sin anfitrión.

## 8. Respuesta del autor a la segunda ronda

Aceptamos las 14 objeciones.

1. El §5 dice ahora "entre el 93,9 % y el 99,8 %, según la muestra".
2. Corregimos el comentario: en el Lema B el anfitrión contiene una letra de la pareja, y el Lema B no se deduce del Lema S.
3. Agregamos el caso 4 al Lema S, con su cálculo.
4. La definición de anfitrión usa intervalos reales y la condición con extremos.
5. El Lema Z cita al Lema 1 de PARES_SATURADOS_POR_DOBLES.
6. El Lema S dice que sus condiciones son suficientes y cuál es su alcance.
7. Corregimos la viñeta del §1.
8. El control cuenta ahora la colinealidad en la Parte 1. El registro de escala 30 se regeneró con ese contador.
9. Corregimos las dos frases. El §4 dice dónde está la evidencia propia de la regla estrella.
10. La Parte 1 cuenta ahora los primeros prefijos malos por puntos y ternas. El §8 cita ese conteo y declara que el sorteo de la Parte 7 es dirigido.
11. El §4 describe las extensiones y la composición de los núcleos.
12. Corregimos la descripción del punto extra. Reordenamos las partes.
13. El §4 dice que, con empates, cuentan los dos puntos de mayor índice.
14. El §8 enuncia esa condición de falsedad y cita la búsqueda del revisor.

Primera ronda, pendientes: definimos las dos formas con las parejas primero (objeción 21). El registro de escala 30 es el de la versión final del control (objeción 22).

Después de la segunda ronda ampliamos el sorteo de núcleos de la Parte 7 con sistemas parciales. Agregamos al §7 dos datos de exploración sin control. Agregamos al §8 la lectura del mecanismo de la falla, con un control chico. La tercera ronda revisa esos cambios.

## 9. Dictamen de la tercera ronda

Favorable con correcciones menores.

- Las 14 objeciones de la segunda ronda quedaron resueltas. También las pendientes 5, 21 y 22 de la primera.
- Las cifras de los §4 a §6 coinciden con los dos registros.
- El control a escala 1 y el control chico terminan sin error. Sus salidas coinciden con sus registros, salvo la línea de segundos.
- El caso 4 del Lema S es correcto.
- Hay un error de vocabulario en el §8. Varias frases del relevo afirman de más.
- Ningún texto afirma una prueba general.

## 10. Objeciones de la tercera ronda

1. **§8, mecanismo.** La nota dice «la cima no tiene disposiciones alcanzables». En el §2, «alcanzable» admite cualquier orden de inserción. El control chico calcula solo en dos órdenes. Corrección: nombrar el orden en cada frase.
2. **§8, mecanismo.** Tres frases confusas. «El centro anterior a la cima entra como letra suelta» debe decir que la letra 5 queda suelta en $W_6$. «Quita de abajo» quiere decir «pone al final». El corrimiento del caso 4 es $0$ o $a_g$ según el lado.
3. **§3, después del Lema S.** «Otro bloque de $B$ puede ser anfitrión» es incompleto. El anfitrión puede ser el mismo bloque, si tiene más letras.
4. **§4.** La frase «un sistema de 7 puntos con 6 ternas es un plano de Fano sin una recta» es cierta. Falta el argumento.
5. **§4, Parte 7.** Los puntos agregados pueden pesar lo mismo que el punto más pesado del núcleo. La densidad toma solo cuatro valores.
6. **§7.** Los dos datos de exploración nuevos no dicen cómo se generaron los sistemas ni los pesos.
7. **§8.** La viñeta de los primeros prefijos malos mezcla datos con control y datos sin control.
8. **Relevo.** Dice que la nota trata pesos todos distintos y rectas de hasta tres puntos. La nota usa pesos con empates y trata rectas largas.
9. **Relevo, Lema D.** Falta la hipótesis de que el espacio es la unión de las dos rectas.
10. **Relevo, obstrucciones.** «El orden por peso falla» debe decir «puede fallar».
11. **Relevo, mecanismo.** Afirma que la cima necesita una pareja de extremo tan pesada. La nota no afirma esa necesidad. No está probada.
12. **Relevo, comprobado en ejemplos.** Faltan los alcances: $m\le 8$ con orden libre y $m\le 9$ con rectas largas. Dos viñetas incluyen datos sin control.
13. **Relevo, próximo intento 4.** Da por hecho que los primeros prefijos malos solo tienen 7 o 9 puntos. Es un dato de muestras.
14. **Relevo.** El enlace al PR contiene el usuario de GitHub. Los autores deciden si se mantiene.

## 11. Verificaciones propias del revisor en la tercera ronda

- Corrió el control principal a escala 1 y el control chico. Las salidas coinciden con los registros, salvo los segundos.
- Cruzó todas las cifras de los §4, §5 y §6 contra los dos registros. Coinciden.
- Siguió a mano el cálculo del caso 4 del Lema S. Es correcto.
- Rehízo el mecanismo con código propio. En los dos ejemplos, $W_5$ tiene 4 disposiciones alcanzables en el orden por peso. La pareja $\{3,4\}$ está siempre en un extremo. $W_6$ tiene 0. Con la regla del tercero, la cima tiene 6 y 16 disposiciones alcanzables.
- Enumeró los 210 sistemas de 7 puntos con 6 ternas. En los 210, los tres pares libres forman un triángulo.

## 12. Respuesta del autor a la tercera ronda

Aceptamos las objeciones 1 a 13.

1. El §8 nombra el orden en cada frase.
2. Corregimos las tres frases.
3. Corregimos la frase.
4. El §4 incluye el argumento de los pares libres.
5. El §4 dice «peso mayor o igual» y nombra los cuatro valores de la densidad.
6. El §7 nombra el sorteo y la semilla de cada dato.
7. El §8 separa los datos con control de los datos sin control.
8. a 13. Corregimos el relevo en cada punto.
14. Mantenemos el enlace. Es la dirección pública del repositorio.

## 13. Cambios posteriores a la tercera ronda

Después de la tercera ronda hicimos cuatro cambios.

1. Agregamos el [control de la cima](control_cima_llena.py) y su [registro](control_cima_llena.log). Comprueba la forma del primer prefijo malo, tres núcleos malos de 11 puntos, la propiedad local y dos testigos de 9 puntos con orden libre.
2. Agregamos al §8 la conjetura de la cima llena. La cuarta ronda la leyó con el nombre S.
3. Un subagente de exploración halló un testigo de 9 puntos contra la Conjetura Q. El control de la cima lo comprueba. Hallamos otro testigo contra el valle. Declaramos refutada la Conjetura Q y enunciamos la Conjetura Q′.
4. Agregamos al §7 dos intentos fallidos y dos datos de exploración.

Esos cambios tocan el §1, el §4, el §6, el §7 y el §8 de la nota. También tocan el relevo.

La cuarta ronda revisa esos cambios.

## 14. Cuarta ronda

Otro revisor, sin el contexto de las rondas anteriores, leyó solo los cambios del §13.

**Dictamen.** Favorable con correcciones. No halló errores de lógica en el control de la cima ni cifras falsas. Las correcciones son de redacción, de alcance y de nombres.

**Objeciones.**

1. El nombre «Conjetura S» ya existe en RESULTADO, con otro enunciado.
2. El relevo decía que toda prueba de la conjetura debe elegir la disposición anterior. El control solo refuta un argumento local. En el §7 faltaba explicar el vínculo entre la conjetura y ese argumento.
3. «Colineal» no estaba definido. El argumento de paridad depende de esa definición.
4. Los dos testigos de 9 puntos usan el mismo espacio, salvo isomorfismo.
5. El §7 no decía que el control omite 9 sistemas con más de 6 bloques.
6. El control imprimía dos frases que ningún `assert` respaldaba.
7. El registro tenía una línea que la nota no citaba.
8. Un comentario del control decía «los pesos crecen». El `assert` admite empates.
9. La nota decía que tres rondas leyeron la Conjetura Q. El archivo de revisión solo lo respalda para la primera.
10. El relevo no separaba el alcance con $m\le 8$ del alcance con $m=9$.
11. El relevo citaba como resultado una frase de la exploración sin control.
12. El §13 no listaba todos los lugares cambiados.
13. Una viñeta del relevo decía 7 o 9 puntos y después agregaba 11.

**Verificaciones propias del revisor.**

- Leyó el control de la cima línea por línea. No halló errores de lógica.
- Corrió el control. La salida coincide con el registro, salvo los segundos.
- Cruzó cada cifra nueva de la nota y del relevo contra el registro. Coinciden.
- Verificó los dos testigos de 9 puntos con código propio, sin funciones del repositorio. Testigo 1: ningún centro anterior tiene una disposición compatible con $(14,14,3,3)$ ni con $(3,3,14,14)$. Son alcanzables exactamente tres disposiciones. Testigo 2: $(40,35,3,35)$ no es alcanzable; $(40,3,35,35)$ y $(35,35,3,40)$ sí.
- Revisó cuatro afirmaciones lógicas del §8 y del relevo. Son correctas con rectas de tres puntos.

## 15. Respuesta del autor a la cuarta ronda

Aceptamos las 13 objeciones.

1. La conjetura nueva se llama ahora Conjetura L (cima llena).
2. Corregimos la frase del relevo. El §7 explica el vínculo.
3. El §2 define «colineales». La Conjetura L dice «rectas de tres puntos».
4. El §6 lo dice.
5. El §7 lo dice.
6. El control agrega un `assert` para la falla de la propiedad local.
7. Quitamos ese contador del control.
8. Corregimos el comentario.
9. Quitamos la frase.
10. a 13. Corregimos el relevo y el §13.

Regeneramos el registro del control de la cima después de estos cambios. Ninguna ronda revisó la redacción final de estas correcciones.

## 16. Cambios posteriores a la cuarta ronda

Un subagente de exploración refutó la Conjetura L con un contraejemplo de 10 puntos. Lo certificó con tres programas propios. El control de la cima lo comprueba con dos métodos. Cambiamos la nota y el relevo.

1. El §4 describe la excepción de 10 puntos.
2. El §8 declara refutada la Conjetura L y enuncia la Conjetura L′.
3. El §3 agrega el Lema F, del mismo subagente. El control de la cima lo comprueba en una muestra.
4. El §7 agrega el intento fallido 8.

La quinta ronda revisa esos cambios.

## 17. Quinta ronda

Otro revisor, sin el contexto de las rondas anteriores, leyó solo los cambios del §16.

**Dictamen.** Favorable con correcciones menores. No halló errores matemáticos.

**Objeciones.**

1. El Lema F no decía que todo bloque tiene una o dos letras. La prueba lo usa.
2. La prueba afirmaba sin razón que la pareja empieza en $s$.
3. El resumen listaba el Lema F como probado antes de una lectura independiente.
4. El registro del control no separaba la pareja común de la pareja con el centro anterior.
5. Tres cifras del §7 y del relevo no mencionaban la excepción de 10 puntos.
6. El §4 decía que la cima llena obliga a una cantidad impar de puntos. Vale para la muestra, no en general.
7. El encabezado del control presentaba dos hechos de muestra sin decir que son de muestra.

**Verificaciones propias del revisor.**

- Siguió la prueba del Lema F paso a paso, con sus casos: las dos letras en el mismo bloque, la pareja con $g$ y la zona vacía. Sin errores.
- Comprobó que la Consecuencia sale del lema y del marco del §2.
- Rehízo la excepción de 10 puntos con código propio. Con los dos vectores de pesos halló 84 disposiciones alcanzables de $W_8$ y ninguna continuación. Los prefijos menores tienen pila.
- Corrió el control de la cima. La salida coincide con el registro, salvo los segundos.
- Cruzó las cifras nuevas de la nota y del relevo contra el registro. Coinciden.
- Revisó que ninguna frase trate a la Conjetura L como abierta.

## 18. Respuesta del autor a la quinta ronda

Aceptamos las siete objeciones.

1. El enunciado lo dice.
2. La prueba da la razón.
3. La quinta ronda es esa lectura independiente. El §3 lo dice.
4. El control cuenta ahora las parejas que contienen al centro anterior.
5. Corregimos las tres frases.
6. Corregimos la frase.
7. Corregimos el encabezado.

Regeneramos el registro del control de la cima después de estos cambios. Ninguna ronda revisó la redacción final de estas correcciones.

## 19. Cambios posteriores a la quinta ronda

La nota [DOS_NUCLEOS](DOS_NUCLEOS.md) prueba que las conjeturas P y P\* son falsas con 14 puntos. La prueba es a mano, más un cómputo de 7 puntos. Cambiamos el §1 y el §8 de esta nota. Ahora declaran refutadas a P y P\*. Los datos de cómputo no cambian: usan a lo sumo 12 puntos. La revisión de esa prueba está en [REVISION_DOS_NUCLEOS](REVISION_DOS_NUCLEOS.md). Ninguna ronda revisó la redacción final de estos cambios.

