# Informe de novedad: conjetura de Stanley, corrango 3

Fecha de la búsqueda: 28 de noviembre de 2026.
Resultado a contrastar: toda matroide de corrango 3 con dual simple tiene un h-vector que es una O-sucesión pura. También los resultados parciales con clases paralelas en el dual.

## 1. Conclusión

- No encontré antecedentes que prueben el corrango 3, ni total ni con dual simple.
- No encontré ningún trabajo que lo refute.
- No encontré ningún contraejemplo a la conjetura general.
- Esto no prueba novedad. La búsqueda tiene límites (ver sección 7).
- Hay antecedentes parciales que cubren subcasos. Ver sección 3.
- Un tercero sí publicó con ayuda de IA sobre esta conjetura (Oh, 2026). No toca el corrango 3. Ver sección 6.

## 2. Respuesta a la tarea 2

**¿Hay un trabajo que pruebe el corrango 3?** No encontré ninguno.

Evidencia directa:
- De Loera, Kemper y Klee (2012) prueban el corrango 2. Escriben que sus técnicas no sirven para el corrango 3, por la matroide de Fano.
- Los mismos autores muestran que un contraejemplo tiene al menos 10 elementos, rango al menos 4 y corrango al menos 3. El corrango 3 queda abierto.
- Oh (arXiv 2609.17446, septiembre de 2026) lista los casos conocidos. No nombra el corrango 3. Sus casos nuevos son corrango 2, rango hasta 4 y uniformes. Su sección 7 no plantea el corrango 3.
- Ni Corry et al. (2025) ni Dochtermann et al. (2026) tratan el corrango 3 como clase.

**¿Hay un trabajo que lo refute?** No encontré ninguno.

**Resultados parciales (subcasos del corrango 3):**
- Rango hasta 4: Hà–Stokes–Zanello y Klee–Samper cubren las matroides de corrango 3 con rango 3 o 4 (hasta 7 elementos).
- Hasta 9 elementos: De Loera–Kemper–Klee verifican por computadora. Esto cubre corrango 3 con rango hasta 6.
- Reducción de Klee–Samper: basta probar las matroides de rango d con a lo sumo 2d elementos. El corrango 3 con rango d ≥ 3 entra en esa franja.
- Dual con a lo sumo 5 clases paralelas (rango 3 + 2): Constantinescu–Kahle–Varbaro, Teorema 2.18. Verifiqué el enunciado en el texto: "rank d matroid with at most d+2 parallel classes". Cubre el corrango 3 cuando el dual tiene a lo sumo 5 clases paralelas.
- Dual con simplificación uniforme (en rango 3, sin tres puntos alineados): De Loera–Kemper–Klee, observación al final de la sección 3, y Constantinescu–Varbaro. Verifiqué la observación de DKK: "any matroid whose simplification is a uniform matroid". Ver la nota de la sección 5.
- Tipo de Cohen–Macaulay hasta 5 (h_d ≤ 5): Constantinescu–Varbaro (hasta 3) y Constantinescu–Kahle–Varbaro (hasta 5).
- Cográficas: Merino (1997, 2001) y Chari (1997). El dual simple de rango 3 y gráfico es K4 o subgrafo de K4. Es un caso mínimo.
- Paving: Merino–Noble–Ramírez-Ibáñez–Villarroel-Flores. Esta clase se cruza con el corrango 3 solo en parte.
- Duales de PG(2,q) (grafo de Singer): lo afirma el paper del repositorio. No lo encontré en la literatura.

El resultado general del repositorio (dual simple de rango 3 arbitrario, con rango alto) no figura en ninguna fuente que leí.

## 3. Casos conocidos de la conjetura, con referencia

Marqué con (*) los más cercanos al corrango 3.

| Caso | Referencia |
|---|---|
| Conjetura original | R. Stanley, *Cohen-Macaulay complexes*, Higher Combinatorics (Aigner, ed.), Reidel, 1977, pp. 51-62. |
| Dimensión 1 | E. Stokes, arXiv:0903.3569 (*The h-vectors of 1-dimensional matroid complexes and a conjecture of Stanley*). |
| Cográficas | C. Merino, *The chip firing game and matroid complexes*, DMTCS Proc. AA (2001), 245-256. También Chari 1997 (Trans. AMS 349, 3925-3943). |
| Caminos de red (lattice path) | J. Schweig, *On the h-vector of a lattice path matroid*, Electron. J. Combin. 17(1) (2010), Note 3. |
| Cotransversales | S. Oh, *Generalized permutohedra, h-vectors of cotransversal matroids and pure O-sequences*, arXiv:1005.5586; Electron. J. Combin. 20(3) (2013), P14 (según la lista de Oh 2026). |
| Paving | Merino–Noble–Ramírez-Ibáñez–Villarroel-Flores, Eur. J. Combin. 33(8) (2012), 1787-1799. arXiv:1008.2031. |
| Rango 3 | Hà–Stokes–Zanello, Ann. Comb. 17(3) (2013), 495-508. arXiv:1006.0325. |
| (*) Rango 3, corrango 2, hasta 9 elementos | De Loera–Kemper–Klee, Electron. J. Combin. 19(1) (2012), P14. arXiv:1106.2576. |
| (*) Rango 4 y reducción a 2d elementos | Klee–Samper, Adv. Appl. Math. 67 (2015), 1-19 (según Oh 2026). arXiv:1406.1951. |
| (*) Truncaciones; dual con rango+2 clases paralelas; tipo ≤ 5 | Constantinescu–Kahle–Varbaro, Bull. London Math. Soc. 46(5) (2014), 924-942. arXiv:1212.3426. |
| (*) Tipo ≤ 3; matroides extremales por clase | Constantinescu–Varbaro, arXiv:1212.3226 (2012). No encontré revista. |
| Internamente perfectas | A. Dall, Electron. J. Combin. 24(2) (2017), P2.35. arXiv:1510.04532. |
| Grafos con cono | W. Kook, Eur. J. Combin. 33(4) (2012), 505-509 (según Oh 2026). |
| Grafos con doble cono | Cranford–Dochtermann–Haithcock–Marsh–Oh–Truman, Electron. J. Combin. 28(4) (2021), P4.31. arXiv:2005.09138. |
| Grafos con triple cono | David–Lai–Oh–Wu, arXiv:2109.01233 (2021). |
| Positroides | He–Lai–Oh, Eur. J. Combin. 110 (2023), 103684. arXiv:2112.05243. |
| Matroides con sistema de ciclos (grafos con cono, K3,3-free) | Corry–Dochtermann–McClain–Perkinson–Yi, arXiv:2509.11460 (2025). |
| Las matroides con sistema de ciclos son regulares | Dochtermann–Huang–Mawhinney–Oh–Xu, arXiv:2609.13361 (2026). |
| (*) Corrango 2, rango ≤ 4, uniformes, Wagner, Petersen | S. Oh, arXiv:2609.17446 (2026), v2. Sin revista. |

Los datos de Kook, Klee–Samper, Cotransversales (revista), Schweig y Merino vienen de la lista de referencias de Oh (2026). No los abrí en la fuente original.

Contexto: la log-concavidad de los h-vectores (Huh 2015; Berget–Spink–Tseng 2023) no implica la conjetura.

## 4. Revisión de la bibliografía

Fuente: `paper/simple_dual.tex` (8 citas) y `paper/paper.tex` (10 citas). Las 8 de simple_dual.tex están en paper.tex.

| Clave | Estado | Detalle |
|---|---|---|
| CKV | Correcta, incompleta | Autores, título y arXiv confirmados. Falta la revista: Bull. London Math. Soc. 46 (2014), 924-942. |
| CV | Correcta | Autores, título y arXiv confirmados. No encontré versión publicada. |
| dBE | Incompleta | Falta el rango de páginas: 421-423. Confirmado en fuentes secundarias (Indag. Math. 10, 1948). El mismo artículo figura como Proc. KNAW 51, 1277-1279. |
| DKK | Correcta, incompleta | Falta la revista: Electron. J. Combin. 19(1) (2012), P14. |
| HSZ | Correcta, incompleta | Falta la revista: Ann. Comb. 17(3) (2013), 495-508. |
| KS | Incompleta | Falta la revista: Adv. Appl. Math. 67 (2015), 1-19. Solo lo confirma la lista de Oh. No lo confirmé en la revista. |
| MNRV | Correcta, incompleta | El cuarto autor es "Rafael Villarroel" en arXiv y "Villarroel-Flores" en la revista. Falta la revista: Eur. J. Combin. 33(8) (2012), 1787-1799. |
| Oh | Confirmada | arXiv:2609.17446 existe (v1 15/9/2026, v2 19/9/2026). Autor: SuHo Oh. Es un preprint sin revista. Debe citarse como preprint. |
| Singer (solo paper.tex) | Confirmada | Trans. AMS 43 (1938), 377-385. Faltan las páginas. DOI 10.1090/S0002-9947-1938-1501951-4. |
| SK (solo paper.tex) | No confirmada | Confirmé que el artículo existe y las páginas 451-462. Las fuentes dan 1972. El paper dice 1970. Verificar contra el volumen. |

Descripciones del texto que no pude confirmar del todo:
- "Klee y Samper ... rango 4 con asistencia de computadora". El resumen de KS no menciona la computadora. Es plausible: la reducción lleva a hasta 8 elementos, que DKK ya verificó. Confirmar en el texto.
- "Constantinescu y Varbaro trataron matroides cuyo dual tiene simplificación uniforme, con multiplicidades arbitrarias". El resumen de CV habla de clases con matroides extremales (h-vector mínimo y máximo) y de tipo ≤ 3. No hay un teorema con ese enunciado en lo que leí. Releer CV, Secciones 3 y 4.
- "Oh ... corrango 2, rango ≤ 4 y uniformes". Correcto según el resumen. Oh también cubre grafos con cono, doble cono y triple cono, y los grafos de Wagner y Petersen.

Falta de citas (omisiones que un revisor notaría):
- Merino 1997/2001 y Chari 1997 (cográficas).
- Schweig (caminos de red), Oh 2013 (cotransversales), Dall (internamente perfectas).
- He–Lai–Oh (positroides).
- Corry et al. 2025 (sistemas de ciclos).
- Stanley 1977 (la conjetura original).

## 5. Nota sobre el solapamiento con los casos del repositorio

- El enunciado de DKK sobre la simplificación uniforme es para M* con M de simplificación uniforme. Para corrango 3 con dual simple de rango 3, la simplificación uniforme significa U(3,n). Eso es "sin tres puntos alineados". El paper del repositorio debe aclarar qué parte de sus casos ya estaba cubierta.
- El teorema 2.18 de CKV cubre el dual con a lo sumo 5 clases paralelas. Es un resultado parcial para clases paralelas. El paper debe distinguir lo propio de lo conocido.
- Para anunciar, citar estos tres resultados como antecedentes y declarar qué agrega el trabajo.

## 6. Anuncios de resultados de IA

- **Oh, arXiv:2609.17446 (septiembre de 2026).** Contiene la sección "Use of AI tools". Declara el uso de Claude (modelos Fable 5 y Opus 4.8) y de ChatGPT (GPT-5.6 Sol). La IA formalizó definiciones, halló la caracterización por algoritmo de quemado y enunció los teoremas de rango ≤ 3 y uniformes. El autor humano escribió las pruebas y asume la responsabilidad. No trata el corrango 3.
- **Repositorio del propio proyecto.** El buscador devolvió el repositorio de GitHub del proyecto, indexado públicamente. Lo describe como "not verified by humans". No es un antecedente independiente. Revisar si el repositorio ya hace público el resultado antes de decir "primero".
- No encontré noticias, blogs ni preprints de terceros que anuncien una prueba de la conjetura de Stanley hecha por IA.
- Las búsquedas web no cubren X, Mathstodon, listas privadas ni charlas.

## 7. Dónde busqué y límites

Búsquedas web (WebSearch) con estos temas:
- Stanley conjecture matroid h-vector pure O-sequence, con "corank 3", "small corank", "nullity".
- Rango 3, rango 4, cográficas, paving, lattice path, cotransversales, internamente perfectas, positroides.
- "h-vectors of small matroid complexes".
- Resultados de IA sobre la conjetura.
- Matroides con dual de rango 3 simple.

Páginas leídas: arXiv (resúmenes de 1006.0325, 1008.2031, 1005.5586, 1106.2576, 1212.3226, 1212.3426, 1406.1951, 1510.04532, 2112.05243, 2509.11460, 2609.13361, 2609.17446), y los textos completos de 1106.2576, 1212.3226, 1212.3426 y 2609.17446.

Límites:
- No accedí a MathSciNet, zbMATH ni Google Scholar con búsqueda directa. El buscador es solo para EE. UU. y no indexa todo.
- No busqué "nullity" y "co-rank" en todas las variantes lingüísticas, ni en otros idiomas.
- No revisé listas de correo, tesis ni actas de congresos.
- Una prueba nueva de septiembre a noviembre de 2026 puede no estar indexada.
- Pasos sugeridos antes de anunciar: buscar a mano en zbMATH y MathSciNet "Stanley conjecture matroid"; ver las citas de Oh 2026 y de Corry et al.; escribir a especialistas (Dochtermann, Oh, Klee).

Redacción sugerida: "No encontré antecedentes de una prueba del corrango 3 con dual simple. Hay casos parciales conocidos: rango ≤ 4, hasta 9 elementos, dual con a lo sumo 5 clases paralelas, y dual con simplificación uniforme."
