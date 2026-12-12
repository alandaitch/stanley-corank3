# PG(2,3): Conjetura A en 11, 12 y 13 puntos

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/pg23/`.
Abreviaturas:

- `R`: `RESULTADO.md` de la raíz. Pila: §2. Teorema 1: §3. Lema 4: §4. Dominancia: §5. Conjeturas: §8.
- `D10`: `avances-2026-11-30/diez-clases/RESULTADO.md`. Contiene el Teorema D y el Lema C.
- `P11`: `PG(2,3)` menos dos puntos. `P12`: menos un punto. `P13`: el plano completo.
- Orden: orden total de los puntos con pesos no crecientes.
- Órbita: órbita de órdenes bajo `Aut`. Representante: el orden menor de su órbita.
- Numeración: la de `continuacion-ponderada/geometry/CONO_PG13.md`.
  Cada punto tiene primera coordenada no nula igual a 1. Las ternas van en orden lexicográfico.
  `P12` quita el punto 12. `P11` quita los puntos 11 y 12.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| T11 | Teorema P11: `P11` admite una pila anidada para todo vector de pesos `a ≥ 1`. | **Probado por cómputo** |
| C11 | Corolario P11: Stanley vale en corrango 3 si la simplificación de `M*` está en `PG(2,3)` con a lo sumo 11 puntos. | **Probado por cómputo**. Usa además el Teorema D, el Teorema 2 y el Teorema 1 de `R` |
| LE | Lema E: un tipo con certificado de cobertura por corte es anidado en todo peso de su orden. | Probado sin computadora |
| AUT | `|Aut|` vale 72, 432 y 5.616. Las órbitas son 554.400, 1.108.800 y 1.108.800. | Probado por cómputo, con dos métodos |
| B | Conjetura B de `R` en `P11`, `P12` y `P13`. | **Falso**. Falla en 70.205, 826.504 y 1.093.101 órbitas. Búsqueda exhaustiva de `buscar_pg`. Otro programa la confirma por muestra (§4) |
| A12p | Conjetura A en `P12` para los pesos con algún orden en las 294.946 órbitas certificadas (26,6 % de 1.108.800). | Probado por cómputo |
| A12 | Conjetura A en `P12`. | **Abierto**. Faltan árboles para 813.854 órbitas. La caza no halló contraejemplos |
| A13p | Conjetura A en `P13` para los pesos con algún orden en las 17.238 órbitas certificadas (1,6 % de 1.108.800). | Probado por cómputo |
| A13 | Conjetura A en `P13`. | **Abierto**. Faltan árboles para 1.091.562 órbitas. La caza no halló contraejemplos |
| EV | Conjetura A en pesos concretos de `P12` y `P13`: 15.258.192 vectores al azar. | **Evidencia**. Todos tienen pila anidada. 0 contraejemplos |
| EV2 | Árboles en muestras al azar: 1.832 órbitas de `P12` y 26 de `P13`. | **Evidencia** del método. Todos verificados (ya contados en A12p y A13p) |
| CT | Corolario completo: simplificación de `M*` incluida en `PG(2,3)`. | **Probado por cómputo para la conjetura de Stanley** (actualización del 3 de diciembre de 2026). `P12`: Teorema P12 en [`ec/RESULTADO.md`](ec/RESULTADO.md) §11. `P13`: Teorema P13-Stanley, con pilas en 3 ejes, en [`w2/RESULTADO.md`](w2/RESULTADO.md) §7. La Conjetura A en `P13` (fila A13) sigue abierta |

Lectura corta.

- `P11` queda probado. Un programa distinto del constructor verificó cada certificado.
- El corolario cubre toda restricción de `PG(2,3)` con a lo sumo 11 puntos.
- `P12` y `P13` quedaban abiertos al escribir esta nota. Actualización del 3 de diciembre de 2026: `P12` quedó cerrado en `ec/` y la conjetura de Stanley en `P13` quedó cerrada en `w2/` (3 ejes). La Conjetura A en `P13` sigue abierta.
- La dominancia casi nunca alcanza en `PG(2,3)`. Falla en el 12,7 %, el 74,5 % y el 98,6 % de las órbitas.
- Un árbol de `P11` tiene 15,9 hojas en promedio. En las muestras, `P12` ronda 79 hojas y `P13` ronda 590.
- La caza en 16.417.652 vectores de pesos no encontró contraejemplos.
- En `P12` y `P13` cuento como certificadas las órbitas de las fases 1 y 2a.
  Sumo las órbitas con árbol en las muestras.

## 1. Enunciados

**Teorema P11.** Sea `N` el espacio lineal `PG(2,3)` menos dos puntos.
Sea `a` un vector de enteros `a_p ≥ 1`. Entonces `(N, a)` admite una pila anidada (`R` §2).

**Corolario P11.** Sea `M` una matroide de corrango 3.
Suponé que la simplificación de `M*` es una restricción de `PG(2,3)`.
Suponé además que tiene a lo sumo 11 puntos.
Entonces el h-vector de `M` es una O-sucesión pura. Las clases paralelas tienen tamaño arbitrario.

*Prueba del corolario.* Quitá los colazos de `M`. No cambian el h-vector.
Entonces `N = M*` no tiene lazos y tiene rango 3. Su simplificación tiene `m ≤ 11` puntos.
Con `m ≤ 9` vale el Teorema 2 de `R`. Con `m = 10` vale el Teorema D de `D10`.
Con `m = 11` la simplificación es `PG(2,3)` menos dos puntos. `PGL(3,3)` es 2-transitivo en los puntos.
Entonces vale el Teorema P11.
El Teorema 1 de `R` convierte la pila anidada en un ideal de orden puro. ∎

**Lema E.** Fijá un espacio `N`, un orden `s` y un tipo de pila `T`.
Tomá una etapa `t ≥ 1` y un corte nuevo `(L', U')` de esa etapa.
Sean `(L_w, U_w)`, `w < r`, los cortes de la etapa `t − 1`.
Definí `f_w = c(L_w) − c(L')` y `g_w = c(U_w) − c(U')`. Las coordenadas `d` son las de `D10` §2.1.
Una selección `σ` elige una forma `φ_w ∈ {f_w, g_w}` para cada testigo.
Suponé que cada selección tiene números `λ_w ≥ 0`, no todos nulos.
Esos `λ` cumplen `Σ_w λ_w φ_w ≥ 0` en cada coeficiente.
Suponé eso para todo corte nuevo de toda etapa.
Entonces `T` es anidado en todo vector de pesos con orden `s`.

*Prueba.* Tomá pesos `a` con orden `s`. Entonces `d ≥ 0`. Fijá un corte nuevo.
Suponé que ningún testigo cumple `f_w(d) ≥ 0` y `g_w(d) ≥ 0`.
Elegí para cada `w` una forma `φ_w` con `φ_w(d) < 0`. Esa elección es una selección.
Entonces `Σ_w λ_w φ_w(d) < 0`, porque `λ ≥ 0` y `λ ≠ 0`.
Los coeficientes de `Σ_w λ_w φ_w` son `≥ 0`. Además `d ≥ 0`. Entonces la suma vale `≥ 0`.
La contradicción da un testigo que cumple la ventana del Lema 4 de `R`.
Vale para cada corte nuevo. Entonces `T` es anidado en `a`. ∎

- Un testigo con `f_w, g_w ≥ 0` es la dominancia de `R` §5. Su certificado es `λ = e_w`.
- El Lema E cubre el cono cerrado `d ≥ 0`. Los empates quedan incluidos.
- El Lema C de `D10` usa un testigo fijo por hoja. El Lema E permite cambiar de testigo dentro del cono.

*Prueba del Teorema P11.*

1. Ordená los puntos por peso. Desempatá de cualquier forma. Sale un orden `s`.
2. `s` está en la órbita de un representante `s_0`: `s = g ∘ s_0` con `g ∈ Aut(N)` (§3.1).
3. `s_0` tiene un tipo por dominancia: 484.195 órbitas (`R` §5).
4. Si no lo tiene, tiene un tipo del Lema E: 12.232 órbitas.
5. Si tampoco lo tiene, tiene un árbol del Lema C de `D10`: 57.973 órbitas.
6. Trasladá el certificado por `g`. Un automorfismo conserva clases, cortes y rangos.
7. El certificado trasladado da una pila anidada para `a`. ∎

## 2. Método

### 2.1 Fase 1: órbitas y dominancia

Programa: `buscar_pg.cpp`. Generaliza `diez-clases/buscar_diez.cpp`.

1. Generá `PG(2,3)` desde las ternas. Las rectas son núcleos de formas lineales.
2. Calculá `Aut` por vuelta atrás. Un automorfismo conserva las ternas colineales.
3. Enumerá los representantes con una cadena de estabilizadores.
   Un prefijo canónico `p` admite `x` si `x` es mínimo en su órbita.
   Esa órbita es bajo el estabilizador de `p`.
4. Para cada representante, probá los 128 tipos usados más recientemente.
5. Si fallan, buscá en profundidad un tipo anidado por dominancia. Guardá los estados fallidos.
6. Si la búsqueda termina sin tipo, la órbita queda **aplazada**.

Ninguna búsqueda llegó al límite de nodos. Las aplazadas son fallas exhaustivas de la Conjetura B.
`control_fase1_muestra.py` repite la búsqueda con otro programa en una muestra (§4).

### 2.2 Fase 2a: un tipo en todo el cono (Lema E)

Programa: `cubrir_pg.cpp`. Recorre las órbitas aplazadas.

1. Usá la búsqueda de la fase 1. Cambiá la condición de cada corte nuevo.
2. Exigí que todos los cortes de la etapa anterior cubran el corte nuevo (Lema E).
3. Descartá rápido con la dominancia y con 40 vectores `d` de muestra.
4. Para cada selección, buscá `λ` en los vértices del símplex de `λ`. Hay a lo sumo 3 testigos.
5. Guardá el tipo y los `λ` enteros de cada selección.

### 2.3 Fase 2b: árboles de cortes (Lema C)

Programa: `arbol_pg.cpp`. Traduce `diez-clases/construir_conos.py` a C++.

1. Representá cada celda por sus generadores. Usá doble descripción con enteros.
2. Buscá un tipo con testigo fijo válido en todos los generadores. Si existe, la celda es una hoja.
3. Si no existe, tomá `p` = suma de los generadores. Buscá una pila anidada en `p` (Lema 4 en `p`).
4. Cortá la celda con la forma de esa pila más violada en los generadores.
5. En cada hoja, calculá los multiplicadores `μ` con un símplex exacto. Usa fracciones de 128 bits.
6. Si ninguna pila es anidada en `p`, el programa informa `p` como contraejemplo. Nunca pasó.

Los generadores solo guían la búsqueda. La prueba son los multiplicadores. No hizo falta z3.

### 2.4 Caza en pesos concretos

Programa: `cazar_pg.cpp`. Es evidencia, no prueba.

- Tomá cada orden sin tipo del Lema E. Sorteá vectores `d` con muchos ceros.
- Buscá cualquier pila anidada en esos pesos. La búsqueda prueba todos los centros, órdenes de clases y testigos.
- Una búsqueda exhaustiva sin pila sería un contraejemplo a la Conjetura A.

## 3. Resultados

### 3.1 Fase 1

| Espacio | `|Aut|` | Órbitas | Con tipo por dominancia | Aplazadas | Tipos | Búsquedas | Segundos de núcleo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `P11` | 72 | 554.400 | 484.195 | 70.205 | 79.209 | 149.414 | 55 |
| `P12` | 432 | 1.108.800 | 282.296 | 826.504 | 85.868 | 912.372 | 714 |
| `P13` | 5.616 | 1.108.800 | 15.699 | 1.093.101 | 5.477 | 1.098.578 | 1.475 |

- La cantidad de órbitas es `N!/|Aut|`. Los dos cálculos del grupo coinciden (§4).
- La columna "Tipos" suma las tablas de tipos de las 10 partes.
- `P11` tiene 6 rectas de 4 puntos, 6 de 3 y 1 de 2. `P12` tiene 9 de 4 y 4 de 3. `P13` tiene 13 de 4.

### 3.2 Fase 2a

| Espacio | Órbitas aplazadas | Con tipo del Lema E | Sin tipo | Cortes `D` | Cortes `C` | Segundos de núcleo |
|---|---:|---:|---:|---:|---:|---:|
| `P11` | 70.205 | 12.232 | 57.973 | 205.738 | 14.438 | 78 |
| `P12` | 826.504 | 10.818 | 815.686 | 214.010 | 13.168 | 13.013 |
| `P13` | 1.093.101 | 1.513 | 1.091.588 | 34.136 | 2.176 | 3.756 |

- Un corte `D` tiene un testigo por dominancia. Un corte `C` usa varios testigos y sus `λ`.
- "Sin tipo": ningún tipo cumple el Lema E con todos los testigos. La búsqueda fue exhaustiva.

### 3.3 Fase 2b en `P11`

- Las 57.973 órbitas tienen árbol. Ninguna quedó sin certificado.
- Hojas: 923.557. Promedio: 15,9 por órbita. Mediana: 8. Máximo: 1.984. Profundidad máxima: 30.
- Desigualdades requeridas: 33.248.052. Cada una tiene sus multiplicadores.
- Tiempo: 9.689 segundos de núcleo, en 10 partes.
- Los certificados pesan 441 MB. No están en el repositorio. `huellas.txt` guarda su SHA-256.

Ejemplo (`ejemplo_11.txt`). Orden `0 1 2 4 10 5 6 8 3 7 9`. El punto 10 se escribe `a`.
Cada hoja lista sus etapas como `centro: clase | clase | …`.

```
si a4 + a3 ≥ a1:
    hoja: 9: 34 | 16 | 25a | 078; 0: 123 | 456 | a | 78; 1: 23 | 6 | 47a | 58; 2: 48 | 3 | 5a | 67;
          4: 7a | 3 | 56 | 8; 5: a | 37 | 6 | 8; 7: a | 3 | 6 | 8
si no:
    hoja: 3: 49 | 68a | 57 | 012; 1: 69 | 47a | 58 | 02; 0: 456 | 789 | a | 2; 4: 56 | 9 | 7a | 28;
          6: 5 | 9 | 8a | 27; 2: 8 | 59a | 7; 5: 8 | 9a | 7; a: 7 | 8 | 9
```

### 3.4 `P12` y `P13`: muestras de árboles

- Tomé órbitas al azar entre las que no tienen tipo del Lema E. Las semillas están fijas.
- Corrí `arbol_pg` unos 35 minutos por espacio, en 3 a 5 núcleos. Después detuve las corridas.
- Todas las órbitas procesadas tienen árbol. Ninguna búsqueda en un punto interior falló.

| Espacio | Árboles | Hojas | Promedio | Mediana | Máximo | Profundidad máxima | Segundos de núcleo por árbol |
|---|---:|---:|---:|---:|---:|---:|---:|
| `P12` | 1.832 | 145.109 | 79,2 | 34 | 3.318 | 41 | unos 4 |
| `P13` | 26 | 15.292 | 588,2 | 450 | 1.573 | 32 | entre 50 y 250 |

- `verificar_fase2b.py` aprobó todos los árboles, con 0 errores (`muestras_2b.log`).
  Las desigualdades suman 6.094.578 en `P12` y 734.016 en `P13`.
- Una corrida aparte dio 40 árboles de `P12` en 199 segundos. Dio además 2 árboles de `P13`, con 1.385 y 1.430 hojas.
  Esos 42 árboles también quedaron verificados.
- Los árboles de las muestras no están en el repositorio. `huellas.txt` guarda su SHA-256.

### 3.5 El orden de `CONO_PG13.md`

- `CONO_PG13.md` refuta la Conjetura B con un orden de `P13`.
- Ese orden es `12 2 0 8 11 1 6 10 7 9 5 4 3`.
- Ahí 11 pilas cubren ese orden, con otro método.
- `arbol_pg` da un árbol de 644 hojas y profundidad 26 para ese orden. Tardó 136 segundos.
- `verificar_fase2b.py` lo aprueba: 30.912 desigualdades, 0 errores. Registro: `cono_pg13.log`.
- El árbol está en `cono_pg13_arbol.jsonl.gz` (58 KB).

### 3.6 Caza en pesos concretos

| Espacio | Modo | Vectores | Con pila | Cortadas | Contraejemplos | Nodos máximos |
|---|---:|---:|---:|---:|---:|---:|
| `P11` | 0 | 1.159.460 | 1.159.460 | 0 | 0 | 8.257 |
| `P12` | 0 | 4.078.430 | 4.078.430 | 0 | 0 | 33.342 |
| `P12` | 1 | 2.447.058 | 2.447.058 | 0 | 0 | 36.469 |
| `P13` | 0 | 5.457.940 | 5.457.940 | 0 | 0 | 104.966 |
| `P13` | 1 | 3.274.764 | 3.274.764 | 0 | 0 | 105.662 |

- Modo 0: `d_k ≤ 6`, con 40 % de ceros. Modo 1: `d_k ≤ 40`, con 50 % de ceros.
- Vectores por orden: 20 en `P11`, 5 en modo 0 y 3 en modo 1.
- `P11` sirve de control: ya está probado.
- Es evidencia. Una región mala chica puede escapar al muestreo.

## 4. Controles

| Control | Programa | Resultado | Registro |
|---|---|---|---|
| Fase 1 completa | `verificar_fase1.cpp`, de otro agente | `|G|` por matrices y por vuelta atrás: 72, 432, 5.616. Registros distintos y mínimos. Total `N!/|G|`. Tipos válidos y anidados por dominancia. Sin tipo = aplazadas. 0 errores | `verificar_fase1_11.log`, `_12.log`, `_13.log` |
| Fase 1 ante errores sembrados | `verificar_fase1.cpp` | Detecta 20 de 20 en cada `N` | los mismos |
| Fase 1 por muestra, búsqueda propia | `control_fase1_muestra.py`, adapta `diez-clases/control_coordinador_fase1.py` | 5.600 órdenes al azar o aplazados, 0 desacuerdos. En 3.763 órdenes aplazados la búsqueda propia tampoco halla tipo | `control_fase1_muestra.log` |
| Fase 2a completa | `verificar_fase2a.py`, de otro agente | 12.232, 10.818 y 1.513 tipos correctos. Órdenes iguales a las aplazadas. 0 errores. Detecta los errores sembrados | `verificar_fase2a_11.log`, `_12.log`, `_13.log` |
| Fase 2b de `P11`, exacta | `verificar_fase2b.py` | 57.973 árboles, 923.557 hojas, 33.248.052 desigualdades, 0 errores | `fase2b_verificar_11.log` |
| Fase 2b de `P11`, lista y órbitas | `verificar_fase2b.py --lista` | Lista igual a las órbitas sin tipo del Lema E. `|Aut|` = 72. Órbitas disjuntas: 4.174.056 órdenes | `fase2b_verificar_11.log` |
| Verificador 2b ante errores sembrados | `negativos_fase2b.py` | Rechaza 300 de 300 en cuatro clases: multiplicador borrado, clase falsa, centro cambiado, rama borrada | `negativos_fase2b.log` |
| Multicomplejos explícitos | `control_ideales.py` | 6.281 vectores de pesos: tipos de la fase 1, tipos del Lema E y hojas de árboles, en los tres espacios. Ideal de orden, pureza y función de Hilbert correctos. 0 fallas | `control_ideales.log` |
| Fórmula de `h` | `control_ideales.py` | La fórmula del numerador coincide con `T_N(1,y)` en 456 de 456 vectores | `control_ideales.log` |
| Determinismo | `buscar_pg` y `arbol_pg`, otra vez | Huellas iguales: parte 3 de la fase 1 de `P11` y 100 árboles | `determinismo.log` |
| Muestras de `P12` y `P13` | `verificar_fase2b.py` | 1.832 árboles de `P12` y 26 de `P13`, más 42 de la corrida de tiempo. 0 errores | `muestras_2b.log` |
| Caza en pesos concretos | `cazar_pg.cpp` | 16.417.652 vectores, todos con pila, 0 cortadas | `caza.log` |

Independencia.

- Otro agente escribió `verificar_fase1.cpp` y `verificar_fase2a.py`. No leyó los constructores.
  Recibió solo los formatos y las definiciones.
- `verificar_fase1.cpp` calcula el grupo con matrices sobre GF(3). El buscador usa vuelta atrás.
- `verificar_fase2b.py` copia la lógica de `diez-clases/control_coordinador_fase2.py`.
  Ese verificador es de la sesión coordinadora. No importa el constructor ni usa z3.
- Yo escribí `arbol_pg.cpp` y adapté el verificador. La lógica de control es la del coordinador.
- `control_ideales.py` arma el conjunto de monomios. No usa el Teorema 1 ni el Lema 4.
  Compara la función de Hilbert con la fórmula del numerador.
  Valida esa fórmula con `T_N(1,y)`, sumada sobre los subconjuntos de rango 3.

## 5. Supuestos de confianza

- Teorema 1 y Lemas 1 a 5 de `R`. Los revisó otro agente. Ningún humano los revisó.
- Lema C de `D10` y Lema E de este archivo. Son argumentos de Farkas directos. Los revisé a mano.
- El agente del verificador 2a también revisó el argumento del Lema E.
- Teorema D de `D10` y Teorema 2 de `R`. El corolario los usa con 10 puntos o menos.
- Corrección de los tres verificadores. Los controles negativos detectan errores sembrados.
- El compilador, el intérprete y el hardware.
- Los certificados no están guardados. Los programas los regeneran. Las huellas permiten compararlos.

## 6. Qué queda abierto

- **`P12`.** Faltan árboles para 813.854 órbitas. A unos 4 segundos por árbol, harían falta unos 3·10⁶ segundos de núcleo.
  Son unos 38 días de un núcleo, o 4 días en 10 núcleos. El método actual alcanza con más máquina.
- **`P13`.** Faltan árboles para 1.091.562 órbitas. A 50 a 250 segundos por árbol, harían falta unos 10⁸ segundos de núcleo.
  Son varios años de un núcleo. Hace falta otro método.
- **Corolario completo.** Depende de `P12` y `P13`.
- **Método.** Un árbol trabaja dentro del cono de un orden. La región de un tipo abarca muchos órdenes.
  Probé un árbol global en coordenadas `a`, sobre todo el ortante de `P11`.
  Superó 2.000 hojas y llegó al tope de profundidad 45. Ahí se detuvo. No sirve con estos parámetros.
- **Otras ideas.** Una hoja podría usar el Lema E con las formas del camino.
  Así el testigo cambia dentro de la celda. Los árboles serían más chicos. No lo implementé.
- **Revisión.** Ningún humano revisó los programas ni el Lema E.

## 7. Reproducción

Requiere un compilador C++17 y Python 3. No requiere z3.
Ejecutá desde un directorio de trabajo `W` fuera del repositorio.

```sh
D=avances-2026-11-30/pg23
for p in buscar_pg cubrir_pg arbol_pg cazar_pg verificar_fase1; do c++ -std=c++17 -O3 -o $W/$p $D/$p.cpp; done
bash $D/correr_fase1.sh $W 11 10 5            # fase 1 y fase 2a de P11; para 12 y 13 usá kp = 6
cat $W/f11/c*.txt | grep ^SIN > $W/f11/sin_todos.txt
bash $D/correr_fase2b.sh $W 11 10             # fase 2b de P11
bash $D/correr_caza.sh $W 12 5 2 0            # caza en pesos concretos (modo 0)
$W/verificar_fase1 $W/f11 11 v1.log           # verificador de la fase 1
python3 $D/verificar_fase2a.py archivo --N 11 --k 0 --c $W/f11/c0.txt --p $W/f11/p0.fallas --salida r0.json
python3 $D/verificar_fase2a.py juntar --N 11 --datos $W/f11 --parciales r*.json --log v2a.log
python3 $D/verificar_fase2b.py 11 --arboles $W/f11/arbol_0.jsonl      # repetí para las partes 0 a 9
python3 $D/verificar_fase2b.py 11 --lista $W/f11/sin_todos.txt $W/f11/arbol_*.jsonl
python3 $D/negativos_fase2b.py 11 $W/f11/arbol_7.jsonl 300
python3 $D/control_ideales.py 11 2b $W/f11/arbol_2.jsonl 3 400 111
cat $W/f11/p?.fallas > $W/f11/aplazados_todos.txt
(cd $D && python3 control_fase1_muestra.py 11 $W/f11/aplazados_todos.txt 1500 500 5011)
```

- Los programas son deterministas. `huellas.txt` lista el SHA-256 de cada salida.
- Tiempo de `P11`: unas 3 horas de núcleo. Fases 1 y 2a de `P12` y `P13`: unas 5 horas de núcleo.
- `fase1_aplazados_11.txt.gz` y `fase2a_sin_11.txt.gz` permiten comparar las listas sin correr todo.

## 8. Archivos

Programas:

- `buscar_pg.cpp`: fase 1. Órbitas por cadena de estabilizadores y tipos por dominancia.
- `cubrir_pg.cpp`: fase 2a. Tipos del Lema E con certificados `λ`.
- `arbol_pg.cpp`: fase 2b. Árboles del Lema C con multiplicadores exactos.
- `cazar_pg.cpp`: caza de contraejemplos en pesos concretos.
- `verificar_fase1.cpp`, `verificar_fase2a.py`: verificadores independientes, de otro agente.
- `verificar_fase2b.py`: verificador exacto de la fase 2b. `negativos_fase2b.py`: sus controles negativos.
- `control_fase1_muestra.py`: búsqueda propia de tipos por dominancia en una muestra de órdenes.
- `control_ideales.py`: multicomplejos explícitos. `mostrar_ejemplo.py`: árboles en pesos legibles.
- `correr_fase1.sh`, `correr_fase2b.sh`, `correr_caza.sh`: corridas por partes con la cola de la Mac.

Datos y registros:

- `fase1_resumen.log`, `fase2a_resumen.log`, `fase2b_resumen_11.log`: salidas de los constructores por parte.
- `fase1_aplazados_11.txt.gz`: las 70.205 órbitas aplazadas de `P11`.
- `fase2a_sin_11.txt.gz`: las 57.973 órbitas de `P11` sin tipo del Lema E.
- `verificar_fase1_*.log`, `verificar_fase2a_*.log`, `fase2b_verificar_11.log`, `negativos_fase2b.log`.
- `control_ideales.log`, `control_fase1_muestra.log`, `determinismo.log`, `caza.log`, `muestras_2b.log`, `huellas.txt`.
- `ejemplo_11.txt`, `cono_pg13.log`, `cono_pg13_arbol.jsonl.gz`.

## 9. Control de la sesión coordinadora

La sesión coordinadora repitió y amplió los controles el 1 de diciembre de 2026. Registro: `control_coordinador.log`.

| Control | Programa | Resultado |
|---|---|---|
| Fase 2a sin los `λ` | `control_coordinador_fase2a.py`, propio | 12.232, 10.818 y 1.513 tipos correctos. Cortes por dominancia y por Lema E iguales a §3.2. Listas iguales a las aplazadas. 0 errores |
| Errores sembrados en la fase 2a | `negativos_coordinador_fase2a.py` | Rechaza 546 de 600 cambios de clases y 280 de 600 cambios del orden |
| Tipos aceptados en pesos concretos | `negativos_coordinador_numerico.py` | 1.013 tipos aceptados, 300 pesos cada uno. Ningún peso viola el Lema 4 |
| Verificador 2b | `diff` contra `diez-clases/control_coordinador_fase2.py` | Solo cambia la geometría, el número de puntos y el formato. La lógica de las hojas es la misma |
| Repetición de la fase 2b | `verificar_fase2b.py`, parte 3 y modo lista | Mismas cuentas que `fase2b_verificar_11.log`. 0 errores |
| Huellas | `shasum` | 21 de 21 archivos de `f11` iguales a `huellas.txt` |

- El control de la fase 2a no lee los certificados `λ`. Decide cada selección con Fourier-Motzkin en enteros.
- Los cambios aceptados pueden seguir siendo válidos. El control numérico no halló ningún caso laxo.
- La sesión coordinadora revisó a mano el Lema E y el corolario. Los considera correctos.
- No repitió la fase 1 completa. Se apoya en `verificar_fase1.cpp` y en la muestra de §4.
