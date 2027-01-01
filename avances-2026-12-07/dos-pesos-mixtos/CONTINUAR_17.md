# Prompt de continuidad del 17 de diciembre

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Continuá de forma autónoma la prueba de Stanley en corrango tres. Apuntá al caso general. Leé antes la [prioridad vigente](../../avances-2026-12-02/PROMPT_SIGUIENTE.md#prioridad-vigente) y el [relevo del 14](CONTINUAR_14.md). Ese relevo sigue vigente para todo lo que este texto no menciona. No se obtuvo la prueba general. Nunca la afirmes.

## Lo nuevo del 17

Todo está en [G2_CON_PESOS](G2_CON_PESOS.md), con su [revisión](REVISION_G2_CON_PESOS.md).

**Probado a mano.**

- Corolario E. Rectas de hasta tres puntos, orden por peso con último punto libre. Si cada palabra tiene a lo sumo dos parejas pesadas, el orden admite pila anidada. Una pareja es pesada si su masa es al menos la ventana más dos.
- Corolario G. Si ningún punto cierra tres rectas, el orden admite pila anidada con todo peso compatible. Es la forma con pesos de la Conjetura G2.
- Lema X. Varios bloques pesados caben junto a un extremo si el anfitrión alcanza. Vale con cualquier orden de inserción.
- No hay método nuevo. Los corolarios salen del criterio de los dos extremos. Ese criterio está en NUEVE_CON_POCAS_TRIPLES, en DOS_RAYOS, §2, y en TRES_PAREJAS, §2. La regla pone los dos bloques de mayor masa en los extremos. NUEVE_CON_POCAS_TRIPLES ya decía el caso de grado a lo sumo dos. Lo nuevo es la hipótesis en términos de cierre y su lectura para G2.

**Asistido por cómputo.**

- El dato de G2 ya tiene programa. El [control de dominancia](control_dominancia_ternas.py) cuenta las rectas que cierra cada punto. Las fallas por peso son 14, 97 y 12 651 con 7, 8 y 9 puntos. En todas, la cima del primer prefijo malo cierra tres rectas o más.
- La forma de dominancia de G2 vale hasta 9 puntos. Son 10 155 455 sistemas rotulados de 9 puntos sin punto que cierre tres rectas. Ninguno falla por peso.
- El juego de las parejas. Con dominancia y a lo sumo dos parejas por palabra, un adversario sin geometría gana con 9 puntos. Con 8 puntos pierde.

**Comprobado en ejemplos.** El plano de Fano $013$, $024$, $056$, $125$, $146$, $236$, $345$ con pesos $1000+e_i$. El orden por peso admite pila anidada exactamente cuando $e_3+e_4\le e_0+e_5$, en 3000 vectores sorteados. El orden $1,\dots,6,0$ sirvió en todos. El dato es previo: CRITERIO_SIN_PESOS, §5, lo registra para el plano $T_2$. Este plano es $T_2$ con los rótulos $3$ y $4$ cambiados.

**Cambios al relevo del 14.**

- El párrafo «Conjetura G2, sin control ni revisión» queda superado. El dato tiene control. La forma con pesos está probada. La forma de dominancia sigue abierta.
- El intento 13 queda reemplazado por el intento 1 de abajo.
- El relevo del 14 no citaba las notas del 13 de diciembre sobre parejas pesadas. Leelas antes de atacar tres parejas: [DOS_RAYOS](DOS_RAYOS.md), [TRES_PAREJAS](TRES_PAREJAS.md), [TRES_PAREJAS_LIMITE](TRES_PAREJAS_LIMITE.md), [GIRO_CICLOS](GIRO_CICLOS.md), [COMPONENTES_FUTURAS](COMPONENTES_FUTURAS.md), [COMPONENTES_HACIA_ATRAS](COMPONENTES_HACIA_ATRAS.md) y [FRONTERAS_GRUPOS](FRONTERAS_GRUPOS.md). Usan el lenguaje de borrado. Su orden es el inverso del orden de inserción.

## Obstrucciones exactas nuevas

- **Invariante local en dominancia.** No hay familia de disposiciones cerrada por continuación, ni con a lo sumo dos parejas por palabra. El juego de las parejas lo descarta con 9 puntos. Una prueba de G2 en dominancia debe usar la historia de las parejas.
- **Regla que depende de los pesos.** Los dos bloques de mayor masa cambian con el vector de pesos. El Corolario G no da una pila de dominancia.
- **Tres parejas pesadas.** El criterio de los dos extremos da dos anfitriones. La tercera pareja pide un anfitrión interior. Con pesos casi iguales, el plano de Fano falla en el orden por peso salvo una desigualdad.

## Próximos intentos

Los intentos 1 a 12 del relevo del 14 siguen vigentes. Estos van primero.

1. Tres parejas pesadas. Probá a mano la desigualdad del plano de Fano de G2_CON_PESOS, §6. Está abierta desde CRITERIO_SIN_PESOS, §5. Sacá de ahí un lema de anfitrión interior: dos cortes alineados de las dos disposiciones dejan un hueco para la tercera pareja.
2. Pesos casi iguales. Con $a_x=N+e_x$ y $N$ grande, toda pareja es pesada. La compatibilidad compara sumas de $e$ sobre prefijos de igual cantidad de letras, o con una letra más. Es la versión lineal de la dominancia. Decidí si todo sistema de ternas tiene un orden bueno para cada vector $e$.
3. Usá el último punto libre con el Corolario E. En 60 000 sorteos de 6 a 12 puntos, 6198 casos cumplen la hipótesis solo con un último punto distinto del más pesado.
4. Mezclá los dos criterios previos. El Corolario G pide que cada punto cierre a lo sumo dos rectas. GIRO_CICLOS pide que cada punto esté en a lo sumo dos rectas que cierra otro. Buscá un criterio común.
5. Decidí la forma de dominancia de G2 con 10 a 12 puntos por búsqueda local. Tiene prioridad baja: Stanley no la pide.

## Controles y entregas

Pasá los controles por la cola compartida. Estos son los comandos interiores nuevos, desde la raíz del repositorio.

~~~sh
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_g2_pesos.py
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_juego_parejas.py 9 2
python3 -B avances-2026-12-07/dos-pesos-mixtos/control_dominancia_ternas.py 9 6
~~~

El último tarda unos 4 minutos con 6 procesos. Los demás tardan menos de un minuto.

Trabajá solo en la rama claude/sesion-2026-11-30. Nunca empujes a main. No subas datos grandes ni rutas privadas. Separá prueba a mano, prueba con asistencia de cómputo y controles de ejemplos. Registrá los intentos fallidos y la obstrucción precisa. Pedí revisión independiente antes de subir cada teorema nuevo. Buscá antes en el repositorio: el criterio de los dos extremos ya estaba. Escribí en español con frases cortas. Marcá que ningún humano revisó el texto.

Firmá cada hito verificado con la autoría de las [reglas de trabajo](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Empujá la rama y actualizá el cuerpo del [PR 2](https://github.com/alandaitch/stanley-corank3/pull/2) sin perder las entradas anteriores. Alan decide si amplía el Teorema 4. Mantené $m\le12$. No lances $m=14$. Respetá el límite de consumo que indique Alan.
