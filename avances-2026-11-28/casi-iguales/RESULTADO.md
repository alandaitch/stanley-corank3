# Pesos casi iguales: búsqueda completa de pilas reales

Fecha: 28 de noviembre de 2026.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-28/casi-iguales`.
`EST` abrevia `avances-2026-11-28/estrategia`. `R3` abrevia `avances-2026-11-28/rectas-de-tres`.
Los registros están en `AQUI/registros/`.

## 0. Resumen

- No apareció ninguna `(N, pesos)` sin pila real anidada. Ningún caso quedó probado negativo.
- `A` y `A_L` siguen en pie en el régimen de pesos casi iguales.
- `V_L` sigue en pie: el Lema G no recibe ningún caso negativo.
- El paso 5 de la consigna no se activó. No hubo caso que confirmar ni MILP que correr.
- El régimen casi igual no es un régimen difícil para `A_L`. La holgura mínima quedó lejos de cero.

Vocabulario de estados:

- "Hallado": el buscador encontró una pila. Un verificador independiente la revisó.
- "Probado por búsqueda completa": el buscador recorrió todo el espacio sin agotar límites.
- "Sin decidir": el buscador agotó sus límites sin hallar pila.

## 1. Marco

Notación de `RESULTADO.md` secciones 2 a 4 y de `R3/RESULTADO.md` sección 1.

- Pesos: `a_p = C + e_p`. Los desvíos `e_p` son enteros positivos distintos.
- Base: `C = (m + 2) · Σ e + 1`. Ese `C` supera la suma de los desvíos (hecho H5 de `R3`).
- Ese `C` separa las masas por cardinal: dos multiconjuntos de masa `≤ n` y distinto tamaño tienen masas distintas.
- Hipótesis (U) de `R3`, sección 5: dos multiconjuntos de masa `≤ n` con la misma masa son iguales.
- Con el `C` elegido, (U) equivale a: multiconjuntos de desvíos del mismo tamaño `k ≤ m` tienen sumas distintas.
- Modo L: el resto final es una recta completa de `N`. Es la conjetura `A_L`.
- Modo A: el resto final es un conjunto colineal cualquiera. Es la conjetura `A`.

## 2. Programas

| Programa | Función |
|---|---|
| `buscador.py` | Buscador completo. Orden de borrado libre y órdenes de bloques libres. Modos L y A. |
| `segundo.py` | Segundo programa: fuerza bruta por órdenes de borrado. Anidamiento por vértices de la escalera. |
| `geometrias.py` | Catálogos con rectas de 4 puntos o más, AG(2,3), PG(2,3), AG(2,4), PG(2,4) y S(2,4,25). |
| `pesos.py` | Patrones de desvíos y chequeo de (U). |
| `exp_casi.py` | Experimento principal sobre los blancos. |
| `colinas.py` | Ascenso de colinas sobre los desvíos. Minimiza la holgura. |
| `validar.py`, `validar2.py` | Validación del buscador. |
| `verif_h.py` | Verificación de ideales contra `h`. |
| `resumen.py` | Tablas de esta nota. |
| `correr.sh`, `correr_grandes.sh`, `correr_colinas.sh` | Lanzadores. Aceptan el prefijo de la cola en la variable `COLA`. |

### 2.1 Buscador completo

El estado es el par `(Q, cortes del piso anterior)`. El piso siguiente depende solo de ese estado.
Cada paso elige un centro `j` de `Q` y un orden de los bloques de `j`.
Los órdenes se arman por prefijos. Un prefijo sin ventana se descarta (Lema 4).
El modo L recorre cada recta `L` de `N` como resto final prescrito.
Con `L` prescrita, los centros son solo puntos fuera de `L`. La pila termina cuando `Q = L`.
`Q` contiene a `L` y a otro punto. Entonces `Q` tiene rango 3 en cada piso.

Dos podas por monotonía:

- Un estado fallido con cortes `F` hace fallar todo estado con cortes dentro de `F`.
- Un estado exitoso con cortes `F` hace triunfar todo estado con cortes que contienen `F`.

Razón: más cortes inferiores dan más ventanas al piso superior.

Límites: nodos y segundos por recta. Si se agotan, la respuesta es "sin decidir".
En los blancos grandes, después corren 20 reinicios con orden de centros y bloques al azar.
Un reinicio solo puede dar "hallado". Un "no" sale solo de la búsqueda completa sin límites agotados.

`verificar_pila` revisa cada pila hallada sin usar la clase del buscador.
Recalcula los bloques reales, el rango, el resto final y las ventanas.

### 2.2 Validación

| Prueba | Comparaciones | Negativos | Discrepancias |
|---|---:|---:|---:|
| `validar.py` contra `EST/pilas.py`, catálogo de 5 a 8 puntos, modos L y A, primer centro libre o fijo (semilla 2) | 45.216 | 82 | 0 |
| `validar2.py` contra `segundo.py`, recta final prescrita, 7 a 9 puntos (semilla 3) | 684 | 0 | 0 |
| `validar2.py` contra `segundo.py`, orden de borrado prescrito al azar | 2.052 | 728 | 0 |

Los pesos de la validación son de cuatro tipos: unitarios, de 1 a 3, de 1 a 5 y casi iguales chicos.
`EST/pilas.py` y `segundo.py` no comparten código con `buscador.py`.
El segundo programa usa otra forma del anidamiento: inclusión de vértices máximos de la escalera.
`validar.py` también comparó el modo L por recta con el modo L sin recta prescrita: 0 discrepancias.

### 2.3 Verificación contra h

`verif_h.py` usa pesos casi iguales chicos: `C = Σ e + 1` con desvíos de 0 a 6.
Esos desvíos no son genéricos. Sirven para que el ideal quepa en memoria.
Resultado: 66 pilas de 33 instancias (modos L y A). Las 66 pasaron cierre, pureza y conteo por grado.
El vector `h` se calculó con `hvec_recursivo`. En 7 instancias coincidió con `hvec_subsets`.
Además `validar.py` verificó contra `h` el ideal de 1.459 pilas con pesos chicos. Todas dieron bien.

## 3. Patrones de desvíos

| Patrón | Construcción | (U) |
|---|---|---|
| `azar` | `e_p` distintos al azar en `[1, 10^9)` | chequeada en una muestra del 5 % y en todo caso no positivo |
| `super` | `e_p = B^σ(p)` con `B = m + 2` y `σ` permutación al azar | vale por construcción |
| `recta` | recorrido por rectas: una recta de 4 puntos o más, después rectas que la cortan; desvíos crecientes en ese recorrido | chequeada en muestra |
| `recta_dec` | el mismo recorrido con desvíos decrecientes | chequeada en muestra |
| `recta_super` | el mismo recorrido con `e_p = B^k` en la posición `k` | vale por construcción |
| ascenso de colinas | sección 5 | no se exige |

En `super` los multiplicadores de cada potencia son menores que `B`. Entonces la suma determina el multiconjunto.
El chequeo de (U) solo corre con `m ≤ 10`. Con `azar`, `recta` y `recta_dec` corrieron 737 chequeos. Fallaron 8, todos en 10 puntos.
Esos 8 casos tienen pila. No cambian ninguna conclusión.

## 4. Experimento principal

`exp_casi.py`, semilla 1. Cada instancia corre los modos L y A.
Catálogos: todas las geometrías con alguna recta de 4 puntos o más.
Repeticiones por geometría y patrón: 40 en 7 puntos, 10 en 8, 2 en 9 y 1 en 10.
Blancos sueltos: 200 instancias por patrón en AG(2,3) y PG(2,3), 100 en AG(2,4), 40 en S(2,4,25) y 60 en PG(2,4).

| Blanco | Geometrías | Instancias | Con pila L | Con pila A | Sin pila, búsqueda completa | Sin decidir | Búsqueda completa posible |
|---|---:|---:|---:|---:|---:|---:|---|
| Catálogo 7 puntos | 9 | 1800 | 1800 | 1800 | 0 | 0 | sí |
| Catálogo 8 puntos | 36 | 1800 | 1800 | 1800 | 0 | 0 | sí |
| Catálogo 9 puntos | 220 | 2200 | 2200 | 2200 | 0 | 0 | sí |
| Catálogo 10 puntos | 3568 | 17840 | 17840 | 17840 | 0 | 0 | sí |
| AG(2,3), control | 1 | 1000 | 1000 | 1000 | 0 | 0 | sí |
| PG(2,3) | 1 | 1000 | 1000 | 1000 | 0 | 0 | sí |
| AG(2,4) | 1 | 500 | 500 | 500 | 0 | 0 | parcial |
| S(2,4,25) | 1 | 200 | 200 | 200 | 0 | 0 | no |
| PG(2,4) | 1 | 300 | 300 | 300 | 0 | 0 | no |
| Total | | 26640 | 26640 | 26640 | 0 | 0 | |

Una instancia es un par `(N, pesos)`. Cada instancia corrió los dos modos.
La columna "sin pila" suma los dos modos. Lo mismo vale para "sin decidir".
Cada patrón aporta un quinto de las instancias. Ningún patrón produjo un caso distinto de "hallado".

Completitud de la búsqueda:

- En los catálogos, AG(2,3) y PG(2,3) la búsqueda completa termina en milisegundos. Un negativo habría salido probado.
- En AG(2,4) la búsqueda completa termina en la mayoría de los casos. Algunos casos agotan 2 segundos por recta. Ahí decidieron los reinicios.
- En S(2,4,25) y PG(2,4) la búsqueda completa es inviable. Esos blancos solo podían dar "hallado" o "sin decidir".
- Ningún blanco produjo un caso "probado por búsqueda completa" sin pila.

Blancos grandes. S(2,4,25) y PG(2,4) corrieron con `correr_grandes.sh`.
Ahí el programa corre primero 20 reinicios al azar de 0,2 segundos por recta. Después corre la búsqueda determinista.
AG(2,4) corrió antes de ese cambio, con la búsqueda determinista primero. Observación: el orden determinista (centros por peso decreciente) se traba a veces.
Ejemplo en S(2,4,25) con patrón `recta_dec`: agotó 2 segundos en las 50 rectas. El primer reinicio al azar halló la pila en menos de 0,1 segundos.
Ese patrón se repitió en los perfiles de prueba. Indica una búsqueda difícil para un orden fijo, no una pila escasa.
Una primera corrida de S(2,4,25) con la búsqueda determinista primero se detuvo por lenta. La reemplazó `correr_grandes.sh`.

## 5. Ascenso de colinas sobre los desvíos

Holgura en modo L: pares `(recta final L, primer centro)` que completan una pila.
Holgura en modo A: primeros centros que completan una pila.
Holgura 0 con búsqueda completa probaría que no hay pila.
Movimientos: cambiar un desvío al azar, intercambiar dos desvíos o mover un desvío entre dos vecinos.
Se acepta el movimiento si la holgura no sube. Límite de 20 segundos por recta en cada evaluación.

| Blanco | Modo | Arranques | Evaluaciones | Holgura mínima | Fracción mínima del máximo | Arranques en el máximo | Ceros | Sin decidir |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Catálogo 7 | L | 9 | 2709 | 31 | 0,82 | 5 | 0 | 0 |
| Catálogo 8 | L | 36 | 7236 | 43 | 0,72 | 12 | 0 | 0 |
| Catálogo 9 | L | 60 | 9060 | 64 | 0,76 | 21 | 0 | 0 |
| Catálogo 10 | L | 100 | 10100 | 110 | 0,84 | 37 | 0 | 0 |
| AG(2,3) | L | 10 | 2010 | 72 | 1,00 | 10 | 0 | 0 |
| PG(2,3) | L | 10 | 2010 | 117 | 1,00 | 10 | 0 | 0 |
| AG(2,4) | L | 6 | 606 | 240 | 1,00 | 6 | 0 | 0 |
| S(2,4,25) | L | 3 | 123 | 48 | 0,96 | 0 | 0 | 0 |
| PG(2,4) | L | 3 | 123 | 21 | 1,00 | 3 | 0 | 0 |
| Catálogo 7 | A | 9 | 2709 | 6 | 0,86 | 6 | 0 | 0 |
| Catálogo 8 | A | 36 | 7236 | 6 | 0,75 | 25 | 0 | 0 |
| Catálogo 9 | A | 60 | 9060 | 7 | 0,78 | 43 | 0 | 0 |
| Catálogo 10 | A | 100 | 10100 | 9 | 0,90 | 77 | 0 | 0 |
| AG(2,3) | A | 10 | 2010 | 9 | 1,00 | 10 | 0 | 0 |
| PG(2,3) | A | 10 | 2010 | 13 | 1,00 | 10 | 0 | 0 |
| AG(2,4) | A | 6 | 606 | 16 | 1,00 | 6 | 0 | 0 |
| S(2,4,25) | A | 3 | 123 | 24 | 0,96 | 0 | 0 | 0 |
| PG(2,4) | A | 3 | 123 | 21 | 1,00 | 3 | 0 | 0 |

Cada arranque toma una geometría y un patrón inicial al azar. Pasos por arranque: 300, 200, 150 y 100 en los catálogos de 7 a 10 puntos; 200 en AG(2,3) y PG(2,3); 100 en AG(2,4); 40 en S(2,4,25) y PG(2,4).
La fracción compara la holgura mínima del arranque con el máximo posible.
El máximo en modo L es la cantidad de pares `(L, centro fuera de L)`. En modo A es `m`.
En S(2,4,25) y PG(2,4) la holgura es una cota inferior por búsqueda al azar (`colinas.holgura_azar`).
Ahí el modo L cuenta rectas finales con pila hallada, no pares. Una holgura 0 no habría probado nada.

Lectura:

- Ningún arranque llegó a holgura 0. Ninguna evaluación quedó sin decidir.
- En los catálogos la holgura mínima de `A_L` es 72 % del máximo como peor caso.
- En AG(2,3), PG(2,3), AG(2,4) y PG(2,4) la holgura quedó en el máximo en todos los arranques.
  Ahí cada recta y cada primer centro completan una pila, para todos los desvíos visitados.
- En S(2,4,25) la cota inferior quedó en 48 de 50 rectas como mínimo.

## 6. Paso 5: casos sin pila

No hubo ningún caso sin pila. No hubo nada que confirmar con `segundo.py`.
No corrí `milp.buscar_pve` ni `milp.buscar` con clase `puro`.
Esos programas solo tenían sentido sobre un negativo.
Caso mínimo: no existe dentro de lo explorado.

## 7. Conclusión

- **A.** Sigue en pie. Todas las instancias tienen pila. Con hasta 9 puntos ya estaba probada (Teorema 2).
- **A_L.** Sigue en pie. Las 26.640 instancias quedaron con pila hallada.
  En los catálogos, AG(2,3) y PG(2,3) la búsqueda completa podía refutar. No refutó.
- **V_L.** Sigue en pie. Por el Lema G, un contraejemplo genérico a `A_L` refutaría `V_L`. No apareció ninguno.
- **El régimen sospechoso no es difícil.** La holgura mínima de `A_L` nunca bajó de 72 % del máximo. Ver la sección 5.
- **Observación.** En la validación con recta final prescrita, las 684 rectas probadas admitieron pila.
  En los planos AG(2,3), PG(2,3), AG(2,4) y PG(2,4) todo par `(L, primer centro)` sirvió, aun bajo ascenso de colinas.
  Sugiere una forma fuerte en los planos: con pesos casi iguales, cualquier recta sirve como resto final.
  Es evidencia de una muestra, no un enunciado probado. En los catálogos esa forma falla: la holgura baja a 72 %.

Límites honestos.

- En S(2,4,25) y PG(2,4) los resultados son "hallado". Un negativo no se habría podido probar.
- El régimen explorado es el límite `C` muy grande. No exploré `C` comparable a los desvíos.
- Las muestras son aleatorias o dirigidas. No enumeré todos los tipos de orden de los desvíos.

## 8. Reproducción

Desde `AQUI`:

```
python3 geometrias.py            # chequeo de las geometrias
python3 validar.py 3000 2        # cruce con EST/pilas.py
python3 validar2.py 60 3         # cruce con segundo.py
python3 verif_h.py 1             # ideales contra h
sh correr.sh                     # experimento principal
sh correr_grandes.sh             # S(2,4,25) y PG(2,4) con reinicios primero
sh correr_colinas.sh             # ascenso de colinas
python3 resumen.py               # tablas
```

Requisitos: Python 3.9 o posterior.
