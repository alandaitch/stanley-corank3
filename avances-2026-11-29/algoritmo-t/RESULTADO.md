# Algoritmo T: cota de rondas, criterio (B″) y cierre de los pares duros

Fecha: 29 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión independiente.
Rutas relativas a la carpeta base. `RY` abrevia `avances-2026-11-29/rayos/RESULTADO.md`. `C27` abrevia `continuacion-2026-11-27/informe.md`.

## 0. Estados

| Enunciado | Estado |
|---|---|
| Teorema 1′: el Teorema 1 de `RY` vale con torre virtual de masa final $g$, para $g\le g_1$ | probado (sección 2) |
| Lema 1′: la torre no creciente virtual existe si y sólo si $g\le g_2$ o $g=g_1$ | probado (sección 2) |
| Lema 27: las rondas con $u_1<k$ son a lo sumo $\sqrt{\nu_1}$ | probado (sección 3) |
| Lema 28: criterio (B″), mejora del Lema 25 de `RY` | probado (sección 3); 86.682 controles al azar sin falla, 12.925 de ellos en el borde |
| Teorema 29: (B″) con $L$ rayo mayor da $h(S(a)^*)$ O-sucesión pura para todo $a$ | probado |
| Corolario 30: los 2 pares duros de PG(2,8) (43 y 48 puntos) cumplen (B″) | probado; primera ronda hecha a mano (sección 4) |
| Corolario 31: el caso de 758 puntos y la familia de `RY` sección 12 cumplen (B″) | probado salvo detalles: $q_1$, $W_1$ y $E_1$ calculados por programa sobre el perfil, no a mano |
| Con el Lema 28, la unión de criterios cerrados cubre los 284 pares fuera de `RY` conocidos | evidencia: (B″) cubre 220; M de `pared` cubre 283; los dos que M no cubre caen por (B″) |
| T termina con toda masa final $g$ (real o virtual admisible) en todo $(S,p)$ hasta 10 puntos | cómputo; ideales verificados contra $h$ para $a=1,2,3$ |
| (B″) es justo en el modelo numérico del Lema 23 | evidencia: datos con (N1)–(N3), $e=$(B″)$-1$ y T falla |
| Terminación de T para todo $(S,p)$ con una regla explícita para $L$ | **abierto** |
| Una desigualdad por conteo, válida en todo espacio, que dé la terminación por el esquema de cargos | **falso** para ese esquema: en PG(2,q) (B″) pide $\sim1{,}5q^2$ y $e=q^2$ (sección 5) |
| Un par $(S,p)$ donde T falla con toda recta $L$ | no hallado |

Resumen. No hay terminación general. El Lema 28 cierra el hueco conocido.
Los dos pares de PG(2,8) que resistían a la unión de `RY` y `pared` cumplen (B″) con el rayo mayor, con margen 1.
El de 43 puntos era, según `pared` sección 10, el único par conocido fuera de todo criterio cerrado.

## 1. Marco

Notación de `RY`. $S$ simple de rango 3, $m$ puntos, punto $p$, $W=m-1$.
Rayos sin $p$: $g_1\ge g_2\ge\dots\ge g_t$. Exteriores: $e$ rectas que evitan $p$, tamaño máximo $H$, $J=H-2$.
$E_i=\sum_{\rm ext}(\ell-1-i)^+$. Recta final $L$ con $g_L=r$, $k=W-r$.
Torre no creciente, huecos $Z$, tablero de filas y algoritmo T: `RY` sección 6. $h=|Z|$.
Datos numéricos del Lema 23 de `RY`: $k$, $r$ filas de longitud $k$, huecos $Z$, demandas $\nu_1>\dots>\nu_J>0$, y
$e=\text{área}-(2\nu_1+\nu_2+\dots+\nu_J)$. Hipótesis (N1)–(N3) de ese lema.

## 2. Torres virtuales

Fuente: hallazgo D7 de `revision/continuacion/rayos-29/INFORME_parte1.md`.

**Definición.** Sea $1\le g\le g_1$. La torre virtual de masa final $g$ tiene multiconjunto
$\biguplus_{i}\{0,\dots,g_i-1\}\setminus\{0,\dots,g-1\}$, sobre todos los rayos. Tiene $k=W-g$ elementos.
Con $g=g_L$ es la torre de `RY` para la recta $L$.

**Teorema 1′.** Sea una torre virtual $(j_s)$ con $j_{s+1}\ge j_s-1$ y $j_k\le g-1$, y una pared para ella con (P1)–(P3).
Entonces $\pi_s=(\omega_s,a+j_s)$ es una pila fina de $S(a)$ con función de Hilbert $h(S(a)^*)$, para todo $a\ge1$.

*Prueba.* Ventanas, masas y dos partes: igual que el Teorema 1 de `RY`. La masa final es $n-k=a+g$.
Conteo (C) de `RY`, para $\mu\ge2$. El segundo miembro es $b_\mu+\#\{i:a+g_i>\mu\}-(t-1)[a>\mu]-[a+g>\mu]$.
Si $\mu<a$, los tres últimos términos suman $t-(t-1)-1=0$.
Si $\mu\ge a$, suman $\#\{i:g_i>\mu-a\}-[g>\mu-a]$. Es la multiplicidad de $\mu-a$ en el multiconjunto. Es el aporte de la torre.
La pared aporta $b_\mu$. Vale (C). El Lema 0 de `RY` termina. $\square$

**Lema 1′.** Sea $z_u=\sum_i(g_i-u)^+-(g-u)^+$ para $1\le u<g_1$. La torre por capas $j_s=\#\{u:z_u\ge s\}$ baja de a uno si y sólo si $g\le g_2$ o $g=g_1$.
En ese caso el tablero tiene $g$ filas de longitud $k$ y una fila de cada longitud de $[1,k-1]\setminus Z$, con $Z=\{z_u\}$.
Vale además la identidad de área: área $=2E_1+E_2+\dots+E_J+e$.

*Prueba.* $z_u-z_{u+1}=\#\{i:g_i\ge u+1\}-[g\ge u+1]$.
Si $g\le g_2$ y $u+1\le g$, hay dos rayos con $g_i\ge u+1$: la diferencia es positiva. Si $u+1>g$, es $\#\{i:g_i\ge u+1\}\ge1$.
Si $g_2<g<g_1$, la diferencia es cero para $g_2\le u\le g-1$. Ningún valor de la torre es $g-1$. Entonces un valor mayor que $g-1$ no puede bajar a $j_k\le g-1$ de a uno.
Valores distintos dan $H_s-H_{s+1}\in\{0,1\}$ y las filas de la sección 6 de `RY`.
Área: $\sum_sH_s=kW-\binom{k+1}2-\sum_i\binom{g_i}2+\binom g2$. Con $k=W-g$ da $\binom W2-\sum_i\binom{g_i}2$.
No depende de $g$. Es la identidad del Lema 5(b) de `RY`. $\square$

El Lema 4 de `RY` vale sin cambios: sólo usa $H_s-H_{s+1}\in\{0,1\}$ y $H_k=g\ge1$.
Entonces una familia de cadenas con (C1) y (C2) en el tablero virtual da la conclusión del Teorema 1′.

## 3. Cota de rondas y criterio (B″)

**Lema 27.** Corremos T sobre datos del Lema 23. Sea $t$ una ronda. Las rondas $1,\dots,t-1$ terminaron bien.
Sea $C$ el conjunto de rondas regulares $s<t$ con $u_1^{(s)}<k$. Entonces $|C|^2\le\sum_{s\in C}u_1^{(s)}$.

*Prueba.* Sean $s_1<\dots<s_c$ las rondas de $C$. En la ronda $s_j$ vale $f_p<k$.
Las filas de índice mayor que $p$ miden menos que $f_p$ y tienen longitudes distintas. Hay a lo sumo $f_p-1$.
Entonces hay a lo sumo $p+f_p=u_1+1$ filas libres.
Las rondas $s_j,\dots,s_c$ son regulares. Cada una retira al menos $q+1\ge2$ filas.
Luego hay al menos $2(c-j+1)$ filas libres en la ronda $s_j$. Entonces $u_1^{(s_j)}\ge2(c-j+1)-1$.
Sumando sobre $j$: $\sum_{d=1}^c(2d-1)=c^2$. $\square$

En una ronda regular el nivel 1 paga $u_1$. Si el nivel 1 sigue con necesidad positiva en la ronda $t$, entonces $|C|^2\le\nu_1-1$.
Si además la ronda 1 es regular con $u_1^{(1)}=k$, esa ronda no está en $C$ y paga $k$: $|C|^2\le\nu_1-k-1$.

**Lema 28 (criterio (B″)).** Sean datos del Lema 23 con (N1), (N2) y (N3).
Sean $q_1$ y $W_1$ el prefijo y el desperdicio de la primera ronda, como en el Lema 25 de `RY`.
Sea $\delta=1$ si la primera ronda es regular con $u_1<k$, y $\delta=0$ si no. Sea
$$\kappa=\min\Big(\Big\lfloor\frac k2\Big\rfloor,\ \Big\lfloor\sqrt{\nu_1-1-k\,[q_1\ge1,\ \delta=0]}\Big\rfloor\Big).$$
Supongamos $q_1=0$, o bien
$$e\ \ge\ \kappa+\binom{q_1}2+q_1\,(h+J-q_1+1)+W_1-1.\tag{B″}$$
Entonces T termina. Sus cadenas suman $\nu_i$ en el nivel $i$ y ocupan filas distintas y suficientes.

*Prueba.* Si $q_1=0$, es el Lema 25. Sea $q_1\ge1$.
Supongamos una ronda $t\ge2$ con demanda positiva y $m\le p$ filas libres. Aquí $p\le q_1$ son los niveles activos.
Las rondas anteriores terminaron bien. Valen la identidad (I) de `RY` y los Lemas 6 y 8 de `RY`.
Separamos el desperdicio acumulado: $D=U+W_1+D_2$.
$U$ suma los términos $u_0-u_1$ de las rondas regulares anteriores a $t$, incluida la primera.
$D_2$ suma los cargos de las rondas $2,\dots,t-1$.
La prueba del Lema 25 de `RY` da $D_2+X\le q_1(h+J-q_1)+\binom{q_1}2-\binom p2$.
Aquí $X$ cuenta los pares (hueco o reserva, fila libre mayor).
Cota de $U$. Cada término vale 0 o 1, y vale 1 sólo en las rondas de $C$. Luego $U\le|C|$.
La cota $U\le\lfloor k/2\rfloor$ es la del Lema 7 de `RY`.
La demanda es positiva en $t$. Por el Lema 8 de `RY`, el nivel 1 tiene necesidad positiva. El Lema 27 da $U\le\kappa$.
Ninguna fila libre mide $k$, por (N1), como en el Lema 7 de `RY`. Entonces el área libre es $\binom{m+1}2+X$.
Por (I), la demanda ponderada en $t$ es
$$\binom{m+1}2+X+D-e\ \le\ \binom{p+1}2-\binom p2+\kappa+W_1+q_1(h+J-q_1)+\binom{q_1}2-e.$$
Como $p\le q_1$, el segundo miembro es a lo sumo $\kappa+\binom{q_1}2+q_1(h+J-q_1+1)+W_1-e\le1$, por (B″).
El nivel 1 tiene necesidad al menos 1 y pesa doble. La demanda ponderada es al menos 2. Absurdo.
Entonces cada ronda tiene sus filas. La primera ronda las tiene por (N1).
El resto es la Proposición 9 de `RY`: el Lema 8 usa (N2) y (N3). $\square$

Comparación con (B′). (B′) es $\lfloor k/2\rfloor+\binom{q_1}2+q_1(h+J-q_1+1)+W_1$.
(B″) cambia $\lfloor k/2\rfloor$ por $\kappa$ y resta 1.
La ganancia es grande en geometrías densas: $\kappa\approx\sqrt{E_1}$ contra $k/2$. En PG(2,q): $q^{3/2}$ contra $q^2/2$.

**Teorema 29.** Sea $L$ un rayo mayor por $p$, con $g_2=\max_{i\ne L}g_i$. Sean $q_1$, $W_1$, $\delta$ los de la primera ronda de T y
$\kappa=\min(\lfloor k/2\rfloor,\lfloor\sqrt{E_1-1-k[q_1\ge1,\delta=0]}\rfloor)$. Si $q_1=0$ o
$$e\ \ge\ \kappa+\binom{q_1}2+q_1\,(g_2+J-q_1)+W_1-1,$$
entonces $h(S(a)^*)$ es una O-sucesión pura para todo $a\ge1$.

*Prueba.* Con $L$ rayo mayor hay $h=g_2-1$ huecos. El Lema 5 de `RY` da (N1), (N2) y (N3) con $v_i=\beta_i$.
El Lema 28 da las cadenas. El Lema 4 y el Teorema 1 de `RY` terminan. $\square$

**Forma explícita de la primera ronda.** Sea $g_L\ge J+1$. Entonces $f_J=k$ y todas las ofertas valen $k$. Luego $\delta=0$ y $q_1=\#\{i:E_i\ge k\}$.
La parte regular no desperdicia. Si $q_1\ge1$, las salidas son los niveles $i>q_1$, en orden, con restos $E_i<k$.
Sea $w_i=\min\{x\ge E_i:\ x\notin Z,\ x\ne w_{i'}\text{ para }q_1<i'<i\}$. Entonces $W_1=\sum_{i>q_1}(w_i-E_i)$. La longitud $k$ admite $g_L-q_1-1$ usos; las demás, uno.
Así el Teorema 29 es una condición cerrada sobre el perfil: tamaños de rayos y de exteriores.
Vale en los dos pares duros ($g_L=8=J+1$) y en el de 758 puntos ($g_L=37\ge33$).

Con otra recta $L$ o con torre virtual admisible (Lema 1′), el mismo argumento vale si (N1)–(N3) se controlan sobre el perfil.
El Teorema 1′ reemplaza al Teorema 1.

## 4. Los pares duros y la familia de 758 puntos

**Corolario 30.** Los dos pares de PG(2,8) de `pared/registros/caza_union_52_resisten.json` cumplen el Teorema 29.
Entonces la conjetura vale allí para todo $a$, con criterio cerrado.

*Prueba, par de 43 puntos.* Rayos $8,8,8,3,3,3,3,3,3$. Exteriores 9: 3, 6: 24, 5: 18, 4: 18, 3: 1. $e=64$.
$E=(208,144,81,36,9,6,3)$, $J=7$. $L$ rayo de 8: $k=34$.
Los otros rayos son $8,8,3,3,3,3,3,3$. Entonces $z_u=2(8-u)+6(3-u)^+$ da $Z=\{26,18,10,8,6,4,2\}$, $h=7=g_2-1$.
Filas: 8 de longitud 34 y las longitudes de $[1,33]\setminus Z$. Entonces $f_7=34$ y $u_i=34$ para todo $i$.
Prefijo: $E_4=36\ge34$ y $E_5=9<34$. Luego $q_1=4$, $\delta=0$, y la parte regular no desperdicia.
Salidas: $\rho=9$ toma la fila 9; $\rho=6$ toma la 7, pues 6 es hueco; $\rho=3$ toma la 3. $W_1=1$.
$\kappa=\min(17,\lfloor\sqrt{208-1-34}\rfloor)=\min(17,13)=13$.
(B″) pide $13+6+4\cdot(8+7-4)+1-1=63\le64$. $\square$

*Par de 48 puntos.* Rayos $8,8,8,8,3,3,3,3,3$. Exteriores 9: 2, 8: 1, 7: 12, 6: 28, 5: 14, 4: 7. $e=64$.
$E=(248,184,120,63,20,5,2)$. $L$ rayo de 8: $k=39$. Huecos $\{3,6,9,12,15,23,31\}$, $h=7$.
Filas: 8 de longitud 39. $u_i=39$. $E_4=63\ge39>E_5=20$: $q_1=4$, $\delta=0$.
Salidas: 20, 5 y 2 son filas libres. $W_1=0$. $\kappa=\min(19,\lfloor\sqrt{208}\rfloor)=14$.
(B″) pide $14+6+44+0-1=63\le64$. $\square$

Los dos pares cumplen también (B″) con torres virtuales: con $g=2$, el par de 43 pide 53 (`registros/duros_crit.log`).
El par de 43 cumple además (B′) con $L$ un rayo de 3 puntos: pide 61. (N1)–(N3) controladas sobre el perfil.

**Corolario 31.** El espacio de 758 puntos de `RY` sección 12 cumple el Teorema 29.
Rayos: 20 de 37 y 17 de 1. $e=1.369$, $k=720$, $h=36$, $J=32$, $E_1=25.271$.
Primera ronda: $q_1=18$, $W_1=1$, $\delta=0$. $\kappa=\min(360,\lfloor\sqrt{24.550}\rfloor)=156$.
(B″) pide $156+153+18\cdot51+1-1=1.227\le1.369$. (B′) pedía 1.432.
Los siete espacios de la tabla de `RY` sección 12 con $s=3$ también cumplen (B″) (`registros/familia_758.log`).
Estado: probado, con $q_1$ y $W_1$ calculados por programa sobre el perfil (`exp_758.py`), como en el Teorema 26 de `RY`.

## 5. Por qué no sale una cota universal

La (2) de `C27` vale en todo espacio porque D′ sin huecos sólo paga reservas: $\binom J2$.
En T cada hueco recibe hasta $q_1$ cargos. En PG(2,q) con $L$ rayo: $h=q-1$, $J=q-1$ y $q_1$ del orden de $q$.
(B″) pide del orden de $q^{3/2}+q^2/2+q^2$ y $e=q^2$. Ninguna desigualdad de $e$ alcanza.
El obstáculo es el esquema de cargos, no la geometría.
Además (B″) es justo en el modelo numérico del Lema 23: hay datos con (N1)–(N3), $e=$(B″)$-1$ y T falla (`registros/ajuste.log`, ejemplo $k=4$, una fila, $Z=\{1\}$, $\nu=(4)$).
Una mejora necesita cargos por hueco según su longitud o información geométrica fuera de (N1)–(N3).
El desperdicio real es chico: 10 y 16 en los pares duros; cerca de $0{,}4q^2$ en PG(2,q) según `RY`.
Las geometrías densas ya están cubiertas por el pegado (Teorema 17 de `RY`). Lo abierto es un criterio que cubra todo a la vez.

## 6. Cómputo

Código propio: `algT.py` no importa nada de otras carpetas. `exp_758.py` importa sólo los constructores de `rayos`.
Verificación de cada pila: cierre del ideal, pureza en grado $n-3$ y función de Hilbert igual a $h(S(a)^*)$, para $a=1,2,3$.
$h$ se calcula por conteo de conjuntos generadores (`h_dual`), no por la fórmula (Z) ni por cadenas.
`h_dual` coincide con la enumeración directa de conjuntos (`h_bases_bruto`) en 729 casos ($m\le7$, $a\le3$; `test_h.py`).
En cada corrida T se controlan (C1) y (C2) aparte, y la pared del Lema 4 se arma y se verifica.

**Catálogo** (`exp_catalogo.py`; `registros/catalogo_4_9.log`, `registros/catalogo_10.log`). Todo par $(S,p)$ con al menos dos rayos.
Masa final: cada tamaño de rayo real y cada $g$ virtual admisible (Lema 1′).

| $m$ | Pares $(S,p)$ | $g$ real: termina / falla | $g$ virtual: termina / falla | Pares sin $g$ real que sirva | Errores de verificación |
|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 8 / 0 | 0 / 0 | 0 | 0 |
| 5 | 20 | 20 / 0 | 1 / 0 | 0 | 0 |
| 6 | 54 | 64 / 0 | 1 / 0 | 0 | 0 |
| 7 | 161 | 204 / 0 | 19 / 0 | 0 | 0 |
| 8 | 544 | 820 / 0 | 21 / 0 | 0 | 0 |
| 9 | 3.447 | 5.858 / 0 | 194 / 0 | 0 | 0 |
| 10 | 52.490 | 98.424 / 0 | 1.957 / 0 | 0 | 0 |

Todo $(S,p)$ hasta 10 puntos: T termina con toda recta $L$ por $p$ y con toda torre virtual admisible. Ideales verificados para $a=1,2,3$.

**Pares duros** (`duros.py`; `registros/duros.log`). T termina con todo $g\in[1,8]$, real o virtual, en los dos pares. Ideales verificados para $a=1,2,3$.
Instrumentación por ronda: niveles activos, prefijo, ofertas, demandas, pagos, reservas, desperdicio regular y de salidas.
Par de 43 con $L$ rayo de 8: 8 rondas, desperdicio total 10. Par de 48: desperdicio 16.
Niveles activos por ronda: 7, 4, 3, 2, 2, 1, 1, 1 en el par de 43; 7, 4, 3, 3, 2, 2, 1, 1, 1 en el de 48.
Los huecos chicos reciben cargos sólo cuando quedan uno o dos niveles. (B″) les cobra $q_1=4$.

**Cobertura de (B″)** (`exp_duros_crit.py`, `registros/fuera_crit.log`). Pares de las cazas de `pared` fuera de la unión por tamaño.

| Archivo | Pares | (B′) con algún $g$ | (B″) con algún $g$ | (B″) con $g$ real | T termina |
|---|---:|---:|---:|---:|---:|
| `caza_union_42_fuera` | 4 | 0 | 1 | 1 | 4 |
| `caza_union_43_fuera` | 6 | 0 | 5 | 5 | 6 |
| `caza_union_44_fuera` | 5 | 1 | 3 | 3 | 5 |
| `caza_union_52_fuera` | 168 | 14 | 168 | 167 | 168 |
| `caza_union_54_fuera` | 101 | 15 | 43 | 43 | 101 |

Aquí (B′) y (B″) se evalúan con (N1)–(N3) controladas sobre el perfil, para toda masa final admisible.
Catálogo hasta 9 puntos (`registros/cobertura_cat.log`): (B″) con el rayo mayor cubre todo par salvo el casi lápiz con $p$ en el vértice ($Q$ colineal, caso conocido).

**Control del Lema 28** (`control_lema28.py`). 200.000 datos numéricos al azar con huecos y demandas arbitrarios.
73.757 cumplen (N1)–(N3) y (B″): T termina en todos. El Lema 27 vale en todas las corridas.
`ajuste.py`: 646 fallas de T con (N1)–(N3); en todas $e<$(B″); 25 tienen $e=$(B″)$-1$.
`control_borde.py` (demandas altas, 150 s): 496.198 datos con (N1)–(N3), 23.756 fallas de T.
12.925 datos cumplen (B″) con margen entre 0 y 3: T termina en todos (`registros/control_borde.log`).

## 7. Qué queda abierto

- La terminación de T para todo $(S,p)$. El cómputo no muestra fallas con la mejor recta, ni con ninguna recta hasta 10 puntos.
- Una regla de elección de $L$ con prueba. Candidata: el rayo mayor. Sirvió en todo el cómputo.
- Un criterio único. Hoy la prueba combina (B″) para geometrías ralas o intermedias y el pegado para las densas.
  Según `pared` sección 10, el teorema M cubre 283 de esos 284 pares. Los 64 sin (B″) quedan dentro de esos 283.
- Cargos por hueco según su longitud (`INTENTOS.md`, sección 3). Es la vía para bajar el término $q_1h$.
- (P3) de `pared`: no lo ataqué. El Corolario 30 cierra los dos pares que (P3) buscaba cerrar.

## 8. Archivos

- `algT.py`: geometría, torre (real o virtual), algoritmo T instrumentado, control de cadenas, pared del Lema 4, ideal, verificador, $h$ por dos vías.
- `crit.py`: primera ronda, (N1)–(N3), (B′) y (B″).
- `test_h.py`: control de $h$ y del ejemplo D7.
- `exp_catalogo.py`: catálogo completo. `cobertura_cat.py`: cobertura de los criterios en el catálogo.
- `duros.py`, `exp_duros_crit.py`: pares duros y cazas de `pared`.
- `exp_758.py`: familia de `RY` sección 12.
- `control_lema28.py`, `ajuste.py`: controles del Lema 28.
- `registros/`: salidas.
- `INTENTOS.md`: intentos y lecturas.
