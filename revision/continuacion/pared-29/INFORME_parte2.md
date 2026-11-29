# Revisión independiente: PARTE II de `RESULTADO_congelado.md` (secciones 5 a 7)

Fecha: 29 de noviembre de 2026. Revisor único, sin delegar. Cómputo propio, sin usar el código del autor.
Estado: terminado. No encontré ninguna falla ni contraejemplo. Hay tres detalles menores de redacción.

## Tabla de veredictos

| Enunciado | Veredicto |
|---|---|
| Teorema E3 | probado |
| Corolario Q4 | probado (hipótesis de 10.1 verificadas) |
| Teorema Q | probado |
| Teorema C | probado |
| Corolario C1 | probado salvo un detalle: "con igualdad" es falso para $\ell=3$ (inofensivo) |
| Corolario C2 | probado |
| Teorema HT | probado salvo un detalle de redacción: falta fijar la posición del tramo principal |
| Teorema L | probado |
| Teorema R | probado (la parte "pila con pared" depende del lema 2.2 de la parte I; controlada por cómputo) |

Detalles menores (ninguno cambia un enunciado):

1. C1 y C2 con $\ell=3$: la cinta 2 no queda con igualdad. El teorema C sólo pide $\ge$.
2. HT: el tramo principal debe pegarse siempre al mismo borde de la ranura. La prueba lo usa sin decirlo.
3. Q4: la frase sobre el catálogo con certificado no tiene fila en la sección 8. Mi control propio la confirma (42 de 42).

Alcance. Los veredictos suponen el criterio de filas (lemas 0 y 1 de `UPP`). No revisé esos lemas.
Cada construcción la controlé igual con el ideal completo contra $h(N(a)^*)$. Ese control no usa los lemas.

## Método de control

- `p2_core.py` calcula $h(N(a)^*)$ por conteo de conjuntos generadores de $N(a)$: $T_N(1,x)=\sum_{A\text{ gen.}}(x-1)^{|A|-3}$.
- Arma el ideal $\Gamma_a$ desde las marcas (extremos derechos de los tramos). Calcula $d_U$ por definición.
- Controla cierre, pureza y función de Hilbert. Pesos $a=1,2,3$ en el catálogo; $a=1,2$ en espacios grandes.
- Prueba de sensibilidad: certificados falsos en el plano de Fano dan "hilbert" distinto. El control detecta errores.
- El ideal depende sólo del perfil (tamaños de rayos y de exteriores). Por eso cuento perfiles distintos.

## E3, Q y Q4

### Lectura de las pruebas

- E3. Los tramos de ancho 1 y 2 no prohíben extremos (lema 1.1). Cualquier colocación de los $c_3$ dominós sirve.
  La cota de capacidad es correcta. Con $g_t=1$ vale $\lfloor (W-1)^2/4\rfloor\ge W(W-1)/6$ para $W\ge3$ (con $W$ par hace falta $W\ge4$; $W=2$ no tiene rango 3).
- Q. La cuenta $o\le b_1$ equivale a la capacidad de dominós: $|E|-3c_4-o\ge2(c_3+c_4)$ iff $c_2+c_3+c_4\ge o$. Correcto.
  Caso $c_4<k$: $o\le k$ y $k\le b_1$ por el lema 6.1, porque $g_t\ge3\ge\ell^*-1$. Correcto.
  Apoyo: los triples ocupan las filas de arriba de cada casilla. Sobre la fila $h_j-1$ la fila siguiente termina en $G_j$, borde izquierdo de la torre. No cae en $c+1$. Correcto.
- Q4. Las tres cotas de capacidad son correctas (controlé el álgebra). Con $g_2\le2$ y $g_3\le2$ sólo aporta la torre 4: $C\ge g_1+g_2+g_3\ge g_1+2g_2$. Vale.
- Q4, caso $g_4\le2$. Teorema 10.1 de `PUD`: pide $S'=Q$ de rango 3 y todas las rectas por $x=p$, salvo una, con a lo sumo $q_1+3$ puntos.
  Aquí todas las rectas por $p$ tienen a lo sumo 3 puntos y $q_1\ge0$. Con $b=1$ y peso $a$ en $p$ da el teorema H. Las hipótesis coinciden.
  Detalle menor: la frase "El catálogo completo tiene certificado de filas (sección 8)" no tiene una fila propia en la tabla de la sección 8. No hace falta: 10.1 cubre el caso.

### Cómputo

| Control | Casos | Resultado |
|---|---:|---|
| E3, catálogo de 4 a 10 puntos, todos los $(N,p)$, dos colocaciones de dominós | 444 perfiles | 888 ideales correctos |
| Q, catálogo, mayor exterior 4 | 385 perfiles, 197 con hipótesis | 197 ideales correctos |
| Q4, catálogo, $t=4$ | 200 perfiles | 42 con $g_4\le2$ (van a 10.1); 158 cumplen $c_4\le g_1g_2\le C$ |
| E3 y Q en TD(3,n) y TD(4,n) con centro, $n\in\{3,5,7\}$, borrados al azar | 113 | todos correctos |
| E3, Q y Q4 en subconjuntos de PG(2,3) y AG(2,5) | 72 | todos correctos, sin fallas de la cadena Q4 |
| Q4, caso $g_4\le2$: certificado de filas propio por retroceso (control extra, no usa 10.1) | 42 perfiles (todos: $N\le9$ puntos) | 42 con certificado e ideal correcto, $a=1,2,3$ |

Registros: `p2_e3q_10.log`, `p2_big.log`, `p2_pg3.log`, `p2_q4chico.log`.

## Teorema C y corolarios C1, C2

### Lectura de la prueba de C

- Transiciones de la cinta, de abajo hacia arriba: relleno $\to F$, $F\to U$, $F\to S_{a-1}$, $U\to U$, $U\to S_{a-1}$,
  $S_i\to S_{i-1}$, fin de medio ciclo o ciclo $\to S_{a-1}$. Todas están en el lema 5.1. Correcto.
- $F$ queda sobre relleno o en la fila 0 de la primera franja de la cinta. El primer trozo empieza en el inicio de la lista. Correcto.
- Corte en trozos: el trozo siguiente empieza en la fila 0 de otra franja. No hay fila debajo. Correcto.
- Tope de torre: la fila $h_j$ termina en $G_j$, que es borde en todas las filas de la torre $j+1$. Correcto.
- Conteo de filas: con $a$ par y $n$ impar, $(n-1)(a-1)/2+(a/2-1)+1+y_a=\rho_a$. Con $a$ impar, $n(a-1)/2+y_a=\rho_a$. Correcto.
- Contenido suelto con $a$ par: $S_{a-1},\dots,S_{a/2+1}$ dan los anchos $1..a-1$ salvo $a/2$; $F$ da $a/2$. Correcto.

### Detalle en C1

La prueba dice "$\rho_{\ell-1}=L'$" y "vale el teorema C con igualdad".
Para $\ell=3$ la cinta 2 usa la regla especial $\rho_2=y_2=c-x_3$. Pero $L'=3(c-x_3)/2$.
Entonces $\rho_2<L'$ cuando $x_3<c$. El teorema C pide sólo $\ge$. La conclusión vale.
El control lo confirma: 12 de 30 casos de C1 tienen $\ell=3$ sin igualdad, y sus ideales son correctos.
Para $\ell\ge4$ la igualdad es cierta. La divisibilidad "$\ell-1\mid 2L$" vale; de hecho $\ell-1\mid L$.

### Lectura de C2

Por (1), $\ell L_\ell=\binom{\ell}{2}x_\ell+\binom{\ell+1}{2}y_\ell$. Luego $L_\ell=\rho_\ell$ exacto. Correcto.
Con $\ell=3$ la cinta 2 tiene $\rho_2=2L'/3\le L'$. Vale la desigualdad, no la igualdad. Igual que en C1, inofensivo.

### Cómputo

| Control | Casos | Resultado |
|---|---:|---|
| C con parámetros al azar, catálogo hasta 9 puntos, 4 variantes de colocación | 12.557 | todos los ideales correctos |
| C en perfiles numéricos al azar, anchos 2 a 7, ambas paridades de $n$ | 10.132 filas | apoyo, conteos e ideal correctos |
| C en TD(k,7) con centro, AG(2,5), PG(2,5) | 22 | correctos |
| C1 en catálogo, PG(2,q), AG(2,q), TD con centro | 30 | correctos (12 sin igualdad, $\ell=3$) |
| C2 en las mismas fuentes, incluido PG(2,q) menos un punto y AG(2,q) más un punto | 207 | correctos |
| C1 con grupos desiguales: 3-GDD de tipos $2^34^1$, $4^32^1$, $2^64^1$ (hallados por retroceso) más $p$ | 18 | correctos (todos con $\ell=3$, sin igualdad) |

Registros: `p2_cintas_9.log`, `p2_cintas_num.log`, `p2_cintas_big.log`, `p2_c1c2.log`, `p2_gdd.log`.

Nota sobre los ejemplos de C1. Para grupos desiguales vale $\ell-1\mid v-g$ en todo grupo. Así los tamaños de grupo son congruentes módulo $\ell-1$.
Ejemplo: con $\ell=3$ no se mezclan grupos de 2 y 3; sí de 2 y 4. La frase "grupos en $\langle\ell-1,\ell\rangle$" es correcta, pero la mezcla posible es más chica de lo que sugiere.

## Teoremas HT y L

### HT

La prueba es correcta. Detalle de redacción: el enunciado no fija dónde va el tramo principal en la ranura.
Hace falta pegarlo siempre al mismo borde de la ranura y poner las unidades del otro lado.
Así, al subir, los extremos de la fila de arriba son un subconjunto de los de abajo.
La frase "sólo se borran extremos" lo implica, pero no lo dice como regla.
Ejemplo de falla si se cambia de borde: base 5, abajo $(1,1,3)$, arriba $(3,1,1)$. El extremo 3 no tiene apoyo.
Mi construcción pega el tramo a la izquierda.
La elección de etiquetas por niveles es correcta: $\sum_c u_{c,w+1}=S''_{w+1}\le S''_w\le\sum_{a_c\ge w}h_{j_c}$.
Con base $a_c=w$ se toma $u_{c,w+1}=0$.

### L

Controlé cada paso. $\#\{i:\text{base}_i\ge w\}=\lambda_w$ porque $\lambda$ no crece.
La suma de bases es $2\lambda_2+\lambda_3+\dots+\lambda_m<g_j(|E|-b_1)/|E|+m\le g_j$. Uso $2S_2+S_3+\dots=|E|-b_1$, que sale de (1).
La capacidad es $\sum_jh_j\lambda_{w,j}\ge S_w$, porque $\sum_{j\ge2}h_jg_j=|E|$. Correcto. Caso $m=1$: todo unidades.

### Cómputo

| Control | Casos | Resultado |
|---|---:|---|
| HT con demanda $b''$ arbitraria y ranuras al azar (apoyo y conteos) | 6.174 | todos correctos |
| L en el catálogo hasta 10 puntos (con ideal, $a=1,2$) | 109 perfiles | correctos |
| L en TD(3,7), TD(3,11) con borrados y TD(4,19) con centro (ideal, $a=1$ en los grandes) | 6 | correctos |
| L en perfiles numéricos con rayos de hasta 40 puntos | 2.876 | apoyo, conteos e ideal correctos |

Registro: `p2_l.log`. La prueba de HT se corre con `python3 p2_ht.py 30000`.

## Teorema R (baldosas)

### Lectura de la prueba

- Distancias. Todo camino monótono que sale de una baldosa pasa por su fila de arriba o su columna derecha. Correcto.
  En la baldosa hay $\alpha+\beta-1-2v$ celdas a distancia $v<b$ y ninguna a distancia $\ge b$.
- Identidad: $(1-d)(b-1-v)+(d+1)(b-v)=2b+d-1-2v=\alpha+\beta-1-2v$. Para $v\ge b$ ambos lados valen 0. Correcto.
- Área: el contenido de una baldosa cumple $(1-d)\binom b2+(d+1)\binom{b+1}2=b(b+d)=\alpha\beta$. Así $c_2$ queda fijado por los demás.
- (S). Rehice el argumento del vértice $P$ con las cuatro celdas $u$, $A$ (arriba), $B$ (derecha), $C$ (diagonal).
  Si $A\notin E$, entonces $C\notin E$ y $B$ está en la fila de arriba de su baldosa. Si $B\notin E$, simétrico.
  Si $A,B\in E$ y $C\notin E$, $A$ está en la columna derecha. Si $A,B,C\in E$ y ninguno sirve, una baldosa contiene $A$ y $B$, luego $u$. Absurdo. Correcto.
- Las esquinas de $E$ quedan marcadas: una celda maximal está en la fila de arriba y la columna derecha de su baldosa.
- El paso a "pila con pared" usa el lema 2.2 (parte I). Lo controlé por cómputo: cada $E_s=\{x:|x|+d_U(x)\le W-2-s\}$
  es la escalera de una composición de $W-s$ con al menos dos partes, con esquinas en la antidiagonal, con ventana 1
  respecto del piso anterior y del primer piso $(g_1,\dots,g_t)$. El ideal de la pila coincide con $h$.

### Cómputo

| Control | Casos | Resultado |
|---|---:|---|
| Embaldosados de $E$ con contenido exacto, catálogo de 4 a 8 puntos, hasta 6 órdenes de rayos, tope de 3.000 embaldosados por orden | 1.632 | (S), (M), pisos, ventanas, ideal de la pila e ideal del lema 0: todo correcto |
| Embaldosados al azar en perfiles numéricos ($t\le5$, rayos $\le7$), contenido sin coeficientes negativos | 2.841 | todo correcto |
| Igual, sólo 9 puntos, tope de 800 embaldosados por orden | 1.106 | todo correcto |

Registros: `p2_baldosas_8.log`, `p2_baldosas_9.log`, `p2_baldosas_num.log`.

## Fuera de alcance

- No revisé el lema 5.2 (fusión, partición, caída) a fondo. Los teoremas revisados no lo usan. Una lectura rápida no mostró errores.
- No revisé la frase "El teorema T de `UPP2` es un caso particular" de HT.
- No revisé los lemas 0 y 1 de `UPP` ni el lema 2.2. Cada instancia controlada pasó igual por el ideal completo contra $h$.

## Programas del revisor

Todos en `revision/continuacion/pared-29/`. Un solo hilo, menos de 70 s cada uno.

- `p2_core.py`: $h(N(a)^*)$ por conteo de generadores, ideal desde marcas, cierre, pureza, Hilbert, apoyo, conteos, ideal de una pila.
- `p2_spaces.py`: PG(2,q), AG(2,q) con puntos del infinito, TD(k,n) con centro, restricción a subconjuntos.
- `p2_num.py`: $h$ desde un perfil numérico (tamaños de rectas y pesos).
- `p2_e3q.py`: E3, Q y Q4 exhaustivos en el catálogo. `python3 p2_e3q.py 10`.
- `p2_big.py`: E3 y Q en TD(3,n) y TD(4,n) con centro y borrados.
- `p2_pg3.py`: E3, Q y Q4 en subconjuntos de PG(2,3) y AG(2,5).
- `p2_q4chico.py`: certificado propio por retroceso para Q4 con $g_4\le2$.
- `p2_cintas.py`: construcción del teorema C y búsqueda al azar en el catálogo. `python3 p2_cintas.py 9 300`.
- `p2_cintas_big.py`, `p2_cintas_num.py`: teorema C en espacios grandes y en perfiles numéricos.
- `p2_c1c2.py`: corolarios C1 y C2 con los parámetros de sus pruebas. `python3 p2_c1c2.py 10`.
- `p2_gdd.py`: 3-GDD con grupos desiguales por retroceso, y C1 sobre ellos.
- `p2_ht.py`: construcción de HT y de las ranuras de L; HT con demanda arbitraria. `python3 p2_ht.py 30000`.
- `p2_l.py`: teorema L en catálogo, TD con centro y perfiles numéricos. `python3 p2_l.py 3000`.
- `p2_baldosas.py`: enumeración de embaldosados, (S), (M), pisos, ventanas e ideales. `python3 p2_baldosas.py 8 3000` y `python3 p2_baldosas.py 9 800 9 140`.
- `p2_baldosas_num.py`: embaldosados al azar en perfiles numéricos.

Registros: `p2_*.log` en la misma carpeta.
