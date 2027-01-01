# Revisión independiente de dos pesos con rectas tres más uno

7 de diciembre de 2026. Instancia revisora independiente (Antigravity, modelo Pro), a pedido de Alan Daitch. Ningún humano revisó este texto.

Se auditó de forma adversarial [TRES_MAS_UNO.md](TRES_MAS_UNO.md) sin leer `control_tres_mas_uno.py`, contrastando las citas contra [RESULTADO.md](RESULTADO.md), [CUATRO.md](CUATRO.md), [IMPARES.md](IMPARES.md), [COLORES.md](COLORES.md), [D′](../../continuacion-2026-11-27/informe.md), [RESULTADO_8.md](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) y [REVISION_SUBSISTEMA.md](../h-salto/REVISION_SUBSISTEMA.md).

## 1. Hallazgos en el borrador inicial y correcciones aplicadas

La revisión detectó **dos errores reales en fórmulas locales** y **cinco precisiones menores**, todos reparados en la versión final de [TRES_MAS_UNO.md](TRES_MAS_UNO.md):

1. **Teorema A, Rama 2 ($(m_1, \eta) = (1, 1)$).** La fórmula (7) exige $q \le h_3$ cuando $m_0$ es impar. Si $m_1 = 1$ y $\eta = 1$, la Cuadrícula 1 tiene $h_{3,1} = q_1 - 1 < q_1$ y capacidad vertical real $V_1 = 0$ (no $1$). Se separó explícitamente este caso: como $n m - 3 H_3 - 2 H$ es siempre impar cuando $(m_1, \eta) = (1, 1)$, vale $V_1 + V_2 = 0 + V_2 = (nm - 3 H_3 - 2H - 1)/2 = \lfloor (nm - 3 H_3 - 2H)/2 \rfloor \ge V$, con $v_1 = 0, v_2 = V$.
2. **Teorema B, Rama B3 ($s = \lceil H/m \rceil = p$).** El borrador afirmaba $s < p$ y $n' = n - 2s \ge 1$. Hay matroides reales en B3 con $s = p$ y $n' = 0$ (por ejemplo $n = 2, m = 6, H = 1, V_3 = 1, V = 1$) o $n' = 1$ (por ejemplo $n = 5, m = 3, H = 4, V_3 = 1, V = 0$). Se separó $s = p$ (que cierra directamente por la observación clave $s = p$) de $s < p$ (donde $n' \ge 2$).
3. **Teorema A, Rama 2 ($q_1' > q_2'$).** Se eliminó el intercambio espurio entre las dos cuadrículas (que habría puesto en riesgo $n - 3 q_2 \ge 3$ para $\sigma = 2$) y se demostró directamente que $q_1' > q_2'$ vale siempre.
4. **Teorema B, Lema 6 y Rama B4 ($ew = 1$).** Se demostró que siempre que se activa $ew = 1$ en B4, $V_3$ satura exactamente $\sum_{j=0}^{n-1} M_j$, por lo que $c_j = M_j$ en todas las columnas (sin saltos y con $S_{p-1} = 2q$ par, $0$ restos impares en el último par cuando $r_{p-1} = 1$).
5. **Lema 3 (enunciado y Caso 1).** Se fijó $L_3 = L_3(Q)$ para que el borrado de $L_3$ monomios en el Caso 1 reproduzca exactamente $H_Q$.
6. **Teorema A (partición cóncava).** Se definió explícitamente $\eta = m - H_3$ en el caso $n$ impar con $H_3 \le m$.
7. **Notación y detalles menores.** Se renombró el prefijo regular de la ronda 1 de D′ a $t_1$ en el Caso 2 del Lema 3 (evitando colisión con $q_1$), se precisó $f_{t_1}$ y la condición $q_2 > 0$ para $\sigma = 2$, y se afinó la congruencia del par resto en Rama B1.

## 2. Aspectos verificados sin objeciones

Se verificaron de punta a punta:

- el Lema 1 (identidad universal de rebajas para rectas mixtas $(r, s)$), las condiciones (2) y el criterio exacto de pureza por esquinas;
- el Lema 2 (identidad de serie (3), disjunción, pureza de la caja central y cierres de $G_Q + A_2 e_y + A_1 e_z$ y $G_T + W e_x$ en $\Gamma(m_1, m_2)$);
- el Lema 3 en todos sus casos (pavimento $K' = 3$, denso $R_1 \ge 2k' - 1$ con cota $u_1^{(2)} \ge k' - 1$ y $\sigma \in \{0, 2\}$, escaso 3A con borrado simultáneo en ambas caras, y 3B por TVI discreto con pureza en $x = \lambda(r^*)$ y cota $c \le K' - 3$ en piso $k'$);
- el Lema 4 (unidad persistente universal vía de Bruijn–Erdős y Lema 1 de D′, con $B - F \ge 3$);
- la envolvente cóncava $\Phi, \omega$ y los casos de rango $< 3$;
- el Teorema A (Caso $H = 0$ incluida la unidad persistente en $G_T^0$, $m = 1$, Ramas 1, 2 y 3 con las cuatro cotas (i)–(iv));
- el Teorema B (regla limpia de saltos para todo $w \ge a$, pureza y cierre de $ew = 1$ con $(n-3, 0, 0) \in G_Q^0$, Lemas 5 y 6, Ramas B1–B5 y conservación exacta de la cara heredada de [COLORES.md](COLORES.md)).

## 3. Verificación computacional independiente

A partir únicamente del texto de [TRES_MAS_UNO.md](TRES_MAS_UNO.md) se implementó un verificador independiente que comprobó:

- **Envolvente cóncava ($\Phi, \omega$):** exactitud contra programación dinámica para $1 \le m \le 14, 1 \le n \le 9$.
- **Aritmética exhaustiva:** 18.375 configuraciones extremales del Teorema A ($3 \le n \le 13, 1 \le m \le 9$) y 64.559 del Teorema B ($3 \le m \le 13, 1 \le n \le 11$).
- **Lemas 3 y 4 sobre matroides reales:** 170 matroides simples de rango 3 ($\mathrm{PG}(2,2), \mathrm{AG}(2,3), \mathrm{PG}(2,3), \mathrm{AG}(2,4)$, restricciones, pavimentos y casi-haces), cubriendo 1.668 instancias de todas las ramas del Lema 3 (`Caso 1`: 214, `Caso 2, sigma=0`: 1.026, `Caso 2, sigma=2`: 120, `Caso 3A`: 145, `Caso 3B`: 163), todas cerradas, puras y con serie exacta.
- **Ideales 3D completos:** 82 ideales 3D completos (**289.123 monomios**) con pesos $(1,1), (3,2), (4,3), (5,2)$, pasando cierre por divisores, pureza en grado $M - 3$, serie de Hilbert exacta por incidencias reales y, en todo el Teorema B, la cara heredada de [COLORES.md](COLORES.md) contra todas las fusiones disjuntas de $[a^m, w^n]$.

## 4. Dictamen final

Tras incorporar las correcciones de la sección 1, la demostración de [TRES_MAS_UNO.md](TRES_MAS_UNO.md) queda completa y verificada sin huecos abiertos.
