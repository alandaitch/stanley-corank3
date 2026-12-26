# Revisión independiente: inducción multicolor universal

8 de diciembre de 2026. Instancia independiente de Antigravity (modelo Pro), a pedido de Alan Daitch. Ningún humano revisó este texto.

Se auditó [INDUCCION_UNIVERSAL.md](INDUCCION_UNIVERSAL.md) sin leer `control_induccion_universal.py`, contrastando todas las pruebas y bases contra [COLORES.md](COLORES.md), [RESULTADO.md](RESULTADO.md), [CUATRO.md](CUATRO.md), [IMPARES.md](IMPARES.md), [TRES_MAS_UNO.md](TRES_MAS_UNO.md), [CUBO_TRES_PESOS.md](CUBO_TRES_PESOS.md), [REVISION_SUBSISTEMA.md](../h-salto/REVISION_SUBSISTEMA.md) e [informe.md](../../continuacion-2026-11-27/informe.md).

## 1. Hallazgos detectados y corregidos

1. **Cierre en $z = D - 1$ (Sección 4.1):** el borrador invertía la desigualdad necesaria (acotaba $h_c(D - 1) \le (n - 1 - c)A$ en lugar de acotar por abajo) y citaba $(n - 1 - c)A$ para $G_Q^0$. Se corrigió demostrando que en toda columna $c \in \{0, \dots, n - 1\}$ vale $h_c(D - 1) \ge (n - 2 - c)A$ (con igualdad posible sólo en la izquierda de un par si la última fila cae en $H_k$ o $M_k$), mientras que la pureza de $G_Q^0$ en grado $n - 3$ garantiza $y \le (n - 2 - c)A - 1 < h_c(D - 1)$.
2. **Monotonía horizontal (Sección 4.1):** se limpió un fragmento de borrador con signo invertido y se precisaron el término $-A$ para $H_k$ y la lectura de $\operatorname{pos}_j(z) = \operatorname{pos}_{\text{fin}}(t_1, t_2)$ en cuadrados.
3. **Coordenadas de $\Gamma(m_1, m_2)$ en la Base 2 (Sección 2.2):** se separó la parametrización de cuadrícula única de la de $\Gamma(m_1, m_2)$ (donde la Cuadrícula 2 intercambia $y$ y $z$ y la pieza exterior es $G_Q + A_2 e_y + A_1 e_z$), confirmando que $I(D, w)$ vale en ambas.
4. **Caso $\operatorname{rk}(T \cup Q) < 3$ y detalles menores:** se explicitó $G = \emptyset$ cuando $\operatorname{rk}(T \cup Q) < 3$ (Sección 1), se precisó la comparación con [COLORES.md](COLORES.md) y [ESCALONES.md](ESCALONES.md) (línea 30), se aclaró la elección de la coloración óptima o con matching liviano en la Sección 3, se completó el término $W_\gamma$ en las piezas exteriores $\alpha \in \{2, 3\}$ del cubo (Sección 2.3) y se unificó la notación $a(t_i)$ y el grado $< W + D - 3$ en la Sección 4.2.

## 2. Verificación computacional independiente

La revisora escribió un programa propio desde las definiciones de los documentos (sin leer `control_induccion_universal.py`), verificando cierre por divisores, pureza en grado $D - 3$, serie de Hilbert exacta por fórmula de soportes (contrastada contra enumeración explícita de $2^n$ subconjuntos en el plano de Fano ponderado) e invariante $I(D, b_{\max})$ en cada paso.

Pasaron **37 ideales 3D completos** y **111.616 monomios**, con **0 fallos**, cubriendo:
- cadena real en $\mathbb{P}^2(\mathbb{Q})$ de 5 colores consecutivos $(1, 2, 3, 4, 5)$ con $Q_1$ colineal, rayo $(1,3)$ de masa $A + 1$, $Q_3$ mixto impar, $Q_4$ par saturado cerrado por $q^* \in Q_4^{(1)}$ con rayo $(1,4)$, y $Q_5$ con $(2,2)$ de pesos distintos ($1$ y $4$) más $q^*$;
- todas las bases admisibles seguidas de pasos superiores: 1 color ($n_1 = 1, 2, 3$ colineal), `RESULTADO.md` (Fano bipartito + rayo $(1,3)$), `CUATRO.md` ($4 \times 4$), `IMPARES.md` ($5 \times 5$ cíclico con $r = 1$), `TRES_MAS_UNO.md` Teorema A ($\Gamma(m_1, m_2)$ incluido $(m_1, \eta) = (1, 1)$) y Teorema B ($5 \times 4$), y `CUBO_TRES_PESOS.md` ($5 \times 5 \times 5$ triple exceso impar, $4 \times 4 \times 4$ mixto + colores 4 y 5, y extensión $(1,3)$ sobre Fano $7 \times 7 \times 3$ con $ew_{12} = 1$);
- casos $\Delta = p_2$ bipartitos vs. clase 2 ($K_{3,3}$, $K_{1,2}$, $C_5$ con $p_2 = 3$, y rechazo verificado en $C_5$ con $p_2 = 2$ y Petersen con $p_2 = 3$);
- casos borde: $\chi'(G_T^{\text{sq}}) < p_2$ sin $Q^{(1)}$, $|Q^{(2)}| \in \{0, 1\}$, $\operatorname{rk}(T) = \operatorname{rk}(Q) = 2$ formando rango $3$, y $\operatorname{rk}(T \cup Q) = 2 < 3$ con ascenso posterior a rango $3$.
