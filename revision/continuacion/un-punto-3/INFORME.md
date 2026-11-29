# Revisión de la tercera ronda (secciones 9 a 14)

Fecha: 29 de noviembre de 2026. Revisor: IA, independiente. Falta revisión humana.
Texto revisado: `revision/continuacion/un-punto-3/RESULTADO_congelado.md` (copia congelada).
Las rutas son relativas a la carpeta base del proyecto. Mis programas están en esta carpeta.

## Tabla de veredictos

| Enunciado | Veredicto |
|---|---|
| Teorema TX (ranuras compuestas) | probado, como criterio |
| Teorema TX′ (ranuras deslizantes) | probado, como criterio |
| Lema 10.5 (forma explícita de (★)) | probado |
| Teorema TP (puentes entre torres) | probado, como criterio; detalles menores (D2) |
| Teorema TL (puentes largos) | probado, como criterio; detalles menores (D3, D4) |
| Cobertura de la sección 11 (1.020 + 4.139 perfiles) | cómputo confirmado por muestreo: 30 de 30 y 70 de 70 |
| TL cubre las grillas del hueco $9\times20$ y $9\times21$ | $9\times20$: certificado reproducido y verificado por mí ($a=1$). $9\times21$: no terminó en mi límite (D8) |

"Como criterio" quiere decir esto. El teorema es una implicación correcta:
si el programa entero tiene solución, vale el teorema H para $(N,p)$ y todo $a\ge1$.
No es un teorema de existencia. No prueba que el programa tenga solución para ninguna familia.
Cada caso cubierto depende de un cómputo por caso. Ese cómputo da un certificado chico y verificable.
La etiqueta del autor "probado; certificado por programa entero" debe leerse así.
La prueba escrita cubre la implicación. La parte computacional es la existencia de la solución en cada perfil.

## Qué hice

1. Leí las pruebas de TX, TX′, TP, TL y del lema 10.5 contra los lemas 0 y 1 de `avances-2026-11-28/un-punto-pesado/RESULTADO.md`.
2. Escribí un verificador propio (`r3_base.py`).
   - $h(N(a)^*)$ sale de $T_N(1,y)$, por conteo de conjuntos generadores de $N(a)$ a partir de los tamaños de las rectas.
   - Control: coincide con el conteo de bases por fuerza bruta en 318 casos del catálogo (4 a 8 puntos, $a\in\{1,2,3\}$).
   - La escalera, las marcas, $d$ por programación dinámica, el ideal del lema 0 por columnas, el cierre, la pureza y la función de Hilbert son propios.
3. Escribí la construcción propia de las regiones desde los números de un certificado (`r3_tl.py`).
   Sigue el texto de las secciones 9, 12 y 14, no el código del autor.
   Chequea que las regiones teselan cada fila sin huecos ni solapes, la regla de apoyo y el histograma de anchos contra $b_w$.
4. Usé el programa entero del autor (`puentes_largos.ranuras_largas`) solo para obtener números de certificados.
   Ningún veredicto usa la construcción ni el verificador del autor.
5. Ataqué los teoremas con certificados al azar, sin programa entero (`r3_t4_azar.py`).

## Detalle por enunciado

### D1. Teoremas TX y TX′: probados como criterio

- TX. Cada ranura pasa de unidades a $\kappa$ y de $\kappa$ a $(u)$. Las marcas de la fila $y+1$ son marcas de la fila $y$.
  El borde derecho de cada ranura y de cada torre es marca en toda fila. La regla de apoyo vale. El conteo de celdas da $b_1$.
- El reparto de $X$ e $Y$ entre las $n$ ranuras es posible si y sólo si $X+Y\le h_jn$. Correcto.
- TX′. El paso $(k,u-k)\to(k-1,u-k+1)$ crea la marca de la columna $k-1$ (convención de bordes). Se apoya en la columna $k$. Correcto.
- El reparto con al menos una fila por estado existe si $Z_k\ge n$ y la suma es a lo sumo $h_jn$. Es un problema de transporte sin cotas por celda. Correcto.
- El "límite estructural" de 9.1 vale para variantes sin puentes: un segmento de ancho $\ell^*-1$ debe caber en una torre.

### D2. Teorema TP: probado como criterio, con detalles menores

- La prueba es correcta. En la fila $h_j$ la marca final $B$ se apoya en $B-a+k_1\in\{B,B+1\}$ de la fila de abajo.
- Detalle: el texto mezcla dos convenciones. "Extremo" es el borde derecho del tramo (una columna más que la celda marcada). La cuenta es coherente en esa convención.
- Detalle: TP permite $k_1\in\{a,a+1\}$. El programa de TL con $s=1$ fija $k_1=a+[c\ge2]$. Así "con $s=1$ es el puente del teorema TP" es inexacto: es un caso particular.
  Ensayé las dos elecciones de $k_1$ en los certificados al azar (clave `k0`). Las dos funcionan.

### D3. Teorema TL: probado como criterio, con detalles menores

- Revisé cada cambio de fase. La franja $i$ termina con un borde en $L_{i+1}+1$. En la fila $h_{i+1}$ el borde final $L_{i+1}$ tiene apoyo.
- El borde izquierdo $x_0$ es marca en toda fila del puente. Si $a=g_J$, $x_0=L_J$ es borde de la torre $J+1$, que dura más. Si además $J=t$, $x_0=0$ y no hace falta marca.
- Detalle no escrito: la franja $i$ pide $Y_i\ge1$ y $g_{i+1}-1$ estados con al menos una fila, en exactamente $g_i$ filas.
  Eso exige $g_{i+1}\le g_i$ en las torres cruzadas. El programa lo impone; el texto no lo dice. No afecta la validez.
- Detalle: la prueba dice "un extremo en $L_i$ o $L_i+1$", pero la definición fija $[c\ge2]$. Las dos variantes funcionan (ensayo al azar).
- Las restricciones del programa (`puentes_largos.py`) coinciden con el enunciado: cota de ancho por torre, un puente por borde, filas por fase, anchos $\le m$ y demanda.

### D4. Ataque con certificados al azar (TX, TX′, TP, TL)

`r3_t4_azar.py` genera órdenes, ranuras compuestas y deslizantes, y puentes de uno a seis cruces.
Respeta las hipótesis del texto. Del certificado saca el histograma de anchos y de ahí un perfil.
Verifica teselado, regla de apoyo e ideal del lema 0 contra $h$, con $a\in\{1,2\}$.

| Semilla | Generados | Con puentes | Con puentes largos | Regla de apoyo rota | Histograma no monótono (sin perfil) | Ideales correctos | Ideales malos |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 578 | 281 | 66 | 0 | 260 | 318 | 0 |
| 3 | 664 | 376 | 100 | 0 | 339 | 325 | 0 |
| 4 | 666 | 365 | 103 | 0 | 298 | 368 | 0 |
| 5 (modo largo) | 486 | 282 | 213 | 0 | 286 | 200 | 0 |
| 6 (hasta dos ranuras por tipo) | 500 | 260 | 68 | 0 | 241 | 259 | 0 |

Las semillas 2 a 5 usan una ranura por tipo; la semilla 6, hasta dos (versión final del programa).
La regla de apoyo y el teselado valen en todos los generados, incluidos los que no dan perfil.
En las semillas 3 a 5, los ideales correctos incluyen 53 con puentes largos, 188 con la elección libre de $k_1$ y 574 con ranuras deslizantes.
No hallé contraejemplo a ninguno de los cuatro teoremas.

### D5. Lema 10.5: probado

- Los datos de D′ coinciden con `continuacion-2026-11-27/informe.md`: $R_l=\sum_{L\ne L_0}(|L|-1-l)^+$.
- $\varphi(s)-1=\#\{l\le J:R_l\ge s\}$ para $s\le k'$. Correcto.
- $R_1>\dots>R_J>0$ es cierto: la recta secundaria máxima tiene $J+2$ puntos.
  Así dos índices no comparten un valor $s\ge1$, y $\varphi$ baja a lo sumo uno por paso.
- El resto (peor caso en $Z=c_{j-1}$, prefijo de $R$) es correcto. Vale para cualquier orden, no solo el decreciente.
- `r3_t2_estrella.py`: 120.000 perfiles numéricos al azar, orden decreciente y orden al azar. 0 diferencias entre (★) directa y la forma explícita.

### D6. Cobertura (sección 11) y grillas (secciones 13 y 14)

**Muestreo pedido** (`r3_t3_cobertura.py`, semilla 1): 30 perfiles distintos.
15 del catálogo de 8 a 10 puntos y 15 de `grandes.py` (grillas, subconjuntos de PG, TD).
Mi clasificación coincide con la del autor: los 30 caen en 10.1′.
Para cada uno armé la pila con pared: el $\Gamma$ de D′ de $Q$ con el código propio de la segunda revisión
(`revision/continuacion/avances-2/r2_nucleo.py`, no es código del autor), pegado sobre $E(\text{orden}+[g])$.
La sección $y=0$ cabe en la escalera en los 30. Los 30 ideales verifican con mi verificador 3D, con $a\in\{1,2,3\}$.

**Perfiles fuera de 10.1′** (`r3_t1_certs.py`): los 70 perfiles distintos de `registros/fuera_101.json`.
67 tienen certificado TX′ sin puentes. Los 3 de la sección 11 (grillas $5\times7$+1, $6\times7$+2, $6\times7$+3) tienen certificado con puentes de un cruce.
Los 70 verifican con mi construcción, $a\in\{1,2,3\}$.

**Grillas.** `r3_t5_grillas.py` recalcula con rectas propias el hueco de la sección 14.
Coincide: con $m\le8$, $n\le30$ falla (★) solo con anchos $\le2m$ (cabe en un puente simple por ancho; eso no garantiza que el programa TP tenga solución).
Para $m\le8$, $n\le20$ el registro `grillas_inf_ilp.log` da solución T o TP en los 521 perfiles sin (★); con $21\le n\le30$ vale (★). Con $m=9$ el hueco es $n\in\{20,21\}$. Con $m=10$ es $22\le n\le26$.
Certificados TL verificados por mí: $3\times8$, $3\times9$ y $4\times10$, con uno y dos puntos del infinito ($s=2$ y $s=3$).
Certificados TP verificados por mí: $7\times10$ y $7\times13$.

Observaciones sobre este cómputo:

- Las grillas de `tl_escala.py` ($3\times8$ a $7\times16$) cumplen (★). Ya las cubre 10.1′.
  Sirven como prueba de que TL funciona, pero no son casos del hueco. El texto puede leerse como si lo fueran.
- Las corridas restringidas de $10\times24$ y $10\times26$ ($a\le2$, $s\le2$) dan "no" en 1 s.
  Ese "no" es trivial: con $a\le2$ y $s\le2$ el ancho máximo es $a+g+c\le22$, y esas grillas piden 23 y 25.
  No es evidencia contra TL. El programa completo para $m=10$ solo decidió $10\times22$ (1.734 s).
- La fila de 521 perfiles de la sección 13 (`grillas_inf_escaneo.py ilp`) registra solo que el programa entero dio "sí".
  No construye las marcas ni verifica contra $h$. Es evidencia más débil que un certificado verificado.
  Recomiendo chequear cada solución en enteros: es barato aun cuando el ideal es grande.
- $9\times20$ y $9\times21$: ver D8.

### D8. Grillas del hueco con $m=9$

- $9\times20$ (180 puntos en $Q$): el programa restringido ($a\le2$, $s\le2$) halló certificado en 150 s.
  Puentes $(15,2,1,9)$ y $(17,1,2,9)$, los mismos del autor. Mi construcción verifica teselado, apoyo, histograma e ideal con $a=1$.
  Por el lema 0 y el teorema TL esto prueba el teorema H para esa grilla y todo $a$.
- $9\times21$: la corrida se cortó en mi límite de 178 s antes de terminar. Queda como cómputo del autor, no reproducido.
- Para $m\ge10$ el hueco no está cubierto: solo $10\times22$ tiene certificado (registro del autor). Lo dice la sección 15.

### D7. Detalles de texto

- Sección 11: "Estado de 10.1′: … pide aún la confirmación de un revisor". Está desactualizado.
  `revision/continuacion/avances-2/INFORME.md` (ítem 20 y tabla) da 10.1′ con (★) por probado.
- Sección 11, paso 4: cita una "sección 11.2" que no existe en la copia.
- Resumen: "probado; certificado por programa entero" debería decir "probado como criterio; cada caso con certificado de programa entero".
- Sección 11.1: la frase "los teoremas cerrados o con certificado chico (10.1′, T) cubren todo el catálogo" es correcta. En los grandes hacen falta además 3 certificados de puentes (sección 12).

## Programas del revisor

Todos en `revision/continuacion/un-punto-3/`. Un solo hilo, menos de 3 minutos cada corrida.

- `r3_base.py`: $h(N(a)^*)$ por conjuntos generadores; escalera, teselado, marcas, regla de apoyo, histograma, ideal del lema 0, cierre, pureza, Hilbert.
- `r3_tl.py`: regiones de TX′/TP/TL desde los números de un certificado, según el texto (incluye la elección libre de $k_1$).
- `r3_run.py`: llama al programa entero del autor solo por los números; verifica con lo propio.
- `r3_t0_sanidad.py`: $h$ propio contra conteo de bases por fuerza bruta (318 casos).
- `r3_t1_certs.py`: certificados en los 70 perfiles de `fuera_101.json` y en grillas. Registros `r3_t1_fuera_0.log`, `r3_t1_grillas_*.json`.
- `r3_t2_estrella.py`: lema 10.5 contra (★) directa, perfiles numéricos al azar.
- `r3_t3_cobertura.py`: muestreo de 30 perfiles; pila con pared (D′ de la segunda revisión o marcas) y verificación 3D propia.
- `r3_t4_azar.py`: certificados al azar para TX, TX′, TP y TL. Registros `r3_t4_azar_*.log`.
- `r3_t5_grillas.py`: hueco de las grillas con rectas propias.
- `r3_t6_grillas_tp.py`: certificados TP/TL en grillas grandes. Registros `r3_t6_*.log`.
