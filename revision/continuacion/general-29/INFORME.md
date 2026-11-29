# Informe de revisión: pilas tropicales (general-29)

Revisor: sistema de IA independiente y adversarial. Fecha: 29 de noviembre de 2026.
Objeto: `RESULTADO_congelado.md` en esta carpeta. No revisé la Conjetura T.
Todo el código de este informe es propio. Leí el código del autor sólo para la definición de "pelado".

## Tabla de veredictos

| Enunciado | Veredicto | Nota |
|---|---|---|
| Lema A (a), (b), (c) | probado | Cierra con M1 y M2. |
| Lema B | probado | No usa (C1) ni grado constante. |
| Lema C (i), (ii) | probado | Cierra con M1 y M2. |
| Teorema 2.1 (inflado tropical) | probado | 0 fallas en 5.500 particiones monótonas no rectas. |
| Corolario 2.2 | probado | Usa la identidad de un elemento (estándar). |
| Teorema 2.3 (inserción) | probado | 0 fallas en 4.128 casos con caras nuevas al azar. |
| Lema 4.1 | probado | |
| Proposición 4.2 (Fano sin tipo universal) | probado | Los 126 coloreos tienen tamaños 1, 2, 4. |
| Hecho 1.1 | probado | Control en 39 casos. |
| Hecho 1.2 | probado | Trivial. |
| Identidad de un elemento (sección 1) | probado | El texto no la prueba; es borrado y contracción. |
| Proposición 3.1 | probado | Trivial: el paso 3 verifica por conteo. |
| Proposición 3.2 | probado salvo detalles; los detalles se completan | El orden escrito no empieza con una base. Ver D1. |
| Proposición 3.3 | probado salvo detalles; los detalles se completan | Ver D2. Vale también con $\pi$ fijo. |
| Lema 5.1 | probado | |
| Lema 5.2 | hueco | El texto no trae prueba. 0 desacuerdos en 3.156 órdenes. |
| Criterio para pilas reales (sección 4) | probado salvo detalles; los detalles se completan | Hay que fijar qué es "recta larga". Ver D3. |
| Falso: orden global en PG(2,3) | confirmado | Búsqueda propia sin fijar puntos: 15.420.926 nodos, 0 órdenes. |
| Falso: orden global en Fano (16,14,11,9,10,6,5) | confirmado | Los 5.040 órdenes de puntos fallan. |
| Falso: rigidez con pesos genéricos | confirmado | 270 certificados, 54 no pelables; el ejemplo del texto no se pela. |

## Detalle

### Teorema 2.1, Lemas A, B, C, Corolario 2.2, Teorema 2.3

Leí cada paso. Todos cierran con M1 y M2 tal como están escritos. Casos borde revisados:

- Lema A (b): el caso $i\ne j$ exige $m_j\ge1$. Sale de $m'_j=m_j-1\ge0$.
- Lema A (c): cada paso de M2 baja una coordenada positiva distinta de $j$.
- Lema B: los tres casos cierran. El caso $m_j=t_j+1$ usa $m_i\le t_i-1$, que da $m-e_j\le t$.
- Lema C (i): de $t$ se sube $i$ (M1) y se bajan las otras (M2).
- Lema C (ii): el caso $m_i=t_i$, $m_j>t_j$ sube $j$ y baja $l$. Usa $\Gamma^{(1)}\subseteq\Gamma^{(k+1)}$, que vale.
- Teorema 2.1: $T^{(k+1)}=\psi(T^{(k)})$ por el Lema A (a). El Lema B vale para $T^{(k)}$ porque $s(t+ke_{s(t)})=s(t)$.
- Pureza: $\psi$ es inyectiva, así que $|T^{(k)}|=|T|$. Los generadores tienen un solo grado. No hace falta (C1).
- $k=0$: la identidad es trivial.
- Teorema 2.3: $T_{nue}\subset Y$ y $\psi(T)\cap Y=\emptyset$, así que no hay choques. La pureza vale por grado único.
- Corolario 2.2: la identidad para $e$ paralelo a $p$ vale porque $p$ queda lazo en $(N+e)/e$.

Control propio (`rev_inflado.py`). Genera particiones monótonas arbitrarias de una caja $[0,d+6]^3$.
Generador 1: búsqueda con retroceso en orden lexicográfico y elección al azar. Da fronteras en escalera, no rectas.
Generador 2: cadena de Markov de cambios de un punto.
Para cada partición: $T$ al azar en el triángulo de grado $d\le7$; Lemas A (b), B, C (i), C (ii); identidad para $k\le4$.
Para el Teorema 2.3: $T_{nue}$ al azar en $Y$; controla (C1′), (C2) y las dos igualdades.

| Generador | Casos | Con (C1) | Fallas de lemas | Fallas de la identidad | Casos del Teorema 2.3 | Fallas |
|---|---:|---:|---:|---:|---:|---:|
| 1 (retroceso) | 4.500 | 3.289 | 0 | 0 | 3.414 | 0 |
| 2 (Markov) | 1.000 | 708 | 0 | 0 | 714 | 0 |

Sensibilidad (`rev_sensibilidad.py`): sin (C1), la identidad con $k=1$ falla en 381 de 381 casos.

Nota sobre el generador 2: los cambios de un punto están trabados por M2 en la dirección $z$.
Un cambio $x\to y$ en $m$ exige $m-e_z\in S_y$ y $m+e_z\notin S_x$. Las particiones quedan cerca del ápice inicial.
Por eso el generador 1 es el control principal.

Observación (evidencia, no se usa): las 5.500 particiones pasan una prueba necesaria de separabilidad,
$s(m)=\arg\max_i g_i(m_i)$ con $g_i$ no decrecientes.
Si vale siempre, toda partición monótona es una recta tropical recta con los ejes reparametrizados.
En dos dimensiones vale: $S_x=\{x\ge f(y)\}$ con $f$ no decreciente.

### Lema 4.1 y Proposición 4.2

- Lema 4.1: con peso $M$ en $u,v,w$, la caja de $F$ tiene al menos $M^3$ puntos. Ninguna base usa los tres. Hay $O(M^2)$ bases. Correcto.
- La definición de tipo exige coloreos sobreyectivos: si no, una coordenada vale $-1$. El texto lo usa sin decirlo.
- Proposición 4.2: revisé los cuatro subcasos de tamaños 2, 2, 3. Cada uno repite un par en dos rectas.
- Con una clase de un punto, toda cara tiene una coordenada cero con pesos uno. $xyz$ no queda cubierto. Correcto.
- Control (`rev_criterio.py`): 126 coloreos sobreyectivos sin recta de tres colores; los 126 tienen tamaños (1, 2, 4).

### Hechos 1.1, 1.2 e identidad de un elemento

- Hecho 1.1: $h_d=-D$ por el coeficiente principal. El numerador se anula en $y=1$. Eso da $D=-(1-\#L+\sum_p(d_p-1))$.
- Control (`rev_hechos.py`): 39 casos con $h$ calculado por conjuntos generadores. 0 fallas.
- Hecho 1.2: la caja de una cara de altura $z$ es su rectángulo por $[0,z]$. Trivial.
- Identidad: es borrado y contracción de Tutte en $T_N(1,1/y)$. Control: $H_{N_{k+1}}-yH_{N_k}$ no depende de $k$ en 39 casos.

### Proposición 3.1

El paso 3 verifica la función de Hilbert. Los generadores tienen un solo grado. Probado.
Nota: el paso 1 con una firma no inyectiva puede juntar dos caras. El paso 3 lo detecta. No hay hueco.

### D1. Proposición 3.2: los detalles se completan

Falla de redacción: el orden "recta final, último centro" empieza con tres puntos colineales.
La pila tropical exige empezar con una base. Corrección: $u,v,j_k,$ resto de la recta, copias de $j_k$, y luego $j_{k-1},\dots,j_1$.
Aquí $u,v$ son los dos primeros bloques de $\pi_k$.

Prueba de cada paso:

1. Fase de recta: los bloques en $j_k$ son los puntos de la recta final, uno por bloque.
   Un punto nuevo al final de $\pi_k$ sube cada esquina por $x$ y agrega la esquina $(0,W-1,0)$.
   Las copias de $u$ (con sólo $u,v$ presentes) suben todo por $y$. Las copias del último bloque suben todo por $x$.
   Cada firma es constante. La cara nueva tiene $x=0$, así que cumple la regla de la recta.
2. Fase de centros: la primera copia de $j_s$ sube todo por $z$ y agrega las esquinas de $E_s$ en $z=0$.
   La clausura es $E_s\times\{0\}\cup(\Gamma+e_z)$ porque la proyección de $\Gamma$ es $E_{s+1}\subseteq E_s$ (anidamiento).
   Las caras nuevas tienen $z=0$ y cumplen la regla. Las copias siguientes son el Teorema 2.1 con eje $z$: $\Gamma\cap Y=E_s$ y $H_{E_s}=H_{N/j_s}$ por (14).
3. Cada prefijo es una pila real anidada: las ventanas usan $a_{j_{s+1}}$ y las masas de $Q_{s+1}$. No dependen del peso parcial de $j_s$.

Control (`rev_prop32.py`): 400 pilas reales anidadas al azar (4 a 6 puntos, pesos ≤3).
En cada prefijo: Hilbert contra $h$, firma constante, regla de la recta, sin caras nuevas en pasos paralelos. 0 fallas.

### D2. Proposición 3.3: los detalles se completan

1. Certificado para todos los pesos: el tipo de intervalos es la pila real de borrado $\pi_1,\pi_2,\dots$ apilada en el eje $x$.
   El texto dice "pila real de borrado $\pi$" sin decir el eje. Con el eje $z$ no funciona.
   Piso $s$: $A=\{\pi_1..\pi_s\}$, bloques $\pi_{s+1},\pi_{s+2},\dots$ en el orden de $\pi$.
   Anidamiento: cada corte $l'$ del piso $s+1$ tiene el corte $l=l'+a_{\pi_{s+1}}$ del piso $s$. La ventana vale con igualdad. El Teorema 1 cierra.
2. Elemento paralelo a $p$: la firma es el tramo que contiene a $p$. Es monótona porque las masas de prefijos crecen.
3. Punto nuevo $q$ entre $p_r$ y $p_{r+1}$ (vale con $\pi$ fijo, no sólo con el orden de aparición).
   Firma: $x$ si $\alpha>r$, $z$ si $\alpha\le r<\gamma$, $y$ si $\gamma\le r$. Aquí $A=p_{1..\alpha}$ y $C=p_{\gamma+1..m}$.
   Las caras sobrantes son de dos tipos: $q$ al final de $A$, o $q$ al final de $B$ (con $r=m$: $C=\{q\}$). Son $m-1$.
   Cada tipo choca con la regla en una coordenada. Ejemplo, tipo 1 contra firma $z$: $t'_x\le t_x$ obliga $\alpha>r$. Revisé los seis casos.
   Con el orden de aparición, $q$ va al final, la firma es constante $y$ y la regla es trivial ($t'_y=0$).

Control (`rev_uniforme.py`): 1.560 casos, 4 a 7 puntos, pesos ≤4.
Certificado: 0 fallas. Pasos tropicales de todos los prefijos: 0 fallas con $\pi$ fijo y con el orden de aparición.

### D3. Criterio para pilas reales: los detalles se completan

Detalles a fijar:

- "Recta larga" debe significar: al menos tres puntos de $Q_s$. Con "larga en $S$" la ida falla.
- "Vale para todos los pesos" equivale a "anidada para todos los pesos". Sin anidamiento $\Gamma$ no es un ideal de orden.
- Los órdenes de bloques quedan fijos. La ida vale aunque dependan de los pesos.

Prueba de la vuelta: elegí $\pi_k$ libre. Armá $\pi_s$ desde $\pi_{s+1}$: expandí cada bloque en puntos y agregá $j_{s+1}$ al bloque de la recta $j_sj_{s+1}$.
Todo prefijo $U'$ de $\pi_{s+1}$ da el prefijo $U'$ o $U'\cup\{j_{s+1}\}$ de $\pi_s$. La ventana vale para todo peso.
Prueba de la ida: sea $L$ una recta por $j_s$, con dos puntos $u,v\in Q_{s+1}$, que no pasa por $j_{s+1}$.
$u$ y $v$ caen en bloques distintos en $j_{s+1}$. Algún corte de $\pi_{s+1}$ los separa.
Con $a_{j_{s+1}}=1$ y los demás pesos $4\cdot2^p$, la ventana obliga a que el corte del piso $s$ sea $U'$ o $U'\cup\{j_{s+1}\}$. Eso parte el bloque $\{u,v,\dots\}$. Absurdo.

Control (`rev_criterio.py`): 4.137 órdenes de borrado en 30 geometrías de 4 a 6 puntos. 0 desacuerdos.
Los pesos de prueba: $\{1,2\}^m$, 20 al azar hasta 9, uno genérico y los vectores de la ida.
Sin los vectores de la ida aparecían 9 desacuerdos falsos. Ejemplo: rectas 014, 023, 135, borrado 5, 2, 0, 1.

### Lema 5.1

La cuenta de pasivos externos con el orden de la palabra da $x$, $y$, $z$ exactos.
La distinción es estricta: el $j$ (o el $i$) mayor cuenta dentro del intervalo del menor. Probado.
Control (`rev_hechos.py`): 52 palabras con pesos ≤3. Conteo y distinción correctos.

### Lema 5.2: hueco

El texto congelado dice "probado, con control en 1.600 órdenes". No trae ninguna prueba.
Control (`rev_hechos.py`): 3.156 órdenes en 14 geometrías (Fano, PG(2,3), subconjuntos de PG(2,3) y PG(2,5)). 0 desacuerdos.
El enunciado parece cierto. Falta la prueba entera.

### Sección 5: afirmaciones "falso"

- Orden global en PG(2,3), pesos uno (`rev_orden_pg.c`). Búsqueda con poda por capas $z$, sin usar el Lema 5.2.
  Sin fijar puntos: 15.420.926 nodos, 0 órdenes. Con dos puntos fijos: 98.852 nodos, 0 órdenes.
  Validación: en Fano da 336 órdenes, igual que la enumeración directa en Python.
  El conteo de nodos difiere del autor (488.767) porque la poda es otra.
- Orden global en Fano con pesos (16,14,11,9,10,6,5) (`rev_orden_fano.c`): los 5.040 órdenes de puntos con copias contiguas fallan.
  Validación: con pesos uno da 336 de 5.040, igual que Python.
- Rigidez con pesos genéricos (`rev_pelar.py`): cuatro puntos genéricos, pesos 1, 2, 4, 8.
  Hay 270 certificados; 54 no se pelan. El ejemplo $x^3y^9$, $x^7yz^4$, $x^{11}z$ es certificado y no se pela.
  El pelado sigue la definición escrita en `pelar.py`, con código propio. No controlé la frase de los siete generadores.

### Observaciones menores

- Sección 2.1: el Teorema 2.1 no necesita que $T$ tenga un solo grado. Sólo la pureza lo usa.
- Sección 3.1: la regla de la recta del paso 2 es más débil que estar en $Y$. Si $\sigma$ viene de una partición, $Y$ está contenida en el conjunto permitido.
- Sección 0: "toda pila real es una pila tropical" vale con el orden corregido de D1.

## Programas

Todos en esta carpeta. Registros en `registros/`.

| Archivo | Qué hace |
|---|---|
| `rev_inflado.py` | Particiones monótonas al azar (retroceso y Markov); Lemas A, B, C; Teoremas 2.1 y 2.3. |
| `rev_sensibilidad.py` | Sin (C1), la identidad falla. |
| `rev_geom.py` | Geometrías propias (Fano, PG(2,q), subconjuntos) y $h$ por conjuntos generadores. |
| `rev_hechos.py` | Hecho 1.1, identidad paralela, Lemas 5.1 y 5.2. |
| `rev_uniforme.py` | Proposición 3.3: certificado y pasos tropicales con $\pi$ fijo y con orden de aparición. |
| `rev_prop32.py` | Proposición 3.2 con el orden corregido. |
| `rev_criterio.py` | Criterio de la sección 4 y coloreos de Fano. |
| `rev_orden_fano.c` | Orden global en Fano con pesos (`cc -O2 -o rev_orden_fano rev_orden_fano.c`). |
| `rev_orden_pg.c` | Orden global con poda, Fano y PG(2,3) (`cc -O2 -o rev_orden_pg rev_orden_pg.c`). |
| `rev_pelar.py` | Certificados de cuatro puntos genéricos y pelado. |
