# Una clase de multiplicidad tres

**Teorema.** Sea una matroide de rango tres sin lazos.
Una clase paralela tiene tres elementos.
Las restantes clases son unitarias.
El vector $h$ de su dual es una O-sucesión pura.
También vale después de multiplicar todas las multiplicidades por un entero positivo.

Escribamos $p$ para la clase triple.
Hay $W$ puntos exteriores, de peso total $W$.
Los rayos de $p$ contienen grupos exteriores de tamaños $g_u$.
Las demás rectas se llaman exteriores y su cantidad es $e$.
Incluimos las rectas ordinarias.
Una recta principal $L_0$ maximiza la masa $K$.
La segunda masa mayor es $J+2$.
Pongamos $n=W+3$ y $k=n-K$.

## Reducciones y presupuesto

Si $e≤W+1$, sirve el corolario por grados de [rectas exteriores](RECTAS_QUE_EVITAN_EL_CENTRO.md).
También sirve ese resultado si los rayos, salvo dos, tienen tamaños unitarios.
Si $J≥k$, la segunda recta pesa al menos $k+2$.
Sólo puede intersectar la principal en $p$, pues los otros puntos pesan uno.
Fuera de esas rectas queda como máximo un punto.
Entonces ya se aplicó la segunda reducción.

Sea $δ$ la cantidad de exteriores con tamaño al menos tres.
Si $δ≤2$, sirven los [triángulos consecutivos](../raiz/TRIANGULOS_CENTRO.md).
En efecto, las rectas exteriores de tamaño al menos cuatro son hasta dos.
Ya están cubiertos esos casos con cualquier peso del centro.
En adelante $δ≥3$, $J<k$ y $e≥W+2$.

Tenemos $e≥k+K-1≥k+J+1$.
También $e≥(J-1)^2$ para $J≥1$.
Si ambas rectas mayores contienen $p$, los pares cruzados dan $(J-1)^2$ exteriores distintas.
Si ninguna contiene $p$, escojamos $J+1$ puntos exclusivos en cada una.
De sus $(J+1)^2$ parejas cruzadas, hasta $J+1$ pasan por $p$.
Si sólo una contiene $p$, sus puntos exclusivos unitarios son al menos $J-2$.
En la segunda hay al menos $J+1$ puntos exclusivos.
Sumemos a sus parejas la propia recta exterior.
Para $J≥2$ obtenemos $(J-2)(J+1)+1≥(J-1)^2$.
Los casos menores son inmediatos.
Sumando ambas cotas resulta
$$e≥\lfloor k/2\rfloor+\binom J2.$$

Empleamos el [criterio firmado de D′](../hall/criterio_firmado.md) con la poda D″.
Se descartan los niveles finales cuya demanda es cero antes de cada ronda.
Así, con $u$ niveles activos, las necesidades positivas bajan estrictamente.
Salvo la primera ronda, esta propiedad requiere la vida que probaremos abajo.
En la primera viene directamente de las diferencias iniciales positivas.
La demanda ponderada es al menos $\binom{u+1}{2}+u$.
La amortización de reservas conserva $u+z≤J$ para $z$ reservas previas.
Ante un fallo sólo quedarían $m≤u$ filas.
El desperdicio más los pares pendientes sería a lo sumo
$\lfloor k/2\rfloor+\binom J2-\binom u2$.
Por el balance, la demanda sería a lo sumo $\binom{m+1}{2}-\binom u2≤u$.
La contradicción demuestra que el presupuesto anterior alcanza.
La poda suprime niveles sin efectuar reservas ni gastar filas.
Todas las otras asignaciones siguen la demostración del [algoritmo comprimido](../raiz/UNA_CLASE_DOBLE.md).

## Las necesidades

Para $i≥1$, sea $R_i$ la demanda firmada del criterio citado.
Sea $d$ el número de rayos de $p$.
Aquí el balance firmado es $b'=(\#\text{rectas}-1)-(d-1)=e$.
Las diferencias $R_i-R_{i+1}$ son positivas en todos los niveles presentes.
Para $i=1$ la diferencia vale $δ$.
En los demás índices cuenta secundarias de masa al menos $i+2$.
El presupuesto firmado resta $(d-1)$ sólo para $i=1$ en estas diferencias.

Para $i≥3$, pongamos $z=R_{i-1}-R_i$.
Hay $z$ secundarias de masa al menos $i+1$.
Si $L_0$ contiene $p$, cada intersección con $L_0$ pesa hasta tres.
La unión exterior pierde a lo sumo $\binom z2$ por intersecciones repetidas.
Luego $R_i-k≤\binom z2-(i-2)z$.
Si $L_0$ evita $p$, cada intersección con ella pesa como máximo uno.
En la unión externa, duplicar el exceso de multiplicidad de $p$ cuesta hasta $2(z-1)$.
Por tanto $R_i-k≤\binom z2-iz+2(z-1)$ cuando $z>0$.
Ambas cotas implican la vida exigida por el criterio firmado.

Queda $i=2$ cuando ese nivel está presente.
Escribamos
$$S=\sum_{L\text{ exterior}}(|L|-3)^+.$$
Cada rayo exterior de tamaño $g_u$ aporta $g_u$ antes de excluir la principal.
Si la principal es exterior, se resta $(K-3)^+$.
Si es un rayo, se resta su tamaño $K-3$.
Así $R_2=k+S$.
Si $S≤δ+3\binomδ2$, la vida usual alcanza.
Supongamos la desigualdad contraria.
Debemos demostrar que nunca hay $δ$ ofertas regulares menores que $k$ en el nivel dos,
mientras su necesidad siga positiva.
Su diferencia con el nivel uno es $δ$ menos esa cantidad.

## Longitud del primer prefijo

Sea $q$ el número de niveles regulares en la primera ronda.
Las ofertas iniciales valen $k$.
Afirmamos $q≤δ+1$.
Basta probar $R_j<k$ para $j≥δ+2$ cuando esos niveles existen.
La contribución bruta de todos los rayos vale $W-\sum_u\min(g_u,j-2)$.
Cada rayo contiene hasta $δ$ puntos de la unión de las $δ$ exteriores grandes.

Si $p\in L_0$, excluyamos su rayo de la suma de mínimos.
Queda
$$R_j-k=\sum_{L\text{ exterior}}(|L|-j-1)^+
              -\sum_{u\ne0}\min(g_u,j-2).$$
La última suma domina la unión externa de las rectas contribuyentes fuera del rayo principal.
Si contribuyen $v>0$ rectas, esta unión contiene al menos
$\sum(|L|-1)-\binom v2$ puntos.
En efecto, cada recta toca hasta una vez el rayo principal.
La cantidad supera estrictamente $\sum(|L|-j-1)$, pues $v≤δ$.
Si no contribuye ninguna recta, hay otro rayo que aporta un mínimo positivo.

Si $p\notin L_0$, su masa es $H=K$.
Ahora se cumple
$$R_j-k=H-3+\sum_{L\text{ exterior},\,L\ne L_0}(|L|-j-1)^+
                       -\sum_u\min(g_u,j-2).$$
Incluyamos la principal en la unión de las contribuyentes.
Cada rayo toca hasta $δ$ rectas de esa familia.
La suma de mínimos vuelve a dominar su unión.
Cada secundaria agrega al menos $|L|-δ$ puntos nuevos, después de incluir $L_0$.
La unión supera estrictamente $H-3+\sum(|L|-j-1)$, como queríamos.

## Vida del nivel dos

Supongamos que hubo $δ$ rondas regulares submáximas y todavía queda necesidad positiva.
Todas esas rondas vienen después de la primera.
Las reservas iniciales usan longitudes exactas, distintas entre sí y menores que $k$.
El primer prefijo retira exactamente $q+1$ filas completas.
Quedan $K-q-1≥J-q+1$ filas completas.
Reponen todas las longitudes reservadas y todavía sobra una.
Por tanto, la lista libre domina término a término $k,k-1,\ldots,1$.

Con esa lista, la siguiente oferta comprimida del nivel dos es al menos $k-2$.
Hasta la ronda posterior pueden retirarse otras $q+1$ filas.
La oferta de ese nivel será entonces al menos $k-q-3≥k-δ-4$.
Esto sigue de $h_2=\min(k,f_u+u-2)$, numerando desde cero.
Las restantes $δ-2$ ofertas pagan al menos uno.
Todavía queda una unidad impaga.
Como ya se pagó $k$ al comienzo, obtenemos
$$ S≥(k-2)+(k-δ-4)+(δ-2)+1=2k-7.\tag{1}$$

Si $p\in L_0$, la unión de las $δ$ exteriores grandes fuera del rayo principal implica
$$S≤k+\binomδ2-2δ.$$
Nuestra hipótesis contraria a la vida usual obliga $k>δ^2+2δ$.
Entonces el segundo miembro es menor que $2k-7$ para $δ≥3$.
Esto contradice (1).

Si $p\notin L_0$, unamos las $δ-1$ exteriores grandes secundarias fuera de $L_0$.
Hay $k-3$ puntos simples fuera de la principal, excluyendo $p$.
Sumando la contribución $K-3$ de la principal resulta
$$ S≤K+k-2δ-4+\binom{δ-1}2.\tag{2}$$
Sea $t≥1$ el número de rondas precedentes a la primera oferta regular submáxima.
El nivel dos pagó $k$ en esas $t$ rondas.
Antes de la primera submáxima quedan $u≤q$ niveles y hasta $u$ filas completas.
En efecto, $h_2<k$ implica $f_u<k$.
Después de la primera ronda hubo hasta $q-u$ reservas.
Las anteriores no consumieron filas completas.
Por tanto $K≤t(q+1)+q$.

La vida aritmética de D′ obliga
$$R_2≥tk+δ+3\binomδ2+1.$$
En la primera oferta submáxima hay hasta $h_2+2≤k+1$ filas.
Cada ronda contada retira al menos tres, de modo que $k+1≥3δ$.
Aplicando (2) y $q≤δ+1$, se obtiene
$$t(k-δ-2)≤2k-δ^2-2δ-3.$$
El factor izquierdo es positivo porque $δ≥3$.
Si $t≥2$, se seguiría $δ^2≤1$.
Luego $t=1$, $K≤2δ+3$ y $k≥δ^2+δ+1$.
Cada exterior tiene tamaño hasta $K$, por lo cual $S≤δ(K-3)≤2δ^2$.
Para $δ≥3$ esto contradice $S≥2k-7$.

La vida queda establecida usando sólo rondas previas exitosas.
La amortización garantiza ahora la próxima oferta.
Así termina la inducción y D″ suministra todas las cadenas.
La conversión del criterio firmado proporciona un ideal puro con el polinomio pedido.
La dilatación de cajas admite el múltiplo común de las multiplicidades. $\square$

**Control.** El [programa](una_clase_triple.py) comparó pisos con complementos generadores etiquetados.
Reconstruyó 382 pilas y contó 17.336.426 monomios. [Registro](una_clase_triple.log)
En 33 espacios genuinos fallaba la cota de vida utilizada previamente.
Once tenían una recta principal exterior y 22 tenían una principal por $p$.
El mayor espacio controlado tenía 255 clases.
La [segunda implementación](../hall/rev_vida_clase_triple.py) comprobó otros 120 espacios.
En 108 falló la cota anterior. [Registro independiente](../hall/rev_vida_clase_triple.log)

[Reconstrucción de las pilas](una_clase_triple.py) · [Registro](una_clase_triple.log)
· [Control independiente](../hall/rev_vida_clase_triple.py) · [Registro independiente](../hall/rev_vida_clase_triple.log)
