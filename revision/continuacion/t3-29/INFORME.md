# Informe de revisión: T3 del 29 de noviembre

Revisor independiente. Archivo revisado: `revision/continuacion/t3-29/RESULTADO_congelado.md`.
Programas propios en `revision/continuacion/t3-29/rev/`. No importan código del autor.
Rutas relativas a `revision/continuacion/t3-29/`. Cierre: 05:45 UTC.

## 1. Tabla de veredictos

| Enunciado | Veredicto |
|---|---|
| Teorema 7 (sección 5.4) | Probado. 0 fallas en 275.856 pilas propias. 1.941 ideales coinciden con `h` por Tutte. |
| Lema 3c | Probado. 0 discrepancias en 18.752 prefijos. |
| Hipótesis UC (sección 4.1) | **Falsa.** Contraejemplo en AG(2,3), sección 2. Además el enunciado está incompleto: admite nivel 0 y queda trivial. |
| Hipótesis FC (sección 3.1) | **Falsa.** Mismo contraejemplo y otro más. |
| Lema 6 | Probado salvo detalle: pedir `k ≥ 1`. La implicación vale. Su hipótesis UC es falsa. |
| Lema 1 | Probado. 0 fallas en 1.913 transiciones reales, 1.444 con `q` no máximo. |
| Lema 1′ | Probado. 0 fallas en 100 transiciones reales. |
| Corolario 1 | Probado. 0 fallas en 105.635 casos. |
| Corolario 2 | Probado salvo detalle: falta decir "`N − p` de rango 3". El caso contrario es trivial. |
| Corolario 3 | Probado. 0 fallas en 198.923 casos. |
| Lema 2 | Probado. 0 fallas en 19.154 órdenes superiores. |
| Lema 2b | Probado. 0 fallas en 50.000 casos abstractos. |
| Lema 3 (3a y 3b) | Probado. 0 discrepancias en 226.988 y 42.124 prefijos. |
| Proposición 4 | Probado. 0 discrepancias en 4.000 casos. Mayorización: 1.994 de 1.994. |
| Lema 5 | Probado. 0 discrepancias en 17.706 transiciones de líder. |
| E1 falso (AG(2,3)) | Confirmado con búsqueda propia. |
| Em falso (AG(2,3)) | Confirmado con búsqueda propia. |
| "La Regla A anida con algún primer centro" falso en STS(13) | Confirmado. 3 de 1.500 instancias propias. En STS(15), 5 de 800. |

## 2. Hallazgo principal: FC y UC son falsas

**Contraejemplo.** AG(2,3) con las rectas de `nucleo.ag23()`:
`012, 036, 048, 057, 138, 147, 156, 237, 246, 258, 345, 678`.
Pesos `(50, 46, 41, 2, 14, 1, 29, 23, 31)`. Primer centro 4. `N − 4` tiene rango 3.
No existe ninguna pila real anidada con `p_1 = 4`. El orden de borrado es libre.
Los otros ocho puntos sí sirven de primer centro. T3 no cae.

Segundo contraejemplo: AG(2,3), pesos `(50, 28, 25, 28, 41, 1, 5, 37, 45)`, primer centro 1.

**Programas que lo deciden.**

- `rev/vivo.py`: búsqueda completa con memoria y ventanas directas.
- `rev/brute_fc.py`: fuerza bruta sin memoria. Recalcula la geometría y usa las zonas del Lema Z.
- Control: el buscador del autor (`casi-iguales/buscador.py`, modo A, límite 10⁷) también da "no" para el centro 4. No lo usé para decidir.

**Árbol completo** (`rev/arbol_fc.py`). El piso de 4 tiene bloques `{0,8}, {1,7}, {2,6}, {3,5}`, con masas 81, 69, 70 y 3.
Solo los segundos centros 0, 1 y 2 tienen órdenes anidados: 6 de 12, 12 de 24 y 4 de 24.
Después de esos órdenes, ningún tercer centro tiene un orden anidado.

**Rama verificada a mano.** Cadena `(4, 0)`, tercer centro 1, `τ = 46`.
En los seis órdenes sostenidos del piso de 0, el bloque `{1,2}` de masa 87 va segundo o tercero.
Su zona tiene ancho `87 − 46 − 1 = 40`. El piso de 1 tiene bloques de masas 41, 33, 30 y 23.
Ejemplo: orden inferior `(24, 31, 87, 31)`. La zona es `55 < l′ < 96`.
Dos bloques suman como máximo 55 solo con `30 + 23 = 53`. El corte siguiente vale 86 o 94. Los dos caen en la zona.
Los otros cinco órdenes fallan igual.

**Consecuencias.**

- FC es falsa. La tabla de la sección 0 la da como evidencia sin fallas.
- UC es falsa. Una cadena que termina es una pila completa. Sin pila desde 4, ninguna cadena desde 4 termina.
  Ninguna es universal tampoco: el Lema 6 daría una pila. `rev/uc.py` confirma "sin cadena" hasta nivel 7.
- El Lema 6 queda correcto como implicación. El esquema "UC implica FC implica T3" queda sin hipótesis viable.
  Toda hipótesis que implique FC es falsa.
- La sección 8, "Qué alcanza con probar", lista UC y FC como hipótesis que no fallaron. Las dos caen. V2 y L no quedan afectadas.
- La sección 3.1 dice que el mínimo de órdenes vivos en AG(2,3) es 8 de 24. En el contraejemplo es 0 de 24.
- Los dos casos salieron de un ascenso de colinas propio: `rev/uc_colinas.py` (1 en 122 reinicios) y `rev/fc_azar.py` (1 caso en 32.343 evaluaciones).
  En Fano no hallé contraejemplo en 93.025 evaluaciones.

## 3. Detalle por enunciado

### 3.1 Hipótesis UC: el enunciado está incompleto

- **Nivel 0.** La definición admite `k = 0`. La cadena `(p)` tiene como último piso al piso 1.
  Todo orden del piso 1 está sostenido por definición. Entonces `(p)` es universal de nivel 0.
  Con esa lectura UC vale siempre y no dice nada.
- La prueba del Lema 6 usa "`N′` tiene menos puntos". Eso pide `k ≥ 1`. Con `k = 0` la inducción es circular.
- Corrección: pedir nivel entre 1 y 3. La tabla de la sección 4.3 ya cuenta desde el nivel 1.
- "Nivel" está definido solo para cadenas universales. Falta decir que una cadena que termina con `k + 1` centros tiene nivel `k`.
- Con la corrección, UC es falsa por la sección 2.

### 3.2 Lema 6

- La primera parte es correcta. Los pisos de `N′` coinciden con los pisos `k + 1, …` de `N`: las rectas de `N′` son restricciones.
- La inducción es correcta con `k ≥ 1`. El caso `N′ − p_(k+1)` colineal lo cubre el caso base.
- "FC implica T3" pide un detalle: si ningún `p` deja `N − p` de rango 3, un solo piso es la pila.
- Veredicto: probado salvo el detalle `k ≥ 1`. Pierde su uso porque UC y FC son falsas.

### 3.3 Teorema 7 y Lema 3c

- Revisé la prueba línea por línea. No hallé hueco.
- El Lema 3c es la traducción del Lema R a comparaciones lexicográficas. Usa pesos distintos, que el régimen garantiza.
- La prueba usa que `h′_s = q_(s+1)`: el primer bloque del piso `s + 1` contiene a `h′_s`.
- Caso con terna no dañina: `{h′}` es bloque superior porque la recta `q h′` contiene a `p_s`. Correcto.
- El ejemplo de pesos `(m + 1)·3^m + 3^(r(x))` cumple (CI) y tiene desvíos superincrecientes.
- Verificación propia (`rev/t7.py`, `rev/t7_base3.py`): pesos `W_0 + 2^r` y pesos del ejemplo del autor.
  Familias: Fano, AG(2,3), catálogos de 8, 9 y 10 puntos, STS(13) y STS(15).
  Medio al azar: 205.891 pilas. Regla A: 69.965 pilas. 0 fallas.
- Ideales (`rev/hcheck.py`): 1.941 pilas del teorema con 5, 6 y 7 puntos.
  Construí el ideal por columnas. Verifiqué cierre, pureza y conteo por grado contra `h` por la fórmula de Tutte.
- Alcance propio: 2.429 de 3.000 instancias de Fano tienen primer centro sin terna dañina. Coincide con el autor.
- La "Ampliación" no estaba en mi lista. No la revisé.

### 3.4 Lemas 1 y 1′, Corolarios

- Lema 1: correcto. No usa los pesos. Lo probé también con `q` no máximo.
- Lema 1′: revisé los cuatro casos. Las diferencias están en `[0, τ]` por la hipótesis. La frase "falla en un solo caso" es correcta.
- Sin la hipótesis del Lema 1′, la conclusión falló en 279 de 448 transiciones propias. Coincide con el autor.
- Corolario 2: el enunciado no dice que `N − p` tenga rango 3. Si es colineal, un solo piso alcanza.
- Corolario 3: `N − p` tiene rango 3 siempre, porque `x_1`, `y_1` y `x_2` no son colineales.
- Los Corolarios 1 y 3 siguen en pie. Sus hipótesis piden una pila de `N − p` con un centro dado. FC falsa no los afecta.

### 3.5 Lemas 2, 2b, 3, Proposición 4 y Lema 5

- Lema 2: correcto. El paso "`R_i ⊆ R_(i+1)`" usa bien `|∂S_i| ≤ 1`.
- Lema 2b: correcto. Si `w_(k+1) = q`, la diferencia vale 0 o `τ`. Sigue en `[0, τ]`.
- Lema 3a: "vale para cualquier centro `q`" es correcto. El caso (a) del Lema R es el único que usa `q` máximo, y 3a no lo necesita.
- Lema 3b: correcto con `q` máximo.
- Proposición 4: correcta. Las condiciones de paridad y la mayorización salen como dice la prueba.
- Lema 5: correcto. La condición suficiente solo hace falta para los `t` con prefijo superior propio.

### 3.6 Afirmaciones "falso" confirmadas

- E1 (`rev/e1.py`): AG(2,3), pesos `(72, 1328, 584, 1384, 351, 43, 1080, 1672, 138)`, centro 8, orden `{6,7}, {1,3}, {0,4}, {2,5}`.
  Masas 2752, 2712, 423 y 627. El orden está muerto. Hay 20 órdenes vivos de 24. Coincide con el autor.
- Em: pesos `(3, 25, 15, 1, 23, 8, 6, 26, 19)`, centro 0, orden `{3,6}, {5,7}, {1,2}, {4,8}`. Muerto. 20 vivos de 24.
- Regla A (`rev/t7.py sts13 1500 7`): 3 instancias de STS(13) sin primer centro que anide con la Regla A.
  Ejemplo: pesos `(49155, 45060, 46083, 45061, 45067, 45091, 45123, 47107, 45063, 45075, 45187, 45315, 45571)`.

## 4. Programas

Todos en `rev/`. Un hilo, menos de tres minutos cada uno.

| Programa | Función |
|---|---|
| `rgeo.py` | Geometrías, pisos, anidamiento, pila real, ideal por columnas y `h(N*)` por Tutte. |
| `t7.py` | Teorema 7 con medio al azar y Regla A. Ternas dañinas. Alcance. |
| `t7_base3.py` | Teorema 7 con los pesos del ejemplo del autor. |
| `hcheck.py` | Ideal de las pilas del Teorema 7 contra `h`. Control negativo. |
| `vivo.py` | Búsqueda completa de pilas con orden de borrado libre. |
| `brute_fc.py` | Fuerza bruta independiente para FC, con zonas del Lema Z. |
| `arbol_fc.py` | Árbol completo del contraejemplo a FC. |
| `e1.py` | Contraejemplos E1 y Em. Control del ideal con pilas halladas: 150 de 150 y 50 de 50 negativos. |
| `lemas.py` | Lemas 1, 1′, 2, 3a, 3b y 3c sobre transiciones reales. |
| `lemas2.py` | Lema 2b, Proposición 4 y Lema 5. |
| `corolarios.py` | Corolarios 1 y 3 con búsqueda propia. |
| `uc.py` | Nivel mínimo de UC. |
| `uc_colinas.py` | Ascenso de colinas contra UC. Halló el contraejemplo. |
| `fc_azar.py` | Ascenso de colinas contra FC. |

Registros: `rev/*.log`.
