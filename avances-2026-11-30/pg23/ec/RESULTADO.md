# Lema EC: árboles con testigo variable en PG(2,3)

Fecha: 1 de diciembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/pg23/ec/`.
Abreviaturas:

- `R`: `RESULTADO.md` de la raíz. Pila: §2. Lema 4: §4. Dominancia: §5.
- `D10`: `avances-2026-11-30/diez-clases/RESULTADO.md`. Lema C y coordenadas `d` (§2.1).
- `PG`: `avances-2026-11-30/pg23/RESULTADO.md`. Teorema P11, Lema E, fases 1, 2a y 2b.
- `P12`: `PG(2,3)` menos un punto. `P13`: el plano completo. Numeración de `PG` §0.
- Órbita: órbita de órdenes bajo `Aut`. Representante: el orden menor de su órbita.
- `$W`: directorio de trabajo con los datos grandes. `$R`: raíz del repositorio.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| LEC | Lema EC (§1): con certificados `λ`, `μ` por selección, el tipo es anidado en toda la celda. | Probado sin computadora. Lo revisaron el agente y la sesión coordinadora (§10). Ningún humano |
| LECn | Necesidad (§1): si el tipo es anidado en toda la celda, los certificados existen. | Probado sin computadora (transposición de Motzkin) |
| A12 | Teorema P12 (§4.5): todo vector de pesos de `P12` tiene una pila anidada. | **Probado por cómputo** (§11). Las 815.686 órbitas restantes tienen árbol certificado y aprobado por tres verificadores independientes (`0` errores) |
| C12 | Corolario P12 (§4.5): Stanley vale en corrango 3 si la simplificación de `M*` está en `PG(2,3)` con a lo sumo 12 puntos. | **Probado por cómputo** (§4.5, §11). Usa A12, el Corolario P11 de `PG` y el Teorema 1 de `R` |
| VEL | El Lema EC baja las hojas 13 % a 21 %, pero en esta implementación sube el tiempo. | **Evidencia** (medición, §4.2) |
| EV13 | Árboles de `P13`: 229 órbitas con árbol verificado. | **Evidencia** del método. Cubre el 0,02 % de `P13` |
| A13 | Conjetura A en `P13`. | **Abierto**. No lo corrí, por pedido. Cota inferior del costo: 219 horas con 8 procesos |
| CT | Corolario completo: simplificación de `M*` incluida en `PG(2,3)`. | **Probado por cómputo para la conjetura de Stanley** (3 de diciembre de 2026): Teorema P13-Stanley, con pilas en 3 ejes. Ver [`../w2/RESULTADO.md`](../w2/RESULTADO.md) §7. La Conjetura A literal en `P13` (fila A13) sigue abierta |

Lectura corta.

- `arbol_ec` usa el Lema EC en cada celda y conserva la hoja del Lema C.
- Frente a `arbol_pg`, en las mismas órbitas, las hojas bajan. Bajan 54 % en `P12` y 56 % en `P13`.
- Segundos por árbol: 0,079 contra 2,52 en `P12`; 1,17 contra 119 en `P13`.
- La aceleración viene sobre todo de la ingeniería y de la regla de corte. El Lema EC aporta hojas, no tiempo.
- En los controles globales, `P12` quedó completo (§11): 815.686 árboles (815.681 de `arbol_ec` y 5 de `arbol_ec128`), 34.025.306 hojas, 1.492.224.598 desigualdades, 0 errores en los tres verificadores independientes.

## 1. Enunciado

Notación de `PG` §1. Coordenadas `d ≥ 0` del orden `s`: `D10` §2.1.

**Lema EC.** Fijá un espacio `N`, un orden `s` y un tipo de pila `T`.
Fijá una celda `K = {d ≥ 0 : h_j(d) ≥ 0, j ∈ J}`. Las `h_j` son las formas del camino, con su signo.
Tomá una etapa `t ≥ 1` y un corte nuevo `(L', U')` de esa etapa.
Sean `(L_w, U_w)`, `w < r`, los cortes de la etapa `t − 1`.
Definí `f_w = c(L_w) − c(L')` y `g_w = c(U_w) − c(U')`.
Una selección `σ ∈ {f, g}^r` elige una forma `φ_w` por testigo.
Suponé que cada selección tiene `λ ≥ 0` no nulo y `μ ≥ 0` con `Σ_w λ_w φ_w − Σ_j μ_j h_j ≥ 0` en cada coeficiente.
Suponé eso para todo corte nuevo de toda etapa.
Entonces `T` es anidado en todo `d ∈ K`.

*Prueba.* Tomá `d ∈ K`. Fijá un corte nuevo.
Suponé que ningún testigo cumple `f_w(d) ≥ 0` y `g_w(d) ≥ 0`.
Elegí para cada `w` una forma `φ_w` con `φ_w(d) < 0`. Esa elección es una selección.
Entonces `Σ_w λ_w φ_w(d) < 0`, porque `λ ≥ 0` y `λ ≠ 0`.
Escribí `Σ_w λ_w φ_w = Σ_j μ_j h_j + Q`. `Q` tiene coeficientes `≥ 0`.
En `d` valen `h_j(d) ≥ 0`, `μ_j ≥ 0` y `Q(d) ≥ 0`. Entonces la suma vale `≥ 0`.
La contradicción da un testigo con la ventana del Lema 4 de `R`.
Vale para cada corte nuevo. Entonces `T` es anidado en `d`. ∎

**Necesidad.** Suponé que `T` es anidado en todo `d ∈ K`. Fijá un corte nuevo y una selección.
El sistema `φ_w(d) < 0` (todo `w`), `d ≥ 0`, `h_j(d) ≥ 0` no tiene solución.
El teorema de transposición de Motzkin da `λ ≥ 0` no nulo, `ν ≥ 0` y `μ ≥ 0`.
Cumplen `Σ_w λ_w φ_w = ν + Σ_j μ_j h_j`. Entonces el certificado existe. ∎

- El Lema C de `D10` es el caso `λ = e_w`. El testigo `w` es el mismo en todas las selecciones.
- El Lema E de `PG` es el caso sin formas de camino. Ahí `K` es el ortante.
- Por la necesidad vale la equivalencia. Una celda es hoja si y solo si algún tipo sirve en toda ella.
- Con `r = 1` el Lema EC coincide con el testigo fijo.
- El árbol cubre el cono cerrado `d ≥ 0`. Los empates quedan incluidos.

## 2. Método

Programa: `arbol_ec.cpp`. Parte de `pg23/arbol_pg.cpp`. Los archivos de `pg23` no cambiaron.

### 2.1 Decisión en una celda

- La celda `K` tiene generadores `v_i` por doble descripción. El código es el de `arbol_pg`.
- Un corte nuevo pasa si cumple una de dos pruebas.
- Prueba 1, testigo fijo: algún `w` cumple `f_w(v_i) ≥ 0` y `g_w(v_i) ≥ 0` en todo `i`.
- Prueba 2, Lema EC: cada selección tiene `λ` en el símplex. Ese `λ` cumple `Σ_w λ_w φ_w(v_i) ≥ 0` en todo `i`.
- La prueba 2 equivale al Lema EC, porque `K` es el cono de sus generadores.
- Antes de la prueba 2, cada generador necesita algún testigo válido. Si falta, el corte no pasa.
- Una selección con una forma `φ_w ≥ 0` en todos los generadores usa `λ = e_w`.
- Las demás selecciones recortan el símplex de `λ` con los semiplanos `λ·u_i ≥ 0`.
  El recorte es exacto, en coordenadas homogéneas enteras. Cada vértice es el corte de dos rectas.
  El `λ` elegido se comprueba contra todas las filas.
- Con generadores grandes (suma de pesos `≥ 2^29`) el recorte no corre. Esa celda usa solo las aristas del símplex.
- Los `μ` salen del símplex exacto de `arbol_pg`, aplicado a `F = Σ_w λ_w φ_w`.
- Los generadores solo guían. La prueba son `λ` y `μ`. El verificador no usa generadores.

### 2.2 Búsqueda de hoja

1. Probá los 32 tipos usados más recientemente en el mismo árbol (caché).
2. Si fallan, buscá en profundidad un tipo con la prueba 1 o la 2. La búsqueda es la de `arbol_pg`.
3. Si la búsqueda falla, buscá una pila anidada en `p` = suma de los generadores.
   Esa búsqueda prefiere cortes que ya pasan en toda la celda.
4. Cortá la celda con una forma de esa pila que falla en algún generador.

### 2.3 Regla de corte

- Regla 0, la de `arbol_pg`: la forma más violada en los generadores.
- Regla 1: la forma más pareja. Maximiza el mínimo entre generadores positivos y negativos.
- Regla 2: la forma menos violada.
- Por defecto rige la regla 1. La regla 2 rige si los tres puntos más pesados están en una recta de 3 puntos.
  En `P12` esa clase es la de los representantes que empiezan con `0 10 11`: 20.160 órbitas.
- Si un árbol falla, se repite con las reglas 0 y 2. Los topes suben a 50 de profundidad y 20.000 hojas.
  Después se repite con la regla 1 y el tope máximo. La falla "sin pila en p" no se repite: sería un contraejemplo.

### 2.4 Aceleraciones que no cambian la salida

- Tablas de pesos por generador, en columnas contiguas.
- Orden de prueba de los generadores: el que refuta una desigualdad pasa al frente.
- Herencia: los resultados positivos de una celda valen en sus dos hijas.
- Dominancia clásica empaquetada antes de recorrer generadores.
- Búsqueda con arreglos fijos y tablas hash planas, sin memoria dinámica por entrada.
- Cada aceleración se controló con `cmp`: la salida es idéntica byte a byte (`identidad.log`).

## 3. Formato de hoja

Una línea JSON por orden: `{"N": .., "orden": [..], "arbol": ..}`, como `arbol_pg`.
Un nodo interno es `{"h": [..], "mayor": .., "menor": ..}`. Una hoja tiene `"tipo"`, `"testigos"` y `"mult"`.
`"tipo"` lista las etapas como `[centro, [clase, ...]]`. Cada clase es una máscara de puntos.
La transición `t` va de la etapa `t` a la etapa `t + 1`. Para el corte nuevo `i`:

- `"testigos"[t][i] = w ≥ 0`: testigo fijo (Lema C). `"mult"[t][i] = [μ de f_w, μ de g_w]`.
- `"testigos"[t][i] = -1`: certificado del Lema EC. `"mult"[t][i] = {"ec": [[λ, μ], ...]}`.
- La lista `"ec"` tiene `2^r` pares. `r` es la cantidad de cortes de la etapa anterior.
- Orden de las selecciones: `σ = 0, 1, …, 2^r − 1`. El bit `w` de `σ` en 1 elige `g_w`. En 0 elige `f_w`.
- `λ`: lista de `r` enteros `≥ 0`, no todos nulos. El verificador acepta también fracciones como texto.
- `μ`: lista `[[índice del camino, "fracción"], ...]`. El índice cuenta las formas desde la raíz.
  La rama `"mayor"` agrega `h`. La rama `"menor"` agrega `−h`.

Ejemplo real (orden `0 1 6 7 8 9 4 10 2 3 11 5` de `P12`). Etapa con centro 10 y clases `{4} | {11} | {2,5,9} | {3,6,8}`.
Etapa siguiente con centro 3 y clases `{2} | {5} | {4,9,11} | {6,8}`. Sus testigos son `[0, -1, 2]`.
El corte nuevo 1 lleva este certificado EC, con `r = 3`:

```
{"ec": [[[0,1,0], []], [[1,0,0], [[1,"1"]]], [[0,0,1], []], [[1,0,0], [[1,"1"]]],
        [[0,1,0], []], [[1,0,0], [[1,"1"]]], [[1,1,0], []], [[1,0,0], [[1,"1"]]]]}
```

La selección `σ = 6` elige `f_0`, `g_1` y `g_2`. Su `λ = (1, 1, 0)` da `f_0 + g_1 ≥ 0` sin formas de camino.
Ningún testigo fijo sirve para ese corte en esa celda.

## 4. Resultados

### 4.1 Comparación con `arbol_pg` en las mismas órbitas

Órbitas: las primeras 200 de `$W/f12/muestra_2b.txt` y las primeras 10 de `$W/f13/muestra_2b.txt`.
`medir.sh` corre 2 procesos por programa y espacio, 8 a la vez. Registro: `comparacion.log`.

| Espacio | Programa | Árboles | Hojas | Media | Mediana | Máximo | Profundidad máxima | Segundos por árbol |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `P12` | `arbol_pg` | 200 | 13.816 | 69,1 | 37 | 1.238 | 41 | 2,52 |
| `P12` | `arbol_ec` | 200 | 6.329 | 31,6 | 14 | 1.067 | 38 | 0,079 |
| `P13` | `arbol_pg` | 10 | 6.072 | 607,2 | 608 | 1.214 | 31 | 119,3 |
| `P13` | `arbol_ec` | 10 | 2.662 | 266,2 | 284 | 687 | 28 | 1,17 |

- Hojas: 54 % menos en `P12` y 56 % menos en `P13`.
- Tiempo: 32 veces menos en `P12` y 102 veces menos en `P13`.
- Los procesos de `arbol_ec` terminaron primero. Después `arbol_pg` corrió con menos carga. Eso favorece a `arbol_pg`.
- `verificar_ec.py` aprobó los 210 árboles nuevos (§5).

### 4.2 Ablación: qué aporta el Lema EC

Binario final con variables de entorno. Hojas exactas. Segundos con otros procesos en la máquina. Registro: `ablacion.log`.

| Muestra | Configuración | Hojas | Hojas con algún corte EC | Segundos |
|---|---|---:|---:|---:|
| 200 órbitas de `P12` | por defecto | 6.329 | 1.771 | 34,9 |
| 200 órbitas de `P12` | sin Lema EC (`EC=0`) | 8.006 | 0 | 21,9 |
| 200 órbitas de `P12` | regla 0 | 10.576 | 2.880 | 61,6 |
| 200 órbitas de `P12` | regla 0, sin Lema EC | 13.333 | 0 | 37,7 |
| 17 órbitas de la clase `0 10 11` | por defecto | 14.682 | 2.755 | 95,0 |
| 17 órbitas de la clase `0 10 11` | sin Lema EC | 16.880 | 0 | 55,2 |

- El Lema EC baja las hojas. Baja 21 % en la muestra general y 13 % en la clase pesada.
- El tiempo sube entre 59 % y 72 %. La prueba 2 cuesta más que las hojas que ahorra.
- La regla de corte pesa más que el Lema EC. La regla 0 casi duplica las hojas.
- Con regla 0 y sin Lema EC quedan 13.333 hojas. `arbol_pg` da 13.816 en las mismas órbitas.
- Sin Lema EC el árbol solo usa el Lema C. `verificar_fase2b.py` de `pg23` también lo aprueba (0 errores).

Variante barata (`arbol_ec_x.cpp`, `ECDFS=0`). La búsqueda usa solo testigo fijo.
El Lema EC se prueba solo en los tipos de la caché. También en la pila de `p`. Corrí tres configuraciones a la vez:

| Muestra | Configuración | Hojas | Segundos |
|---|---|---:|---:|
| 200 órbitas de `P12` | por defecto | 6.329 | 46,6 |
| 200 órbitas de `P12` | variante barata | 7.890 | 30,9 |
| 200 órbitas de `P12` | sin Lema EC | 8.006 | 30,9 |
| 17 órbitas de la clase `0 10 11` | por defecto | 14.682 | 149,8 |
| 17 órbitas de la clase `0 10 11` | variante barata | 16.597 | 87,6 |
| 17 órbitas de la clase `0 10 11` | sin Lema EC | 16.880 | 86,7 |

- La variante barata cuesta lo mismo que no usar el Lema EC. Ahorra solo 1 % a 2 % de las hojas.
- El ahorro de hojas exige probar el Lema EC dentro de la búsqueda. Ahí está el costo.

### 4.3 Reglas de corte

Registro: `reglas_corte.log`.

- 97 órbitas de la clase `0 10 11`: regla 1, 689,1 s y 77.895 hojas. Regla 2, 457,7 s y 86.729 hojas.
- La mejor regla cambia mucho de una órbita a otra. La regla 2 gana en 53 de 97.
- Fuera de esa clase la regla 1 dio menos hojas que la regla 0. En 100 órbitas de prueba: 2.892 contra 4.854.
  Esas pruebas usaron versiones anteriores del binario. Las hojas no dependen de las aceleraciones.

### 4.4 Proyección de `P12`

`proy.sh`: `arbol_ec` en 8 procesos sobre `proy12.txt`. Son 3.999 órbitas sin tipo del Lema E, una de cada 204.
Registro: `proyeccion.log`. Segundos medidos dentro de cada proceso, con 8 procesos a la vez.

| Versión | Media por árbol | Mediana | p99 | Máximo | Clase `0 10 11` (media) | Resto (media) | Proyección de `P12` |
|---|---:|---:|---:|---:|---:|---:|---:|
| primera, regla 1 | 0,408 s | 0,067 s | 8,9 s | 100,8 s | 12,74 s | 0,121 s | 11,6 h (6 fallas) |
| tablas planas | 0,230 s | 0,031 s | 5,3 s | 51,8 s | 7,25 s | 0,055 s | 6,5 h |
| final | 0,179 s | 0,034 s | 4,3 s | 28,2 s | 4,94 s | 0,061 s | 5,1 h |

- Proyección final: 815.686 × 0,179 s / 8 = 18.260 s (5,1 h). La estratificada por clase da 5,1 h.
- La verificación agrega tiempo de núcleo aparte. Su medida está en §4.5.
- La clase `0 10 11` reúne el 2,5 % de las órbitas. Consume el 67 % del tiempo.
- La proyección quedó debajo de 6 horas. Entonces corrí `P12` completo (§4.5).

Error de la proyección.

- La máquina es una MacBook Air 15" M4 (`Mac16,13`). No tiene ventilador.
- Las corridas de proyección duraron unos 2 minutos. Con carga sostenida, la frecuencia baja por temperatura.
- En la corrida real, la clase `0 10 11` promedió 8,28 s por árbol. El resto promedió 0,089 s.
  Son las primeras 79.041 órbitas. La proyección decía 4,94 s y 0,061 s.
- Con los valores reales, la construcción de `P12` tarda unas 8 horas, no 5,1.
- La proyección no midió la carga sostenida. Es un error de método. La decisión de correr se tomó con la proyección.

### 4.5 `P12` completo

Estado al cierre de este informe (02:12 del 1 de diciembre). Registro: `p12_estado.log`.

- Comando: `bash $R/avances-2026-11-30/pg23/ec/correr_p12_ec.sh $W`. Lanzado a las 01:36:04.
- Entrada: las 815.686 órbitas sin tipo del Lema E (`$W/f12/sin_todos.txt`). 8 partes intercaladas, por la cola.
- Cada parte corre `arbol_ec` y después `verificar_ec.py --arboles`. Al final corre `verificar_ec.py --lista`.
  Después guarda el SHA-256 de cada certificado en `$W/f12/ec_huellas.txt`.
- `verificar_b_p12.sh` corre `verificar_ec_b.py` sobre cada parte verificada. Ocupa el mismo hueco.
- `caffeinate -i -w` queda atado a los dos guiones. Evita la suspensión por inactividad y termina con ellos.
- A las 02:12: 80.419 árboles, 0 sin certificado, 17 reintentos resueltos con la regla 0.
- Estimación con los tiempos reales: 7,3 h más de construcción. Después, unas 1 a 2 h de verificación.
- Preverificación durante la corrida: 6.226 árboles tempranos, con 141 de la clase `0 10 11`.
  `verificar_ec.py` y `verificar_ec_b.py` dan 208.302 hojas, 9.144.064 desigualdades y 0 errores (`preverificacion_p12.log`).

Para completar esta sección cuando la corrida termine:

```sh
python3 $R/avances-2026-11-30/pg23/ec/resumir_p12.py $W     # constructor, verificadores, --lista y tiempos
cat $W/f12/ec_huellas.txt                                    # copiar a huellas.txt
```

Criterio para declarar A12 probado por cómputo:

1. Los 8 registros `ec_p.ver` terminan con `errores 0`. La suma de certificados es 815.686.
2. `ec_lista.txt` dice `coincide con la lista de la fase 2a: True` y `órbitas disjuntas`.
3. Ninguna línea `SIN CERTIFICADO` en `ec_p.log`. Una falla `sin pila en p` sería un contraejemplo a la Conjetura A.
4. Control extra: los 8 registros `ec_p.verb` de `verificar_ec_b.py` terminan con `errores 0`.

Enunciados que quedan probados si el criterio se cumple:

**Teorema P12.** Sea `N` el espacio lineal `PG(2,3)` menos un punto.
Sea `a` un vector de enteros `a_p ≥ 1`. Entonces `(N, a)` admite una pila anidada (`R` §2).

*Prueba.*

1. Ordená los puntos por peso. Desempatá de cualquier forma. Sale un orden `s`.
2. `s` está en la órbita de un representante `s_0`: `s = g ∘ s_0` con `g ∈ Aut(N)` (`PG` §3.1).
3. `s_0` tiene un tipo por dominancia: 282.296 órbitas (`PG` §3.1).
4. Si no lo tiene, tiene un tipo del Lema E: 10.818 órbitas (`PG` §3.2).
5. Si tampoco lo tiene, tiene un árbol del Lema EC (§1): 815.686 órbitas.
6. Las tres cuentas suman 1.108.800 = 12!/432. Es el total de órbitas.
7. Trasladá el certificado por `g`. Un automorfismo conserva clases, cortes y rangos.
8. El certificado trasladado da una pila anidada para `a`. ∎

**Corolario P12.** Sea `M` una matroide de corrango 3.
Suponé que la simplificación de `M*` es una restricción de `PG(2,3)` con a lo sumo 12 puntos.
Entonces el h-vector de `M` es una O-sucesión pura. Las clases paralelas tienen tamaño arbitrario.

*Prueba.* Con a lo sumo 11 puntos vale el Corolario P11 de `PG`.
Con 12 puntos la simplificación es `PG(2,3)` menos un punto. `PGL(3,3)` es transitivo en los puntos.
Entonces vale el Teorema P12. El Teorema 1 de `R` convierte la pila anidada en un ideal de orden puro. ∎

### 4.6 `P13`

- No corrí `P13` completo, por pedido.
- Muestra sistemática de 400 órbitas (`proy13.txt`), 4 procesos. La detuve para lanzar `P12`. Registro: `muestra_p13.log`.
- Terminaron 219 árboles: 88.730 hojas, media 405, máximo 7.210, profundidad máxima 46.
- Segundos por árbol: media 5,79, mediana 1,41, máximo 222.
- Dos órbitas quedaron sin terminar. La primera es el orden `0 1 2 3 4 5 6 7 8 9 10 11 12`.
- Cota inferior del costo de `P13`: 1.091.588 × 5,79 / 8 = 790.000 s. Son unas 219 horas con 8 procesos.
  La cota es optimista: las órbitas trabadas no entran en la media.
- Las órbitas pesadas tienen los cuatro puntos más pesados en una recta. Es el análogo de la clase `0 10 11`.
- `verificar_ec.py` aprobó los 219 árboles: 4.435.454 desigualdades, 0 errores.

## 5. Controles

| Control | Programa | Resultado | Registro |
|---|---|---|---|
| Árboles nuevos, exacto | `verificar_ec.py --arboles` | `P12`: 200 árboles, 6.329 hojas, 279.248 desigualdades, 0 errores. `P13`: 10 árboles, 2.662 hojas, 132.416 desigualdades, 0 errores. Muestra de `P13`: 219 árboles, 0 errores | `verificar_comparacion.log` |
| Errores sembrados | `negativos_ec.py`, 300 por clase, sobre los 200 árboles de `P12` | Originales aceptados: 200 de 200. Rechaza 300 de 300 con μ borrado, clase falsa, centro cambiado, rama borrada y selección faltante. Rechaza 299 de 300 con λ agrandado y 143 de 300 con λ cambiado al azar | `negativos_ec.log` |
| Pesos concretos | `control_numerico_ec.py`, 50 árboles (40 de `P12`, 10 de `P13`), 200 pesos por árbol | 10.000 vectores, 31.012 hojas controladas, 25.440 contenciones explícitas de escaleras, 0 fallas | `control_numerico.log` |
| El control numérico detecta errores | el mismo, sobre 40 árboles con el orden de clases invertido en una etapa de cada hoja | 3.057 fallas en 3.881 hojas controladas | `control_numerico.log` |
| Modo `--lista`, variante canónica | `control_lista.py` | Acepta 40 órbitas correctas. Rechaza un representante no canónico | `lista_canonica.log` |
| Aceleraciones | `cmp` byte a byte | Salida idéntica entre versiones en 40 órbitas livianas y 4 pesadas | `identidad.log` |
| Segundo verificador | `verificar_ec_b.py`, otra implementación del mismo autor | Mismas cuentas en los 210 árboles de la comparación y en 200 árboles sin Lema EC. 0 errores | `verificar_comparacion.log` |
| Cruce de veredictos | `cruce_verificadores.py`, 8 clases de error, 150 casos por clase | Los dos verificadores coinciden en los 1.200 casos y en 100 originales | `cruce_verificadores.log` |
| `P12`, preverificación | `verificar_ec.py` y `verificar_ec_b.py` | 6.226 árboles de la corrida en marcha, 9.144.064 desigualdades, 0 errores en los dos. La verificación completa corre al final | `preverificacion_p12.log`. Al terminar: `$W/f12/ec_*.ver`, `ec_lista.txt`, `ec_*.verb` |

- Un λ cambiado o agrandado puede seguir siendo un certificado válido. El verificador lo acepta con aritmética exacta.
- El control numérico no usa `λ` ni `μ`. Baja por el árbol con pesos enteros y controla el Lema 4 directo.
  Con pesos de suma `≤ 80` arma las escaleras como conjuntos de celdas y controla `E_{t+1} ⊆ E_t`.
- Si `h·d = 0`, el control sigue las dos ramas. Así controla también los empates.

Cambios del verificador respecto de `pg23/verificar_fase2b.py`:

- Control de hoja: acepta el testigo `-1` con certificado EC (`controlar_ec`). El resto del control de hoja no cambió.
- Modo `--lista`: con más de 30 millones de órdenes, no arma el conjunto de órbitas.
  Controla que cada representante sea el mínimo lexicográfico de su órbita. Controla que no se repita.
  Dos órbitas que se cortan son iguales y tendrían el mismo mínimo. Entonces son disjuntas.
  `P12` tiene 352 millones de órdenes y no entra en memoria con el método original.
- Nodo interno: exige formas `h` enteras. Con flotantes, `μ·h` dejaría de ser exacto.
  `verificar_fase2b.py` no lo exigía. El control rechaza un árbol con `h` flotante.
- Cuenta los cortes EC y las selecciones en la línea final.

## 6. Supuestos de confianza

- Teorema 1 y Lemas 1 a 5 de `R`. Los revisó otro agente. Ningún humano los revisó.
- Lema EC. Es un argumento de Farkas directo. Lo revisé yo. Ningún humano ni otro agente lo revisó.
- Fases 1 y 2a de `PG`. Dan la lista `sin_todos.txt` de `P12` y cubren las demás órbitas.
  Las controlaron `verificar_fase1.cpp` y `verificar_fase2a.py` (`PG` §4 y §9).
- Corrección de `verificar_ec.py`. Copia `verificar_fase2b.py` y cambia el control de hoja y el modo `--lista`.
  Yo escribí los cambios. Los controles negativos detectan los errores sembrados.
- No hay un verificador del Lema EC escrito por otro agente.
- El compilador, el intérprete y el hardware.
- Los certificados grandes no están en el repositorio. `huellas.txt` guarda su SHA-256 y los comandos que los regeneran.

## 7. Qué queda abierto

- Revisión humana del Lema EC, de `arbol_ec.cpp`, de `arbol_ec128.cpp` y de los tres verificadores.
- `P13` completo. La cota inferior con árboles de 1 eje es de 219 horas con 8 procesos.
  Hace falta otra idea para la clase de los cuatro puntos más pesados en una recta.
- El corolario completo dependía de `P13`. Quedó cerrado para la conjetura de Stanley el 3 de diciembre de 2026, por pelado en 3 ejes (`../w2/RESULTADO.md` §7). La Conjetura A en `P13` sigue abierta.
- La prueba 2 cuesta más de lo que ahorra. La variante barata de §4.2 no lo resuelve.
  Falta una prueba 2 más rápida dentro de la búsqueda.
- Una regla de corte mejor. La mejor regla cambia mucho de una órbita a otra.

## 8. Reproducción

Requiere un compilador C++17 y Python 3. No requiere z3. Ejecutá desde `$W`.

```sh
D=$R/avances-2026-11-30/pg23
c++ -std=c++17 -O3 -o $W/arbol_ec $D/ec/arbol_ec.cpp
c++ -std=c++17 -O3 -o $W/ec/arbol_pg $D/arbol_pg.cpp
cp $W/arbol_ec $W/ec/ && cp $D/ec/{m12_200,m13_10,proy12,proy13,clase97}.txt $W/ec/
bash $D/ec/medir.sh $W/ec                            # comparación con arbol_pg (§4.1)
(cd $W/ec && python3 $D/ec/resumir_cmp.py)
bash $D/ec/proy.sh $W/ec                             # proyección de P12 (§4.4)
python3 $D/ec/resumir_proy.py $W/ec                  # lee $W/ec/proy_*.log
bash $D/ec/clase.sh $W/ec                            # reglas 1 y 2 en la clase 0 10 11 (§4.3)
bash $D/ec/correr_p12_ec.sh $W                       # P12 completo con verificación por parte y --lista
bash $D/ec/verificar_b_p12.sh $W                     # segundo verificador sobre cada parte de P12
python3 $D/ec/resumir_p12.py $W                      # resumen de P12
python3 $D/ec/verificar_ec.py 12 --arboles $W/ec/cmp_ec12.jsonl
python3 $D/ec/negativos_ec.py 12 $W/ec/cmp_ec12.jsonl 300
python3 $D/ec/control_numerico_ec.py 12 $W/ec/cmp_ec12.jsonl 40 200 20261201
python3 $D/ec/control_numerico_ec.py 13 $W/ec/cmp_ec13.jsonl 10 200 20261202
python3 $D/ec/control_lista.py $D/ec/m12_40c.txt $W/ec/n18b.jsonl $W/ec   # n18b: CORTE=1 ./arbol_ec 12 n18b.jsonl m12_40c.txt
python3 $D/ec/verificar_ec_b.py 12 $W/ec/cmp_ec12.jsonl
python3 $D/ec/cruce_verificadores.py 12 $W/ec/cmp_ec12.jsonl 150
```

- Variables de `arbol_ec`: `EC=0` apaga el Lema EC. `CORTE=0|1|2` fija la regla. `HOJAS` y `PROF` cambian los topes.
- La fuente `arbol_ec.cpp` reproduce la salida del binario de `P12` (`cmp` en dos muestras). Los binarios difieren en metadatos.
- Los programas son deterministas con la misma entrada y la misma partición.

## 9. Archivos

Programas:

- `arbol_ec.cpp`: constructor de árboles con hojas del Lema EC (máscaras de 64 bits).
- `arbol_ec128.cpp`: variante con máscaras de 128 bits (`unsigned __int128`), profundidad hasta 115 para N = 12.
- `correr_faltantes5.sh`: certifica las 5 órbitas restantes de `P12` con `arbol_ec128` y corre los tres verificadores.
- `verificar_ec.py`: verificador exacto. `negativos_ec.py`: errores sembrados. `control_numerico_ec.py`: pesos concretos.
- `control_lista.py`: control de la variante canónica del modo `--lista`.
- `correr_ec.sh`, `correr_p12_ec.sh`: corridas por partes con la cola de la Mac, con verificación por parte.
- `medir.sh`, `proy.sh`, `proy13.sh`, `clase.sh`: corridas de medición. `resumir_cmp.py`, `resumir_proy.py`: resúmenes.

Datos y registros:

- `m12_200.txt`, `m13_10.txt`: órbitas de la comparación. `proy12.txt`, `proy13.txt`: muestras de proyección.
- `clase97.txt`, `clase16.txt`, `pes16.txt`, `pes4.txt`, `m12_40c.txt`: muestras de las pruebas de reglas y de identidad.
- `comparacion.log`, `ablacion.log`, `reglas_corte.log`, `proyeccion.log`, `muestra_p13.log`.
- `verificar_comparacion.log`, `negativos_ec.log`, `control_numerico.log`, `lista_canonica.log`, `identidad.log`.
- `p12_estado.log`, `preverificacion_p12.log`: estado y preverificación de la corrida de `P12`.
- `resumir_p12.py`, `verificar_b_p12.sh`, `verificar_ec_b.py`, `cruce_verificadores.py`, `cruce_verificadores.log`.
- `arbol_ec_x.cpp`: experimento de la variante barata (§4.2).
- En `$W/f12`: `ec_0.jsonl` … `ec_7.jsonl` (certificados de `P12`), `ec_*.log`, `ec_*.ver`, `ec_*.verb`, `ec_lista.txt`, `ec_huellas.txt`.
- `huellas.txt`: SHA-256 de los certificados grandes de `$W` y comandos para regenerarlos.

## 10. Control de la sesión coordinadora

Programas: `control_coordinador_ec.py`, `negativos_coordinador_ec.py` y `controlar_p12_coordinador.sh`. Registro: `control_coordinador.log`.
Los escribí sin leer `arbol_ec.cpp`, `verificar_ec.py` ni `verificar_ec_b.py`. Usé solo el formato de §3.

| Control | Resultado |
|---|---|
| Árboles de la comparación | `P12`: 200 árboles, 6.329 hojas, 2.261 cortes EC, 17.952 selecciones, 0 errores. `P13`: 10 árboles, 2.662 hojas, 0 errores |
| Muestra de `P13` | 219 árboles, 88.730 hojas, 0 errores |
| Preverificación de `P12` | 6.226 árboles, 208.302 hojas, 66.776 cortes EC, 528.932 selecciones, 0 errores |
| Errores sembrados: 8 clases, 200 casos por clase | Rechaza 200 de 200 con orden cambiado, μ borrado, λ nulo y selección borrada. Rechaza 199 con el signo de una `h` cambiado, 194 con otro testigo fijo, 191 con dos clases intercambiadas y 110 con λ unitario al azar |
| Control numérico, sin λ ni μ | 50 pesos por árbol y Lema 4 directo. 0 fallas en los originales y en los cambios aceptados. Los cambios estructurales rechazados fallan en 763, 2.129 y 918 hojas |
| `P12` completo | Terminado (§11). 815.686 árboles (815.681 en `ec_0..7.jsonl` y 5 en `ec_faltantes5.jsonl`), 34.025.306 hojas, 703.861.321 cortes fijos, 10.670.105 cortes EC, 84.501.956 selecciones EC, 1.492.224.598 desigualdades, profundidad máxima 56, `errores 0`. Control de lista: 815.686 árboles distintos frente a 815.686 órdenes `SIN`, sin repetidos (`True`) |

- Las cuentas de hojas, cortes EC y selecciones coinciden exactamente con las de `verificar_ec.py` y `verificar_ec_b.py` en todos los archivos.
- El control de lista compara los órdenes de los árboles con las líneas `SIN` de la fase 2a (`c*.txt`). No usa representantes canónicos.
- Revisé a mano la prueba del Lema EC y su recíproca (§1). Son correctas.
- Un λ unitario al azar puede seguir siendo válido. El control numérico no halló fallas en los 90 cambios aceptados.
- Este control cubre el pendiente sobre un verificador independiente de otro autor en `P12` completo.

## 11. Cierre completo de `P12` (1 de diciembre de 2026)

Actualización de la sesión de continuación (Antigravity, a pedido de Alan Daitch). Ningún humano revisó este texto.

### 11.1 Construcción inicial y las 5 órbitas restantes

- La corrida inicial (`correr_p12_ec.sh`, `arbol_ec` de 64 bits) terminó a las 11:25. Las 8 partes suman 815.686 órbitas.
- Certificó 815.681 órbitas. Quedaron 5 órbitas sin certificado por tope de profundidad (51 = 63 − 12, límite de máscaras de 64 bits).
- Las huellas SHA-256 de `$W/f12/ec_0.jsonl` … `$W/f12/ec_7.jsonl` coincidieron las 8 con `huellas.txt`.
- Pasé las máscaras de la doble descripción de `arbol_ec.cpp` a `unsigned __int128` (`arbol_ec128.cpp`, tope de profundidad 115 para N = 12).
- Corrí `correr_faltantes5.sh` con `CORTE=0 PROF=115 HOJAS=100000` sobre las 5 órbitas. Las 5 cerraron con certificado exacto en `$W/f12/ec_faltantes5.jsonl` (SHA-256 registrado en `huellas.txt`).

| Parte original | Orden de la órbita | Bloques en rectas por 12 | Hojas | Profundidad | Hojas EC | Cortes EC | Segundos |
|---|---|---|---:|---:|---:|---:|---:|
| 5 | `0 10 11 1 6 9 4 2 8 7 5 3` | Los 4 bloques | 7.311 | 55 | 1.260 | 1.351 | 330,0 |
| 6 | `0 10 11 1 6 9 5 3 7 8 2 4` | Los 4 bloques | 5.363 | 55 | 754 | 776 | 269,3 |
| 6 | `0 10 11 1 6 9 7 3 5 8 2 4` | Los 4 bloques | 14.836 | 56 | 1.477 | 1.527 | 870,6 |
| 2 | `0 10 11 1 6 9 8 4 2 7 3 5` | Los 4 bloques | 13.088 | 52 | 1.551 | 1.597 | 1.228,7 |
| 7 | `0 10 11 1 6 9 8 5 2 3 7 4` | Los 2 primeros bloques | 3.806 | 53 | 353 | 385 | 55,9 |
| **Total 5** | | | **44.404** | **56** | **5.395** | **5.636** | |

- Las 5 órbitas necesitaban profundidad entre 52 y 56, apenas por encima del tope 51 de la versión de 64 bits.

### 11.2 Verificación triple completa de las 815.686 órbitas

Los tres verificadores independientes (`verificar_ec.py`, `verificar_ec_b.py` y `control_coordinador_ec.py`) aprobaron las 8 partes de `ec_0..7.jsonl` y `ec_faltantes5.jsonl` con `errores 0` y cuentas idénticas en cada archivo.

| Archivo | Árboles | Hojas | Cortes fijos (coord) | Cortes EC | Selecciones EC | Desigualdades (`A = B = 2·fijos + sel`) | Prof. máx. | Errores (`A, B, coord`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `ec_0.jsonl` | 101.961 | 4.244.320 | 87.799.912 | 1.330.808 | 10.543.068 | 186.142.892 | 50 | `0, 0, 0` |
| `ec_1.jsonl` | 101.961 | 4.154.329 | 85.925.041 | 1.315.868 | 10.422.188 | 182.272.270 | 49 | `0, 0, 0` |
| `ec_2.jsonl` | 101.960 | 4.308.447 | 89.137.773 | 1.339.614 | 10.611.072 | 188.886.618 | 50 | `0, 0, 0` |
| `ec_3.jsonl` | 101.961 | 4.230.491 | 87.506.997 | 1.333.314 | 10.557.828 | 185.571.822 | 49 | `0, 0, 0` |
| `ec_4.jsonl` | 101.961 | 4.264.592 | 88.218.536 | 1.337.896 | 10.596.224 | 187.033.296 | 50 | `0, 0, 0` |
| `ec_5.jsonl` | 101.960 | 4.311.224 | 89.192.034 | 1.343.670 | 10.637.924 | 189.021.992 | 50 | `0, 0, 0` |
| `ec_6.jsonl` | 101.958 | 4.226.453 | 87.422.752 | 1.332.761 | 10.554.664 | 185.400.168 | 49 | `0, 0, 0` |
| `ec_7.jsonl` | 101.959 | 4.241.046 | 87.731.428 | 1.330.538 | 10.534.336 | 185.997.192 | 50 | `0, 0, 0` |
| Subtotal `0..7` | 815.681 | 33.980.902 | 702.934.473 | 10.664.469 | 84.457.304 | 1.490.326.250 | 50 | `0, 0, 0` |
| `ec_faltantes5.jsonl` | 5 | 44.404 | 926.848 | 5.636 | 44.652 | 1.898.348 | 56 | `0, 0, 0` |
| **Total `P12`** | **815.686** | **34.025.306** | **703.861.321** | **10.670.105** | **84.501.956** | **1.492.224.598** | **56** | **`0, 0, 0`** |

Controles adicionales sobre el conjunto completo (`ec_0..7.jsonl` + `ec_faltantes5.jsonl`):

- `verificar_ec.py 12 --lista` (`$W/f12/ec_lista_completa.txt`): `certificados 815686 distintos 815686 esperados 815686`, `coincide con la lista de la fase 2a: True`, `aut por vuelta atrás 432`, `órbitas disjuntas`, `órdenes cubiertos 352376352`.
- `control_coordinador_ec.py 12 --lista` (`$W/coord/p12_lista_completa.txt`): `órdenes SIN de la fase 2a 815686 distintos 815686`, `árboles 815686 repetidos 0`, `lista de árboles igual a los SIN de la fase 2a: True`.
- `control_numerico_ec.py 12 $W/f12/ec_faltantes5.jsonl 5 200 42` (`$W/f12/ec_faltantes5_num.txt`): 5 árboles, 1.000 pesos, 24.281 hojas controladas, 696 empates, 23.302 escaleras explícitas verificadas, `fallas 0`.

### 11.3 Cierre de A12 y C12

- Se cumplen los cuatro puntos del criterio de §4.5, más la verificación completa de `control_coordinador_ec.py` y el control numérico explícito de las 5 órbitas nuevas.
- Quedan cerrados por cómputo el **Teorema P12** (`A12`) y el **Corolario P12** (`C12`) en §0.
- Los certificados grandes (`ec_0..7.jsonl` y `ec_faltantes5.jsonl`) quedan en `$W/f12`, fuera del repositorio, con sus SHA-256 en `huellas.txt`.
