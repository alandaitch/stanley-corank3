# Revisión de los escalones entre tres pesos

7 de diciembre de 2026. Codex, instancia distinta de la autora de la propuesta. Ningún humano revisó este texto.

**Dictamen.** Pasa por lectura independiente. La comparación requerida es unilateral. La caída hacia cero controla la cara de entrada y puede necesitar una cota más estricta que las demás. Si a divide b se pueden suprimir todas las cotas sobre las caídas.

## Datos y serie

Sean $a<b<A$ los tres pesos. Sea T el conjunto de los dos colores menores, de tamaños $m_a,m_b$, y Q el de peso A. Suponemos que T admite la construcción de [dos pesos](RESULTADO.md) o [cuadrados](CUATRO.md), y que toda recta mixta entre Q y T de al menos tres puntos consta de un punto de Q y dos de T. Las rectas internas de Q son libres. Usamos la orientación de [COLORES](COLORES.md), con a antes que b en el eje z.

Por cada centro de Q se prescribe una cantidad entera $0\le r\le\min(m_a,m_b)$ de parejas ab. Basta conservar su suma y exigir
$$\sum_r\left\lfloor\frac{m_a-r}{2}\right\rfloor\ge N_{aa},\qquad
\sum_r\left\lfloor\frac{m_b-r}{2}\right\rfloor\ge N_{bb},$$
donde se suma una vez por centro, con repeticiones, y $N_{aa},N_{bb}$ cuentan las parejas respectivas en las ternas con Q. En efecto, tras reservar las r parejas ab, los dos cupos son independientes. Se distribuye cada total entre sus cupos enteros. Para la serie de rango dos, fusionar pesos c y e en una lista de masa D resta $Y^{D-c-e}[c][e]$ con $[c]=1+Y+\cdots+Y^{c-1}$. Todas las columnas reciben el mismo factor $Y^{(|Q|-1)A}[A]$ en la serie central. Por tanto basta conservar los tres totales. No se necesita realizar las nuevas asignaciones como incidencias de un matroide.

## Comparación de extremos

Escribimos $L=m_a a$, $D=L+m_b b$, $c=a+b$. En cada columna se colocan primero los sueltos a y las parejas aa, luego las r parejas ab y al final los sueltos b y las parejas bb. Escribimos $P_r(z)$ para el primer extremo estrictamente posterior a z, contando D. Los empates en r permiten distribuciones internas distintas. El tramo de parejas ab es
$$I_r=[F_r,E_r)=[L-ra,L+rb).$$

Ordenamos las columnas por r no creciente. Agregamos para la comparación final una lista de letras individuales en orden creciente, con $s=0$. Para dos listas consecutivas, sea $d=r-s\ge0$. Si $d\le1+\lfloor b/a\rfloor$ entonces
$$P_r(z)-P_s(z)\le b\qquad(0\le z<D).$$

- Fuera de $I_r$ ambas listas están en la misma grilla, de paso a a la izquierda o b a la derecha. Las fusiones internas sólo pueden saltar un corte de esa grilla. Esto incluye $r=s=0$.
- En $I_s$ hay dos grillas de paso c desplazadas en $da\le c$. Si $d=0$ coinciden. En otro caso la diferencia es $-da$ o $c-da\le b$.
- En $[F_r,F_s)$ hay a lo sumo un paso de la primera grilla mixta. El primer extremo es $F_r+c$ y el de la otra lista es al menos $F_r+a$, porque $F_r$ está en la grilla de a.
- En $[E_s,E_r)$ escribimos $E=E_r$ y elegimos $1\le k\le d$ tal que $E-kb\le z<E-(k-1)b$. Se tiene $P_s(z)\ge E-(k-1)b$ y $P_r(z)\le E-c\lfloor(k-1)b/c\rfloor$. Para $k=1$ basta $P_r(z)\le E$. Para $k\ge2$, $(k-2)a\le b$ implica $\lfloor(k-1)b/c\rfloor\ge k-2$. Luego $P_r(z)\le E-(k-2)b$, como se necesitaba.

## Cierre y última cara

La ganancia de altura al pasar de r a s es $P_r-P_s$, cubierta por la caída A. Para entrar en el último perfil desde T se necesita una verificación distinta. Sea $P_0$ el extremo de la lista individual. La altura de la proyección de T es a lo sumo
$$\max(0,D-P_0(z)-b).$$
En la letra a de índice i desde cero, la cuadrícula central tiene altura a lo sumo $(m_b-1)b+(m_a-1-i)a$. La pieza del color a dilatada tampoco supera esa cantidad, por el grado unitario. En el tramo de b sólo interviene la pieza de dicho color, con altura a lo sumo $\max(0,(m_b-2-j)b)$ en la letra j. Las rebajas de cuadrados sólo reducen alturas. Así $P_r-P_0\le b$ basta para recibir T, pues $D-P_r\ge0$. La otra cara, la pureza y las piezas trasladadas siguen por el apartado 2 de COLORES. El argumento no exige conservar el invariante de su apartado 3.

## Variante por divisibilidad

Sea $g=\gcd(a,b)$. Dentro de $I_r$ el extremo $P_r$ avanza a lo sumo c desde z y ambos extremos están en la grilla de paso g. Como $P_s(z)>z$, se obtiene $P_r-P_s\le c-g$ para cualquier caída. Fuera de ese tramo sigue valiendo la cota b. Si $A\ge a+b-g$, basta controlar la caída final a cero. Si $a\mid b$, incluso para esa caída se tiene $c-g=b$, de modo que se admiten todas las ternas consideradas sin condición adicional sobre r.
