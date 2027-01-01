# Revisión independiente de «Varias parejas en el origen: un caso mínimo tiene a lo sumo tres»

*23 de diciembre de 2026. Revisor: Claude Opus 5.6 (Anthropic). Ningún humano revisó este texto.*

Revisé [VARIAS_PAREJAS.md](VARIAS_PAREJAS.md), §1 a §9. Leí también UNA_PAREJA.md, FORMA_NORMAL.md §1 a §6, PASO_POR_CLASES.md §1 a §3 y el Lema H de TRES_PASOS_DOS_PAREJAS.md §2. Escribí mis programas desde el texto. Abrí el registro y el programa del autor al final.

La nota cambió durante la revisión. Tomó otro nombre y ganó una cuenta en §8, sobre el esquema AI.W.AII. Revisé también esa cuenta. No comparé el resto línea por línea con la versión anterior.

## Veredicto

Los enunciados con prueba de §2 a §5 son correctos. No hallé huecos graves en las pruebas. No hallé contraejemplos. Hay dos hallazgos medios y siete menores. Los dos medios están en §7: tratan sobre los datos, no sobre los teoremas.

| Enunciado | Veredicto |
|---|---|
| Hechos de §1 con varias parejas | Correctos. Las pruebas citadas valen sin cambios |
| Lema de inserción | Correcto. No es nuevo: ver hallazgo 3 |
| Corolario E | Correcto |
| Orden de las puntas y Lema de las puntas | Correctos |
| Proposición G | Correcta. Los cuatro casos cubren todo |
| Lema T, Teorema P y Corolario P | Correctos |
| Tablas de tipos | Correctas. Falta una columna: ver hallazgo 4 |
| Lista de 13 y de 5 esquemas; 8 y 4 por inversión | Correcta, completa y sin sobrantes |
| Criterio y Bajada (§6) | Sin prueba en la nota. No vi un obstáculo: ver hallazgo 4 |
| Tablas de §7 | Cifras confirmadas |
| «Qué pareja se parte» (§7) | Depende de una convención que falta: ver hallazgo 1 |
| Las tres cuentas de §8 | Correctas |

## Hallazgos

1. **Medio. El esquema de una forma no es único, y §7 no fija cuál usa.** Lugar: §7, «Qué pareja se parte». En un tramo de un solo lugar pueden valer los dos modos. Eso pasa con $a_1=0$, $h_1=2$ y una pareja de $S$ en los lugares 1 y 2. La misma forma se lee como KP o como AII en el hueco 1. Con $b_2=N$ se lee como KP o como AI en el hueco 2. Con la definición de forma de §4, dos frases son falsas:
   - «KP.V.AI [...]: la pareja del hueco KP es siempre partible». Testigo, por rangos: $S$ = 3 5 [7 8] 1 [2 8], $Y$ = 8 8 2 [5 7] [1 3] 9. La pareja [7 8] no es partible.
   - «AI.W.AII y AII.V.AI: las dos son partibles». Falla para AII.V.AI. Testigo: $S$ = [1 8] 2 5 [7 8] 3, $Y$ = 8 [1 3] 8 [5 7] 2 9. La segunda pareja no es partible.

   Los dos testigos tienen tres letras de más. Los comprobé también con pesos y con el orden de Gale literal. *Corrección:* fijar la elección que hace la prueba de la Proposición G. Se toma I en el tramo inicial si I sirve a $a_1$. Se toma II en el tramo final si II sirve a $b_2$. Con esa elección no hallé fallas de ninguna frase de la lista. En mi recorrido, las fallas aparecen solo con una punta de un lugar. El plan de §8 parte de esos datos: conviene fijar la elección antes de seguirlo.

2. **Medio. La columna «Fallas» casi no controla la Proposición G con dos parejas o más.** Lugar: §7, «La columna «Fallas» controla la Proposición G, el Lema T y el Corolario P». El control pide una de dos cosas: una forma de la lista, o una pareja partible en los dos órdenes. La segunda se decide con una búsqueda directa, sin formas. Una falla de G en un origen con pareja partible no se vería. El registro del autor da la medida, con cuatro letras de más. Con dos parejas, 31 542 800 de 67 917 340 grupos tienen una forma de la lista. Con tres, 4 177 142 de 28 622 158. Con cuatro, ninguno. En los demás grupos el control mira solo «partible». *Corrección:* decir eso en «Lectura». Mi control aplica los puentes de la prueba a cada continuación y comprueba (G1) a (G4). No halló fallas: ver abajo.

3. **Menor. El Lema de inserción ya está en las notas anteriores.** Lugar: §2 y Resumen. Es el Lema H de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2. La décima nota y la undécima lo citan: «Tiene continuación» sube al insertar una letra suelta de más. *Corrección:* citarlo y presentar §2 como una prueba por clases del mismo hecho. Lo nuevo es el Corolario E.

4. **Menor. §6 dice «Sus pruebas son las mismas», y faltan tres detalles.**
   - Con modo inicial II, $Y$ tiene una letra $y_0$ antes del primer segmento. Entonces $\Psi_0=-\mathbf 1_{y_0}$, no 0. El texto no lo dice.
   - La tabla de tipos de hueco no da el corte de $S$. En H es la letra del lugar $h$. En los demás tipos es la pareja alineada.
   - En la Bajada, «Las parejas de $S$ son cortes» pide un argumento. Un dato de un esquema puede tener una pareja dentro de un segmento. El Criterio arma una forma con ese dato. El Lema T daría una pareja partible. Un caso mínimo no la tiene.

   Con esos detalles no vi un obstáculo. Las cuentas de tamaños cierran: en los 18 esquemas, $Y$ tiene una letra más que $S$. *Corrección:* agregar los detalles, y poner «sin prueba escrita» junto a los dos enunciados. §6 dice que la nota no los usa, y §9 dice que no tienen prueba. Con eso el texto es honesto. Los lemas de tope sí son trabajo nuevo: §8 lo dice.

5. **Menor. La cifra 9 543 900 se lee mal en el Resumen.** Lugar: «todo origen con dos, tres o cuatro parejas [...]. Son 9 543 900 orígenes con cuatro letras de más». Esa cifra cuenta todos los orígenes: también los que tienen cero o una pareja, y los que no tienen continuación. Con dos parejas o más y con continuación son 4 923 196. *Corrección:* dar esa cifra.

6. **Menor. Puentes de largo cero.** Lugar: §4, prueba. Los lemas del puente piden $p_0<p$. Aquí puede ser $a_1=0$, $b_2=N$, $b_1=a_2$, $p=a_2$ o $p'=b_1$. Allí alcanza el modo de la punta. *Corrección:* repetir la frase de la duodécima nota: «Un puente de $x$ a $x$ no hace nada».

7. **Menor. «Son las formas 1 a 7» no respeta el orden de la lista.** Lugar: §5, $n=1$. En el orden escrito son las formas 1, 5, 4, 3, 6, 2 y 7. *Corrección:* escribir la correspondencia.

8. **Menor. La prueba de la lista es muy corta.** Lugar: §5, «Las ternas de la lista son las que cumplen las dos reglas». El resultado es correcto. *Corrección:* agregar la cuenta.
   - Con (c1): AI, y después H, AI o KP.
   - Con (c2): H, KP o AII, y después AII.
   - Con V y con K1: H, KP o AII, y después H, KP o AI. Son nueve cada uno.
   - Con W y con K3: solo AI y AII.

   Las parejas son los tipos distintos de H, más una con K1 o K3. Dan 1, 7, 13 y 5 ternas con cero, una, dos y tres parejas.

9. **Menor. «El esquema de $Y^*$» debe decir «el esquema de la forma».** Lugar: §5, «Esquema» y «Lista de esquemas». El esquema depende de la elección de tramos y modos. Es la causa del hallazgo 1. La Lista vale para toda elección.

## Qué rehíce a mano

- *§1.* Los lemas del puente sirven a todo lugar de $\partial S$ del trecho. No miran las parejas de $S$. El Lema de la pareja interior cambia un solo conjunto de $Y$: vale para cada pareja, en los dos órdenes. (F1) y (F2) usan solo que el lugar pide, o es una punta. El Lema de inversión no mira cuántas parejas hay.
- *Lema de inserción.* Miré $m_0=0$, $m_0=N$, un solo modo y una pareja vecina. Con $m_0=N$, el lugar $N$ pasa a pedir en $S^+$. Lo sirve $Y_N$ o $Y_{N+1}$, como dice la prueba. Con $m_0=0$ y modo I, el lugar 1 usa el prefijo $\{z\}$.
- *Corolario E.* Las letras quitadas vuelven entre bloques. Partir una pareja no borra esos lugares.
- *Puntas.* $h_1-1$ y $h_1$ no pueden faltar los dos en $\partial S$. Con $b_1=h_1+1$ y $a_2=h_2-2$ vale $h_2\ge h_1+3$.
- *Proposición G.* Cada trecho cae en letras sueltas. En (c3), el puente II llega al lugar $p'+1\le p$, y el puente I empieza en $p+1$. Ningún puente cambia un conjunto que usa otro tramo. En (c4), el puente I termina en $q$, y el puente II empieza en $q'+2$. Rehíce la división en casos.
- *Lema T y juntas.* Toda pareja tiene $j-1$ y $j+1$ en $\partial S$, y cada uno está en un tramo. Si los tramos son distintos, son vecinos. Hay a lo sumo tres pasos entre tramos.
- *Tablas y lista.* Rehíce los cortes de cada tipo, las 26 ternas y las órbitas de la inversión.
- *§8.* Las cuentas de KP, de K1 y de AI.W.AII son correctas. La tercera usa el Criterio de §6, que no tiene prueba escrita. En K1, el caso que falta es $x$ más pesada que las dos letras de $Q$.

## Qué comprobé por cómputo

Los programas y registros están en [revision_varias_parejas](revision_varias_parejas/).

**Definición literal.** `literal.py` usa pesos, el orden de Gale y todas las $Y$. Coincide con mi búsqueda por rangos en 5312 orígenes. Son todos los de cero y una letra de más, y muestras con dos y con tres.

**Lema de inserción.**

- *Conclusión.* Es completo con hasta cuatro letras de más: 350 120 460 inserciones con cuatro. Con cinco, 7 810 895 inserciones al azar. Ninguna falla.
- *Construcción de la prueba.* La apliqué a cada continuación. Es completo con hasta dos letras de más. Con tres, 1 de cada 20 orígenes. Con cuatro, 1 de cada 2000. Con cinco, una muestra. Ninguna falla.

**Proposición G y Lema T.** Implementé los puentes. Los apliqué a cada continuación. Comprobé los huecos, (G1) a (G4), los trechos disjuntos, el Lema T en los dos órdenes y la lista.

| Letras de más | Orígenes con continuación | Continuaciones | Fallas |
|---|---|---|---|
| 0 a 2, completo | 40 420 | 1 232 552 | 0 |
| 3, completo | 653 192 | 75 029 450 | 0 |
| 4, 1 de cada 9 | 1 046 836 | 471 232 048 | 0 |
| 5, al azar | 3000 | 8 811 415 | 0 |
| 6, al azar | 150 | 2 173 114 | 0 |

Los 18 esquemas con dos y con tres parejas aparecen como formas con toda pareja en una junta. No sobra ninguno en ese sentido.

**Esquemas con una pareja.** Comparé la lectura literal de la Proposición N₁ con los esquemas, origen por origen. Son todos los orígenes sin pareja partible, con hasta cuatro letras de más. Coinciden siempre. Con cuatro letras de más, las formas 1 a 7 dan 233 488, 233 488, 47 652, 47 652, 31 406, 31 406 y 8844.

**Dato central.** Orígenes con continuación y sin pareja partible:

| Letras de más | 0 parejas | 1 pareja | 2 parejas o más |
|---|---|---|---|
| 0 | 20 | 0 | 0 |
| 1 | 508 | 64 | 0 |
| 2 | 7756 | 1692 | 0 |
| 3 | 92 092 | 26 040 | 0 |
| 4 | 936 176 | 303 496 | 0 |
| 5 | — | — | 0, completo |
| 6 | — | — | 0, completo |

Los recorridos con cinco y con seis letras de más van más allá de la nota. Con cinco miré 75 337 500 orígenes con dos parejas o más. Con seis, 1 015 877 500. Es un dato de un solo programa. No es una prueba.

**Contraejemplo al Teorema P.** No lo hallé. Recorrí todos los orígenes con cuatro parejas o más, con cinco y con seis letras de más. Son 2 850 000 y 80 730 000. Recorrí también cinco parejas con siete letras de más: 135 000 000. Y seis parejas con ocho letras de más: 94 162 500. Sumé 10 000 000 de orígenes al azar con siete y con ocho. Todos tienen continuación y una pareja partible.

**Cuentas de §8.** Ninguna falla. Recorrido completo con una, dos y tres letras de más, y muestras mayores. En AI.W.AII, el caso en que fallan las dos hipótesis ocurre: 80 772 situaciones con tres letras de más. En todas, las dos parejas son partibles igual, con otra $Y$.

**Comparación con el autor.** La hice al final, contra `varias_parejas.log`. Coinciden los orígenes mirados, con continuación, con pareja partible y sin ella, para cada cantidad de parejas y hasta cuatro letras de más. Coinciden las siete cifras por esquema. No comparé las cantidades de grupos ni las máscaras una por una: cuentan otra cosa. Mi conteo por elección da las mismas frases de §7 solo con la convención del hallazgo 1. El programa del autor prefiere KP cuando valen los dos modos.

## Qué no cubrí

- La normalización completa con cuatro letras de más: miré 1 de cada 9 orígenes.
- El Criterio y la Bajada de §6 por cómputo. Los miré solo a mano.
- Los lemas de tope que faltan, y el camino por cómputo de §8.
- Una revisión completa de los programas del autor. Leí solo las líneas que eligen el esquema.
- El Teorema U₀, el Teorema U₁ y el Corolario U₀₁. La conclusión de §8 depende de ellos.
- Los orígenes con dos parejas o más y con siete letras de más o más, salvo los recorridos de arriba.
- El enunciado que falta en §8. Los datos no lo prueban. Este informe no afirma ningún caso general de la conjetura de Stanley.
