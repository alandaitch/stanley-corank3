# Revisión independiente de TRIANGULO_DISPERSO

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [TRIANGULO_DISPERSO](TRIANGULO_DISPERSO.md). Revisé el argumento a mano. Uso el [lema del prefijo ya corregido](PREFIJO_TRIANGULO.md) y la [continuación con crédito](TORRES_DISPERSAS.md). El resultado se refiere a tres centros independientes y $e=o(n^2)$. El umbral es asintótico y uniforme en los pesos.

## 1. Reducción y nuevo origen de pisos

Si $K$ fuera acotado, las restantes y las rectas por centros no cubrirían los pares ordinarios. Para una recta máxima con $t>0$ ordinarios exteriores, cada uno pierde a lo sumo tres enlaces hacia la recta por los centros. Las restantes que tocan la recta, excluida ella misma, se cuentan con la cantidad de puntos exteriores en cada una. La suma de cuadrados no supera $t(t-1)+Kt$. Por Cauchy se obtiene $(K-3)^2t\le e(t+K)$. Con $K/\sqrt e\to\infty$ se tiene $t=o(K)$. En [RECTA_LARGA](../h-salto/RECTA_LARGA.md) el parámetro de los centros sobre la máxima es a lo sumo $2t$. Si los tres centros son exteriores siguen siendo independientes. Valen las condiciones de esa nota desde cierto índice. También cubre $t=0$.

En la otra rama el prefijo tiene $T=H+o(n/K)=o(n)$ pisos. El índice local $s$ corresponde al absoluto $T+s$. Así la masa es $n-T-s=d+k-s$ con $k=n-d-T\sim n$. La tercera pared usa el primer piso absoluto. Para las otras dos torres hay $n-d$ posiciones absolutas, incluso cuando el núcleo omite pisos de masa menor que dos al computar la serie.

Una recta máxima de $R$ es distinta de $pq$ y de los rayos de $P$. Tras quitar su intersección con cada grupo de $P$, si la hay, se tiene $z_2(P)\le\sum(g'-1)^+$. Los grupos reducidos son disjuntos y están fuera de las dos rectas. Su masa total es a lo sumo $n-d-H+1$. Por tanto
$$
 k-z_2(P)\ge H-T-1+(n-d-H+1)/K\longrightarrow\infty.
$$
La misma cuenta vale para $S$. Con $b=(u-2)^+$, la cantidad de entradas bajas de la primera torre es $T-b+k-z_2(P)$. Esto da los $T-b$ lugares de espera y permite reservar un par $1,0$ si quedan valores altos de $P$. En ese caso hay un uno por algún grupo de tamaño al menos tres. Si $u\ge2$ hay además el del grupo de $pr$. Los ceros alcanzan para los unos. El único posible uno aislado al terminar la espera cae en una unidad extrema del piso $T$. Así se respetan tanto la entrada inicial como el descenso de a lo sumo uno. La otra torre admite la misma preparación.

## 2. Demandas, intersecciones y margen

La demanda de nivel $i$ cuenta partes de tamaño al menos $i+1$. La corrección por el prefijo es $\sum_{j>i}c_j$, y la diferencia entre los niveles $i,i+1$ queda en $\gamma_{i+1}-c_{i+1}\ge\eta\beta_i$.

Para (4) fijé las $v=\beta_i$ restantes activas. Ninguna de ellas coincide con las dos rectas descontadas. De cada una sobreviven al menos $|M|-2$ puntos al quitar la unión de ambas. Los puntos sobrevivientes están en un universo de a lo sumo $n-d-H+1$ puntos. Las repeticiones sobre ese universo suman a lo sumo $\binom v2$, pues dos rectas distintas se cortan en a lo sumo un punto. Se deduce
$$
 D_i\le n-d-H+1+\binom v2-(i-1)v .
$$
Al restar $k$ queda exactamente $1+T-H$ como término adicional. Si las dos rectas se cortan en un ordinario, el uno sigue siendo suficiente.

La suma de las masas de los pisos absolutos hasta $n-d$ es $\binom n2-\binom d2$. Para una recta ordinaria de tamaño $g\ge2$ la masa no unitaria requerida es $\binom g2-1$. Las listas $P,S,R$ sin grupos unitarios y las restantes cuentan una sola vez las rectas del núcleo fuera de $pq$. La suma correspondiente incluye al menos $e+R_2$ rectas. Las entradas de las cadenas de extremos son sus tamaños reales, contando dos veces la primera etiqueta. Después de quitar el prefijo, queda margen al menos $e+R_2-U\ge\eta e$ antes de desplazamientos.

## 3. Primera ronda y crédito

Los bloques de pedidos de los extremos cerca de $k$ tienen longitud acotada. La duplicación inicial añade solo un pedido por lista. Los demás saltos ahí divergen por $k/K\to\infty$. La holgura de (2) impide llegar a $k$. Así $f_i=k-O(i+1)$ con saltos acotados hasta $J$. Si hay un último índice regular $b>0$, se tiene $\beta_b\ge f_b/K\to\infty$, por lo que (3) alcanza para todos los pagos anteriores. Las salidas tienen testigos por índice. Cuando $b=0$ y hay demanda, las dos filas mayores alcanzan para la duplicación. Los retiros regulares iniciales no encarecen las menores filas suficientes de las salidas.

Si $C/e$ tiene límite positivo entonces $K=\Omega(x)$. Los enlaces hacia una máxima aseguran $\gamma_j\ge\alpha'e$ en cada tamaño fijo a partir de cierto índice. En particular $E_i/e\to\infty$ para cualquier $i$ fijo por la suma de diferencias de (3). Las rebajas de solo $O(e)$ en niveles fijos no cambian los pagos de la primera ronda.

Para un nivel $i\ge2$ que sigue activo y sin pérdida de diferencia hacia el anterior, vale $v\ge f_i/K=\Omega(n/K)$ y $T-H=o(v)$. Con $l$ pagos posteriores menores que $k$ antes del examen, de (4) resulta
$$
 l+(i+1)\binom l2 < v^2/2-iv+O(v+i+1).
$$
Se deduce $i\le v/2+O(1)$ y $l\le v/\sqrt{i+1}+O(1)$. El primer pago puede restar $O(1)$ a la diferencia. Después se descuenta a lo sumo $l+i-1-d_i$ con $d_i$ el crédito que queda. Para $i$ acotado queda más de $1+d_i$ y para índices divergentes al menos $v/2-o(v)+d_i$.

En las fronteras recortadas el parámetro correcto es $\beta_{i-1}$. La pérdida del prefijo en esa diferencia es $c_i$. Si es positiva, la propiedad de los tamaños usados da $\beta_{i-1}=\gamma_i\gg K$. Las rebajas adicionales tienen esa propiedad porque son de índice fijo y se aplican cuando $K=\Omega(x)$. Como $D_i\le K\beta_{i-1}$, la cota de pagos da $l=o(\beta_{i-1})$. También $i=o(\beta_{i-1})$. La diferencia de salida de al menos $(\eta/2)\beta_{i-1}$ alcanza para todo el crédito aun descontando la primera ronda. En índices $i\ge\epsilon x$ queda separación de orden $x$ y las demandas son las originales.

Por tanto siguen valiendo la recurrencia convexa del desperdicio regular y la dispersión de salidas de [DOS_ASINTOTICO, §§3 y 4](DOS_ASINTOTICO.md). La aproximación por sumas de filas máximas mantiene error $O(x)$ por nivel porque hay $O(x)$ huecos, reservas y copias máximas. Los índices de orden $x$ conservan la convexidad de $D_i$. Un primer fallo con una proporción positiva de $x$ niveles exigiría demanda de orden $x^3$ frente a área y costes $O(x^2)$. Con $o(x)$ niveles quedan área libre y coste de continuación $o(e)$. Contradice (5).

## 4. Restitución y pisos formales

Para $z\ge\eta/2$ el ahorro ponderado de los rectángulos es $(z-\eta/4+o(1))e$. La mayor rebaja individual es menor que $(\eta/2)\alpha'e$ para el $a$ elegido. La identidad de cola usa solo longitudes locales antes de $k$, de las que hay una copia original por longitud. La duplicación de $z_2$ corresponde a liberar dos unidades en el último descenso de la cadena de extremo. Las salidas de la primera cadena ordinaria cuentan pérdidas reales. La resta de una unidad por paso ya está en la recurrencia. Así se recupera capacidad de área al menos $C-o(e)$ por persistencia en bloques completos. Excluir los pisos finales de masa cero o uno y el último bloque incompleto cuesta $O(x(V+2))=o(e)$. Las fusiones no alteran las partes no unitarias prescritas de los extremos.

Si hay una sola parte, su escalera es vacía y la ventana fuerza a que las siguientes también lo sean. Se sigue contando esa parte en el balance. En masas inferiores a dos no se pierde ninguna parte de tamaño al menos dos. Para un valor de torre $j\ge2$ en un piso de una sola parte se tiene $j=n-s_{\rm absoluto}$ y la altura es cero. No aparece una esquina deficiente positiva sin respaldo. Para un par $1,0$ la altura se mantiene de una columna a otra. El uno aislado del prefijo está respaldado por una parte extrema de tamaño uno. Si $d<2$, las columnas posteriores al último piso del balance no exigen otro apoyo, pues un valor positivo en masa uno solo puede dar altura cero. Se puede aplicar el pegado de las tres caras con la dilatación indicada.
