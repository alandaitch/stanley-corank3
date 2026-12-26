5 de diciembre de 2026. Revisor: Claude Sonnet 5.5 (Anthropic), sesión independiente. Ningún humano revisó este texto.

# Revisión adversarial de `RESULTADO.md` (recta liviana: Teoremas RL5 y RL4⁺)

Carpeta: `avances-2026-12-05/recta-liviana/`. Todos los archivos de esta revisión empiezan con `revision_liviana_`.
No usé los programas del autor para los controles 2 y 3. Usé sus certificados solo en los controles 1b y 4, como pedía el encargo.

## 0. Veredicto corto

- Los Teoremas RL5 y RL4⁺ **resisten**. No encontré ningún contraejemplo ni ningún error de lógica que los invalide.
- Las 7 instancias de la sección 4 **se confirman**: ninguna tiene pila de recta fija, con dos búsquedas completas propias.
- Hallé imprecisiones de redacción. Ninguna cambia un enunciado. Están en la sección 5 de este informe.

## 1. Lógica, ítem por ítem

**1a. ¿La restricción agregada es la hipótesis del teorema? Sí.**
- `barrer_liviano.py` y `barrer_liviano_rl.py` agregan `V[u] <= V[o[_cota(k)]]` para cada punto `u...` de `L`.
- La cámara ordena los pesos de `R` de mayor a menor. El índice `-1` es el punto más liviano: es RL5.
- El índice `min(1, k-1)` es el segundo más pesado: es RL4⁺. Con `k = 1` no hay anfitriones.
- `verificar_liviano.py` arma la misma restricción de forma independiente: `V[u] <= V[tope]`, con `hosts = u0...u(n-1)`.
- Los empates quedan bien: la cámara usa `>=` y la restricción usa `<=`.
- "Segundo más pesado" cuenta los puntos de `R` con repetición. Con pesos `(10, 10, 3)` vale 10. Es la lectura natural y la que usan los programas.

**1b. ¿La reducción por simetría vale con la hipótesis? Sí.**
- Un automorfismo `g` de la configuración permuta los puntos de `R`, los anfitriones y los libres.
- La hipótesis depende solo de los pesos de `R` ordenados y de que cada anfitrión pese a lo sumo la cota. Todos los anfitriones tienen la misma cota. Entonces `g` la conserva.
- Una cámara por órbita del estabilizador alcanza, porque `g` lleva la construcción válida de una cámara a la de su imagen.
- Control propio (`revision_liviana_cobertura.py`, registro `.log`). Conté las configuraciones etiquetadas por mi cuenta.
- Cámaras esperadas por tipo = configuraciones etiquetadas × `k!` / `|Aut|`. Da `24.116` en total.
- Calculé la forma canónica (mínimo sobre `Aut`) de cada clave `(tipo, configuración, cámara)` de los paquetes.
- Resultado: en los 12 tipos, las formas canónicas son todas distintas y su cantidad coincide con la esperada. No sobra ni falta ninguna órbita.
- Todas las configuraciones de los paquetes son válidas (pares de rectas disjuntas, rectas simples distintas) y todos los certificados dicen `unsat`.
- Lo mismo para el paquete de RL4⁺: 366 claves, `204` de `|R| ≤ 4` y `162` de los tipos `c4` y `c5`. Todas son órbitas distintas y completas para esos 9 tipos.

| Tipo | Configuraciones etiquetadas | `\|Aut\|` | Órbitas de configuración | Cámaras |
|---|---|---|---|---|
| `r1` | 1 | 1 | 1 | 1 |
| `gp2` | 2 | 2 | 2 | 2 |
| `gp3` | 8 | 6 | 4 | 8 |
| `c3` | 2 | 6 | 2 | 2 |
| `gp4` | 125 | 24 | 21 | 125 |
| `k1` | 16 | 6 | 8 | 64 |
| `c4r4` | 2 | 24 | 2 | 2 |
| `gp5` | 12.350 | 120 | 188 | 12.350 |
| `c3a` | 990 | 12 | 150 | 9.900 |
| `c3b` | 100 | 8 | 31 | 1.500 |
| `c4` | 32 | 24 | 10 | 160 |
| `c5` | 2 | 120 | 2 | 2 |

**1c. ¿Los empates entre pesos de `R` quedan cubiertos? Sí.**
- La cámara es cerrada (`>=`). Todo vector de pesos con empates cae en alguna cámara.
- Las regiones usan desigualdades no estrictas. El `unsat` de z3 cubre la cámara cerrada.
- Mis controles incluyen empates a propósito: pesos iguales, anfitriones iguales a la cota, y enumeración completa de pesos chicos (sección 2).

**1d. ¿El paso de pesos reales a enteros es correcto? Sí.**
- z3 trabaja con reales positivos. Los enteros positivos son un subconjunto. Una cobertura real cubre los enteros.
- La fórmula de cada región es el Lema 4 exacto. Para pesos enteros equivale a la inclusión de escaleras `E' ⊆ E`.
- Controlé esa equivalencia con mi propio código: `3.000` pares `(σ, ω)` al azar, `990` anidados, `2.010` no anidados, `0` discrepancias (`revision_liviana_control_motor.log`).
- La nota no escribe este paso en §3. Está en `CUB` §2. Conviene repetirlo (sección 5).
- Lo comprobé además de forma directa: rearmé con mi geometría y mi fórmula el cubrimiento z3 de **los 24.482 certificados** (24.116 de RL5 y 366 de RL4⁺). Todos dan `unsat` (sección 4).

**1e. ¿El Lema de puntos libres conserva la recta fija y no pide nada sobre el peso del punto libre? Sí.**
- El punto libre `f` no está en ninguna recta de `R`. La recta `r_s f` solo tiene esos dos puntos.
- Entonces `{f}` es una clase suelta en cada etapa. Se la pone primera en `ω`. `ω` sigue siendo un orden fijo de lugares.
- Los cortes de la etapa nueva son `a(f)` y los viejos más `a(f)`. Esto vale porque las clases viejas no cambian y la masa total sube igual en las dos etapas.
- El corte `a(f)` de la etapa `s+1` se empareja con el corte `a(f)` de la etapa `s`. Existe, porque la etapa `s` tiene al menos dos clases.
- Los demás cortes conservan su pareja desplazada. La cota `l' ≤ l ≤ l' + a(r_{s+1})` no cambia.
- El peso `a(f)` no aparece en ninguna condición. Vale para cualquier peso, también `a(f)` mayor que todo lo demás.
- Control empírico: puntos libres de 0 a 3 por caso, con pesos `1`, la cota, hasta `10` veces la suma de `R`. `0` fallas.

**1f. Configuraciones con menos de 2 anfitriones. Bien tratadas.**
- `L` necesita al menos 2 puntos. Sin eso `L` no es una recta y `Q_k = L ∪ {r_k}` no tiene rango 3.
- Con 1 anfitrión hace falta 1 libre. Con 0 anfitriones hacen falta 2. El programa usa `nfree = max(0, 2 − #anfitriones)`. Es lo mínimo.
- Una `N` con más libres sale del Lema de puntos libres. Una `N` con menos no es válida.
- La configuración sin anfitriones (`M` y `S` vacíos) está en la enumeración de cada tipo. La conté.
- Imprecisión: el enunciado de los teoremas no dice "`L` tiene al menos dos puntos". Está implícito en "recta". Conviene escribirlo.

**1g. ¿"Anfitrión" del enunciado = puntos `u…` de las configuraciones? Sí.**
- Anfitrión: punto de `L` sobre una recta con dos o más puntos de `R`. Libre: cualquier otro punto de `L`.
- En `GeoRL` hay un `u_i` por grupo de `pos`: una recta sola o un par de rectas disjuntas. Los libres son `f_j`.
- Con `|R| ≤ 5` un punto de `L` está sobre a lo sumo 2 rectas de `R`. Una tercera exigiría 6 puntos de `R`. Dos rectas de `R` por el mismo punto de `L` no comparten puntos de `R`.
- En todos mis casos recalculé los anfitriones desde las rectas de mi geometría y los comparé con los que construí. Siempre coincidieron.
- Completitud de tipos. Las matroides de rango 3 con `|R| ≤ 5` tienen estos tipos de `R`: `r1`, `gp2`, `gp3`, `c3`, `gp4`, `k1`, `c4r4`, `gp5`, `c3a`, `c3b`, `c4`, `c5`. Dos ternas deben compartir un punto. Una cuaterna no admite otra recta larga. No hay otros.

## 2. Control directo del enunciado (programa propio)

**Método.** `revision_liviana_lib.py` arma la geometría desde las rectas: espacio lineal con `L`, las rectas de `R` (largas y de 2 puntos), anfitriones simples y fusionados, y libres. Las clases de cada etapa salen de las rectas por `r_s`, sin los puntos borrados.
- El lugar de una clase es su punto de `L`, o el lugar virtual de su recta de `R`.
- `revision_liviana_buscar.cpp` recorre **todos** los `σ` y **todos** los `ω`. Usa el Lema de núcleos (`RESULTADO.md` de `w2-fichas` §6.11) como poda exacta. La poda solo descarta prefijos con un conflicto seguro. Quita los lugares con peso 0 en todas las etapas. Ordena de una sola forma los lugares con la misma columna de pesos.
- Toda pila hallada se vuelve a controlar en Python con el Lema 4 directo (`revision_liviana_lib.py`).
- Control del motor (`revision_liviana_control_motor.py`, registro `.log`).
  - Lema 4 por cortes contra inclusión de escaleras: `3.000` pares, `0` discrepancias.
  - C++ contra fuerza bruta de Python, con casos sin pila entre ellos: `459` casos, `22` sin pila, `0` discrepancias.
- Control negativo: sin hipótesis suficiente el motor sí halla casos sin pila (abajo).

**Sorteos (`revision_liviana_azar.py`).** Geometrías al azar: tipo, ternas, fusiones, rectas con y sin anfitrión, y 0 a 3 libres. Pesos de varias escalas. Anfitriones: iguales a la cota, `cota − 1`, `1`, al azar. Empates frecuentes. Mitad de los sorteos en modo "duro" (todas las rectas con anfitrión, muchas fusiones, pesos casi iguales).

| Hipótesis | Casos | Con pila | Sin pila |
|---|---|---|---|
| RL5, sorteos (200.000 generales + 200.000 duros) | 400.000 | 400.000 | **0** |
| RL5, barrido por configuración con pesos chicos enumerados | 4.757.294 | 4.757.294 | **0** |
| RL4⁺, sorteos (60.000 generales + 60.000 duros) | 120.000 | 120.000 | **0** |
| RL4⁺, barrido por configuración con pesos chicos enumerados | 8.355.623 | 8.355.623 | **0** |

Reparto de los 400.000 sorteos de RL5 por tipo: `gp5` 74.954, `c3a` 74.919, `c3b` 25.151, `c4` 25.146, `c5` 25.283, `gp4` 25.043, `k1` 24.798, `c4r4` 24.852, `gp3` 25.200, `c3` 24.894, `gp2` 24.947, `r1` 24.813. Por `|R|`: 1: 24.813; 2: 24.947; 3: 50.094; 4: 74.693; 5: 225.453.
Reparto de los 120.000 de RL4⁺: `gp4` 30.070, `k1` 19.894, `c4` 9.964, `c5` 10.018, `c4r4` 10.179, `gp3` 10.067, `c3` 9.932, `gp2` 9.848, `r1` 10.028.

**Barrido por configuración** (`revision_liviana_configs.py`, `revision_liviana_configs_correr.sh`, registro `revision_liviana_configs.log`).
- Una configuración por órbita, enumeradas por mi cuenta (las mismas `188`, `150`, `31`, ... de la tabla de 1b).
- Para cada una: todos los vectores de pesos de `R` en `{1..M}^k` y todos los pesos de anfitriones en `{1..cota}^nh`. Si hay más de `TOPE` combinaciones, sorteo `TOPE`.
- `M` fue 3 y 5 para `gp5`, `c3a`, `c3b`; 5 para `c4`, `c5`; 6 para `gp4`, `k1`, `c4r4`; 8 a 30 para el resto.

**Controles negativos** (el motor sabe decir "no hay pila"; `revision_liviana_azar_neg.log`, `revision_liviana_azar_libre.log`).
- Anfitriones a lo sumo el segundo más pesado, con `|R| = 5`: de 40.000 sorteos, `545` sin pila: `c3a` 126, `c3b` 411, `gp5` 8. La nota dice que esa cota no alcanza con 5 puntos. Coincide.
- `|R| ≤ 4` sin hipótesis (anfitriones hasta 3 veces el más pesado): 40.000 sorteos, `470` sin pila, todos en `gp4` (292) y `k1` (178).
- `|R| ≤ 3` sin hipótesis: `19.963` casos (`gp2`, `gp3`, `c3`), `0` sin pila. Es una observación extra. Sugiere que con 3 puntos la recta fija no necesita hipótesis. No la probé.

**Extra no pedido: la cota "tercer más pesado" (TER, pendiente en la nota).** 160.000 sorteos de `gp5`, `c3a`, `c3b`: `0` sin pila. Barrido por configuración (`revision_liviana_configs_ter.log`): `gp5` con `M = 4`, 4.566.898 casos; `c3a` con `M = 4`, 3.121.878 casos; `c3b` con `M = 5`, 2.749.698 casos. En los tres: `0` sin pila. Corté a mano la cuarta corrida (`gp5` con `M = 6`) sin resultado.
No es una prueba. Los sorteos y los pesos chicos no alcanzan, porque las instancias difíciles de la sección 4 tienen pesos como `(20, 17, 8, 5, 4)`.

## 3. Sección 4 de la nota: instancias sin pila de recta fija (`revision_liviana_frontera.py`, `.log`)

Armé la geometría solo desde las descripciones de la nota (fusiones y rectas con anfitrión propio). Dos búsquedas completas por instancia: C++ con poda, y fuerza bruta en Python con el Lema 4 directo sobre todos los pares `(σ, ω)`.

| # | Configuración | Pesos de `R` | Anfitriones | Pares `(σ, ω)` | Pila |
|---|---|---|---|---|---|
| 1 | `gp5` 175 | `(15, 10, 6, 4, 3)` | `(15, 15, 15, 15, 15, 1, 1)` | 604.800 | no hay |
| 2 | `gp5` 175 | `(18, 11, 8, 1, 6)` | `(18, 18, 18, 1, 18, 2, 14)` | 604.800 | no hay |
| 3 | `gp5` 175 | `(17, 15, 13, 12, 11)` | `(18, 20, 22, 21, 21, 19, 7)` | 604.800 | no hay |
| 4 | `gp5` 67 | `(20, 17, 8, 5, 4)` | `(9, 14, 14, 17)` | 86.400 | no hay |
| 5 | `c3a` 92 | `(8, 3, 3, 7, 2)` | `(7, 7, 7, 4)` | 14.400 | no hay |
| 6 | `c3a` 92 | `(13, 4, 2, 11, 3)` | `(10, 11, 11, 6)` | 14.400 | no hay |
| 7 | `c3b` 26 | `(2, 5, 2, 5, 1)` | `(5, 5, 5, 5)` | 2.880 | no hay |

- Las dos búsquedas coinciden en las 7. Los conteos de pares coinciden con los de la nota.
- Hipótesis de cada una, calculada por programa. Instancias 1 y 2: mayor anfitrión igual al punto más pesado de `R`, mayor que el segundo. Instancia 3: mayor anfitrión `22` = 2 × el más liviano (`11`), mayor que el más pesado (`17`). Instancias 4 a 7: mayor anfitrión a lo sumo el segundo más pesado, y mayor que el más liviano.
- Entonces ninguna cumple la hipótesis de RL5. Las instancias 4 a 7 cumplen la hipótesis débil que dice la nota y tienen `|R| = 5`. No contradicen RL4⁺ (que pide `|R| ≤ 4`, o `c4` y `c5`).
- Confirmo la frase de la nota: con 5 puntos, "segundo más pesado" no alcanza, también en posición general (instancia 4).
- No verifiqué la frase "tienen certificado en 3 ejes por el Teorema L5".

## 4. Certificados (`revision_liviana_certs.py`, `revision_liviana_certs_todos.py`)

Mapeé los nombres de lugares de cada certificado a mi geometría (`uJ`, `fJ`, lugares virtuales). Los mapeos fallaron en 0 casos.

**Parte A. Puntos enteros.** Para cada certificado de la muestra, 20 puntos enteros al azar que cumplen la cámara y la hipótesis. Pesos de `R` chicos, medianos y grandes, con empates. Anfitriones: la cota, `1` o al azar. Libres: cualquier peso. Chequeo: alguna construcción `(σ, ω)` del certificado da pila anidada con el Lema 4 mío.

| Muestra | Certificados | Puntos | Puntos sin construcción válida |
|---|---|---|---|
| RL5, 150 al azar + 150 de los 2.000 con más construcciones (semilla 20261205) | 300 | 6.000 | **0** |
| RL4⁺, al azar | 60 | 1.200 | **0** |
| RL5, estratificada: hasta 25 por tipo (semilla 777) | 167 | 3.340 | **0** |
| RL4⁺, otra muestra | 60 | 1.200 | **0** |
| RL5 y RL4⁺: todos los certificados, 3 puntos cada uno | 24.482 | 73.446 | **0** |

- Cuando la masa total es a lo sumo 60, comprobé además la pila con la definición: `E_{s+1} ⊆ E_s` como conjuntos de puntos de `ℕ²`. Con esa definición se controlaron `3.383 + 657 + 1.980 + 645` pilas de las muestras. Fallas: `0`.

**Parte B. z3 con mi fórmula.** Por certificado armé, con mi geometría, la fórmula del Lema 4 de cada construcción. Pedí a z3 un punto de la cámara, con la hipótesis, fuera de todas las regiones.
- Muestras de 300 y 167 certificados de RL5, y de 60 y 60 de RL4⁺: todos `unsat`.
- **Todos los certificados** (`24.116` de RL5 y `366` de RL4⁺, en 6 tandas): `24.482` de `24.482` dan `unsat`. Por tipo, sumando ambos paquetes: `gp5` 12.350; `c3a` 9.900; `c3b` 1.500; `c4` 320; `gp4` 250; `k1` 128; `gp3` 16; `c3`, `c4r4`, `c5`, `gp2` 4 cada uno; `r1` 2.
- Esto repite V1 de la nota con un código distinto. Usa el mismo z3 (5.4.1), así que no es independiente del solver.

## 5. Errores e imprecisiones, con corrección sugerida

1. §3, viñeta de la cámara: dice "(RL5⁺)". Debe decir "(RL4⁺)". Lo mismo en el título "Resultado con la hipótesis de RL5⁺".
2. §0, fila RL4⁺: dice "`204` cámaras". El teorema incluye `c4` y `c5`. Son `366` cámaras: `204 + 162`. Corregir la tabla de estados.
3. Los enunciados de RL5 y RL4⁺ no dicen que `L` tiene al menos dos puntos. Agregar: "`L` es una recta con al menos 2 puntos". Sin eso, la configuración con 0 o 1 anfitrión no tiene sentido.
4. La prueba de RL5 (§3) no justifica por qué la hipótesis se conserva por automorfismo. Agregar: "un automorfismo permuta los puntos de `R` y los anfitriones. La hipótesis depende solo de los pesos de `R` ordenados y de una cota común".
5. §3 no dice que el `unsat` sobre reales cubre los enteros. Agregar una frase, o remitir a `CUB` §2.
6. `verificacion_liviano.log` no imprime V2 para RL4⁺. La nota dice "son las claves de sus 9 tipos". Es cierto: lo comprobé (sección 1b). Conviene imprimirlo.
7. La nota dice que RL5 es la Conjetura RLω de `RF`. RL5 es más fuerte: no pide nada a los libres, y admite ternas. RLω pide que todo punto de `L` pese a lo sumo lo que cada punto de `R`. Vale como corolario. Decirlo con esas palabras.
8. Conteo de construcciones de §3 (`164.996`) y de §5 (`165.318`). La diferencia (322) son las construcciones de `gp3` y `gp4` del paquete `gp`, que repite esos dos tipos. Lo verifiqué contando. Aclararlo junto a "24.249".

## 6. Lo que no pude verificar

- No volví a probar el Teorema 1 (pila anidada ⇒ O-sucesión pura) ni el Lema 2. Probé el Lema 4 por escaleras con un control numérico y leí su demostración.
- No verifiqué en `N` la clasificación de los tipos de `R` más allá del argumento de la sección 1g.
- z3 es una caja negra. Mis `24.482` re-verificaciones usan el mismo z3. No tengo certificados de `unsat` verificables por separado.
- Los sorteos y los barridos de pesos chicos no prueban nada fuera de los certificados. La prueba del teorema es la cobertura por z3.
- No verifiqué "33 casos en 4 configuraciones" ni los conteos parecidos de las filas `gp5`, `c3a`, `c3b` de la tabla de RL4⁺. La nota dice que son búsquedas locales sin prueba.
- No verifiqué la frase "certificado en 3 ejes" de la sección 4 de la nota.
- No revisé `sondeo_cotas.py` ni su registro (`SON`). No revisé el barrido TER del autor, que sigue en curso.

## 7. Archivos de esta revisión

- Programas: `revision_liviana_lib.py`, `revision_liviana_buscar.cpp` (compilar con `clang++ -O2 -std=c++17 revision_liviana_buscar.cpp -o revision_liviana_buscar.bin`), `revision_liviana_control_motor.py`, `revision_liviana_azar.py`, `revision_liviana_configs.py`, `revision_liviana_cobertura.py`, `revision_liviana_cobertura_lib.py`, `revision_liviana_frontera.py`, `revision_liviana_certs.py`, `revision_liviana_certs_todos.py`, `revision_liviana_configs_correr.sh`, `revision_liviana_configs_ter.sh`.
- Registros: `revision_liviana_control_motor.log`, `revision_liviana_azar_rl5.log`, `revision_liviana_azar_rl4p.log`, `revision_liviana_azar_neg.log`, `revision_liviana_azar_libre.log`, `revision_liviana_azar_ter.log`, `revision_liviana_configs.log`, `revision_liviana_configs_ter.log`, `revision_liviana_cobertura.log`, `revision_liviana_frontera.log`, `revision_liviana_certs_A.log`, `revision_liviana_certs_A_estrat.log`, `revision_liviana_certs_B.log`, `revision_liviana_certs_B_estrat.log`, `revision_liviana_certs_todos_0.log` a `_5.log`.
- No modifiqué ningún archivo existente. No hice commit ni push.

