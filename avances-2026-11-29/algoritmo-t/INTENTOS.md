# Intentos: algoritmo T

Fecha: 29 de noviembre de 2026. Rutas relativas a esta carpeta.

## 1. Reproducción

- `algT.py`: T, pared del Lema 4, ideal y verificador, con código propio.
- `h_dual` cuenta generadores de $N(a)$ por tamaño. `h_bases_bruto` enumera conjuntos. Coinciden en 729 casos ($m\le7$, $a\le3$).
- Primer error: torres virtuales con $g_2<g<g_1$. La torre no creciente es imposible ahí: falta el valor $g-1$ y la torre baja de a uno. Se descartan.

## 2. Dónde sobra presupuesto en los pares duros

Instrumentación por ronda en `registros/duros.log`.
Par de 43, $L$ rayo de 8. Desperdicio real $D=10$. (B′) cobra 68 sobre $e=64$.

| Término de (B′) | Cobro | Real |
|---|---:|---:|
| $u_0-u_1$: $\lfloor k/2\rfloor$ | 17 | 5 rondas con $u_1<k$ |
| huecos y reservas de la ronda 1: $q_1(h+J-q_1)$ | 40 | cargos posteriores: pocos |
| reservas nuevas: $\binom{q_1}2$ | 6 | |
| $q_1$ (margen final) y $W_1$ | 4 + 1 | |

Lectura. El término $\lfloor k/2\rfloor$ ignora cuánto paga el nivel 1.
Una ronda con $u_1<k$ ocurre cerca del final y el nivel 1 paga al menos $2d-1$ en la $d$-ésima desde el final.
Eso da $c^2\le\nu_1$: Lema 27. El término pasa de 17 a 13.
El final de la prueba del Lema 25 usa "demanda positiva". El nivel 1 pesa doble: la demanda ponderada es al menos 2. Gana 1.
Con las dos mejoras los dos pares cumplen (B″) con margen 1.

## 3. Intentos de una cota sin hipótesis

- Idea: imitar la (2) de `C27`: $b\ge\lfloor k/2\rfloor+\binom J2+J$ por conteo de rectas.
  Aquí el término de huecos cobra $q_1$ por hueco. En PG(2,q) con $L$ rayo: $h=q-1$, $q_1\approx J\approx q$. (B″) pide cerca de $1{,}5q^2$ y $e=q^2$.
  Ninguna cota de $e$ por conteo alcanza: el esquema de cargos es el obstáculo, no la geometría.
- El modelo numérico del Lema 23 no mejora (B″) en una constante: hay datos con (N1)-(N3) y $e=$(B″)$-1$ donde T falla (`ajuste.py`). Son chicos ($k=4$, $J=1$).
  Cualquier mejora debe usar geometría más allá de (N1)-(N3), o cargos por hueco que miren su longitud.
- Cargos por hueco según su longitud. Un hueco de longitud $z$ sólo recibe cargos regulares con $f_p<z$. En los pares duros los huecos chicos (2, 4, 6, 8, 10) se cargan cuando quedan 1 o 2 niveles.
  Falta una cota cerrada de los niveles activos cuando la ventana cruza $z$. Probé acotarlos con $E_i$ (vida del nivel $i$). La cota sale en función de la cantidad de rondas, no de $z$. No la cerré.
- Torres virtuales (D7 de la revisión). En los pares duros T termina con todo $g\in[1,8]$. Con $g=2$ o $g=3$ la cota baja (más filas cortas libres, $k$ mayor pero $\kappa$ menor). No cambia el orden de magnitud.

## 3b. Cargos por hueco: lo que salió y lo que no

Sea $y$ un hueco de longitud $z$ y $A$ la primera ronda, desde la segunda, con a lo sumo $p'$ filas libres mayores que $z$.
Antes de $A$ vale $f_p>z$. Entonces todo nivel activo paga al menos $z+1$ por ronda.
Cada ronda regular antes de $A$ retira al menos $i+1$ filas mayores que $z$.
Eso acota los niveles activos en $A$: $p'_A\le\#\{i\le q_1:E_i-k\ge(A-2)(z+1)\}$, con $A-2$ acotado por abajo por las filas mayores que $z$.
No alcanza: los cargos antes de $A$ vienen de salidas con resto $\rho\le z$, y esas salidas no tienen cota mejor que $q_1-p'_A$.
El total por hueco sigue siendo $q_1$ en el peor caso. Falta controlar las salidas con resto chico.

## 4. (P3) de `pared`

No lo ataqué. El Lema 28 cierra los dos pares que (P3) apuntaba a cerrar.

## 5. Controles del borde

`control_borde.py`: 12.925 datos con (B″) y margen entre 0 y 3. T termina en todos.
Con margen $-1$ hay fallas (`ajuste.py`). El umbral de (B″) es exacto en el modelo numérico.
