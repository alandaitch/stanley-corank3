# Revisión independiente: pared-29, PARTE I (secciones 1 a 4)

Fecha: 29 de noviembre de 2026. Objeto: `RESULTADO_congelado.md`, secciones 1 a 4.
Revisor: IA, sin código del autor para decidir. Falta revisión humana.
Rutas relativas a `revision/continuacion/pared-29/`. `INF` es `continuacion-2026-11-27/informe.md`. `UPP` es `avances-2026-11-28/un-punto-pesado/RESULTADO.md`.

## Tabla de veredictos

| Enunciado | Veredicto |
|---|---|
| Identidad (1) y notación (1.1) | probado |
| Criterio de filas (1.2) | probado |
| Lema 1.1 (extremos prohibidos) | probado |
| Lema 2.1 (pared lateral = tablero D′ con torres reales) | probado salvo detalles (D-2.1) |
| Lema 2.2 (diccionario) | probado |
| Lema 2.3 (masa final $\le\ell^*$) | probado |
| Lema 2.4 (toda solución es un conjunto de marcas) | probado |
| Lema S (separación) | probado salvo un detalle menor (D-S) |
| Teorema M | probado salvo detalles (D-M1, D-M2) |
| Corolario M1 | no revisado: depende del teorema L (sección 6) |
| Lema 4.1 | probado |
| Teorema D (tablero interior) | probado. El uso numérico de la proposición 4 es correcto (D-D) |
| Lema 4.2 | probado |
| Lema 4.3 | probado |
| Corolario D1 | probado (usa el lema 6.1, que también controlé) |
| Corolario D2 | probado |

No encontré enunciados falsos ni huecos en la parte I.
Ningún control de cómputo dio una falla.

## Detalle

### Criterio de filas (1.2) y lema 1.1

La convención es "extremo = posición final exclusiva". Equivale a la marca en la última celda del lema 1 de `UPP`, corrida en uno.
Con esa traducción, la regla de apoyo es la del lema 1 de `UPP`. El lema 1.1 es su reformulación exacta.
El conteo: $\sum_{w\ge2}w\,b_w+n_1=|E|=\sum_w w\,b_w$ da $n_1=b_1$. Entonces vale (M). El lema 0 de `UPP` cierra.
Releí el lema 1 de `UPP` (inducción $e_s\ge e-s$). Es correcto. Las esquinas son finales de fila y quedan marcadas.
Control: `p1_criterio.py` (i) busca certificados exactos en 5.865 perfiles con orden de rayos al azar. Todos dan ideales puros con la función de Hilbert correcta.
`p1_criterio.py` (ii) controla $d_U(x,y)=e-x$ en 9.342 particiones al azar con regla de apoyo. 0 celdas distintas.

### D-2.1. Lema 2.1: detalles

1. Pisos degenerados. Un piso con una sola parte no es un piso de PVE: la sección 1 de `PROPUESTA` pide dos partes.
   Ocurre cuando $\delta(s)=0$ y la fila $s-1$ es un solo tramo. La regla de apoyo obliga entonces a que todos los rayos siguientes sean unitarios.
   Todas las secciones siguientes quedan vacías. Ocurre siempre en el último piso si $g_t=1$.
   El enunciado "tiene $k=W-g_t$ pisos" vale sólo si se admiten pisos de una parte con escalera vacía. Si no, la pila termina antes y la masa final cambia.
   El autor lo menciona. No afecta al ideal: el lema 0 de `UPP` no usa pisos.
2. La altura $W-2-y-e$ sale del lema 1 de `UPP` ($d=e-x$) junto con el lema 0. La prueba cita sólo el lema 0.
3. "El tablero D′ de $(Q,L_0=\rho_t)$" es una afirmación de forma. $\rho_t$ no tiene por qué ser una recta máxima de $Q$. D′ no se aplica a ese dato. Ver D-M1.
La ventana 1 sí está bien: un corte $l'$ de la fila $s$ viene de un extremo $e\in\{e',e'+1\}$ de la fila $s-1$. Da $l\in\{l',l'+1\}$. El caso $l=0$ no ocurre.

### Lemas 2.2, 2.3 y 2.4

Revisé las dos direcciones del lema 2.2. Los maximales de $E_s$ son las marcas de grado $W-2-s$: un maximal con $d>0$ se puede mover hacia su marca. Una marca de grado menor tiene, por (S), una marca encima dentro de $E_s$.
Los grados con marcas forman un intervalo por (S). La masa final es $2+\min|u|$.
Lema 2.3: (M) da $d_U\le\ell^*-2$. La celda $(0,0)$ existe porque $t\ge2$.
Lema 2.4: la cadena $h(u)\le h(x)\le z^*+1\le h(u)$ es correcta. Las esquinas tienen $h=0$ porque $\Gamma'$ tiene grado $W-3$.

### D-S. Lema S: detalle menor

La prueba usa "en $E_L$ hay $\sum_{w>v}b''_w$ celdas a distancia $v$" también para $v=0$. Eso pide $b''_1$ tramos de ancho 1.
La hipótesis (b) fija sólo los anchos $w\ge2$. Falta la cuenta de áreas:
$\sum_w w\,b''_w=\sum_L\big[\binom{|L|}2-\binom{\lambda_L}2\big]=|E|-|E(g_1,\dots,g_s)|=|E_L|$.
Vale porque cada par de puntos de rayos distintos de $A$ está en una sola exterior. Con eso el lema queda completo.
Controlé el resto: $E_R$ y $E_L$ son las escaleras dichas; la marca $(G_s-1,y')$ domina; la suma por casos da $(|L|-1-v)^+$.
Control: `p1_search.py 10` arma 1.591 pegados con $U_A$ y certificados $B$ hallados por búsqueda exacta, orden y corte al azar. Todos dan ideales puros correctos para $a=1,2,3$.

### D-M1 y D-M2. Teorema M: detalles

D-M1. El caso "todos los rayos de $A$ son unitarios" se justifica mal.
El lema 2.1 va de certificado a pila, no al revés. Con $L_0=\rho_t$ de un punto, D′ tendría $K=1$ y violaría $J\le K-2$.
La prueba correcta es la de la variante 2 del teorema D con una recta real.
Tomamos $L_0$ recta máxima de $Q_A$, con $K$ puntos. D′ (teorema A de `INF`) llena las filas $0,\dots,s-K-1$ de $E(1,\dots,1)$. Esas filas miden exactamente $s-1-y$.
Las últimas $K-1$ filas llevan los tramos $K-1,\dots,1$ de $L_0$. Requiere $Q_A$ no colineal; si no, es el caso colineal.
Control: `p1_criterio.py` (iii) arma esta construcción en 489 espacios del catálogo con un punto genérico agregado. Todos dan el ideal correcto.

D-M2. El teorema M usa dos resultados fuera de la parte I. No los revisé:
el teorema HT (sección 6), que debe dar un certificado en todo $E(l_s,g_{s+1},\dots,g_t)$;
y que el teorema 10.1′ de `PUD` produce un $\Gamma'$ con sección $z=0$ dentro de $E$ (forma del lema P). Sólo así aplica el lema 2.4.

### D-D. Teorema D: el uso numérico de la proposición 4

Comparé hipótesis con hipótesis.
En `INF`, la geometría sólo entra en la prueba del lema 1. Allí se usan $b+1\ge n$ y el conteo con $L_1$, sólo para probar (2).
Los lemas 2 y 3, la proposición 4 y la sección 4 usan sólo esto:
- la forma del tablero: $K$ filas de largo $k$ y una fila de cada largo $1,\dots,k-1$;
- $J\le\min(K-2,k-1)$, con $J+1$ el mayor $m_L$ (lo usa el lema 3: $\beta_{i-1}>0$);
- la identidad de áreas con $b$ definido por ella (ecuación (3) del lema 2);
- (1) (lema 3) y (2) (cierre del lema 2).
Las dos variantes dan datos con esas propiedades. Por eso la forma numérica vale y el teorema D queda probado.
Releí el resto de la prueba:
- La lectura de derecha a izquierda da $e'\in\{e-1,e\}$.
- El final del tablero de la fila $y+1$ se apoya en el final de la fila $y$.
- Las unidades son extremos en todas partes.
- Los conteos dan $b_c$ para $c\ge2$.
- Los tramos de ancho 1 salen por (1).
- En la variante 2, la primera fila del triángulo (ancho $\ell^*-1$) se apoya en el final del último piso (ancho $\ell^*$).
Detalles menores, ninguno es hueco:
1. El caso $J=0$ queda fuera del lema 1 de `INF` ($J\ge1$). Es trivial: todos los pisos son unidades.
2. La variante 2 pide $k'\ge1$. No siempre vale: $k'=0$ ocurre con $\ell^*=t$ y todos los rayos no máximos unitarios.
   Ejemplo hallado: rayos $(1,1,1,3)$, exteriores $(4,2,2,2,2,2,2)$. El enunciado ya lo pide como hipótesis.
3. En D1 vale $k\ge\ell^*-1$, no $k'\ge1$; la prueba de D1 usa sólo lo primero. Correcto.
Controles:
- `p1_teoD.py 10`: D′ propio en 1.013 perfiles del catálogo hasta 10 puntos. Variante 1: 190 perfiles con hipótesis. Variante 2: 687.
  Se controlan regla de apoyo, conteos e ideal con $a=1,2,3$, contra $h(N(a)^*)$ por conteo de generadores. 0 fallas. Tres órdenes de ladrillos.
- `p1_grandes.py`: 1.650 perfiles de subconjuntos de PG(2,q), $q\le11$, hasta 28 puntos. 663 certificados de la variante 2 con $J$ hasta 5 y 16 de la variante 1. 0 fallas.
- `p1_numD.py`, `p1_numD_tight.py`: 9.300 datos numéricos al azar, $K\le30$, $k\le80$, 709 con holgura 0 en (2). 0 fallas.
- `p1_numD_exh.py 8 14`: exhaustivo en todos los datos con las cuatro propiedades, $K\le7$ y $k\le14$, más $K=8$ con $k\le13$. Son 249.567 datos. D′ termina. Cadenas, pisos y ventanas correctos.

### Lemas 4.1, 4.2, 4.3 y corolarios D1, D2

- Lema 4.1: $G_i+y\ge W-g_i\ge W-g'=k+K_0-1$. Correcto.
- Lema 4.2: cada exterior corta $\rho_t$ a lo sumo una vez. Fuera de $\rho_t$ hay $k$ puntos. Las repeticiones se acotan por $\binom B2$. Correcto.
- Lema 4.3: $\max_B B(2K-1-B)/2=\binom K2$ en $B\in\{K-1,K\}$. Correcto.
- D1: verifiqué la cadena de desigualdades. Su último paso usa $k\ge\ell^*-1$.
  $X=(g'-1)k-\sum_{i<t}\binom{g_i}2$ sale de $|E|=Gk+\binom k2-\sum_{i<t}\binom{g_i}2$.
- D2: área del tablero $\ell^*k'+\binom{k'}2=\binom{k+1}2-\binom{\ell^*}2$; $b=b_1-1-X$; (2) por $\binom{J+1}2\le\binom{\ell^*-1}2$. Correcto.
Control: `p1_lemas4.py`. El lema 4.2 vale en 927 perfiles. La cota del lema 6.1 vale en todos los perfiles.
Las hipótesis de D1 (165 perfiles) y de D2 (318) implican las cuatro propiedades. 0 fallas.

## Programas (todos en `revision/continuacion/pared-29/`)

- `p1_core.py`: espacios, perfiles, $h(N(a)^*)$ por conteo de generadores, $\Gamma_a$ con $d_U$ por fuerza bruta, cierre, pureza, Hilbert, regla de apoyo.
- `p1_dprima.py`: D′ propio (sección 2 de `INF`), control de cadenas, pisos (sección 4), ventanas.
- `p1_teoD.py`: teorema D en el catálogo (argumentos `NMAX [orden]`).
- `p1_grandes.py`: teorema D en subconjuntos de PG(2,q).
- `p1_numD.py`, `p1_numD_tight.py`, `p1_numD_exh.py`: forma numérica de la proposición 4.
- `p1_lemas4.py`: lema 4.2, lema 6.1, hipótesis de D1 y D2.
- `p1_search.py`: búsqueda exacta de certificados y control del lema S.
- `p1_criterio.py`: criterio de filas, lema 1 de `UPP`, caso de rayos unitarios del teorema M.
