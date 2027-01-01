# Revisión independiente: cubo de tres pesos sin rectas arcoíris

7 de diciembre de 2026. Instancia independiente de Antigravity (modelo Pro), a pedido de Alan Daitch. Ningún humano revisó este texto.

Se auditó [CUBO_TRES_PESOS.md](CUBO_TRES_PESOS.md) sin leer `control_cubo_tres.py`, contrastando las pruebas contra [TRES_MAS_UNO.md](TRES_MAS_UNO.md), [CUATRO.md](CUATRO.md), [IMPARES.md](IMPARES.md), [RESULTADO.md](RESULTADO.md), [informe.md](../../continuacion-2026-11-27/informe.md) y [REVISION_SUBSISTEMA.md](../h-salto/REVISION_SUBSISTEMA.md).

## 1. Hallazgos detectados y corregidos

1. **Hipótesis $2 r_1 \le t$ en el Lema 2:** el borrador afirmaba entre paréntesis que $2 r_1 \le t$ y $2 r_2 \le t$ se deducían sólo de las cotas de grado $\le p_1, p_2$ en $Q_3$. Mientras $2 r_2 \le t$ sí se sigue (suponiendo $r_1 \ge r_2$) de $C_1 + C_2 \le \binom{2t+1}{2}$, la desigualdad $2 r_1 \le t$ no se deduce sin la cota proveniente de $Q_1$: el contraejemplo aritmético $t = 5$ ($n_3 = 11$, $Q_3 = U_{3,11}$), $p_1 = 6, r_1 = 3$ ($C_1 = 33$, unión de tres ciclos $C_{11}$ disjuntos) y $p_2 = 2, r_2 = 1$ ($C_2 = 11$, cuarto ciclo $C_{11}$ disjunto) satisface las cotas de grado con $2 r_1 = 6 > 5 = t$. Se movieron $2 r_1 \le t$ y $2 r_2 \le t$ a las hipótesis explícitas del Lema 2, y en la Sección 3 se justificó que valen en $(Q_\alpha, Q_3)$ por $V_{\alpha 3} + 2 C_{\alpha 3} \le n_\alpha t = (2 p_\alpha + 1) t$.
2. **Definición de $N_0$ para la extensión $(1,3)$ (Lema 1):** el borrador reemplazaba toda recta mixta de tamaño $\ge 3$ por rectas de tamaño dos. Para una recta $(1,3)$ en $(Q_1, Q_2)$, su traza en $Q_2$ es una terna que debe permanecer intacta en $N_0$ para preservar $N_0|_{Q_2} = N|_{Q_2}$. Se corrigió el enunciado del Lema 1 conservando todas las trazas monocromáticas $L \cap Q_\alpha$ y reemplazando sólo los pares mixtos por rectas de tamaño dos.
3. **Casos borde y precisiones menores (Secciones 2 y 3):**
   - En la prueba del Lema 2 se aclaró que el extremo $q = t$ corresponde a $t \ge 4$ (el caso $t = 3$ ya queda cubierto en $q = 3$) y se explicitó $B \ge C_1 + C_2 + 1 \ge p_1 t + r_1 + 6 > p_1 t + r_1 + 1$ al invocar la cota (2) de `IMPARES.md`.
   - En la Sección 3 se agregó `(o \emptyset si rk(Q_\alpha) < 3)` en las Piezas 1 y 2, y se distinguieron explícitamente los casos borde de $Q_2$ en la extensión $(1,3)$: $n_2 \ge 4$ con $\operatorname{rk}(Q_2) = 3$, $\operatorname{rk}(Q_2) < 3$ (incluyendo $n_2 \ge 4$ donde $V_3^{(12)} = 0 \implies c_{\text{últ}}^{(12)} = 0$ y $G_2^0 = \emptyset$), y $n_2 = 3$ con $\operatorname{rk}(Q_2) = 3$ (donde $L_3(Q_2) = 0 \implies c_{\text{últ}}^{(12)} = 0$ y $G_2^0 = \{(0, 0, 0)\}$).

Tras aplicar las correcciones, la revisora releyó `CUBO_TRES_PESOS.md` íntegro y confirmó el cierre sin observaciones pendientes.

## 2. Verificación independiente

La revisora escribió un programa propio desde los enunciados de los documentos (sin leer `control_cubo_tres.py`) y comprobó:

1. **Aritmética del Lema 2:**
   - **12.418.896 tuplas** exhaustivas $(t, r_1, r_2, p_1 + p_2, q, K)$ para $2 \le t \le 30$ (con $2 r_1 \le t$): **0 fallos** (holgura mínima $4$ en $B - F - k - (2 r_2^2 + r_2)$ y $8$ en la cota de `IMPARES.md`).
   - **11.306 puntos extremales** para $31 \le t \le 200$: **0 fallos**.
   - Comprobación de $2 r_2 \le t$ para $1 \le t \le 39$ y del contraejemplo explícito a $2 r_1 \le t$ en $t = 5$.
2. **Ideales 3D completos de 7 piezas (disjunción, cierre por divisores, pureza exacta en grado $M - 3$ y serie de Hilbert exacta por fórmula de soportes):**
   - **21 ideales 3D completos** y **192.352 monomios** sobre espacios lineales reales construidos independientemente, cubriendo:
     - triple exceso impar simultáneo $5 \times 5 \times 5$ con pesos $(1,1,1)$, $(3,2,1)$ y $(5,3,2)$;
     - los nueve tipos mixtos simultáneos en $6 \times 6 \times 6$ con rectas monocromas de tamaño $3$ y $4$, pesos $(1,1,1)$, $(4,3,2)$ y $(5,3,2)$;
     - doble exceso impar en $Q_3$ ($5 \times 5 \times 9$) con $J(Q_3) = 1$ ($q = 2$) y con $J(Q_3) = 2$ ($q = 3$, dos $4$-rectas disjuntas en $Q_3$);
     - doble exceso impar asimétrico en $Q_3$ con $J(Q_3) = 1$: $(r_{13} = 2, r_{23} = 1)$ en $9 \times 5 \times 9$ y $(r_{13} = 1, r_{23} = 2)$ en $5 \times 9 \times 9$;
     - extensión con Teorema B en $(Q_1, Q_2)$: plano de Fano $7 \times 7 \times 5$ con $ew_{12} = 1, c_{\text{últ}}^{(12)} = 2$ (en ambos regímenes $(3,2,1)$ y $(4,3,2)$ con $w_1 < 2 w_2$), regla de saltos $c_{j-1} = c_j + 1$ con $r_{13} = 1$ en $5 \times 7 \times 5$, y caso $3 \times 4 \times 3$ con $c_{\text{últ}}^{(12)} = 1$;
     - todos los casos borde de rango $< 3$: $1 \times 1 \times 1$, $3 \times 2 \times 3$ (todos rango $2$), $2 \times 2 \times 2$ con $(2,2)$ (todos rango $2$), $3 \times 3 \times 3$ extensión con $(1,3)$ (todos rango $2$), $4 \times 3 \times 3$ con $\operatorname{rk}(Q_2) = 3, n_2 = 3$, y $4 \times 4 \times 4$ con $\operatorname{rk}(Q_2) = 2, n_2 = 4$.
   - Todos pasaron las cuatro verificaciones sin fallos.
