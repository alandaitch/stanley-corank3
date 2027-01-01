# Cambiar el rayo final en el algoritmo con créditos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Cualquier rayo final

Usamos la notación de [CREDITO_RAYOS](CREDITO_RAYOS.md). Las rectas por el punto distinguido tienen tamaños sin él $g_1\ge\cdots\ge g_t$. Sea $f$ cualquier índice. Tomamos
$$
 r=g_f,\quad k=W-r,\quad h=\max_{j\ne f}g_j-1,\quad
 z_i=\sum_{j\ne f}(g_j-i)^+ \quad (1\le i\le h).
$$
Ahora hay $r$ filas de largo $k$. Sean $f_i$ las filas libres por orden decreciente desde el índice cero. Conservamos las demandas $E_i$, su número $J=H-2$ y la cantidad $e$ de rectas exteriores. Si $J=0$, basta la pared de unidades.

**Teorema.** Para $J\ge1$ sea $b$ el mayor índice con $E_i\ge f_i$ en la primera ronda, o cero si no existe. El criterio (F) y su mejora valen con este rayo final y los parámetros nuevos. En particular, basta $b=0$ o bien, con $b>0$,
$$
 e\ge\kappa+\Phi_b(h)+\binom J2+\sum_{j=0}^{J-1} Z(j).
$$
La conclusión es Stanley con peso común exterior y peso excepcional arbitrarios, ambos enteros positivos. Cada término se calcula para el mismo rayo final.

*Prueba.* Por [RY, Lema 5(a–c)](../../avances-2026-11-29/rayos/RESULTADO.md), el área y la cota de incidencias siguen valiendo. La exterior máxima toca cada rayo en a lo sumo un punto. Luego $t\ge H$, $k\ge h+1+t-2\ge h+J+1$.

El único uso del tamaño máximo en el criterio fue garantizar las filas superiores. Como en [RALO_GENERAL, §1](../h-salto/RALO_GENERAL.md), el mayor hueco, si existe, es $z_1=k-t+1\le k-J-1$. Por eso están disponibles todas las longitudes de $k-J$ a $k-1$ junto con $r\ge1$ copias de $k$. En la primera ronda
$$
 f_i=k-(i+1-r)^+\ge k-i\quad(0\le i\le J).
$$
No se desperdicia por huecos en este tramo. La [prueba de las diferencias](REVISION_CREDITO_VIDA.md) y la [cuenta de cargos](REVISION_CREDITO_FLUJO.md) se conservan. La torre no creciente de RY y la dilatación funcionan con cualquier rayo final. $\square$

El corolario de CREDITO_RAYOS con $g_2-g_4$ sigue usando el rayo mayor. Esa elección interviene en sus cotas para $h$ y $Z(j)$.

## 2. Cuando el prefijo inicial tiene a lo sumo un nivel

**Corolario.** Supongamos $3\le H\le g_2+1$. Elegimos $f=3$, que existe porque $t\ge H$. Basta $b\le1$, sin cota de tamaño. Con $J\ge2$ esta hipótesis equivale a $E_2<k-(3-g_3)^+$. Con $J=1$ es automática. Más generalmente, sirve cualquier $f\ge3$ cuyo propio prefijo tenga $b\le1$. Para el test con $E_2$ se sustituye $g_3$ por $g_f$.

*Prueba.* En la primera ronda las demandas bajan al menos uno por nivel y las filas bajan a lo sumo uno. De ahí la equivalencia. Basta tratar $b=1$. Escribimos $E_2=0$ si falta. En cualquier caso $E_2<f_1$. El primer nivel paga $f_1$ y queda
$$
 E_1-f_1\le e-1
$$
porque $E_1-E_2$ cuenta las exteriores de al menos tres puntos. Al estimar los saltos estrictos $f_0>f_1$ contamos aparte la primera ronda. Por la suma de impares en las demás rondas, podemos usar $1+\lfloor\sqrt{e-1}\rfloor=\lceil\sqrt e\rceil$ en vez de $\kappa$.

Aquí $h=g_1-1$ y $\Phi_1(h)=g_1-1$. Quitados los $g_1-g_2$ huecos menores, los restantes están separados por al menos dos, gracias a los rayos primero y segundo. Así $Z(j)\le g_1-g_2+1+j$. Como $J\le g_2-1$,
$$
 \Phi_1(h)+\binom J2+\sum_{j=0}^{J-1}Z(j)
 \le g_1-1+J^2+J(g_1-g_2)
 \le g_2(g_1-1).
$$

Los pares entre los dos primeros rayos dan $g_1g_2$ exteriores distintas. Por un punto del tercero salen $g_1$ exteriores hacia el primero. A lo sumo $g_2$ de ellas cortan al segundo. Así $e\ge g_1g_2+g_1-g_2$. El entero $x=e-g_2(g_1-1)$ cumple $x\ge g_1$ y
$$
 x^2-e=x(x-1)-g_2(g_1-1)\ge0.
$$
Queda $x\ge\lceil\sqrt e\rceil$, como se necesitaba. $\square$

## 3. El costo de insistir en el rayo mayor

Sea $q\ge7$ primo. Tomamos en el plano afín sobre $\mathbb F_q$ las dos verticales completas $x=0,1$ y un solo punto $(x,0)$ en cada una de las otras $q-2$ verticales. Sumamos el punto de la dirección horizontal. El punto distinguido es el de la dirección vertical.

Los rayos tienen tamaños $q,q$ y $q-1$ unos. Entre ellos se cuenta el rayo unitario de la recta del infinito. Las exteriores son las $q^2$ gráficas $y=ax+c$ restringidas, incluyendo el punto horizontal cuando $a=0$. Cada una contiene los puntos correspondientes de las dos verticales completas. La horizontal $y=0$ mide $q+1$. Hay $(q-1)(q-2)$ gráficas no horizontales con raíz fuera de $0,1$ y $q-1$ horizontales restantes. Son $(q-1)^2$ ternas. Las otras $2(q-1)$ son pares.

Resultan $J=q-1$, $E_1=q(q-1)$ y $E_i=q-i$ para $2\le i\le J$. Con cualquiera de los dos tamaños finales se tiene $b=1$, $\kappa=q-1$ y $h=q-1$.

- Con final de tamaño $q$ queda $k=2q-1$. Los huecos son $1,\ldots,q-1$. El presupuesto mejorado de §1 pide $3q(q-1)/2>q^2$.
- Con final de tamaño uno queda $k=3q-2$. Los huecos son $2,4,\ldots,2q-2$. Aquí $Z(j)=j+1$ para $0\le j\le q-2$. El presupuesto pide $q^2-1$.

Este ejemplo separa las dos elecciones en el criterio. Ya se obtenía H por RY, Corolario 19, con $H_2=3$, rayo final unitario y $\theta=2$. Los dos presupuestos son cotas suficientes. Que falle uno no implica que su algoritmo se detenga sin filas.

**Revisión.** Dos instancias de Codex revisaron el cambio de rayo. Una de ellas comprobó también el corolario y la cuenta de las gráficas. Las revisiones fueron de la misma familia de modelos.

**Comprobado.** En [credito_rayos.py](credito_rayos.py), el último bloque reconstruye ambas elecciones para los primos 7, 11, 13 y 17. Contrasta los dos presupuestos mejorados con §3. Las dos elecciones terminaron en cada caso, incluso aquella donde la cota no alcanza. Para pesos 1, 2 y 5 en el centro se verificaron cierre, pureza y serie de 24 ideales completos con 211.416 monomios en total. Esto incluye repeticiones entre ideales.
