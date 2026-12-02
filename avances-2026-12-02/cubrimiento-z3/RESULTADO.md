# Cubrimiento perezoso con z3 para `N = L ∪ R` con `|R| ≤ 5`

Fecha: 2 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-02/cubrimiento-z3/`.
Referencias: `avances-2026-11-30/herramientas/RESULTADO_4.md` (`H4R`, modelo de fichas), `RESULTADO_2.md` (`H2R`, Teorema L4), `RESULTADO_3.md` (`H3R`, Teorema C4), `teorema-h-recta-maxima/RESULTADO_8.md` (`R8`, Teorema W2).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| MET | Método de cubrimiento perezoso: construcciones con región de validez lineal y z3 como juez | Método. Implementado y validado con ideales 3D explícitos |
| RED | Reducciones R1 (puntos libres), R2 (anfitrión de peso 0 = punto ausente) y R3 (simetría de cámaras) | R1 y R3 probadas en §3. R2 probada en §3 y controlada con 199 ideales explícitos |
| L4X | Todos los tipos con `|R| ≤ 4`: cuadrángulo con 0, 1, 2 y 3 fusiones, `K1`, triángulo y casos colineales | **Cubierto por cómputo.** Control cruzado completo del Teorema L4 de `H2R` |
| GP4F | Cuadrángulo con 3 fusiones (tipo Fano) y todo peso | **Cubierto por cómputo** (30 construcciones). Coincide con el Teorema L4 de `H2R` |
| K1 | Terna colineal más un punto (`|R| = 4`) y todo peso | **Cubierto por cómputo** (45 construcciones). Coincide con el Teorema L4 de `H2R` |
| C4 | Cuatro colineales más un punto (`|R| = 5`) y todo peso | **Cubierto por cómputo** (658 construcciones, 5 cámaras). Coincide con el Teorema C4 de `H3R` |
| L5 | Tipos `GP5` con 3 a 5 fusiones, `C3a` y `C3b` | **Abierto.** El método no cerró ninguna cámara difícil en el tiempo probado (§5) |

Los tres casos cubiertos ya estaban probados sin computadora. Acá sirven como control cruzado del método y de esas pruebas.
El verificador independiente `verificar_cubrimiento.py` aprobó los certificados (§4). No declaro ningún teorema nuevo en esta carpeta.

## 1. Idea

Fijá la **configuración**: los puntos de `R`, las rectas de `R` y el punto de `L` de cada recta de `R` (su anfitrión).
Todos los anfitriones están presentes. No hay puntos libres.
Los pesos son variables reales: `r_0, …, r_{k−1} > 0` para `R` y `h_0, …, h_{nh−1} > 0` para los anfitriones.

Cada **construcción** es un objeto combinatorio fijo. Su validez es una conjunción de desigualdades lineales en los pesos: un cono cerrado.
El programa mantiene una lista de conos. Le pregunta a z3 por un punto positivo fuera de todos.
Si z3 lo encuentra, el programa busca una construcción válida en ese punto y agrega su cono.
Si z3 responde `unsat`, los conos cubren todos los pesos positivos. Por ser cerrados, cubren también los pesos `≥ 0`.

## 2. Familias de construcciones

- **A (fichas).** Pila `(P1)` de mismo orden `(σ, ω)`. Cono: condición `(F)` de `H4R`. No usa pesos de `L`.
- **A2 (arena).** Pila `(P1)` general: un orden de clases por etapa. La búsqueda usa z3 con el Lema de cobertura de `H4R`.
  Cono: para cada corte `l'` de `π_{s+1}`, un corte fijo `l` de `π_s` con `l' ≤ l ≤ l' + a(r_{s+1})`.
- **C (W2 más fichas).** Teorema W2 de `R8` con `p_1, p_2 ∈ R` y una pila de mismo orden sobre `N'' = L ∪ (R ∖ {p_1, p_2})`.
  Cono: `(F)` de la pila, más las ventanas `C_s ≤ a(S_s) ≤ C_s + f_s` y `C_s ≤ a(T_s) ≤ C_s + u_s`.
  `S_s` y `T_s` son conjuntos anidados de rayos de `p_2` y de `p_1`. `f_s` y `u_s` son la primera y la última clase de `π_s`.

Programas: `cubrir.py` (A y C), `arena.py` (A2), `l5_v2.py` (corrida por cámaras), `l5_v3.py` (variante con regiones exactas; z3 se vuelve lento).

## 3. Reducciones

**R1 (puntos libres).** Si la configuración sin puntos libres admite una construcción A, A2 o C, entonces admite una con puntos libres de cualquier peso.
- A: un punto libre va en cualquier lugar de `ω`. No aparece en `(F)`.
- A2: los puntos libres van al final de cada etapa (Teorema E2 `(P1)` de `H2R`).
- C: el punto libre `v` va en el interior de `ω`. `(F)`, `f_s` y `u_s` no cambian.
  El rayo `{v}` va después de los rayos usados, en los dos órdenes de rayos. Las sumas prefijas usadas no cambian.

**R2 (anfitrión ausente).** Un anfitrión de peso `0` equivale a un punto ausente, si `L` conserva al menos 2 puntos.
- En una pila, una clase de peso `0` no agrega cortes nuevos entre `0` y la masa total. El Lema 4 sigue valiendo para los cortes reales.
- En W2, un rayo de peso `0` no cambia las sumas prefijas. Ninguna ventana usa la suma total de `N''`.
- Control: `ceros.py` construye la geometría sin esos puntos. `199` ideales explícitos, `0` fallas.

**R3 (cámaras).** Sea `G` el grupo de permutaciones de `R` que conserva las rectas de `R` y los grupos de fusión.
Basta cubrir un orden de pesos de `R` por órbita de `G`. Una permutación de `G` lleva construcciones válidas a construcciones válidas.

Con R1, R2 y R3, cubrir las cámaras representantes de una configuración prueba la conjetura de Stanley para toda matroide con esa configuración, todo `|L|` y todo peso.
Las familias A y A2 dan además la Conjetura A literal. La familia C usa 3 ejes.

## 4. Validación de las familias

- `explicito.py`: para cada familia construye `Γ ⊂ N^3` y verifica ideal de orden, pureza y función de Hilbert. `80 + 25` casos por familia (`|R| = 4` y `5`), `0` fallas.
- `ceros.py`: lo mismo con anfitriones de peso `0`, sobre `gp4`, `gp5`, `c3a`, `c3b` y `k1`. `199` casos, `0` fallas.
- Las configuraciones cubiertas coinciden con teoremas ya probados sin computadora.
- **Verificador independiente** `verificar_cubrimiento.py` (registro `verificar_cubrimiento.log`), escrito por un agente separado sin leer los programas de búsqueda.
  Verifica `cert_gp4_0..3.json`, `cert_k1_0.json` y `cert_c4_0.json`: `752` construcciones, `0` fallas.
  - V1: cada cono está contenido en la región exacta de validez de su construcción (z3).
  - V2: cada cámara queda cubierta (z3 `unsat`). Un simplex exacto propio lo confirma en `gp4_*`, `k1_0` y las tres cámaras chicas de `c4_0`.
    En las dos cámaras grandes de `c4_0` (322 y 331 conos) el método exacto no terminó en 60 s. Allí la evidencia es z3 más muestreo.
  - V3: las cámaras representantes cubren todos los órdenes de pesos módulo simetría.
  - V4: `290` ideales 3D explícitos (156 de W2 y 134 de pilas con arena). V5: `78` casos con anfitriones ausentes.

## 5. Resultados y límites

| Configuración | Dimensión | Cámaras | Construcciones | Tiempo |
|---|---|---|---|---|
| Cuadrángulo tipo Fano (`gp4`, clase 3) | 7 | 1 | 30 (3 A, 9 C, 18 A2) | 0,5 s |
| `K1` | 8 | 4 | 45 | 0,4 s |
| `C4` | 10 | 5 | 658 (13 A, 445 C, 200 A2) | 140 s |
| `GP5` tipo Fano más un punto (clase 4), cámara con el punto extra más liviano | 12 | 1 de 5 | más de 800 sin cerrar | cortado a los 160 s |
| `C3b` sin fusiones (clase 0), cámara con el vértice común más pesado | 11 | 1 de 15 | más de 3.600 sin cerrar | cortado a los 1.024 s |

Límite observado: con 11 o más dimensiones, cada cono de la familia C es chico y la cantidad de conos crece mucho.
El tiempo de z3 crece de forma cuadrática con la cantidad de conos: `616 s` de los `1.024 s` en la corrida de `C3b`.
Con el motor actual, cubrir una cámara difícil con más de `10^4` conos no es viable.
La variante `l5_v3.py` usa la región exacta de cada construcción. Baja la cantidad, pero z3 tarda cada vez más.

Medición del árbol de cortes con programación lineal (`arbol_lp.py`): 283 hojas en el tipo Fano (30 conos con z3) y 1.490 hojas en la cámara difícil de `K1` (35 conos con z3).
El árbol parte cada celda por cada desigualdad violada y produce muchas más piezas. Tampoco escala tal como está.

Ideas para seguir (no probadas):
- Elegir la construcción C con más holgura no ayudó: en una cámara de `C4` subió de 322 a 580 construcciones (`robusto.py`).
- Un árbol de cortes necesita una regla de corte mejor que la probada en `arbol_lp.py` (ver la medición de arriba).
- Probar un lema de absorción para la familia C. Para A y A2 el punto más liviano con rectas privadas se absorbe (`H4R` §3). Para C no es automático.
- Reescribir la búsqueda de la familia C en C++. Hoy domina el tiempo.

## 6. Cómo correr

```
python3 l5_v2.py gp4 3 600      # cuadrángulo tipo Fano
python3 l5_v2.py k1 0 600
python3 l5_v2.py c4 0 600
python3 l5_v2.py gp5 4 3600     # clase abierta; no termina en ese tiempo
python3 explicito.py 4 80 ; python3 explicito.py 5 25 ; python3 ceros.py 14
```

El segundo argumento es el índice de la clase de patrones. El tercero es el tope de segundos por cámara.
Los certificados quedan en `cert_<tipo>_<clase>.json`. Los archivos `fichas*.py`, `simb*.py` y `tabla*.py` son la exploración que produjo las tablas de `H4R`.
