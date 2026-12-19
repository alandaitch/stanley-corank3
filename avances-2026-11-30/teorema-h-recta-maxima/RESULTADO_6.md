# Teorema H: agujeros bajos en restricciones densas

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO_5.md` (`R5`).
Abreviaturas: `R1` = `RESULTADO.md`. `OD` = `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| DD | **Teorema DD**: `Π` plano de orden `q ≥ 8`, `S ⊆ Π` sin a lo sumo `m < q/2` puntos, `p ∈ S`. Vale DG, luego el Teorema H | **Probado sin computadora** |
| HMD | En esa clase vale (HM) y `ν_2 ≥ k`. El Teorema DD cierra ahí el caso difícil de (HM) | Probado sin computadora |
| MED | DG con `q`, `2q` y `3q` puntos faltantes, `8 ≤ q ≤ 17` | Medido: 1.086 de 1.086 |
| GEN | DG para todo `S` con `|S| ≥ q² − c·q` | Abierto |

Lectura corta.
- Con menos de `q/2` puntos faltantes, los rayos llenos espacian la torre. Los agujeros bajos son a lo sumo uno.
- Eso da (OD-0) y (E3) para todo `q ≥ 8`. Por el Teorema DG de `R5`, D termina.
- Con `c·q` faltantes, `c ≥ 1`, puede no haber rayos llenos. La cota de este informe no alcanza.

## 1. Teorema DD

**Teorema DD.** Sea `Π` un plano proyectivo de orden `q ≥ 8`. Sea `S ⊆ Π` con `m = |Π ∖ S| < q/2`.
Sea `p ∈ S`. Entonces valen (OD-0) y (E3). Por el Teorema DG de `R5`, `S` cumple el Teorema H para todo peso de `p`.

*Prueba.* Notación de `R1` §1 y `R5` §1.
1. Toda recta tiene al menos `q + 1 − m > q/2 + 1` puntos de `S`. Luego toda recta sin `p` es externa: `e = q²`.
   Además `J ≤ q − 1`.
2. A lo sumo `m` rectas por `p` tienen puntos faltantes. Hay al menos `q − m ≥ 1` rayos llenos, de `q` puntos.
   Luego `L_0` es llena, `g_2 = q` y `h = q − 1`. Vale (HM).
3. Vale `z_c − z_{c+1} = #{i : G_i ≥ c + 1} ≥ q − m`, con `z_q = 0`. Luego todo agujero mide `≥ q − m`.
   Dos agujeros difieren en `q − m > q/2` o más.
4. `h_0 ≤ 1`. Bajo `q` hay a lo sumo un agujero, pues el segundo menor mide `≥ 2(q − m) > q`.
   El `J`-ésimo no agujero es `≤ J + 1 ≤ q`.
5. `c_0(s) ≤ 2` para `s ≤ J − 1`. Tres agujeros seguidos encierran `≥ 2(q − m − 1) > q − 3 ≥ s − 1` no agujeros.
6. (OD-0). El lado derecho es `κ_0 + C(J,2) − C(p',2) − p' + (h − h_0) + p'·h_0 + Σ_{s ≤ J − p'} c_0(s)`.
   Por (4) y (5) es `≤ κ_0 + C(J,2) + h + 2J − 2 ≤ κ_0 + (q² + 3q − 8)/2`.
   Vale `ν_1 ≤ q²(q − 1) < q³`. Luego `κ_0 ≤ q^{3/2}`.
   Para `q ≥ 8` vale `q² − 3q + 8 > 2q^{3/2}`: en `q = 8`, `48 > 45,3`, y la diferencia crece.
   Luego `κ_0 + (q² + 3q − 8)/2 < q² = e`.
7. (E3). Sea `2 ≤ i ≤ q_1`. Con (HM), `[i ≥ r] = 0`.
   Una recta sin `p` con a lo sumo un punto faltante tiene `≥ q ≥ i + 1` puntos.
   Las rectas con dos faltantes o más son a lo sumo `C(m, 2) < q²/8`. Luego `d_i > 7q²/8`.
   Como en `R5` §2, `c*(i) < 1 + √(2/3)·q^{3/2}`. Además `h + J − i ≤ 2q − 4`.
   Para `q ≥ 4` vale `7q²/8 − 2q + 1 ≥ √(2/3)·q^{3/2}`. Luego `d_i ≥ 1 + c*(i) + h + J − i`. ∎

Nota. El caso `m = 0` es el Corolario OD-PG de `OD`. Con `m ≥ 1` el caso tiene `ν_2 ≥ k`.
Antes solo los Teoremas HB, HC y HD lo cubrían, con hipótesis extra.

## 2. Medición y dónde se corta

`control_resultado6.log`:
- Clase DD, `8 ≤ q ≤ 17`: 1.090 casos al azar. Valen `e = q²`, la torre espaciada, DG y D. 0 fallas.
- Con `q`, `2q` y `3q` faltantes: DG vale en 1.086 de 1.086 casos.

Dónde se corta.
- Con `m ≥ q` faltantes, todos los rayos pueden tener faltantes. El paso 3 pierde su cota.
- Por Markov, a lo sumo `m/(u + 1)` rayos pierden más de `u` puntos. Los agujeros bajo `2q` son `O(c)`.
- Pero `Σ c_0(s)` puede llegar a `O(c·q)`, y `e − C(J, 2) ≈ q²/2`. Sale DG para `q ≥ q_0(c)`. No escribí la cota explícita.

## 3. Controles

| Programa | Qué controla | Resultado | Registro |
|---|---|---|---|
| `control_resultado6.py` | Clase DD: estructura, (OD-0), (E3), DG, D. Medición con `c·q` faltantes | 0 fallas | `control_resultado6.log` |
