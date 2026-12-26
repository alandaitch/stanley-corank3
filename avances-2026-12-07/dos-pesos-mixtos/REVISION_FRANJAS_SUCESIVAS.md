# Revisión de Franjas sucesivas con pesos propios

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Examiné [Franjas sucesivas](FRANJAS_SUCESIVAS.md) a mano, sin consultar programas ni otros informes sobre la nota. Usé las notaciones de [Media por centro](MEDIA_POR_CENTRO.md), en adelante MC.

## Primera ronda. Conjuntos y cotas de cada aplicación

Para $i<s$ los centros de la aplicación son $T_i$ y el primero de $T_{i+1}$. Una terna de centros tendría sus tres puntos en $T_i$ o tendría dos de ellos en $T_i$ y al tercero en la posición excluida por la hipótesis. En el paso final basta la ausencia de ternas en $T_s$. Las ternas entre franjas separadas admitidas por el enunciado no interfieren con esta verificación.

En las aplicaciones no finales los pesos ordenados salvo el último son exactamente los de $T_i$. En la final se puede usar el último centro como libre incluso si no se lo reservó de antemano. Omitir el último de un orden creciente no aumenta la amplitud ni baja el mínimo. Si esa franja es unitaria solo se requiere la entrada, sin cota ni promedio de un conjunto vacío. Cada grupo de $Q_i$ posee hasta dos puntos bajo la hipótesis de ternas, de modo que $K_i\le2\max_{q\in Q_i}w(q)$. La cota numérica implica la de MC usando en cada aplicación su propia escala.

## Segunda ronda. El extremo en la salida

Un ordinario prescrito puede hacer de $r_m$ final porque las estimaciones de esa fila emplean únicamente su masa y su carácter de bloque ordinario real. En particular $x_m$ se recalcula con esa reserva. Si $m=1$ la reserva ocupa el extremo opuesto al del único centro, que conserva la posición necesaria para su propia llegada.

Para un bloque de centro de masa $u\le W$ no hay zona prohibida. Si $m\le m_0$ ocupará el primer lugar bajo. El resto de los posicionamientos de MC, §3, solo usa cotas de masas y tamaños de los sectores. El bloque del centro entrante puede pasar a otro lugar, pues en el interior se controla cualquier bloque de centro. Para $m=1$ no queda otro bloque con centro. También se puede poner en un extremo si $m_0=0$.

En la parte posterior $m>m_0$, $m\ge2$, la reserva final del bloque de masa $u$ deja exactamente $m-1$ centros. La pendiente tiene las expresiones
$$
 \lambda=\frac{S_m-u}{m-1}
 = x_{m-1}+\frac{W+r_{m-1}-u}{m-1}.
$$
El término adicional es no negativo y no excede $(\sigma+1)/(m-1)$, puesto que $u\ge b$ y $W\le b+\sigma$. Como mucho queda toda la masa $D$ de la base, de modo que $\lambda-b\le\sigma+D/(m-1)$. El centrado de los bloques restantes suma cero y mantiene el exceso de las sumas parciales entre cero y $\lambda-b+\sigma+1$. Antes de cualquier mixta restante hay como máximo $m-2$ centros. El exceso superior sobre $kx_{m-1}$ se acota por
$$
 \frac{m-2}{m-1}(\sigma+1)+2\sigma+1+\frac{D}{m-1}.
$$
En $m=2$ es menor que $2\sigma+1+5d/2=3d-5$. En $m\ge3$ es menor que $3\sigma+2+7d/4=5d/2-7$. Esto satisface (4) de MC incluso al salir de la última fila inicial. El límite inferior es cero. Como el único bloque pendiente no presenta zona, basta esa comprobación y no se necesita (3) de MC para esta fila.

## Tercera ronda. Entrega al paso siguiente

El ideal que se retiene es el de la expansión de $Q_{i+1}$ antes de la inserción de $f_{i+1}$. La proyección en la escalera de la palabra de esa inserción queda certificada en el paso ya verificado. La serie y la pureza para el prefijo se obtienen con las mismas losas hasta el centro precedente. En rango inferior se conserva el vacío. El nuevo paso parte de esa proyección y forma la losa de $f_{i+1}$ una sola vez, incluso si se usa otra escala de masas para las comparaciones. Invertir la palabra de entrada equivale a permutar los dos ejes de la proyección en todo el ideal anterior, que conserva su serie y pureza.

En el enlace importa el segundo centro de la aplicación siguiente. Con franja unitaria intermedia ese segundo centro es $f_{i+2}$. Con franja unitaria final no hay reserva siguiente. Si el grupo para el enlace existe, la recta de los dos centros siguientes contiene exactamente un punto previo en el caso de ternas. Su bloque es individual porque el tercer punto de esa recta más allá del grupo es el segundo centro de la aplicación siguiente, todavía ausente. Si es de $T_i$, no supera el último peso $W$ de $T_i$, y si es de $Q_i$ se usa la salida ordinaria. Esto incluye $|T_i|=1$.

En la variante de rectas largas, el grupo es todavía un bloque indivisible porque se cuentan todos los puntos anteriores en esa recta. Bajo la hipótesis local de ausencia de tres centros en la aplicación actual, a lo sumo uno de ellos procede de $T_i$. Los otros se cuentan en la masa ordinaria del mismo bloque. La cota sobre el bloque completo en §4 es suficiente para usar la salida probada. Ya no se deduce $K_i\le2\max w(q)$ y se emplea la cota directa del enunciado de la variante.

**Dictamen sobre el teorema y su variante.** No encontré objeciones pendientes.

## Cuarta ronda. Mejora para una salida con rectas largas

Se puede ampliar la salida de §2 y por tanto la condición de enlace de §4. Si el bloque prescrito contiene un centro, con $m\ge2$ sea $R$ la máxima masa de un bloque ordinario de la fila $m-1$, o cero si no existe. Si $m=1$ sea $R=r_0$ real, con la preparación inicial de MC. Basta
$$
 u\le W+R.                                                        \tag{1}
$$
Las masas se expresan en las mismas unidades. En particular $R\le1$. Para $m=1$ esto incluye siempre al único bloque de centro, que mide $W+r_0$.

Primero se puede tomar $R=r_{m-1}$ real para todo $m$. Con $m\ge2$ también podemos preparar la fila $m-1$ declarando reserva artificial a un ordinario máximo de masa $R$ si existe. En efecto, el paso a la fila $m-1$ usa como base la identidad de masa de su centro entrante con $r_{m-2}$, que no se altera. Su propia reserva exterior $r_{m-1}$ solo figura como bloque ordinario de masa a lo sumo uno hasta completar esa fila. En MC, §§4–5, se usa entonces el promedio ajustado $x_{m-1}=(S_{m-1}-R)/(m-1)$. También se mantiene (3) en el caso $m-1=m_0\ge1$, por la misma reserva al inicio del sector alto. Si $R=0$ no hay bloque que apartar.

En la fila final, la parte inicial de MC pone el bloque prescrito primero en el lado bajo, donde se encuentra la reserva del lado alto anterior. La parte posterior lo pone último en la lectura nueva, donde se encuentra el comienzo de la lectura antigua. En los dos casos la zona desde ese extremo tiene longitud a lo sumo $R$ por (1) y no contiene cortes viejos. Para $m=1$ se usa el extremo de entrada de $r_0$. Si $R=0$ la zona es vacía.

Para la parte posterior con $m\ge2$ la misma pendiente de la segunda ronda ahora satisface
$$
 \lambda=x_{m-1}+\frac{W+R-u}{m-1},
 \qquad 0\le W+R-u\le\sigma+1 .
$$
Todas las estimaciones de esa ronda siguen vigentes. No se supuso que el bloque de la letra entrante midiese $W+R$ con la reserva artificial. Aquel bloque, si no es el apartado, queda entre los bloques generales del relleno o centrado. Estos solo necesitan sus cotas reales de masa. El argumento usa que la última fila ya no debe preparar otra comparación dentro de MC.
