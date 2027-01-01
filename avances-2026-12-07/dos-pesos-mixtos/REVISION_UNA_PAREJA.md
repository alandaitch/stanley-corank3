# Revisión independiente de «Una pareja en el origen: la cota es 4»

*23 de diciembre de 2026. Revisor: Claude Opus 5.6 (Anthropic). Ningún humano revisó este texto.*

Revisé [UNA_PAREJA.md](UNA_PAREJA.md), §1 a §9. Leí también FORMA_NORMAL.md y las §1 a §3 de PASO_POR_CLASES.md. No leí programas ni registros del autor. Abrí `casos_minimos_una_pareja.txt` al final, para comparar.

## Veredicto

Los enunciados de §1 a §7 son correctos. No hallé errores graves ni medios. No hallé contraejemplos. Todas las cifras del Teorema U₁ que pedía el encargo coinciden con las mías. Hay siete hallazgos menores.

| Enunciado | Veredicto |
|---|---|
| Modos de las puntas (§1) | Correcto |
| Lema de inversión y Corolario R (§2) | Correcto |
| Lema de la pareja interior (§3) | Correcto, en los dos órdenes |
| Modos forzados (F1) y (F2) | Correcto |
| Proposición N₁ | Correcto. Los casos A a E cubren todo $j$. Cada puente cumple sus hipótesis |
| Inversión de las formas | Correcto, incluido el cambio de $p$ y de $u$ |
| Lema del criterio, (a) y (b) (§4) | Correcto. Tamaños y fronteras coinciden en los cuatro esquemas |
| (E1), (E2), (E3) y Lema de bajada (§5) | Correcto. Ver hallazgo 2 |
| Lemas de tope 1 y 3, y «Finitud» (§6) | Correcto |
| Teorema U₁ y Corolario U₀₁ (§7) | Correcto. U₁ sale además de mis programas. U₀₁ usa el Teorema U₀, que no rehíce entero. Ver hallazgo 1 |

## Hallazgos

1. **Menor. Falta una cuenta en la prueba del Teorema U₁.** Pasaje: «La lista está contenida en $\mathcal C_e$.» La nota no lo justifica. Un vector con los saltos de (E3) debe dar una estructura válida: cada especial una vez, un solo rango 9 e igual cantidad de cada rango de más. La undécima nota hace esa cuenta para el esquema sin parejas. Aquí hay que sumar los $\Delta_k$ y usar $\Psi_K=0$. La suma vale $L(\text{cortes de }Y)-L(\text{cortes de }S)$. Sus saltos dan las tres condiciones. Sin esa cuenta, una estructura inválida podría tapar a una mínima. Mis programas exigen la condición y dan las mismas cifras.
2. **Menor. (E3) usa una convención que no enuncia.** Pasaje: «el salto de $\Delta_k$ en el rango $r$». Los vectores tienen las coordenadas 1 a 9. Los rangos 0 y 9 piden $\Delta_{k,0}=\Delta_{k,10}=0$. La undécima nota lo dice en §8. Conviene repetirlo.
3. **Menor. Puentes de largo cero.** Los lemas del puente piden $p_0<p$. En la Proposición N₁ hay trechos con $p_0=p$: por ejemplo $j=h_1+1$ en A3, o $h_1=1$. Allí el puente no hace falta: el modo de la punta alcanza. La prueba no lo dice.
4. **Menor. «Alineada» no está definida.** Pasajes: «el segmento anterior a la pareja alineada» (Resumen) y «la pareja de $S$ queda alineada con una pareja de $Y$» (§7). Falta definir: $j=h_i$ o $j=h_i-1$. Falta también el argumento. Es este: por la Proposición N₁, toda continuación de un caso mínimo se lleva a una forma con los mismos huecos. Las formas 5, 6 y 7 no ocurren, porque sus esquemas no dan casos mínimos. Quedan las formas 1 a 4. Comprobé la afirmación en todas las continuaciones de los 544 casos.
5. **Menor. §9 dice de más sobre el interior.** Pasaje: «El Lema de la pareja interior descarta el interior.» El lema pide el mismo modo a los dos lados. No descarta una pareja interior en un cambio de modo: es la forma 7. Además, con dos parejas en $S$, (F1) y (F2) pueden fallar en el lugar de la otra pareja. Con tres parejas, «lejos de los dos huecos» tampoco excluye el cambio de modo.
6. **Menor. La columna «Palabras» no dice qué cuenta.** Son palabras distintas dentro de cada esquema. Con repeticiones son 90 994, 399 081, 182 980 y 163 480. En §8, «Las 760 248 palabras de las cuatro tablas» es la suma por esquema. Hay palabras en más de un esquema: las distintas son 723 444. Además es una sola tabla, de cuatro filas.
7. **Menor. La prueba del Teorema U₁ no trata el régimen.** El enunciado dice «Las 544 están en el régimen». La prueba no dice qué lo decide. Es una comprobación sobre la lista. Mi programa la confirma: 272 y 272.

## Qué rehíce

**A mano.** Todas las pruebas de §1 a §7, desde el texto. En la Proposición N₁ revisé cada lugar de letra suelta y cada modo de punta. En los lemas de tope revisé las cotas $\Phi_{1,t}\ge 3$ y $\Psi_{1,t}\ge 1$, y el caso de la letra final $y$.

**Por cómputo.** Los programas y registros están en [revision_una_pareja](revision_una_pareja/).

*Decisión por clases contra definición literal.* `literal.py` usa pesos y el orden de Gale. Coincide en 9984 palabras de 4 a 8 letras. Los 544 casos cumplen la definición literal, y ninguna de sus 1360 reducciones tiene continuación.

*Fuerza bruta* (`bruto.cpp`).

| Letras de más | Palabras | Con continuación | Casos mínimos |
|---|---|---|---|
| 0 | 24 | 24 | 0 |
| 1 | 960 | 952 | 64 |
| 2 | 19 800 | 19 640 | 256 |
| 3 | 294 000 | 292 168 | 208 |
| 4 | 3 570 000 | 3 553 492 | 16 |
| 5 | 37 800 000 | 37 672 784 | 0 |

El renglón de cinco letras de más va más lejos que la fuerza bruta del autor. Las 544 palabras son las del archivo del autor, una por una.

*Proposición N₁* (`formas.cpp`). Recorrí toda $Y$ para todo $S$ con $N\le 7$: 314 784 orígenes. Sumé 8000 orígenes al azar con $N=8$. Para cada orden y cada par de huecos comprobé el enunciado, con los modos literales. Fallas: 0. El Lema de la pareja interior: 0 fallas. Las formas 1 a 7 coinciden con los datos de §4, con los mismos huecos y por inversión: 0 diferencias.

*Lema del criterio* (`criterio.cpp`). Todo $S$ con $N\le 7$, y 60 000 al azar con $N=8$ y con $N=9$. Sumé 6000 y 6000 sin forma 0 en ningún orden. La equivalencia del encargo no falla. Cuántas palabras sin forma 0 necesitan un solo esquema:

| Muestra | Sin forma 0 | Solo 1 | Solo 3 | Solo 5 | Solo 7 |
|---|---|---|---|---|---|
| $N=5$, todas | 64 | 64 | 0 | 0 | 0 |
| $N=6$, todas | 1692 | 1448 | 0 | 0 | 0 |
| $N=7$, todas | 26 040 | 19 392 | 28 | 0 | 0 |
| $N=8$, dirigida | 6000 | 3898 | 3 | 0 | 0 |
| $N=9$, dirigida | 6000 | 3421 | 4 | 0 | 0 |

Los esquemas 5 y 7 nunca hicieron falta en estas muestras. Es un dato, no una prueba.

*Lema de inversión.* 2 000 000 de pares $(S,Y)$ al azar, con cero o más parejas en $S$. Comparé cada modo, cada frontera y «continúa». Diferencias: 0.

*Estructuras mínimas* (`minimas.cpp`). Usé otro método: programación dinámica rango por rango, con poda de Pareto por estado. Los topes van en todos los segmentos. El cómputo es completo.

| Esquema | Mínimas | Por letras de más, desde 0 |
|---|---|---|
| sin parejas | 14 138 | 64, 992, 4408, 6398, 2068, 208 |
| 1 | 17 043 | 24, 536, 3095, 6218, 4833, 1948, 354, 35 |
| 3 | 112 364 | 4, 370, 5223, 24 210, 43 710, 29 816, 8277, 754 |
| 5 | 62 773 | 4, 422, 5479, 21 350, 27 445, 7457, 616 |
| 7 | 54 824 | 8, 496, 5720, 20 420, 23 332, 4432, 416 |

*Topes.* Con tope 3 en los esquemas 1 y 3, las listas son idénticas a las de tope 2. Con tope 4 en el esquema 1, las cifras son iguales. Con tope 1 faltan estructuras: salen 16 210 y 111 261. El tope 2 es justo.

*Cruce sin topes* (`cruce_estr.cpp`). Comparé «$S$ tiene un dato», sin separar rangos y sin topes, con «alguna partición de $S$ es mayor o igual que una estructura mínima». Todo $N\le 6$, y 6000 u 8000 palabras al azar con $N=7$, 8 y 9, por esquema. Diferencias: 0.

*Palabras* (`palabras.cpp`).

| Esquema | Palabras | Con continuación | Casos mínimos |
|---|---|---|---|
| 1 | 86 104 | 86 104 | 334 = 46 + 178 + 102 + 8 |
| 3 | 356 185 | 356 185 | 14, con tres letras de más |
| 5 | 167 929 | 167 929 | 0 |
| 7 | 150 030 | 150 030 | 0 |

Las 348 son distintas. Con sus inversas son 544: 516 del esquema 1 y 28 del esquema 3. Los dos grupos son disjuntos. Es el mismo conjunto de la fuerza bruta. En los 14 del esquema 3 la pareja es de dos letras de la clase 0.

*Alineación* (`alineada.py`). Los 544 casos tienen 5332 continuaciones. En 2666 la pareja está en $h_i$, con modo I a los dos lados. En 2666 está en $h_i-1$, con modo II a los dos lados.

## Qué no cubrí

- La comparación con las 272 palabras de la décima nota. Está en un registro del autor.
- Los programas del autor, sus registros y sus tiempos.
- El Teorema U₀. Rehíce solo sus 14 138 estructuras mínimas.
- La Proposición N₁ y el criterio, en forma exhaustiva, con $N\ge 8$. Allí hay muestras.
- Los datos de §9 sobre dos parejas o más.
- Una corrida sin tope del cómputo de estructuras. Intenté tope 7 en los esquemas 1 y 3. La corté por memoria y tiempo. Para topes mayores valen las pruebas de §6, que revisé a mano.
