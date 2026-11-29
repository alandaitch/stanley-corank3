# Ideales iniciales puros de K y J (corrango 3)

Fecha: 29 de noviembre de 2026. Carpeta: `avances-2026-11-29/grobner/`.

## Tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| E1 | Pregunta del coordinador: para toda $N$ existen coordenadas y orden con $\mathrm{in}(K)$ puro. | **falso** (char $\ne 2$) |
| E2 | Teorema 1: $N=U_{3,4}$ con pesos $(1,2,2,2)$ ($n=7$, $h=(1,3,6,7,3)$). En char $\ne2$ ningún cambio lineal y ningún orden monomial dan $\mathrm{in}(K)$ puro. | **probado** (a mano; cómputo concuerda en $\mathbb F_3,\mathbb F_5,\mathbb F_{32003}$) |
| E3 | La misma $N$ en char 2: todo marco sobre $\mathbb F_2$ y $\mathbb F_4$ da $\mathrm{in}(K)$ puro con algún orden. | probado por cómputo exhaustivo |
| E4 | $N=AG(2,3)$, pesos 1 ($n=9$): sobre $\mathbb F_3$ ningún cambio lineal ni orden da puro. | probado por cómputo exhaustivo (234 marcos × 72 clases de orden) |
| E5 | $AG(2,3)$ pesos 1 sobre $\mathbb F_7$, $\mathbb F_9$, $\mathbb F_{13}$, $\mathbb F_{31}$ ($K$ y $J$): ningún marco medido da puro. Sobre $\mathbb F_4$ (char 2): 1.048 de 1.120 marcos dan puro. | evidencia |
| E6 | Variante $J$ (potencias centrales, char 0): $J$ de $U_{3,4}(1,2,2,2)$ es puro en los 4 marcos de puntos. $J$ de la no-Fano (pesos 1) no es puro en 229 marcos × 36 clases de orden; $K$ sí lo es en 28 marcos. | evidencia ($J$ también falla; $K$ y $J$ fallan en $N$ distintas) |
| E7 | $N$ simples sin par puro: $AG(2,3)$, `pg3_m9_r0` (exhaustivo sobre $\mathbb F_3$), `pg5_m9_r0`, `pg5_m10_r0`, `pg7_m10_r0`, Pappus sobre $\mathbb Q$ ($K$ y $J$). Con pesos 1 y $m\le8$ siempre hubo par puro. Con pesos $>1$, 19 de 87 $N$ tienen par puro. | evidencia (probado por cómputo sobre $\mathbb F_3$ en dos casos) |
| E8 | Regla condicional: si $N$ tiene algún par puro, el marco de los tres puntos más pesados da puro con algún orden (degrevlex alcanza con pesos $>1$). | evidencia (26 $N$ con pesos $>1$ y par puro; vacía con pesos 1) |
| E9 | Ninguna regla de marco da puro para toda $N$. | falso como regla universal (sigue de E2) |
| E10 | Item 6: los $\mathrm{in}_{lex}(K)$ puros suelen ser PVE (secciones puras): 2.120 de 2.196. El marco (último punto borrado, recta final) da $\mathrm{in}_{lex}$ puro en 58 de 62 $N$ con par puro; iguala la pila en 22. | evidencia |
| E11 | $\mathrm{deglex}$ y $\mathrm{lex}$ dan el mismo $\mathrm{in}(K)$. | probado ($K$ homogéneo; en grado fijo coinciden) |

## 1. Método

- `grob.py` arma $K=\langle\prod_{p\notin L}\ell_p^{a_p}\rangle$ y $J=\langle \ell_L^{\,n-w(L)}\rangle$.
- Usa todas las rectas de $N$, también las de dos puntos.
- Calcula $K_t$ por grado hasta $n-2$: $K_t=x K_{t-1}+yK_{t-1}+zK_{t-1}+\langle\text{generadores de grado }t\rangle$.
- Escalona cada $K_t$ con reducción por filas exacta.
- Campos: primos con aritmética modular; $\mathbb F_4,\mathbb F_8,\mathbb F_9$ con tablas.
- "Sobre $\mathbb Q$" significa enteros chicos reducidos módulo 32003. Los determinantes son chicos: la matroide no cambia.
- Para un orden, $\mathrm{in}(K)_t$ son las columnas pivote de $K_t$ con las columnas ordenadas.
- Control de sanidad: $\dim S_t-\dim K_t=h_t(M)$ para $t\le n-3$ y $K_{n-2}=S_{n-2}$.
  $h(M)$ sale de `hvec_subsets` (suma sobre bases). El control pasó en todas las mediciones.
- Pureza: todo monomio estándar de grado $<n-3$ tiene un múltiplo estándar $x_i m$.
- Defecto: número de estándar maximales de grado $<n-3$.

Marcos (cambio de coordenadas $v\mapsto B^{-1}v$, el marco $B$ pasa a $x,y,z$):

- P: toda terna independiente de puntos de $N$.
- L: ternas de rectas no concurrentes (hasta 40 al azar). Los vértices pasan a ser los puntos coordenados.
- R: 4 marcos al azar (control).
- Exhaustivo sobre $\mathbb F_q$: toda terna independiente de puntos de $PG(2,q)$.
  Un cambio lineal es un marco por una matriz diagonal y una permutación.
  La diagonal no cambia $\mathrm{in}(K)$. La permutación la cubre el orden. Por eso el barrido cubre todo $GL_3(\mathbb F_q)$.

Órdenes:

- Lote normal: lex y degrevlex en las 6 permutaciones, más 10 órdenes por pesos fijos (22 en total).
- Barridos "todos los órdenes": `todos_los_ordenes(d)`.
  En grado fijo $\le d$ todo orden monomial coincide con un orden por pesos genérico.
  Las clases son los sectores del arreglo de rectas $u\cdot w=0$, $u=e-e'$, en el plano $w\cdot(1,1,1)=0$.
  Hay 36 clases para $d=4$ y 72 para $d=6$. Esto cubre todos los órdenes monomiales.
  Control: en 3 marcos al azar, los 12 ideales de lex y degrevlex aparecen entre los de los sectores (30 ideales distintos).

## 2. El contraejemplo: Teorema 1

$N=U_{3,4}$: puntos $p_1,\dots,p_4$ en posición general. Pesos $a=(1,2,2,2)$. $n=7$, $d=4$.
$M=N^*$ es una matroide de rango 4 con 7 elementos. $h(M)=(1,3,6,7,3)$.
Escribimos $\ell=\ell_1$ y $Q=\langle\ell_2^2,\ell_3^2,\ell_4^2\rangle$.
Generadores: $\ell\,\ell_i^2$ (rectas $\{p_j,p_k\}$, $j,k\ge2$) y $\ell_i^2\ell_j^2$ (rectas $\{p_1,p_k\}$).
Así $K_3=\ell Q$ y $K_4=S_1\ell Q+\langle\ell_i^2\ell_j^2\rangle$.

**Teorema 1.** Sea $\mathrm{char}\,F\ne2$. Para todo cambio lineal y todo orden monomial, $\mathrm{in}(K)$ no es puro.

*Prueba.* Fijamos el orden. Sea $v=\mathrm{LM}(\ell)$ y sean $s,t$ las otras variables.

1. $\mathrm{LM}(\ell f)=v\,\mathrm{LM}(f)$. Entonces $\mathrm{in}(K)_3=v\cdot\mathrm{LM}(Q)$: tres cúbicos divisibles por $v$.
   Los 4 cúbicos sin $v$ son estándar. Exactamente 3 cúbicos con $v$ son estándar.
2. $\mathrm{in}(K)+(v)\subseteq\mathrm{in}(K+(\ell))$. Módulo $\ell$, $K_3$ muere.
   $K_4$ pasa a $K'_4=\langle\bar\ell_2^2\bar\ell_3^2,\bar\ell_2^2\bar\ell_4^2,\bar\ell_3^2\bar\ell_4^2\rangle\subset F[s,t]_4$.
   Luego hay al menos $5-\dim K'_4\ge2$ cuárticos estándar sin $v$.
3. Supongamos $\mathrm{in}(K)$ puro. Hay 3 cuárticos estándar ($h_4=3$).
   Los 3 cúbicos estándar con $v$ sólo los cubre un cuártico con $v$. Por 2, hay uno solo: $u_3$.
   $u_3$ debe tener tres divisores cúbicos distintos con $v$. Entonces $u_3=v^2st$.
   Los otros dos cuárticos estándar no tienen $v$ y cubren $s^3,s^2t,st^2,t^3$.
   Un cuártico binario cubre a lo sumo dos cúbicos consecutivos. Entonces son $s^3t$ y $st^3$.
   Así $\mathrm{in}(K)_3=v\{v^2,s^2,t^2\}$ y $\mathrm{LM}(Q)=\{v^2,s^2,t^2\}$.
   En 2 vale la igualdad: $\mathrm{in}(K')_4=\{s^4,s^2t^2,t^4\}$ y $\dim K'_4=3$.
4. Sea $z$ la variable mínima. $z^2$ es el cuádrico mínimo y está en $\mathrm{LM}(Q)$. Entonces $z^2\in Q$.
   En char $\ne2$, un cuadrado $(\alpha\ell_2+\beta\ell_3+\gamma\ell_4)^2$ está en $Q$ sólo si dos coeficientes son 0.
   Entonces $z$ es proporcional a algún $\ell_i$, $i\ge2$.
5. Caso $z=v$. $v$ es mínima y $\mathrm{LM}(\ell)=v$. Entonces $\ell$ es proporcional a $v$, y $\ell_1\sim\ell_i$. Absurdo.
6. Caso $z=t$ (o $s$). Tomamos $t=\ell_4$. $t^4$ es el cuártico binario mínimo y está en $\mathrm{in}(K')_4$. Entonces $t^4\in K'_4$:
   $t^4=\alpha A^2B^2+\beta A^2t^2+\gamma B^2t^2$, con $A=\bar\ell_2$, $B=\bar\ell_3$.
   $p_1$ no está en ninguna recta $p_ip_j$. Entonces $A,B,t$ son dos a dos independientes.
   Módulo $t$: $\alpha=0$. Queda $t^2=\beta A^2+\gamma B^2$.
   Si $\beta\gamma=0$, $t$ es proporcional a $A$ o a $B$. Si no, $\beta A^2+\gamma B^2=\beta(A-\lambda B)(A+\lambda B)$ con $\lambda\ne0$.
   En char $\ne2$ los factores no son proporcionales. No es un cuadrado. Absurdo. $\square$

Controles por cómputo (todos los marcos de $PG(2,q)$, las 36 clases de orden):

| campo | marcos | marcos con algún orden puro | defecto mínimo |
|---|---:|---:|---:|
| $\mathbb F_2$ | 28 | 28 | 0 |
| $\mathbb F_3$ | 234 | 0 | 1 |
| $\mathbb F_4$ | 1.120 | 1.120 | 0 |
| $\mathbb F_5$ | 3.875 | 0 | 1 |
| $\mathbb F_{32003}$ (4 de puntos + 200 al azar) | 204 | 0 | 1 |

El paso 4 es el único que usa char $\ne2$. En char 2 todo cuadrado está en $Q$ y el cómputo da puro.
Stanley vale para esta $M$ (hay pilas reales). Lo que falla es la ruta por ideales iniciales.

Otras $N$ chicas sin par puro (marcos de puntos, 22 órdenes, sobre $\mathbb F_7$): $U_{3,4}$ con pesos $(1,2,2,3)$, $(1,2,3,3)$, $(1,3,3,3)$.
También el casi-haz de 3 puntos con pesos $(2,2,2,1)$ ($n=7$). Ojo: en un casi-haz el punto suelto es un coloop de $N$ (un lazo de $M$).
Todas las $U_{3,4}$ y casi-haces de 3 con masa $\le6$ tienen par puro (salida parcial de `chicos.py`, completa módulo simetría).

## 3. $N$ simple: $AG(2,3)$

Pesos 1, $n=9$, $h=(1,3,6,10,15,21,16)$. $K$ está generado por 12 sécticos en grado 6.
Puro equivale a: ningún quíntico $m$ tiene $mx,my,mz\in\mathrm{in}(K)_6$.

| campo | marcos | órdenes | marcos con puro | defecto mínimo |
|---|---:|---:|---:|---:|
| $\mathbb F_3$ (exhaustivo) | 234 | 72 | 0 | 3 |
| $\mathbb F_4$ (exhaustivo) | 1.120 | 72 | 1.048 | 0 |
| $\mathbb F_7$ (72 de puntos + 150 al azar) | 222 | 72 | 0 | 4 |
| $\mathbb F_9$ (72 P + 40 L + 4 R) | 116 | 22 | 0 | – |
| $\mathbb F_{13}$ (72 de puntos + 150 al azar) | 222 | 72 | 0 | 4 |
| $\mathbb F_{31}$ (72 de puntos + 100 al azar) | 172 | 72 | 0 | 4 |
| $\mathbb F_{31}$, ideal $J$ (72 + 100) | 172 | 72 | 0 | 3 |

Sobre $\mathbb F_3$ es una prueba por cómputo. En char $\ne2,3$ es evidencia. No tengo prueba a mano.
$AG(2,3)$ exige char 3 o una raíz cúbica primitiva de 1. Por eso los cuerpos $\mathbb F_4,\mathbb F_7,\mathbb F_{13},\mathbb F_{31}$.
$J$ sobre $\mathbb F_{31}$ pasó el control de Hilbert (char mayor que los grados).

## 4. Mediciones por lotes

Tablas completas: `tabla_K.md`, `tabla_J.md`. Resumen ($N$ con algún par puro / $N$ medidas):

| ideal | pesos | $N$ medidas | $N$ con algún par puro |
|---|---|---:|---:|
| $K$ | 1 | 77 | 71 |
| $K$ | al azar en $[1,2]$ o $[1,3]$ | 87 | 19 |
| $J$ (sobre $\mathbb F_{32003}$) | 1 | 14 | 13 |
| $J$ (sobre $\mathbb F_{32003}$) | al azar en $[1,3]$ | 27 | 7 |

Lotes de $K$: `esp_K`, `pg35_K`, `pg47_K`, `pg7_K` ($m=4..8$), `big_K` ($m=9,10$, pesos 1 y $\le2$), `Q_K`, `Qa_K`, `Qgrande_K`.
Lotes de $J$: `Q_J`, `Qa_J`. Marcos: P (todos), L (hasta 40), R (4). Órdenes: 22.

$N$ simples (pesos 1) sin par puro en el lote:

| $N$ | $q$ | rectas largas | $h$ | control extra |
|---|---|---|---|---|
| $AG(2,3)$ | 3, 9 | 12 de 3 | (1,3,6,10,15,21,16) | §3 |
| `pg3_m9_r0` | 3 | 7 de 3, 2 de 4 | (1,3,6,10,15,19,15) | exhaustivo sobre $\mathbb F_3$, 72 clases: 0 de 234 |
| `pg5_m9_r0` | 5 | 7 de 3, 1 de 4 | (1,3,6,10,15,20,18) | 73 P + 150 R, 72 clases: 0 |
| `pg5_m10_r0` | 5 | 8 de 3, 1 de 5 | (1,3,6,10,15,20,25,22) | – |
| `pg7_m10_r0` | 7 | 7 de 3, 1 de 4 | (1,3,6,10,15,21,27,26) | – |
| Pappus (sobre $\mathbb Q$) | 32003 | 9 de 3 | (1,3,6,10,15,21,19) | 75 P + 100 R, 72 clases: 0 para $K$ y 0 para $J$ |

Las configuraciones enteras al azar sobre $\mathbb Q$ con $m=9,10$ tienen pocas rectas. Todas dieron puro (6 de 6).

Reglas (sobre las $N$ que tienen algún par puro; cuenta cuántas la regla encuentra):

| regla | $J$ pesos 1 | $J$ pesos $>1$ | $K$ pesos 1 | $K$ pesos $>1$ |
|---|---:|---:|---:|---:|
| $N$ medidas | 14 | 27 | 77 | 87 |
| $N$ con algún par puro | 13 | 7 | 71 | 19 |
| algún marco de puntos | 13 | 7 | 71 | 19 |
| marco de puntos, lex | 13 | 7 | 69 | 17 |
| marco de puntos, degrevlex | 13 | 7 | 70 | 19 |
| marco de rectas | 13 | 7 | 71 | 19 |
| marco al azar | 13 | 0 | 68 | 12 |
| marco = 3 puntos más pesados | 13 | 7 | 71 | 19 |
| lex, variable mayor = punto más pesado | 13 | 7 | 69 | 16 |
| lex, variable menor = punto más pesado | 13 | 7 | 69 | 17 |
| marco con bandera (2 puntos en una recta larga) | 9 | 4 | 58 | 12 |

Con pesos 1 la regla "3 más pesados" es vacía: todo marco la cumple.

Lectura:

- Con pesos 1 y $m\le8$, casi todo marco de puntos y de rectas da puro. Los marcos al azar casi siempre.
- Con pesos 1 y $m=9,10$ sobre $\mathbb F_q$, 4 de 6 $N$ no tienen par puro. Fallan las $N$ con muchas rectas de 3.
- Con pesos al azar $\le3$, la mayoría de las $N$ no tiene par puro.
- El marco de los tres puntos más pesados encontró puro en toda $N$ que tenía alguno (E8).
- La bandera (dos puntos del marco en una recta larga) no es necesaria ni suficiente.

## 5. Variante $J$ (potencias centrales)

- El control de Hilbert pasó para $J$ sobre $\mathbb F_{32003}$. En char 2 falla (Fano: $J$ da $(1,3,6,10,12,12)$).
- $U_{3,4}(1,2,2,2)$: $J$ es puro en los 4 marcos de puntos; en ningún marco al azar.
  El Teorema 1 es propio de $K$.
- No-Fano, pesos 1: $J$ no es puro en 29 marcos de puntos y 200 al azar, con las 36 clases de orden. $K$ es puro en 28 marcos de puntos.
- $U_{3,5}$ con pesos al azar (`U35_w3_2`): $J$ tiene par puro y $K$ no.

## 6. Comparación con pilas (item 6)

`pilas_cmp.py` toma cada $\mathrm{in}_{lex}(K)$ puro de un marco de puntos ($n\le13$).

| lote | $\mathrm{in}_{lex}$ puros | son PVE (secciones $x_c=$cte puras) | iguales a la pila de `Buscador(rf='linea')` |
|---|---:|---:|---:|
| `pg35_K` | 1.692 | 1.616 | 232 |
| `esp_K` | 504 | 504 | 0 |

Casi todos los $\mathrm{in}_{lex}$ puros son PVE. Sólo comparé con una pila por $N$.

Prueba dirigida (`pila_marco.py`). Tomé la pila $\sigma$ de `Buscador(rf='linea')`.
El marco es el último punto borrado más dos puntos de la recta final. Probé lex en las 6 permutaciones.

| $N$ ($n\le13$) | con algún par puro | el marco de la pila da $\mathrm{in}_{lex}$ puro | $\mathrm{in}_{lex}=$ ideal de $\sigma$ |
|---:|---:|---:|---:|
| 91 | 62 | 58 | 22 |

El marco de la pila es un buen marco: acierta en 58 de 62. El ideal inicial coincide con la pila sólo en 22.
La igualdad con alguna pila real (no sólo $\sigma$) queda abierta.

## 7. Qué queda abierto

- Prueba a mano para una $N$ simple en char 0 ($AG(2,3)$ o Pappus).
  En esos casos $K_d$ está generado por los productos de las rectas de 3 puntos. Puro equivale a: ningún $m$ de grado $d-1$ tiene $mx,my,mz\in\mathrm{LM}(K_d)$.
- Si $J$ (char 0) tiene par puro para toda $N$ con pesos 1. La no-Fano sugiere que no.
- Si E8 es un teorema condicional: existe par puro $\Rightarrow$ el marco de los tres más pesados sirve.
- Si cada $\mathrm{in}_{lex}$ puro y PVE es una pila real.
- Extensiones de cuerpo: el barrido exhaustivo cubre $GL_3(\mathbb F_q)$, no $GL_3(\overline{\mathbb F}_q)$. El Teorema 1 sí cubre todo cuerpo de char $\ne2$.

## 8. Archivos

- `grob.py`: campos, $K$, $J$, Macaulay por grado, órdenes, pureza, clases de orden.
- `medir.py`: lotes (PG(2,q) al azar, especiales, sobre Q); salida `*_K.jsonl`, `*_J.jsonl`.
- `exhaustivo.py`: todos los marcos de $PG(2,q)$ y todas las clases de orden; salida `exhaustivo.jsonl`.
- `muestra.py`: marcos de puntos + al azar con todas las clases de orden; salida `muestra.jsonl`.
- `chicos.py`: $U_{3,4}$ y casi-haz con todos los pesos $\le3$; salida `chicos.jsonl`.
- `analizar.py`, `reglas.py`: tablas. `pilas_cmp.py`, `pila_marco.py`: item 6 (usan `avances-2026-11-28/estrategia/pilas.py`).
- `U34_Q.jsonl`: $U_{3,4}$ sobre $\mathbb F_{32003}$, $K$ y $J$.
- `qgrande.py`: configuraciones enteras al azar, $m=9,10$; salida `Qgrande_K.jsonl`. `confs.txt`: coordenadas de Pappus.
- `tabla_K.md`, `tabla_J.md`: una fila por $N$.
