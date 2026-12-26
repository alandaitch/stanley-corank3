# Diez clases: pila anidada para todo vector de pesos

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/diez-clases/`.
Abreviaturas:

- `R`: `RESULTADO.md` de la raíz.
  Pila: §2. Teorema 1: §3. Lema 4: §4. Dominancia: §5. Teorema 2: §7. Conjeturas A y B: §8.
- `NC`: `revision/continuacion/nueve-completo/`. Revisión independiente del Teorema 2, con buscador, verificador y catálogo.
- Geometría: matroide simple de rango 3 (espacio lineal). Orden: orden total de los puntos con pesos no crecientes.
- Órbita: órbita de órdenes bajo los automorfismos de la geometría.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| TD | Teorema D: toda geometría de 10 puntos admite una pila anidada para todo vector de pesos `a ≥ 1`. | **Probado por cómputo** |
| CD | Corolario D: Stanley vale en corrango 3 si `M*` tiene a lo sumo 10 clases paralelas, de cualquier tamaño. | **Probado por cómputo**, con el Teorema 2 de `R` |
| LC | Lema C: un árbol de cortes con multiplicadores de Farkas da una pila anidada en todo peso de un orden. | Probado sin computadora |
| F1 | Fase 1, recta mayor ≤ 4: 13.020.654.366 órbitas. Todas salvo 2.928 tienen tipo por dominancia. | Probado por cómputo |
| F2 | Fase 2: las 2.928 órbitas restantes tienen un árbol de cortes. Suman 17.296 hojas. | Probado por cómputo |
| R5 | Recta mayor ≥ 5: las 460.313.263 órbitas tienen tipo por dominancia. | Probado por cómputo (`NC` y repetición propia) |
| B10 | Conjetura B de `R` para todas las geometrías de 10 puntos. | **Falso**. Falla en exactamente 2.928 órbitas de 10 geometrías. Probado por cómputo, con dos buscadores |
| A10 | Conjetura A de `R` con a lo sumo 10 clases. | Probado por cómputo (Teorema D y Teorema 2 de `R`) |
| CAT | `catalog3_10.pkl` contiene las 5.249 geometrías de 10 puntos. | Probado por cómputo, con OEIS A056642 y A001200 |
| EST | Cinco de las 10 geometrías con fallas de B salen de `AG(2,3)` o `PG(2,3)`. | Probado por cómputo (formas canónicas, §3.2) |
| P11 | El mismo método en 11 puntos. | Abierto. Costo estimado: unos 10⁷ segundos de núcleo |

Lectura corta.

- El Teorema D cierra el caso de 10 clases para todo vector de pesos.
- Antes había solo casos parciales: recta de 5 puntos o más, pesos 1 o 2, tres puntos pesados.
- La fase 1 aplica la dominancia de `R` §5 a cada órbita de órdenes.
- La dominancia falla en 2.928 de las 13.480.967.629 órbitas. Esas fallas caen en 10 geometrías.
- La fase 2 cubre cada orden fallido con un árbol de pilas. Las regiones salen de cortes lineales.
- El árbol mayor tiene 73 hojas. El promedio es 5,9 hojas por órbita.
- Cada corte compara dos sumas de pesos, por ejemplo `a_9 + a_7 ≥ a_0 + a_6`.
- Otro agente escribió el verificador de la fase 1. El verificador de la fase 2 solo usa fracciones exactas.
- No hizo falta el lema H3 ni las torres MT, MA, TA o F.

## 1. Enunciado

**Teorema D.** Sea `N` una geometría de 10 puntos. Sea `a` un vector de enteros `a_p ≥ 1`.
Entonces `(N, a)` admite una pila anidada (`R` §2).

**Corolario D.** Sea `M` una matroide de corrango 3. Suponé que `M*` tiene a lo sumo 10 clases paralelas.
Los lazos de `M*` no cuentan como clase.
Entonces el h-vector de `M` es una O-sucesión pura. El tamaño de las clases es arbitrario.

*Prueba del corolario.* Los colazos de `M` no cambian su h-vector. Quitalos.
Entonces `N = M*` no tiene lazos y tiene rango 3. Su simplificación tiene `m ≤ 10` puntos.
Con `m ≤ 9` vale el Teorema 2 de `R`. Con `m = 10` vale el Teorema D.
El Teorema 1 de `R` convierte la pila anidada en un ideal de orden puro.
Ese ideal tiene la función de Hilbert de `h(M)`. ∎

## 2. Método

### 2.1 Coordenadas de un orden

Fijá una geometría `N` y un orden `s = (s_0, …, s_9)`. El punto `s_0` es el más pesado.
Los pesos de `s` cumplen `a(s_0) ≥ … ≥ a(s_9) ≥ 1`.
Definí `d_k = a(s_k) − a(s_{k+1})` para `k < 9`, y `d_9 = a(s_9)`. Entonces `d ≥ 0`.
Para un conjunto `X`: `a(X) = Σ_k d_k · c_k(X)`, con `c_k(X) = |X ∩ {s_0, …, s_k}|`.

Lema 4 de `R` en estas coordenadas. Sea `(L', U')` un corte de la etapa `t + 1`. Sea `(L, U)` un corte de la etapa `t`.
La ventana `l' ≤ l ≤ l' + a(j')` equivale a dos desigualdades lineales en `d`:

```
f(d) = a(L) − a(L') ≥ 0        g(d) = a(U) − a(U') ≥ 0.
```

Cada corte nuevo necesita un corte anterior con `f ≥ 0` y `g ≥ 0`. Ese corte anterior es su **testigo**.
Si todo corte nuevo tiene testigo, el tipo es anidado en `a`.
Cada forma compara dos sumas de pesos: `a(X) ≥ a(Y)`, con `X` e `Y` disjuntos.

### 2.2 Fase 1: dominancia por órbita

- La dominancia de `R` §5 pide un testigo fijo con `f` y `g` de coeficientes no negativos.
- Entonces el tipo es anidado en todo el cono `d ≥ 0` del orden, empates incluidos.
- Un automorfismo `g` de `N` lleva tipos de `s` a tipos de `g ∘ s`.
- Alcanza un tipo por órbita.

Programa: `buscar_diez.cpp`.

1. Recorré los `10!` órdenes de cada geometría en orden lexicográfico.
2. Tomá como representante el primer orden de cada órbita.
3. Probá los 96 tipos usados más recientemente.
4. Si fallan, buscá en profundidad. Guardá los estados fallidos: conjunto restante y cortes.
5. Si la búsqueda termina sin tipo, ningún tipo por dominancia existe. La órbita queda **aplazada**.

La salida usa el formato de `NC`: tabla de tipos más un índice por representante.

### 2.3 Fase 2: Lema C

**Lema C.** Fijá `N` y un orden `s`. Sea `A` un árbol binario con estos datos:

- cada nodo interno tiene una forma lineal `h` en `d`;
- la rama mayor de ese nodo agrega `h·d ≥ 0`; la rama menor agrega `h·d ≤ 0`;
- cada hoja tiene un tipo y un testigo por corte;
- en cada hoja, cada forma requerida `f` tiene multiplicadores `μ_j ≥ 0`;
- esos multiplicadores cumplen `f − Σ_j μ_j h_j ≥ 0` en cada coeficiente.

Aquí `h_j` recorre las formas del camino a la hoja, con el signo de cada rama.
Entonces todo vector de pesos de `s` admite una pila anidada.

*Prueba.* Tomá `a` con orden `s`. Entonces `d ≥ 0`. Bajá por el árbol.
En cada nodo vale `h·d ≥ 0` o `h·d ≤ 0`. Seguí la rama que vale.
Llegás a una hoja donde `h_j·d ≥ 0` para toda forma del camino.
Para cada forma requerida: `f(d) = Σ_j μ_j h_j(d) + (f − Σ_j μ_j h_j)(d)`.
El primer sumando es no negativo. El segundo también, porque `d ≥ 0`.
Entonces cada testigo cumple la ventana. Por el Lema 4 de `R`, el tipo de la hoja es anidado en `a`. ∎

- El árbol cubre el cono cerrado `d ≥ 0`. Los empates quedan incluidos.
- Un automorfismo traslada el árbol, igual que un tipo.
- Un árbol de una sola hoja es un tipo por dominancia.

Construcción (`construir_conos.py`):

1. Representá cada celda por sus generadores. Usá doble descripción con enteros.
2. Buscá un tipo con testigo fijo válido en todos los generadores. Si existe, la celda es una hoja.
3. Si no existe, tomá `p` = suma de los generadores. Buscá una pila anidada en `p` con el Lema 4.
4. Elegí la forma de esa pila más violada en los generadores. Cortá la celda con esa forma.
5. En cada hoja, calculá los multiplicadores `μ` con z3, en aritmética racional exacta.

Los generadores solo guían la búsqueda. La prueba son los multiplicadores. z3 no participa de la verificación exacta.

### 2.4 Prueba del Teorema D

1. Sea `a` un vector de pesos. Ordená los puntos por peso. Los empates admiten cualquier desempate.
2. Ese orden `s` está en la órbita de un representante `s_0`: `s = g ∘ s_0` con `g ∈ Aut(N)`.
3. Recta mayor ≥ 5: `s_0` tiene un tipo por dominancia (`NC` §5 y §3.4 de este archivo).
4. Recta mayor ≤ 4: `s_0` tiene un tipo por dominancia (fase 1) o un árbol de cortes (fase 2).
5. Trasladá el certificado por `g`. Da una pila anidada para `a` (`R` §5 o Lema C).
6. El catálogo contiene todas las geometrías de 10 puntos (§4). ∎

## 3. Resultados

### 3.1 Fase 1 (recta mayor ≤ 4)

| Recta mayor | Geometrías | Órbitas | Búsquedas | Tipos (suma por geometría) | Órbitas aplazadas |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 | 1 | 0 |
| 3 | 1.680 | 4.392.750.640 | 17.491.161 | 17.491.161 | 0 |
| 4 | 3.238 | 8.627.903.725 | 36.853.176 | 36.850.248 | 2.928 |
| Total | 4.919 | 13.020.654.366 | 54.344.338 | 54.341.410 | 2.928 |

- El verificador cubrió los 17.850.067.200 órdenes (4.919 · 10!).
- Aprobó 13.020.651.438 representantes. No encontró errores. Listó 2.928 órbitas aplazadas.
- Ninguna búsqueda llegó al límite de nodos. Las 2.928 fallas son exhaustivas.
- Los certificados pesan unos 59 GB: 52 GB de índices y 7 GB de tipos.
- No están en el repositorio. `buscar_diez` los regenera.
- `fase1_huellas.txt` guarda la huella SHA-256 de cada parte.
- Tiempo: unas 5 horas de CPU para búsqueda y verificación, en 160 partes.

### 3.2 Órbitas aplazadas: fallas de la Conjetura B

| Geometría | Aut | Rectas de 4 | Rectas de 3 | Órbitas aplazadas | Órdenes | Descripción |
|---:|---:|---:|---:|---:|---:|---|
| 11 | 108 | 3 | 9 | 665 | 71.820 | `AG(2,3)` más un punto impropio; también `PG(2,3)` menos tres puntos colineales |
| 74 | 12 | 2 | 10 | 30 | 360 | |
| 84 | 36 | 2 | 10 | 1 | 36 | `AG(2,3)` más un punto en dos rectas paralelas |
| 287 | 12 | 3 | 8 | 470 | 5.640 | Geometría 11 menos una recta de 3 puntos |
| 1836 | 6 | 4 | 4 | 45 | 270 | |
| 1909 | 4 | 4 | 5 | 478 | 1.912 | |
| 1932 | 12 | 3 | 7 | 52 | 624 | |
| 1936 | 12 | 3 | 7 | 40 | 480 | Geometría 11 menos dos rectas paralelas de 3 puntos |
| 2077 | 24 | 4 | 6 | 1.111 | 26.664 | `PG(2,3)` menos un triángulo (ejemplo de `OBSTRUCCION_DOMINANCIA.md`) |
| 3863 | 6 | 3 | 7 | 36 | 216 | |
| Total | | | | 2.928 | 108.022 | |

- Índices de `catalog3_10.pkl` y `catalogo_10.txt`. Las rectas de cada geometría están en `fallas_b.log`.
- Las descripciones salen de formas canónicas (`identificar_fallas.py`, `identificar_fallas.log`).
- Contraste: la geometría 11 menos dos rectas secantes (geometría 2966) no tiene fallas.
- Las fallas son raras: 108.022 de los 36.288.000 órdenes de estas 10 geometrías.

### 3.3 Fase 2

| Geometría | Órbitas | Hojas | Máximo de hojas por órbita | Profundidad máxima |
|---:|---:|---:|---:|---:|
| 11 | 665 | 5.564 | 73 | 17 |
| 74 | 30 | 95 | 12 | 6 |
| 84 | 1 | 7 | 7 | 6 |
| 287 | 470 | 2.082 | 29 | 10 |
| 1836 | 45 | 161 | 9 | 7 |
| 1909 | 478 | 2.098 | 32 | 11 |
| 1932 | 52 | 168 | 8 | 5 |
| 1936 | 40 | 133 | 7 | 6 |
| 2077 | 1.111 | 6.856 | 33 | 15 |
| 3863 | 36 | 132 | 9 | 5 |
| Total | 2.928 | 17.296 | 73 | 17 |

- Ningún orden quedó sin árbol. `fase2_certificados.jsonl.gz` guarda los 2.928 árboles (672 KB).
- Las desigualdades requeridas suman 525.446. Cada una tiene sus multiplicadores.

Ejemplo (`ejemplo_2077.txt`). Geometría 2077, orden `0 1 9 7 8 4 5 3 6 2`.
Cada hoja lista sus etapas como `centro: clase | clase | …`, en el orden del tipo.

```
si a9 + a7 ≥ a0 + a6:
    hoja: 2: 016 | 78 | 459 | 3; 1: 06 | 79 | 4 | 358; 9: 7 | 08 | 36 | 45; 8: 7 | 0 | 35 | 46;
          4: 037 | 6 | 5; 3: 07 | 6 | 5; 7: 0 | 56; 6: 0 | 5
si no:
    hoja: 4: 037 | 68 | 1 | 259; 9: 08 | 36 | 17 | 25; 0: 37 | 8 | 5 | 126; 1: 358 | 7 | 26;
          3: 58 | 7 | 6 | 2; 5: 8 | 67 | 2; 6: 8 | 7 | 2
```

Los 2.928 árboles tienen 14.368 cortes. En pesos, todo coeficiente es 0, 1 o −1.
Formas más frecuentes: dos contra dos (4.047), dos contra uno (3.931), tres contra dos (3.292).
Las 17.296 hojas usan 14.881 tipos distintos, contados árbol por árbol.

### 3.4 Recta mayor ≥ 5

- `NC` §5 ya probó este caso: 330 geometrías, 460.313.263 órbitas, todas con tipo por dominancia.
- Lo repetí con `buscar_diez.cpp` y `verificar_rapido.cpp` (`correr_r5.sh`, `r5_verificar.log`).
- Resultado: 330 geometrías, 460.313.263 órbitas, 924.483 tipos, 0 órbitas aplazadas, 0 errores.
- El verificador cubrió 1.197.504.000 órdenes (330 · 10!).

## 4. Controles

| Control | Programa | Resultado | Registro |
|---|---|---|---|
| Dominancia de cada órbita, recta ≤ 4 | `verificar_aplazados.cpp` (17 partes) y `verificar_rapido.cpp` (143 partes) | 13.020.651.438 órbitas correctas; 0 errores; 2.928 aplazadas | `fase1_verificar.log`, `fase1_resumen.log` |
| Equivalencia de los dos verificadores | `control_cruzado.sh` en las partes 159, 12 y 40 | Salidas idénticas entre sí y con el registro guardado | `control_cruzado.log` |
| Verificadores ante errores sembrados | `negativos_fase1.py` | Los dos detectan las tres clases de error; salidas idénticas | `negativos_fase1.log` |
| Determinismo del buscador | `control_cruzado.sh` | Huellas SHA-256 iguales a las guardadas | `control_cruzado.log` |
| Fallas de la Conjetura B | `NC/buscar.cpp` (32 bits), otro programa sin memoria de estados | Mismas 2.928 órbitas en las mismas 10 geometrías | `fallas_b.log` |
| Fase 2, exacta | `verificar_conos.py` | 2.928 árboles correctos, 17.296 hojas, 525.446 desigualdades, 0 errores | `fase2_verificar.log` |
| Fase 2, cruce con la fase 1 | `verificar_conos.py` | Las 2.928 órbitas aplazadas tienen árbol correcto | `fase2_verificar.log` |
| Fase 2, semántica | `control_conos_z3.py` (sin árbol ni testigos) | 2.928 de 2.928 dan unsat: ningún vector real del cono hace fallar todos los tipos de las hojas | `fase2_control_z3.log` |
| Fase 2, ideales explícitos | `control_conos_numerico.py` | 23.424 vectores (8 por árbol: iguales, estrictos, con empates, desparejos), 0 fallas | `fase2_control_numerico.log` |
| Fase 2 ante errores sembrados | `negativos_conos.py` | 249 de 250 rechazados; el restante sigue válido | `fase2_negativos.log` |
| Fase 1, ideales explícitos | `NC/numerico.py` | 4.917 muestras de 4.919 geometrías, 39.336 vectores de pesos, 0 fallas | `fase1_numerico.log` |
| Catálogo | `NC/generar.cpp`, `NC/comparar_catalogo.py`, OEIS | Coincide: 5.249 geometrías, 13.480.967.629 etiquetados | `catalogo.log` |
| Recta mayor ≥ 5 | `buscar_diez.cpp`, `verificar_rapido.cpp` | 460.313.263 órbitas correctas, 0 aplazadas | `r5_verificar.log` |

Independencia.

- El buscador de la fase 1 es nuevo. El verificador es el de `NC`, escrito por otro agente.
- `verificar_aplazados.cpp` es copia de `NC/verificar.cpp`. Un parche de 14 líneas reemplaza una línea.
  El parche lista las órbitas aplazadas y marca su órbita. Sin él, el índice se desalinea.
- `verificar_rapido.cpp` hace los mismos controles con menos memoria dinámica.
  Los cambios están marcados `RAPIDO` en el código.
- `verificar_conos.py` no importa el constructor ni usa z3. Usa enteros y fracciones.
- `control_conos_z3.py` no usa el árbol ni los testigos. Solo usa los tipos de las hojas.
- `NC/numerico.py` y `control_conos_numerico.py` calculan `h` desde los independientes de `M`.
  No usan la fórmula de Tutte ni los Lemas 1 a 3 de `R`.

Catálogo.

- `NC/generar.cpp` regenera un `catalogo_10.txt` idéntico al de `NC`.
- `NC/comparar_catalogo.py` muestra que coincide con `catalog3_10.pkl`, por forma canónica.
- La suma de `10!/|Aut|` da 13.480.967.629. OEIS A056642(10) da 13.480.967.630 espacios etiquetados.
- La diferencia es el espacio de una sola recta. OEIS A001200(10) da 5.250 geometrías: 5.249 más esa recta.
- `buscar_diez` recalcula `Aut` por vuelta atrás en las 5.249 geometrías. Coincide con el catálogo.

## 5. Supuestos de confianza

- Teorema 1 y Lemas 1 a 5 de `R`. Los revisó otro agente (`R` §7 y `NC`). Ningún humano los revisó.
- Hechos estándar: dualidad de matroides, `T_M(x, y) = T_{M*}(y, x)` y la relación entre h-vector y Tutte.
- Corrección del verificador de `NC` y de sus dos variantes. Los controles negativos detectan errores sembrados.
- Corrección de `verificar_conos.py`. Los controles negativos detectan errores sembrados.
- Los valores de OEIS A056642(10) y A001200(10). Los leí en oeis.org el 30 de noviembre de 2026.
- El compilador, el intérprete y el hardware.
- Los certificados de la fase 1 no están guardados. `buscar_diez` los regenera. Las huellas permiten compararlos.

## 6. Qué queda abierto

- **11 clases.** Hay 232.928 geometrías de 11 puntos (OEIS A001200(11) − 1).
  Las órbitas rondan 9·10¹². Este cómputo procesó unas 7·10⁵ órbitas por segundo y núcleo.
  Harían falta unos 10⁷ segundos de núcleo. No es viable en esta máquina. Haría falta un método sin órdenes.
- **Conjetura A en general.** Sigue abierta. Este archivo la prueba hasta 10 clases.
- **Conjetura B.** Ya era falsa (`continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md`). Ahora hay lista completa en 10 puntos.
- **Estructura de las fallas.** Cinco de las diez geometrías salen de `AG(2,3)` o `PG(2,3)`. Las otras cinco no tienen descripción.
- **Revisión.** Ningún humano revisó `buscar_diez.cpp`, `construir_conos.py` ni `verificar_conos.py`.
  Tampoco el Teorema 1 ni los Lemas 1 a 5 de `R`.

## 7. Reproducción

Requiere un compilador C++17, Python 3 y z3 (`pip install z3-solver`). Unas 7 horas de CPU en total.
Ejecutá desde un directorio de trabajo `W` fuera del repositorio.

```sh
D=avances-2026-11-30/diez-clases           # esta carpeta
cp revision/continuacion/nueve-completo/catalogo_10.txt $W/
c++ -std=c++17 -O3 -o $W/buscar_diez $D/buscar_diez.cpp
c++ -std=c++17 -O3 -DIDX32 -o $W/verificar_rapido $D/verificar_rapido.cpp
c++ -std=c++17 -O3 -DIDX32 -o $W/verificar_aplazados $D/verificar_aplazados.cpp
bash $D/correr_fase1b.sh $W                # fase 1: 160 partes por la cola de la Mac
python3 $D/resumir_fase1.py $W/logs $W/catalogo_10.txt $D
bash $D/correr_fase2.sh $W                 # fase 2 y sus tres controles
bash $D/correr_r5.sh $W5                   # recta mayor >= 5 (W5 con los mismos tres archivos)
bash $D/control_cruzado.sh $W 159 12 40    # huellas y verificadores equivalentes
```

- Para una sola parte `p` sin la cola: `bash $D/carril.sh $W p 160 160`.
- Cada parte genera unos 0,4 GB de certificados. `carril.sh` los borra después de verificarlos.
- Corrí `construir_conos.py` en tres tandas: 868, 1.111 y 949 órbitas. Después uní los archivos.

## 8. Archivos

Programas:

- `buscar_diez.cpp`: buscador de la fase 1 (tipos por dominancia, órbitas aplazadas).
- `verificar_aplazados.cpp`: verificador de `NC` con el parche de órbitas aplazadas.
- `verificar_rapido.cpp`: mismos controles que el anterior, con menos memoria dinámica.
- `carril.sh`, `correr_fase1b.sh`: fase 1 por partes, con turnos de la cola de la Mac.
- `correr_carril.sh`, `correr_fase1.sh`: primera forma de la fase 1 (17 partes con el verificador original).
- `carril_r.sh`, `correr_r5.sh`, `resumir_r5.py`: repetición del caso recta mayor ≥ 5.
- `resumir_fase1.py`: totales de la fase 1 y archivos agregados.
- `construir_conos.py`: árboles de cortes de la fase 2 (Lema C).
- `verificar_conos.py`: verificador exacto de la fase 2.
- `control_conos_z3.py`: control semántico de la fase 2 con z3.
- `control_conos_numerico.py`: ideales explícitos en pesos concretos.
- `negativos_conos.py`, `negativos_fase1.py`: certificados arruinados a propósito.
- `correr_fase2.sh`: fase 2 y sus controles.
- `control_cruzado.sh`, `control_fallas_revision.sh`, `control_numerico_fase1.sh`: controles con programas de `NC`.
- `analizar_fallas.py`, `identificar_fallas.py`, `resumir_fase2.py`, `mostrar_certificado.py`: tablas y lectura de árboles.

Datos y registros:

- `fase1_resumen.log`, `fase1_verificar.log`, `fase1_espacios.log`, `fase1_huellas.txt`.
- `fase1_aplazados.txt` (lista del verificador) y `fase1_fallas.txt` (lista del buscador).
- `fase1_numerico.log`, `negativos_fase1.log`, `control_cruzado.log`, `fallas_b.log`.
- `fase2_certificados.jsonl.gz`, `fase2_construir.log`, `fase2_resumen.log`, `fase2_verificar.log`.
- `fase2_control_z3.log`, `fase2_control_numerico.log`, `fase2_negativos.log`, `ejemplo_2077.txt`.
- `r5_verificar.log`, `catalogo.log`, `identificar_fallas.log`.

## 9. Control de la sesión coordinadora

Escribí tres programas propios después del trabajo del agente. No importan sus programas. No leí la lógica de `verificar_conos.py`: solo el formato de los certificados.

| Control | Programa | Resultado | Registro |
|---|---|---|---|
| Fase 2, verificador exacto propio | `control_coordinador_fase2.py` | 2.928 árboles, 17.296 hojas, 525.446 desigualdades, 0 errores. Lista igual a las órbitas aplazadas. Órbitas disjuntas: 108.022 órdenes. `|Aut|` igual al catálogo | `control_coordinador_fase2.log` |
| Mi verificador ante errores sembrados | `control_coordinador_negativos.py` | Rechaza 300 de 300 multiplicadores borrados, 147 de 147 clases falsas, 300 de 300 centros cambiados y 300 de 300 ramas borradas. Algunos cambios de orden, testigo o forma siguen siendo válidos | `control_coordinador_negativos.log` |
| Fase 1 por muestra, búsqueda propia | `control_coordinador_fase1.py` | 588 de 588 órdenes coinciden con la fase 1: 559 con tipo por dominancia y 29 aplazados sin tipo. 60 geometrías al azar y las 10 con fallas | `control_coordinador_fase1.log` |
| Multicomplejos explícitos | `control_coordinador_ideales.py` | 14.640 vectores de pesos (5 por árbol, con muchos empates): ideal de orden, pureza y función de Hilbert correctos, 0 fallas. El h-vector sale de la fórmula del numerador | `control_coordinador_ideales.log` |

Revisé a mano la prueba del Lema C. Es un argumento de Farkas directo y es correcto.
No repetí la fase 1 completa. Su verificación descansa en el verificador de `NC` y sus dos variantes.
