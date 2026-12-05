# Recta liviana: pila en 1 eje con hasta 5 puntos fuera de `L`

Fecha: 5 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-05/recta-liviana/`.
Referencias: `CUB` = `avances-2026-12-05/cubrimiento/RESULTADO.md` (Teorema L5 y método). `RF` = `avances-2026-12-04/w2-fichas/RESULTADO.md` (pilas de recta fija, Conjeturas RL y RLω).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| RL5 | **Teorema RL5**: `|N ∖ L| ≤ 5` y cada anfitrión pesa a lo sumo lo que pesa cada punto de `R`. Hay pila `(P1)` de recta fija, anidada en 1 eje | **Probado por cómputo** (§3): `24.116` cámaras, todas `unsat`. Verificación con el verificador de otra IA: §5 |
| RL4⁺ | **Teorema RL4⁺**: `|N ∖ L| ≤ 4` y cada anfitrión pesa a lo sumo el **segundo punto más pesado** de `R`. Misma conclusión | **Probado por cómputo** (§3): `204` cámaras, todas `unsat`. Misma verificación |
| FR3 | Con 5 puntos la cota de RL4⁺ no alcanza, ni en posición general | **Probado por cómputo** (§4): instancias de `gp5`, `c3a` y `c3b` sin pila de recta fija, con búsqueda completa |
| TER | Con 5 puntos y la cota "tercer punto más pesado" | Barrido en curso al escribir. Sin resultado todavía |
| FR1 | Con 5 puntos, la cota "el punto más pesado de `R`" tampoco alcanza | **Probado por cómputo** (§4): dos instancias sin pila de recta fija, con búsqueda completa |
| SON | Las dos cotas con 6, 7 y 8 puntos en posición general | Sondeo en curso al escribir (`sondeo_cotas.py`). Sin resultado todavía |

Lectura corta.
- El Teorema L5 de `CUB` da la conjetura de Stanley con hasta 5 puntos fuera de `L`, por 3 ejes. La versión en 1 eje (Conjetura A literal) quedó abierta.
- Acá sale la versión en 1 eje en un régimen entero de pesos: los puntos de `L` que importan son livianos frente a `R`.
- Alcanza una sola familia de construcciones: las pilas de recta fija de `RF`. No hace falta pelar nada.
- Es la Conjetura RLω de `RF` para `|R| ≤ 5`, y también vale con ternas colineales.
- Con hasta 4 puntos fuera de `L` la hipótesis se puede aflojar mucho: alcanza con comparar contra el segundo punto más pesado de `R`.
- Con 5 puntos esa versión débil es falsa. Hay instancias sin pila de recta fija, también en posición general.

---

## 1. Marco

`N` es una matroide simple de rango 3 con pesos enteros positivos. `L` es una recta de `N`, con todos los puntos de `N` sobre ella, y `R = N ∖ L`.
Una **recta de `R`** es una recta de `N`, distinta de `L`, con al menos dos puntos de `R`. Un **anfitrión** es un punto de `L` que está sobre alguna recta de `R`. Los demás puntos de `L` son **libres**.
Una **pila de recta fija** borra los puntos de `R` en un orden `σ` y ordena las clases de cada etapa por un orden fijo `ω` de sus lugares (`RF` §6.12; con ternas colineales, `CUB` §2). Es una pila `(P1)` en 1 eje.
Su validez es el Lema 4 entre etapas seguidas. Para `(σ, ω)` fijos, el conjunto de pesos donde vale es una fórmula de desigualdades lineales con "y" y "o": la **región** de la construcción.

---

## 2. Enunciados

**Teorema RL5 (asistido por computadora).** Sea `N` con una recta `L` y `1 ≤ |N ∖ L| ≤ 5`. Suponé que cada anfitrión pesa a lo sumo lo que pesa cada punto de `R`. Entonces `(N, a)` tiene una pila de recta fija anidada. Vale la Conjetura A literal para `(N, a)`. Los puntos libres de `L` pueden pesar cualquier cosa.

**Teorema RL4⁺ (asistido por computadora).** Sea `N` con una recta `L` y `1 ≤ |N ∖ L| ≤ 4`. Suponé que cada anfitrión pesa a lo sumo lo que pesa el segundo punto más pesado de `R`. Entonces `(N, a)` tiene una pila de recta fija anidada.
La misma conclusión vale con `|N ∖ L| = 5` si `R` tiene cuatro o cinco puntos sobre una recta (tipos `c4` y `c5`).

Las dos hipótesis miran solo a los anfitriones. Con `|R| = 1` no hay anfitriones.

---

## 3. Método y resultado

Es el cubrimiento exacto de `CUB` §2, con dos cambios.
- La cámara lleva una restricción más: `a(u) ≤ a(r)` para cada anfitrión `u`, con `r` el punto más liviano de `R` en el orden de la cámara (RL5) o el segundo más pesado (RL5⁺).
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
La respuesta `unsat` dice que los pesos de la configuración están en la región de alguna pila de recta fija. El Lema de puntos libres agrega los puntos libres que falten. ∎ (por cómputo)

**Resultado con la hipótesis de RL5⁺** (anfitriones a lo sumo el segundo punto más pesado de `R`).

| Tipo de `R` | Cámaras | Cubiertas | Sin pila de recta fija hallada |
|---|---|---|---|
| Todos los tipos con `|R| ≤ 4`: `gp4`, `k1`, `c4r4`, `gp3`, `c3`, `gp2`, `r1` | 204 | 204 | 0 |
| `c4` y `c5` (5 puntos, cuatro o cinco sobre una recta) | 162 | 162 | 0 |
| `gp5` | 12.350 | 12.317 | 33, en 4 configuraciones |
| `c3a` | 9.900 | 9.851 | 49, en 7 configuraciones |
| `c3b` | 1.500 | 1.494 | 6, en 1 configuración |

Las 366 cámaras de las dos primeras filas dan el Teorema RL4⁺, con la misma prueba. Usan `1.413` construcciones.
En las otras tres filas, "sin hallar" quiere decir que la búsqueda local no halló pila en el punto que dio z3. No es una prueba de que no exista. En un caso de cada tipo sí lo es: ver §4.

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

Qué no tiene.
- No hay una segunda IA que haya revisado este texto ni `verificar_liviano.py`. El verificador reutilizado sí es de otra IA; la línea que agrega la hipótesis es mía.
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

**Pregunta abierta.** ¿Cuál es la hipótesis justa sobre los anfitriones para que alcance la recta fija? Con 5 puntos, "el más liviano" sirve y "el segundo más pesado" no. Con 4 puntos sirve "el segundo más pesado".

---

## 7. Cómo correr

```
python3 barrer_liviano.py una 5 175 01234                       # una cámara de la configuración más dura; un segundo
python3 barrer_liviano.py 5 0 4 DIR 600                         # barrido de gp5, trabajador 0 de 4; usar la cola
COTA=segundo python3 barrer_liviano.py 5 0 4 DIR 900            # lo mismo con la hipótesis de RL5⁺
python3 barrer_liviano_rl.py c3a 0 3 DIR 600                    # tipos con ternas colineales
python3 empaquetar.py PAQUETE.jsonl.gz DIR                      # un certificado por línea
python3 verificar_liviano.py ultimo SALIDA.jsonl 0 3 certs_liviano_gp.jsonl.gz certs_liviano_rl.jsonl.gz
python3 frontera.py; python3 frontera_gp5.py; python3 frontera_ternas.py   # instancias sin pila de recta fija
python3 sondeo_cotas.py segundo 7 300 5 180                     # sondeo con más puntos
```
