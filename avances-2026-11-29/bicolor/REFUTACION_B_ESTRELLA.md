# Refutación de la Conjetura B* (y de las cinco estrategias fijas de `bicolor.py`) en arcos maximales de Denniston de $\mathrm{PG}(2,64)$, y rescate por partición de paridad (`OF-Par`)

Fecha: 30 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión humana.
Carpeta: `avances-2026-11-29/bicolor/`.
`BIC` abrevia `avances-2026-11-29/bicolor/RESULTADO.md`. `TOF` abrevia `avances-2026-11-29/bicolor/TEOREMA_OF.md`.

---

## 0. Estados

| Enunciado | Estado |
|---|---|
| **Conjetura B\*** de `BIC` §0 y §8 (el D′ bicolor `OE` termina y cumple `(B3*)` $\Pi\le b_O$ y $n_E\le b_E$) | **Refutada** en matroides reales (arcos maximales de Denniston de grado $n'=32$ en $\mathrm{PG}(2,64)$, construidos explícitamente sobre $\mathbb F_{64}$). 118 contraejemplos reales en $q=64$ (4 con la recta exterior completa $\ell_\infty$). |
| Las cinco estrategias fijas de `m-arriba/bicolor.py` (`OE`, `EO`, `alt`, `mayor`, `niveles`), más `OF` y `OF-OrigD` | **Todas refutadas individualmente** en $\mathrm{PG}(2,64)$ (`OE`: 118, `EO`: 51, `alt`: 48, `mayor`: 45, `niveles`: 6 fallas de `(B3*)`). |
| Obstrucción de paridad independiente de la regla de arena (`Teorema 1`) | **Probado sin computadora:** cuando $\Pi>b_O$, **ninguna** regla de arena puede completar las cadenas producidas a una PVE gruesa que realice $H_N$. |
| Rescate **OF-Par** (partición de una cadena impar para alinear la paridad con $u_0$) + `Ev_OrigD` + Teorema P‴ | **Verificado por cómputo** en los **118 / 118** contraejemplos de $q=64$ (con PVE gruesa completa de 2.016 pisos — ventanas $\tau=2$ y balance `(7.1)` — verificada en los tres testigos principales). |

---

## 1. Construcción real en $\mathrm{PG}(2,64)$ y obstrucción de paridad

En `BIC` §3.1 se recorrieron los arcos maximales de Denniston para $q\in\{4,8,16,32\}$, donde `(B3*)` nunca falló. El primer contraejemplo aparece exactamente en la potencia siguiente, **$q=64$** (grado $n'=32$).

**Construcción explícita (`control_refutacion_bstar.py` §[1]).** Sobre $\mathbb F_{64}=\mathbb F_2[t]/(t^6+t+1)$ elegimos $c\in\mathbb F_{64}$ con $\mathrm{Tr}_{\mathbb F_{64}/\mathbb F_2}(c)=1$ ($c=t^5$, codificado como `32`), de modo que la forma cuadrática $Q(x,y)=x^2+xy+cy^2$ no se anula fuera de $(0,0)$. Sea $H\subset(\mathbb F_{64},+)$ el subgrupo aditivo de orden $32$ formado por los polinomios de grado $\le4$. Por el teorema de Denniston (1969),
$$\mathcal K:=\big\{(x:y:1)\in\mathrm{PG}(2,64):Q(x,y)\in H\big\}$$
es un arco maximal de grado $n'=32$ y tamaño $x=q(n'-1)+n'=2.016$: toda recta de $\mathrm{PG}(2,64)$ corta a $\mathcal K$ en $0$ puntos ($66$ rectas exteriores, incluida $\ell_\infty=\{z=0\}$) o en $32$ puntos ($4.095$ secantes, $63$ secantes por cada uno de los $65$ puntos de $\ell_\infty$).

Para cualesquiera $u_0\ge1$, $a_0\ge1$ con $u_0+a_0\le 65$ y $K:=2a_0+u_0\ge 66$, definimos la matroide lineal real $N(u_0,a_0)\subset\mathrm{PG}(2,64)$ formada por:
- los $x=2.016$ puntos de $\mathcal K$ con peso $2$ (dobles exteriores);
- un subconjunto $L_0\subseteq\ell_\infty$ con $u_0$ puntos de peso $1$ (unidades) y $a_0$ puntos de peso $2$ (dobles), descartando los $65-u_0-a_0$ puntos restantes de $\ell_\infty$.

Las rectas secundarias de $N(u_0,a_0)$ son exactamente:
- $b_O=63\,u_0$ rectas impares de $32$ dobles exteriores y $1$ unidad en $L_0$ (masa $65$);
- $63\,a_0$ rectas pares de $33$ dobles (masa $66$) y $63(65-u_0-a_0)$ rectas pares de $32$ dobles (masa $64$).

Como $K=2a_0+u_0\ge66$, la recta $L_0$ es de masa máxima (estrictamente máxima si $K>66$), y la identidad de área $Kx+x(x-1)=b_O\cdot 32^2 + 63a_0(32^2+32) + 63(65-u_0-a_0)(31^2+31)$ se cumple exactamente.

**Teorema 1 (obstrucción de paridad independiente de la arena).** Sea un sistema de cadenas pares e impares para una matroide $N$ con todas las unidades en $L_0$ de masa máxima, y sea $\Pi:=\#\{1\le s\le x : u_0+a_O(s)\equiv1\pmod2\}$, donde $a_O(s)$ cuenta las cadenas impares con primera etiqueta $\ell_1\ge s$. Si $\Pi>b_O$, entonces **no existe ninguna PVE gruesa** (bajo ninguna regla de ordenamiento de ladrillos ni de arena) cuyas cadenas de ladrillos sean las dadas y cuya función de Hilbert sea $H_N$. **Probado sin computadora.**

*Prueba.* En cada piso grueso $1\le s\le x$, el ancho total es $W_s=n-2s\equiv K\equiv u_0\pmod2$. Cada ladrillo par (y cada resto par forzado de tamaño 2) tiene tamaño par, y cada ladrillo impar vivo tiene tamaño impar ($2v+1$). Por tanto la masa total de arena (partes de tamaño 1 y 2 fuera de ladrillos y restos) en el piso $s$ cumple $A_s\equiv u_0+a_O(s)\pmod2$. En cada uno de los $\Pi$ pisos con $u_0+a_O(s)$ impar, $A_s$ es impar, luego el piso $s$ debe contener al menos una parte de tamaño $1$. Así toda PVE construida con esas cadenas tiene al menos $\Pi$ partes de tamaño $1$. Pero la ecuación de balance `(7.1)` (`Lema 1` de `PROPUESTA.md`, masa $\mu=3$) fija la cantidad total de partes de tamaño $1$ en exactamente $b_O$. Como $\Pi>b_O$, ninguna PVE es posible. $\square$

---

## 2. Testigos explícitos que refutan la Conjetura B* y las cinco estrategias

El programa `control_refutacion_bstar.py` verifica primero en forma explícita sobre $\mathbb F_{64}$ el arco $\mathcal K$ de $\mathrm{PG}(2,64)$, y luego corre `dbic.correr` (`OE`), `OF` (`TOF`), `OF-OrigD` (pagando $f_i$ directo en `OF`) y las cinco estrategias de `m-arriba/bicolor.py` (`OE`, `EO`, `alt`, `mayor`, `niveles`).

**Tres testigos principales en $\mathrm{PG}(2,64)$ ($x=2.016$, $n'=32$):**

1. **Menor masa ($u_0=16, a_0=25, K=66, n=4.098, b_O=1.008$):**
   `OE`, `OF` y `OF-OrigD` producen $n_O=17$ cadenas impares con $\ell_1^{(17)}=1.079$, luego en los primeros $1.079$ pisos vale $u_0+a_O(s)=16+17=33$ (impar): ya esos solos dan $\ge1.079>1.008$, y en total **$\Pi=1.180>1.008=b_O$**.
2. **Mayor cociente $\Pi/b_O=1{,}563$ ($u_0=19, a_0=32, K=83, n=4.115, b_O=1.197$):**
   `OE`, `OF` y `OF-OrigD` producen $n_O=20$ cadenas impares con primeras etiquetas
   $$[2016, 2016, 1997, 1969, 1944, 1920, 1898, 1877, 1858, 1840, 1825, 1810, 1798, 1786, 1777, 1767, 1761, 1755, 1752, 1741].$$
   En todos los pisos $1\le s\le 1.741$ vale $u_0+a_O(s)=19+20=39$ (impar), dando **$\Pi=1.871>1.197=b_O$**. En esta misma matroide fallan también `EO` ($\Pi=1.393>1.197$) y `mayor` ($\Pi=1.301>1.197$).
3. **Recta exterior completa $\mathcal K\cup\ell_\infty$ ($u_0=21, a_0=44, u_0+a_0=65, K=109, n=4.141, b_O=1.323$):**
   Sin descartar ningún punto de $\ell_\infty$, `OE` y `OF` producen $n_O=23$ cadenas impares con **$\Pi=1.443>1.323=b_O$** (entre $\ell_1^{(23)}=418$ y $\ell_1^{(22)}=1.726$ hay $1.308$ pisos con $a_O(s)=22$ de paridad opuesta a $u_0=21$!). También fallan `OF-OrigD` ($\Pi=1.447$) y `EO` ($\Pi=1.369$).

**Censo en $\mathrm{PG}(2,64)$ ($n'=32$):** hay **118** pares $(u_0,a_0)$ que refutan `OE` (Conjetura B*) y `OF` (4 con $\ell_\infty$ completa). En ese conjunto, cada una de las cinco estrategias fijas de `bicolor.py` falla `(B3*)` en matroides reales:
- `OE`: **118** fallas (ej. $u_0=16,a_0=25$, $\Pi=1.180>1.008$);
- `EO`: **51** fallas (ej. $u_0=17,a_0=25$, $\Pi=1.453>1.071$);
- `alt`: **48** fallas (ej. $u_0=16,a_0=30$, $\Pi=1.014>1.008$);
- `mayor`: **45** fallas (ej. $u_0=17,a_0=25$, $\Pi=1.325>1.071$);
- `niveles`: **6** fallas (ej. $u_0=16,a_0=33$, $\Pi=1.016>1.008$).

**Mecanismo de la falla.** Como $b_O<x$ (es decir, $2u_0<K-1$), no aplica la Proposición 3.2(a) de `BIC`; al mismo tiempo, las $K_f=a_0+\lfloor u_0/2\rfloor$ filas finas de longitud $x$ se agotan en las primeras $2$ o $3$ rondas de `OE`/`OF`, por lo que las ofertas caen cuadráticamente y la demanda $R^O_1=u_0x-b_O$ exige $n_O>u_0$ cadenas impares (falla la Proposición 3.2(c)). Si $n_O=u_0+1$ (o hay una brecha grande $\ell_1^{(j)}-\ell_1^{(j+1)}$ con $j\not\equiv u_0\pmod2$), el exceso de paridad en pisos bajos supera $b_O$.

---

## 3. Rescate `OF-Par` (partición de paridad) y conclusión

La refutación de Conjetura B* **no** refuta a Stanley ni al marco de pilas gruesas del Teorema P‴: basta permitir que una cadena impar $c=(\ell_1,\ell_2,\dots,\ell_r)$ con $\ell_1>\ell_2+1$ (con $\ell_2:=0$ si $r=1$) se **parta** en $(v_1,\ell_2,\dots,\ell_r)$ y una cadena nueva de 1 nivel $(v_2)$ con $v_1+v_2=\ell_1$, $v_1>\ell_2$, $v_2\ge1$ (eligiendo $v_1=\max(\ell_2+1,\lceil\ell_1/2\rceil)$ y tomando una fila fina y una fila unitaria libre $\ge v_2$ del tablero restante de `OF`).

Esto conserva intactas todas las sumas por nivel `(B1)` y el decrecimiento estricto, pero cambia la paridad de $a_O(s)$ en la brecha crítica, desplomando $\Pi$ por debajo de $b_O$:
- en los **118 / 118** contraejemplos de $\mathrm{PG}(2,64)$, **una sola partición** (`OF-Par`) logra $\Pi\le b_O$ y permite que `Ev_OrigD` complete el proceso par con $n_E\le b_E$;
- en los tres testigos principales ($n=4.098, 4.115, 4.141$), `control_refutacion_bstar.py` construye la **PVE gruesa completa de 2.016 pisos** mediante el Teorema P‴ y verifica todas las ventanas ($\tau=2$) y el balance exacto `(7.1)` ($\Pi$ baja de $1.180\to102$, de $1.871\to131$ y de $1.443\to553$).

**Lección estructural.** Al igual que ocurrió con la vieja Conjetura B (`BIC` §3.1), ninguna estrategia fija sin partición de cadenas (`OE`, `EO`, `alt`, `mayor`, `niveles`, `OF`) cumple `(B3*)` en general. Un reemplazo viable para el caso $u_0\ge2$ con $b_O<x$ debe incorporar partición de cadenas impares de paridad (`OF-Par`).
