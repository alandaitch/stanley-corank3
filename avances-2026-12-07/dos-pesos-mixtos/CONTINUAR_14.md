# Prompt de continuidad del 14 de diciembre

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Continuá de forma autónoma la prueba de Stanley en corrango tres. Apuntá al caso general. Leé antes la [prioridad vigente](../../avances-2026-12-02/PROMPT_SIGUIENTE.md#prioridad-vigente) y el [relevo del 13](CONTINUAR_13.md). Ese relevo sigue vigente para todo lo que este texto no menciona. No se obtuvo la prueba general. Nunca la afirmes.

## Lo nuevo del 14

**Probado a mano.** [PARES_SATURADOS_POR_DOBLES](PARES_SATURADOS_POR_DOBLES.md) quita el margen en los pares de clases saturados por ternas $Aii$. Los demás pares conservan el margen de [RESERVAS_POR_TRAMOS](RESERVAS_POR_TRAMOS.md). La cantidad de clases es fija y los tamaños son grandes. La hipótesis 2 ordena las saturaciones en una fila de bloques. Tuvo [dos rondas de revisión](REVISION_PARES_SATURADOS_POR_DOBLES.md) y un [control por programa](control_pares_saturados.py) con 261 ideales completos.

**Probado a mano.** [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md) da dos criterios exactos para una transición entre palabras.

- La Proposición 1 decide si la transición vale para todo peso con un orden dado.
- La Proposición 2 decide el régimen de pesos casi iguales con sumas de prefijos y sufijos.
- El lema del emparedado da una condición suficiente con masas de prefijos. No depende de las fusiones.

**Comprobado en ejemplos.** El [control](control_criterio_sin_pesos.py) registra estos datos.

- El plano de Fano $T_2$ con pesos casi iguales e inserción por peso falla si $\varepsilon_3+\varepsilon_4>\varepsilon_0+\varepsilon_5$.
- Una etiqueta de $STS(9)$ no admite palabras válidas para todo peso, con ningún último punto.
- Con pesos concretos siempre apareció una pila real con algún último punto.

## Lo nuevo del 14, segunda parte

[ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md) trata pesos arbitrarios, sobre todo con rectas de tres puntos. Tuvo [varias rondas de revisión](REVISION_ULTIMO_PUNTO_LIBRE.md) y tres controles por programa: el [principal](control_ultimo_punto_libre.py), el del [mecanismo](control_mecanismo_falla.py) y el de la [cima](control_cima_llena.py). No trae un teorema nuevo sobre Stanley.

**Probado a mano.**

- Lema A. Un prefijo sin pila obliga a elegir el último punto dentro del prefijo.
- Lema B. Una rotación resuelve un ciclo alternado entre dos palabras seguidas.
- Lema C. Conservar el orden de las letras alcanza bajo una condición de pesos. Vale con cualquier orden de inserción.
- Lema Z y Lema S. Cada bloque nuevo de masa mayor que la ventana tiene una zona. La zona necesita un bloque viejo que la cubra. El Lema S da rangos de corrimiento que lo aseguran.
- Corolario. Con inserción por peso, toda transición aislada es factible. La dificultad está en encadenar.
- Lema D. Sea un espacio formado por dos rectas de cinco puntos o más por el punto más pesado. Supongamos que la suma de dos pesos supera a todo peso. Entonces la inserción por peso falla con todo último punto.
- Lema F. Con rectas de tres puntos y $a_g$ máximo: si la palabra de la cima tiene a lo sumo una pareja, toda disposición de la palabra anterior tiene continuación.
- Observación E. El plano de Fano no admite un orden único de letras.

**Comprobado en ejemplos.**

- Inserción por peso con último punto libre: 408 000 casos, ninguno sin último punto válido.
- La regla estrella aplica la regla del tercero dentro del primer prefijo malo. No falló en ningún caso probado.
- En los primeros prefijos malos hallados por sorteo, el punto más pesado es colineal con todos los demás puntos del prefijo. Una búsqueda local halló una excepción de 10 puntos y 9 ternas: su cima tiene una letra suelta. En todos, los dos puntos más pesados son colineales.
- Los primeros prefijos malos hallados por sorteo tienen 7, 9 u 11 puntos. Los de 7 y 9 puntos son planos de Fano, planos de Fano sin una recta, $STS(9)$ y sistemas de 9 puntos con 9 a 11 ternas. Los tres de 11 puntos tienen 16 o 17 ternas. La excepción hallada por búsqueda local tiene 10 puntos.
- Dos planos de Fano con una recta común no dieron un caso sin último punto válido.
- Con orden libre y rectas de tres puntos, todo punto pudo ser el último. Lo comprueban las muestras de $m\le 8$ del control principal y 36 000 pares con $m=9$ del control de la cima. Con $m\le 8$, las disposiciones decreciente y en valle fueron siempre cimas alcanzables. Con $m=9$ hay un testigo contra cada una. Algún valle amplio fue alcanzable en los 36 000 pares. Corrección del 18 de diciembre: vale en esas muestras, no siempre. La Conjetura Q′ es falsa con 9 puntos: leé ULTIMO_PUNTO_LIBRE, §8.
- Con rectas largas y $m\le 9$ sirvió siempre otro orden de inserción, en los casos probados.

**Conjeturas de trabajo.** Q′ y L′ están en el §8 de la nota. Ninguna está probada. Quedaron refutadas cuatro conjeturas: Q con 9 puntos, L con 10 puntos, y P y P\* con 14 puntos. La refutación de P y P\* es a mano, más un cómputo de 7 puntos. Leé la tercera parte. Corrección del 18 de diciembre: Q′ también quedó refutada, con 9 puntos.

**Mecanismo de la falla, sin prueba.** Un [control chico](control_mecanismo_falla.py) lo comprueba en dos ejemplos. Sea $g$ el centro anterior a $f$. Si $g$, $f$ y una letra $x$ son colineales, $W_f$ tiene la pareja $\{x,g\}$. Su zona tiene el largo de $x$. En $W_g$ la letra $x$ es suelta. El anfitrión natural es $x$ con corrimiento cero. Eso ata la pareja a un lugar con igual masa a su izquierda en las dos palabras. En los dos ejemplos del control chico, la pareja $\{3,4\}$ de $W_5$ queda siempre en un extremo. Ninguna pareja de la cima pesa tanto como ella. La cima no es alcanzable en el orden por peso. La regla del tercero pone al final al tercer punto de la recta de los dos más pesados. En el orden nuevo, la letra 5 queda suelta en $W_6$.

**Exploración del invariante, sin control ni revisión.** Un subagente buscó una familia de cimas cerrada por predecesores, con orden libre. No la halló. Sus cifras no tienen control en el repositorio. Verificamos solo su testigo contra la disposición decreciente.

- Midió 18 familias de disposiciones y 12 reglas para el centro anterior, de 5 a 9 puntos. Según el subagente, ninguna familia de regla simple cierra.
- Sea $F_1$ la familia de cimas con algún predecesor compatible. Sea $F_{j+1}$ la familia de cimas con un predecesor compatible en $F_j$. $F_1$ difiere de las cimas alcanzables desde 7 puntos. $F_2$ difiere desde 9 puntos. $F_3$ coincidió con las cimas alcanzables en 30 millones de disposiciones de 9 a 12 puntos. El subagente declara débil ese dato.
- La regla «el centro anterior está en un bloque de masa máxima de la cima» sirvió para el 99,6 % de las cimas alcanzables.
- Rectas de hasta 5 puntos y $m\le 9$: todo punto sin recta larga fue cima en 6475 pares de 6475. La regla «último punto con menos rectas largas» sirvió en 2400 espacios de 2400.
- Condición necesaria, por el criterio de anfitriones del §2 de la nota. Si $f$ es cima con centro anterior $g$, para cada bloque $D$ de $W_f$ la palabra $W_g$ tiene un bloque de masa al menos $\text{masa}(D)-a_g$.
- El informe y sus programas quedaron fuera del repositorio.

**Otras dos exploraciones, sin control ni revisión.** Sus informes también quedaron fuera del repositorio.

- Cima con dos parejas, ninguna con $g$. Un subagente enuncia esto, con prueba: toda disposición de la palabra anterior tiene continuación, salvo las «mal anidadas». En una mal anidada, una pareja $X$ tiene sus letras en el primer y el último bloque ocupados. La otra pareja $Y$ queda en el medio. La zona de $Y$ supera a esos dos bloques. Testigo de falla: 6 puntos, ternas $015$ y $235$, pesos $7,7,9,9,10,11$, disposición anterior $0\,|\,2\,|\,3\,|\,1$. El autor siguió la prueba. Ninguna ronda independiente la leyó.
- Búsqueda exhaustiva de contraejemplos a L en grillas chicas: 7 puntos con pesos de 1 a 8 y 8 puntos con pesos de 1 a 3. Completas y sin contraejemplos. El contraejemplo posterior tiene 10 puntos y pesos hasta 13.
- Búsqueda local contra P y P\*: unas 670 000 instancias de 9 a 12 puntos. No hubo fallas. El mínimo de últimos puntos válidos fue 6 con 9 y 10 puntos, y 7 con 11 y 12 puntos.

## Lo nuevo del 14, tercera parte

[DOS_NUCLEOS](DOS_NUCLEOS.md) tiene su [control](control_dos_nucleos.py), su [registro](control_dos_nucleos.log) y su [revisión](REVISION_DOS_NUCLEOS.md).

**Probado a mano.**

- Lema H. Un espacio pesado sin pila sigue sin pila si antes se insertan puntos mucho más livianos. Admite rectas mixtas.
- Proposición N. Dos espacios malos disjuntos a escalas separadas no dejan último punto válido.
- Corolario K. Mover $k$ puntos al final tampoco alcanza. Hay un ejemplo conexo.
- Lema U. La unión disjunta de dos espacios con pila anidada tiene pila anidada, con los dos órdenes seguidos.
- Lema G. Con pesos lacunares, el orden por peso tiene pila anidada.
- Lema F′, Corolario C y Corolario D. Con orden libre y a lo sumo una pareja nueva hay continuación, bajo una condición de pesos. Todo sistema de ternas acíclico admite pila anidada.

**Asistido por cómputo.** Las conjeturas P y P\* son falsas con 14 puntos. El ejemplo tiene dos planos de Fano con pesos $4,\dots,10$ y $200,\dots,500$. La prueba usa la Proposición N y un cómputo de 7 puntos.

**No comprobado por cómputo.** El ejemplo de 14 puntos. El control usa a lo sumo 12 puntos. Alan decide si amplía ese tope.

**Exploración sin control.** Probamos otra reparación en 6480 extensiones de núcleos malos, de hasta 12 puntos. El punto movido va justo después del primer prefijo malo. Los puntos más pesados siguen por peso. Esa reparación local sirvió en las 6480. La regla estrella también. Corrección posterior: la reparación local falla con 10 puntos. Leé la cuarta parte. Un subagente atacó la Conjetura L′ con búsqueda local: 780 reinicios, de 8 a 12 puntos, con el centro anterior como letra suelta. No halló contraejemplo. La mejor fracción de disposiciones alcanzables sin continuación fue 0,800. La misma herramienta halló el contraejemplo de L en el reinicio 22.

## Lo nuevo del 14, cuarta parte

[PEGADOS_Y_DOMINANCIA](PEGADOS_Y_DOMINANCIA.md) tiene su [control](control_pegados.py), su [registro](control_pegados.log) y su [revisión](REVISION_PEGADOS_Y_DOMINANCIA.md), con tres rondas. Un [segundo programa](control_dominancia_ternas.py) recorre los sistemas de ternas rotulados de 9 puntos. Este es su [registro](control_dominancia_ternas_9.log).

**Probado a mano.**

- Lema H′. La restricción a los puntos pesados hereda la pila anidada con cualquier orden. Pide escalas separadas con divisibilidad.
- Lema V. Dos espacios con pila se pegan por un punto si el orden del segundo empieza en ese punto. Vale para árboles de piezas.
- Lema P3. Cada uno de los tres primeros puntos de un orden con pila puede ir primero.
- Lema R. Dos espacios con pila se pegan por una recta si el primer orden termina en la recta y el segundo empieza con ella.
- Lema W. Los livianos van primero si cada recta mixta tiene un solo punto pesado. No pide divisibilidad.
- Lema T. Entre dos centros pesados seguidos, las letras livianas solo rompen igualdades justas de la pila pesada.
- Lema N y Lema S. En una pila de dominancia con orden libre, las letras más pesadas que el centro anterior quedan congeladas. La pila se restringe a los $k$ puntos más pesados.
- Proposición F. El plano de Fano admite pila anidada para todo peso, con un orden explícito.

**Asistido por cómputo.**

- La reparación local falla con 10 puntos. La reparación final sirve en ese ejemplo.
- El Ejemplo B6: con una recta mixta de dos puntos pesados, la pila pesada no se extiende con el mismo orden.
- El ejemplo de 14 puntos admite pila anidada con un solo punto movido. El punto pesado de peso 450 va justo antes del último punto liviano. Sale del Lema V y de cómputos de 7 y 8 puntos.
- Dos planos de Fano con un punto común (13 puntos) admiten pila anidada para todo peso. Sale del Lema V, de la Proposición F y de un cómputo de 7 puntos.
- Teorema P8. En un sistema de ternas de a lo sumo 8 puntos, todo punto es el primero de algún orden con pila anidada, con todo peso. El control recorre 1 852 616 pares de 8 puntos.
- Corolario. Un árbol de piezas pegadas por puntos admite pila anidada si la primera pieza la admite y las demás son sistemas de ternas de a lo sumo 8 puntos. La cantidad de puntos no está acotada.
- Con 9 puntos hay un sistema de Steiner rotulado donde el punto más pesado no puede ir primero por dominancia. Con pesos concretos no hay contraejemplo.
- Los 21 286 940 sistemas de ternas rotulados de 9 puntos tienen pila de dominancia con orden libre. Un solo punto movido alcanza. Es una comprobación cruzada del Método 1 de la raíz.

**Exploración sin control.** Sistemas densos de 10 a 12 puntos, 4000 rótulos por tamaño: todos con pila de dominancia, por peso o con un último punto. Dos planos de Fano con una recta común, 11 y 12 puntos: 442 reinicios de búsqueda local sin contraejemplo a P. Rectas mixtas a escalas separadas: la pila pesada no se extendió en 25 de 17 931 casos, y otro orden pesado sirvió siempre.

**Regla de orden, sin revisión.** Un subagente buscó una regla de orden para la Pregunta B₃. Su mejor regla repara el primer prefijo malo y repite. Primero adelanta el último centro del prefijo al lugar más cercano que lo deja bueno. Si no hay lugar, canjea el par de lugares vecinos más alto que lo deja bueno. Si tampoco, mueve un punto del prefijo con el menor desplazamiento. Según su informe, la regla sirve en todos los sistemas rotulados que fallan por peso: 14 con 7 puntos, 97 con 8 y 12 651 con 9. Sirvió también en 229 sorteos de 10 a 12 puntos. No es un criterio cerrado: consulta el verificador en cada paso. Nadie revisó ese cómputo.

- Las reglas más simples fallan con 9 puntos, según el mismo informe. El canje de los dos últimos centros cubre 12 455 casos. Adelantar el último centro cubre 12 638. Los dos primeros pasos juntos cubren 12 650. El caso restante es el plano afín de 9 puntos con las rectas $016$, $027$, $034$, $058$, $125$, $137$, $148$, $238$, $246$, $356$, $457$, $678$.
- Los sistemas rotulados de 7 puntos que fallan por peso son 8 planos de Fano y 6 planos de Fano sin una recta, según el informe.
- En el ejemplo de 10 puntos de PEGADOS_Y_DOMINANCIA, §8, el orden $0,\dots,6,8,7,9$ admite pila anidada. Eso sí lo comprobé, con los dos vectores de pesos del §8. La reparación que falla ahí es otra: mueve el punto $0$.
- Conjetura del subagente: basta mover un punto dentro del primer prefijo malo, y repetir. El punto movido estaría entre los cuatro más pesados del prefijo.

**Conjetura G2, sin control ni revisión.** Decimos que un punto *cierra* una recta si es su punto más pesado. En el orden por peso, cada recta que un punto cierra da una pareja de su palabra.

- Dato. Miré los sistemas de ternas rotulados de 7, 8 y 9 puntos que fallan por peso. Son 14, 97 y 12 651. En todos, algún punto del primer prefijo malo cierra tres rectas o más. Usé las listas de la exploración y el verificador de [control_dominancia_ternas.py](control_dominancia_ternas.py). Las cantidades coinciden con los recorridos completos. Ningún programa del repositorio reproduce este dato.
- Consecuencia del dato. Hasta 9 puntos, si ningún punto cierra tres rectas, el orden por peso admite pila de dominancia.
- Conjetura G2. Lo mismo vale con cualquier cantidad de puntos. Sorteé 9000 sistemas de 10 a 12 puntos con esa condición, de 8 a 15 rectas. El orden por peso sirvió en todos.
- Lo que ya hay. El Lema F de ULTIMO_PUNTO_LIBRE cubre las palabras con una pareja. Con dos parejas, una transición aislada falla solo desde una disposición «mal anidada»: ver la segunda parte.
- Intento fallido. Un orden único de letras para todas las palabras daría la pila. No existe con las rectas $014$, $025$ y $036$: el punto $0$ necesita tres vecinos.
- Intento fallido. Probé disposiciones con las letras de pesada a liviana y cada pareja pegada a una de sus letras. No hay cadena compatible con las rectas $034$ y $235$.

## Obstrucciones exactas

- **Fila de bloques.** El patrón $\mathrm{Sat}(2)=\{1\}$, $\mathrm{Sat}(3)=\{1,2\}$, $\mathrm{Sat}(4)=\{2\}$ queda fuera de la hipótesis 2. El bloque que se disuelve queda entre el extremo y un bloque que persiste. Leé [PARES_SATURADOS_POR_DOBLES, §8](PARES_SATURADOS_POR_DOBLES.md).
- **Otros tipos de saturación.** No se trataron pares saturados por $AAi$, por $Aih$ ni por mezclas. Tampoco la saturación interna $AAA$.
- **Pesos todos distintos.** El orden de los pesos no determina las palabras. Las palabras dependen de comparaciones entre sumas de pesos. El último punto insertado debe elegirse según los pesos.
- **Un solo último punto.** Dos núcleos malos disjuntos a escalas separadas no dejan último punto válido (DOS_NUCLEOS, Proposición N). Mover una cantidad acotada de puntos al final tampoco alcanza (Corolario K).
- **Reparación local.** Insertar el punto movido justo después del primer prefijo malo falla con 10 puntos (PEGADOS_Y_DOMINANCIA, §8). El punto siguiente cierra dos parejas más pesadas que el punto movido.
- **Punto liviano tardío.** En una pila de dominancia, si $g$ precede a $f$, toda pareja de $W_f$ tiene una letra de rótulo a lo sumo $g$ (PEGADOS_Y_DOMINANCIA, §6). Un punto liviano insertado tarde limita al centro siguiente.
- **Rectas mixtas con dos puntos pesados.** La pila pesada no se extiende con el mismo orden (Ejemplo B6). Hay que cambiar el orden pesado.
- **Regla fija para el último punto.** Un prefijo malo con puntos pesados aislados obliga a elegir dentro del prefijo (Lema A). La regla del tercero falla ahí.
- **Propiedad local con letra suelta.** Es falsa. Con una letra suelta en la cima, algunas disposiciones alcanzables de la palabra anterior no tienen continuación. La Conjetura L (cima llena) también es falsa. El control de la cima comprueba los dos hechos.
- **Familia inductiva con orden libre.** La forma en valle no cierra por predecesores. Falla en cerca del 2 % de los pares. Los valles amplios tampoco cierran. Leé [ULTIMO_PUNTO_LIBRE, §6 y §7](ULTIMO_PUNTO_LIBRE.md).
- **Rectas largas.** El orden por peso puede fallar por conteo de cortes (Lema D).

## Próximos intentos

1. Escribí la variante de dos filas de bloques, una por extremo. Controlala con el programa antes de enunciarla.
2. Usá letras sueltas de peso al menos $2\beta_i-w$ para cruzar un bloque en una transición.
3. Atacá la Conjetura L′: los dos puntos más pesados de un primer prefijo malo son colineales. Equivale a esto: si $g$ es letra suelta de $W_f$ y el prefijo anterior tiene pila, el prefijo tiene pila. Usá búsqueda local y no solo sorteo. El sorteo no halló el contraejemplo de L. La regla estrella solo está definida si L′ vale.
4. Buscá la regla que repara cada núcleo malo. Poner el punto movido justo después de su prefijo malo falla con 10 puntos. Poner todos los puntos movidos al final choca con la condición del punto liviano tardío. Queda una familia viva: un punto movido a algún lugar. Alcanza en todos los sistemas de ternas rotulados de hasta 9 puntos, por dominancia, y en el ejemplo de 14 puntos. Ahí un punto pesado va justo antes del último punto liviano y abre una ventana enorme. Clasificá también los primeros prefijos malos. Por sorteo tuvieron 7, 9 u 11 puntos. La búsqueda local halló uno de 10.
5. Atacá la Conjetura Q′. Buscá una familia de cimas cerrada por predecesores. Los valles amplios no cierran. Usá el Lema B, el Lema C y el Lema S como herramientas locales. Cerrado el 18 de diciembre: Q′ es falsa. Queda la forma débil, con algún último punto.
6. Convertí el mecanismo de la falla en un lema. Enunciá cuándo una pareja con el centro anterior queda atada a un extremo.
7. Para rectas largas, usá orden libre. El Lema D descarta el orden por peso.
8. Atacá la Pregunta B₃ de PEGADOS_Y_DOMINANCIA, §6: dominancia con orden libre en sistemas de ternas. No usa pesos. Por el Lema S, todo orden bueno sale de un orden bueno del sistema sin su punto más liviano. Construí los órdenes buenos de pesado a liviano. Los 87 sistemas de 9 puntos con un punto movido son el primer blanco.
9. Decidí si todo punto puede ser el primero de un orden con pila. Vale hasta 8 puntos con rectas de tres puntos (Teorema P8). Por dominancia falla con 9 puntos. Con pesos concretos sigue abierto: el blanco es el sistema de Steiner de 9 puntos del §4 con su punto más pesado. Con esa libertad, el pegado por un punto reduce el problema a espacios sin punto de corte.
10. Para rectas mixtas con dos puntos pesados, buscá el orden pesado que evita las igualdades justas del Lema T.
11. Quitá hipótesis del Lema R. En los sorteos, el orden $\sigma_1$ seguido de $\sigma_2$ sin la recta sirvió aunque fallaran las hipótesis. Probá o refutá esa regla.
12. Buscá un criterio cerrado para la regla de orden de la cuarta parte. La regla consulta el verificador. Una prueba de B₃ pide saber qué centro adelantar sin consultarlo. Revisá antes su cómputo: nadie lo revisó.
13. Atacá la Conjetura G2 de la cuarta parte. Buscá un invariante que evite las disposiciones mal anidadas. Después estudiá las palabras con tres parejas. Toda falla del orden por peso hasta 9 puntos tiene una.

## Controles y entregas

Pasá los controles por la cola compartida. Estos son los comandos interiores, desde la raíz del repositorio.

~~~sh
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_pares_saturados.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_criterio_sin_pesos.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_ultimo_punto_libre.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_ultimo_punto_libre.py --escala 30
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_mecanismo_falla.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_cima_llena.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_dos_nucleos.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_pegados.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_dominancia_ternas.py 9 6
~~~

Trabajá solo en la rama claude/sesion-2026-11-30. Nunca empujes a main. No subas datos grandes ni rutas privadas. Separá prueba a mano, prueba con asistencia de cómputo y controles de ejemplos. Registrá los intentos fallidos y la obstrucción precisa. Pedí revisión independiente antes de subir cada teorema nuevo. Escribí en español con frases cortas. Marcá que ningún humano revisó el texto.

Firmá cada hito verificado con la autoría de las [reglas de trabajo](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Empujá la rama y actualizá el cuerpo del [PR 2](https://github.com/alandaitch/stanley-corank3/pull/2) sin perder las entradas anteriores. Alan decide si amplía el Teorema 4. Mantené $m\le12$. No lances $m=14$. Respetá el límite de consumo que indique Alan.
