Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «El criterio del esqueleto»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic).*

Nota revisada: [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), en la versión anterior a las correcciones. Los números de línea del informe son de esa versión. El §9 de la nota dice qué cambió después.

El texto que sigue es el informe del revisor. El autor cambió tres cosas: la ruta de la carpeta, el formato de las fórmulas de una tabla y esta cabecera.

**Resultado.** No hallé errores graves. Ningún enunciado del cuerpo es falso. Hallé un hueco de gravedad media en la Consecuencia 16, punto 2. Escribí el paso que falta y lo comprobé. Hallé ocho observaciones menores. Toda cifra de control publicada coincide con la mía. No pude repetir dos cifras de exploración del §7.

## 1. Veredicto por enunciado

| Enunciado | Veredicto | Observación |
|---|---|---|
| Proposición R | Correcto | Prueba directa hasta c=9: cero fallos |
| Teorema del esqueleto | Correcto | Las cifras de la Parte 1 coinciden |
| Consecuencia 16, punto 1 | Correcto | |
| Consecuencia 16, punto 2 | Correcto con correcciones | Hallazgo 1 |
| Proposición T⁺ | Correcto | |
| Proposición F⁺ | Correcto | |
| Lema de rigidez | Correcto | El Resumen omite una hipótesis: hallazgo 2 |
| Corolario G1 | Correcto | |
| Corolario G2 | Correcto | |
| Teorema de la anfitriona | Correcto | Sobra una hipótesis: hallazgo 6 |
| Consecuencia 17 | Correcto | |

Comprobaciones a mano, por punto del pedido:

1. Las operaciones conservan (K1), (K2) y el tipo. El argumento de `y ≤ c'−4` es correcto. Vale también paso a paso. Una de las dos letras pesadas puede ser n: no cambia nada.
2. La reducción al esqueleto es correcta. La cota `7 ≤ c ≤ 10` sale de 5 a 8 letras especiales. El paso al «entre» estricto vale en (T), (L) y (F).
3. (K1)+(K2) dan (H). (K1) sale de la Consecuencia 12. (K2) no sale del Teorema B: hallazgo 1.
4. Los casos finales de T⁺ y F⁺ son los de la nota. La conclusión de F⁺ sale de la prueba.
5. Revisé cada línea del Lema de rigidez. Los bordes j=1, j=c−2, prefijo vacío y disposición entera son correctos. Los tres casos se excluyen y cubren todo.
6. La familia de la anfitriona es cerrada por las operaciones. El caso final y la cota `8 ≤ c ≤ 11` son correctos. La Consecuencia 17 sale del teorema.
7. Los tres tipos se excluyen. No hallé ambigüedad de fondo en tipo, «entre», «letra especial» ni «esqueleto».
8. El Resumen y el §7 dicen más que el cuerpo en cuatro lugares: hallazgos 2, 3, 4 y 7.

## 2. Hallazgos

**1. Media. (K2) no sale del Teorema B.**

- Lugar: §1 «De dónde salen» (línea 33); Consecuencia 16, punto 2 y su prueba (líneas 113 a 115); «Qué agrega» (línea 117); Resumen (línea 11).
- El Teorema B dice «a lo sumo dos parejas» en W_{c−1}. (K2) pide «exactamente dos».
- Faltan los casos de cero y de una pareja. Dos parejas en el medio, §5, los cubre con los Lemas S y S′.
- El Lema S′ pide palabras compatibles. Con palabras abstractas y (H), esa nota dice: «Nadie revisó ese argumento».
- Paso que falta, con el método del §2. **Lema U.** Sea W_c con exactamente dos parejas separadas, de letras ≤ c−3. Sea W_{c−1} con a lo sumo una pareja. Entonces toda disposición de W_{c−2} tiene cadena.
- *Prueba.* Supongamos una C cerrada. Partimos toda pareja y quitamos toda letra genérica. La Proposición R da una cerrada en un caso final. Ahí W_{c−2} no tiene parejas, y toda letra de 0 a c−3 está en una pareja de W_{c−1} o de W_c. Son 51 ventanas: 11 con c=6, 25 con c=7 y 15 con c=8. Tienen 14 064 disposiciones. Todas tienen cadena.
- Uso: la Consecuencia 12 da (K1). El Lema U da al menos dos parejas. El Teorema B da a lo sumo dos, con letra pesada.
- Comprobé las 51 ventanas con mi programa y con fuerza bruta en Python. Recorrí además toda ventana con esa hipótesis con c de 6 a 9: 37 063 626 disposiciones, todas con cadena.
- Alternativa: citar los Lemas S y S′ y limitar el punto 2 a palabras compatibles.
- Corregir la línea 117: «a lo sumo dos parejas».

**2. Menor. El Resumen del Lema de rigidez omite «m suelta en W_{c−2}».**

- Lugar: línea 13.
- Sin esa hipótesis las conclusiones fallan. Ejemplo con c=5: W_3={0,2}, W_4={2,3}, C=[0 2] 1, B=[2 3] 0 1.
- Es una transición con j=1. El caso (α) pide i≥3, pero m está en esa pareja.
- Con c=8 fallan 510 416 de 713 402 transiciones con m emparejada.

**3. Menor. El Resumen de la Consecuencia 16 omite una hipótesis.**

- Lugar: línea 11, última frase.
- Falta «con exactamente dos parejas en W_c». Los tipos solo existen con (K1).
- Con tres parejas hay fallas, según Tres pasos con una pareja, §5.

**4. Menor. La Pregunta W pierde sus hipótesis.**

- Lugar: §7, línea 213.
- La original dice «un sistema de ternas» y «W_c con exactamente dos parejas». Copiar las dos.

**5. Menor. La tabla del §6 no da la fila de c=11.**

- Lugar: línea 199. Dice «ver §8», y el §8 no tiene cifras. La prueba usa esa fila.
- Mis cifras: 140 ventanas; 940 800 con (Hα) o (Hβ), todas con cadena; 680 736 sin ellas y con cadena; 260 064 sin continuación; ninguna falla.

**6. Menor. Sobra «m suelta en W_{c−2}» en el §6.**

- Lugar: línea 179 y Consecuencia 17.
- La prueba ya parte «toda otra pareja», también la de m. El Hecho 3 devuelve la cadena a C.
- En la Consecuencia 17, la pareja de m queda entre p y h.
- Cero violaciones con m emparejada, con c de 8 a 10 completo: 200, 4524 y 63 308 ventanas.
- El §5 sí necesita la hipótesis.

**7. Menor. Dos cifras de exploración del §7 no se repiten.**

- Lugar: línea 218: «falla en 26 disposiciones» y «las 14 que miramos».
- El texto no define la unidad ni el conjunto de ventanas.
- Mi lectura: c=9, dos parejas abajo, (K1) y (K2), m entre p y h. Ordeno Z en cada continuación muerta del caso (α). Pido una continuación viva de la misma C.
- Con sistemas de ternas falla en 4 disposiciones C (8 pares C, B). Con palabras abstractas, en 6 (12 pares). Contando (β): 8 y 12.
- En todas vale (Hα) o (Hβ) y todas tienen cadena.
- Corrección: definir la cuenta o quitar las cifras.

**8. Menor. Palabras del Resumen.**

- Línea 10: «fija el orden» → «restringe el orden». (T) deja 2 de 6 órdenes.
- Línea 14: usa e′ y e sin definirlas y omite «m entre p y h».

**9. Menor. §8, Parte 2.**

- Los argumentos son `2 8` y `2 9`. El §4 habla de c=9 y c=10.
- Aclarar si el argumento es el c del esqueleto. No leí el control.

## 3. Qué corrí

Carpeta: [revision_criterio_esqueleto/](revision_criterio_esqueleto/). No escribí en el repositorio. No usé git. No leí ningún `control_*` ni `*.log` del autor.

- `rev.h`, `rev.cpp`, `rev2.cpp`: Gale, servir y transición literales; búsqueda con poda; modos a, b, c, e, ffull, g, r, zeta, tightfull.
- `rigidez.cpp`: Lema de rigidez, todo prefijo contra todo prefijo.
- `unap.cpp`, `unapareja.py`: Lema U.
- `bruto.py`, `cruce10.cpp`, `cruce11.py`, `cruce.sh`: fuerza bruta literal sin poda.
- `lmas.py`: dato del tipo L.
- Registros: los `*.log` de la carpeta.

**Validación del programa rápido.** Cero diferencias en todos los cruces:

- 3000 ventanas al azar con c≤8, contra fuerza bruta en C++.
- 16 ventanas con c=7 y 8, 3 con c=9 y las 51 del Lema U, contra Python.
- 3 ventanas con c=10 y 22 casos finales con c=11, contra fuerza bruta en C++.
- Además repite las fallas publicadas: 24, 216, 1728 y 14 544 con c=7 a 10.

**Cifras de la nota.**

| Lugar | Cifra de la nota | Estado |
|---|---|---|
| §1 | 5 a 8 letras especiales; 7≤c≤10 | Confirmada |
| §3, c=7 | 12 ventanas; F=2; otro=10; 16 cerradas F | Confirmada |
| §3, c=8 | 56; T=4; otro=52; 960 cerradas T | Confirmada |
| §3, c=9 | 79; T=5; L=4; otro=70; 8400 T y 3360 L | Confirmada |
| §3, c=10 | 35; L=5; otro=30; 33 600 cerradas L | Confirmada |
| §3, viñeta 1 | 162 ventanas; 1 601 040 disposiciones; ninguna cerrada | Confirmada |
| §3, viñeta 2 | T y L sin continuación; las 16 de F son fallas | Confirmada |
| §3, viñeta 3 | 1 de 3; 1 de 6; 8 de 120 | Confirmada |
| §3, prueba | cerrada ⟺ (T), (L) o (F) en esqueletos | Confirmada, 0 diferencias |
| §4, T⁺ | 20 160 y 3360; 201 600 y 33 600; sin continuación | Confirmada (4 y 5 ventanas) |
| §4, F⁺ | cadena con $z<u$, $u<z<v$, $z>t$ | Confirmada (6 ventanas) |
| §4, dato | 24 fallas entre 720 con $v<z<t$ | Confirmada (6 ventanas) |
| §5 | 40 630 534 transiciones, c de 5 a 9 | Confirmada: 26; 472; 14 844; 658 964; 39 956 228 |
| §6, c=8 | 40; 1200; 108; 132 | Confirmada |
| §6, c=9 | 195; 33 360; 7140; 5100 | Confirmada |
| §6, c=10 | 294; 305 760; 125 520; 62 640 | Confirmada |
| §6, c=11 | sin cifras en el texto | No comparable; recorrí el 100 % (hallazgo 5) |
| §6 | ninguna falla en la tabla | Confirmada, c de 8 a 11 |
| §7 | sin fallas apretadas, c≤9, hasta dos parejas, ternas | Confirmada |
| §7 | forma Y [m n] Z [p h] A | Confirmado el orden de los dos bloques, c≤9 |
| §7 | 26 disposiciones; 14 miradas | No confirmada (hallazgo 7) |
| §7 | el ejemplo de tipo L es una falla | Confirmada |
| §7 | 125 520 casos con c=10 | Confirmada |
| §7 | no hay Proposición L⁺ | Confirmada: las 144 fallas tienen el 7 fuera |
| §8 | tiempos y órdenes del control | No revisado |

**Fuera de los casos finales (punto f).** Cero violaciones del Teorema del esqueleto, T⁺, F⁺, anfitriona y Consecuencia 17.

| c | Alcance | Ventanas | Disposiciones |
|---|---|---|---|
| 7 | toda ventana con (K1) y (K2), todo W_{c−2} | 312 | 5400 |
| 8 | ídem | 9728 | 472 320 |
| 9 | ídem | 167 736 | 25 507 440 |
| 10 | ídem | 2 220 948 | 1 120 822 920 |
| 11 | toda apretada, m suelta, una pareja o más abajo, C con m entre p y h | 277 732 | 285 405 120 |
| 11 | muestra del 2 % de las ventanas T, L y F | 50 148 | 159 550 200 |
| 12 | muestra de 1 en 4000 de las ventanas T, L y F | 6289 | 43 641 120 |

**Proposición R, prueba directa.** Apliqué cada operación a cada cerrada. Con c=8 usé toda cima de dos parejas. Con c=9 usé toda cima con (K1). Son 124 millones de partidas y 23 millones de quitas. Ninguna da una disposición con cadena.

**Punto g.** Ventanas apretadas de sistemas de ternas, hasta dos parejas abajo, cero fallas:

- Con (K1) y (K2): 64 ventanas con c=8 y 1223 con c=9.
- Con cualquier cima de dos parejas y cualquier W_{c−1} con {m,n}: c de 5 a 9, 497 985 ventanas con c=9.

**Cómputo.** Unos 34 minutos de procesador en total. Pico: 6 procesos.

## 4. Qué no revisé

- El control del autor y su registro, por la regla. Tampoco los tiempos del §8.
- Las pruebas de los resultados citados: Lema D y Lema H, Consecuencia 12, Teorema B, Lemas S y S′, Inversión. Solo las probé con cómputo, por sus consecuencias.
- La Pregunta T2 con c≥12: solo la muestra de arriba.
- Las ventanas T no apretadas, L y F con c=11: solo la muestra del 2 %.
- Las ventanas apretadas con m emparejada abajo con c=11: solo muestra.
- Fallas fuera de (K1) y (K2) con c≥10. Con c=9 busqué solo con (K1).
- La forma completa Y, Z, A del §7: comprobé solo el orden de [m n] y [p h].
- Leí dos pasajes citados más: la definición de la familia F (Once puntos, §7) y la Pregunta W (Tres pasos con una pareja, §5).

## 5. Datos nuevos para la sección de límites

- **Lema U** (hallazgo 1). Cierra el caso de una pareja en W_{c−1} con palabras abstractas. No usa (H).
- **Pregunta T2 hasta c=11.** Ninguna ventana apretada con (K1) y (K2) tiene fallas con c≤10, con todo W_{c−2}. Con c=11 vale con m suelta abajo, recorrido completo. Cubre todo sistema de ternas.
- **Tipo T.** Ninguna falla de tipo T con c≤10. Hay 2 179 332 cerradas de tipo T con c=10; ninguna tiene continuación.
- **Tipo F.** Toda cerrada de tipo F es una falla con c≤10: 24, 216, 1728 y 14 400. Coinciden con la familia F más su variante.
- **Tipo L.** Con c=10 hay 235 088 cerradas y 144 fallas. Las 144 están en W_9={0,4},{5,6} (32) y {1,4},{5,6} (112).
- **Otro tipo.** Con c=10, 1 004 769 360 disposiciones, ninguna cerrada.
- **Apretadas con c=11.** 10 781 840 cerradas, todas sin continuación: 10 104 560 con una pareja abajo, 668 460 con dos, 8820 con tres, ninguna con cuatro.
- **La hipótesis «m suelta» no hace falta en el §6** (hallazgo 6). Sí en el §5.
- **Continuaciones muertas.** En toda ventana apretada con c≤9, [m n] va antes de [p h] en el caso (α) y después en el (β). Son 95 352 por caso con c=9.
- **Límite del Teorema del esqueleto.** La fila de c=10 del §6 da 431 280 disposiciones con (T) y con cadena, no solo 125 520.
