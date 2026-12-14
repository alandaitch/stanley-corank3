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

## Obstrucciones exactas

- **Fila de bloques.** El patrón $\mathrm{Sat}(2)=\{1\}$, $\mathrm{Sat}(3)=\{1,2\}$, $\mathrm{Sat}(4)=\{2\}$ queda fuera de la hipótesis 2. El bloque que se disuelve queda entre el extremo y un bloque que persiste. Leé [PARES_SATURADOS_POR_DOBLES, §8](PARES_SATURADOS_POR_DOBLES.md).
- **Otros tipos de saturación.** No se trataron pares saturados por $AAi$, por $Aih$ ni por mezclas. Tampoco la saturación interna $AAA$.
- **Pesos todos distintos.** El orden de los pesos no determina las palabras. Las palabras dependen de comparaciones entre sumas de pesos. El último punto insertado debe elegirse según los pesos.

## Próximos intentos

1. Escribí la variante de dos filas de bloques, una por extremo. Controlala con el programa antes de enunciarla.
2. Usá letras sueltas de peso al menos $2\beta_i-w$ para cruzar un bloque en una transición.
3. Para pesos todos distintos, estudiá el conjunto de palabras alcanzables en cada piso. Buscá una regla para el último punto. Usá los criterios de CRITERIO_SIN_PESOS como test de cada propuesta.
4. Probá primero el régimen casi igual. Es un problema combinatorio sin pesos.
5. Para rectas largas, repetí el análisis con bloques de más de dos letras.

## Controles y entregas

Pasá los controles por la cola compartida. Estos son los comandos interiores, desde la raíz del repositorio.

~~~sh
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_pares_saturados.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_criterio_sin_pesos.py
~~~

Trabajá solo en la rama claude/sesion-2026-11-30. Nunca empujes a main. No subas datos grandes ni rutas privadas. Separá prueba a mano, prueba con asistencia de cómputo y controles de ejemplos. Registrá los intentos fallidos y la obstrucción precisa. Pedí revisión independiente antes de subir cada teorema nuevo. Escribí en español con frases cortas. Marcá que ningún humano revisó el texto.

Firmá cada hito verificado con la autoría de las [reglas de trabajo](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Empujá la rama y actualizá el cuerpo del [PR 2](https://github.com/alandaitch/stanley-corank3/pull/2) sin perder las entradas anteriores. Alan decide si amplía el Teorema 4. Mantené $m\le12$. No lances $m=14$. Respetá el límite de consumo que indique Alan.
