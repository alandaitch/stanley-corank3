# Recta liviana: pila en 1 eje con hasta 5 puntos fuera de `L`

Fecha: 5 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-05/recta-liviana/`.
Referencias: `CUB` = `avances-2026-12-05/cubrimiento/RESULTADO.md` (Teorema L5 y método). `RF` = `avances-2026-12-04/w2-fichas/RESULTADO.md` (pilas de recta fija, Conjeturas RL y RLω).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| RL5 | **Teorema RL5**: `|N ∖ L| ≤ 5` y cada anfitrión pesa a lo sumo lo que pesa cada punto de `R`. Hay pila `(P1)` de recta fija, anidada en 1 eje | **Probado por cómputo** (§3): `24.116` cámaras, todas `unsat`. Verificación con el verificador de otra IA: §5 |
| RL4⁺ | **Teorema RL4⁺**: `|N ∖ L| ≤ 4` y cada anfitrión pesa a lo sumo el **segundo punto más pesado** de `R`. Misma conclusión | **Probado por cómputo** (§3): `366` cámaras, todas `unsat`: `204` con `|R| ≤ 4` y `162` de los tipos `c4` y `c5`. Misma verificación |
| FR3 | Con 5 puntos la cota de RL4⁺ no alcanza, ni en posición general | **Probado por cómputo** (§4): instancias de `gp5`, `c3a` y `c3b` sin pila de recta fija, con búsqueda completa |
| RL5g | **Teorema RL5g**: `R` en posición general, `|R| ≤ 5`, y cada anfitrión pesa a lo sumo el **tercer punto más pesado** de `R`. Misma conclusión | **Probado por cómputo** (§3): las `12.350` cámaras de `gp5`, todas `unsat`. Verificación: §5 |
| RL5c | Con una terna colineal (tipo `c3a`) alcanza el **cuarto punto más pesado** de `R`. Entonces con `|N ∖ L| = 5`, en todos los tipos, alcanza que cada anfitrión pese a lo sumo el segundo punto más liviano de `R` | **Probado por cómputo** (§3): las `9.900` cámaras de `c3a`, todas `unsat`. Verificación: §5 |
| FR4 | Con una terna colineal, la cota de RL5g no alcanza | **Probado por cómputo** (§4): una instancia del tipo `c3a`, con búsqueda completa |
| R2 | **Regla R2** (otra IA): con `|R| ≤ 5` en posición general y la hipótesis de RL5, alcanzan 8 construcciones explícitas por cámara, sin búsqueda | **Probado por cómputo por otra IA** (§6 bis, `regla_INFORME.md`): `unsat` en las `12.483` cámaras. Revisado por una tercera IA: `4.350.000` instancias de control directo, `0` fallas |
| FR1 | Con 5 puntos, la cota "el punto más pesado de `R`" tampoco alcanza | **Probado por cómputo** (§4): dos instancias sin pila de recta fija, con búsqueda completa |
| SON | Con 6, 7 y 8 puntos en posición general | **Evidencia** (§6): con la cota de RL5, `900` instancias, todas con pila de recta fija. Con "el segundo más pesado", `34` de `900` sin pila hallada |

Lectura corta.
- El Teorema L5 de `CUB` da la conjetura de Stanley con hasta 5 puntos fuera de `L`, por 3 ejes. La versión en 1 eje (Conjetura A literal) quedó abierta.
- Acá sale la versión en 1 eje en un régimen entero de pesos: los puntos de `L` que importan son livianos frente a `R`.
- Alcanza una sola familia de construcciones: las pilas de recta fija de `RF`. No hace falta pelar nada.
- Es la Conjetura RLω de `RF` para `|R| ≤ 5`, y también vale con ternas colineales.
- Con hasta 4 puntos fuera de `L` la hipótesis se puede aflojar mucho: alcanza con comparar contra el segundo punto más pesado de `R`.
- Con 5 puntos esa versión débil es falsa. Hay instancias sin pila de recta fija, también en posición general.
- Con 5 puntos en posición general alcanza una cota intermedia: el tercer punto más pesado de `R`, que es la mediana.

---

## 1. Marco

`N` es una matroide simple de rango 3 con pesos enteros positivos. `L` es una recta de `N`, con todos los puntos de `N` sobre ella, y `R = N ∖ L`. Una recta tiene al menos 2 puntos, y `R` no es vacío porque el rango es 3.
Una **recta de `R`** es una recta de `N`, distinta de `L`, con al menos dos puntos de `R`. Un **anfitrión** es un punto de `L` que está sobre alguna recta de `R`. Los demás puntos de `L` son **libres**.
Una **pila de recta fija** borra los puntos de `R` en un orden `σ` y ordena las clases de cada etapa por un orden fijo `ω` de sus lugares (`RF` §6.12; con ternas colineales, `CUB` §2). Es una pila `(P1)` en 1 eje.
Su validez es el Lema 4 entre etapas seguidas. Para `(σ, ω)` fijos, el conjunto de pesos donde vale es una fórmula de desigualdades lineales con "y" y "o": la **región** de la construcción.

---

## 2. Enunciados

**Teorema RL5 (asistido por computadora).** Sea `N` con una recta `L` y `1 ≤ |N ∖ L| ≤ 5`. Suponé que cada anfitrión pesa a lo sumo lo que pesa cada punto de `R`. Entonces `(N, a)` tiene una pila de recta fija anidada. Vale la Conjetura A literal para `(N, a)`. Los puntos libres de `L` pueden pesar cualquier cosa.

**Teorema RL4⁺ (asistido por computadora).** Sea `N` con una recta `L` y `1 ≤ |N ∖ L| ≤ 4`. Suponé que cada anfitrión pesa a lo sumo lo que pesa el segundo punto más pesado de `R`. Entonces `(N, a)` tiene una pila de recta fija anidada.
La misma conclusión vale con `|N ∖ L| = 5` si `R` tiene cuatro o cinco puntos sobre una recta (tipos `c4` y `c5`).

**Teorema RL5g (asistido por computadora).** Sea `N` con una recta `L`, `R = N ∖ L` en posición general y `1 ≤ |R| ≤ 5`. Suponé que cada anfitrión pesa a lo sumo lo que pesa el tercer punto más pesado de `R`; con menos de tres puntos en `R`, el más liviano. Entonces `(N, a)` tiene una pila de recta fija anidada.
La misma conclusión vale si `R` son cinco puntos con dos ternas colineales (tipo `c3b`).

Las dos hipótesis miran solo a los anfitriones. Con `|R| = 1` no hay anfitriones.

---

## 3. Método y resultado

Es el cubrimiento exacto de `CUB` §2, con dos cambios.
- La cámara lleva una restricción más: `a(u) ≤ a(r)` para cada anfitrión `u`, con `r` el punto más liviano de `R` en el orden de la cámara (RL5), el segundo más pesado (RL4⁺) o el tercero (RL5g).
- La única familia es la pila de recta fija. No hay cadenas de pelado ni pilas `(P1)` libres.

z3 da un punto de pesos fuera de todas las regiones. La búsqueda local de `RF` halla ahí una pila de recta fija. Se agrega la negación de su región. Cuando z3 responde `unsat`, toda la cámara está cubierta.
Configuraciones y cámaras: las mismas del Teorema L5. Una configuración por órbita y una cámara por órbita del estabilizador. Cada conjunto de anfitriones presentes es una configuración aparte.
Los puntos libres se agregan con el Lema de puntos libres de `CUB` §4: el punto libre va primero en todas las etapas. La pila sigue siendo de recta fija.

Programas: `barrer_liviano.py` (posición general) y `barrer_liviano_rl.py` (todos los tipos de `CUB`). La variable de entorno `COTA` elige la hipótesis.

**Resultado con la hipótesis de RL5** (anfitriones a lo sumo el punto más liviano de `R`).

| Tipo de `R` | Cámaras | Cubiertas | Construcciones |
|---|---|---|---|
| `gp5`: 5 puntos en posición general | 12.350 | 12.350 | 90.484 |
| `c3a`: una terna colineal | 9.900 | 9.900 | 66.158 |
| `c3b`: dos ternas colineales | 1.500 | 1.500 | 7.480 |
| `c4`, `c5`, `gp4`, `k1`, `c4r4`, `gp3`, `c3`, `gp2`, `r1` | 366 | 366 | 874 |
| **Total** | **24.116** | **24.116** | **164.996** |

Ninguna cámara quedó sin cubrir ni se cortó por tope. La más lenta tardó `5,7` segundos. En promedio cada cámara usa unas 7 construcciones.
Comparación: sin la hipótesis, esas cámaras necesitan además cadenas de pelado en 3 ejes (`CUB` §5), y con pilas de 1 eje generales dos cámaras no cerraron en 3 horas (`CUB` §8 ter).

*Prueba del Teorema RL5.* `N` es, salvo isomorfismo, una configuración de la tabla más puntos libres (`CUB` §5). Ordená los pesos de `R`: caen en una cámara, o en la imagen de una cámara por un automorfismo.
La hipótesis solo compara pesos de anfitriones con pesos de puntos de `R`. Un automorfismo de la configuración lleva anfitriones a anfitriones y `R` a `R`: la hipótesis se conserva.
z3 trabaja con pesos reales. La respuesta `unsat` dice que todo vector real de la cámara con la hipótesis está en la región de alguna pila de recta fija; los vectores enteros son un caso particular. El Lema 4 vale igual con pesos reales.
El Lema de puntos libres agrega los puntos libres que falten. ∎ (por cómputo)

**Resultado con la hipótesis de RL4⁺** (anfitriones a lo sumo el segundo punto más pesado de `R`).

| Tipo de `R` | Cámaras | Cubiertas | Sin pila de recta fija hallada |
|---|---|---|---|
| Todos los tipos con `|R| ≤ 4`: `gp4`, `k1`, `c4r4`, `gp3`, `c3`, `gp2`, `r1` | 204 | 204 | 0 |
| `c4` y `c5` (5 puntos, cuatro o cinco sobre una recta) | 162 | 162 | 0 |
| `gp5` | 12.350 | 12.317 | 33, en 4 configuraciones |
| `c3a` | 9.900 | 9.851 | 49, en 7 configuraciones |
| `c3b` | 1.500 | 1.494 | 6, en 1 configuración |

Las 366 cámaras de las dos primeras filas dan el Teorema RL4⁺, con la misma prueba. Usan `1.413` construcciones.
En las otras tres filas, "sin hallar" quiere decir que la búsqueda local no halló pila en el punto que dio z3. No es una prueba de que no exista. En un caso de cada tipo sí lo es: ver §4.

**Resultado con la hipótesis de RL5g** (anfitriones a lo sumo el tercer punto más pesado de `R`). Solo los tres tipos donde falló la cota anterior.

| Tipo de `R` | Cámaras | Cubiertas | Construcciones | Sin pila de recta fija hallada |
|---|---|---|---|---|
| `gp5` | 12.350 | 12.350 | 140.726 | 0 |
| `c3b` | 1.500 | 1.500 | 9.983 | 0 |
| `c3a` | 9.900 | 9.896 | 93.903 | 4, en 1 configuración |

**Con una terna colineal y el cuarto punto más pesado.** Un barrido más, solo para el tipo `c3a`: las `9.900` cámaras quedan cubiertas, con `78.652` construcciones.
Junto con las tablas anteriores da un enunciado para todos los tipos de 5 puntos: **si `|N ∖ L| = 5` y cada anfitrión pesa a lo sumo el cuarto punto más pesado de `R` (el segundo más liviano), hay pila de recta fija anidada.** Para `gp5` y `c3b` vale con el tercero; para `c4` y `c5`, con el segundo.

*Prueba del Teorema RL5g.* Con `|R| = 5`: la primera fila, con la misma prueba que RL5. Con `|R| = 4`: el tercer punto más pesado pesa a lo sumo lo que el segundo, y vale el Teorema RL4⁺. Con `|R| ≤ 3`: es el Teorema RL5. ∎ (por cómputo)

---

## 4. Hasta dónde llega la recta fija

Los programas de esta sección hacen una búsqueda **completa**: todos los órdenes `σ` de `R` por todos los órdenes `ω` de los lugares.

**Con 5 puntos, la cota "el punto más pesado" no alcanza.** Configuración `gp5` 175: cuadrángulo tipo Fano más un punto, con las 10 rectas de `R` con punto en `L` (7 anfitriones).
- `a(r) = (15, 10, 6, 4, 3)` y anfitriones `(15, 15, 15, 15, 15, 1, 1)`: ninguna pila de recta fija, en `604.800` pares `(σ, ω)`.
- `a(r) = (18, 11, 8, 1, 6)` y anfitriones `(18, 18, 18, 1, 18, 2, 14)`: ninguna.
En las dos, cada anfitrión pesa a lo sumo el punto más pesado de `R`. Tienen certificado en 3 ejes, por el Teorema L5.
Tampoco sirve "a lo sumo el doble del más liviano": `a(r) = (17, 15, 13, 12, 11)` con anfitriones `(18, 20, 22, 21, 21, 19, 7)` no tiene pila de recta fija.

**Con 5 puntos, la cota "segundo punto más pesado" no alcanza.** En las tres instancias de abajo cada anfitrión pesa a lo sumo el segundo punto más pesado de `R`, y no hay pila de recta fija.
- Posición general, configuración `gp5` 67: cuatro fusiones, `{r_0 r_1, r_2 r_3}`, `{r_0 r_2, r_1 r_3}`, `{r_0 r_3, r_1 r_4}` y `{r_0 r_4, r_1 r_2}`; las rectas `r_2 r_4` y `r_3 r_4` sin punto en `L`. Pesos `a(r) = (20, 17, 8, 5, 4)` y anfitriones `(9, 14, 14, 17)`: ninguna, en `86.400` pares.
- Tipo `c3a`, configuración 92: la recta `{r_0, r_1, r_2}`; fusiones `{r_0 r_1 r_2, r_3 r_4}`, `{r_0 r_3, r_1 r_4}` y `{r_0 r_4, r_1 r_3}`; y un punto propio para `r_2 r_3`. Pesos `a(r) = (8, 3, 3, 7, 2)` y anfitriones `(7, 7, 7, 4)`: ninguna, en `14.400` pares. Tampoco con `a(r) = (13, 4, 2, 11, 3)` y anfitriones `(10, 11, 11, 6)`.
- Tipo `c3b`, configuración 26: las rectas `{r_0, r_1, r_2}` y `{r_0, r_3, r_4}`, cada una con su punto propio; fusiones `{r_1 r_3, r_2 r_4}` y `{r_1 r_4, r_2 r_3}`. Pesos `a(r) = (2, 5, 2, 5, 1)` y anfitriones `(5, 5, 5, 5)`: ninguna, en `2.880` pares.
Todas tienen certificado en 3 ejes, por el Teorema L5. Con la hipótesis de RL5 esas configuraciones quedan cubiertas.

**Con una terna colineal, tampoco alcanza "el tercer punto más pesado".** Tipo `c3a`, configuración 96: la recta `{r_0, r_1, r_2}`; fusiones `{r_0 r_1 r_2, r_3 r_4}`, `{r_0 r_3, r_1 r_4}`, `{r_0 r_4, r_2 r_3}` y `{r_1 r_3, r_2 r_4}`.
Pesos `a(r) = (12, 10, 9, 1, 1)` y anfitriones `(9, 5, 5, 7)`: ninguna pila de recta fija, en `2.880` pares. El tercer punto más pesado de `R` pesa `9`.

Programas: `frontera.py`, `frontera_gp5.py` y `frontera_ternas.py`. Registros con el mismo nombre.

---

## 5. Verificación

`verificar_liviano.py` reutiliza, sin cambios, el verificador que otra IA escribió para el Teorema L5 (`../cubrimiento/verificador_indep_geo.py` y `verificador_indep.py`; `CUB` §7).
Ese verificador arma su propia geometría y su propia región de cada pila de recta fija, desde las definiciones y sin leer mis programas. Lo único que agrego es la hipótesis: una desigualdad por anfitrión.
- **V1.** Para cada certificado, las regiones armadas por ese verificador cubren la cámara con la hipótesis: z3 responde `unsat`.
- **V2.** El conjunto de ternas (tipo, configuración, cámara) coincide con el del Teorema L5, cuya enumeración ya tiene verificación independiente.
- **V3.** En puntos enteros al azar que cumplen la hipótesis: alguna región contiene al punto, su pila pasa el Lema 4 de la biblioteca de otra IA y, con masa total hasta 110, el ideal completo coincide con `h`.

| Hipótesis | Certificados | V1 | V2 | V3 | Fallas |
|---|---|---|---|---|---|
| RL5 (el más liviano) | 24.249 (`gp3` y `gp4` están dos veces, una por programa) | `unsat` en todos | 24.116 claves; faltan 0, sobran 0 | 5.652 puntos; 5.652 pilas; 4.379 ideales completos | 0 |
| RL4⁺ (el segundo más pesado) | 366 | `unsat` en todos | son las claves de sus 9 tipos | 105 puntos; 105 pilas; 69 ideales completos | 0 |
| RL5g (el tercero más pesado), tipos `gp5` y `c3b` | 13.850 | `unsat` en todos | son las claves de esos 2 tipos | 3.207 puntos; 3.207 pilas; 1.425 ideales completos | 0 |
| El cuarto más pesado, tipo `c3a` | 9.900 | `unsat` en todos | son las claves de ese tipo | 2.310 puntos; 2.310 pilas; 1.480 ideales completos | 0 |

**Revisión por otra IA** (Claude Sonnet 5.5, sesión separada). Informe: [`revision_liviana_INFORME.md`](revision_liviana_INFORME.md). Programas propios `revision_liviana_*`, uno en C++. Revisó los Teoremas RL5 y RL4⁺ y la sección 4; el Teorema RL5g se escribió después de su encargo.
- Lógica: la restricción de los programas es exactamente la hipótesis; la simetría, los empates, el paso de reales a enteros, el Lema de puntos libres y las configuraciones con menos de 2 anfitriones están bien. Cinco reparos de redacción, aplicados en esta versión.
- Contó por su cuenta las órbitas (configuración, cámara): `24.116` para RL5 y `366` para RL4⁺. Coinciden con los paquetes.
- **Control directo del enunciado**, sin certificados: búsqueda completa sobre todos los `σ` y `ω` con motor propio. RL5: `400.000` sorteos y `4.757.294` casos por configuración. RL4⁺: `120.000` y `8.355.623`. Ningún caso sin pila.
  Su motor sí halla casos sin pila fuera de la hipótesis: `545` en `40.000` sorteos con "el segundo más pesado" y 5 puntos.
- Con su propia fórmula del Lema 4, z3 dio `unsat` en los `24.482` certificados de RL5 y RL4⁺. En `527` certificados controló además puntos enteros al azar: ninguno sin construcción válida.
- Confirmó las instancias de §4 que ya estaban escritas, con dos búsquedas propias. No revisó la de `c3a` 96, que es posterior.
- No verificó: el Teorema 1 de la pila, la corrección de z3 ni el Teorema RL5g. Sobre RL5g solo hizo sorteos, sin hallar casos sin pila en `gp5`.

Qué no tiene.
- El Teorema RL5g no tiene revisión de otra IA. Tiene el barrido propio y el control con el verificador reutilizado de la tabla.
- El verificador reutilizado es de otra IA; la línea que agrega la hipótesis es mía. El revisor la leyó y la dio por correcta.
- Las respuestas `unsat` dependen de z3.
- Las tres instancias de §4 salen de un solo programa cada una. Son búsquedas completas y cortas.
- Depende del Lema de puntos libres y del Lema 4, revisados en sesiones anteriores.

---

## 6. Qué es nuevo y qué no

- **No es nuevo** que haya certificado: el Teorema L5 de `CUB` ya da la conjetura de Stanley en todos estos casos, por 3 ejes.
- **Es nuevo** que en este régimen alcance 1 eje y una sola familia. Es la Conjetura A literal en un abierto de pesos, no en una capa.
- Resultados previos en 1 eje con `L` liviano: el Teorema RS de `RF` (pesos de `R` separados), el Teorema γ (diferencias de sumas de `R` mayores que `a(L)`), el Teorema LU (`L` uniforme). Valen para todo `|R|` y piden más hipótesis. Acá no hay hipótesis sobre los pesos de `R`, pero `|R| ≤ 5`.
- Para `|R| ≤ 3` el Teorema E3 de `herramientas/RESULTADO_2.md` ya da la Conjetura A literal con todo peso.
- Las Conjeturas RL y RLω de `RF` quedan probadas para `|R| ≤ 5`. Siguen abiertas para `|R| ≥ 6`.

**Con más puntos (evidencia).** `sondeo_cotas.py`, registro `sondeo_cotas.log`: `R` en posición general con 6, 7 y 8 puntos, patrones al azar con pocas o muchas fusiones, cuatro regímenes de pesos de `R`, y anfitriones al azar bajo la cota o iguales a la cota. La búsqueda es local: no es completa.

| Cota de los anfitriones | 6 puntos | 7 puntos | 8 puntos |
|---|---|---|---|
| el punto más liviano de `R` (hipótesis de RL5) | 400 de 400 con pila | 300 de 300 | 200 de 200 |
| el segundo más pesado | 387 de 400 | 287 de 300 | 192 de 200 |

Con la hipótesis de RL5 la pila aparece siempre y enseguida. Con la cota débil faltan pilas, como con 5 puntos.
**Cámaras enteras con 6 puntos (evidencia exacta por cámara).** `muestra_gp6.py`: patrones completos de 6 puntos en posición general, elegidos al azar, y una cámara al azar. Cada cámara se cubre de forma exacta con la hipótesis de RL5 y solo recta fija, con tope de 15 minutos.
De `600` cámaras, `597` quedaron cubiertas y `3` se cortaron por el tope. Ninguna dio un punto sin pila. Usan unas 46 construcciones por cámara y tardan 40 segundos en promedio. Registro: `muestra_gp6.log`.
Con las cotas intermedias (tercer o cuarto punto más pesado) corrí dos muestras más y las corté a las 9 horas. Ya habían dado al menos un punto sin pila hallada. No lo certifiqué con búsqueda completa: con 6 puntos no sé qué cota intermedia sirve, si alguna.
Un barrido completo de 6 puntos son `244.134` cámaras: unos 100 días de un núcleo con este programa.

**Pregunta abierta.** ¿Cuál es la hipótesis justa sobre los anfitriones para que alcance la recta fija, con `k` puntos en posición general? Con 4 puntos sirve "el segundo más pesado". Con 5 sirve "el tercero" y no "el segundo". No sé cuál es la regla.

---

## 6 bis. Una regla explícita, por otra IA

Informe: [`regla_INFORME.md`](regla_INFORME.md) (Claude Opus 5.5, sesión separada). Le encargué buscar una regla para `(σ, ω)` y una prueba para todo `k`.
- **Regla R2, con `k ≤ 5`.** `σ`: un primer punto entre los 4 más pesados y el resto en orden de peso decreciente. `ω`: uno de dos órdenes fijos de los lugares, tomados del Teorema T de `H4R`; cada lugar fusionado va donde va el par de su ficha que muere primero.
  Son a lo sumo 8 construcciones por cámara y no usan búsqueda. Con la hipótesis de RL5, z3 responde `unsat` en las `12.483` cámaras de posición general. Es otra prueba del Teorema RL5 en posición general, con certificados dados por una regla.
- **Con más puntos la regla no alcanza.** Con 6, 7 y 8 puntos da pila en `397` de `400`, `282` de `300` y `175` de `200` muestras. En las fallas la búsqueda local sí halla pila. Fallan sobre todo los pesos de `R` casi iguales con fusiones densas.
- **Para todo `k`**, el informe prueba un criterio combinatorio que da `(F)` (su Teorema TP) y un lema de absorción del punto más liviano cuando es privado (su Lema AE). No prueba la Conjetura RLω.
- Minería de los certificados de esta nota: los `ω` hallados por la búsqueda no muestran estructura, y solo la mitad de los `σ` tiene la forma "primero libre, resto decreciente".

Respaldo. Sus datos por cámara están en `regla_exacta_*.jsonl.gz`.
**Revisión por una tercera IA** (Claude Sonnet 5.5, sesión separada): [`revision_regla_INFORME.md`](revision_regla_INFORME.md).
- Las pruebas del Teorema TP, del Lema de bordes y de los Lemas AE y AE1 son correctas, con reparos de redacción.
- **Dos frases de las "lecturas" del informe son falsas** (su §5.1): que los dos órdenes de la regla extienden siempre el orden de pares, y que si el criterio TP falla la regla viola `(F)`. No son teoremas y no afectan a R2. No las corregí: el informe es de otra IA.
- La regla R2 está bien definida. El revisor la programó desde el texto y coincide con la del autor.
- Control directo del enunciado de R2 con Lema 4 y programa propio: `4.350.000` instancias con `|R|` de 2 a 5 bajo la hipótesis, `0` fallas. Fuera de la hipótesis y con 6 y 7 puntos su control sí halla fallas.
- No verificó las respuestas `unsat` de z3.

---

## 7. Cómo correr

```
python3 barrer_liviano.py una 5 175 01234                       # una cámara de la configuración más dura; un segundo
python3 barrer_liviano.py 5 0 4 DIR 600                         # barrido de gp5, trabajador 0 de 4; usar la cola
COTA=segundo python3 barrer_liviano.py 5 0 4 DIR 900            # lo mismo con la hipótesis de RL4⁺
python3 barrer_liviano_rl.py c3a 0 3 DIR 600                    # tipos con ternas colineales
python3 empaquetar.py PAQUETE.jsonl.gz DIR                      # un certificado por línea
python3 verificar_liviano.py ultimo SALIDA.jsonl 0 3 certs_liviano_gp.jsonl.gz certs_liviano_rl.jsonl.gz
python3 frontera.py; python3 frontera_gp5.py; python3 frontera_ternas.py   # instancias sin pila de recta fija
python3 sondeo_cotas.py segundo 7 300 5 180                     # sondeo con más puntos
```
