# Cubrimiento exacto: a lo sumo cinco puntos fuera de una recta

Fecha: 5 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-05/cubrimiento/`.
Referencias: `W2F` = `avances-2026-12-04/w2-fichas/RESULTADO.md` (recta fija, Teorema CW). `GPAG` = `avances-2026-12-04/w2-fichas/gp_ag_INFORME.md` (Teorema CW′, de otra IA). `R8` = `avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md` (Teorema W1). `CZ3` = `avances-2026-12-02/cubrimiento-z3/RESULTADO.md` (cubrimiento con conos).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| L5 | **Teorema L5.** Sea `N` un matroide simple de rango 3 con una recta `L` tal que `N ∖ L` tiene a lo sumo 5 puntos. Entonces `h(N(a)^*)` es una O-sucesión pura para todo peso `a` | **Cubierto por cómputo** (§5): `24.116` cámaras, todas con respuesta `unsat` de z3. Verificación independiente por otra IA (§7): repitió el `unsat` en las `24.116` cámaras con fórmulas propias, rehízo la enumeración y armó `74.572` ideales completos, sin fallas. Ningún humano lo revisó |
| C9 | Control cruzado: el mismo método vuelve a probar el caso de todo matroide simple de rango 3 con a lo sumo 9 puntos | **No es nuevo.** Ya estaba cubierto, y en 1 eje, por el Teorema D del 30 de noviembre (hasta 10 puntos; `README.md`, sesión del 30 de noviembre). Acá: segunda prueba por cómputo, con otro método (§5). El barrido de 9 puntos tiene verificación independiente completa por otra IA (§7) |
| CW″ | **Teorema CW″**: el Teorema CW′ vale con `R` cualquiera, también con ternas colineales | **Probado** (§3), con el Teorema W1 de otra IA. Revisado por otra IA: correcto; `3.646` ideales completos propios del revisor |
| R1 | **Lema de puntos libres**: una construcción de las familias OM, P1 o D se extiende a cualquier cantidad de puntos libres con cualquier peso | **Probado** (§4). Revisado por otra IA: correcto |
| MET | Método: cubrimiento perezoso con regiones exactas | Implementado. Validación propia en §6 |

El Teorema L5 es por cómputo. Usa 3 ejes en algunas regiones: da la conjetura de Stanley, no la Conjetura A literal.

## 1. Marco

`N = L ∪ R`: `L` es el conjunto de puntos de `N` sobre una recta fija, con al menos 2 puntos. `R = N ∖ L`, con `k = |R| ≤ 5`.
Una **recta de `R`** es una recta de `N` con al menos 2 puntos de `R`. Corta a `L` en a lo sumo un punto de `N`: su **anfitrión**.
Un punto de `L` es **libre** si no es anfitrión de ninguna recta de `R`.
Dos rectas de `R` con el mismo anfitrión no comparten puntos de `R`. Con `k ≤ 5`, un anfitrión está en a lo sumo 2 rectas de `R`.

**Tipo de `R`.** Es la lista de sus rectas de 3 o más puntos. Con `k = 5` hay cinco tipos:
`gp5` (ninguna), `c3a` (una terna), `c3b` (dos ternas con un punto común), `c4` (cuatro colineales) y `c5` (los cinco colineales).

**Configuración.** Un tipo de `R`, más: los pares de rectas de `R` disjuntas que comparten anfitrión (`M`), y las rectas de `R` con anfitrión propio (`S`).
Las demás rectas de `R` no tienen anfitrión. Si `L` queda con menos de 2 puntos, la configuración lleva puntos libres hasta tener 2.
Toda `N` con `|N ∖ L| = k` es, salvo isomorfismo, una configuración más una cantidad de puntos libres. Acá `L` es el conjunto de todos los puntos de `N` sobre esa recta.

**Cámara.** Un orden de los pesos de `R`, de mayor a menor.

## 2. Método

Fijá una configuración y una cámara. Los pesos son variables reales positivas, una por punto.
Cada **construcción** tiene una región de validez: una fórmula con desigualdades lineales no estrictas, unidas con "y" y con "o".
El programa le pide a z3 un punto de la cámara fuera de todas las regiones halladas. Si lo hay, busca una construcción válida en ese punto y agrega su región.
Si z3 responde `unsat`, las regiones cubren todos los pesos reales positivos de la cámara. En particular cubren todos los pesos enteros positivos.

Diferencia con `CZ3`: allá cada construcción aportaba un cono, con una pareja fija por corte. Acá aporta la región exacta, con un "o" sobre todas las parejas posibles.
Con conos, una cámara mala de `gp5` 4 no cerró con más de 800 construcciones. Con regiones exactas cierra con 31 a 61.

**Familias.**
- **OM (pila de recta fija).** Datos: un orden `σ` de `R` y un orden `ω` de los lugares (`W2F` §6.12). Un lugar es un punto de `L` o un lugar virtual por cada recta de `R` sin anfitrión.
  Con ternas colineales, una clase puede llevar varias fichas. La definición no cambia: la clase de una recta por `r_s` va en el lugar de esa recta.
  Región: el Lema 4 entre cada par de etapas seguidas. Para cada corte propio `l'` de la etapa `s + 1`: "o" sobre los cortes propios `l` de la etapa `s` de `l' ≤ l ≤ l' + a(r_{s+1})`.
  No se pide que `σ` sea decreciente.
- **P1 (pila libre).** Datos: `σ` y un orden de clases por etapa. Misma región. La halla el buscador exhaustivo de otra IA. Es el último recurso.
- **D (cadenas sobre recta fija).** Datos: un conjunto `P ⊂ L` de puntos pelados, repartidos en dos cadenas ordenadas `Z` y `X`; un orden de rayos por punto pelado; y una pila de recta fija `(σ, ω'')` de `N'' = N ∖ P`.
  Se pide que `N''` conserve al menos 2 puntos de `L`. Región: la de la pila de `N''`, más (C1), (C2) y (C3) del Teorema CW″ (§3), cada una con su "o".
  Los pesos de los primeros puntos de `Z` y de `X` no aparecen.

Las familias OM y P1 son pilas anidadas en 1 eje: dan la Conjetura A literal en su región. La familia D usa 3 ejes.

**Búsqueda en un punto.** Primero recta fija con `σ = (r_1; resto decreciente)`, por búsqueda local sobre `ω`. Después D. Después recta fija con otros `σ`. Al final el buscador exhaustivo.
Cada construcción hallada se controla en el punto: las pilas con el Lema 4 del verificador de otra IA; las D, con masa hasta 90, armando el ideal completo.

Programas: `cubrir_exacto.py` (posición general), `cubrir_rl.py` (`R` cualquiera), `barrer_gp5.py` y `barrer_rl.py` (todas las configuraciones de un tipo).

## 3. Teorema CW″: cadenas de pelado con `R` cualquiera

El Teorema CW′ de `GPAG` §3 está enunciado con `R` en posición general. Acá va el enunciado sin esa hipótesis, con la prueba completa.

**Datos.** `N = L ∪ R`, con `R` cualquiera. Para `u ∈ L`, sus **rayos** son las rectas por `u` cortadas con `R`. Forman una partición de `R`.
Un orden de rayos de `u` da sus sumas prefijas `PS(u)`. La última es `a(R)`.
Sean `Z = (z_1, …, z_i)` y `X = (x_1, …, x_j)` dos listas de puntos de `L`, todos distintos, cada uno con un orden de rayos. Sea `N'' = N ∖ (Z ∪ X)`, con al menos 2 puntos de `L`.
Sea una pila anidada `(P1)` de `N''` con orden `σ = (r_1, …, r_k)`. Sean `f_s` y `u_s` los pesos de la primera y de la última clase de su etapa `s`, y `C_s = a(r_1) + … + a(r_s)`.

**Condiciones.**
- (C1) Para dos puntos seguidos de una misma lista, `u` afuera y `v` adentro: cada `l' ∈ PS(v)` tiene un `l ∈ PS(u)` con `l' ≤ l ≤ l' + a(v)`.
- (C2) Para `x_j`: para cada `s ≤ k` hay `M ∈ PS(x_j)` con `C_s ≤ M ≤ C_s + f_s`.
- (C3) Para `z_i`: para cada `s ≤ k` hay `M ∈ PS(z_i)` con `C_s ≤ M ≤ C_s + u_s`.

**Teorema CW″.** Si valen (C1), (C2) y (C3), `h(N(a)^*)` es una O-sucesión pura. El certificado borra `z_1, …, z_i` por el eje `z`, después `x_1, …, x_j` por el eje `x`, y después `R` por el eje `y` con la pila dada.

*Prueba.* Uso el Teorema W1 de `R8` §1: si `Γ'` es un ideal de orden puro con la función de Hilbert de `N ∖ p`, y su proyección a lo largo de un eje está contenida en la escalera `E_p` de `N / p`, entonces `p` se agrega por ese eje con cualquier peso. W1 pide que `N ∖ p` tenga rango 3; acá vale en cada paso, porque `N ∖ p` contiene a `R` y a dos puntos de `L`.
En un ideal de orden, la proyección a lo largo de un eje es igual a la pared de W1 (el corte con el plano de coordenada 0).
La escalera de una composición de masa `W` es la unión, sobre sus cortes propios `l`, de los rectángulos `\{v < l,\ w < W − l\}`.

*Base.* `Γ''` es el ideal de la pila de `N''` por el eje `y`. La etapa `s` ocupa `C_{s−1} ≤ y < C_s`. Su escalera, de masa `m'' − C_s` con `m'' = a(N'')`, está en el plano `(z, x)`: el corte `l` da `x < l`, `z < m'' − C_s − l`.
- Proyección de `Γ''` a lo largo de `x`: en la franja de la etapa `s`, `z < m'' − C_s − f_s`. La da el primer corte, `l = f_s`.
- Proyección a lo largo de `z`: en la franja de la etapa `s`, `x < m'' − C_s − u_s`. La da el último corte.
Como `N''` tiene al menos 2 puntos de `L`, la pila borra todo `R` y tiene `k` etapas. Eso vale también si `R` tiene ternas colineales: una recta con dos puntos de `L` es `L`.

*Lista `X`, de adentro hacia afuera.* La escalera de `x_j` es la de `(N'' ∪ x_j) / x_j`: sus clases son los rayos de `x_j`, en el orden elegido, y al final la clase de los puntos de `L` de `N''`, que no es vacía.
Está en el plano `(z, y)`: el corte `l ∈ PS(x_j)` da `y < l`, `z < m'' − l`. `a(R)` es un corte propio.
La franja `s` de la proyección de `Γ''` cabe en el rectángulo del corte `M` si `C_s ≤ M` y `m'' − C_s − f_s ≤ m'' − M`. Es (C2).
Para `x_t` con `t < j`: la proyección del ideal anterior es la escalera de `x_{t+1}`. Su masa es menor en `a(x_{t+1})`. Un rectángulo de corte `l'` cabe en el de corte `l` si `l' ≤ l ≤ l' + a(x_{t+1})`. Es (C1).

*Lista `Z`, de adentro hacia afuera.* La escalera de `z_i` está en el plano `(x, y)`: el corte `l` da `y < l`, `x < m'' + a(X) − l`.
La proyección a lo largo de `z` del ideal con toda la lista `X` tiene dos partes.
- La de los bloques de `X`: `x < a(X)`, `y < a(R)`. Cabe en el rectángulo del corte `a(R)` de `z_i`, que es `y < a(R)`, `x < a(X) + a(L'')`.
- La de `Γ''`, corrida en `a(X)`: en la franja `s`, `x < a(X) + m'' − C_s − u_s`. Cabe en el rectángulo del corte `M` si `C_s ≤ M ≤ C_s + u_s`. Es (C3).
Para `z_t` con `t < i`: como en la lista `X`. Es (C1).
Cada paso es W1. En ningún paso se usó que `R` esté en posición general. ∎

Notas.
- Con `R` en posición general es el Teorema CW′ de `GPAG`, revisado por una tercera IA (`W2F` §9).
- Con `Z` o `X` vacías, la condición correspondiente no se pide.
- En las fórmulas del programa, (C2) y (C3) se piden para `s < k`. Para `s = k` valen siempre con `M = a(R)`.

## 4. Reducciones

**Simetría.** Un automorfismo de la configuración lleva construcciones válidas a construcciones válidas. Alcanza con una cámara por órbita del estabilizador y una configuración por órbita de los automorfismos del tipo.

**Lema de puntos libres (R1).** Sea `N` una configuración, con o sin puntos libres agregados, con una construcción OM, P1 o D válida en el peso `a`. Sea `N^+ = N ∪ \{f\}` con `f` un punto libre nuevo en `L`. Entonces `N^+` tiene una construcción válida para `a` y cualquier peso de `f`.

*Prueba.*
- OM y P1: poné la clase `\{f\}` primera en todas las etapas. Los cortes de cada etapa son `a(f)` y los cortes viejos más `a(f)`. El corte `a(f)` de la etapa `s + 1` tiene pareja `a(f)` en la etapa `s`. Los demás conservan su pareja.
- D: agregá `f` como primer punto de la lista `Z`. Los rayos de `f` son los puntos de `R`, de a uno. `N''` no cambia.
  Si `Z` no era vacía: ordená los rayos de `f` según el orden de rayos de `z_1`, abriendo cada rayo en sus puntos. Entonces `PS(z_1) ⊆ PS(f)` y vale (C1) entre `f` y `z_1` con `l = l'`.
  Si `Z` era vacía: ordená los rayos de `f` según `σ`. Entonces `PS(f) = \{C_1, …, C_k\}` y vale (C3) con `M = C_s`.
  El peso de `f` no aparece en ninguna condición. ∎

Aplicado varias veces, el lema da cualquier cantidad de puntos libres.

**Anfitriones ausentes.** No uso la reducción "peso 0 = punto ausente" de `CZ3`. Cada conjunto de anfitriones presentes es una configuración distinta y se cubre aparte.

## 5. Resultados

Una fila por tipo de `R`. "Cubiertas" cuenta las cámaras con respuesta `unsat`.

| Tipo | `|R|` | Rectas de 3 o más puntos | Configuraciones | Cámaras | Cubiertas | Construcciones | OM | D | P1 | Máximo por cámara |
|---|---|---|---|---|---|---|---|---|---|---|
| `gp5` | 5 | ninguna | 188 | 12.350 | 12.350 | 187.093 | 184.605 | 2.488 | 0 | 103 |
| `c3a` | 5 | `(0,1,2)` | 150 | 9.900 | 9.900 | 130.028 | 123.672 | 6.356 | 0 | 119 |
| `c3b` | 5 | `(0,1,2)`, `(0,3,4)` | 31 | 1.500 | 1.500 | 14.103 | 12.845 | 1.258 | 0 | 47 |
| `c4` | 5 | `(0,1,2,3)` | 10 | 160 | 160 | 1.092 | 1.065 | 27 | 0 | 29 |
| `c5` | 5 | `(0,1,2,3,4)` | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 1 |
| `gp4` | 4 | ninguna | 21 | 125 | 125 | 659 | 658 | 1 | 0 | 12 |
| `k1` | 4 | `(0,1,2)` | 8 | 64 | 64 | 252 | 247 | 5 | 0 | 14 |
| `c4r4` | 4 | `(0,1,2,3)` | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 1 |
| `gp3` | 3 | ninguna | 4 | 8 | 8 | 12 | 12 | 0 | 0 | 2 |
| `c3` | 3 | `(0,1,2)` | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 1 |
| `gp2` | 2 | ninguna | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 1 |
| `r1` | 1 | ninguna | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

Total: `24.116` cámaras, todas cubiertas. `333.248` construcciones. Tiempo de cómputo: `7.222` s en total, repartido en hasta 3 procesos.
La familia P1 no hizo falta nunca: alcanzaron la recta fija y las cadenas.
Con `|R| = 5`: `23.912` cámaras en 381 configuraciones. Las 13 clases que `CZ3` dejaba abiertas están entre ellas.

**Dónde hacen falta los 3 ejes.** Cuento las cámaras cuyo certificado usa alguna construcción D, según la cantidad de anfitriones en dos rectas (fusiones).
| Tipo | 0 fusiones | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| `gp5` | 0 de 1.024 | 0 de 3.840 | 0 de 4.800 | 69 de 2.320 | 226 de 360 | 6 de 6 |
| `c3a` | 41 de 2.560 | 164 de 4.480 | 312 de 2.400 | 266 de 440 | 20 de 20 | |
| `c3b` | 58 de 960 | 114 de 480 | 27 de 60 | | | |

Lectura.
- En posición general, con a lo sumo 2 fusiones alcanza siempre la recta fija: 1 eje y solo se borra `R`. Coincide con los Teoremas G1 y G2 de `avances-2026-12-02/insercion/`.
- Con 3 o más fusiones aparecen cámaras que piden 3 ejes. Es el núcleo tipo Fano.
- Con una terna colineal en `R` hacen falta 3 ejes aun sin fusiones. La terna actúa como una fusión.
- Toda construcción D de estos certificados pela un solo punto de `L`: `6.815` veces un anfitrión de dos rectas y `3.287` veces uno de una recta. Nunca un punto libre.
- Es un conteo sobre los certificados hallados. Otro certificado de la misma cámara podría no usar D.

**Prueba del Teorema L5.** Sea `N` con una recta `L` y `k = |N ∖ L| ≤ 5`. Como `N` tiene rango 3, `k ≥ 1`. Entonces `N` es una configuración de la tabla más puntos libres.
Para esa configuración y el orden de los pesos de `R`, hay una cámara equivalente por simetría con respuesta `unsat`. Entonces el peso `a` cae en la región de una construcción.
Una construcción OM o P1 válida es una pila anidada: da un ideal de orden puro con la función de Hilbert correcta (Lema 4 de sesiones anteriores). Una construcción D válida lo da por el Teorema CW″ (§3).
El Lema de puntos libres (§4) agrega los puntos libres que falten. ∎ (por cómputo)

**Control cruzado con hasta 9 puntos (no es un resultado nuevo).** El Teorema D del 30 de noviembre ya da una pila anidada en 1 eje para todo espacio lineal con a lo sumo 10 puntos y todo peso (`README.md`, "Ten parallel classes"). Lo que sigue lo vuelve a probar hasta 9 puntos con este método. Sirve como control de los dos cómputos.
- *Hasta 8 puntos.* Si `N` tiene una recta con 3 o más puntos, tomala como `L`: quedan a lo sumo 5 puntos fuera y vale el Teorema L5. Si no, todas las rectas tienen 2 puntos; con `L` cualquier recta, `R` no tiene ternas colineales y `L` tiene 2 puntos: vale el Teorema H2 de `W2F` §6.2.
- *9 puntos.* Con una recta de 4 o más puntos vale el Teorema L5. Con todas las rectas de 2 puntos vale H2. Queda la recta más larga de 3 puntos: lo cubre el barrido que sigue.

**Barrido de 9 puntos.** `barrer_9puntos.py`. Sea `N` con 9 puntos y recta más larga de 3 puntos. Tomá como `L` una recta de 3 puntos: quedan 6 puntos en `R`.
Una configuración es: las ternas colineales dentro de `R`, y para cada punto `u` de `L` los pares de `R` que están en recta con `u`.
Hay `294.571` configuraciones etiquetadas, con los tres puntos de `L` sin orden. Para cada una alcanza la cámara `012345`: una permutación de `R` lleva cualquier orden de pesos a ese.
Filtro: se corren solo las configuraciones donde `L` tiene invariante máximo entre las rectas de 3 puntos de la matroide. El invariante de una terna son los grados de sus puntos, de mayor a menor; el grado es la cantidad de rectas de 3 puntos por el punto.
El máximo es lexicográfico. Con empate se corren todas las ternas empatadas. Toda matroide tiene una terna de invariante máximo.
La lista de configuraciones es cerrada por permutaciones de `R` y el filtro es invariante por ellas. Quedan `90.931` corridas.
Resultado: las `90.931` quedan cubiertas. `799.829` construcciones: `799.433` de recta fija y `396` de cadenas. Máximo por corrida: 57. Tiempo: `4.903` s (`resumen_9p.txt`).
Diferencia con el Teorema D: allá el certificado es siempre una pila en 1 eje. Acá `396` construcciones usan 3 ejes.

**Certificados.** Un archivo por tipo, con una línea por cámara: `certs_gp5.jsonl.gz`, `certs_c3a.jsonl.gz`, `certs_c3b.jsonl.gz`, `certs_otros.jsonl.gz`. El barrido de 9 puntos está en `certs_9p.jsonl.xz`, con una línea por corrida. Sus SHA-256 están en `huellas.txt`.
`python3 empaquetar.py desempaquetar certs_gp5.jsonl.gz` recrea las carpetas con un archivo por cámara. Resumen: `resumen_barridos.txt`. Registros de las corridas: `registros_barridos.tar.gz`.

**Fuera del teorema: una configuración con 6 puntos.** `R` = los 6 puntos de un hiperóvalo de `PG(2,4)` y `L` = una recta exterior, con sus 5 puntos; cada punto de `L` está en 3 rectas de `R`. Son 11 puntos.
Su estabilizador tiene orden 120 y deja 6 cámaras. Las 6 quedan cubiertas, con 206 a 325 construcciones cada una (`barrer_gp6.py`, `certs_gp6_hiperovalo.jsonl.gz`).
Entonces vale la conjetura de Stanley para esa configuración con todo peso. No cubre sus subconfiguraciones. Estos 6 certificados solo tienen el control del programa de búsqueda; el verificador independiente no los miró.
Ahí aparecen cadenas más largas: de `1.289` construcciones D, `33` pelan dos puntos y una pela tres. Con 5 puntos fuera de `L` todas pelan uno solo.
Un barrido completo con `|R| = 6` no es viable así: hay `14.578.423` configuraciones etiquetadas en posición general.

**Otras muestras con 6 puntos en posición general** (`prueba_gp6.py`, registro `gp6_muestras_resultado.log`). Una cámara por corrida; solo el control del programa de búsqueda.
- Las 15 rectas de `R` con anfitrión propio (15 puntos en `L`, dimensión 21): dos cámaras cubiertas, con 39 y 55 construcciones, todas de recta fija.
- Una configuración mixta, con 2 anfitriones en tres rectas, 3 en dos y 3 en una: dos cámaras cubiertas, con 251 y 576 construcciones.

**Donde estas familias no alcanzan: `PG(2,3)` completo.** `prueba_pg23.py`: `R` = los 9 puntos afines, `L` = la recta del infinito; cada punto de `L` es anfitrión de 3 rectas de 3 puntos. Hay 840 cámaras.
En la cámara `012345678`, después de 37 construcciones, z3 dio un punto sin construcción de ninguna de las tres familias:
`a(r_0..r_8) = (36, 36, 36, 36, 36, 34, 12, 9, 8)`, `a(u_0..u_3) = (16, 1, 51, 21)`. El buscador exhaustivo confirma que ahí no hay pila `(P1)`.
No contradice el Teorema P13-Stanley de `avances-2026-11-30/pg23/w2/`: ese usa el pelado W2 de puntos de `R`, que acá no está entre las familias.
Lectura: con 9 puntos en `R` y solo 4 lugares hace falta pelar puntos de `R`. Es el esquema de dos escalas de `W2F` §6.10.

## 6. Validación propia

No es la verificación independiente. Usa las mismas fórmulas del programa de búsqueda.

`validar_rl.py`, registros `validacion_propia.log` y `validacion_c3a.log`. Para una muestra de certificados al azar de cada tipo:
- rehace la respuesta `unsat` con las fórmulas reconstruidas desde el archivo;
- compara cada fórmula con un predicado numérico directo en puntos enteros al azar;
- pasa cada punto que cae en una región por el verificador de otra IA: Lema 4 para las pilas, ideal completo en 3 ejes para las construcciones D de masa chica;
- muestrea puntos enteros de la cámara, con pesos hasta 200, y controla que caen en alguna región.

| Tipo | Certificados | Construcciones (D) | Desacuerdos | Pilas correctas | Ideales completos de 3 ejes | Malos | Puntos de cubrimiento | Sin cubrir |
|---|---|---|---|---|---|---|---|---|
| `gp5`, patrones completos | 39 | 1.283 (149) | 0 | 535 | 99 | 0 | 58.500 | 0 |
| `gp5`, resto | 120 | 1.686 (2) | 0 | 1.706 | 1 | 0 | 180.000 | 0 |
| `c3a` | 198 | 2.382 (73) | 0 | 3.237 | 111 | 0 | 297.000 | 0 |
| `c3b` | 90 | 952 (125) | 0 | 1.465 | 166 | 0 | 135.000 | 0 |
| `c4` | 40 | 266 (4) | 0 | 967 | 15 | 0 | 60.000 | 0 |
| `gp4`, `k1` y tipos chicos | 53 | 252 (0) | 0 | 906 | 0 | 0 | 79.500 | 0 |

En todos los certificados de la muestra la respuesta `unsat` se repitió.
Barrido de 9 puntos (`validar_9p.py`, registro `validacion_9p.log`): `922` corridas al azar. `unsat` repetido en las `922`; `8.017` construcciones sin desacuerdos; `3.593` pilas correctas; `276.600` puntos de cubrimiento, todos cubiertos.
Además, `validar_cubrimiento.py` sobre las tres cámaras malas de `gp5` 4 y el cuadrángulo tipo Fano: `6.520` puntos sin desacuerdos, `578` ideales completos de 3 ejes, `80.000` puntos de cubrimiento.

## 7. Revisión y verificación independiente

**Revisión de los lemas (5 de diciembre).** Informe: [`revision_cw2_INFORME.md`](revision_cw2_INFORME.md), de otra IA (Claude Opus 5.5), en una sesión nueva. Ningún humano la revisó.
- Teorema CW″: correcto. No usa posición general. Rehízo a mano las paredes de la base, de `X` y de `Z`. Cuatro imprecisiones de redacción, corregidas en esta versión.
- Lema de puntos libres: correcto para OM, P1 y D.
- Controles del revisor, con código propio: `3.646` certificados CW″ armados como ideales completos, `3.031` de ellos con ternas o más puntos colineales en `R`. `0` fallas. Control negativo: `4.076` casos con una condición violada, todos rechazados.
- Lema de puntos libres: `7.292` certificados D y `9.230` pilas con 1 y 2 puntos libres nuevos. `0` fallas.
- No revisó la prueba de W1, el Teorema 1′, el Lema 4, la fórmula de `h` de la biblioteca ni el cubrimiento con z3.

**Verificación independiente de los certificados (5 de diciembre).** Informe: [`verificador_indep_INFORME.md`](verificador_indep_INFORME.md), de otra IA (Claude Opus 5.5), en una sesión nueva. Ningún humano la revisó.
Escribió su verificador desde las definiciones, sin abrir los programas del autor. Programas `verificador_indep*.py`.
- **Cubrimiento.** Rehízo la fórmula de cada región y pidió a z3 un punto fuera de todas. Respuesta `unsat` en todos los certificados de los tres tipos grandes: `gp5` `12.350` de `12.350`, `c3a` `9.900` de `9.900`, `c3b` `1.500` de `1.500`.
  Ninguna construcción inválida: ningún lugar falta, ningún rayo difiere de la geometría.
- **Solidez por muestreo.** Buscó puntos enteros dentro de cada región y los pasó por la biblioteca de una tercera IA. Revisó todas las construcciones D y una fracción de las pilas.
  `29.043` ideales completos de D en 3 ejes, `22.842` de ellos con ternas colineales en `R`. `39.457` ideales completos de pilas. Masas de 10 a 90. `0` fallas.
- **Enumeración.** Enumeró por su cuenta las configuraciones y los órdenes: `12.350`, `9.900` y `1.500` pares. No falta ninguno y no sobra ningún archivo.
- **Controles negativos.** Con la mitad de las construcciones quitadas, 17 de 30 certificados dejan de ser `unsat`; todo certificado tiene alguna construcción esencial. Con la fórmula deformada, el muestreo detecta el error en `660` de `660` puntos.
- **Ambigüedad que resolvió.** En (C1), (C2) y (C3) las sumas prefijas incluyen la suma total de los rayos. Con solo prefijos propios, 263 de 299 certificados con D dejan de cerrar. El texto de §3 ya lo dice así: "la última es `a(R)`".
- **Dato.** Todas las construcciones D de los certificados pelan un solo punto de `L`. La condición (C1) no se usa nunca en los datos.
- **Límites que declara.** Confía en z3 y en la biblioteca de la tercera IA. El muestreo no es una prueba de solidez de las fórmulas; la solidez es el Lema 4 y el Teorema CW″.
- **Tipos chicos.** En una segunda pasada extendió su verificador a `c4`, `c5` y los tipos con `|R| ≤ 4`: los `366` certificados dan `unsat`; `5.973` ideales completos de pilas y `99` de D, `0` fallas; la enumeración da `366` pares y no falta ninguno.
- Con eso, las `24.116` cámaras tienen la respuesta `unsat` repetida por un programa escrito por otra IA.

**Revisión de la lógica de reducción (5 de diciembre).** Informe: [`revision_logica_INFORME.md`](revision_logica_INFORME.md), de otra IA (Claude Opus 5.5), en una sesión nueva. Ningún humano la revisó.
- Marco, simetría, prueba del Teorema L5 y control cruzado con 8 y 9 puntos: sin errores lógicos. Tres ajustes de redacción, aplicados en esta versión.
- Enumeró desde cero los espacios lineales con `k ≤ 5`, sin tope de rectas por anfitrión: salen 1, 1, 2, 3 y 5 tipos, y un anfitrión está en a lo sumo 2 rectas de `R`. Las 12 filas de la tabla de §5 coinciden con su conteo.
- Barrido de 9 puntos: lo enumeró por otro camino. Sin filtro `294.571` configuraciones; con filtro `90.931`. Los registros tienen cada índice una vez, todos cubiertos. El filtro es invariante por permutaciones de `R`: `6.200` pruebas, `0` diferencias.
- No revisó certificados, fórmulas, z3, CW″, R1, Lema 4, W1 ni la prueba de H2.

**Barrido de 9 puntos: verificación independiente.** Mismo verificador, sección "Barrido de 9 puntos" de `verificador_indep_INFORME.md`; programas `verificador_indep_9p*.py`.
- Repitió el `unsat` en las `90.931` corridas, con fórmulas propias. `799.433` construcciones OM y `396` D, ninguna inválida.
- Armó `1.188` ideales completos de D (`1.125` con ternas colineales dentro de `R`) y `10.041` de pilas. `0` fallas.
- Su enumeración da `294.571` configuraciones; el filtro deja `90.931`, que coinciden una a una con los archivos. El invariante se compara en orden lexicográfico.
- Prueba de escapes: `33.000` matroides al azar y `73.707` pares (matroide, terna máxima, pesos). Todos tienen corrida y el vector de pesos cae en alguna región.
- Límites que declara: confía en z3 y en la biblioteca de la tercera IA; el muestreo no es prueba.

## 8. Límites

- El resultado depende de z3 para las respuestas `unsat` y de los Teoremas W1 y Lema 4 de sesiones anteriores.
- Con 6 puntos fuera de `L` hay muchas más configuraciones y cámaras. Solo probé muestras (§5).
- Las tres familias no alcanzan para `PG(2,3)` completo (§5). Para más puntos en `R` hay que sumar el pelado de puntos de `R`.
- El método no explica por qué alcanza. La Conjetura GP de `W2F` sigue abierta para `|R| ≥ 6`.

## 8 bis. Motor general de pelado (en construcción)

`pelado_general.py`. Una construcción es una sucesión cualquiera de etapas `(punto, eje, orientación, orden de clases)`. Los puntos pelados pueden ser de `L` o de `R`.
Validez: el Teorema W1 en cada etapa. Para la etapa `i` se miran las etapas `j > i` hasta la primera del mismo eje, inclusive.
Un bloque de otro eje se proyecta en un rectángulo. Uno del mismo eje, en su escalera. Cada condición es "hay un corte `l` con dos desigualdades lineales".
Entonces la región de validez de cualquier sucesión es una fórmula lineal con "y" y "o". El programa da el control numérico (`valido_num`) y la fórmula de z3 (`formula`).
- Control: `6.000` sucesiones al azar, con ejes, orientaciones y órdenes al azar, en geometrías con y sin ternas colineales. `valido_num` coincide con el ideal completo de otra IA en las `6.000`; `194` son válidas (`pelado_general_control.log` y una corrida con otra semilla).
- No está integrado al bucle de cubrimiento. Falta la búsqueda: dado un punto de pesos, hallar una sucesión válida.
- Prueba hecha (`pg23_un_punto.py`): en el punto de `PG(2,3)` de §5, con dos puntos de `R` pelados por `z` y `x` y una pila de recta fija con `σ` decreciente como base, no apareció certificado. La búsqueda es pobre: casi no hay pilas de recta fija con 7 puntos en `R` y 4 lugares. No dice nada sobre `PG(2,3)`.

## 8 ter. Intento con pilas de 1 eje solamente (sin cerrar)

Pregunta: ¿el Teorema L5 vale también como Conjetura A literal, con pilas anidadas en 1 eje?
`cubrir_1eje.py` repite el cubrimiento sin la familia D. Usa la recta fija y una familia G1: pilas anidadas que borran puntos de `L` y de `R` en un orden cualquiera.
Para cada punto de pesos prueba órdenes de borrado candidatos (peso decreciente, puntos de `L` primero, un punto de `L` metido en el orden de `R`, y algunos al azar). El buscador exhaustivo de otra IA halla los órdenes de clases.

Prueba corta, con tope de 500 s, en las tres cámaras malas de `gp5` 4 (`cubrir_1eje_corto.log`):

| Cámara | Resultado | Construcciones | Recta fija | G1 |
|---|---|---|---|---|
| `01234` | sin cerrar | 235 | 61 | 174 |
| `01243` | sin cerrar | 586 | 154 | 432 |
| `40123` | sin cerrar | 450 | 100 | 350 |

Lectura.
- Ninguna cerró. Con la familia D esas cámaras cierran con 31 a 61 construcciones.
- En los `1.271` puntos de muestra apareció siempre una pila de 1 eje. No hallé un punto sin pila de 1 eje.
- Las regiones de 1 eje son chicas en esa zona: hacen falta muchas. No sé si la cantidad es finita.
- Entonces la Conjetura A literal para `|N ∖ L| ≤ 5` queda **abierta**. No hay evidencia en contra.

Corrida larga: `sh correr_1eje_largo.sh`, por la cola, con tope de 3 horas por cámara. Registro: `cubrir_1eje_largo.log`.
**Primer resultado: la cámara `40123` quedó cubierta solo con pilas de 1 eje.** `877` construcciones (`114` de recta fija y `763` de la familia G1) en `1.174` s. Solo tiene el control del programa de búsqueda; falta la verificación independiente.
**Resultado final de la corrida larga** (`cubrir_1eje_largo.log`):

| Cámara | Resultado | Construcciones | Recta fija | G1 | Tiempo |
|---|---|---|---|---|---|
| `40123` | **cubierta en 1 eje** | 877 | 114 | 763 | 1.174 s |
| `01243` | cortada por el tope de 3 horas | 2.912 | 234 | 2.678 | 10.800 s |
| `01234` | cortada por el tope de 3 horas | 2.745 | 180 | 2.565 | 10.800 s |

- En las dos cámaras cortadas nunca faltó una pila de 1 eje: cada punto que dio z3 tuvo la suya.
- El ritmo no baja: cerca de 100 construcciones nuevas cada 3 a 15 minutos hasta el final. No hay señal de cierre cercano.
- La Conjetura A literal para `|N ∖ L| ≤ 5` sigue **abierta**. Una cámara mala cierra en 1 eje; las otras dos no cerraron con 3 horas.
- Idea sin probar: regiones más grandes. La familia G1 fija el orden de borrado y los órdenes de clases. Una familia con órdenes de clases que dependen de los pesos daría regiones mayores.
Si una cámara cierra, el registro dice "CUBIERTO en 1 eje" y queda su certificado `cert_1eje_gp5_175_<orden>.json.gz`. Ese certificado no tiene verificación independiente.

## 8 quater. Cubrimiento con pelado de puntos de `R` (en prueba)

`cubrir_w2.py` suma al bucle dos familias del motor general: W1g (un punto de `R` pelado por el eje `z`) y W2g (dos puntos de `R`, por `z` y por `x`), sobre una pila `(P1)` de lo que queda. Su región es la fórmula exacta de `pelado_general.py`.
Objetivo: `PG(2,3)` menos un punto afín. Tiene 12 puntos (`R` con 8, `L` con 4) y 840 cámaras. **Corrección del 5 de diciembre:** ya está cerrado. El Teorema P12 (`avances-2026-11-30/pg23/ec`) da una pila anidada en 1 eje para todo peso, por cómputo y con tres verificadores. Una versión anterior de este párrafo decía que estaba abierto: era falso. Esta corrida solo mide hasta dónde llegan las familias de este cubrimiento.
Prueba corta en la cámara `01234567`, con tope de 420 s: `572` construcciones sin cerrar (`34` de recta fija, `182` de cadenas, `356` pilas `(P1)` libres). Nunca faltó construcción y nunca hizo falta pelar puntos de `R`.
Corrida con tope de 2 horas (`cubrir_w2_pg23m1.log`): **se detuvo sin cerrar.** Después de `1.049` construcciones (`39` de recta fija, `315` de cadenas, `692` pilas `(P1)` libres y `3` con un punto de `R` pelado), z3 dio un punto sin construcción:
`a(r_0..r_7) = (195, 154, 133, 64, 58, 46, 7, 3)`, `a(u_0..u_3) = (31, 104, 36, 38)`.
No es un contraejemplo. La búsqueda es limitada: las pilas `(P1)` y las bases solo prueban `σ = (r_1; resto decreciente)`, y el pelado de `R` solo prueba uno o dos puntos por los ejes `z` y `x`.
Por el Teorema P12, ese punto de pesos tiene una pila anidada en 1 eje. Entonces a las familias de este cubrimiento les falta búsqueda: otros órdenes `σ`, cadenas más largas de puntos de `R` y cadenas mixtas de puntos de `R` y de `L`.
Lectura: con estas familias el método no llega a 12 puntos con `|R| = 8`. No dice nada nuevo sobre `PG(2,3)` menos un punto.

## 9. Cómo correr

```
python3 cubrir_exacto.py fano libre 300          # cuadrángulo tipo Fano; 1 segundo
python3 cubrir_exacto.py gp5_4 01234 600         # una cámara mala de gp5 4; 2 segundos
python3 validar_cubrimiento.py gp5_4 01234       # validación propia de ese certificado
python3 barrer_gp5.py 0 1 certs_completos 900 completos     # los 11 patrones completos de posición general
python3 barrer_gp5.py 0 2 certs_incompletos 900 incompletos # el resto; lanzar también el trabajador 1
python3 barrer_rl.py c3b 0 1 certs_c3b 900       # dos ternas colineales con un punto común
python3 barrer_rl.py c3a 0 2 certs_c3a 900       # una terna colineal; lanzar también el trabajador 1
python3 validar_rl.py c3b certs_c3b 0.05         # validación propia por muestreo de certificados
python3 empaquetar.py desempaquetar certs_c3b.jsonl.gz     # recrea la carpeta certs_c3b desde el paquete
python3 verificador_indep.py c3b certs_c3b       # verificador independiente, de otra IA
python3 barrer_gp6.py hiperovalo certs_gp6       # las 6 cámaras del hiperóvalo; 10 minutos
python3 prueba_pg23.py 012345678 1500            # PG(2,3): se detiene en un punto sin construcción
python3 barrer_9puntos.py 0 3 certs_9p 900       # barrido de 9 puntos; lanzar también los trabajadores 1 y 2; 30 minutos
python3 validar_9p.py 0.01                       # validación propia del barrido de 9 puntos
python3 pelado_general.py control 1 3000         # control del motor general de pelado
python3 cubrir_1eje.py gp5 175 40123 500         # cubrimiento con pilas de 1 eje; no cierra en ese tiempo
python3 cubrir_w2.py pg23m1 01234567 7200        # PG(2,3) menos un punto, una cámara; usar la cola
```

Usá la cola de la Mac para los barridos.
