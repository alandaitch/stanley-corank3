# Notas del redactor

Nota: `tropical_arrangements.tex`. Fuente principal: `avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md`.
Fecha: 29 de noviembre de 2026. Autor de estas notas: el sistema de IA que redactó la nota.

## Pasos que no cierran del todo

1. **Paso 5 (colapso).** La fuente dice: "fuera de un disco grande D, el arreglo es un cono".
   Esa frase es imprecisa. Fuera de un disco, los rayos de igual dirección son paralelos. No concurren.
   La fuente afirma "R_b se retrae sobre R_b ∩ D" sin construir la retracción.
   Escribí el paso tal como está. Un revisor debe completar la retracción y el orden de los colapsos.
2. **Hecho 1.** La fuente usa sin prueba esta frase: "dos rectas tropicales sin esa coincidencia se cortan una vez, de forma transversal".
   Es un hecho estándar. La nota lo marca como "Argument of the source".
3. **Paso 3.** La fuente usa sin decirlo que una región es la intersección de sectores abiertos.
   El hecho vale: cada sector es convexo, así que la intersección es conexa.
   Con eso la clausura queda definida por desigualdades `q_a − q_b ≤ const`. No agregué esta frase al texto.
4. **Paso 8.** La fuente usa sin cita dos hechos estándar.
   Hecho A: los multigrados de `Tor_3` son los exponentes del zócalo más `(1,1,1)`.
   Hecho B: la resolución mínima sale de la celular por cancelaciones.
   Agregué una cita general a Miller y Sturmfels para el hecho A, sin número de resultado.

## Citas sin verificar

5. Teorema de Develin y Sturmfels (contractibilidad): lo cité sin número de teorema. No verifiqué la ubicación exacta.
6. Criterio de Bayer y Sturmfels: la fuente cita "Miller y Sturmfels, Proposición 4.5". Conservé el número. No lo verifiqué contra el libro.
7. Los datos bibliográficos no tienen control humano. La nota lo declara.

## Decisiones de redacción

8. **Lema del numerador.** `paper/simple_dual.tex` no trae la fórmula con pesos como lema.
   Tomé la fórmula de `WEIGHTED_RESULTS.md`, sección 0, y la cité como "see the repository".
   Esa fuente deja la constante `D` sin fórmula. La nota la fija con la anulación en `y = 1`.
   Coincide con la fórmula de `avances-2026-11-29/general/RESULTADO.md`, sección 1.
9. **Hipótesis de la fuente.** La fuente supone "no hay un bloque con todos los puntos".
   Esa hipótesis es automática: los bloques tienen a lo sumo 3 puntos y `m ≥ 4`. La nota lo dice así.
10. **Observación de colinealidad.** La fuente afirma sin prueba que `N_A` es la colinealidad tropical de los ápices.
    Agregué un argumento de dos líneas (Remark 2.2). Un revisor debe controlarlo.
11. **Corolario.** La fuente dice "toda matroide cuyo dual se simplifica a un `N_A`".
    La nota supone el dual sin lazos. Remite al repositorio para quitar lazos.
12. **Sección 6.** La fuente deduce: "en esa clase, la Conjetura T vale para todo orden si vale el Enunciado 5.1".
    No incluí esa deducción. Las copias repetidas de un punto no son "agregar una recta". No la controlé.
13. **Revisión de la sección 6.** El informe `revision/continuacion/general-29/INFORME.md` revisó una versión congelada.
    Su numeración difiere en la sección 5. Los veredictos de los Teoremas 2.1 y 2.3, el Lema 4.1 y la Proposición 4.2 coinciden por nombre.
14. **Procedencia.** No sé qué modelo escribió cada parte. La nota dice "Claude instances".
15. **Figura del ejemplo.** La figura TikZ usa los ápices del programa. Las rectas se dibujaron a mano en TikZ, sin salida del programa.
    Todos los números del ejemplo salen de `salida_ejemplo.txt`.
