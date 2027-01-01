# Anexo: cómo continuar la investigación

> **Actualización del 30 de noviembre de 2026 (sesión de Claude Opus 5.5).**
> El caso ponderado general sigue abierto desde 11 clases, salvo `PG(2,3)` menos dos puntos. Leé primero el traspaso: [`avances-2026-11-30/TRASPASO.md`](avances-2026-11-30/TRASPASO.md).
> Teorema D (por cómputo): Stanley vale si `M*` tiene a lo sumo 10 clases paralelas, de cualquier tamaño. Ver [`diez-clases`](avances-2026-11-30/diez-clases/RESULTADO.md).
> Teorema P11 (por cómputo): `PG(2,3)` menos dos puntos admite una pila anidada para todo peso. Ver [`pg23`](avances-2026-11-30/pg23/RESULTADO.md).
> Teorema V1: `U_{3,4}(1,2,2,2)` tiene ideal inicial valuativo puro con valuación 2-ádica; con característica residual distinta de 2, ninguno es puro.
> Herramientas H1 a H4 (fórmula de cajas, lema de la cara, lema de clases extremas, Teorema 5 con pesos en una recta): [`herramientas`](avances-2026-11-30/herramientas/RESULTADO.md).
> Recomendación: seguir por pilas virtuales y atacar el Teorema H con la estructura de los saltos de torre.

> **Actualización posterior a v2.2 (misma fecha, 29 de noviembre de 2026).**
> Quedó probado el Teorema PP: si cada recta de 3 puntos tiene un punto propio, la geometría es un arreglo en posición general.
> Quedó probado el Teorema CC: un calendario comparable permite reutilizar cabezas como bases, con eje libre 3, y realiza geometrías que no son bosques y que tienen una terna sin punto propio.
> Con el Teorema B de arreglos, Stanley vale para todos los pesos en esas familias.
> La clase C completa sigue abierta: en la antidiagonal monótona el eje distinto de 3 puede forzar `Δx = 0`.
> Notas: [`PP`](avances-2026-11-29/puntos-privados/RESULTADO.md) · [`CC`](avances-2026-11-29/puntos-privados/CLASE_C.md).
>
> | Pieza | Estado |
> |---|---|
> | Teorema PP, punto propio en cada terna | Probado, sin computadora. Todos los pesos, condicional al Teorema B |
> | Teorema CC, calendario comparable (cabeza reutilizada, eje 3) | Probado, sin computadora. Todos los pesos, condicional al Teorema B. Incluye un ejemplo que no es bosque y sin punto propio |
> | Teorema CC+, calendario débilmente comparable (`CLASE_C.md` §5 bis) | **Probado**, sin computadora. Admite empates `α(P)=α(Q)` y `β(P)=β(Q)` con cono abierto no vacío en `T_h > 0`. Supera el techo de 6 cabezas de CC con 3 libres (ejemplo de 11 puntos + 100/100 controles en `control_cc_plus.log`) |
> | Eje distinto de 3 en la antidiagonal monótona | Falla en un cono. Sistema de 13 puntos: la copia `x = S_1 − T_3` es la forma cero justo cuando `e(0) < e(1) < e(2)` |
> | Lema puente y los otros 20 órdenes de ese sistema | Probado el lema. Los 20 órdenes cumplen sus hipótesis (enumeración finita) y realizan el sistema |
> | Dos libres | Probado. A lo sumo una cabeza, y los dos órdenes cumplen el Lema 8 |
> | Teorema E6: 3 libres y a lo sumo 6 cabezas | Probado por enumeración completa. 36640 calendarios, todos con un orden del Lema 8, `τ` incluido |
> | Teorema E8: 3 libres y a lo sumo 8 cabezas | Probado por enumeración completa, Lema 8 entero, `τ` incluido. 15199840 calendarios, ninguno sin orden (`censo3`, contrastado con Python en ≤6 cabezas) |
> | Cuatro libres y a lo sumo 5 cabezas | Probado por enumeración completa. 168710 calendarios, Lema 8, `control_cuatro.py` |
> | Conjetura del orden (antidiagonal) | Falsa. Calendario de 3 libres y 9 cabezas: los 6 órdenes tienen una forma nula. El prefijo de 8 cabezas cumple el Lema 8 en los 6. `CLASE_C.md` §7 quinto |
> | Lema 8′: `x = B^α`, `y = −B^β` con órdenes independientes | Probado, sin censo. Misma especialización que el Lema 8. Un real dentro del cono no borra una copia |
> | 3 libres y a lo sumo 9 cabezas, pares `(α, β)` | Probado por enumeración completa. 466456672 calendarios. Los 16 que matan la antidiagonal tienen 3 o 6 pares buenos, ninguno cero (`control_censo_xy9.log`) |
> | 4 libres y a lo sumo 7 cabezas | Probado por enumeración completa en la antidiagonal, luego también con pares. 94688582 calendarios, todos con un orden del Lema 8. Hasta 5 cabezas coincide con el guion de Python |
> | Los 16 calendarios que matan la antidiagonal | Explicado y probado (`CLASE_C.md` §7 octavo): de los 36 pares para 3 libres, 18 (trasposiciones) violan PG en los libres y 6 (`ρ⁻¹ = (1,2,0)`) chocan en la primera cabeza; solo sobreviven los 6 antidiagonales y los 6 de `ρ = (2,0,1)` |
> | Una cabeza más sobre esos 16 | Cómputo. 624 extensiones, modelo de Python. Ninguna mata los 36 pares. El mínimo se queda en 3 |
> | Dos cabezas más sobre esos 16 y regla `β = ρ ∘ α` | **Refutada.** 29952 extensiones (`extiende16_dos.py`, `control_extiende16_dos.log`): 32 calendarios de 14 puntos matan los 36 pares (8 por PG, 24 por `τ`), ej. `st14` |
> | Régimen infinitesimal `T_3 ≫ ⋯ ≫ T_t > 0` sobre `(R^2)^3` | **Refutado** en 16 puntos (`st16 = st14 + C(3,6) + C(0,14)`): mata los 720 conos y **toda** terna libre `(c_0, c_1, c_2) ∈ (R^2)^3` (cámaras abiertas y muros; 1497 podas con certificado exacto de Farkas + 41 colisiones, cero coma flotante, `certifica_st16_r6.py`). `st16` sí se realiza en PG con `T_h` finitos (ápices enteros) |
> | Perturbación en tipo combinatorio fijo (`ar-induccion` §3.4) | **Refutada.** Identidad de Reidemeister de 5 ternas (`CLASE_C.md` §7 noveno): en 11 puntos `x(v_{4,10}) = x(c_8)` es consecuencia algebraica de las ecuaciones de incidencia |
> | Clase C completa (Teorema I) | Abierta. Requiere salir del régimen `T_3 ≫ ⋯ ≫ T_t > 0` (por ejemplo, elegir `T_h` finitos o cambiar tipos combinatorios) |
> | Teorema NL y Lema del Rayo Limpio (rectas de ≥4 puntos sin PG) | **Probado**, sin computadora (`rectas-largas/TEOREMA_NL.md`). `Φ_A = Φ_N` ⟺ cada recta concurre y ninguna terna no colineal concurre |
> | Familias de rectas de ≥4 puntos: F3-Largo (bosques grado ≤3, triángulo `Δ`), E-Largo (haces arbitrarios), D-Largo (disjuntas), DS-Largo (estrellas dobles), G3 (grillas `3×b`), PP-Largo | **Probadas**, sin computadora (condicionales a Teoremas A, B′ y Lema N). Controladas en `rectas-largas/control_nl.py` (`control_nl.log`) |
> | Clasificación hasta 8 puntos (`4 ≤ m ≤ 8`, 106 geometrías) | **Cerrada (0 abiertas).** Realizadas `8_36, 8_45, 8_53, 8_61` con ápices enteros exactos (`TEOREMA_NL.md` §5): 97 realizadas universalmente, 9 no realizables (Fano, no-Fano, `8_60`) |
> | Teorema HF (hiperplano 6D de Fano y no-Fano) | **Probado**, sin computadora (`fano-teoria/HIPERPLANO_Y_OBSTRUCCION.md` §1, condicional al Teorema A y Lema N). Un único arreglo explícito de 8 rectas de un dígito realiza Fano (y no-Fano moviendo un ápice) en todo vector con $a_r = a_p + a_q$ en una terna no colineal. Verificado por 3 evaluadores independientes (`control_fano_ar.log`) |
> | Teorema OB-8 (obstrucción de 8 rectas para $a_6 = a_5 + w$ y $a_6 = 2 a_5$ en Fano) | **Probado**, sin computadora (`HIPERPLANO_Y_OBSTRUCCION.md` §2). Clasificación completa en 81 nervios / 8 clases; todas excluidas por coloreo, subarreglo de Fano o Lema del Prefijo |
> | Problema B de `fano-teoria` (`(Fano, 2^p)`) y Lema de Aristas Tropicales (Lema AT) | **Problema B resuelto** (8 esquinas exactas de grado 124 para `2^p`, también para `odd` y `norel`). **Lema AT probado** sin computadora (condicional al Teorema A). Por censo exhaustivo, **0 / 22.486** pilas reales anidadas de `(Fano, 2^p)`, **0 / 46.812** de `odd` y **0 / 26.428** de `norel` pueden venir de ningún arreglo tropical (`control_fano_ar.log`) |
> | **Teorema OD** (D original en tableros perforados: Lemas OD-1 y OD-2, `algoritmo-t/TEOREMA_OD.md`) | **Probado**, sin computadora. Rompe la barrera de $1{,}5\,q^2$ de `D'` en tableros perforados (cota $\frac12 q^2 + O(q^{3/2})$ con umbral $L_{\max}$ y espaciado $c_{\max}(s)$, más garantía $|S|+|N_t|\le h_2+(q_1-i)$ sin cómputo). Control numérico: 22.336/22.336 tableros al azar, 0 falsos positivos (`control_teorema_od.log`) |
> | **Corolarios OD-PG y OD-TD** (Teorema H en $\mathrm{PG}(2,q)$ por D original solo; $u_0=1$ en todo $TD(r_0+1,g)$ y toda la familia $\mathrm{AG}(2,q)\setminus\ell$ testigo de (F3), sin usar Lema U0) | **Probados**, sin computadora (`TEOREMA_OD.md` §§3–4; `OD-TD` condicional a Teorema P″ de `MA`). Cobertura verificada de Teorema OD: **56.484/56.484** pares del catálogo $m=4,\dots,10$ (934/934 perfiles, vs 501/579 de `(B'')` en $m=10$), **284/284** pares duros de `pared` (vs 220/284 de `(B'')`), 8/8 `hueco_td` (incluido 758 pts, margen $+798$), **1.048/1.048** casos $u_0=1$ de `bicolor` |
> | Frontera del criterio OD (`AG(2,q) + u` en dos rectas paralelas, $q\ge 7$) | **Probado**, sin computadora (`TEOREMA_OD.md` §5): refuta tanto `U1` como `(OD-1)` simultáneamente (agujeros consecutivos $\{1,\dots,q-1\}$); D original igual termina allí ($W\le 0{,}45\,b_E$) |
> | **Teorema OF** (proceso impar en filas finas sin corrimientos para todo $u_0\ge 1, a_0\ge 0$) y **Teorema P‴** (prueba completa de ventanas) | **Probados**, sin computadora (`bicolor/TEOREMA_OF.md`). Cierra el problema abierto #2 de `bicolor` §8 (terminación incondicional del proceso impar con cotas $b_O+2b_E\ge 2x+1$ y $\ge 2(J_O+1)^2+1$, sin corrimientos) y elimina el "salvo detalles" de P‴. Control: **7.227/7.227** instancias de `bicolor` (`control_teorema_of.log`) |
> | **Corolario OF-JE0** (Stanley con pesos $\{1,2\}$, unidades en $L_0$ máx., $J_E=0$, $2u_0\ge K-1$; incluye **todo** $a_0=0$ y **todos los arcos maximales de Denniston** en $\mathrm{PG}(2,2^h)$) y **Corolario OF-OD** | **Probados**, sin computadora (`bicolor/TEOREMA_OF.md` §4). Cierra toda la familia de arcos de Denniston con $a_0=0$ que refutaba la vieja Conjetura B y `(F4)`. Control: 10/10 arcos de Denniston ($q\le 32$, $n\le 1.025$) + ideal puro verificado grado a grado ($h_0,\dots,h_{62}$) en hiperóvalo dual de $\mathrm{PG}(2,8)$; `OF + OD` (o $J_E\le 1$) certifica **7.211/7.227** (99,78 %) y `OF + Ev_OrigD + P'''` verifica **7.227/7.227** |
> | **Teorema Fano-Relax** (Conjetura A y Stanley para **Fano $F_7$, no-Fano $F_7^-$ y todas las 128 relajaciones de Fano**, en **TODOS** los pesos $a\in\mathbb Z_{\ge1}^7$) | **Probado**, sin computadora (`pilas-reales/TEOREMA_CONOS.md` §2). Una única pila real de 5 pisos (`Stack I`, fórmula cerrada de 8 monomios para $F_7$), sin división en casos y con cero desigualdades extra al relajar cualquier subconjunto de rectas. Control: 5.040/5.040 órdenes en las 128 relajaciones + 50/50 vectores con Hilbert exacto (`control_conos.log`) |
> | **Teorema PR-C** y **Corolarios PR-Exp / PR-Fib / PR-Unif** (pila real de 1 eje para **TODA** matroide de rango 3 con pesos supercrecientes / **$2^p$**, y toda matroide con rectas $\le 3$ y pesos Fibonacci) + **Teorema EP-A** (extensiones libres y principales por $p_m$ de peso arbitrario) | **Probados**, sin computadora (`pilas-reales/TEOREMA_CONOS.md` §§3–4). Control de Hilbert exacto en Fano($2^p$), no-Fano($2^p$), $\mathrm{AG}(2,3)(2^p, n=511)$, $\mathrm{PG}(2,3)(2^p, n=8.191)$, $\mathrm{STS}(13)$ Fibonacci ($n=609$) y torre EP-A de 11 puntos |
> | **Teorema M8** (cierre **incondicional** de **TODAS** las 106 geometrías de $m\le 8$ clases paralelas, para todos los pesos $a\in\mathbb Z_{\ge1}^m$) y **Teorema AG(2,3)** ($m=9$, todos los pesos $a\in\mathbb Z_{\ge1}^9$) | **Probados con verificación simbólica exacta y exhaustiva del 100 % de las órbitas** (`pilas-reales/TEOREMA_CONOS.md` §5, sin depender de arreglos tropicales): 106/106 geometrías de $m=4,\dots,8$ (incluidas todas las no realizables) y 840/840 órbitas de $\mathrm{AG}(2,3)$ cubiertas por 18 pilas reales de 1 eje (`control_conos.log`) |
> | **Teorema EAR-A** (descomposición en orejas de rectas largas: **todas las matroides cotransversales de corrango 3**, **todos los bosques de rectas largas de grado arbitrario** y componentes unicíclicos, **todos los grafos 2-degenerados / serie-paralelo / 2-subdivisiones** de rectas largas, más orejas sobre Fano/no-Fano/$\mathrm{AG}(2,3)$, todos los pesos $a\in\mathbb Z_{\ge1}^m$) | **Probado**, sin computadora (`pilas-reales/TEOREMA_EAR.md`). Prueba incondicional vía pilas reales de 1 eje (Conjetura A); cierra incondicionalmente el teorema de Suho Oh en corrango 3 y el problema abierto #1 de `TEOREMA_NL.md` §6 para Stanley. Control de Hilbert exacto en 5 familias (`control_ear.log`) |
> | **Conjetura B\*** (`bicolor/RESULTADO.md`, `OE` cumple `(B3*)`) y las 5 estrategias fijas de `m-arriba/bicolor.py` (`OE`, `EO`, `alt`, `mayor`, `niveles`), más `OF` y `OF-OrigD` | **Refutadas** en matroides reales (`bicolor/REFUTACION_B_ESTRELLA.md`): arco maximal de Denniston $\mathcal K$ de grado $n'=32$ en $\mathrm{PG}(2,64)$ construido explícitamente sobre $\mathbb F_{64}$. 118 contraejemplos en $q=64$ (menor $n=4.098$, $\Pi=1.180>1.008=b_O$; mayor cociente $n=4.115$, $\Pi=1.871>1.197$; 4 con $\ell_\infty$ completa, $n=4.141$, $\Pi=1.443>1.323$). Obstrucción de paridad independiente de la arena (Teorema 1). Los 118/118 se rescatan con **1 partición de paridad (`OF-Par`)**, con PVE de 2.016 pisos verificadas (`control_refutacion_bstar.log`) |
> | **Teorema MT** (PVE fina multi-torre $\tau=1$ para $r\ge1$ puntos pesados colineales de pesos arbitrarios), **Teorema $r$H-A** (inflado colineal en pilas reales de 1 eje) y **Corolarios MT-PG-2 / MT-AG-2 / MT-PG-$r$ / MT-AG-$r$** | **Probados** (`algoritmo-t/TEOREMA_MT.md`): `Teorema MT`, `Lema MT-Tablero`, `Teorema rH-A`, **todos los planos afines $\mathcal A_q$** ($q\ge4$ y $q=2$, desarguesianos o no) con 2 puntos pesados arbitrarios, y **todo $\Pi_q$ y $\mathcal A_q$** con $r\ge2$ puntos pesados colineales para $q\ge(r+4)^2$ ($r=2$ en $\Pi_q$ para $q\ge16$) **sin computadora**. Cierre completo de **TODOS los planos proyectivos $\Pi_q$ y afines $\mathcal A_q$ de todo orden $q\ge2$** con **cualesquiera 2 puntos de pesos arbitrarios $(a_1,a_2)\in\mathbb Z_{\ge1}^2$** (`PG(2,3), PG(2,4)` por pilas explícitas de `2H-A`, $5\le q\le 15$ por cadenas verificadas `(C1)+(C2)` en $\mathfrak B^{**}$; control `control_teorema_mt.log`) |
> | Conjetura AR literal (`(Fano, 2^p)`, `odd`, `norel`), grillas `4×4`, Teorema H general, pesos $\{1,2\}$ general (vía `OF-Par`) y caso ponderado general ($m\ge 9$) | Abiertos |
>
> Siguiente ataque: decidir si `(Fano, 2^p)` admite un arreglo tropical cuyo ideal $\Gamma_A$ no sea pila real anidada (o refutar AR literal); probar/refutar la realizabilidad tropical de la grilla `4×4` y la Clase C con $T_h$ finitos; y atacar Stanley en corrango 3 general por pilas tropicales (Conjetura T) o D′ ponderado (Conjetura B*).
>
> **Actualización del 29 de noviembre de 2026.**
> Una última ronda atacó el caso ponderado en siete frentes. Ningún agente probó el caso general.
> Estado de revisión de cada resultado: `RESULTADO.md`, sección 15.6, y README, "Later additions (29 November 2026)". Enunciados completos: [`WEIGHTED_RESULTS.md`](WEIGHTED_RESULTS.md).
>
> Por dónde seguir.
>
> 0. **Teorema de arreglos tropicales (nuevo del 29 de noviembre).** [Prueba](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [nota en inglés, 11 páginas](paper/tropical/tropical_arrangements.pdf) · [revisión 1](revision/continuacion/arreglos-29/INFORME.md) · [revisión 2](revision/continuacion/arreglos-29/INFORME_2.md). Un arreglo de rectas tropicales en posición general da un certificado para todo vector de pesos. Dos revisores de IA lo dan por probado, salvo detalles menores. Ningún humano lo revisó. Es la prueba más corta del repositorio: controlala primero. La [nota de arreglos](avances-2026-11-29/arreglos/RESULTADO.md) lo extiende: todo arreglo, con posición general o sin ella, da un ideal de orden puro (Teorema A, revisado por IA), y un criterio de conteo (Teorema B′) dice cuándo certifica una geometría dada. **El objetivo abierto principal es ahora la Conjetura AR:** todo vector h de una matroide de corrango 3 es la función de Hilbert de algún arreglo de rectas tropicales. Con el Teorema A implica la conjetura de Stanley en corrango 3. Una búsqueda realizó todo vector h de masa 5 a 9 y 751 geometrías simples de 8 a 10 puntos, y el plano de Fano con pesos uno ([nota](avances-2026-11-29/realizar/RESULTADO.md) · [revisión](revision/continuacion/realizar-29/INFORME.md)). Los pesos probados son chicos y muchas veces repetidos. Cuidado: [un ataque teórico](avances-2026-11-29/ar-generico/RESULTADO.md) prueba que para el plano de Fano con pesos genéricos no existe arreglo en cuatro clases naturales ([revisión](revision/continuacion/ar-generico-29/INFORME.md)). La Conjetura AR sigue abierta. Una última búsqueda realizó el plano de Fano con pesos (1,…,7) y con siete primos al partir un punto en dos rectas ([nota](avances-2026-11-29/fano-generico/RESULTADO.md)). Los dos arreglos usan una relación a_i = a_j + a_k entre los pesos. Con pesos de Fano sin esas relaciones (por ejemplo 2^p) no apareció ningún arreglo ([nota](avances-2026-11-29/fano-sin-relaciones/RESULTADO.md)): probá la conjetura primero ahí. Herramienta para una prueba: la fórmula de borrado y restricción `H_{A∪L} = y^a H_A + [a]_y H2(m_1, …, m_t)` (archivo de la prueba, C5). Un revisor de IA la probó, condicional al Teorema A, y controló 1.000 casos. Por esa fórmula alcanza hallar, para cada `N`, un elemento `e` y un arreglo de `N∖e` con una recta transversal cuyas masas de cruce sean los tamaños de las clases de `N/e`. Los haces de rayos superpuestos dan clases grandes. Otros pasos abiertos: un censo exacto de las geometrías con arreglo fiel, y una versión abstracta para pseudorrectas tropicales, que alcanzaría la Conjetura T (C4).
> 1. **Conjetura T (pilas tropicales).** [Nota](avances-2026-11-29/general/RESULTADO.md) · [revisión](revision/continuacion/general-29/INFORME.md). Es el único candidato que permite una inducción elemento por elemento. Los Teoremas 2.1 (inflado) y 2.3 (inserción) tienen revisión por IA. Falta una clase de certificados cerrada por el paso tropical (sección 6 de la nota).
> 2. **Un punto pesado (Teorema H).** [Tablero de rayos](avances-2026-11-29/rayos/RESULTADO.md) · [pared](avances-2026-11-29/pared/RESULTADO.md). Los criterios cerrados cubren todo espacio de hasta 10 puntos. El criterio (B″) de [`algoritmo-t`](avances-2026-11-29/algoritmo-t/RESULTADO.md) cubre el par de 43 puntos dentro de PG(2,8) que resistía a las dos notas. La sección 5 de esa nota muestra que ninguna cota por conteo de este tipo cubre todo espacio: en PG(2,q) el criterio pide cerca de 1,5 q² y hay q². Una prueba general pide una idea nueva. La revisión del tablero de rayos halló "torres virtuales" (hallazgo D7): un parámetro libre más.
> 3. **Pesos uno y dos.** La Conjetura B es falsa ([nota bicolor](avances-2026-11-29/bicolor/RESULTADO.md) · [revisión](revision/continuacion/bicolor-29/INFORME.md)). Apuntá a su reemplazo, la Conjetura B*: el D′ bicolor termina y cumple la condición (B3*). Las desigualdades que faltan están en [dos capas, sección 14](avances-2026-11-29/dos-capas/RESULTADO.md) y en [`m-arriba`, sección 13](avances-2026-11-28/m-arriba/RESULTADO.md).
> 4. **Rectas de tres puntos (T3).** [Nota](avances-2026-11-29/t3/RESULTADO.md). No uses las hipótesis FC ni UC: el revisor refutó las dos en AG(2,3).
>
> Refutadas el 28 y el 29 de noviembre (ocho): T3a, 10.4, P↑, 10.2, 10.9, FC, UC y B (de `m-arriba`). Refutadas antes: las Conjeturas B y C de `RESULTADO.md`, sección 8. Cada regla fija para armar la pila falló en algún caso. La existencia nunca falló.
>
> **Lectura de las pilas tropicales, de la IA coordinadora. Sin revisión. Tomala como sugerencia.**
>
> - La cantidad de caras de un certificado es β = 1 − #rectas + Σ_p (d_p − 1). Es |μ(N)|, la cantidad de bases nbc y la cantidad de regiones acotadas de un arreglo afín de rectas que realiza `N`.
> - Modelo propuesto: un arreglo de rectas tropicales en el plano, una por punto de `N`, con "colineal en `N`" ⇔ "concurrente". El tipo estricto de un punto `q` cuenta, para cada sector `i`, la masa de las rectas que tienen a `q` en el interior del sector `i`.
> - Diccionario: el vértice de concurrencia de una recta `L` tiene tipo estricto de grado `n − w(L)` (un generador del ideal monomial complementario). Una arista abierta de la recta tropical de `p` tiene grado `n − a_p` (primeras sicigias; los vértices sobre esa recta forman un árbol de `d_p` vértices). Una región acotada tiene grado `n` (el zócalo, después de restar (1,1,1)). Son los tres términos del numerador de `H_N`.
> - Si `N` tiene un arreglo así, el mismo arreglo sirve para todo vector de pesos: es un tipo universal. El autor de la nota tropical probó 1.900 arreglos genuinos con 25 vectores de pesos cada uno: sin fallas. No hay prueba.
> - El plano de Fano no tiene tipo universal (Proposición 4.2). Entonces el caso general necesita pseudorrectas tropicales, donde las copias de un punto pueden no coincidir. Son subdivisiones mixtas no regulares de `nΔ_2` (Ardila–Develin, Horn).
> - Bibliografía para contrastar: Dochtermann, Joswig y Sanyal (resoluciones celulares de arreglos tropicales); Ardila y Billey (triángulos "spread out"); Cook y Nagel (regiones triangulares con huecos y álgebras monomiales de nivel en tres variables); Oh (matroides cotransversales por subdivisiones mixtas); Merino (matroides cográficas por funciones de estacionamiento); Holtz y Ron, Ardila y Postnikov (álgebras zonotopales: para `N` representable, el ideal de potencias central generado por `ℓ_L^(n − w(L))` tiene la función de Hilbert `h(M)`; el paso abierto es un ideal monomial con la misma función de Hilbert y con ideal de orden puro).
>
> Solo sistemas de IA escribieron y revisaron este material. Ningún humano lo verificó.

> **Actualización del 28 de noviembre de 2026.**
> La Conjetura D está resuelta. El Teorema B demuestra que el Algoritmo D original siempre termina. La revisión por IA lo da por probado, salvo detalles de redacción ([revisión](revision/continuacion/teoremaB/INFORME.md)).
> El dual simple está completo. El Teorema A afirma que toda matroide de corrango 3 con dual simple tiene h-vector O-sucesión pura ([demostración](continuacion-2026-11-27/informe.md) · [revisión](revision/continuacion/teoremaA/INFORME.md)).
> Queda abierto el caso ponderado (duales con clases paralelas). Equivale a completar el corrango 3. Las conjeturas A_L y V_L tienen datos y no tienen demostración ([propuesta](avances-2026-11-28/estrategia/PROPUESTA.md)).
> Intentos fallidos nuevos: [límites del dual simple](continuacion-2026-11-27/intentos-y-limites.md) · [intentos ponderados](continuacion-ponderada/INTENTOS.md) · [punto pesado](avances-2026-11-28/un-punto-pesado/INTENTOS.md) · [pesos uno y dos](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md) · [estrategia](avances-2026-11-28/estrategia/PROPUESTA.md).
> Problemas abiertos vigentes (avances posteriores del 28 de noviembre):
> Conjetura `A` ([RESULTADO.md](RESULTADO.md), sección 8) · `A_L` y `V_L` ([propuesta](avances-2026-11-28/estrategia/PROPUESTA.md)) · conjetura de la pared, un punto pesado ([nota](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md)) · conjetura T3, rectas de hasta 3 puntos, regla R1 con primer centro libre ([nota](avances-2026-11-28/rectas-de-tres/RESULTADO.md), [segunda nota](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md)) · conjeturas M↑ y G0, pesos uno y dos ([nota](avances-2026-11-28/dprima-grueso/RESULTADO.md); el ataque de [m-arriba](avances-2026-11-28/m-arriba/RESULTADO.md) afirma dos familias, revisión pendiente) · conjetura P↑, unidades en una recta ([m-arriba](avances-2026-11-28/m-arriba/RESULTADO.md)).
> Refutadas el 28 de noviembre: conjetura T3a, regla Pa ([contraejemplo de 9 puntos](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), revisión pendiente) y conjetura 10.4, regla M ([contraejemplos de 9 puntos](avances-2026-11-28/dprima-grueso/RESULTADO.md), [revisión por IA](revision/continuacion/dprima-grueso/INFORME.md)). No las uses como objetivo.
> Estado de revisión de cada resultado nuevo: `RESULTADO.md`, sección 15.5, y README, "Later additions".
> Intentos fallidos nuevos, en el `INTENTOS.md` de cada carpeta nueva: [un punto pesado, segunda nota](avances-2026-11-28/un-punto-pesado-2/INTENTOS.md) · [rectas de tres puntos](avances-2026-11-28/rectas-de-tres/INTENTOS.md) · [rectas de tres puntos, segunda nota](avances-2026-11-28/rectas-de-tres-2/INTENTOS.md) · [D′ grueso](avances-2026-11-28/dprima-grueso/INTENTOS.md) · [ataque a M↑](avances-2026-11-28/m-arriba/INTENTOS.md). La nota de [pesos uno y dos](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md) también tiene un `INTENTOS.md`.
> La nota de [pesos casi iguales](avances-2026-11-28/casi-iguales/RESULTADO.md) no tiene `INTENTOS.md`. No halló ninguna falla de `A_L`.
> Solo sistemas de IA escribieron y revisaron este material. Ningún humano lo verificó.
> El texto siguiente es el anexo del 27 de noviembre. Sus secciones sobre la Conjetura D y el dual simple abierto quedan desactualizadas.

> Actualización del 28 de noviembre. B falla sobre diez puntos. [Demostración y controles](continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md)


> La continuación presenta una prueba de D y cubre varias familias ponderadas. Las clases paralelas arbitrarias siguen abiertas. [Demostraciones y controles](continuacion-2026-11-27/LEEME.md).

Nota de cierre (27 de noviembre de 2026). La revisión de D §9 terminó después de escribir este anexo. Un segundo agente revisor no halló errores. Donde este anexo marca D §9, los Teoremas A*, B* y E o el Corolario 15 como "sin revisar", leé "revisado por un agente, sin revisión humana".

Fecha: 27 de noviembre de 2026. Carpeta: STANLEY.
Tema: conjetura de Stanley (h-vector de matroide = O-sucesión pura) en corrango 3.
Este anexo sirve a un matemático que llega de afuera.
Cada afirmación importante cita su archivo y su sección.
Las rutas son relativas a STANLEY.

Fuentes:

- `RESULTADO.md`: informe formal. Lo cito como R §n.
- `ALGORITMO_D.md`: pruebas del Algoritmo D. Lo cito como D §n.
- `NOTAS_INVESTIGACION.md`: bitácora cruda. La cito como N §n.
- `revision/`, `agente_prueba/`, `logs/`: código y registros.

## 0. Convenciones mínimas

- `N = M*` es una matroide de rango 3. `M` tiene corrango 3.
- Un punto de `N` es una clase paralela. Su tamaño es el peso del punto.
- Con dual simple, `N` es un espacio lineal de `n` puntos.
- `L_0` es una recta mayor. `K = |L_0|`. `k = n − K`.
- Para `L ≠ L_0`: `m_L = |L| − 1`. Ojo: `m_L` no es `|L|`.
- `J = max m_L − 1`. La recta más larga distinta de `L_0` tiene `J + 2` puntos.
- `β_j` = cantidad de rectas `L ≠ L_0` con `m_L ≥ j + 1`. `b = β_0`.
- `R_j = Σ_L (m_L − j)^+ = β_j + … + β_J`.
- Tablero: `K` filas de largo `k` y una fila de cada largo `k − 1, …, 1` (R §11, Corolario 9).
- "Termina bien": definición en D §2. Restos estrictos y filas encontradas en el paso 4.

Definiciones completas: R §2 (pilas), R §11 (pilas virtuales, cadenas), D §1 y §2.

## 1. Estado exacto

### 1.1 Niveles de control

Uso cuatro niveles. Ningún humano revisó nada. Ningún nivel incluye revisión humana.

- **P**: prueba escrita sin computadora, por una instancia de IA.
- **PC**: prueba asistida por computadora. Depende de la corrección de un programa.
- **R**: un agente revisor (otra instancia de IA) la releyó y la recalculó con código propio.
- **SR**: sin revisar. Solo la leyó su autor o el coordinador.

El `README.md` lo dice así: "No human has verified any proof".

### 1.2 Resultados

| Resultado | Dónde | Control |
|---|---|---|
| Teoremas 1 y 1′ (pila anidada ⟹ O-sucesión pura), Lemas 1–5 | R §3–§6 | P + R |
| Teorema 2 (rango 3, a lo sumo 9 clases paralelas, pesos arbitrarios) | R §7 | PC + R |
| Corolarios 1 y 2 (hasta 10 elementos) | R §7 | PC + R |
| Teoremas 3, 4, 5, 6 (familias infinitas) | R §9 | P + R |
| Teorema 7 (todo corrango, dual de pavimentación con hiperplanos chicos) | R §10 | P + PC (Lema 9) + R |
| Lemas 10–12, Teoremas 8 y 9, Corolarios 8 y 9 | R §11 | P + R |
| Teorema 10, Corolario 10 (Algoritmo G, `n ≤ 29`) | R §11 | PC + R |
| Proposición D, Hecho O, Lemas 1–7, Teoremas A, A′, B, C, Corolarios B1, C1–C3 | D §2–§5 | P + R |
| Lema SK, Proposición S2, Teorema A*, Teorema B*, Lema F4, Teorema E, Corolario F | D §9 | P, SR |
| Teorema 11 (= A*), Teorema 12 (= B*), Teorema 14 (= E) | R §12 | P, SR |
| Teorema 13 (= C) | R §12 | P + R |
| Corolario 15, puntos 1, 2 y 3 | R §12 | depende de D §9: SR |
| Corolario 15, puntos 4, 5 y 6 | R §12 | depende de D §5: R |
| Caso `K = 8` completo | este anexo, §1.3 | PC, SR |

Detalles de control:

- El Teorema 2 depende de `revision/domlabel.cpp` (R §7, "Supuestos de confianza").
- El método z3 cubrió solo 192 de las 383 matroides de 9 puntos (R §7, nota de 9 puntos).
- El Corolario 2 depende además de `nested.py` y `nested_check.py` (R §7).
- El Teorema 10 verifica `Γ` completo solo con `n ≤ 25` (R §11, Teorema 10).
- Con `26 ≤ n ≤ 29` el script verifica solo (E1), (E2) y (E3).
- El revisor de D §1–§5 no halló errores (D §6, "Revisión independiente").
- D §9 es posterior a esa revisión (D §9, primera línea).
- Un segundo agente revisor leyó D §9 y escribió un motor propio (`revision/seccion9/`). No halló errores ni huecos.
- Señaló cuatro detalles de redacción. Ya están corregidos.
- Sin D §9 queda la versión revisada más débil: Teorema B, `n ≥ 2K² − 9K + 10` (D §5).

Registros del revisor de D §9:

- `revision/seccion9/log_exh_*.txt`: datos con área en `(100, 140]`. Cero contraejemplos a A*. Cero fallas de lema.
- `revision/seccion9/log_borde*.txt`: 600.000 datos cerca de los bordes de (S2) y (S1*). Cero contraejemplos.
- `revision/seccion9/log_esp*.txt`: espacios lineales reales. El informe final del revisor cuenta 405.861 espacios. 754 no cumplen (S1*).
- En esos 754 el Algoritmo D termina bien.

### 1.3 Corrida `K = 8` con `30 ≤ n ≤ 33`

El registro `logs/virtual_d_k8_30_33.log` está completo y sin fallas.

| `n` | Multiconjuntos admisibles | Fallas del Algoritmo D |
|---|---|---|
| 30 | 5.126.696 | 0 |
| 31 | 8.105.389 | 0 |
| 32 | 12.380.749 | 0 |
| 33 | 18.692.290 | 0 |
| Total | 44.305.124 | 0 |

- Comando: `python3 virtual_d.py kpar 8 30 33 6`.
- El modo `kpar` chequea (E1), (E2) y (E3). No arma `Γ` (código de `virtual_d.py`, modo `k`).
- Cuenta: `K = 8` da `J ≤ 6`. El Teorema E cubre `J ≤ 4`.
- El Teorema B* cubre `n ≥ 34` (D §9). El Teorema 10 cubre `n ≤ 29`.
- Con esta corrida queda cubierto `K ≤ 8` (PC, SR).
- `RESULTADO.md` (Corolario 15) y `ALGORITMO_D.md` (Corolario F) ya lo dicen.

## 2. Problemas abiertos, ordenados por valor

### 2.1 Conjetura D

**Enunciado.** El Algoritmo D termina bien en todo espacio lineal de rango 3 (R §12; D §7).
**Implicación.** Implica la Conjetura H. Da Stanley para todo corrango 3 con dual simple.
**Hueco.** Faltan los pares `j < (J − 2)/2` con `R_(j+1) > k` y `β_j < e_j + (J − j)` (D §9).
El hueco pide `J ≥ 5` y `k ≤ (J−1)(J−2) + (J − 1/2)²/6` (R §12).
Es el régimen denso: una segunda recta larga y pocos puntos fuera de `L_0`.
**Evidencia.**

- Todos los admisibles con `n ≤ 21` (D §6).
- `K = 5` con `n ≤ 36` y `K = 6` con `n ≤ 33` (D §6).
- `K = 8` con `30 ≤ n ≤ 33` (§1.3).
- Planos de orden `≤ 30`, 171 diseños, 364 familias reales (D §6).
- 1.500 admisibles al azar hasta 427 puntos (D §6, `estres.py`).
- 669 espacios lineales sin (S1*) del revisor de D §9 (§1.2).

**Atención.** (S1*) no es necesaria (D §9, "Qué queda abierto").
Ejemplo: 6 rectas de `K ≥ 9` puntos en posición general, con 15 cruces.

### 2.2 Conjetura H

**Enunciado.** Para todo espacio lineal y toda recta mayor `L_0` existen enteros `M_c(s)` con (a)–(e) del Teorema 9 (R §11).
**Implicación.** Stanley para todo corrango 3 con dual simple.
**Evidencia.** Programación entera en todo admisible con `n ≤ 21` (`logs/virtual_enum_17_21.log`).
También en 2.500 admisibles al azar hasta 25 puntos (R §11, `virtual_dc.py`).
También en las 4 distribuciones reales donde falla el Algoritmo G (`logs/virtual_fallas.log`).
**Forma equivalente.** Patrón de Gelfand–Tsetlin con sumas diagonales `R_j` y cota de capacidad (R §11; N §13.1).

### 2.3 Hecho (α)

**Enunciado.** Cada nivel que sale tiene resto menor que su propia fila ofrecida (D §7).
En símbolos: `Σ_(s≤t) g_j(s) ≤ β_j` si los niveles `j` y `j+1` salen en la ronda `t`.
**Evidencia.** Admisibles con `10 ≤ n ≤ 18`, 4.000 al azar, 364 familias (`agente_prueba/rutaalfa.py`).
**Implicación.** Una prueba de (α) en el hueco de §2.1 cerraría la Conjetura D.

### 2.4 Rango finito pendiente

- Tras §1.3 queda `K ≥ 9`, `n ≥ 30` y `6n < 7K² − 41K + 79`.
- Para `K = 9` son `30 ≤ n ≤ 46`.
- R §12 y D §9 dicen lo mismo, con `J ≥ 5`.

### 2.5 Pesos: dual no simple

- Las secciones R §11 y R §12 valen solo con pesos unitarios (R §11, "Límites").
- Con clases paralelas hay solo resultados parciales: Teoremas 2 y 3, y la escala (R §9).
- Idea sin desarrollar: filas de grosor `a_s` y condición `G(s,c) − G(s+1,c) ∈ [0, a_(s+1)]` (N §13.5, N §15).
- Con filas finas la idea falla: ver §3.11.

### 2.6 Corrango 3 completo

- Une §2.1 (o §2.2) con §2.5. No está probado (R §1; `README.md`).
- Pregunta abierta: ¿existe un espacio lineal sin pila, simple ni en tres direcciones? (N §6, P4).

### 2.7 Conjeturas A, B y C

Enunciados en R §8. Cada una implica Stanley en corrango 3.

- **A.** Toda matroide de rango 3 sin lazos admite una pila anidada.
- **B.** Todo espacio lineal y todo orden de puntos admiten un tipo anidado por dominancia.
- **C.** Todo orden de borrado admite una pila en tres direcciones.

Evidencia (R §8, `logs/evidencia/`):

- A: 14.000 espacios al azar con pesos, hasta 12 puntos; PG(2,3), PG(2,5), AG(2,5).
- B: probada hasta 9 puntos por el método 1 (R §7). 1.500 órdenes al azar más.
- C: 4.000 órdenes hasta 14 puntos. En 480 la pila simple no existe.

### 2.8 Conjetura S

**Enunciado.** Con pesos unitarios existe una pila anidada con clases de mayor a menor (R §9).
**Evidencia.** 383 matroides de 9 puntos, 5.249 de 10 puntos, 77 de 81 espacios grandes.
Los otros 4 agotaron el límite de búsqueda.

### 2.9 Conjeturas parciales con pesos

- P1: rectas de hasta 3 puntos, "primer centro libre, después el más pesado" (R §9; N §6).
- Evidencia: 11.000 casos, STS de 13 y 15 puntos.
- Hay un contraejemplo informado y no confirmado: ver §3.9.
- Rectas de hasta 5 puntos con la regla del Teorema 6: falla en diseños densos (R §9).

### 2.10 Teorema 7 con `c ≥ 13` y `n < 2c³`

**Actualización del 25 de diciembre.** La [cota por vecinos](avances-2026-12-07/dos-pesos-mixtos/COTA_POR_VECINOS.md) cubre el intervalo pendiente a mano.
La [revisión independiente por IA](avances-2026-12-07/dos-pesos-mixtos/REVISION_COTA_POR_VECINOS.md) verificó la prueba candidata.
Se conserva el estado anterior.

- Queda fuera del Corolario 7 (R §10).
- El revisor verificó un esquema para `13 ≤ c ≤ 120`. No está escrito ni revisado (R §10).

## 3. Lo que se probó y no salió

Formato: idea, falla, reproducción, lección.
Corré todo desde STANLEY.

### 3.1 Algoritmo G (regla voraz descendente)

- **Idea.** Recorrer filas de mayor a menor. Dar cada fila al nivel con mayor necesidad (R §11).
- **Falla.** Primer espacio real: PG(2,11) restringido a 4 rectas concurrentes, 45 puntos.
- `K = 12`, `k = 33`, `R = (272, 148, 24, 21, 18, 15, 12, 9, 6, 3)` (R §11).
- El nivel 3 toma 23 de 24. El nivel 4 toma 20 de 21.
- Los dos restos 1 caen en la misma cadena. (E1) obliga tope 0.
- Otros: 5 rectas de un plano de orden 13, 60 puntos; un admisible de 34 puntos no real.
- El revisor halló 2.587 fallas en 1.448.371 espacios, todas con 45 puntos o más (N §16).
- En los 4 casos reales el Teorema 9 tiene solución entera (`logs/virtual_fallas.log`).
- **Reproducí.** `python3 contraejemplo_G.py`. Salida: G no termina bien; solución entera verificada.
- Versión del revisor: `PYTHONPATH=. python3 revision/seccion11/contraejemplo.py`.
- **Lección.** La holgura no era el problema: ese caso tiene holgura 124 y 44 filas.
- El defecto es el orden estricto (E1). El Algoritmo D lo evita por diseño (D §7).
- La conjetura G fue enunciada como verdadera y era falsa (N §14.4, N §16).

### 3.2 Regla voraz ascendente

- **Idea.** Filas de la más corta a la más larga, por rondas, niveles de arriba a abajo (N §14.4).
- **Falla.** Planos de orden 4 o más (R §11, "Límites").
- Confirmé fallas en admisibles: 9 de 278 con `n = 11`, 5 de 552 con `n = 12`.
- Motivo informado por el script: "faltan filas".
- **Reproducí.** `python3 virtual_rrup.py 4 12`.
- **Lección.** La primera ronda es la escalera pura de `L_0` (N §14.4).
- No hay análisis escrito de la causa.

### 3.3 Transiciones unitarias

Hay dos versiones.

- **Pilas reales.** Cada etapa reduce una sola clase en 1 (`unittrans.py`).
- Falla: no existe en 6 de las 5.249 matroides de 10 puntos (R §9, "Reglas descartadas").
- Reproducí: `python3 unittrans.py 10 10`. No la corrí: puede tardar.
- **Problema U virtual.** Arreglo `N[s][c]` decreciente, sumas de filas y columnas fijas (N §13.1).
- Falla con algún `f`. Ejemplo: `[5,5,3,3,3]` con `f = 5` (N §13.1).
- Con `f = 2` falla en 1 de 55 distribuciones de 9 puntos. Lo confirmé.
- Reproducí: `python3 virtual_u.py catalogo 9`.
- **Lección.** Un solo ladrillo por paso es demasiado rígido. El Modelo C desprende varios (R §11, Lema 11).

### 3.4 Fórmula explícita "steepest" (empinada con un hueco)

- **Idea.** Fórmula cerrada `G(s,c) = (u_c + 1 − s)^+ − [s ≤ r_c]` (docstring de `virtual_steep.py`).
- `u_c` es la menor raíz triangular de `Σ_L C(|L| − c, 2)`. `r_c` es el hueco.
- **Falla.** Vale en las 28 y 55 distribuciones de 8 y 9 puntos.
- Falla en 1 de 105 distribuciones de 10 puntos: rectas `[4,4,4,4]`.
- Motivo: la fila 1 no es partición, `N = [6, 1, 2, 0]`. Lo confirmé.
- **Reproducí.** `python3 virtual_steep.py`.
- **Lección (interpretación de este anexo).** La fórmula fija cada nivel por separado.
- La partición de cada fila pide compatibilidad entre niveles.

### 3.5 Invariante abstracto por niveles

- **Idea.** Un invariante `I` (exceso convexo, presupuesto convexo, caja por nivel) que se pueda completar siempre (docstring de `virtual_inv.py`).
- **Falla.** De 865 estados con `I`, 142 no se completan. Lo confirmé.
- Ejemplo mínimo: `W = 6`, `m = 4`, `g = (3,)`, `rr = (6,)`.
- **Reproducí.** `python3 virtual_inv.py 8 2`.
- **Lección (interpretación de este anexo).** La caja por nivel no basta como invariante.

### 3.6 Integralidad de los politopos

- **Idea.** Probar factibilidad real y redondear. Los problemas U y SA son lineales (N §13.4).
- El promedio de las pilas reales es una solución fraccionaria de U, SA y C (N §13.4).
- **Falla.** Los politopos no son enteros en general (N §13.4; R §11).
- U con márgenes arbitrarios: 36 ambas, 17 solo real, 7 ninguna, en 60 pruebas. Lo confirmé.
- SA con márgenes arbitrarios: 18 ambas, 4 solo real, 38 ninguna. Lo confirmé.
- Con presupuestos de rectas, SA casi no tiene brecha (N §13.4).
- **Reproducí.** `python3 virtual_lp.py 60 1` y `python3 virtual_gap.py 60 1`. Piden SciPy.
- **Lección.** La solución fraccionaria no da por sí sola un entero (R §11).

### 3.7 Reglas de dominancia

- **Idea.** Un tipo de pila anidado por dominancia sirve para todo peso compatible (R §5).
- **Falla 1.** "Borrar siempre el más pesado": falla desde 5 puntos (R §9).
- **Falla 2.** "Primer centro libre, después el más pesado": falla desde 7 puntos.
- Confirmé: con `m = 5`, 61 de 1.200 pares sin pila (V1) y 0 (V2).
- Con `m = 7`, 1.078 (V1) y 63 (V2) de 6.900.
- **Falla 3.** Recta final por los dos más livianos: falla en 8 puntos (R §9).
- El caso: dos rectas de 4 puntos por el punto más pesado.
- **Reproducí.** `python3 domheavy.py 5 300 1`. `python3 domheavy.py 7 300 1` tarda unos 3 minutos.
- Para la falla 3: `python3 domline4.py 8 <muestras> <semilla>`. No la corrí.
- **Lección.** Ningún orden de borrado fijo por peso alcanza en las muestras.
- R §8 sugiere otra vía: con tres direcciones, cualquier orden de borrado serviría.

### 3.8 Reglas de centro descartadas

Todas con pila real, no virtual. Fuentes: R §8, R §9, N §5.

- Más de 20 reglas estáticas con pesos (`rules.py`, `greedy.py`, `ruletest.py`).
- "Borrar el punto de área máxima": sirve con pesos iguales, falla con pesos distintos (R §8).
- Perfil lexicográfico mínimo y clases ordenadas: vale hasta 10 puntos, falla en PG(2,5) y en 25 puntos (`lexbig.py`, `lexlemma.py`).
- Voraz con un paso de anticipación: falla en 58 de 152 espacios grandes (`alivegreedy.py`).
- "Siempre el más pesado" con rectas de 3 puntos: falla en Fano, 8 de 1.500 pesos (R §9).
- Regla del Teorema 6 con rectas de 5 puntos: falla en PG(2,4), AG(2,5), S(2,5,41), S(2,5,61).
- La misma regla con rectas de 6 puntos: falla en 129 de 300 (R §9).
- Su comando sería `python3 seqsearch.py minN3 6 300 <semilla>`. No consta en los documentos.
- Órdenes canónicos de clases con pesos y rectas de 3 puntos: fallan entre 2 % y 35 % (`canon3*.py`, `ends3.py`).
- Extensión hacia adelante: un orden previo no siempre se extiende (N §5).
- **Lección.** El caso intermedio exige coincidencias aritméticas entre centros seguidos (R §9, "El obstáculo central").
- **Lección.** Esto motivó las pilas virtuales: sin geometría, solo tamaños (R §11).

### 3.9 Dos planos de Fano disjuntos

- **Informe.** Un agente de pesos dio un contraejemplo de 14 puntos (N §14.5).
- Son dos planos de Fano con pesos escalados. Refuta "primer centro libre, después el más pesado".
- **Estado.** No confirmado. Su carpeta de trabajo no está en STANLEY.
- Los pesos exactos no figuran en ningún archivo.
- Probé 85.904 pesos `w` y `c·w` sobre dos Fano disjuntos con `heavyfirst.feasible_seq`. No hallé fallas.
- R §9 sigue citando la evidencia de 11.000 casos sin mencionar el contraejemplo.
- **Lección.** Pedí siempre los datos exactos de un contraejemplo. Guardalos en un archivo.

### 3.10 Empaquetado disjunto de conos

- **Idea.** Extender el Teorema 7 con conos disjuntos (N §8, N §11).
- **Falla.** Triángulos disjuntos: densidad a lo sumo 2/3 en espacios densos (N §5).
- PG(2,8) necesita ocupar el 80 % (N §8).
- Rectas de 9 puntos: la densidad 28/37 no alcanza (N §8).
- **Lección.** En diseños densos hacen falta conos superpuestos, como en la pila de Singer.

### 3.11 Pila virtual con pesos y filas finas

- **Idea.** Filas de grosor 1 con pesos arbitrarios (N §15).
- **Falla.** Pide `B_c = #{rectas de peso > c} − Σ_{a_p > c} (d_p − 1) − [f > c] ≥ 0`.
- Eso falla con 4 puntos pesados en posición general (N §15).
- **Reproducí.** No hay script identificado.
- **Lección.** Con pesos hacen falta filas gruesas.

### 3.12 Modelo C sin condición diagonal

- **Falla.** Con `K ≤ 7`, `k ≤ 8` y hasta 4 rectas grandes: 7 fallas en 1.189 casos (N §13.2).
- Las 7 violan la condición diagonal y tienen `k` chico. No vienen de espacios reales.
- El mínimo `k` coincide con la cota de área salvo en `[7,7,7]` con `K = 8` (N §13.2).
- **Reproducí.** `virtual_fail.py` y `virtual_kmin.py` (leé el docstring). Piden SciPy.
- **Lección.** El área sola no alcanza. La condición diagonal del Lema 12 entra en serio.

### 3.13 Cotas gruesas dentro de las pruebas

- El Teorema A cobra `z_t ≤ J − j − 1` a cada par (D §4).
- Esa cota es gruesa (D §7). El Teorema A* la mejora con `S_j(t)` y `N_t` (D §9).
- El Lema 9 con (L8) sola dejaba casos sin residuo con `r ≤ 7` (R §10).
- Las cotas duales (D1) y (D2) del revisor los eliminaron (`copaving_counts.py`, `copaving_dual.py`).

## 4. Ideas sin desarrollar

### 4.1 De las notas

- Inducción en rectas con incrementos unitarios de etiquetas (N §13.5).
- Argumento de intercambio entre filas; estructura de Gelfand–Tsetlin (N §13.5).
- Regla robusta: servir un nivel cuando la fila mide su necesidad (N §16).
- Emparejar niveles pendientes con filas por la condición de Hall (N §16).
- (F4) en el hueco: `R_(j+1) − k ≤ Σ_(i>j) (β_i − i − 1)^+ − Σ_(i≤j) min(i+1, β_i)` (D §7).
- Teorema 7 con hiperplanos de hasta `c + 2` puntos: ápices de Sidon (N §11, pasos 1 y 2).
- Caso con racimos: `N` no de pavimentación (N §11, paso 3).
- Extender el Teorema 2 a 10 clases: 90 a 100 horas de núcleo (R §8).
- Rectas de hasta 3 puntos, una transición: siempre hay órdenes compatibles (N §4). No está escrito.

### 4.2 Del coordinador (sin desarrollar, sin revisar)

Estas ideas no están en ningún otro archivo.

**(i) Hueco único.** Queda un solo hueco para la Conjetura D.
Son los pares `j < (J − 2)/2` con `R_(j+1) > k` y `β_j < e_j + (J − j)`.
La condición (S1*) no es necesaria.

**(ii) Condición de Hall para las salidas.** Suponé `f_(q+1)` libre y restos decrecientes.
Alcanza, para cada `i ≥ 1`: `|f_(q+1)| − ρ_(q+i+1) ≥ i + X_i`.
`X_i` = filas reservadas con largo en `[ρ_(q+i+1), |f_(q+1)|)`.
Vale `|f_(q+1)| − ρ_(q+i+1) ≥ 1 + Σ_(e=q+1..q+i) Δ_e(t)`.
Entonces alcanza: `Σ_(e=q+1..q+i) (Δ_e(t) − 1) + 1 ≥ X_i`.
Pide solo `Δ ≥ 1` por par y un excedente total. Es más débil que (S1*).

**(iii) Contabilidad compartida.** El frente de consumo salta cada fila reservada en una sola posición.
La posición está entre `f_i` y `f_(i+1)` de una ronda, o entre dos rondas.
Entonces `Σ_j |S_j(t)| ≤ z_t`. La prueba actual cobra `z_t` entero a cada par.

**(iv) Variante D′.** En rondas de escalera, dá etiquetas con diferencia exacta 1.
Etiqueta del nivel `i` = `min(|f_i|, etiqueta del nivel i+1 más 1)`.
Entonces `Δ_j(t) = β_j − c_j(t)` exacto, sin filas reservadas.
Costo: desperdicio extra de orden `J` por fila reservada saltada.
El total es de orden `J²`. No está probada ni simulada.

**(v) Cota de rectas candidata.** `b ≥ (K − 1)(J + 1) + 1`.
Sea `L_1 ≠ L_0` con `J + 2` puntos. Tiene al menos `J + 1` puntos fuera de `L_0`.
Sea `x` un punto de `L_0` fuera de `L_1`.
Los puntos de `L_1` fuera de `L_0` están en rectas distintas por `x`.
Hay al menos `K − 1` puntos `x`. Sumá 1 por `L_1`.
Hay que verificarla. Podría pagar el desperdicio de D′.
Control aritmético de este anexo: vale en PG(2,q) y en el espacio de 45 puntos.

**(vi) Caso `J = 5`.** Con el Lema F4 queda un solo caso del par `j = 1`.
Es `β_1 = β_2 = 4` con `R_2 = k + 1`.
A mano, el Algoritmo D termina bien ahí.
Ronda 1: los niveles 1 y 2 son regulares. Los demás salen con restos exactos.
Ronda 2: salen los niveles 1 y 2 con restos 5 y 1.
Sugiere extender el Teorema E a `J = 5` y buscar una inducción.

**(vii) Observación del autor del algoritmo.** Datos al azar con (F1) y (F3).
El Algoritmo D falló solo con (F2) y (F4) falsas a la vez (D §7).
Fueron 192 fallas en 16.332 casos (D §7, `agente_prueba/fallasD.py`).
Conjetura más fuerte: termina bien con (F1), (F3) y una de las dos.

**(viii) Corrida `K = 8`.** Ya terminó sin fallas (§1.3). Da el caso `K ≤ 8`.
`K = 9` pide `30 ≤ n ≤ 46`. Son demasiados casos para fuerza bruta en Python.
Conviene filtrar con el Teorema A* y enumerar solo `J ≥ 5`.

**(ix) Otra recta base.** Explorá un parámetro `f < K`.
Ver el parámetro `f` de las pilas virtuales (N §12, N §13.1; R §11).

## 5. Mapa del código

### 5.1 Dependencias

| Grupo | Pide |
|---|---|
| `virtual_d.py` (modos `k` y `kpar`), `virtual_d_hip.py`, `virtual_labels.py`, `virtual_inv.py`, `agente_prueba/*.py` | Python 3.9 o más |
| `virtual_c.py`, `virtual_u.py`, `virtual_sa.py`, `virtual_lp.py`, `virtual_gap*.py`, `virtual_first.py`, `virtual_area.py`, `virtual_dc.py`, `virtual_fallas.py`, `contraejemplo_G.py`, `revision/seccion11/rev.py`, `revision/seccion11/tests.py` | NumPy y SciPy (HiGHS) |
| Scripts que arman filas: `virtual_d.py` (modos `completo` y `casos`), `virtual_greedy.py`, `virtual_enum.py`, `virtual_rrup.py`, `virtual_steep.py`, `virtual_check.py` (modo de prueba) | NumPy y SciPy: importan `virtual_c.py`, `virtual_u.py` o `virtual_sa.py` |
| `cegar.py`, `cegar_all.py`, `verify_cert.py` | ejecutable `z3` en el PATH (lo llaman con `z3 -in`) |
| `revision/domlabel.cpp` | compilador C++17 |

### 5.2 Verificadores independientes

- `virtual_check.py`: verifica una pila virtual. Ideal de orden, pureza, función de Hilbert (R §13).
- `virtual_labels.check_labels`: chequea (E1), (E2), (E3) con código separado del algoritmo (R §11).
- `nested_check.py`: verifica pilas reales contra el h-vector (R §13).
- `verify_cert.py`: relee los certificados de z3 con código propio (R §7).
- `revision/prueba_sin_z3.py`: prueba del revisor hasta 8 puntos, sin z3 (R §7).
- `revision/algoritmo_D/`: reimplementación de D del revisor (D §6).
- `revision/seccion9/motor.py`: motor instrumentado del revisor de D §9. Chequea Hechos 1 y 2, Pasos 1 y 2.

### 5.3 Algoritmos

- `virtual_d.py`: Algoritmo D del coordinador. Modos `completo`, `k`, `kpar`, `casos` (docstring).
- `agente_prueba/algoD.py`: Algoritmo D del autor. Coincide con `virtual_d.py` hasta `n = 20` (R §12).
- `agente_prueba/teoremaA.py`: corre D con `assert` en cada lema (D §6).
- `virtual_greedy.py`: Algoritmo G con verificación completa (R §11).
- `virtual_c.py`, `virtual_enum.py`: Modelo C por programación entera (R §11).

### 5.4 Datos de prueba

**Multiconjuntos admisibles** (Lema 12, R §11):

- `virtual_d.gen(n, K)`: genera las listas admisibles sin guardarlas. Incluye la lista vacía.
- `virtual_enum.candidates(n, K)`: el mismo generador para el Modelo C.
- La lista contiene tamaños `|L|` de las rectas grandes, sin `L_0`. No contiene `m_L`.
- Llamá `algo_d(K, k, big)` con esa lista. Devuelve cadenas o `None`.

**Datos sin admisibilidad** (solo (F1) y (F3)):

- `virtual_d_hip.py azar <semilla> <casos>`, `agente_prueba/adversario.py`, `agente_prueba/fallasD.py`.

**Espacios lineales reales:**

- `pgplanes.py`: `pg2(q)`, `ag2(q)`, `restrict(m, lines, keep)`.
- `forced.random_linear_space(m, rng, tries, maxsize)`: espacio al azar.
- `teo_pesos.py`: `difference_family`, `translates` (espacios cíclicos).
- `catalog3.py`: `load_catalog(m)`, `all_lines`. Catálogo hasta 10 puntos.
- `revision/seccion9/prueba_espacios.py`: familias de PG(2,q), rectas en posición general, espacios abstractos.
- `agente_prueba/familias.py`: 364 juegos de parámetros reales.

### 5.5 Comandos rápidos

Corré desde STANLEY:

```bash
python3 virtual_d.py casos
```

```bash
python3 virtual_d.py completo 4 14
```

```bash
python3 virtual_d_hip.py azar 1 20000
```

```bash
python3 contraejemplo_G.py
```

La lista completa está en R §13.

## 6. Trampas y lecciones

### 6.1 Errores cometidos y cómo se detectaron

- **Conjetura G falsa.** Se enunció como "resultado más fuerte" (N §14).
- El revisor de R §11 la refutó con espacios reales de 45 y 60 puntos (N §16).
- Los 38 millones de admisibles no la refutaban: todos tienen `n ≤ 29`.
- Lección: la enumeración exhaustiva chica no prueba nada en el régimen denso.
- **Reparos de revisores.** R §7: 13 reparos. R §9: 12. R §10: 10. R §11: 9. Todos corregidos.

### 6.2 Choques de nombres

- "Teorema D", "Teorema E" y "Teorema R" de N §14.5 son de agentes. No están revisados.
- Ninguno está en STANLEY. Sus carpetas de trabajo no se conservaron aquí.
- El "Teorema E" de N §14.5 trata rectas de 3 puntos con pesos.
- El Teorema E de D §9 es otro: `J ≤ 4`. Es el Teorema 14 de R §12.
- "Teorema D" de N §14.5 no es la Conjetura D ni el Algoritmo D.
- R §12 renumera D §9: A* = Teorema 11, B* = 12, C = 13, E = 14.
- `t_j` es vida en D §3 y etiqueta en R §11. `e_j` es nivel en el Lema 4 y cota desde el Lema 7 (D §3).
- El Corolario F de D §9 afirma `K ≤ 7`. El párrafo siguiente y el Corolario 15 de R §12 llegan a `K ≤ 8` con la corrida de §1.3.

### 6.3 Convenciones que confunden

- `m_L = |L| − 1`. `J = max m_L − 1`. Entonces la recta mayor fuera de `L_0` tiene `J + 2` puntos.
- `k = n − K` es la cantidad de puntos fuera de `L_0`. No es `K`.
- El código recibe tamaños `|L|`, no `m_L`.
- `B_c` (R §11, pila virtual) y `𝔹_c` (Teorema 9) son distintos. `𝔹_c = B_c + B_(c+1) + …`.
- El nivel 1 usa dos filas por etiqueta. La fila extra es el "nivel 0".
- **Admisible no implica real.** El admisible de 34 puntos donde falla G no es un espacio lineal (R §11).
- (F2) y la cota de Stanton–Kalbfleisch valen en espacios reales, no en admisibles.
- Un resultado sobre admisibles es más fuerte. Un contraejemplo admisible no refuta nada real.

### 6.4 Trampas de ejecución

- `revision/seccion11/contraejemplo.py` y `tests.py` tienen una ruta local rota.
- Correlos con `PYTHONPATH=.` desde STANLEY.
- Varias corridas largas usaron la cola de la Mac (N §7). Fuera de esa máquina, ignorá la cola.
- `RESULTADO.md.bak_antes_seccion11` y `seccion11.md` son versiones viejas. No los cites.

## 7. Próximos pasos concretos (de menor a mayor esfuerzo)

1. Pedí una revisión humana de D §9 y de R §11. Es el paso de mayor valor.
4. Verificá la cota (v) de §4.2. Probala sobre los generadores de `revision/seccion9/prueba_espacios.py`.
5. Instrumentá `revision/seccion9/motor.py` para medir (ii) y (iii) de §4.2.
6. Simulá la variante D′ en una copia de `virtual_d.py`. Medí su desperdicio.
7. Escribí la prueba del caso `J = 5` de §4.2 (vi). Extendé el Teorema E.
8. Corré `K = 9`, `30 ≤ n ≤ 46`, filtrando con el Teorema A* y `J ≥ 5`. Pasá el núcleo a C++.
9. Probá (α) en el hueco (§2.3). Eso cierra la Conjetura D.
10. Desarrollá la pila virtual con filas gruesas para pesos (§2.5).
11. Atacá las Conjeturas A, B, C y S para el caso general.
12. Pedí revisión humana de todo. Empezá por el orden sugerido en `README.md`.
