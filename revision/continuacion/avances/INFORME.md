# Revisión adversaria: avances del 28 de noviembre

## (a) Errores o huecos reales

No hallé errores graves ni contraejemplos.

Huecos menores:

- **D6, prueba, «G₁ = ℓ*∩U».** Puede ser vacío si ℓ* tiene solo dobles. Ocurrió 189 veces en PG(2,2). Arreglo: designá el grupo más pesado en ese caso.
- **D6.** «Luego con el orden de U» debe decir «orden de las rectas de masa ≥ 6 con dobles».
- **Proposición 2.** Falta b_w = 0 para w > g. Se deduce de la identidad de área.
- **Lema 4.** Usa T sin definirlo: T = H_P − (1−y)H_Q.
- **Sección 4.4.** `td_latino` usa solo el cuadrado cíclico.
- **Teorema U.** Con t ≤ 1 depende del teorema A y de `UNA_CLASE_DOBLE`. Esta figura «probado» en `revision/continuacion/dobles`.

## (b) Pasos mal justificados

- Teorema I: «alcanza con el más pesado» no tiene prueba escrita. La completé: si G sirve y H ≠ G pesa más, H cumple (b) y (c).
- Sección 3: la frase sobre «distancias de los anchos» es confusa. La equivalencia con b_w sale por diferencias de (M).
- Lema 7.1: «realiza» cubre solo la función de Hilbert, no el anidamiento.
- No revisé la base 4 (C6) ni la sección 5 del grupo 1.

## (c) Qué verifiqué

A mano: todas las pruebas.

Por código propio (h por definición, verificador de cierre, pureza y Hilbert):

- Lema 3: 7.686 matrices.
- Teorema 3: 70 TD reales. AG(2,q) con q ≤ 11, incluidos 4, 8 y 9. PG(2,q) completo (g = t−1). 24 cuadrados latinos, 17 no cíclicos. Pesos 1, 2, 3, 5 y 12. 700 ideales, 0 fallas.
- Todas las soluciones del sistema en casos chicos: 28 ideales. Lema 4: 36 estiramientos.
- Composición distinta por fila de torre: 120 fallas en 240.
- Grupo 2: PG(2,2) completo; PG(2,3) completo hasta 6 clases, más 20.000 al azar; 6.000 instancias en PG(2,5) y PG(2,7), hasta 28 clases. Unos 416.000 ideales propios y 24.000 del material. 0 fallas. Las condiciones (a), (b) y (c) valieron siempre.
- Teorema I con pesos 1–5 y las bases 1, 2 y 3: 18.724 ideales, 0 fallas.
- Lema 7.1: identidad en 3.000 pilas al azar; 724 perfiles sin vectores h distintos; 209 pilas reales.
- Hipótesis rotas (rectas pesadas, dos unidades en D, arranque de D6): la sección no cabe en la mayoría. Las hipótesis son necesarias para la receta.

## (d) Veredicto

- Teorema 3 y lemas 0–4: probado.
- Teorema I: probado.
- Teorema U: probado (t ≤ 1 por resultados externos revisados).
- Teorema D: probado.
- Teorema D6: probado salvo detalles (G₁ vacío).
- Lema 7.1: probado.
