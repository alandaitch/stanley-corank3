# Lema de extensión E(d) para pilas tropicales

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA. Ningún humano revisó este texto.
Rutas relativas a esta carpeta. Notación y teoremas 2.1 a 2.3: `../general/RESULTADO.md`.
"Probado" significa: prueba escrita aquí, sin revisión independiente.

## 0. Tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| 1 | Formalización de estado, paso y E(d) (sección 1). | Probado (clasificación estándar de extensiones). |
| 2 | **Teorema A.** E(0) vale para todo estado con pesos ≤ 2, por paso de eje con piso de intervalos. | **Probado.** |
| 3 | Criterio exacto del paso de eje para E(0) con pesos arbitrarios (Proposición A′). | Probado. |
| 4 | E(0) para todo estado con pesos arbitrarios. | Abierto. Evidencia: 4.411 de 4.411 estados. |
| 5 | **Proposición B.** E(1) vale si la recta previa tiene masa 2 y los demás pesos son ≤ 2. | Probado. |
| 6 | "El paso de eje alcanza para E(1)". | **Falso.** Contraejemplo de 6 puntos; ahí vale un paso no de eje. |
| 7 | E(1), E(2), E(3) por estados (punto nuevo). | Evidencia: 0 fallas en 64.450 pruebas; 1 indecisa. |
| 8 | **E(paralelo) por estados.** | **Falso.** Contraejemplo de masa 5, probado a mano. 953 fallas guardadas. |
| 9 | **Proposición C.** Repetir el punto recién insertado por el paso del Teorema A vale para toda cantidad. | Probado (caso de eje del Corolario 2.2). |
| 10 | Corolario para matroides (sección 6). | Condicional. Abierto. |
| 11 | E(0) y E(1) para **todo** certificado chico, no sólo los alcanzables (sección 2 bis). | Evidencia: 30.551 certificados; 241.640 pruebas de E(1); 0 fallas. |
| 12 | "Estado bueno (todo punto admite un paso paralelo) es un invariante." | **Falso** para el paso paralelo: 23 de 1.027 sin sucesor bueno. Evidencia a favor para puntos nuevos: 1.223 de 1.223 (sección 5 bis). |

Lectura corta. El lema de extensión por estados **no falla para puntos nuevos** en los datos, con d ≤ 3.
Falla **sólo en el paso paralelo**. El invariante debe restringir los estados para las repeticiones, no para los puntos nuevos.

## 1. Formalización

**Estado.** Una terna $(N,a,T)$: $N$ simple de rango 3 sobre $m$ puntos, pesos $a$, masa $n=\sum a_p$.
$T$ es un certificado de $(N,a)$: monomios de grado $n-3$ con $H_{\langle T\rangle}=h(N,a)$. $\Gamma=\langle T\rangle$.
Complejo del estado: los generadores minimales del ideal de monomios fuera de $\Gamma$.
En un arreglo genuino hay un generador por recta $L$, de grado $n-w(L)$ (`../arreglos/PRUEBA_COORDINADOR.md`).
No medí esa propiedad en los estados de este texto (**abierto**).

**Elemento nuevo.** Las extensiones de $N$ por un elemento $e$ que no es lazo son de dos clases (cortes modulares, **probado, estándar**).

- Paralelo: $e$ entra en un punto $p$. El peso $a_p$ sube uno.
- Punto nuevo con rectas previas $L_1,\dots,L_d$: rectas de $N$ con dos o más puntos, **disjuntas de a pares**.
  $e$ entra en cada $L_i$. Con cada punto fuera de $\bigcup L_i$ forma una recta nueva de dos puntos.
  Todo conjunto de rectas disjuntas de a pares define una extensión.

**Paso válido.** El de la sección 3.1 de `../general/RESULTADO.md`: firma monótona $\sigma$ sobre $T$, caras nuevas $V$ con la regla de la recta, y $T'$ certificado de la extensión.
Cantidad de caras nuevas: $d_e-1$, con $d_e=d+\#\{\text{puntos fuera de }\bigcup L_i\}$.

**Lema E(d).** Todo estado admite un paso válido para todo punto nuevo con $d$ rectas previas.
**Lema E(par).** Todo estado admite un paso válido para todo elemento paralelo.
La Conjetura T fuerte por estados es: E(d) para todo $d$ y E(par).

## 2. Medición

Programa: `ext.py`. Los estados salen de pilas tropicales voraces al azar sobre geometrías del catálogo.
Cada prefijo de la pila es un estado. La búsqueda del paso es exhaustiva, con la regla de `../general/construir.py`.
Cada paso hallado pasa un verificador propio: firma monótona, regla de la recta, ideal de orden puro y $h$.
El $h$ propio suma $y^{n-|A|}(1-y)^{|A|-3}$ sobre los conjuntos generadores $A$ (independientes del dual).
Por estado: el único caso $d=0$; hasta 8 extensiones al azar por cada $d=1,2,3$; todos los puntos para el paralelo.
Con 7 puntos previos, $d\le 3$ cubre todos los puntos nuevos posibles.

| Paso | Estados con pesos uno (2.420; 5 a 8 puntos) | Estados con pesos ≤ 3 (2.531; 4 a 7 puntos; masa ≤ 10) |
|---|---|---|
| E(0) | 1.880 de 1.880. Con paso de eje: 1.880. | 2.531 de 2.531. Con paso de eje: 2.531. |
| E(1) | 14.576 de 14.576. El paso de eje falla en 19. | 16.529 de 16.530; 1 indecisa. El paso de eje falla en 56. |
| E(2) | 13.095 de 13.095. | 10.764 de 10.764. |
| E(3) | 6.913 de 6.913. | 2.573 de 2.573. |
| E(par) | 16.216 de 16.251. **35 fallas.** | 11.892 de 12.810. **918 fallas.** |
| Pilas voraces | 2.154; 0 trabas. | 692; **133 trabas, todas en un paso paralelo.** |

Registros: `registros/tabla_unos.txt`, `registros/tabla_pesos.txt`. Corridas de 100 segundos, semillas 11 y 12.
Fallas guardadas (estado más elemento): `registros/fallas_unos.txt` (35) y `registros/fallas_pesos.txt` (918 fallas y 133 trabas).
Las pruebas de punto nuevo usan los estados de hasta 7 puntos. Los de 8 puntos sólo prueban el paralelo.
Sesgo: los estados son los que alcanza una pila voraz al azar. No son todos los certificados.

### 2 bis. Todos los certificados chicos (`exh0.py`)

Esta prueba no usa pilas. Enumera **todos** los certificados con `todos_T` de `../general/pelar.py`.

| Caso | Certificados | E(0) | E(1), toda recta previa |
|---|---:|---|---|
| 4 puntos, pesos ≤ 3, masa ≤ 9, las dos geometrías (completo) | 9.501 | 9.501 por el criterio de eje de la Proposición A′ | 54.588 de 54.588 |
| 5 puntos, pesos ≤ 2, masa ≤ 7 (cortado a los 90 s) | 21.050 | 21.050 (ya probado: Teorema A) | 187.052 de 187.052 |

Registros: `registros/exh_4.txt`, `registros/exh_5.txt`. Ninguna falla; los archivos `fallas_exh_*.txt` quedaron vacíos.
Lectura (**evidencia**): E(0) y E(1) valen para todo certificado, también para los accidentales.

## 3. Pruebas para E(0)

Sea $e$ genérico: no entra en ninguna recta de $N$. Sea $R=(N+e)/e$.
$R$ tiene rango 2. Sus clases paralelas son los puntos de $N$, con los pesos $a$.

**Lema 3.1 (probado).** $H_R(y)=\dfrac{1-\sum_p y^{n-a_p}+(m-1)y^n}{(1-y)^2}$.
Prueba. Los generadores de $R$ son los conjuntos no contenidos en una clase.
Su serie por tamaño es $(1+t)^n-\sum_p((1+t)^{a_p}-1)-1$. Poné $t=(1-y)/y$ y multiplicá por $y^n(1-y)^{-2}$. $\square$

**Lema 3.2 (probado).** Fijá un orden $\pi$ de los puntos y $A_k=a_{\pi(1)}+\dots+a_{\pi(k)}$.
Sea $\Delta_\pi=\langle x^{A_k-1}y^{\,n-A_k-1}:1\le k\le m-1\rangle$ en dos variables.
Los monomios en $x,y$ fuera de $\Delta_\pi$ forman el ideal de $g_k=x^{A_{k-1}}y^{\,n-A_k}$, $1\le k\le m$. Vale $H_{\Delta_\pi}=H_R$.
Prueba. $x^iy^j\notin\Delta_\pi$ equivale a: para todo $k\le m-1$, $i\ge A_k$ o $j\ge n-A_k$.
Sea $k_0$ el mayor $k\le m-1$ con $A_k\le i$. Si $k_0=m-1$, $g_m$ divide a $x^iy^j$.
Si no, la condición en $k_0+1$ da $j\ge n-A_{k_0+1}$, y $g_{k_0+1}$ divide a $x^iy^j$. La vuelta es directa.
Los $g_k$ tienen exponentes de $x$ crecientes y de $y$ decrecientes. Las sizigias son los $m-1$ mínimos comunes de vecinos, de grado $n$.
El numerador es $1-\sum_k y^{n-a_{\pi(k)}}+(m-1)y^n$. Usá el Lema 3.1. $\square$

**Proposición A′ (probado).** Sea $(N,a,T)$ un estado cualquiera, $\pi$ un orden de los puntos y
$T'=\{t+e_3:t\in T\}\cup\{x^{A_k-1}y^{\,n-A_k-1}:1\le k\le m-1\}$.
$T'$ es un paso (firma constante 3; las caras nuevas tienen $z=0$ y cumplen la regla de la recta).
El paso es válido si y sólo si $g_k\notin\Gamma$ para todo $k$ con $a_{\pi(k)}\ge3$.
Prueba. Usá el Teorema 2.3 con la partición de eje $S_3=\mathbb N^3$, $\psi(m)=m+e_3$, $Y=\{z=0\}$.
(C1′) vale: $m\le t$ da $m+e_3\le t+e_3$. (C2) es vacía: $\psi(m)$ tiene $z\ge1$ y las caras nuevas tienen $z=0$.
Entonces $H_{\Gamma'}=yH_\Gamma+H_{\Gamma_0\cup\Delta_\pi}$, con $\Gamma_0=\Gamma\cap\{z=0\}$.
La identidad de un elemento da $H_{N+e}=yH_N+H_R$. Por el Lema 3.2, $H_{\Delta_\pi}=H_R$.
Luego $T'$ certifica si y sólo si $\Gamma_0\subseteq\Delta_\pi$, o sea, ningún $g_k$ está en $\Gamma$.
$g_k$ tiene grado $n-a_{\pi(k)}$. Si $a_{\pi(k)}\le2$, ese grado supera $n-3$ y $g_k\notin\Gamma$. $\square$

**Teorema A (probado).** Si todos los pesos del estado son ≤ 2, E(0) vale.
Vale con cualquier eje y cualquier orden $\pi$. No pide nada del certificado $T$.

**Proposición C (probado).** Tras el paso de la Proposición A′, $T'+k\,e_3$ certifica $N+e$ con peso $1+k$ en $e$, para todo $k$.
Prueba. Corolario 2.2 con la partición de eje: (C1) es trivial y $\Gamma'\cap Y=\Delta_\pi$ tiene función $H_R$. $\square$

**Corolario D (probado).** Si $(N,a)$ tiene certificado y $a_p\le2$ para todo $p$, la extensión libre $N+e$ tiene certificado con todo peso en $e$.

**Control por cómputo (`control_A.py`, `registros/control_A_4.txt`).** 4 puntos, pesos ≤ 3, masa ≤ 8, todos los certificados (corrida cortada a los 45 s).
Casos (certificado, $d\in\{0,1\}$, eje, orden): 351.144. El criterio y el verificador coinciden en todos.
Criterio verdadero: 258.952. Criterio falso: 92.192. Proposición C con $k=1,2$: 517.904 de 517.904.

**Abierto.** E(0) para estados con algún peso ≥ 3. El criterio pide un orden $\pi$ y un eje con $g_k\notin\Gamma$.
Evidencia: 2.531 de 2.531 estados con pesos ≤ 3 admiten un paso de eje.
Evidencia: los 9.501 certificados de 4 puntos con pesos ≤ 3 y masa ≤ 9 cumplen el criterio (sección 2 bis).

## 4. E(1)

Sea $e$ nuevo sobre una sola recta previa $L$, genérico en lo demás.
$R=(N+e)/e$ tiene una clase $L$ de masa $w(L)$ y una clase por cada punto fuera de $L$.
La Proposición A′ vale igual, con $\pi$ un orden de esas clases. La prueba es la misma.

**Proposición B (probado).** Si $w(L)=2$ y los puntos fuera de $L$ tienen peso ≤ 2, E(1) vale por paso de eje.
Vale también la Proposición C: $e$ admite todo peso.

**Proposición B′ (probado).** Con pesos uno y $|L|\ge3$: el paso de eje $z$ con piso de intervalos es válido
si y sólo si algún monomio $x^iy^{\,n-|L|-i}$ está fuera de $\Gamma$. El orden pone $i$ puntos antes de $L$.

**Contraejemplo al paso de eje (probado; control en `ext.py`).** $N$: una recta de 3 puntos y 3 puntos genéricos. $n=6$, $h=(1,3,6,9)$.
$T$ = todos los monomios de grado 3 salvo $xyz$. Todos los monomios de grado 3 en dos variables están en $\Gamma$.
Ningún paso de eje agrega $e$ sobre la recta. Un paso no de eje sí:
en cada arista, $x^2y\mapsto x^3y$ y $xy^2\mapsto xy^3$; $x^3\mapsto x^4$; caras nuevas $x^2y^2,x^2z^2,y^2z^2$.
$T'$ son los 12 monomios de grado 4 en dos variables. $h(N+e)=(1,3,6,9,12)$.

**E(1) general: abierto.** Evidencia: 31.105 de 31.105 pruebas decididas.

## 5. Falla: el paso paralelo

**Contraejemplo (probado a mano y por cómputo).** $N=U_{3,4}$ con pesos $(1,1,1,2)$, masa 5, $h=(1,3,3)$.
$T=\{z^2,\,xz,\,xy\}$. Repetir el punto de peso 2 pide $h=(1,3,3,3)$.
Cada cara nueva de grado 3 aporta tantos divisores de grado 2 como variables tiene.
Las imágenes de $xz$ y de $xy$ aportan 3 divisores sólo si son $x^2z$ y $x^2y$: $\{x^2,xz,xy\}$. En otro caso aportan 4 o más.
La imagen de $z^2$ agrega $z^2$. Salen 4 o más divisores. Hacen falta 3. Imposible.
El estado es alcanzable: palabra $p,q,r,p,s$ con $T_4=\{z\}$ y, al insertar $s$, $z\mapsto z^2$ y caras nuevas $xz,xy$.
La variante tipada no lo salva: ninguna firma sirve.

**Qué estados fallan.** Fallan repeticiones de un punto después de insertar otros puntos.
La inserción intermedia eligió caras nuevas que rompen el inflado del punto viejo.
Con pesos uno la falla es rara (35 de 16.251). Los estados que fallan tienen 7 puntos (15) u 8 puntos (20).
En 33 de esas 35, el punto que falla está en rectas de 3 o más puntos; en 23, en tres rectas así.
Con pesos es frecuente (918 de 12.810). Aparece desde masa 5 y desde 4 puntos.
El punto que falla tiene peso 1 (334), 2 (466) o 3 (118). En 436 casos no está en ninguna recta de 3 puntos.
Las 133 trabas de las pilas voraces son todas de este tipo.
Esto coincide con `../general/RESULTADO.md` ("todo certificado se infla en todo punto" es falso).

**Consecuencia.** La forma fuerte por estados es falsa. No refuta T por órdenes.
El invariante debe guardar, para cada punto presente, una partición monótona con (C1) y $H_{\Gamma\cap Y}=H_{N/p}$.
El paso de punto nuevo debe conservarla. Ese es el problema abierto central (sección 7).

### 5 bis. Primer invariante candidato: estados buenos (`inv.py`)

Un estado es **bueno** si todo punto presente admite un paso paralelo.
Pregunta: desde un estado bueno, ¿algún paso válido llega a un estado bueno?
Muestra: 259 estados de pilas voraces (4 a 6 puntos, pesos ≤ 3, masa ≤ 9). Buenos: 223. No buenos: 36.

| Elemento nuevo | Con sucesor bueno | Sin sucesor bueno | Indecisas |
|---|---:|---:|---:|
| Punto nuevo, $d=0$ | 223 | 0 | 0 |
| Punto nuevo, $d=1$ | 668 | 0 | 1 |
| Punto nuevo, $d=2$ | 284 | 0 | 0 |
| Punto nuevo, $d=3$ | 48 | 0 | 0 |
| Paralelo | 1.004 | **23** | 0 |

Registros: `registros/inv_21.txt`, `registros/fallas_inv_21.txt` (los 23 casos).
Lectura (**evidencia**). Un punto nuevo siempre se pudo insertar sin romper el inflado de los demás.
Lectura (**falso**). "Bueno" no es invariante: en 23 casos todo paso paralelo válido deja algún punto sin inflado.
Ejemplo: 5 puntos, recta $\{2,3,4\}$, pesos $(1,1,1,2,3)$, $T=\{yz^4,\,y^4z,\,y^5,\,x^2z^3,\,x^3z^2\}$, repetir el punto 0.
El invariante correcto debe mirar más de un paso paralelo hacia adelante. Candidato: (I1) a (I3) de `../general/RESULTADO.md`.

## 6. Corolario para matroides (condicional)

**Si** E(d) vale por estados para $d\le D$ con pesos uno (evidencia para $D=3$), **entonces**:
toda $N$ simple con un orden donde cada punto entra en a lo sumo $D$ rectas con dos o más puntos anteriores tiene pila tropical.
Con $D=1$ la clase es: extensiones principales iteradas (cada punto entra libre en el plano o libre en una recta ya generada).
Contiene a las transversales de rango 3 simples (vértices primero). Amplía el caso de Oh restringido a pesos uno.
Con $D=3$ cubre todo orden de toda $N$ simple de hasta 8 puntos, Fano incluido.
Con pesos arbitrarios el corolario **no sale**: E(par) es falso por estados.
Probado hoy sin condición: sólo el Teorema A, las Proposiciones B y C y el Corolario D.

## 7. Qué queda abierto

1. E(0) para todo estado con pesos ≥ 3 (criterio de la Proposición A′; 2.531 de 2.531).
2. E(1), E(2), E(3) por estados: sin fallas. Falta una firma explícita no de eje para E(1) con $|L|\ge3$.
3. Invariante para el paso paralelo. "Bueno a un paso" no alcanza (sección 5 bis).
   Problema: hallar una clase de estados cerrada por algún paso de cada tipo, con (I1) a (I3) para cada punto presente.
   Prueba sugerida: medir el punto fijo mayor de "todo elemento tiene un paso hacia la clase" en masas chicas.
4. Medir si los estados alcanzables tienen un generador por recta, de grado $n-w(L)$.
5. Probar E(0) y E(1) para todo certificado. Los datos de la sección 2 bis no muestran excepciones.

## 8. Programas

| Archivo | Qué hace |
|---|---|
| `ext.py` | Estados por pilas voraces, extensiones con $d$ rectas previas, búsqueda del paso, verificador propio. |
| `exh0.py` | E(0) y E(1) sobre todos los certificados chicos. |
| `inv.py` | Sucesores buenos desde estados buenos. |
| `control_A.py` | Control de las Proposiciones A′, B y C sobre todos los certificados chicos. |

Uso: `python3 ext.py 11 1 100 5 8 unos 9 8`, `python3 ext.py 12 3 100 4 7 pesos 10 8`,
`python3 exh0.py 4 3 9 90`, `python3 exh0.py 5 2 7 90`, `python3 inv.py 21 3 75 4 6 9`, `python3 control_A.py 4 3 8 45`.
Las corridas con límite de tiempo dependen de la velocidad de la máquina. Los conteos pueden variar.
