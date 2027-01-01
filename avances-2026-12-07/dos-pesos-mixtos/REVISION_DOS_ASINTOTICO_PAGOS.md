# Revisión independiente de los pagos y la dispersión en dos centros

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** para la reducción y el criterio de pago de [DOS_ASINTOTICO, §§1 a 4](DOS_ASINTOTICO.md). Revisé a mano el conteo de las filas máximas, la vida de los niveles con créditos menores, la uniformidad de los errores en la dispersión y el área en el primer fallo. La restitución de las demandas por parejas y ternas de §5 corresponde a la otra parte de la prueba.

## 1. Régimen que se debe tratar

Si $e$ quedara acotado, la cota de secantes daría $(K-3)(M_*-1)\le e+2$. Como $M_*\ge2$, quedaría acotado $K$. La cuenta de pares con hasta $e+2n+1$ rectas lo impide. Si $n/e$ no admitiera una cota inferior positiva a partir de algún índice, habría una subsucesión con $n=o(e)$, excluida por [DOS_RALO](DOS_RALO.md).

Con $K/x\to\infty$ la misma desigualdad de secantes da $M_*=o(x)$. Después de reservar las dos paredes la condición de primeras filas se cumple por las $K-2$ copias máximas. El margen es $e'-o(e)$, y en [PAREJAS_TARDIAS, §3](PAREJAS_TARDIAS.md) tanto las partidas cuadráticas en $J,h+j$ como $\sqrt{D_1}$ son $o(e)$. Aquí se usa solo $D_1\le e'M_*$, sin cota previa sobre $n$.

Cuando $K=O(x)$, de $n\ge c_0 e$ se sigue $nK+K^2=o(n^2)$. La cota de pares obliga a $n^2=O(e^2)$ y por tanto a $k=\Theta(e)$. Las ordinarias que miden menos de $\epsilon x$ cubren a lo sumo $e'\epsilon^2 x^2/2$ pares. Para $\epsilon$ suficientemente pequeño hace falta una cantidad de orden $e$ de las demás, porque cada una cubre a lo sumo $O(x^2)$ pares. Así $D_1,D_2$ tienen orden $x^3$.

## 2. Reservas de la primera ronda

En cada pared que tenga cadena se duplica $z_2$. Para una familia con $z_1\ge k-2K$ vale $z_1-z_2\ge z_1/K>20$ para índices grandes. Como $z_1\le k$, aun la mayor etiqueta real está por debajo de $k-20$ en esa familia. La misma separación vale entre etiquetas originales consecutivas mientras la superior sea al menos $k-2K$.

Si en la asignación a las dos paredes se tocara $k$, el primer bloque consecutivo que lo alcanza tendría longitud $l\le2K$. Los pedidos allí serían al menos $k-l+1$ por estar libre el largo anterior. Tendríamos $l\ge21$ y a lo sumo $4+2l/20<l$ pedidos, incluidas las dos duplicaciones. Esto descarta la colisión con $k$. El prefijo ordinario usa aparte $t+1$ copias de $k$ y las salidas requieren como máximo $J-t$. Las copias bastan por $K\ge J+2$, incluso si algunas salidas usan filas máximas.

La cuenta de coste usa para cada lista el libre de índice igual al pedido y, para la repetición del mayor, el libre de índice siguiente. En particular la duplicación de la primera lista cuesta una unidad. La segunda se desplaza en total a lo sumo $hj+1$. La tercera tiene pedidos distintos y se desplaza a lo sumo $J(h+j)$. La regla de la menor fila suficiente minimiza la suma. La truncación a $k$ solo la disminuye. La disminución $S$ respecto de los pedidos originales y el sobrecoste $C$ respecto de los pedidos nuevos llevan signos opuestos. El prefijo no desperdicia área. Las rebajas de orden $e$ en niveles uno y dos conservan el pago $k$ y dejan el margen $e'+S-C+2\delta_1+\delta_2$.

## 3. Crédito y desperdicio regular

Para un nivel $i\ge2$ con resto positivo, el pago inicial fue $k$ y también lo fue el del nivel anterior. No hay pérdida inicial de diferencia. Si después hubo $l$ pagos menores que $k$, en cada una de esas rondas el número de filas era a lo sumo $u_i+i$. En efecto $u_i\ge\min(k,f_{q'}+q'-i)$ y solo se repite la longitud máxima. Cuando faltan $s$ pagos de esos $l$, incluida la ronda actual, quedan al menos $(i+1)s$ filas. Con el testigo $v$ de (N3) resulta
$$
 l+(i+1)\binom l2<\nu_i-k\le\binom v2-iv.
$$
Si $j=v-2i$, el lado derecho es $v(j-1)/2$. Es positivo, así que $j\ge2$. Al sustituir $l=j+1$ el lado izquierdo supera ese límite en
$$
 j+1+\frac{ij(j-1)+2i+2j}{2}.
$$
Por tanto $l\le j$. El descenso total de la diferencia es a lo sumo $l+i-1-d_i$. Como $v$ no supera la diferencia inicial, el resto de nivel $i-1$ supera al de $i$ por al menos $i+1+d_i$. Esto se prueba antes de pedir las filas de la ronda siguiente. Hacia atrás desde $q'$ alcanza para todos los pagos y conserva el orden de los restos. El sufijo tiene pedidos menores que las filas de sus índices y las salidas caben por intercambio. Si el primer nivel sale se dispone también de la fila cero. El recorte de todos los ceros terminales asegura que cada nivel activo sea positivo.

En una ronda con $q'\ge i$, la pérdida $f_{i-1}-u_{i-1}$ más el débito de la frontera $i$ es $(f_{i-1}-u_i-1)^+$. No supera $f_i-u_i+(f_{i-1}-f_i-1)^+$. Una pérdida positiva exige agotar el crédito de la frontera. Las rondas con $q'=i-1$ dan pérdida cero allí. Sumando se obtiene la recurrencia de §3 con $i-1$ como crédito. Cada intervalo estricto entre dos filas libres consecutivas retiradas juntas contiene solo huecos o reservas. No vuelve a usarse en otro prefijo regular porque todas las filas superiores se retiran. El total $G$ es $O(x)$.

La envolvente por partes positivas es convexa y creciente. Poniendo toda la masa $G$ en una frontera, tras $r$ pasos el débito acumulado antes del truncamiento es al menos $1+\cdots+r$. Quedan $O(\sqrt G)$ términos positivos acotados por $G$, aun al duplicar el primero. Las rondas con $f_0>f_1$ pagan al menos los impares sucesivos en orden inverso por el mismo recuento de filas. El coste regular total es $O(x^{3/2}+x)=o(e)$.

## 4. Dispersión de los pedidos posteriores

Fijé una longitud $Bx$ y permití que el intervalo variara en cada índice de la sucesión. Si contiene al menos $\gamma x$ pedidos en una subsucesión, se puede omitir el primer nivel duplicado y todos los niveles por debajo de $\epsilon x$ con $0<\epsilon<\gamma/2$. Cada nivel sale una sola vez. El número $m_i$ de rondas regulares del nivel $i$ es a lo sumo $O(x)$ porque cada una consume al menos $\epsilon x$ de las $O(x^2)$ filas. La salida ocurre en la ronda $m_i+1$. Por la separación de §3, en el intervalo hay a lo sumo $1+B/\epsilon$ pedidos con ese mismo $m_i$.

Conservando uno por cada $m_i$, al crecer $i$ los $m_i$ decrecen estrictamente. Las diferencias consecutivas de índices y las de rondas son enteras positivas y sus sumas son $O(x)$. Descartando las diferencias cuya suma supera una constante suficientemente grande, todavía quedan $\Omega(x)$ pares. Algún par de incrementos fijos $d,l\ge1$ se repite $\Omega(x)$ veces, tras pasar a una subsucesión. No se exige que esos pares sean disjuntos.

Para revisar el error de (3), en una ronda en que el nivel $i$ es regular escribí
$$
 P_r-u_i-i=(f_0-f_i-i)+(f_i-u_i).
$$
En el primer término hay una unidad positiva por cada longitud ausente entre las filas $0,i$, y una negativa por cada empate entre ellas. Para este $i$ los intervalos abiertos de distintas rondas son disjuntos porque siempre se retiran las primeras $i+1$ filas. Los empates solo se dan en $k$ y consumen copias distintas. En el segundo término la recurrencia acota $f_i-u_i$ por la suma de los saltos por encima de uno entre $i$ y $q'$. También se retiran simultáneamente todas esas filas. El número total de longitudes ausentes es $O(x)$ y el número de copias de $k$ es $O(x)$. Luego la suma de errores absolutos sobre todas las rondas de cualquier $i$ elegido es $O(x)$ con la misma constante. En la primera ronda se puede contar directamente el error $-i$, pues el pago fue $k$. Los índices elegidos exceden dos para índices grandes y sus demandas originales no sufrieron rebaja.

Así (3) vale uniformemente. En (4) el cambio de $im_i$ es de orden $O(x)$ porque $d,l$ son fijos. Los pedidos seleccionados difieren en a lo sumo $Bx$. El primer miembro de (4) es una suma de $d$ diferencias originales no crecientes. El segundo contiene las últimas $l$ filas máximas antes de la salida más tardía del par, con error $O(x)$.

Entre el primer y el último par con esos incrementos, los $m_i$ disminuyen en $\Omega(x)$. El nivel del primer par estuvo en los prefijos regulares hasta la última de las rondas comparadas. Por tanto, para cada una de las $l$ posiciones correspondientes, entre ambas rondas se retiraron $\Omega(x^2)$ filas superiores. Descontando las $O(x)$ copias posibles de $k$, cada máximo en el último par es mayor que el correspondiente del primero en $\Omega(x^2)$. Esto contradice la monotonía del primer miembro. El uso de incrementos fijos y el error uniforme son necesarios en este paso.

## 5. Coste terminal

Cada desplazamiento individual es $O(x)$ porque entre el pedido y la menor fila suficiente solo hay longitudes retiradas por reservas o huecos. La segunda copia de un pedido duplicado puede contar la primera como reserva. Un obstáculo solo recibe cargos de un intervalo de ese orden. La dispersión uniforme da $o(x)$ cargos por obstáculo. Como hay $O(x)$ obstáculos, las salidas cuestan $o(e)$.

Al primer fallo, la longitud máxima libre es $O(x)$ al contar todas las longitudes menores disponibles o retiradas por reservas y huecos. Si quedan $p'$ niveles activos hay a lo sumo $p'$ filas. La demanda pendiente está acotada por $O(x^2)$ por el margen y el desperdicio. Pero las diferencias ya probadas dan una demanda de al menos $\sum_{i=2}^{p'}(i-1)(i+1)$, de orden cúbico en $p'$. Esto fuerza $p'=o(x)$. El área libre y el desperdicio de la continuación suman entonces $o(e)$, incompatible con $M\ge\eta e$. El criterio de pago queda justificado.
