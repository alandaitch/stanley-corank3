# Revisión independiente del criterio de la exterior mayor y el segundo rayo

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [SALIDAS_H, §§2 a 5](SALIDAS_H.md) a mano. La implicación con $H\le g_2+1$ no requiere cómputo ni umbral de tamaño. Para $H>g_2+1$ la cota previa al cierre sigue disponible. El argumento de §5 no cubre automáticamente ese otro régimen.

## 1. Dos elecciones distintas del rayo final

Adopto los símbolos de la nota. Con $Q$ colineal basta el producto de [ASINTOTICO](../h-salto/ASINTOTICO.md). Para $H=2,3$ se aplica el Corolario 20 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md), junto con la dilatación de ASINTOTICO. Supongo $H\ge4$.

La fila superior de índice $i\le J$ del tablero con final cuarto mide $W-\max(g_4,i+1)$. Esto resulta de [FINAL_RAYOS, §1](FINAL_RAYOS.md). Por el descenso estricto de las demandas iniciales, si la comparación es favorable en $b$, también lo es en todos los niveles anteriores.

Para comprobar la reducción hay que volver al primer rayo como final en RY. Si $A\ge H$, el Corolario 18 usa el umbral $W-A$. Si $A<H$, el Corolario 19 permite $\theta=H-1$ y usa el umbral $W-H$. En cualquiera de los tests, la primera opción alcanza cuando, excluido el rayo mayor, queda a lo sumo un rayo con tamaño $\ge i+2$. En caso contrario $A\ge C\ge i+2$. Para $i\le b$ se tiene $E_i\ge W-A$, pues $i+1\le A$. En el segundo test, el cambio de la demanda exterior al sustituir la recta de tamaño $H$ por el primer rayo es $A-H$. El sumando de los otros rayos es no negativo. Por eso vale la segunda opción del test correspondiente.

Solo faltaría un índice entre $b+1$ y $J-1$, con $C\ge i+2$. Podemos suponer $b\ge1$ porque con $b=0$ terminan todas las salidas en la primera ronda. Se obtiene $C\ge b+3$. La cota $e\ge AB+C(A-B)$ distingue exteriores por sus intersecciones, cada una única, con los rayos segundo o tercero. Esas dos familias se separan al excluir en la segunda las que cortan el segundo rayo.

## 2. Cargos hasta un fallo hipotético

Uso las revisiones de [vida](REVISION_CREDITO_VIDA.md) y de [flujo](REVISION_CREDITO_FLUJO.md). El número de rondas regulares posteriores a la primera con $f_0>f_1$ no excede $\lfloor\sqrt{E_1-f_1^{\rm inicial}}\rfloor$. En efecto, cuando quedan $c$ de ellas, incluyendo la presente, hacen falta al menos $2c$ filas y se paga al menos $2c-1$ en el primer nivel. Al sumar se llega a $c^2$. El primer pago fue $f_1^{\rm inicial}$. Se tiene $E_1-E_{b+1}\le b\beta_1$ y $E_{b+1}< f_{b+1}^{\rm inicial}\le f_1^{\rm inicial}$. Contando también el posible salto inicial se obtiene $\kappa_*$.

Después del costo inicial $V$, a cada una de las $n=J-b$ reservas ya creadas se le pueden cargar a lo sumo $b$ unidades. Cada salida posterior consume un nivel. Si una frontera regular cobra $i$ a una de esas reservas, en aquel instante sigue habiendo al menos $i$ niveles activos. No vuelve a haber una fila libre mayor que esa reserva. Si la reserva llega sin ese cargo al fallo, hay a lo sumo tantas filas libres como niveles positivos. El mismo razonamiento da $b-\ell$ para la reserva posterior número $\ell$. Si en el fallo quedan $p'$ niveles positivos, estas últimas reservas contribuyen a lo sumo $\binom b2-\binom{p'}2$.

La numeración de huecos para salidas posteriores y filas libres comienza en $n$, porque las reservas iniciales sí pueden intervenir en esos intervalos. Termina a más tardar en $J-1$. La parte triangular del área libre es a lo sumo $\binom{p'+1}2$. Restar $\binom{p'}2$ deja $p'$, estrictamente menor que la demanda pendiente. El argumento de vida ya da las diferencias antes de pedir la fila faltante.

Para las fronteras regulares se pueden excluir los $A-B$ primeros huecos. Ninguno tiene una fila menor disponible. El costo regular restante por huecos es a lo sumo $\Phi_b(B-1)$, mientras que la parte debida a reservas ya está contada.

## 3. Crédito entre los dos primeros niveles

Escribo $Y=B-1$. Si $\beta_1\ge3B$, al seguir positivo el segundo nivel después de la primera ronda, la revisión de vida da para la cantidad $c$ de sus pagos posteriores menores que $k$
$$
 (3c^2-c)/2<\beta_1^2/2.
$$
En $c=2\beta_1/3$, la diferencia del lado izquierdo menos el derecho es $\beta_1(\beta_1-2)/6>0$. Resulta $c<2\beta_1/3\le\beta_1-B$. Por integridad, el crédito admisible $\beta_1-2-c$ alcanza $Y$.

Tras separar las reservas, la pérdida $U_1$ se anula porque la suma de los huecos cobrados es a lo sumo $Y$. Esto no anula el término de primera frontera $G_1$. De ahí el máximo con $Y$. Para una concentración en $s\ge2$ y $l$ términos positivos en las fronteras restantes, se tiene $s\ge l+2$. La suma de los créditos recorridos por esos términos es al menos
$$
 \sum_{j=1}^l j(2l+3-j)=\frac{2l(l+1)(l+2)}3.
$$
La contribución es a lo sumo $\Phi_b(Y)-Y$ tomando el índice $l+1$. Si no sobrevive el segundo nivel, solo se puede cobrar $G_1$. Queda comprobada (3) en sus dos versiones.

## 4. Primeras salidas

Los pedidos iniciales del sufijo son distintos y positivos. La asignación a la menor fila suficiente tiene costo mínimo en cualquier orden. Si esa fila estaba asignada a otro pedido, se intercambian las filas. Si estaba libre se puede sustituir la elegida por ella. El argumento admite copias de largo $k$.

Para estimar el costo ordeno los pedidos de menor a mayor. Si se asigna $w$ al pedido $\rho$ en la posición $j$ desde cero, sea $x$ el comienzo del intervalo máximo sin longitudes libres que acaba justo antes de $w$. Puede ser $x=w$. En $[x,w)$ cada longitud es un hueco o una reserva. No hay retiradas regulares en el intervalo porque existe la fila libre de largo $w$. Si $x>1$ sigue libre $x-1$, de modo que cada reserva de ese intervalo corresponde a un pedido de al menos $x$. En $x=1$ se usa positividad. Los pedidos que crearon esas reservas son distintos y menores que $\rho$. Por tanto ocupan a lo sumo $\rho-x$ posiciones y también a lo sumo $j$. Se deduce $w-\rho\le Z(j)$. Esta cota ya controla el costo completo de las salidas de esa ronda. No hay que incluir $\binom n2$.

Excluidos los $A-B$ huecos iniciales, cada separación requiere al menos una posición no hueca y, salvo a lo sumo $B-C$ separaciones, requiere al menos dos. Con $j$ posiciones disponibles se admiten a lo sumo $\min(j,\lfloor(j+B-C)/2\rfloor)$ separaciones. Esto da (5). El ahorro al sumar hasta $j=B-2$ es
$$
 \sum_{d=1}^{C-2}\lceil d/2\rceil=\lfloor(C-1)^2/4\rfloor .
$$

## 5. Control algebraico final

El reemplazo de $J$ por $B-1$ usa $H\le B+1$. El costo, aparte de $\kappa_*+P$, se acota por
$$
 (B-1)^2+(B-1)(A-B)-\binom{B-1-b}2-\lfloor(b+2)^2/4\rfloor .
$$
Esto da (6). La parte independiente del incremento admite la cota
$$
 S\ge S_0=\tfrac12B^2+\tfrac12 B-Bb+\tfrac34 b^2+\tfrac52 b+\tfrac34 .
$$
Es legítimo quitar el techo de la raíz en la comparación porque el resto es entero. Para $\beta_1<3B$, completando el cuadrado se obtiene
$$
 S_0-(B+3b)/2
 =\tfrac34\big(b-2(B-1)/3\big)^2+B^2/6+2B/3+5/12.
$$
La parte sin cuadrado supera $2B^{3/2}/3$ por $B(\sqrt B-2)^2/6+5/12$. Alcanza para $\Phi_b(Y)$.

Para $\beta_1\ge3B$, el costo de sustituir $\sqrt{be}$ por $B\sqrt b$ es a lo sumo $(e-B^2)\sqrt b/(2B)$. El incremento disponible lo cubre por (2), pues $(B+C)\sqrt b/(2B)\le C+1$. Con $x=\sqrt b$,
$$
 S_0-Y-B\sqrt b
 =\tfrac12(B-x^2-x-1/2)^2+\tfrac14 x^2(x-2)^2+x(x-1)/2+13/8.
$$
Para el otro término usé $\Phi_b(Y)\le B^{3/2}/2$ y $B\sqrt b\le(B^{3/2}+b\sqrt B)/2$. Resulta
$$
 S_0+Y-B\sqrt b-\Phi_b(Y)\ge
 \tfrac34\left(b-\tfrac23(B+\sqrt B/2-5/2)\right)^2+
 \tfrac16 B(\sqrt B-4)^2+\tfrac5{12}B+\tfrac56\sqrt B-\tfrac73.
$$
Los tres términos finales combinados son positivos desde $B=4$. Por tanto se verifica (6) y el presupuesto de la nota alcanza. La dilatación final solo necesita la pared para la torre no creciente, como en ASINTOTICO, §2.
