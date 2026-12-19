# Revisión independiente de cuadrados junto a rectas de uno grande y tres chicos

8 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5, subagente distinto de la instancia autora, a pedido de Alan Daitch. Ningún humano revisó este texto.

La revisora auditó [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md) sin leer `control_cuadrados_uno_tres.py` ni las búsquedas. Escribió su propio verificador desde el texto de las notas. Sus programas y registros están en [revision_cuadrados/](revision_cuadrados/). La instancia autora redactó este resumen a partir del informe de la revisora.

**Dictamen.** No hay errores graves. El Teorema I, la Proposición O y la estrella de Möbius–Kantor valen con las precisiones de abajo. Seis puntos pedían corrección (E1 a E6). Siete eran observaciones (O1 a O7). La versión publicada aplica todos.

## 1. Correcciones pedidas

**E1. $K$ depende del reparto.** Las ramas B1 y B4 del Teorema B dejan libre el reparto de los bloques de tres filas entre pares. El borrador hablaba de "la" disposición. Ejemplos de la revisora:

- $n = 4$, $m = 7$, $H = 2$, $C = 3$, $V_3 = 1$: voraz $r = (7, 1)$ con $K = 3$; parejo $r = (4, 4)$ con $K = 2$.
- $n = 4$, $m = 8$, $H = 2$, $C = 4$, $V_3 = 1$: voraz $r = (8, 2)$ con $K = 3$; parejo $r = (5, 5)$ con $K = 4$.

Corrección: el Teorema I se enuncia para cualquier disposición que construya la prueba del Teorema B. Vale si alguna cumple $K \ge C$. La nota declara que sus cifras usan el reparto voraz. La prueba del corolario usa solo $\sum_k r_k$ y $s \le p$, así que vale para todo reparto.

**E2. La Observación 2 y la §6 exageraban.** Decían que sin la unidad de $G_Q^0$ no hay patrón uniforme. Con unidades de $G_T^0$ sí lo hay. La revisora halló un patrón válido para todo $w \ge a$ sin la unidad de $G_Q^0$. Usa unidades de $G_T$ en las filas 1, 2, 4 y 5 de la última columna:

| $i$ | $j=0$ | $j=1$ | $j=2$ | $j=3$ | $j=4$ |
|---|---|---|---|---|---|
| 0 | $2a$ | $2a$ | $2a$ | $2a$ | $2a$ |
| 1 | $a$ | $a$ | $a$ | $a$ | $a$ |
| 2 | $0$ | $0$ | $0$ | $0$ | $a$ |
| 3 | $0$ | $2a$ | $a$ | $0$ | $2a$ |
| 4 | $w+a$ | $a$ | $0$ | $w+a$ | $a$ |
| 5 | $w$ | $0$ | $2a$ | $w+a$ | $a$ |
| 6 | $w$ | $0$ | $a$ | $w+a$ | $a$ |
| 7 | $w$ | $0$ | $0$ | $w$ | $0$ |

La revisora construyó con z3 un $G_T^0$ puro con la serie de $T$. Contiene $(0,4,1)$, $(0,3,2)$, $(0,1,4)$ y $(0,0,5)$. Evita $(0,5,0)$ y $(0,2,3)$, como pide el borde del Lema 3. Con ese $G_T^0$ pasaron 14 ideales 3D: siete pesos por cada estrella. Ese $G_T^0$ no sale de D′, y la revisora no verificó su cara de COLORES.md.

Corrección: la Proposición O y la Observación 2 hablan del modelo M0, que excluye ambas unidades. La §5 presenta las unidades de $G_T$ como recurso alternativo, todavía sin lema general.

**E3. El lema de la §6 admitía sucesores en $G_T$.** Las reglas locales de §1 permiten sucesores en $G_T$. Los Lemas 1, 3 y 4 no dan un $G_T^0$ con esas unidades. Corrección: el punto 2 del lema exige sucesor en la cuadrícula, salvo $(n-3, m-1)$ con la unidad de $G_Q^0$.

**E4. Faltaba $d \le b$, y la pureza solo cuenta si $h > 0$.** Sin $d \le b$, la rebaja $a$ en $(n-1, m-1)$ cumplía las reglas del borrador y daba altura $-a$. Una celda con $h = 0$ está vacía y no tiene esquina. Para $w > 3a$ pueden quedar vacías $(n-2, m-1) = w$, $(n-2, m-2) = w + a$, $(n-1, m-2) = a$ y $(n-1, m-3) = 2a$. La revisora mostró que el cierre y $d \le b$ fuerzan igual la vecina que pide el Paso 1. También mostró que la última columna no tiene $w$ ni $w + a$, por inducción hacia abajo con el cierre vertical. Comprobó con z3 que eximir las celdas vacías no agrega soluciones a M0. Corrección: la §1, el modelo M0 y el Paso 1 incluyen las dos condiciones y este argumento.

**E5. "Espacio lineal real" sugería una representación sobre $\mathbb{R}$.** Las ternas de $T$ forman la configuración de Möbius–Kantor, que no se realiza sobre $\mathbb{R}$. La variante con $q_1, \dots, q_4$ colineales es $\mathrm{PG}(2,3)$. Corrección: la nota dice "espacio lineal" y agrega ambos datos.

**E6. Reproducibilidad del alcance y de los barridos.** El borrador no definía el modelo por punto. No incluía el programa de las cifras 13.177, 9.746 y 6.332. El control del Teorema I no tenía un peso con $w > 3a$. Y un tramo de barrido seguía abierto. Correcciones:

- la §5 define el modelo por punto;
- [busquedas_cuadrados/alcance_I.py](busquedas_cuadrados/alcance_I.py) reproduce las tres cifras;
- el control usa ahora $(w, a) = (7, 2)$ además de los cuatro pares previos. Resultado: 3.015 ideales 3D completos y 28.361.222 monomios, sin fallas;
- la §5 informa el estado final del tramo abierto.

La instancia autora halló además un error de conteo en su programa. Contaba la hipótesis del corolario también en configuraciones repetidas. La cifra correcta es 370 de 600, no 385.

## 2. Observaciones aplicadas

- **O1.** El Lema 3 pide $m \ge 4$ y $\operatorname{rk}(T) = 3$. Ambas salen de $C \ge 1$ y $V_3 \ge 1$ (§2.1, punto 5).
- **O2.** Los nombres $c_t$ y $c_q$ chocaban con el vector $c$ del Teorema B. Ahora $k_t$ y $k_q$ cuentan cuadrados y $x_q$ cuenta rectas $(1,3)$.
- **O4.** La cara heredada de COLORES.md se enuncia para $w > a$.
- **O3.** El hecho 4 de §2.1 usa la cota débil $3x_q + 2v_q \le m$. Alcanza. La nota muestra ahora también la cota con los cuadrados.
- **O5.** El corolario es vacío para $n \le 3$, pues $H + C \le \binom{n}{2}$. La forma fina sí aplica con $n = 3$: el barrido de la revisora tiene 52 espacios así.
- **O6.** $K \ge C \ge 1$ fuerza $H \ge 1$. La rama B5 del Teorema B nunca aparece.
- **O7.** En la estrella simple $Q$ no tiene tres puntos colineales, y todo $G_Q^0$ contiene $(2, 0, 0)$. La variante necesita el Lema 4.


## 3. Lo que la revisión comprobó

Todas las cifras salen de los registros de [revision_cuadrados/](revision_cuadrados/).

**Teorema I.** El verificador propio construyó 1.500 configuraciones con $3 \le n \le 11$ y $4 \le m \le 14$. Ramas del Teorema B: B1 477, B2 28, B3 225 y B4 770. Hubo 7 con $ew = 1$ y 396 con el respaldo ordenado. Usó cuatro pesos, uno por régimen: $w = a$, $a < w < 2a$, $2a \le w \le 3a$ y $w > 3a$. Resultado: 6.000 ideales 3D y 59.430.155 monomios, sin fallas. La variante con reparto parejo y orden inverso dio 6.878 ideales y 214.558.585 monomios, sin fallas. De las 1.500 configuraciones, 836 cumplen la hipótesis del corolario y 664 solo la forma fina.

**Barrido aritmético simbólico.** Recorrió 837.891 vectores $(n, m, H', V_3, V)$ con los repartos voraz y parejo: 1.675.782 disposiciones. Probó 2.325.432 conversiones. Las reglas locales valen para todo $w \ge a$ en todas, sin fallas.

**Dependencia de $K$.** Sobre 228.240 vectores, el reparto parejo cambia $r$ en 165.337. El predicado $K \ge C$ cambia en 11.982: 8.847 valen solo con el voraz y 3.135 solo con el parejo.

**Proposición O.** z3 resolvió 480 corridas sobre 104 instancias: 465 insatisfacibles y 15 sin decidir. Las 15 vienen de tres instancias con $n = 7$ y $m = 10$. Un programa lineal entero decidió esas tres instancias con cuatro pesos: infactibles. Otro barrido con programación lineal entera cubrió 241 instancias con $nm \le 154$: 482 corridas, todas infactibles. Ese modelo omite los bordes, así que la obstrucción vale aun sin ellos. Una búsqueda exhaustiva en profundidad dio 120 corridas sin solución sobre 30 instancias. Fuera de las hipótesis encontró soluciones en los cinco controles.

**Estrella.** Construyó 28 ideales 3D, con 270.376 monomios: catorce pesos por cada estrella, con la unidad de $G_Q^0$. Sin la unidad, confirmó la falla de pureza en $(2, 7)$. Con unidades de $G_T$ construyó 18 ideales más: los 14 del patrón uniforme de E2 y 4 de patrones por peso.

**Lemas 3 y 4.** Sobre 230 matroides de rango tres, z3 halló siempre el $G_T^0$ y el $G_Q^0$ que piden los lemas.

**Lecturas sin objeciones.**

- Los cinco hechos de §2.1 con $H' = H + 2C$. Se cumplen en 8.051 espacios generados.
- La prueba del Teorema B usa solo esos hechos. La revisora releyó (8), (11), (12), el Lema 6, las ramas B1 a B5 y los bordes.
- Las conversiones, el multiconjunto, cada regla local y las series de §2.2 a §2.4.
- Cada desigualdad del corolario. La revisora lo confirmó en 1.144.136 casos aritméticos.
- Los ocho pasos de la Proposición O. La prueba vale también con $C = 0$.
- La Observación 1: hay solución de M0 con bordes para $w/a \in \{1, 3/2, 2, 5/2, 3\}$ y no la hay para $w/a \in \{13/4, 7/2, 4, 9/2, 5\}$.
- El ejemplo de §5 con $n = 3$ y $m = 7$.
- La fórmula de la serie por incidencias. Coincide con la fuerza bruta en 8 matroides.

**Límites de la revisión.** La revisora construyó $G_Q^0$ y $G_T^0$ con z3, no con D′. No verificó la cara de COLORES.md en sus ideales. El control de la instancia autora sí la verifica con las piezas de D′.

## 4. Reproducción

Los programas de la revisora usan Python 3, z3 y, para la programación lineal entera, SciPy. Ejecutá desde [revision_cuadrados/](revision_cuadrados/):

```
zsh final_checks.sh
```

Ese guion corre los controles de la estrella, los lemas, la dependencia de $K$ y la Proposición O. El control grande del Teorema I es `run_teoI.py`. El barrido aritmético es `arit.py`. El archivo de resultados `teoI.jsonl` va comprimido como `teoI.jsonl.gz`. Su huella SHA-256 está en [../huellas.txt](../huellas.txt).
