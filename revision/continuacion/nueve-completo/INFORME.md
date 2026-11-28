# Verificación independiente: nueve clases paralelas

## Enunciado

Sea `M` una matroide de corrango 3 sin colazos.
Suponé que `M*` tiene a lo sumo 9 clases paralelas.
Los tamaños de las clases son arbitrarios.
Entonces el h-vector de `M` es una O-sucesión pura.

## Veredicto

**Verificado por completo con código independiente.**

- Generé los espacios lineales de rango 3 de 3 a 9 puntos. Coinciden con OEIS y con el repositorio.
- Cada uno de los 50.166.353 pares (espacio de 9 puntos, órbita de órdenes) tiene tipo verificado.
  Lo mismo vale para 3 a 8 puntos. Pasaron todos, fallaron 0, sin decidir 0.
- La ruta usa solo el Teorema 1 y los Lemas 1 a 5 de RESULTADO.md, revisados a mano.
- No dependo de `domlabel.cpp`, z3 ni la continuación.
- Por muestra: la reconstrucción explícita del ideal para vectores de pesos concretos.
  La cobertura de todos los pesos sale del argumento simbólico, comprobado en cada certificado.

Hueco I8: cerrado. Las rectas de seis o más puntos dejan a lo sumo cuatro exteriores.
CUATRO_EXTERIORES y MARCO_SIN_INTERIOR las cubren.
Además lo probé por cómputo propio, y también la recta de cinco, para todos los pesos.

## 1. Argumento de cobertura

Elegí la ruta de la versión 1.0, método 1.
Esa ruta cubre el teorema con un solo cómputo finito.
La ruta de la continuación necesita ocho teoremas previos (sección 6).

Pasos:

1. Sea `N = M*`. `N` tiene rango 3 y no tiene lazos.
   Depende de la dualidad de matroides (hecho estándar).
2. Sea `S` la simplificación de `N`. `S` es un espacio lineal de rango 3 con `m` puntos.
   Vale `3 ≤ m ≤ 9`. El peso `a_p ≥ 1` de cada punto es el tamaño de su clase.
3. El h-vector de `M` cumple `Σ h_i x^(r−i) = T_M(x,1) = T_N(1,x)`, con `r = n − 3`.
   Depende de dos hechos estándar: la fórmula de Björner y `T_M(x,y) = T_(M*)(y,x)`.
4. Teorema 1 de RESULTADO.md §3: una pila anidada de `(S, a)` da un multicomplejo puro.
   Ese multicomplejo tiene `h_i` elementos de grado `i`.
   Entonces `h` es O-sucesión pura. Depende de los Lemas 1, 2 y 3.
   Revisé la prueba a mano. Además la controlé por cómputo (sección 3).
5. Lema 4 (§4): `E_(s+1) ⊆ E_s` equivale a una ventana por corte: `l' ≤ l ≤ l' + a_(j')`.
   Con `L ⊔ U = L' ⊔ U' ⊔ {j'}`, la ventana equivale a `a(L') ≤ a(L)` y `a(U') ≤ a(U)`.
6. Fijá un orden total `σ` de los puntos con pesos no crecientes.
   Todo vector de pesos tiene un orden así. Los empates admiten cualquier desempate.
7. Lema 5 (§5): si `B` está dominado por `A`, entonces `a(B) ≤ a(A)`.
   Prueba: `a = Σ_k (a_k − a_(k+1)) · 1_[k]`, con coeficientes no negativos.
   Entonces el cono de pesos del orden está generado por los indicadores de prefijos.
   Una desigualdad lineal válida en cada generador vale en todo el cono.
8. Un tipo de pila anidado por dominancia para `σ` es anidado para todo peso del cono de `σ`.
   Eso incluye los bordes del cono: empates y pesos iguales.
9. Si `g` es un automorfismo de `S`, el tipo `g(T)` sirve para el orden `g∘σ`.
   Entonces basta un tipo por órbita de órdenes.
10. El certificado propio da un tipo para cada órbita de órdenes de cada espacio.
    El verificador recorre los `m!` órdenes de cada espacio y comprueba la cobertura.
11. El catálogo contiene todos los espacios lineales de rango 3 con `3 ≤ m ≤ 9`.
    Prueba: entradas no isomorfas dos a dos, y `Σ m!/|Aut|` igual al conteo directo de etiquetados.

Con 1 a 11, todo `(S, a)` tiene una pila anidada. El paso 4 cierra el teorema.

Dependencias de teoremas previos: solo el Teorema 1 y los Lemas 1 a 5 de RESULTADO.md.
No uso z3, `domlabel.cpp`, ni ningún resultado de la continuación.

## 2. Catálogo propio

Programa: `generar.cpp`. Registro: `generar.log`.

- Método: agregar un punto a cada espacio de `m − 1` puntos.
- Las rectas por el punto nuevo extienden rectas viejas disjuntas dos a dos.
- Forma canónica: refinamiento de colores por rectas y mínimo sobre las permutaciones de cada celda.

| `m` | Rango 3, salvo isomorfismo | Etiquetados de rango 3 | OEIS A001200 − 1 | OEIS A056642 − 1 |
|---|---:|---:|---:|---:|
| 3 | 1 | 1 | 1 | 1 |
| 4 | 2 | 5 | 2 | 5 |
| 5 | 4 | 31 | 4 | 31 |
| 6 | 9 | 352 | 9 | 352 |
| 7 | 23 | 8.389 | 23 | 8.389 |
| 8 | 68 | 433.038 | 68 | 433.038 |
| 9 | 383 | 50.166.353 | 383 | 50.166.353 |
| 10 | 5.249 | 13.480.967.629 | 5.249 | 13.480.967.629 |

- Las cantidades coinciden con OEIS y con RESULTADO.md §7.
- `comparar_catalogo.py` pasa `catalog3_10.pkl` por la forma canónica propia.
  Los conjuntos coinciden para cada `m` de 3 a 10 (`comparar_catalogo.log`).
- El verificador final repite el control sin el generador:
  forma canónica por fuerza bruta sobre las `m!` permutaciones, y conteo directo de etiquetados.

## 3. Verificador y resultados

### Programas

- `buscar.cpp`: busca un tipo anidado por dominancia para cada órbita de órdenes.
  Escribe los certificados en `cert/`: tabla de tipos (`.tipos`) e índice por órbita (`.idx`).
- `verificar.cpp`: control final. No comparte código con el buscador ni con el repositorio.
  Para cada espacio comprueba los axiomas de espacio lineal y el rango 3.
  Calcula `Aut` por fuerza bruta. Recorre los `m!` órdenes en orden lexicográfico.
  Cada orden sin cubrir exige un tipo del certificado.
  Comprueba el tipo contra la definición de pila:
  centro en `Q_s`, `Q_s` de rango 3, clases iguales a las rectas por el centro, al menos dos clases,
  resto final colineal.
  Comprueba la dominancia con conteos de prefijos, sin tablas.
  Después marca la órbita del orden por `Aut`. Al final exige los `m!` órdenes cubiertos.
- `gamma.cpp`: reconstruye el ideal `Γ` de cada tipo de la tabla.
  Usa el primer orden que lo emplea, con dos vectores de pesos:
  interior estricto `a(σ_i) = m − i` y borde con todos los pesos 1.
  Comprueba cierre por divisores, pureza y cuenta por grado.
  Calcula `h` desde `T_N(1,x) = Σ_(A generador) (x−1)^(|A|−3)`, agrupado por soporte.
- `numerico.py`: control en Python sobre muestras exportadas por el verificador.
  Cada muestra lleva un tipo trasladado por un automorfismo al azar.
  Prueba ocho vectores del cono: dos con pesos iguales (borde), dos estrictos (interior),
  dos con empates (borde) y dos muy desparejos.
  Comprueba `E_(s+1) ⊆ E_s` como conjuntos, cierre, pureza y `h`.
  Calcula `h` de `M = N*` desde sus independientes: complementos de generadores de `N`.
  No usa la fórmula de Tutte ni los Lemas 1 a 3.

### Condición simbólica

Cada certificado vale para un cono: los pesos no crecientes a lo largo del orden.
La condición simbólica es la ventana del paso 5 en cada generador del cono.
Los generadores son los indicadores de prefijos (paso 7).
En un indicador de prefijo, `a(B) ≤ a(A)` es un conteo de prefijos.
El verificador comprueba exactamente esos conteos, para cada corte y cada etapa.
Las instancias numéricas confirman la condición dentro del cono y en su borde.

### Resultados

| `m` | Órbitas (certificados) | Pasaron | Fallaron | Sin decidir | Tipos distintos | Ideales reconstruidos |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 0 | 0 | 1 | 1 |
| 4 | 5 | 5 | 0 | 0 | 2 | 2 |
| 5 | 31 | 31 | 0 | 0 | 6 | 6 |
| 6 | 352 | 352 | 0 | 0 | 15 | 15 |
| 7 | 8.389 | 8.389 | 0 | 0 | 92 | 92 |
| 8 | 433.038 | 433.038 | 0 | 0 | 1.221 | 1.221 |
| 9 | 50.166.353 | 50.166.353 | 0 | 0 | 244.690 | 244.690 |

- Órdenes totales cubiertos: 139.006.080 para `m = 9` (383 · 9!).
- `gamma.cpp`: 246.027 tipos, cada uno con dos vectores de pesos, sin fallas.
- `numerico.py`: 111.544 vectores de pesos sobre 13.943 muestras, sin fallas.
  Por clase: 27.886 con pesos iguales, 27.886 estrictos, 27.886 con empates, 27.886 desparejos.
- Controles negativos (`negativos/`): invertí clases en 200 tipos y borré 100 índices.
  El verificador detectó errores de dominancia y órdenes sin cubrir.
  `gamma.cpp` detectó 186 ideales no cerrados.

Registros: `buscar_m9.log`, `verificar_m9.log`, `gamma_m9.log`, `numerico_*.log`.

Qué quedó por muestra:

- La dominancia y la cobertura están comprobadas para todas las órbitas.
- La reconstrucción explícita de `Γ` está hecha para cada tipo, con dos vectores de pesos.
  No la hice para cada órbita ni para cada vector del cono.
  No hace falta: la dominancia más los pasos 4 a 8 la implican para todo el cono.

## 4. Material de la continuación

Qué afirman los 26.208 certificados (`local/recta_nueve.cert.gz`):

- Cubren solo el teorema N9: nueve puntos y una recta `A` de exactamente cuatro puntos.
- Hay 12.338 representantes: incidencias de cinco exteriores con orden de pesos exterior fijo.
- 12.023 representantes tienen una pila válida en un cono parcial.
  Ese cono tiene nueve generadores: cinco prefijos exteriores y cuatro indicadores de `A`.
- Los 315 restantes usan los `9!/5! = 3.024` órdenes totales compatibles.
  Hay una pila válida por orden: 952.560 conos.
- La validez de cada pila es la misma ventana del paso 5, evaluada en los generadores.

El corolario "hasta nueve clases" de la continuación agrega otras ramas:

- recta mayor `h ≥ 5`, o `h = 4` con hasta ocho puntos: CUATRO_EXTERIORES y MARCO_SIN_INTERIOR;
- `h = 4` con nueve puntos: N9 (los 26.208 certificados);
- `h ≤ 3` y hasta ocho clases pesadas: OCHO_PESOS_Y_FONDO;
- `h ≤ 3` y nueve clases pesadas: NUEVE_OCHO_TRIPLES_Y_FONDO, NUEVE_CON_POCAS_TRIPLES,
  NUEVE_TRIPLES_NO_REGULARES y NUEVE_CON_DIEZ_TRIPLES.

No reverifiqué los 26.208 certificados uno por uno.
No hace falta: el cómputo propio cubre todos los espacios de hasta 9 puntos.
En particular cubre los de N9, para todos los órdenes totales.
Tampoco reverifiqué los siete teoremas previos del corolario.
El teorema no depende de ellos en la ruta elegida.

## 5. Hueco I8

Decisión: las rectas de seis o más puntos quedan cubiertas. Falta un paso de conteo.

### Paso faltante

**Lema.** Sea `S` la simplificación del dual, con diez puntos.
Sea `A` una recta de `S` con `|A| ≥ 6`.
Entonces el h-vector admite un ideal puro, con pesos positivos arbitrarios.

*Prueba.* Los puntos fuera de `A` son `e = 10 − |A|`.
Vale `1 ≤ e ≤ 4`: `e ≥ 1` porque `S` tiene rango 3.
Si `e = 4`, se aplica CUATRO_EXTERIORES: `A` contiene todas las clases salvo cuatro.
Si `e ≤ 3`, se aplica MARCO_SIN_INTERIOR: `A` contiene todos los puntos salvo hasta tres.
Ambos teoremas admiten cualquier cantidad de clases sobre la recta y pesos independientes.
Los pesos 1 o 2 de D10b son un caso particular. □

Con D10a para `|A| = 5`, la frase de D10b "longitud al menos cinco" queda justificada.
Dependencias del lema: CUATRO_EXTERIORES y MARCO_SIN_INTERIOR.
MARCO_SIN_INTERIOR usa además el teorema BLOQUES y la construcción para haces.

### Prueba independiente del lema por cómputo

Corrí el método de la sección 3 sobre los espacios de diez puntos con recta mayor de seis a nueve.

| Recta mayor | Espacios | Órbitas de órdenes |
|---|---:|---:|
| 6 | 31 | 5.993.820 |
| 7 | 6 | 43.920 |
| 8 | 2 | 405 |
| 9 | 1 | 10 |
| Total | 40 | 6.038.155 |

Las 6.038.155 órbitas tienen tipo anidado por dominancia. El verificador las aprobó todas.
No hubo fallas ni casos sin decidir.
Entonces el lema vale sin CUATRO_EXTERIORES ni MARCO_SIN_INTERIOR, para todos los pesos.
Registros: `buscar_m10_r6.log`, `verificar_m10_r6.log`, `gamma_m10_r6.log`, `numerico_m10_r6.log`.

Controles del ideal para recta mayor ≥ 6: `gamma.cpp` reconstruyó los 5.145 tipos, sin fallas.
`numerico.py` probó 1.224 vectores sobre 153 muestras, sin fallas.

### Recta de cinco puntos (caso D10a)

Corrí el mismo método sobre los 290 espacios de diez puntos con recta mayor de cinco.
Hay 454.275.108 órbitas de órdenes. Todas tienen tipo anidado por dominancia.
El verificador las aprobó todas, sin fallas ni casos sin decidir.
Una parte superó 65.535 tipos por espacio. La repetí con índices de 32 bits (`buscar32`, `verificar32`).
Para este caso no reconstruí cada ideal: hay 3.049.194 tipos.
El control numérico probó 8.160 vectores sobre 1.020 muestras, sin fallas (`numerico_m10_r5.log`).

Consecuencia: diez clases con una recta de cinco o más puntos tienen ideal puro, con pesos arbitrarios.
Esta prueba no usa D10a, AN4, N9, CUATRO_EXTERIORES ni MARCO_SIN_INTERIOR.
Registros: `buscar_m10_r5.log`, `buscar_m10_r5b.log`, `verificar_m10_r5.log`, `verificar_m10_r5b.log`.

## 6. Reproducción

Ejecutá desde esta carpeta. Requiere un compilador C++17 y Python 3.

```sh
c++ -std=c++17 -O3 -o generar generar.cpp && ./generar 10        # catálogos, 1 min
python3 -I comparar_catalogo.py ../../..                          # contra catalog3_10.pkl
c++ -std=c++17 -O3 -o buscar buscar.cpp
c++ -std=c++17 -O3 -o verificar verificar.cpp
c++ -std=c++17 -O3 -o gamma gamma.cpp
for m in 3 4 5 6 7 8; do ./buscar $m 1 0 cert/m$m; ./verificar $m cert/m$m 1 1 0 30 muestras_m$m.txt; ./gamma $m cert/m$m 1; done
./correr_m9.sh && ./verificar_m9.sh && ./gamma_m9.sh               # 9 puntos, minutos
./numerico_todo.sh                                                # control numérico
./correr_m10.sh 6 9                                               # I8, recta ≥ 6
```

La recta de cinco usa `./correr_m10.sh 5 5` y `correr_m10_r5_resto.sh`.
Compilá `buscar32` y `verificar32` con `-DIDX32`.
Los certificados de diez puntos con recta de cinco están comprimidos en `cert/*.gz`.
Descomprimilos antes de verificar.

## Supuestos de confianza

- Hechos estándar: dualidad, `T_M(x,y) = T_(M*)(y,x)` y la relación entre h-vector y Tutte.
  `numerico.py` evita los dos últimos: calcula `h` desde los independientes de `M`.
- Teorema 1 y Lemas 1 a 5 de RESULTADO.md. Los revisé a mano.
  `gamma.cpp` y `numerico.py` los confirman en 623.272 ideales reconstruidos.
- El compilador y el hardware.
- Escribí el buscador y el verificador yo mismo. Ningún humano los revisó.
