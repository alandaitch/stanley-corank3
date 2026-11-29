# Revisión de la tercera ronda (secciones 10 a 14)

Copia revisada: `RESULTADO_congelado.md`. Inicio: 05:04 UTC del 29 de noviembre de 2026.
Rutas relativas a esta carpeta. `AQUI` abrevia `avances-2026-11-28/rectas-de-tres-2`.
Estado: terminado a las 06:52 UTC. No quedan procesos corriendo.

## Veredictos

| Enunciado | Veredicto |
|---|---|
| Proposición E | Probado salvo detalles (D1, D2). Sin hueco. |
| Teorema U | Probado con cómputo. El paso de "certificado por cono" a "todo peso" es correcto: cubre empates, pesos no casi iguales y la frontera. Con código propio repetí: catálogo de 5 a 7 puntos completo, Fano, los 840 representantes de AG(2,3), los 17 árboles, y el catálogo de 8 puntos (ver 2.2). 11.340 pesos al azar sin falla. |
| Teorema D9 | Probado con cómputo, salvo el detalle D3 (3 y 4 puntos). Verifiqué el método, el catálogo de 9 puntos (163 clases, generador propio) y una muestra de 5.000 órdenes. El recorrido exhaustivo no lo repetí. |
| Regla de primer centro por rango fijo: falso | Falso confirmado, y más fuerte que lo escrito: hay pesos numéricos casi iguales donde el centro de rango `r` no tiene pila real, para cada `r` de 0 a 6, en Fano. |

## 1. Proposición E

Leí la prueba línea por línea. Las tres implicaciones son correctas.

- (iii) ⇒ (ii). Con `ε = a − w_0` genérico, los pesos son distintos. El orden R1 es único y vale `π(p_1, ρ)`. El Lema R da la equivalencia con (C_σ).
- (ii) ⇒ (iii). El conjunto de `ε` que realizan `σ` es abierto: todas las desigualdades son estrictas. Contiene racionales. Se escalan a enteros. Desplazar `ε` no cambia `σ`: los conjuntos comparados tienen el mismo tamaño.
- (ii) ⇒ (i). El límite funciona. `ρ` común es extensión lineal del orden débil de `a`. Entonces `π(p_1, ρ)` es R1 para `a`. (b) y (c) son cerradas. (a) no depende de pesos. (CI) para `a` permite aplicar el Lema R en el límite.

Detalles:

- **D1.** La prueba toma pesos reales `a_n` y aplica (ii), que habla de pesos enteros. Arreglo: tomá `a_n` racionales con el mismo `ρ` y el mismo `σ`. El conjunto es abierto. Después escalá. Es un detalle de redacción.
- **D2.** "Lectura geométrica": cada par `(p_1, órdenes)` no define un cono poliedral cerrado. Define una unión finita de conos cerrados, por la disyunción (a)/(b)/(c). No afecta la prueba.

## 2. Teorema U

### 2.1. El argumento

- Lema U1: correcto. `G_ρ` es simplicial, generado por `1_(Top_r)`.
- Lema U2: correcto. No usa (CI) ni la longitud de las rectas. Para pesos con empates, `ρ` desempata por número. `π(p_1, ρ)` borra un punto de peso máximo en cada paso: es R1.
- Lema U3: correcto. Es el paso de doble descripción. La cuenta con `μ_ij` cierra.
- Frontera: cada corte produce `K ∩ {h ≥ 0}` y `K ∩ {h ≤ 0}`. La unión es `K`. `AQUI/cono.py`, función `cortar`, devuelve las dos mitades. `certificar` exige hoja en las dos. La aritmética es entera y exacta.
- Pesos no casi iguales: el Lema U2 no pide (CI). Cubre todo `G_ρ`.
- Empates: `G_ρ` es cerrado e incluye las caras con empates.
- Pesos nulos: no hacen falta. Las ventanas son lineales y valen en todo `G_ρ`.

Conclusión: el paso de "certificado por cono de rangos" a "todo vector de pesos" está bien.

### 2.2. Controles propios

Programas propios, sin código del autor (salvo el registro de árboles como dato):

| Control | Resultado |
|---|---|
| Fano, 5.040 órdenes, certificado de una hoja con criterio propio (Lema U1) | 5.040 de 5.040 |
| Catálogo propio de 5 a 7 puntos (23 geometrías, 75.240 órdenes), una hoja | todos (`rev3_unif_cat567.log`) |
| Catálogo propio de 8 puntos, una hoja: 32 geometrías, 1.290.240 órdenes, sin órbitas | todos (`rev3_unif_cat8_0.log`, `_a`, `_b`, `_c`) |
| AG(2,3), 840 representantes de órbitas | 823 con una hoja, 17 sin hoja: las mismas 17 del registro |
| Los 17 árboles de AG(2,3): generadores propios por Lema U3, pila propia en cada hoja | 43 hojas, 43 con pila uniforme en sus generadores |
| Muestras dentro de cada hoja (1.290), anidamiento numérico de la pila hallada | 1.290 de 1.290 |
| Los 17 órdenes sin hoja, 200 pesos del cono cada uno (empates, bordes, casi iguales) | 3.400 de 3.400 con pila real para algún `p_1` |
| 2.000 pesos al azar (1 a 60, mitad con empates) en Fano | 2.000 con pila para `π(p_1, ρ)`; 2.000 ideales correctos |
| Ídem en AG(2,3) menos un punto (8 puntos, 8 ternas) | 2.000 y 2.000 |
| Ídem en AG(2,3) menos dos puntos (7 puntos) | 2.000 y 2.000 |
| Ídem en una geometría de 8 puntos con 5 ternas | 2.000 y 2.000 |
| Ídem en Fano más un punto libre (8 puntos) | 2.000 y 2.000 |
| 1.000 pesos en AG(2,3) | 1.000 y 1.000 |

La pila hallada usa siempre el orden `π(p_1, ρ)` con desempate por número. Nunca hizo falta otro desempate.
"Ideal correcto": inclusión de escaleras por esquinas, conteo por grado contra `h(N*)` y pureza.
`h(N*)` sale de una fórmula propia del polinomio de Tutte, con rectas y pesos. No usa el Lema 2.
Con masa total hasta 60, además se arma `Γ` punto por punto. Ahí se comprueban ideal, pureza y conteo.
El verificador rechazó las 190 pilas no anidadas de una prueba negativa de 300.

Repetí el catálogo de 8 puntos orden por orden, sin usar órbitas ni automorfismos. Así la reducción por órbitas del autor queda controlada. Completitud del catálogo: mi generador da 3, 6, 14 y 32 geometrías de 5 a 8 puntos, igual que el texto.

## 3. Teorema D9

### 3.1. Método

- La deducción "T3-D(N) ⇒ T3 en (CI), con empates" es correcta: Lema D y Proposición E, (iii) ⇒ (i).
- De 5 a 8 puntos lo da el Teorema D, ya revisado.
- **D3.** El enunciado dice "a lo sumo 9 puntos". El texto no cubre 3 y 4 puntos. Los comprobé: las tres geometrías (3 puntos; 4 puntos sin terna; 4 puntos con una terna) tienen pila D en todo orden. Es trivial, pero falta escribirlo.
- `AQUI/exh9.py` prueba Pa y después los demás centros. Cuenta "sin centro" y "límites". El registro da 0 y 0. 163 · 9! = 59.149.440. Cuadra.

### 3.2. Catálogo de 9 puntos

`rev3_catalogo.py` genera sistemas triples parciales salvo isomorfismo, con networkx. Da 163 clases en 9 puntos.
Coincide con el texto. Esto cierra la dependencia que el autor marcó ("no lo crucé con otro catálogo"), al menos en el conteo.

### 3.3. Criterio reimplementado y muestra

`rev3_lib.py` implementa (a), (b′), (c′) con dominancia por rangos ordenados. Dos búsquedas distintas (`buscar` y `buscar_dom2`) coinciden en 3.000 casos de 7 y 8 puntos.
Coincide con el autor en los casos conocidos: el contraejemplo T3a (Pa falla, centros 1 a 8 sirven) y las dos fallas de `registros/cat_azar_9_1.json`.

Muestra sobre mi catálogo (`rev3_d9.py`, semillas 31 a 34, 1.250 órdenes cada una): geometría uniforme entre las 163 y orden de rangos uniforme.

| Dato | Cantidad |
|---|---:|
| Órdenes de rangos | 5.000 |
| Con pila D para Pa (tercer punto, o A o B) | 5.000 |
| Sin primer centro con pila D | 0 |
| Holgura (centros con pila D): 9 / 8 / 7 | 4.983 / 16 / 1 |
| Control numérico (pesos casi iguales del cono, `w_0` cerca del mínimo de (CI)): pila D anidada | 500 de 500 |
| Ideal contra `h(N*)` en esos controles (masa ≤ 3.000) | 405 de 405 |

La búsqueda no tiene tope de nodos: cada "sin pila" es exhaustivo.

Empates (`rev3_empates9.py`): 4.400 vectores casi iguales con muchos empates (`ε` en `[0, D]`, `D` de 1 a 3, `w_0 = 7D + 1`), geometría de 9 puntos al azar.
Todos tienen pila real con `π(p_1, ρ)` y desempate por número. 4.400 ideales correctos.
Lo esperable con la tasa del autor (3.204 en 59 millones) es 0,27 fallas de Pa en 5.000. No apareció ninguna. La muestra no puede confirmar el conteo 3.204.
Consistencia interna del registro `exh9_resumen.log`: los rangos 2 a 6 sirven 4.617.828 veces cada uno; el rango 7, 252 más; el rango 8, 2.952 más. Cuadra con "el más liviano en 2.952 y el segundo en 252".

## 4. Regla de primer centro por rango fijo

El texto afirma la falla en el modelo D (sección 13). Lo reproduje: en Fano cada rango falla en 3 de las 30 estructuras, y las de rango 0 tienen la recta de rangos `{1, 2, 3}`.
En el catálogo propio de 7 puntos (`rev3_rango7.py`), cada rango falla en 576 de 70.560 órdenes. Coincide con `registros/regla_cat_7_0_1.json`.
Una falla en el modelo D no implica una falla numérica. Por eso busqué pesos numéricos.
`rev3_rango.py`: para cada una de las 21 parejas (estructura, rango) sin pila D, 300 pesos casi iguales y 300 generales. En las 21 hay pesos casi iguales sin pila real para ese centro.
Testigo para rango 0, con fuerza bruta sobre todas las combinaciones de órdenes (`rev3_fuerza.py`):
Fano con ternas `{0,1,2}, {0,3,4}, {0,5,6}, {1,3,5}, {1,4,6}, {2,3,6}, {2,4,5}` y pesos `(74, 73, 65, 72, 67, 68, 62)`.
Vale `62 > 5 · 12`: cumple (CI). Con `p_1 = 0`, el más pesado, ninguna pila anida. Los otros seis centros sí dan pila.
Veredicto: "falso" confirmado, también fuera del modelo D. Conviene escribirlo así en el texto.
Salvedad de redacción: la tabla dice "regla que dependa solo del rango". Lo refutado es "rango fijo". Una regla que dependa de `ρ` y de las rectas sigue abierta (sección 13 lo dice).

## 5. Observaciones de redacción

- La copia congelada tiene marcadores sin llenar: `SEGUNDO8` (sección 14.1, línea 523) y `FANOU`, `FANOE`, `FANOM` (tabla de 14.4).
- Sección 13, "Papel geométrico": "el tercer punto ... falla en 3.204" mezcla dos cosas. Los 3.204 son fallas de Pa, que incluye las variantes A y B sin tercer punto (ejemplo: la primera falla de `cat_azar_9_1.json` es de A y B).
- Tabla de la tercera ronda, fila "Tipo común": "En AG(2,3) hace falta partir 17 de 840 órbitas" sugiere que ahí no hay tipo común. La sección 14.2 dice lo correcto: no hay certificado de una hoja; el tipo común queda abierto.
- Teorema U: "probado con cómputo exhaustivo" depende de la completitud del catálogo de 8 puntos. Mi generador da 32 geometrías, como el texto.

## 6. Programas de la revisión

Todos en esta carpeta. Python 3, un hilo.

- `rev3_lib.py`: geometría, pisos, búsqueda de pilas (numérica, D, uniforme), `h(N*)` por Tutte, verificador del ideal.
- `rev3_pesos.py`: pesos al azar contra el Teorema U. Registros `pesos_*.json`, `rev3_pesos.log`.
- `rev3_unif.py`: certificados de una hoja (Fano, AG(2,3), geometrías de 8 puntos). Registro `unif_ag23_1.json`.
- `rev3_arboles.py`: verificación propia de los 17 árboles de AG(2,3).
- `rev3_catalogo.py`: catálogo propio de sistemas triples parciales. `catalogo_pts_*.json`.
- `rev3_d9.py`: muestra del Teorema D9. Registros `d9_*.json`.
- `rev3_cmp.py`: compara las dos búsquedas de pila D.
- `rev3_casos.py`: casos conocidos del autor y geometrías de 3 y 4 puntos.
- `rev3_rango.py`, `rev3_fuerza.py`: regla de rango fijo en Fano. Registro `rango_fano_1.json`.
- `rev3_rango7.py`: fallas por rango en el modelo D, catálogo de 7 puntos.
- `rev3_unif_cat.py`: certificado de una hoja en todos los órdenes de un catálogo propio. Registros `rev3_unif_cat567.log`, `rev3_unif_cat8.log`.
- `rev3_empates9.py`: pesos casi iguales con empates en 9 puntos.
