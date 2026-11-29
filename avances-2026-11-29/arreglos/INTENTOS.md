# Intentos y vías descartadas (agente "arreglos", 29 de noviembre de 2026)

Autor: un sistema de IA. Ningún humano revisó este texto. Las horas son UTC.

1. **Convexidad tropical para el complejo acotado (descartado, luego innecesario).**
   Los conjuntos `{s ≤ b}` son max-convexos. El complejo acotado es la cápsula min-convexa de los ápices.
   La intersección de un max-convexo con un min-convexo no es convexa en ningún sentido obvio.
   Lo reemplacé por el Lema 3: fibras verticales de seis conjuntos monótonos. El coordinador resolvió lo mismo con un colapso (su Paso 5, versión 2).

2. **Primera corrida de `verificar.py` (cortada).** Con 8 rectas y pesos hasta 5 tardaba más de 3 minutos. La maté.
   Rehice la corrida con 7 rectas y pesos hasta 3: 4.500 casos, 0 fallas.

3. **`M(K_4)` con tres clases de rectas ordinarias (falso).** Con 2 horizontales, 2 verticales y 2 diagonales no salen 4 puntos triples.
   Las diferencias `x_j − y_i` de una grilla 2×2 no toman dos valores dos veces cada uno.
   `M(K_4)` sí se realiza en PG con otro patrón: ápices `(0,0),(6,2),(1,4),(2,6),(3,1),(4,5)`.

4. **Recocido dirigido en PG (insuficiente).** `buscar.py` no halló las geometrías 30, 41 y 42 de 8 puntos en 40 a 50 segundos cada una.
   El censo por programas lineales (`censo_pg.py`) las halló en menos de 5 segundos. El recocido no sirve como prueba de no realizabilidad.

5. **Primer muestreo de puntos genéricos en `censo_pg.py` (falla corregida).** Los vértices con objetivo positivo caían todos sobre la cota 0.
   Las combinaciones tenían coordenadas repetidas. Lo corregí con objetivos de signo al azar y caja de lado 40.

6. **`universal.py` sobre no-Fano (cortado).** 3.006 certificados unitarios; corte a los 170 segundos sin respuesta.
   Lo reemplacé por la Proposición NF (prueba a mano) y por `obstruccion.py` (conteo de coloreos).

7. **Bosques de ternas por inducción, agregando una recta (abandonado).** Al agregar la recta `r` por el cruce `v_{pq}`,
   un cruce viejo sobre la semirrecta `v − t e_j` daría un punto triple no deseado. Hace falta genericidad del arreglo previo.
   Lo reemplacé por el argumento de parámetros del coordinador: todos los `τ` a la vez y funcionales lineales no nulos (Teorema F).

8. **Obstrucción por coloreos para 28, 51, 52 de 8 puntos (sin resultado).** Con pesos en `{1,2}` no hay obstrucción.
   Esas geometrías no son realizables en PG (censo), pero no sé si tienen tipo universal.

9. **Rectas degeneradas como objetos propios (no hecho).** Traté el ápice en el infinito como un haz de ápices sobre una recta lejana.
   No escribí el complejo en el plano tropical compactificado.

10. **Censo exacto sin PG (no hecho).** El programa lineal por roles no cubre rayos superpuestos. Sin PG solo hay búsqueda.

11. **No comparé con la lista completa del Corolario B1** ni decidí qué geometrías transversales de rango 3 son realizables.

12. **Censo de 9 puntos en una sola pasada (cortado por el tope de tiempo).** La primera pasada (15 s por geometría, 160 s en total) dejó 30 sin decidir.
    Tres pasadas más, de menos de 3 minutos cada una, cerraron el censo: 140 realizables en PG y 23 no realizables, de 163.
    Tres de las negativas (260, 262, 293) tienen asignaciones de roles factibles que fuerzan una coordenada repetida.
