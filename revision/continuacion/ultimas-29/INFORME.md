# Revisión de tres notas: extensión, grobner, inflado

Fecha: 29 de noviembre de 2026, 06:54 a 07:10 UTC. Revisor independiente. No edité las notas.
Rutas relativas a esta carpeta. Programas propios: `a_contra.py`, `a_prop.py`, `b_grob.py`, `c_ctrl.py`.

## Tabla de veredictos

| Nota | Enunciado | Veredicto |
|---|---|---|
| extensión | Lemas 3.1 y 3.2 (base de A′) | probado |
| extensión | Proposición A′ (criterio exacto del paso de eje) | probado |
| extensión | Teorema A (E(0) con pesos ≤ 2) | probado |
| extensión | Proposición B (E(1) con w(L)=2 y demás pesos ≤ 2) | probado |
| extensión | Proposición C (repetir el punto insertado) | probado |
| extensión | Contraejemplo a E(par): U_{3,4}, pesos (1,1,1,2), T={z²,xz,xy} | correcto: E(par) es falso. Estado alcanzable. Prueba a mano: probado salvo detalle (ver A.5) |
| grobner | Teorema 1 (E2): U_{3,4}, pesos (1,2,2,2), char ≠ 2, ningún in(K) puro | probado salvo detalles (ver B.1) |
| inflado | Lema N (i) a (iv) | probado |
| inflado | Corolario N | probado salvo detalle: falta la hipótesis "Γ certifica S" |
| inflado | Proposición 4 | probado salvo detalle: la prueba supone sector 3 vacío |
| inflado | Lema 5 | probado |
| inflado | Teorema R | probado, condicionado al Teorema 1 de `WEIGHTED_RESULTS.md` (no lo revisé) |

## A. Nota de extensión

**A.1 Lema 3.1.** Revisé la serie de generadores y el cambio $t=(1-y)/y$. Correcto.
Las clases paralelas en $R$ no generan. Los lazos no cambian la serie. Correcto.

**A.2 Lema 3.2.** Revisé las dos inclusiones. El caso $k_0=0$ usa $A_0=0$. Correcto.
Los generadores $g_k$ forman una escalera. Los mínimos comunes de vecinos tienen grado $n$. El numerador coincide con el Lema 3.1.

**A.3 Proposición A′.** La partición de eje es monótona. (C1′) es trivial. (C2) es vacía porque $z\ge1$ contra $z=0$.
El Teorema 2.3 da $H_{\Gamma'}=yH_\Gamma+H_{\Gamma_0\cup\Delta_\pi}$. La identidad de un elemento vale: $e$ no es colazo.
$H_{\Gamma_0\cup\Delta_\pi}=H_{\Delta_\pi}$ equivale a $\Gamma_0\subseteq\Delta_\pi$. Por clausura de $\Gamma$, eso equivale a "ningún $g_k\in\Gamma$". Correcto.
Los exponentes de las caras nuevas son ≥ 0. Las caras nuevas no chocan con $t+e_3$. La cantidad $|V|=m-1$ coincide con $d_e-1$.
**Teorema A** sale directo: $\deg g_k=n-a_{\pi(k)}>n-3$.
**Proposición B** usa la misma prueba con las clases de $R$: $L$ de masa 2 y los puntos fuera de $L$. Correcto.
**Proposición C.** (C1) es trivial con el eje. $\Gamma'\cap Y=\Delta_\pi$ cuando el paso es válido. Los lazos de la contracción no cambian $H$. Correcto.

**A.4 Control propio (`a_prop.py`).** Geometrías de 4 puntos: $U_{3,4}$ y casi-haz. Pesos ≤ 3, masa ≤ 7. Todos los certificados.
Recta previa: ninguna o una recta cualquiera. Todo orden $\pi$ de las clases. Corrida cortada a 150 s.
- Casos: 107.352. El criterio de A′ y el verificador directo coinciden en todos. Criterio verdadero: 73.216. Falso: 34.136.
- Proposición C con $k=1,2$: 146.432 de 146.432.
- Casos de la Proposición B: 3.042 de 3.042 válidos.

**A.5 Contraejemplo a E(par).** Reconstruido a mano y por cómputo (`a_contra.py`, `a_contra.log`).
- $h(1,1,1,2)=(1,3,3)$ y $h(1,1,1,3)=(1,3,3,3)$, por conteo de conjuntos generadores. $T$ certifica: $H_T=(1,3,3)$.
- Un paso paralelo tiene $V=\emptyset$. No depende del punto repetido. Hay 11 firmas monótonas. Ningún $T'$ da $H=(1,3,3,3)$.
- Prueba a mano propia. Toda imagen de $xz$ tiene a $xz$ como divisor. Toda imagen de $xy$ tiene a $xy$. Toda imagen de $z^2$ tiene a $z^2$.
  La imagen de $xy$ agrega siempre otro divisor: $x^2$, $y^2$ o $yz$. Salen 4 divisores o más. Hacen falta 3.
- Detalle en la nota: la frase "aportan 3 divisores sólo si son $x^2z$ y $x^2y$" es falsa tal cual.
  Con $xz\mapsto xyz$ y $xy\mapsto xyz$ aportan 3 divisores. Ese caso falla porque las dos caras coinciden y $|T'|<3$. La conclusión vale.
- Alcanzable. Palabra $p,q,r,p,s$. $h(N_4)=(1,1)$ y $T_4=\{z\}$ certifica.
  Al insertar $s$ ($d=0$): $z\mapsto z^2$ y $V=\{xz,xy\}$. Ambas cumplen la regla de la recta. $T_5$ certifica.
- Dato extra: repetir un punto de peso 1 desde ese estado sí tiene paso (5 pasos válidos). La falla es del punto de peso 2.
- La falla no refuta la Conjetura T: otra elección al insertar $s$ puede salvar la palabra (20 estados $T_5$ posibles desde $\{z\}$).

## B. Nota de grobner: Teorema 1

**B.1 Revisión paso por paso.**
1. $\mathrm{LM}(\ell f)=v\,\mathrm{LM}(f)$ y la multiplicación por $\ell$ es inyectiva. $\mathrm{in}(K)_3=v\,\mathrm{LM}(Q)$. Correcto.
2. $\mathrm{in}(K)+(v)\subseteq\mathrm{in}(K+(\ell))$. Correcto. La cuenta "$5-\dim K'_4$" usa un hecho estándar no escrito:
   $\mathrm{in}(K+(\ell))=(v)+\mathrm{in}(K')$, con el orden inducido en $F[s,t]$. Vale: los pares de $\ell$ con elementos sin $v$ tienen líderes coprimos.
3. Correcto. Rehíce: $u_3$ necesita $a\ge2$, $b\ge1$, $c\ge1$; entonces $u_3=v^2st$. Los dos cuárticos binarios son $s^3t$ y $st^3$.
   La igualdad en el paso 2 sale de "estándar de $K+(\ell)$ ⊆ estándar de $K$ sin $v$".
4. $z^2$ es el cuádrico mínimo en todo orden monomial. El elemento de $Q$ con líder $z^2$ es $cz^2$. Correcto.
   En char ≠ 2, $f^2\in Q$ fuerza un solo coeficiente no nulo. Correcto.
5. Correcto.
6. Correcto salvo un detalle. $\lambda=\sqrt{-\gamma/\beta}$ puede no estar en $F$. Hay que factorizar en la clausura algebraica. El argumento no cambia.

Hecho implícito: la prueba usa $h_3=7$ y $h_4=3$ sobre todo cuerpo de char ≠ 2. Lo probé a mano en toda característica.
Con $\ell_2,\ell_3,\ell_4=X,Y,Z$ y $\ell_1=aX+bY+cZ$, $abc\ne0$: $\dim\ell S_1Q=9$.
Si $\alpha X^2Y^2+\beta X^2Z^2+\gamma Y^2Z^2\in\ell S_1Q$, restringí a $\ell=0$. Los coeficientes de $X^4$, $Y^4$ y $X^2Y^2$ dan $\beta=\gamma=\alpha=0$. Entonces $\dim K_4=12$.

**B.2 Control propio (`b_grob.py`, `b_grob.log`).** Cuatro puntos al azar en posición general (equivale a un cambio lineal al azar).
Órdenes: lex y degrevlex en las 6 permutaciones de variables. Eliminación exacta propia.

| Campo | Marcos | Hilbert = (1,3,6,7,3,0) | Pares (marco, orden) puros |
|---|---:|---:|---:|
| $\mathbb F_5$ | 200 | 200 | 0 de 2.400 |
| $\mathbb F_7$ | 200 | 200 | 0 de 2.400 |
| $\mathbb F_2$ (control) | 20 | 20 | 240 de 240 |

El control de char 2 coincide con E3 de la nota.

## C. Nota de inflado

**C.1 Lema N.** (i): $f_1,f_2$ crecientes sin empates. Correcto.
(iii): $Y_2$ tiene un punto por grado por la inyectividad de $\psi$. $P\subseteq Y_2$ por el argumento de instantes. Correcto.
La primera salida del camino es la muesca: revisé las cajas $j-1$ y $j$, con los bordes $j=1$ y $j=r$. Correcto.
(ii): el caso malo lleva a una salida por la izquierda en $(m_1+1,y)$. La columna $L_{j-1}$ tiene altura $W'-L_j$. La contradicción es correcta.
Las esquinas de cada piso son caras: una celda arriba tendría grado $d+1$.
(iv): conos de grado $W-g_i$, cortes en grado ≥ $W$, diferencias primeras. Los valores $c_z=1$ caen fuera del rango. Correcto.

**C.2 Corolario N.** El enunciado no pide que $\Gamma$ certifique $S$. El Corolario 2.2 lo necesita. En el Teorema R esa hipótesis sí está.

**C.3 Proposición 4.** La cota "a lo sumo $h$ celdas de grado $h$" usa $Y=Y_2\times\mathbb N$, o sea sector 3 vacío.
Existen particiones monótonas independientes de $z$ con sector 3 no vacío. Ejemplo: sector 3 en las celdas $(0,0,z)$.
En ese caso $(0,0,h)\notin Y$ y la cota cae. Lectura correcta: "independiente de $z$" = camino plano. Con esa lectura la prueba vale.
También pide $K\ge3$ para aplicar $h=k\le W-2$ a D′.

**C.4 Lema 5.** Revisé que $\ell_i\cap L=\{p\}$. Los $g_i$ puntos de $\ell_i\setminus p$ son centros. El bloque de $p$ mide $g_i,\dots,1$. $W-h=|L|-1$. Correcto.

**C.5 Teorema R.** Composición correcta de Teorema 1 (externo), Lema N, Lema 5 y Corolario N. No revisé el Teorema 1 de `WEIGHTED_RESULTS.md`.

**C.6 Control propio (`c_ctrl.py`, `c_ctrl.log`).** 30 pares $(S,p)$ al azar del catálogo: 6 de 5 puntos, 10 de 6, 14 de 7.
Sólo tomé de `geom.catalogo` las rectas largas. La búsqueda de pila es propia: centros fuera de $L$, bloques por rectas del centro, pisos con dos partes o más, anidamiento por celdas y cadena de muescas del bloque de $p$.
Verifiqué: ideal de orden, pureza, cadena, (N1), camino propio por las muescas, $T^{(a-1)}$ y $H$ contra $h$ por conteo de conjuntos generadores, $a=1,2,3$.
Resultado: 30 de 30 completos. Rectas finales de 2 a 6 puntos. Ninguna falla.
Observación: mi búsqueda sólo pide anidamiento. El certificado para $a=1$ salió igual en los 30. Es evidencia a favor del Teorema 1 externo en este marco.

## Qué no revisé

- El Teorema 1 de `WEIGHTED_RESULTS.md` y la Proposición B′ de la nota de extensión (fuera del encargo).
- Los conteos de las secciones 2, 5 y 5 bis de extensión y las secciones 3 a 6 de grobner.
