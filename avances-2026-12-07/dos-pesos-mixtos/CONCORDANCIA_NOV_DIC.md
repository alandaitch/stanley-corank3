# Concordancia entre las notas de noviembre y las de diciembre

18 de diciembre de 2026. Informe de lectura de Claude Opus 5.5 (Anthropic), en un subagente, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Qué es.** Es un índice de lectura. No tiene resultados nuevos. Dice qué resultados de diciembre repiten resultados de noviembre. Dice qué preguntas de un mes responde el otro. Dice qué herramientas quedaron sin usar. Sirve para no repetir trabajo y para citar bien.

**Cómo se verificó.** Un segundo subagente leyó los dos pasajes de cada ítem, sin fiarse de este informe. Confirmó 15 ítems sin cambios y 20 con matiz. Cuatro frases parciales no se sostenían: están corregidas. Cada ítem lleva una línea «Segunda lectura» con su veredicto. El autor de la sesión verificó aparte los ítems A17, A19, B1 y C1. Nadie repitió los cómputos de noviembre que se citan. Usá cada ítem como una pista con citas, no como una prueba.

## 0. Alcance y convenciones

Rutas relativas a la raíz del repositorio. Abreviaturas:

- R3 = `avances-2026-11-28/rectas-de-tres/RESULTADO.md`; R3-I = su `INTENTOS.md`.
- R3B = `avances-2026-11-28/rectas-de-tres-2/RESULTADO.md`; R3B-I = su `INTENTOS.md`.
- T3N = `avances-2026-11-29/t3/RESULTADO.md`; T3N-I = su `INTENTOS.md`.
- REV29 = `revision/continuacion/t3-29/INFORME.md`, revisión del 29 de noviembre de T3N.
- CI = `avances-2026-11-28/casi-iguales/RESULTADO.md`.
- En diciembre, todos los archivos están en `avances-2026-12-07/dos-pesos-mixtos/`. Abrevio: ULP = ULTIMO_PUNTO_LIBRE, DN = DOS_NUCLEOS, PEG = PEGADOS_Y_DOMINANCIA, CSP = CRITERIO_SIN_PESOS, G2 = G2_CON_PESOS, LEX = REGIMEN_LEXICOGRAFICO, S9 = STS9_PRIMER_PUNTO, PSD = PARES_SATURADOS_POR_DOBLES, UNL = DOMINANCIA_DE_UN_LADO y C14, C17, C18 = los relevos.

Uso el diccionario de UNL, §2. Agrego tres entradas que salen de él:

- «piso inferior» = palabra posterior (disposición nueva $A$); «piso superior» = palabra anterior (disposición vieja $B$).
- «orden del primer piso vivo» (T3N, orden libre) = «cima alcanzable» (ULP, §2, orden libre).
- «cadena universal de nivel 1 $(p,q)$» (T3N, §4.1) = «toda disposición de $W_g$ tiene continuación en $W_f$», con $f=p$ y $g=q$ (ULP, Lema F).

Marcas del primer lector: **seguro** (leí las dos definiciones y coinciden con el diccionario), **probable** (coinciden salvo una hipótesis o un detalle que no comprobé), **dudoso** (parecido parcial).

Las listas omiten lo que UNL, §1 y §2, ya reconoce. Lo menciono solo si agrega algo.

---

## A. Repeticiones

### A1. Lema de zonas

- Nov: R3, §2, Lema Z. Zona del bloque $B_j$ del piso inferior: $u_{j-1}<l'<u_j-\tau$.
- Dic: ULP, §2, Lema Z; PSD, §2, Lema 1; G2, §3, Lema Z.
- Por qué: piso inferior = disposición nueva; $\tau=a_g$. La zona $(u,\,v-a_g)$ es la misma. El «anfitrión» de ULP es la lectura de R3: ningún corte superior en la zona.
- **Seguro.** Ninguna nota de diciembre cita a R3 acá.
- **Segunda lectura.** Confirmado.

### A2. Lema T de R3 = Corolario de transición aislada de ULP

- Nov: R3, §4, Lema T (hecho H3). Ciclos alternantes de $M\cup M'$, $y_1$ de peso mínimo, caminos en orden. También R3, §4, «No resuelve T3… (hecho H4)» y §7.5 «El Lema T no encadena».
- Dic: ULP, §3, «Corolario (transición aislada)», con el Lema B (rotación de ciclos, condición 1: $v_1$ el más liviano) y el Lema C (caminos). ULP, §1: «La dificultad está solo en encadenar transiciones».
- Por qué: $q$ de peso máximo = $a_g\ge a_x$ (orden por peso). Grafo de las parejas de dos palabras seguidas = $(Q'',M\cup M')$. Sin ciclos de dos letras: misma razón (cuatro puntos en una recta). La regla del ciclo es la misma.
- **Seguro.** No coincide con el criterio de los dos extremos ni con el Lema F′: ver A4 y A6.
- **Segunda lectura.** Confirmado con matiz. El enunciado y la regla del ciclo coinciden. La rotación del ciclo va en lados opuestos: en el piso superior en R3 y en la disposición nueva en ULP. Son construcciones espejo, no idénticas.

### A3. Hecho H5 de R3 = Lema 1 de UNL, salvo la dominancia

- Nov: R3, §4, Hecho H5. Con $a_x=w+\varepsilon_x$ y $w>\sum|\varepsilon|$, el corte de $T$ cubre al de $S$ si $|T|=|S|$ y $\varepsilon(S)\le\varepsilon(T)$, o $|T|=|S|+1$ y $\varepsilon(T)\le\varepsilon(S)+\varepsilon_q$. No pide R1 ni largo de recta. R3B, §3, Lema D pasa de sumas a dominancia.
- Dic: UNL, §3, definición de dominancia de un lado, (i) y (ii), y Lema 1.
- Por qué: (i) es el primer caso de H5 con $P\preceq P''$. (ii) es el segundo caso con $P''\preceq P\cup\{g\}$. El Lema D de R3B convierte sumas en dominancia. UNL cita el Lema D y el Corolario R1, pero no H5.
- **Probable.** Diferencias: UNL pide $N\ge\sum e$ (no estricto) y escribe la vuelta por sufijos. Lo nuevo de UNL es la condición sin pesos en todo orden de inserción.
- **Segunda lectura.** Confirmado. Sube a seguro: el Hecho H5 más el Lema D dan exactamente el Lema 1 de UNL. H5 admite desvíos negativos con $w>\sum|\varepsilon|$.

### A4. Teorema B de R3 = Corolario E de G2; Lema X = la ecuación (1)

- Nov: R3, §3. Bloque pesado: masa $\ge\tau+2$. Hipótesis (H): a lo sumo dos bloques pesados por piso. Pone los pesados en las puntas. La prueba reduce todo a (1): $a(C_1)\ge f_1$ y $a(C_e)\ge f_2$. Vale para todo primer centro.
- Dic: G2, §2 (bloque pesado: masa $\ge a_g+2$), §4, Corolario E (dos parejas pesadas, en los extremos) y §3, Lema X.
- Por qué: misma definición de pesado. R1 con primer centro libre = orden por peso con último punto libre. Hecho H2 de R3 = paso (b) de G2: cada letra de una pareja pesada pesa al menos $h-w$. El Lema X con un bloque pesado por extremo es (1).
- **Seguro.** G2 cita NUEVE_CON_POCAS_TRIPLES, DOS_RAYOS y TRES_PAREJAS, no a R3. El Lema X con varios bloques junto a un extremo sí es más general.
- **Segunda lectura.** Confirmado con matiz. El Teorema B es más general en un punto: vale con rectas largas si se cumple la condición 2 de (H). La regla de orientación de G2 difiere de la de R3.

### A5. Corolario B1 de R3 ⊂ Corolario G de G2; Lema G de DN ⊂ Teorema B

- Nov: R3, §3, Corolario B1: cada punto en a lo sumo dos rectas de tres puntos ⇒ pila R1 para todo peso y todo primer centro. Corolario B2: pesos de tipo Padovan.
- Dic: G2, §4, Corolario G: ningún punto cierra tres rectas. DN, §6, Lema G: $a_x+a_y\le a_{f-1}$ para cada terna con $x<y<f-1$.
- Por qué: si cada punto está en dos rectas, ninguno cierra tres. G pide menos que B1. La hipótesis del Lema G dice que toda pareja sin $g$ es liviana. Entonces cada palabra tiene a lo sumo un bloque pesado y vale (H). La cota de Fibonacci del Lema G es más fuerte que la de Padovan de B2.
- **Seguro** para las dos inclusiones. G generaliza B1. El Lema G es un caso del Teorema B.
- **Segunda lectura.** Confirmado con matiz. Las dos inclusiones valen; la del Lema G, con primer centro de rango 0. La frase sobre Fibonacci y Padovan confunde: como hipótesis, Fibonacci es más exigente, y B2 cubre crecimientos más lentos.

### A6. Lema 1 de T3N = casos 0 y 1 del Lema F′ de DN

- Nov: T3N, §5.1, Lema 1: piso inferior con a lo sumo un par, y ese par contiene a $q$. Sin condición de pesos. Corolario 1 (punto colgante) y la frase «El Corolario 1 se itera». REV29, §3.4: probados.
- Dic: ULP, §3, Lema F (una pareja cualquiera, $a_g$ máximo). DN, §7, Lema F′, casos 0, 1 y 2. DN, §7, Corolario C (orden de cierre simple).
- Por qué: piso inferior = cima $W_f$; $q=g$. «El par contiene a $q$» es el caso 1 de F′, $\pi=\{z,g\}$. «Sin par» es el caso 0. Ahí la prueba de T3N es la misma: las letras en su lugar y $g$ junto a su compañera.
- **Seguro** para los casos 0 y 1. El caso 2 de F′ es nuevo. El Lema F pide orden por peso y admite parejas sin $g$. T3N no tenía ese caso.
- El Corolario C pide «cada punto cierra a lo sumo una terna» y una condición de pesos. La iteración de T3N parte de una pila cualquiera de la base. El Corolario C no la contiene. La cubre la inducción con el Lema F′, casos 0 y 1. El Corolario D (acíclicos) no está en noviembre.
- **Segunda lectura.** Confirmado para los casos 0 y 1. La frase sobre el Corolario C no se sostenía: está corregida arriba.

### A7. Orden maestro: Lema 2b de T3N = Lema 2 de PSD; caso del Lema C de ULP y del emparedado

- Nov: T3N, §5.2, Lema 2b: un orden lineal donde cada bloque de los dos pisos es un intervalo, y todo peso $\le\tau$. REV29: probado.
- Dic: PSD, §2, Lema 2 («orden maestro», mismo nombre). ULP, §3, Lema C («con $X$ vacío … se recupera el orden maestro»). CSP, §3: «El emparedado contiene el orden maestro».
- Por qué: insertar $g$ en cualquier lugar de la lista vieja = orden lineal con bloques en intervalos. Los cuatro casos de la prueba son los mismos.
- **Seguro.** El Lema C pide menos (solo algunas letras $\le a_g$).
- **Segunda lectura.** Confirmado.

### A8. Simetría de inversión

- Nov: R3B, §1, Lema S (invertir todos los pisos).
- Dic: LEX, §2, «Simetría»; UNL, §3 («Invertir las dos disposiciones no cambia la condición»); ULP, §3, después del Lema B; G2, §4, paso (e).
- Por qué: la prueba de R3B es por transición: $u\mapsto W_s-u$. Diciembre la usa por transición.
- **Seguro.** Ninguna nota de diciembre cita R3B, §1.
- **Segunda lectura.** Confirmado.

### A9. Regla del tercero de ULP = regla Pa (variante A) de R3; sus fallas

- Nov: R3, §6, Experimento 9: Pa = tercer punto de la recta $h_1h_2$; si no hay, $h_1$ (variante A). R3B, §5: Pa falsa en sus tres variantes. Contraejemplo T3a de 9 puntos. Contraejemplo A de 8 puntos.
- Dic: ULP, §4, «Reglas para $f$»: regla del tercero = tercer punto de la recta de los dos más pesados; si no son colineales, el más pesado. Falla en 4 casos de la escala 30 y en 5 de 168 000 con el criterio casi igual (Parte 3).
- Por qué: primer centro = último punto. Es la misma regla.
- **Seguro.** ULP no cita a R3 ni a R3B. Las fallas de R3B son anteriores.
- **Segunda lectura.** Confirmado.

### A10. Fano con dos puntos pesados aislados: falla de A y B = Parte 2 de ULP

- Nov: R3B, §5, «Falla de A y de B a la vez»: plano de Fano en los puntos 2 a 8 y dos puntos libres 0 y 1, los más pesados. Ni el centro 0 ni el 1 dan pila. Corrección de la revisión: «Los pisos 3 a 7 no dependen de los pisos 1 y 2».
- Dic: ULP, §4, Parte 2: «$T_2$ malo en los siete puntos más livianos y … puntos pesados aislados. Los últimos puntos válidos fueron exactamente los siete de $T_2$». ULP, §3, Lema A.
- Por qué: los dos puntos libres pesados son los dos primeros centros de R1. La frase de la revisión es el Lema A en ese caso: el prefijo de Fano decide solo.
- **Seguro.** El Lema A generaliza la frase de la revisión.
- **Segunda lectura.** Confirmado con matiz. El mecanismo es el mismo. Las instancias son distintas. R3B solo prueba los centros 0 y 1: no dice que sirvan los siete puntos del plano.

### A11. Reglas fijas para el último punto

- Nov: R3, §0 y §7.2: «Primer centro de rango fijo: falso en Fano para cada rango». R3B, §13: ningún rango fijo sirve, ni en el modelo D.
- Dic: ULP, §4 («El punto más pesado», «El punto más liviano»: fallan) y §7.1. CSP, §6: «Ninguna regla que fije el lugar del último punto sirve siempre».
- **Seguro.**
- **Segunda lectura.** Confirmado.

### A12. Evidencia de la Conjetura P = evidencia de T3 con R1

- Nov: R3, §6, Experimentos 1 y 6: 32 000 instancias y 410 000 evaluaciones, hasta 20 puntos. Holgura mínima 5, solo en Fano.
- Dic: ULP, §4, Parte 1 (408 000 casos, mínimo 6 de 9). C14, segunda parte: búsqueda local de 670 000 instancias, mínimo 6.
- Por qué: holgura = número de últimos puntos válidos.
- **Seguro.** Diciembre repitió la búsqueda.
- **Segunda lectura.** Confirmado.

### A13. R1 con rectas de cuatro puntos

- Nov: R3, §8: R1 falla con 10 puntos, tres rectas de 4 puntos y pesos casi iguales. Otro orden de borrado sirve. R3, §8: el catálogo con rectas de 4 puntos dio 1597 de 1600 con pila R1.
- Dic: ULP, §3, Lema D (dos rectas de cinco puntos o más por el más pesado) y §5, Parte 4 (93,9 % a 99,8 % con orden por peso). LEX, §7, Hecho B y Ejemplo B (una recta de 4 puntos, 7 puntos, pesos casi iguales).
- Por qué: misma conclusión. «Ningún primer centro con R1» = «orden por peso con ningún último punto». En los dos lados otro orden sirve.
- **Probable.** Los ejemplos son distintos. Diciembre da pruebas a mano y un ejemplo más chico. LEX cita el Lema D de ULP, no a R3.
- **Segunda lectura.** Confirmado con matiz. Los pesos de R3, §8, van de 10 a 19 y no cumplen (CI): ahí «casi iguales» es laxo.

### A14. El «mecanismo de la falla» de ULP = el «muro» de R3-I

- Nov: R3-I, §1, «Detalle del muro»: con $G=\{q,x_0\}$, la zona de $G$ es el intervalo de $x_0$. «`G` siempre primero» exige un primer bloque superior de masa en $[a(x_0),\,a(x_0)+\tau]$.
- Dic: ULP, §8, «Lectura del mecanismo de la falla»: la pareja $\{x,g\}$ de $W_f$ tiene zona del largo de $x$ y queda atada a un lugar. C14, intento 6, pide convertirlo en lema.
- Por qué: $G=\{q,x_0\}$ es la pareja $\{x,g\}$. El anfitrión natural es el bloque de $x$ con corrimiento $0$ o $a_g$.
- **Seguro** en el contenido. R3-I no lo enuncia como lema. Tampoco ULP.
- **Segunda lectura.** Confirmado con matiz. Coincide el hecho de la zona y del anfitrión. La pareja atada a un extremo y la cima no alcanzable son solo de ULP.

### A15. Cimas que no se alcanzan; «vivo» contra «admite»

- Nov: T3N, §3.2: hay órdenes muertos del primer piso; con pesos casi iguales, ejemplo de 6 puntos (rectas $\{0,2,5\}$, $\{1,4,5\}$, $\{2,3,4\}$). T3N, §0: «"Vivo equivale a admite" con orden libre: falso».
- Dic: ULP, §7.2 («Toda disposición de la cima tiene predecesor» es falso; ejemplo de 6 puntos). C14, segunda parte: «$F_1$ difiere de las cimas alcanzables desde 7 puntos».
- Por qué: vivo = alcanzable; admite = tiene predecesor. $F_1$ = «admite». $F_1\ne$ alcanzables es «vivo ≠ admite».
- **Seguro.** Los ejemplos son distintos.
- **Segunda lectura.** Confirmado.

### A16. Familias de cimas cerradas por predecesores

- Nov: T3N, §3.3: las clases E1, Em, E2m, TB, A1 y sus uniones no son cerradas en un paso. «Valle» tiene órdenes muertos en AG(2,3) (32 en 324 000): está en la tabla de muertos, no en la de cierre. Que no sea cerrada se deduce de ahí. T3N-I, §2: «"Vivo" no tiene una descripción local».
- Dic: ULP, §6 (propiedad local: el valle cierra casi siempre), §7.3 (valles amplios no cierran), §6 Testigo 2 (un valle no alcanzable en $STS(9)$) y §8 (Conjetura Q). C14, «Obstrucciones exactas», «Familia inductiva con orden libre».
- Por qué: «cerrada en un paso» de T3N = «familia cerrada por predecesores» de ULP. El sentido es el mismo: el piso siguiente es la palabra anterior. «Valle» de T3N = «valle amplio» de ULP. $STS(9)$ = AG(2,3).
- **Seguro** para la noción y para «valle no cierra». La Conjetura Q (decreciente) es **probable** como repetición: T3N refuta Em, que contiene a la decreciente, pero no refuta la decreciente sola.
- **Segunda lectura.** Confirmado con matiz. La noción coincide. La cita de «Valle» estaba mal: está corregida arriba.

### A17. Criterios exactos de CSP = Lema R, Lema D y certificados de R3B

- Nov: R3B, §2, Lema R; §3, Lema D; §14.1, Lema U1 y pila uniforme.
- Dic: CSP, §4, Proposición 2 y «Criterio casi igual»; CSP, §3, Proposición 1.
- Por qué: la Proposición 2 es el Lema R con las ranuras $k$ y $k+1$. El criterio casi igual es el Lema D (UNL ya lo dice). La Proposición 1 con $d=0$ y $d=1$ es el Lema U1 aplicado a un testigo de tamaño $l$ o $l+1$.
- **Seguro** para la Proposición 2. **Probable** para la Proposición 1: es más fina que la pila uniforme. Deja cambiar de testigo según el peso, con la disposición fija. Es el «tipo común» de R3B, §14.2. Ver B4.
- **Segunda lectura.** Fuera de la segunda lectura. Verificado aparte: es el §4 de UNL y su revisión.

### A18. Teorema 7 de T3N y Lema 3c en LEX

- Nov: T3N, §5.4 (régimen, Lema 3c, regla, terna dañina, «dos transiciones seguidas no tienen terna las dos»).
- Dic: LEX, §2 a §4 y §6, hecho (H1).
- **Seguro.** LEX lo cita. Agrego un punto que LEX no cita: LEX, §9, «La terna con $t$ siempre última» repite T3N-I, §10, fila «Espejo: `G` último en los dos pisos de la terna». Las dos dicen: arregla la terna y rompe la transición anterior. **Probable.**
- **Segunda lectura.** Confirmado. El «espejo» coincide con matiz: las dos notas prueban la misma disposición y fallan por la transición vecina.

### A19. Teorema D9 y pilas uniformes

Ya reconocido en UNL, §2 y §6. Agrego un dato de cómputo. R3B, §13 dice que el plano de Fano con primer centro de rango 0 falla en 3 de 30 estructuras de rangos, todas con la recta de rangos $\{1,2,3\}$. CSP, §5 dice «27 tienen solución y 3 no». Es el mismo conteo. **Seguro.**
- **Segunda lectura.** Fuera de la segunda lectura. Verificado aparte: es el §2 de UNL, con su control.

### A20. Fano con pesos casi iguales: el más pesado al final falla según los pesos

- Nov: R3B-I, §4: «Con $p_1$ de rango 0 no siempre hay pila por dominancia … Esto no refuta R1: puede existir una pila numérica». R3B, §5, Contraejemplo A: falla numérica del centro más pesado.
- Dic: CSP, §5, y G2, §6: $T_2$ con el más pesado al final admite pila exactamente cuando $e_3+e_4\le e_0+e_5$.
- **Probable.** Diciembre mide la frontera exacta. Noviembre tenía la pregunta y un ejemplo.
- **Segunda lectura.** Confirmado con matiz. El Contraejemplo A de R3B, §5, tiene 8 puntos y no es el plano de Fano.

### A21. Regla «la pareja de $g$ en un extremo» con pesos casi iguales

- Nov: R3B, §0 y R3B-I, §1: «`G` en una punta» no alcanza con Pa y pesos casi iguales. R3, §7.3.
- Dic: UNL, §7 (invariante de punta; en Fano, la letra más pesada del centro 5 va en el medio).
- **Seguro.** UNL lo cita como «algo parecido».
- **Segunda lectura.** Confirmado.

### A22. Cobertura de la hipótesis de dos parejas

- Nov: R3, §3, «Cobertura»: algún primer centro cumple (H) en 94 % a 100 % con pesos dispares, 13 % en $STS(15)$ con pesos uniformes, 0 % con pesos casi iguales.
- Dic: C17, intento 3: «En 60 000 sorteos … 6198 casos cumplen la hipótesis solo con un último punto distinto del más pesado». C17, intento 2: con pesos casi iguales toda pareja es pesada.
- **Probable.** Miden cosas cercanas, no la misma. R3 mide si algún primer centro cumple (H). C17 cuenta los casos que la cumplen solo con un último punto distinto del más pesado.
- **Segunda lectura.** Confirmado con matiz. No era «la misma medición»: está corregido arriba.

### A23. Comparaciones que no coinciden (pedidas como candidatas)

- Proposición 4 de T3N contra el Lema R de PEG (pegado por una recta). **No coinciden.** La Proposición 4 borra una recta primero: en inserción, la recta son los tres últimos puntos. El Lema R pone la recta común al principio del segundo orden. La correspondencia real de la Proposición 4 es el Lema 4 de LEX: ver C2.
- Corolarios 1 a 3 de T3N contra el Lema V de PEG (pegado por un punto). **Dudoso.** Los corolarios agregan un punto colgante al final de la inserción. El Lema V pega un espacio entero por un punto al final de la inserción. Solo el caso «$p$ sin recta de tres puntos» del Corolario 1 es el Lema U de DN con una pieza de un punto.
- Lema T de R3 contra el criterio de los dos extremos o el Lema F′. **No coinciden.** Ver A2, A4 y A6.
- **Segunda lectura.** Confirmado.

---

## B. Preguntas de noviembre que diciembre responde

### B1. T3 con R1: falsa con 14 puntos (ya conocida)

- R3, §0 y R3B, §8 → DN, §4, Proposición N. **Seguro.** Va con un agregado: R3B, §6, tarea 4, dice «El orden de borrado libre no hizo falta en los casos medidos». DN, §5 (Lema U) y PEG, §8 muestran un caso de 14 puntos donde sí hace falta.
- **Segunda lectura.** Fuera de la segunda lectura. Verificado aparte: es la Proposición 0 de UNL.

### B2. La regla R9 y toda regla de primer centro

- R3B, §13, «Regla observada R9»: Pa; si no tiene pila D, el más liviano; si no, el segundo más liviano.
- DN, Proposición N y Corolario K: con pesos generales ningún primer centro sirve. Toda regla de primer centro falla con 14 puntos. **Seguro** para pesos generales.
- En el modelo D (pesos casi iguales), R9 sigue sin decidir desde 10 puntos.
- ULP, §3, Lema A da una condición necesaria: un último punto válido está en el primer prefijo malo. No explica por sí solo el dato de R3B, §11 («el más liviano sirvió en 2952, el segundo en 252»).
- **Segunda lectura.** Confirmado con matiz. La refutación con dos escalas es correcta. La explicación por el Lema A no se sostenía: está corregida arriba. R3B, §11, trata pilas D, no pesos fijos.

### B3. Ternas dañinas del régimen lexicográfico; Corolario 7.1 y la Ampliación

- T3N, §5.4, «Qué queda en este régimen. Las ternas dañinas». T3N-I, §10 y §12: «Falta un análisis de casos … No lo terminé». T3N, §0: «Régimen lexicográfico: la Regla A anida con algún primer centro: Falso».
- LEX, §6, Teorema L y Corolario L1: el orden por peso admite pila con todo último punto en ese régimen.
- En el lenguaje de T3N: T3 vale en el régimen lexicográfico con R1 y con todo primer centro. El Corolario 7.1 queda sin condición. La «Ampliación» de T3N, §5.4, queda cubierta.
- **Seguro** en el contenido, con dos salvedades que LEX mismo anota: el revisor de LEX no revisó la traducción entre marcos, y el régimen de LEX pide $W>\sum\varepsilon$ en lugar de (CI).
- **Segunda lectura.** Confirmado. Salvedad: la fila «la Regla A anida con algún primer centro: Falso» de T3N sigue en pie. LEX usa otra regla.

### B4. ¿Tipo común o pila D en todo el cono general?

- R3B, §14.2: «En AG(2,3), 17 órbitas no tienen certificado de una hoja. No sé si tienen tipo común». R3B, §15: «Pregunta abierta: ¿una pila D bien elegida vale en todo el cono general?».
- CSP, §5: «Una etiqueta de $STS(9)$ … No tiene solución exacta para ningún último punto».
- Por qué responde: $STS(9)$ = AG(2,3). La Proposición 1 de CSP es exacta para disposiciones fijas y todo peso del cono. «Sin solución exacta para ningún último punto» = sin tipo común para ningún primer centro. Entonces la respuesta a las dos preguntas es «no»: al menos una de esas 17 órbitas no tiene tipo común.
- **Probable.** No corrí `control_criterio_sin_pesos.py`. No identifiqué la órbita.
- **Segunda lectura.** Confirmado con matiz. La deducción es válida. Depende de un dato de cómputo de CSP que nadie repitió.

### B5. ¿Hace falta una hipótesis de inducción más fuerte?

- R3B, §8: «Una prueba de T3 necesita una hipótesis de inducción más fuerte que "el piso admite"». T3N, §6, esquema 1.
- G2, §7: el juego de las parejas descarta una familia cerrada en dominancia con a lo sumo dos parejas, desde 9 puntos.
- **Probable.** Responde en contra para una clase de invariantes. Es en dominancia y sin geometría. No cubre las hipótesis con pesos de R3B.
- **Segunda lectura.** Confirmado con matiz. R3B, §8, afirma; no pregunta. G2, §7, da una obstrucción afín, no una respuesta. Leelo como «relacionado».

### B6. R1 con rectas de cuatro puntos: qué regla seguir

- R3-I, §3: «No busqué una regla nueva para rectas de 4 puntos».
- LEX, §7, Hecho B y Ejemplo B: en el Ejemplo B, con una sola recta larga y pesos casi iguales, en toda pila los dos últimos puntos insertados de esa recta son vecinos. En borrado: los dos primeros puntos borrados de la recta larga van seguidos. Ejemplo B: R1 falla ya con 7 puntos y una recta de 4.
- **Seguro.** Da una condición necesaria. No da una regla.
- **Segunda lectura.** Confirmado con matiz. La cita de R3-I, §5, estaba mal y la frase de los vecinos valía solo en el Ejemplo B: está corregido arriba.

### B7. Preguntas que siguen abiertas

Las listo para que no se crean resueltas.

- V2 (T3N, §3.4) y L (T3N, §3.5). Ningún resultado de diciembre las decide. LEX tiene la letra más pesada en una punta, pero el caso C del Lema 4 la deja en el medio de $D_{i+1}$. UNL, §7 la deja en el medio con pila D y orden puro. Ninguno de los dos decide V2, que usa pesos concretos y orden libre. **Seguro** que siguen abiertas.
- TB (T3N, §3.3). Sigue abierta.
- «Vivo equivale a admite» en pisos 2 o más, con Pa y pesos casi iguales (R3B, §6, hecho 2). Sigue abierta. A15 trata la versión del primer piso con orden libre.
- Conjetura S (R3B, §13). Diciembre solo agrega datos a favor. ULP, §4, Parte 3: la regla del tercero = Pa tuvo solución casi igual en los 30 Fano y las 840 etiquetas de $STS(9)$. Eso ya estaba en R3B. C18, exploración: en $STS(13)$ y $STS(15)$ con varios desvíos sirvió todo último punto. Son pesos concretos, no el modelo D. **No decide.**
- T3 casi igual desde 10 puntos (R3B, §8). Sigue abierta. LEX la prueba en el régimen lexicográfico: ver B3.
- **Segunda lectura.** Fuera de la segunda lectura.

---

## C. Preguntas de diciembre que noviembre responde

### C1. «Todo punto pudo ser el último con orden libre» y la Conjetura Q′: refutadas en noviembre

- Dic: ULP, §1 y §6 («En todos los pares, el punto $f$ pudo ser el último»). C14, segunda parte, mismo dato. ULP, §8, Conjetura Q′: para todo punto $f$, algún valle amplio de $W_f$ es una cima alcanzable con orden libre. C14, intento 5.
- Nov: T3N, §3.1, Hipótesis FC: todo punto sirve de primer centro con orden de borrado libre. REV29, §2: FC es falsa. AG(2,3) con rectas `012, 036, 048, 057, 138, 147, 156, 237, 246, 258, 345, 678`, pesos `(50,46,41,2,14,1,29,23,31)`. El centro 4 no tiene pila. Segundo caso: pesos `(50,28,25,28,41,1,5,37,45)`, centro 1.
- Por qué responde: FC = «todo punto puede ser el último con orden de inserción libre». Q′ pide que cada $f$ tenga una cima alcanzable. Con $f=4$ no hay ninguna. Q′ es falsa con 9 puntos.
- Control propio, hecho para este informe: un programa chico de búsqueda exacta sobre subconjuntos. Recorre todo orden de inserción. Da como últimos puntos válidos $\{0,1,2,3,5,6,7,8\}$ con el primer vector y $\{0,2,3,4,5,6,7,8\}$ con el segundo. Coincide con REV29. El control del repositorio es `control_q_prima.py`, escrito después por el autor de la sesión.
- **Seguro.** La muestra de 36 000 pares de 9 puntos de ULP no lo encontró. REV29 lo halló con ascenso de colinas: 1 caso en 32 343 evaluaciones.
- Contraste: S9 prueba que en AG(2,3) todo punto puede ir **primero** con todo peso. Este caso muestra que no todo punto puede ir **último**.
- Corolario L1 de LEX («FC en el régimen lexicográfico») queda bien. Es la única forma probada de FC.
- **Segunda lectura.** Fuera de la segunda lectura. Verificado aparte con tres programas. La corrección está en ULP, §8, desde el 18 de diciembre.

### C2. Lema de dos pasos con sumas (C18, intento 2) ← Proposición 4 de T3N

- Dic: C18, intento 2: «Buscá la versión del Lema 4 para desvíos generales». C18, intento 1: «una regla de dos pasos con dominancias».
- Nov: T3N, §5.5, Proposición 4. Pesos casi iguales con desvíos generales. Recta $\{p,q,x_0\}$ borrada primero. Cada punto de $Y$ está en rectas de tres puntos con $p$, con $q$ y con $x_0$. Las dos primeras transiciones anidan exactamente cuando $\varepsilon(B_{\le j})\le\varepsilon(C_{\le j})\le\varepsilon(D_{\le j})$. Hay órdenes si $B$ o $D$ mayorizan a $C$. T3N-I, §7 da la obstrucción: «Tres emparejamientos. La cadena $B\le C\le D$ puede no existir». También da su causa.
- Por qué es el mismo problema: en inserción, $x_0,q,p$ son los tres últimos puntos y forman una recta. La palabra de $p$ tiene la terna $[x_0\,q]$. Las dos transiciones de la Proposición 4 son las de $W_{x_0}\to W_q\to W_p$. Son las del Lema 4 de LEX, con $t=x_0$ y $g=q$.
- **Probable.** La Proposición 4 pide que no haya letras sueltas, como en un sistema de Steiner. El Lema 4 trata cualquier sistema, pero solo en el régimen lexicográfico. La Proposición 4 es el antecedente con sumas que C18 pide. T3N-I, §10, fila «Fase», da otra pista: con sueltos, un suelto inferior primero y los pares superiores primero.
- **Segunda lectura.** Confirmado con matiz. La traducción es correcta. La Proposición 4 solo trata las dos últimas transiciones, sin letras sueltas. Es el antecedente de un caso, no una versión con sumas del Lema 4.

### C3. Rectas largas con pesos casi iguales y orden libre (C18, intento 3; C14, intento 7)

- Dic: C18, intento 3: «Usá orden libre … Buscá una regla que ponga seguidos los últimos puntos de cada recta larga».
- Nov: CI, §4 y §5. Hay 26 640 instancias con alguna recta de 4 puntos o más y pesos casi iguales, con orden de borrado libre. Todas tienen pila, en los modos A y L. La búsqueda es completa en los catálogos de 7 a 10 puntos (3568 geometrías de 10 puntos) y en PG(2,3). También hay datos de AG(2,4), PG(2,4) y $S(2,4,25)$. Con ascenso de colinas, la holgura mínima nunca bajó de 72 % del máximo. R3, §8: el contraejemplo de 10 puntos a R1 tiene pila con orden libre.
- **Seguro** como evidencia. Noviembre no da la regla. Da el buscador y la evidencia de que el orden libre alcanza.
- **Segunda lectura.** Confirmado con matiz. Las 26 640 instancias incluyen 1000 de $AG(2,3)$, sin rectas de 4 puntos. El mínimo de 72 % es del modo L. El modo A da 75 %.

### C4. Conjetura P casi igual con orden libre (C17, intento 2)

- Dic: C17, intento 2: «Decidí si todo sistema de ternas tiene un orden bueno para cada vector $e$».
- Nov: R3B, §11, Teorema D9: sí hasta 9 puntos, aun con R1. R3B, §10, Proposición E: el problema es finito por geometría. R3B, §12: sin contraejemplo de 10 a 15 puntos. T3N, §3.2: con pesos casi iguales, sin órdenes muertos en Fano ni en AG(2,3).
- **Seguro.** Ya lo dice C18. Lo dejo para cerrar C17, intento 2.
- **Segunda lectura.** Confirmado.

### C5. Pregunta B₃ (PEG, §6; C14, intento 8; C18, intento 4)

- Dic: ¿todo sistema de ternas rotulado tiene pila de dominancia con orden libre? PEG, §10: datos de 9 a 12 puntos sin control.
- Nov: R3B, §14.3. Por el diccionario, un certificado de una hoja es una pila de dominancia en el orden R1. Hay 23 000 órdenes de rangos del catálogo de 10 puntos, todos con una hoja. $STS(15)$: 40 de 40.
- **Seguro** como dato a favor, con programa y registro. Es más fuerte que la exploración de PEG, §10, en 10 puntos.
- Un blanco concreto. En $STS(13)$, 1 de 500 órdenes de rangos no tuvo certificado de una hoja con ningún primer centro. Necesitó un árbol de 2 hojas. Archivo: `avances-2026-11-28/rectas-de-tres-2/registros/cono_azar_sts13_2.json`, campo `arboles`, `geo` 0, rango `[2,7,3,11,4,9,1,6,0,5,10,8,12]`. Para B₃ es un caso que pide un orden fuera de R1, o un contraejemplo. **Dudoso**: R3B, §14.1 avisa que un tope de nodos cortado cuenta como falla. Puede ser un artefacto del tope.
- R3B, §14.4: las extensiones de Fano bajan a 2 primeros centros con certificado sobre 9. Es la familia difícil para B₃.
- Agregado del 19 de diciembre, por el autor de la sesión: el blanco quedó decidido. `control_b3_sts13.py` confirma con búsqueda exacta que ningún último punto da pila de dominancia en ese rotulado. No es un efecto del tope. Con un punto movido a otro lugar hay 10 órdenes con pila de dominancia. B₃ sigue en pie ahí. Otro rotulado de $STS(13)$ pide dos puntos movidos. Ver PEG, §9.
- **Segunda lectura.** Confirmado. El registro citado existe y tiene los campos que dice el ítem. La reserva sobre el tope de nodos es correcta.

### C6. Tres parejas pesadas (G2, §8.1; C17, intento 1)

- Dic: G2, §8.1: «El tercer bloque pesado pide un anfitrión interior. El Lema X no lo da».
- Nov: R3, §0 y §9: «El caso abierto exacto de T3: pisos con tres o más bloques pesados». R3, §3, «Condición más débil»: «un tercer bloque pesado queda en el medio. Su zona exige un bloque superior que la cubra». R3-I, §1: «Extender el Teorema B a tres bloques pesados: sin resultado. El bloque pesado del medio exige alinear un prefijo superior con un prefijo inferior». T3N, §3.3: E2m (los dos bloques de mayor masa en las puntas) tiene órdenes muertos en AG(2,3), por el tercer bloque pesado. T3N-I, §4: boceto del caso malo con tres pares. T3N, §5.1, «Tres pares»: ningún patrón de rangos da cubrimiento universal.
- **Seguro** que es la misma pregunta. Noviembre no la resuelve. Da la obstrucción y una herramienta exacta para el caso de todas parejas y pesos casi iguales: R3, §4, «Caso cierto» (piso inferior creciente, superior decreciente).
- **Segunda lectura.** Confirmado con matiz. La causa de E2m está en T3N-I, §1, no en T3N, §3.3. El «Caso cierto» de R3, §4, vale para una transición aislada y no encadena: no es una herramienta exacta para pilas.

### C7. La desigualdad del plano de Fano (G2, §8.2; C17, intento 1)

- Dic: probar a mano que el orden puro admite pila exactamente cuando $e_3+e_4\le e_0+e_5$.
- Nov: no hay respuesta. Hay herramientas para eso: T3N, §5.3, Lema 3b (forma de déficit, con la brecha $\varepsilon(h_1)-\varepsilon(h_{k+1})$) y R3B, §2, Lema R con su «Lectura». UNL, §5 prueba a mano el caso de pila D, sin la desigualdad.
- **Dudoso** que sirvan sin más trabajo.
- **Segunda lectura.** Confirmado con matiz. El Hecho F3 de UNL, §5, usa otro rotulado del plano de Fano que G2, §6.

### C8. Cima con dos parejas (C14, segunda parte; C14, intento 13)

- Dic: «Cima con dos parejas, ninguna con $g$»: falla solo desde disposiciones «mal anidadas». Sin revisión.
- Nov: T3N, §5.1, Lema 1′: dos pares inferiores, uno contiene a $q$. Condición exacta de pesos. Revisado en REV29, §3.4. T3N-I, §4: con tres pares no halló condición.
- **Probable** que se complementen: los dos casos de dos parejas. El caso de diciembre (ninguna pareja con $g$) no está en noviembre.
- **Segunda lectura.** Confirmado.

### C9. Quitar hipótesis del Lema R de PEG (C14, intento 11)

- Dic: PEG, §4. El Lema R pide un orden de $S_2$ que empiece con los tres puntos de $\ell$. En Fano con pesos `3,3,10,1,10,2,30`, ningún orden que empieza con la recta `046` sirve.
- Nov: CI, §1 y §7, modo L. La pila termina en una recta prescrita como resto. En borrado, eso es empezar la inserción con esa recta. En los planos AG(2,3), PG(2,3), AG(2,4) y PG(2,4), con pesos casi iguales, todo par (recta, primer centro) sirvió. En los catálogos esa forma falla: la holgura baja a 72 %.
- **Probable.** Los datos de CI tienen rectas largas y pesos casi iguales. El ejemplo de PEG tiene pesos dispares.
- **Segunda lectura.** Confirmado con matiz. CI mide pares de recta y primer centro. Eso no prueba que una recta sola falle con todo centro.

### C10. Centro anterior en un bloque de masa máxima (C14, segunda parte, exploración)

- Dic: «La regla "el centro anterior está en un bloque de masa máxima de la cima" sirvió para el 99,6 %».
- Nov: T3N, §3.3, «Centros que sirven»: el centro de peso máximo sirve en 93,6 %. Uno de un bloque de punta sirve en 96,6 %. T3N, §4.3: el $q$ de peso máximo es universal de nivel 1 en 9681 de 10 197 casos.
- **Probable.** Las reglas son parecidas, no iguales.
- **Segunda lectura.** Confirmado con matiz. Los datos de T3N son del plano de Fano. El 9681 de 10 197 cuenta casos de nivel 1. Noviembre no midió la regla del bloque de masa máxima.

---

## D. Ideas sin usar

### D1. De noviembre, útiles para seguir

1. **Contraejemplo a FC** (REV29, §2). Había que retirar la Conjetura Q′ de ULP, §8, y el dato «todo punto pudo ser el último». Ver C1. La corrección se hizo el 18 de diciembre.
2. **Proposición 4 y forma de déficit** (T3N, §5.5 y §5.3; T3N-I, §7). Son un criterio exacto de dos pasos con sumas y su obstrucción. Es el punto de partida del Lema 4 con desvíos generales (C18, intento 2).
3. **Certificados por subconos y órbitas** (R3B, §14.1: Lemas U1, U2, U3 y certificado por árbol; recorrido por órbitas de automorfismos). Es un método exacto y mecánico para todo peso. Sirve para el blanco de $STS(13)$ de C5, para el tipo común (B4) y para la desigualdad de Fano (C7). Es una alternativa al z3 de S9. El recorrido por órbitas abarata los cómputos de 10 puntos que PEG, §11 deja a Alan.
4. **Cadenas universales y Lema 6** (T3N, §4.2; REV29, §3.2). UC es falsa, pero el Lema 6 es correcto con $k\ge1$. Junto con el Lema 1′ da una forma de componer: una cadena universal desde la cima más cualquier pila del resto. Sirve para las cimas con dos parejas (C8). Es otra forma de pegado, distinta del Lema V.
5. **Buscador de CI con podas por monotonía** (CI, §2.1): un estado con más cortes en el piso anterior domina. Más el modo L. Sirve para rectas largas con orden libre (C3) y para la hipótesis del Lema R (C9).

Menos centrales: la pista de discrepancia de intervalos (T3N, §7) y las pilas de líder (T3N, §3.5). Una pila de líder codifica toda la pila con una permutación. Achica la búsqueda con orden libre.

### D2. De diciembre, que noviembre no tenía

1. **Escalas separadas** (DN, Lema H y Proposición N; PEG, Lema H′ y Lema T). Noviembre nunca probó pesos de dos escalas. Con ellos cae T3 con R1 y toda regla de primer centro.
2. **Lema del prefijo** (ULP, Lema A). Ubica el último punto dentro del primer prefijo malo. Es una condición necesaria.
3. **Pegados** (DN, Lema U; PEG, Lemas V, R y W; árbol de piezas, Teorema P8, S9). Noviembre solo agrega un punto colgante por vez.
4. **Mirar dos transiciones a la vez** (LEX, Lema 4). Cierra las ternas dañinas de T3N.
5. **Dominancia de un lado** (UNL, Lema 1). Es una condición sin pesos para todo orden y todo largo de recta. Lleva el Corolario R1 de R3B fuera de R1.
6. **Condiciones necesarias del orden.** PEG, §6, Lema N: un punto liviano insertado tarde congela letras. LEX, Hecho B: rectas largas. Sirven para podar órdenes libres.
7. **Decisión exacta con z3 y refinamiento guiado por contraejemplos** (S9, §3). Es una alternativa a los árboles de subconos de R3B.

---

## E. Resumen de marcas

Después de la segunda lectura:

- Confirmados sin cambios: A1, A3, A7, A8, A9, A11, A12, A15, A18, A21, A23, B3, C4, C5, C8.
- Confirmados con matiz: A2, A4, A5, A6, A10, A13, A14, A16, A20, A22, B2, B4, B5, B6, C2, C3, C6, C7, C9, C10.
- Verificados aparte por el autor de la sesión: A17, A19, B1 y C1.
- Frases que no se sostenían y se corrigieron: una de A6, una de A16, una de A22 y una de B2.
- El primer lector marcó como dudosos: A23 (corolarios contra el Lema V), C5 (caso de $STS(13)$) y C7.

No hay prueba general. Ningún humano revisó este texto.
