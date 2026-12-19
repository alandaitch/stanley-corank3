# Revisión independiente de los tramos entre marcas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md). Revisé a mano la prueba completa. No usé enumeraciones.

## 1. Balance y longitudes de los tramos

Al fusionar $l$ partes, el término en $t^M$ del numerador de la escalera pierde $l-1$ unidades. El resto da la suma de los monomios de esas partes menos el de la parte reunida. El desplazamiento del piso y su factor de espesor dan exactamente (2). En una recta con tres o más puntos, al comparar con el uniforme local se puede detener la cuenta cuando quedan dos. Con uno o dos puntos pendientes ya no hay correcciones. En particular un mismo ordinario geométrico puede intervenir en rectas con órdenes locales distintos. Solo hay que verificar el inventario de cada piso y gastar cada corrección una vez.

Fijada una marca exterior $j$, sus rectas con marcas de índice menor le quitan $\sum_{i<j}g_{ij}$ unidades del piso propio. Al descontar los grupos seleccionados queda el total $n-T_j$. Las marcas posteriores y los grupos propios no seleccionados agotan ese total. No se restan en este cálculo los $d$ ordinarios de la base. Para una marca de la base sí se excluyen esos $d$ al contar sus grupos propios.

En los tramos anteriores a $j$ quedan exactamente $\sum_{i<j}(D_i-g_{ij})$ sitios después de sus secantes. Esta suma es la masa seleccionada por (3). Los grupos de tamaño uno contribuyen solo un cero. En cada tramo hay al menos $30K^2-2K$ sitios tras la secante, suficientes para las dos reservas. Si no entrase la última lista positiva pendiente de colocar, en cada tramo quedarían libres menos de $8K$ sitios contando ambas reservas. Pero tendrían que quedar libres al menos $(j-1)(30K-1)$ sitios en total por los ceros. Esta cuenta vale también cuando $j$ crece. Ordenar dentro del tramo mantiene todos los niveles positivos hasta uno gracias al uso de listas completas.

Para una marca de la base se gastan exactamente $T-\sum_{i\le b}g_{ij}$ ceros propios en el prefijo. Tras descontarlos la longitud pendiente es $n-d-T=k$. Las listas de las distintas marcas se pueden superponer. En la apertura de cada tramo las partes ordinarias reducen su propio tamaño. Después solo se usan los espacios previstos a la derecha de cada marca y el extremo libre.

## 2. Ventanas

Al abrir las partes, el corte recién creado tiene por testigo el extremo de la parte anterior, a distancia $w$. En la última baja se omite la unidad que compensaría el acortamiento. Así solo retroceden los cortes posteriores, en $w$. Si se quita un último grupo unitario se pierde su corte inicial y no se crea un corte en el extremo global. La separación inicial de por lo menos $3K$ unidades entre comienzos deja al menos $2K$ al terminar las primeras $K$ filas. Para una secante de tamaño $h<K$ se usan a lo sumo $K-h$ de los ceros reservados después de ella. Siguen disponibles los últimos $6K$.

En el traslado, para $j>i+1$ se tiene $2K\le p'_j-p_{i+1,j}\le5K$. La primera marca permanece en cero. Cada movimiento de una marca ya sola es de cero o una unidad hacia la izquierda. El intervalo prohibido de una antigua parte de masa $a>w$ queda en el interior de la nueva parte. Los extremos globales de la fila anterior no pueden actuar como testigos espurios porque $0<l$ y $l+w$ es menor que la masa anterior. La transición al piso de marca conserva los cortes después de sumar el peso de la marca retirada, aunque sea menor que $w$. Hacia la cola bastan a lo sumo $2K$ pasos. Si $b=0$ no se necesita esta entrada.

## 3. Área y uniformidad

Se tiene $T+rK=O(rK^2)=o(n/K)$ y $B=O(rK)$. Por tanto la reserva de ceros de cada marca de la base es al menos $(1-o(1))n/K$, mucho mayor que $B$. La pérdida de área al pasar de $n$ a $N$ es $O(nrK^2)=o(e)$. El margen en (5) supera cualquier constante por $nK^2$ desde cierto índice. Estas cuentas no fijan $r$ ni acotan el cociente entre pesos.

Cada intervalo abierto usa al menos una parte del tamaño inicial y una de cada tamaño inferior hasta dos. Antes de abrir uno de ancho $j$, el gasto de cada tamaño menor es el número de intervalos anteriores. Este número no supera el gasto acumulado de tamaño $j$. Por monotonía, si queda un pedido de tamaño $j$ queda al menos uno de cada tamaño menor. Con ancho ya reservado $x$ hay exactamente $N-x-j$ pisos completos utilizables. Si un nuevo intervalo no entra, la anchura libre es menor que $j+K$. Las pérdidas por el borde y las bajadas suman a lo sumo $2NK$. Las terminaciones anticipadas cuestan a lo sumo $N\sum_{j\le K}j$. Esto contradice el margen. La desaparición de una pareja cuando ya la alcanza el borde deja una unidad y respeta la ventana. El cierre quita las $B$ unidades sobrantes y no requiere otro piso sobre la recta.

El corolario usa $e\binom K2\ge(1-o(1))\binom n2$ por el recuento de pares. Se conserva la hipótesis sobre rectas con al menos tres marcas. El resultado es asintótico y no resuelve el caso general.
