# Revisión adversaria del Teorema A

Texto: `continuacion-2026-11-27/informe.md`, líneas 1–345. Fecha: 28 de noviembre de 2026.

## (a) Errores o huecos reales

No encontré errores. No encontré huecos reales. No hallé contraejemplos.
Los Lemas 1 a 3, la Proposición 4 y la sección 4 son correctos.
(1) vale para rectas disjuntas de `L_0` y para `i = J`.
Una salida carga cada reserva a lo sumo una vez.

## (b) Pasos correctos que piden una frase más

1. Líneas 220–223. La cadena `c+(i+1)C(c,2) ≤ R_i−k` supone `c ≥ 1`. Con `c = 0` puede ser falsa. Ejemplo: `K=12`, `k=33`, nivel 3, ronda 1: `R_3−k = −9`. La conclusión vale igual. Frase: "Si c = 0 no hay nada que probar."
2. Líneas 160 y 166–167. Usan el orden de consumo sin justificarlo. Frase: "El retiro regular quita las filas libres más largas."
3. Líneas 172 y 194. Frase: "Cada nivel saliente mayor que uno retira a lo sumo una fila. Luego z′ ≤ J − p′."
4. Líneas 182–195. Conviene enunciar el invariante. Frase: "En cada inicio de ronda, cargos(ℓ) + min(g_ℓ, p) ≤ J − ℓ." Acá `g_ℓ` cuenta las filas libres mayores que la reserva ℓ.
5. Línea 216. Frase: "En una ronda contada vale f_p < k."
6. Línea 305. "Su polinomio" es ambiguo. Frase: "H_Q es el polinomio h de Q*."

## (c) Verificación

A mano: leí cada línea. Rehice la identidad de área, (1), (2), (3) y (4). Rehice los cargos, el Lema 3, el intercambio, los cortes y los polinomios.

Por código propio: dos motores de D′, Python y C++. Sus cadenas coinciden en 7.579.275 datos.

- Motor Python, área ≤ 200: 7.579.275 datos. Chequea 33 afirmaciones de las pruebas en cada ronda. Violaciones: 0.
- El invariante del punto 4 se evaluó 222 millones de veces. Se alcanza con igualdad.
- Motor C++, área ≤ 300: 194.856.511 datos. Con (1) y (2): 18.132.817. D′ termina bien en todos.
- Con (2) sola: 144.822.909 datos. D′ también termina bien.
- Sin (2): D′ se queda sin `f_p` en 463.173 datos. El chequeo no es vacío.
- Datos de borde hasta `n = 388`: 240.000. Contraejemplos: 0.
- Necesidades arbitrarias, no de rectas: 179.936 vectores. El Lema 2 vale igual. Su cota se alcanza con igualdad.
- Espacios reales: 209.103. Incluye los 5.739 espacios de 3 a 10 puntos. (1) y (2) valen en todos. D′ termina bien en todos.
- Ideal Γ: 360.404 ideales, 724 millones de monomios. Cierre, pureza y cantidades por grado: correctos.
- Vector h por definición: 64.723 espacios. Incluye todos los de hasta 10 puntos.
- La sección 4 pasa también con cadenas de D original.
- Lema 3: su conclusión no falló nunca. Tampoco falló sin (1), en 10,8 millones de datos sin área. No pude mostrar que (1) haga falta.
- Siete mutaciones del algoritmo y de la construcción: todas detectadas.
- Comparación final con el código del autor: 40.689 casos, cadenas idénticas.
