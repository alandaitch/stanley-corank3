# Revisión del uso anticipado de cadenas enteras

13 de diciembre de 2026. Instancia independiente de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Dictamen favorable a [CONTINUACION_CADENAS](CONTINUACION_CADENAS.md). Revisé a mano el lema y su aplicación.

1. La identidad (2) resta del coste total de pares las unidades sueltas, los incrementos ya realizados y las partes no unitarias ya colocadas. El margen $e-U$ obliga a que $k$ sea de orden $n$. Las rectas de al menos $4\sqrt n$ puntos tienen a lo sumo $2n$ incidencias por la cota de pares entre rectas. Por tanto hay un número acotado de sublistas con carga grande a lo sumo $k/2$ en cada una. No se limita la carga de las rectas pequeñas.
2. Cada $D_i$ es convexo. El residuo es el máximo de cero y $D_i-k+C(i+1)$ hasta un nivel después del fin de la demanda. Vale cero desde $m$ porque allí solo intervienen las rectas grandes y $C(K+1)=o(k)$. La prolongación por ceros conserva la convexidad y el decrecimiento. Las cantidades exactas pendientes son sus diferencias. No se necesita conservar la identidad de cada recta al rellenar.
3. Si $z_j(v)\ge s$, al menos $s/K$ grupos de esa torre contribuyen y dan la cota de §3. Las torres cuestan a lo sumo la mitad de la masa ordinaria mientras $k-s\ge4r$. Cerca del final solo hay incrementos unitarios. El límite sobre $Z_i$ permite exactamente la prueba de suficiencia en esos pisos. La altura de cada cadena inicial es a lo sumo $(k-s)/C$ cuando está activa. Las pérdidas de la construcción por franjas de [MT_COMPARABLE](MT_COMPARABLE.md) son de orden menor que $n^2$ porque $k$ es de orden $n$ y $m=O(\sqrt n)$. Sirve omitir el primer piso.
4. En el corolario, la primera parte de la cadena ordinaria mide por lo menos $A-w$. No se necesita llegar a $A$. Todo corte anterior al extremo de las marcas alcanza ese extremo, y después hay cortes en pasos de $w$. El resto de la composición se traslada a la izquierda una unidad por paso hasta eliminar la última unidad inicial. Las fusiones para abrir la siguiente secante o para activar todas las torres solo suprimen cortes. Esto incluye $\ell_F=2$. El coste en ceros por marca es a lo sumo $t=o(n/K)$, que deja suficientes grupos pendientes.

El corolario usa una restante distinta por secante y la hipótesis de proyección final. La libertad de pesos del lema no elimina esas dos condiciones de la aplicación.
