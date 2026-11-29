# Ataque a la Conjetura T (pilas tropicales)

Fecha: 29 de noviembre de 2026. Cerrado a las 06:30 UTC.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-29/adversario`.
`GEN` abrevia `avances-2026-11-29/general`. Definiciones: `GEN/RESULTADO.md`, secciones 1 a 3.

## 1. Programas propios

| Programa | Función |
|---|---|
| `trop.py` | Buscador propio. Retroceso sobre firmas monótonas y caras nuevas. Memoria de estados fallidos. |
| `trop2.py` | Segundo programa. Fuerza bruta: 3^|T| firmas filtradas, todas las combinaciones de caras nuevas. |
| `exh_trop.py` | Exhaustivo de todas las palabras de `(N, pesos)` por árbol de prefijos. |
| `exh_pesado.py` | Exhaustivo de las familias con un punto pesado. |
| `trop_exp.py`, `reintentar.py` | Muestras dirigidas, ascenso de colinas y reintentos con más plazo. |
| `avance.py`, `intervalos.py`, `perfil.py` | Avance en anchura, tipos de intervalos y perfil de profundidad. |
| `cruce_autor.py`, `indecisas_autor.py` | Comparación con `construir.py` del autor. Solo para comparar. |

Detalles de `trop.py`:

- Vector `h` propio: `T_N(1,x) = (x−1)^(−3) · Σ_S Π_{p∈S} (x^{a_p} − 1)`, con `S` soporte no colineal.
- `h_i` es el coeficiente de `x^(d−i)`. Es la fórmula de conteo de conjuntos generadores.
- `trop2.py` usa borrado-contracción (`hvec_recursivo` de `EST/geom.py`). Ningún código compartido con `trop.py`.
- Firmas monótonas: asignación con propagación. Si `σ(t)=i` y `t'` domina a `t` en el eje `i`, se fuerza `σ(t')=i`.
- Caras nuevas: monomios de grado `d+1` sobre la recta tropical, regla literal de la sección 3.1.
- Un paso vale si la clausura tiene exactamente `H_{N+e}` en cada grado.
- Un elemento paralelo a un punto presente no agrega caras.

Exhaustivo por prefijos: el estado es `(cuentas, R)`. `R` es el conjunto de todos los certificados alcanzables.
Una palabra tiene pila tropical si y solo si su `R` final no es vacío. Dos prefijos con igual estado tienen igual futuro.

## 2. Validación

| Prueba | Resultado |
|---|---|
| `h` propio contra `hvec_recursivo`, 120 casos de 4 a 7 puntos, pesos ≤ 3 | 0 diferencias |
| Pasos de `trop.py` contra `trop2.py`: conjunto completo de sucesores, 365 y 367 estados al azar (antes y después de la poda de firmas) | 0 diferencias |
| 4 puntos, pesos ≤ 2, todas las palabras | 6.510 palabras, todas con pila. Coincide con la tabla del autor. |

## 3. Resultados

### 3.1 (a) Exhaustivo en 4 y 5 puntos

| Blanco | Vectores de pesos | Palabras | Con pila | Sin pila | Completa |
|---|---:|---:|---:|---:|---|
| 4 puntos, pesos ≤ 2 | 32 | 6.510 | 6.510 | 0 | sí |
| 4 puntos, pesos ≤ 3 | 162 | 931.014 | 931.014 | 0 | sí |
| 5 puntos, pesos ≤ 2, solo la geometría uniforme | 15 de 32 | 20.352 | 20.352 | 0 | no: cortada |
| 5 puntos, pesos ≤ 3 | 0 de 972 | - | - | - | no: la cola nunca lo arrancó |

El exhaustivo de 5 puntos con pesos ≤ 3 quedó en la cola 70 minutos sin arrancar. Lo cancelé.
En Python, un vector de 5 puntos con masa 8 tarda unos 20 s. El blanco completo excede el plazo.

### 3.2 Control cruzado con el programa del autor

`cruce_autor.py`, semilla 1. Palabras al azar de 4 a 6 puntos, pesos ≤ 3 (≤ 2 en 6 puntos).
Plazo de `trop.py`: 10 s por palabra. Límite de `construir.py`: 20.000 nodos.

| Mío \ Autor | si | no | límite |
|---|---:|---:|---:|
| si | 199 | 0 | 0 |
| límite | 1 | 0 | 0 |

Ninguna diferencia de respuesta. No hubo ningún "no" en ninguno de los dos programas.
Entonces el cruce no prueba la rama negativa. La rama negativa la cubre el cruce de pasos con `trop2.py` (sección 2).

### 3.3 (b) Palabras que separan las copias de un punto pesado

Exhaustivo (`exh_pesado.py`): todas las palabras, con el punto pesado en cada posición y en cada geometría.
Las palabras que separan sus copias están incluidas. La búsqueda es completa.

| Familia de pesos | k | Casos (geometría, posición, k) | Palabras | Con pila | Sin pila | Completa |
|---|---|---:|---:|---:|---:|---|
| 4 puntos, (k,1,1,1) | 4 a 7 | 32 | 2.940 | 2.940 | 0 | sí |
| 4 puntos, (k,2,1,1) | 4 a 7 | 32 | 17.520 | 17.520 | 0 | sí |
| 4 puntos, (k,2,2,1) | 4 a 7 | 32 | 110.190 | 110.190 | 0 | sí |
| 5 puntos, (k,1,1,1,1) | 4 a 7 | 80 | 98.208 | 98.208 | 0 | sí |
| 5 puntos, (k,2,1,1,1) | 4 y 5 | 22 de 80 | 80.424 | 80.424 | 0 | no: cortada |

Muestra dirigida (`trop_exp.py separa`, semilla 1): 5 a 7 puntos, un punto de peso 4 a 7, los demás de peso 1 o 2.
Base sin el punto pesado; sus copias repartidas a distancia máxima. Plazo de 20 s por palabra.

| Palabras | Con pila | Sin pila | Sin decidir |
|---:|---:|---:|---:|
| 454 | 451 | 0 | 3 |

Las 3 sin decidir tienen 6 o 7 puntos y masa 15 a 18. Dos son uniformes (sin rectas de 3 puntos).
Las 3 tuvieron pila al reintentar (`reintentar.py`), con 16 a 582 nodos.
El reintento usó la versión con firma heredada primero. Esa heurística decidió los casos.

### 3.4 (c) y (d) Fano, AG(2,3) y familias de obstrucciones

Plazo de 20 a 30 s por palabra. Los pesos grandes vuelven lenta la búsqueda completa.

| Caso | Palabras | Con pila | Sin pila | Sin decidir |
|---|---:|---:|---:|---:|
| Fano y AG(2,3), pesos dispares (masa 30 a 70) | 6 | 1 | 0 | 5 |
| PALOMAR m = 2 (masa 16) | 1 | 1 | 0 | 0 |
| PALOMAR m = 3 (masa 48) | 1 | 0 | 0 | 1 |
| RESTO_FANO U = 3 (masa 31) | 1 | 1 | 0 | 0 |

La palabra de RESTO_FANO U = 3 quedó sin decidir con 30 s. Con 165 s apareció la pila.
Es la instancia más dura hallada (sección 4).

Reintentos (`reintentar.py`, plazo de 40 a 70 s): PALOMAR m = 3 sigue sin decidir.
Fano y AG(2,3) con masa 30 a 70: las 5 siguen sin decidir.
El programa del autor tampoco las decidió en 40 s cada una (`indecisas_autor.py`).
Causa: con grado alto, un solo paso enumera muchas firmas y muchas combinaciones de caras nuevas.

### 3.5 (e) Ascenso de colinas sobre palabras

`trop_exp.py colinas`, semillas 1 y 2. Geometrías del catálogo de 5 a 7 puntos, pesos en {1,2,3,4}.
Movimiento: intercambio de dos letras cercanas después de la base. Se acepta si los nodos no bajan.
Plazo de 8 s por palabra. Las palabras sin decidir se reintentaron con 40 a 50 s.

| Palabras evaluadas | Con pila | Sin pila | Sin decidir al final |
|---:|---:|---:|---:|
| 539 | 539 | 0 | 0 |

La sin decidir (pesos `(1,4,4,1,1,1,4)`, 7 puntos, masa 16) tiene pila por tipos de intervalos (sección 4.1).
Máximo de nodos con pila hallada: 1.176 (7 puntos, pesos `(1,4,1,3,4,2,3)`).

## 4. Instancia más dura

Fano con la recta `{0,1,2}` de pesos `3, 6, 12` y exteriores `1, 2, 3, 4` (RESTO_FANO, U = 3). Masa 31.
Palabra: `3 1 4 2 2 6 2 4 2 2 5 2 0 0 6 2 6 5 2 2 1 1 2 1 0 6 1 2 1 5 2`.
Con 30 s y con 50 s quedó sin decidir. Con 165 s la pila apareció tras unos 2.400 nodos.
El retroceso se concentra en las posiciones 13 a 20. La posición 13 inserta el punto 0 por primera vez.
Cada certificado del camino pasó el control de función de Hilbert (`verificar_camino`).

### 4.1 Palabra chica difícil, decidida por tipos de intervalos

7 puntos, rectas `[]`, pesos `(1,4,4,1,1,1,4)`, masa 16.
Palabra: `5 1 2 2 6 3 1 1 1 6 2 4 0 6 6 2`.
Búsqueda en profundidad con 160 s: 2.710 nodos, sin decidir.
Avance en anchura (`avance.py`) con 160 s: 20.328 certificados alcanzables en la posición 10, sin decidir.
La geometría es uniforme: no tiene rectas de 3 puntos.
`intervalos.py` probó la Proposición 3.3 del autor: tipos de intervalos para un orden `π` de los puntos.
El primer `π` probado, `(2,4,3,0,5,6,1)`, da una pila tropical. Cada paso pasó por `trop.Buscador.pasos`.
Entonces la palabra tiene pila. Mi búsqueda en profundidad no la halló en 160 s.
Lección: el orden de exploración de `trop.py` es malo en geometrías uniformes con muchos puntos.
Registro: `registros/candidata_indecisa.json`.

## 5. Veredicto

- **Conjetura T fuerte: sigue en pie.** Ningún orden quedó sin pila tropical con búsqueda completa.
- Cubierto por búsqueda completa: 4 puntos con pesos ≤ 3 (931.014 palabras) y las familias de un punto pesado de la sección 3.3.
- Sin decidir: 6 palabras de masa 31 a 70 (5 de Fano y AG(2,3), PALOMAR m = 3). Ningún programa las decidió en el plazo.
- El paso 4 de la consigna no se activó. No hubo orden sin pila que confirmar. No probé la forma débil.
- No hay diferencias con el programa del autor en 200 palabras chicas.

Límites honestos:

- No completé el exhaustivo de 5 puntos con pesos ≤ 3. La cola de la Mac no lo arrancó.
- Mi buscador en Python no decide palabras de masa mayor que 30 en un minuto.
- El cruce con el autor no tuvo ningún caso negativo. Solo compara la rama positiva.
- `trop2.py` confirmó los conjuntos de sucesores en 732 pasos (dos muestras de semillas 5 y 7).

## 6. Reproducción

Desde `AQUI`:

```
python3 exh_trop.py 4 2          # 6.510 palabras, control contra el autor
python3 exh_trop.py 4 3          # 931.014 palabras
python3 exh_pesado.py 600        # familias de un punto pesado (reanuda desde el registro)
python3 trop_exp.py separa 1 150 20
python3 trop_exp.py colinas 1 140 8
python3 reintentar.py 50 160
python3 cruce_autor.py 200 1 160
```
