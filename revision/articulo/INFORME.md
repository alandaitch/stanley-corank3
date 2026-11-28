# Revisión adversaria de `paper/simple_dual.tex`

Fecha: 28 de noviembre de 2026. Revisor: instancia de Claude. Ningún humano revisó este informe.

## Veredicto

No hallé errores matemáticos.
No hallé huecos en las pruebas de las secciones 2 a 5.
El texto transcribe fielmente las secciones 1 a 4 de `continuacion-2026-11-27/informe.md`.
Las seis aclaraciones de `revision/continuacion/teoremaA/INFORME.md` están incluidas.
Corregí la procedencia, la bibliografía y el nivel de revisión de las secciones 6 y 7.
El PDF compila sin errores con `tectonic`. Tiene 12 páginas.

## Lectura a mano

Rehice cada paso de estas partes:

- Lema 1: cotas de J, identidad de área, (1), (2), de Bruijn–Erdős y el promedio.
- Algoritmo D′: ofertas, prefijo, pagos y Observación de ofertas.
- Lema 2: identidad (3), desperdicio regular de D′ y de D, términos u₀−u₁, cargos regulares y de salida.
- Lema 2: ronda hipotética, fórmula (4), cota por reserva, suma final y contradicción.
- Lema 3: diferencia β_{i−1}−c, cota de rondas contadas y conclusión c < β_i.
- Proposición 4: restos debajo de las ofertas, intercambio voraz, (C1), (C2), (C3) y terminación.
- Teorema 5: ladrillos, al menos dos partes, paso entre pisos, cortes, escaleras, pureza.
- Teorema 5: Z_N, H_Q como polinomio h de Q*, identidad de franjas, t_c y comparación final.
- Sección 7 (a): la escala común H_{N[b]}(y) = [b]_y³ H_N(y^b). La prueba de la sección 6.1 del informe es correcta.

Las seis aclaraciones pedidas aparecen en las líneas 212, 176–178, 187, 189–191, 214 y 270 del texto original.

## Lista de observaciones

| N.º | Gravedad | Línea (versión nueva) | Observación | Estado |
|---|---|---|---|---|
| 1 | Procedencia | 48, 50 | La segunda fase figuraba como "Another AI system". El README y CITATION.cff registran Codex (OpenAI). | Corregido: "Codex, an AI system developed by OpenAI,". Borré la frase sobre el sistema desconocido. Pedido del coordinador. |
| 2 | Cita dudosa | 57–62 | "Klee and Samper ... settled rank 4 with computer assistance". El resumen de arXiv no menciona computadora. | Corregido: refuerzo de la conjetura, rango hasta cuatro y reducción a 2d elementos. |
| 3 | Cita dudosa | 57–62 | "Constantinescu and Varbaro treated ... uniform simplification". No figura en su resumen. La observación sobre simplificación uniforme es de DKK, final de su sección 3. | Corregido: CV con tipo de Cohen–Macaulay hasta tres. La observación uniforme pasa a DKK. |
| 4 | Cita incompleta | 57–62 | Faltaba citar a Stanley (1977). Faltaban casos conocidos. | Corregido: agregué Stanley, cográficas (Merino), lattice path, cotransversales, internamente perfectas y positroides. |
| 5 | Antecedente | 57–62 | CKV, Teorema 2.18, cubre el dual con a lo sumo cinco clases paralelas en corrango tres. | Corregido: lo cito en la introducción. |
| 6 | Alcance | 68 | El texto no decía qué subcasos del Teorema Principal ya eran conocidos. | Corregido: sin tres puntos alineados (DKK), hasta nueve elementos (DKK), rango hasta cuatro (KS). No cambia el enunciado. |
| 7 | Referencia interna | 73 | "These sections follow Sections 1–5" era ambiguo. | Corregido: secciones 2 a 6 del artículo. |
| 8 | Paso breve | 220 | "this forces c < β_i" no daba la cuenta. | Corregido: agregué la desigualdad β_i + 3C(β_i,2) > C(β_i,2). |
| 9 | Nivel de revisión | 318–321 | La sección del Teorema B no decía que ningún humano lo revisó. Omitía las seis notas de su revisión. | Corregido: párrafo "Level of review". |
| 10 | Nivel de revisión | 340–351 | La sección de pesos daba un veredicto común para (a)–(e). | Corregido: veredicto por afirmación, tomado de los informes de `revision/continuacion/`. |
| 11 | Bibliografía | 362–392 | Faltaban revistas, páginas y nombres en CKV, DKK, HSZ, KS, MNRV y de Bruijn–Erdős. CV y Oh no decían "preprint". | Corregido con los datos de `revision/novedad/INFORME.md` y arXiv. |
| 12 | Procedencia | 50 | El texto no mencionaba esta revisión. | Corregido: una frase y un ítem en la sección 8. |
| 13 | Cosmético | 54 | Un `Overfull \vbox` de 1,8 pt en la primera página. | Pendiente. No afecta el contenido. |

No hallé errores de transcripción, índices corridos ni hipótesis faltantes en las fórmulas.

## Citas

Confirmé en arXiv: CKV (con revista), CV (sin revista), DKK, KS, Dall (con revista), He–Lai–Oh y Oh 2026.
En DKK confirmé tres frases: el contraejemplo mínimo, la simplificación uniforme y la obstrucción de Fano.
Tomé de `revision/novedad/INFORME.md` estos datos: revistas de DKK, HSZ, KS, MNRV, He–Lai–Oh; Merino 2001; Schweig; Oh 2013; Stanley 1977; páginas de de Bruijn–Erdős.
No confirmé en la fuente original: KS (revista, solo por la lista de Oh), Merino 2001, Schweig y Oh 2013 (revista).
No cité a Chari (1997): el informe de novedad no da su título.
Singer y Stanton–Kalbfleisch solo figuran en `paper/paper.tex`. No toqué ese archivo. Su corrección queda pendiente.

## Programas de control

Todos están en esta carpeta. No importan código del repositorio.

- `control.py reales SEMILLA N`: espacios lineales reales. Familias: PG(2,q) y AG(2,q) con q = 2, 3, 5, 7, planos con puntos borrados, casi haces, espacios uniformes, rectas en posición general, dos rectas largas disjuntas o secantes. Agrega N espacios al azar. Prueba hasta cuatro rectas máximas como L₀ (empates).
- `control.py numerico AREAMAX`: todo dato numérico (K, k, rectas) con área acotada. Prueba D′ con (1) y (2).
- `escala.py`: afirmación (a), contra fuerza bruta.
- `mutaciones.py`: seis mutaciones del algoritmo y de la construcción.

Chequeos de `control.py` en cada ronda:

- Lema 1 completo, incluida la cota (K−a)(J+2−a)+1 y de Bruijn–Erdős.
- Identidad (3), Σ(u₀−u₁) ≤ ⌊k/2⌋, existencia de f_p, u_i ≤ f_i y diferencias en {0,1}.
- Invariante sumado: (W − Σ(u₀−u₁)) + Σ_ℓ min(g_ℓ, p) ≤ Σ_{ℓ≤z}(J−ℓ), con z ≤ J−p.
- Lema 3, y ν_j < u_j en cada salida positiva.
- Cadenas: (C1), (C2) y (C3).
- Algoritmo D original: termina y sus cadenas son válidas.
- Sección 5 con orden de ladrillos al azar: al menos dos partes, regla de cortes, anidamiento, identidad de franjas, t_c, cierre, pureza y función de Hilbert.
- Vector h por la fórmula de Z_N. Para n ≤ 13 también por fuerza bruta sobre los generadores.

Resultados (`corrida.log`, `escala.log`, `mutaciones.log`):

- Espacios reales, cuatro semillas: 8.970 pares (espacio, L₀). J va de 0 a 9.
- Violaciones: 0. D original falló 0 veces.
- Ideales completos: 8.970 de D′ y 8.135 de D original. Total: 47.972.679 monomios. Todos correctos.
- Fuerza bruta del vector h: 1.971 casos. Coincide siempre.
- El invariante se alcanzó con igualdad 1.135 veces.
- Numérico, área ≤ 130: 377.011 datos. Con (1) y (2): 91.523. D′ pasó todos los chequeos.
- Sin hipótesis, D′ falló en 808 datos. El chequeo no es vacío.
- Área ≤ 60: 5.916 datos, 2.600 con hipótesis y 3 fallas. Coincide con `logs/virtual_dprima_chico.log`.
- Escala común: 30 casos con b = 1, 2, 3. Coincide con fuerza bruta.
- Mutaciones: 5 de 6 detectadas. No se detecta "nivel uno con una sola fila". La salida doble del nivel uno solo ocurre en la última ronda, como dice el texto.

También confirmé la cifra 194.948 del texto. Es la suma de `logs/virtual_dprima_completo_*.log`.
Las cifras de la sección "Status" coinciden con `revision/continuacion/teoremaA/INFORME.md`.
Las cifras de la sección 6 coinciden con `revision/continuacion/teoremaB/INFORME.md`.

Reproducción: `python3 control.py reales 1 1500`, `python3 control.py numerico 130`, `python3 escala.py`, `python3 mutaciones.py`.

## Pendiente

- Revisión humana de todo el artículo.
- `Overfull \vbox` de 1,8 pt (cosmético).
- Corregir las citas de Singer y Stanton–Kalbfleisch en `paper/paper.tex`.
- Confirmar en la revista los datos de KS, Merino 2001, Schweig y Oh 2013.
- No revisé las pruebas de las afirmaciones (b)–(e) de la sección 7. Solo copié los veredictos.
