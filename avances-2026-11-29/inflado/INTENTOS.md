# Intentos fallidos (inflado tropical sobre D′)

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA. Sin revisión humana.

## 1. "El certificado D′ se infla en todo punto" — falso

Fuente: `exp3.py`. Catálogo de 8 puntos, certificado D′ fijo (`filas_dprima`).
Se probaron todas las firmas monótonas sobre las caras (código `camino.firmas_monotonas`).
Criterio: la clausura de $\{t+k\,e_{\sigma(t)}\}$ tiene el vector $h$ de $S(1+k)$ para $k=1,\dots,4$ (conteo de bases).

| Geometría (índice en `catalog3_8`) | $p$ | Rayos de $p$ | Rectas de 3 o más | Firmas monótonas | Firmas que inflan |
|---|---:|---|---|---:|---:|
| 28 | 0 | 1,1,1,1,1,1,1 | 3,3,3,3,3,3 | 272 | 0 |
| 47 | 7 | 3,3,1 | 3,4,4 | 283 | 0 |
| 51 | 0 | 1,1,1,1,1,1,1 | 3 (siete veces) | 230 | 0 |
| 57 | 7 | 3,3,1 | 3,3,4,4 | 209 | 0 |
| 61 | 3 | 2,2,2,1 | 3,3,3,4,4 | 169 | 0 |

Consecuencia. El dato del autor (161 de 161 en 7 puntos) no se extiende a 8 puntos.
Para esos pares hay que cambiar el certificado base. Ninguna partición monótona sirve sobre D′.
En 47 y 57, $p$ está en dos rectas máximas. En 28, 51 y 61, $p$ no está en ninguna.

## 2. Regla de muescas sobre D′ fijo — falla en casos chicos

Fuente: `exp4.py`, `exp5.py`. La regla está en `muescas.py` (sección 3 de `RESULTADO.md`).

- 8 puntos: falla en 3 pares con $p$ en dos rectas máximas (geometrías 47, 57, 61; $p=7$; rayos 3,3,1).
- 9 puntos: falla en 60 pares con $p$ en dos rectas máximas y en 3 con una sola (geometrías 348, 362, 371; $p=8$; rayos 4,3,1).
- Causa común: D′ pone la cadena larga a la izquierda en pisos seguidos con el mismo valor.
  La torre $\{2,3\}$ pide un solo 2. El piso sobrante sólo ofrece unidades a la derecha. Sus muescas no son comparables.

## 3. Caminos independientes de $z$ con $p$ fuera de las rectas máximas — imposible

Probado en `RESULTADO.md`, Proposición 4. No es un error de búsqueda: la pila D′ tiene altura $k=n-K$ y la sección no cabe.

## 4. Familias por ejes, caminos y ápices rectos sobre D′ — no cubren 8 puntos

Fuente: `exp1.py`, registro `registros/exp1_7_8.log`. 7 de 544 pares de 8 puntos quedan sin familia.
Con $p$ en dos rectas máximas: (47, 7), (57, 7), (61, 7). Con $p$ fuera: (28, 0), (51, 0), (57, 1), (61, 3).
El par (57, 1) sí admite 4 firmas monótonas que inflan (`exp3.py`). No vienen de las familias probadas.

## 5. D′ con orden inicial libre de ladrillos — no rescata

Fuente: `variante.py`. Mismas cadenas de D′; se permutan las fichas del primer piso y se siguen las transiciones de `rows_from_chains`.
En los 3 pares de 8 puntos donde la regla A falla, las variantes válidas (5, 5 y 12) tampoco admiten muescas.
La regla B (pila real con recta final por $p$) sí los resuelve (`reales.py`, `regla.py`).

## 6. Regla A en planos completos — falla

PG(2,3), PG(2,4), PG(2,5), AG(2,5): `muescas.buscar` termina sin elección (no por tope).
Lectura sin prueba: D′ sólo ve tamaños de rectas. En un plano, (N1) pide $q$ torres $\{2,\dots,q\}$ en pisos con muescas en cadena, y D′ no las ofrece.

## 7. Regla B en planos grandes — tope de búsqueda

PG(2,5) y AG(2,5): sin pila con 3.000 nodos por recta (dos rectas probadas).
La variante con orden de torre (`grandes_b.py`, centros por recta de $p$) no terminó PG(2,3..5) con 20.000 nodos en el tiempo disponible. La corté.
No es una refutación: la búsqueda no es exhaustiva.
Corrección a las 06:06 UTC: `pared_rapida.py` (pared con memoria de estados fallidos) halla pila en PG(2,q) y AG(2,q), $q=3,4,5$, en menos de un segundo.
La falla de la sección 7 era del buscador, no de la conjetura.

## 8. Error de programa corregido

La primera versión de `pared_rapida.py` exigía la ventana también al final de la fila (que no es un corte). Podaba de más.
Con ese error la pared $x=0$ no aparecía y salía la $y=0$. Lo corregí antes de los resultados citados.
