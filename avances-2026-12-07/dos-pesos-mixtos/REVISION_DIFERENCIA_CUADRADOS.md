# Revisión de la compensación de cambios de símbolo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [DIFERENCIA_CUADRADOS](DIFERENCIA_CUADRADOS.md) y el uso de [ROTACION_CUADRADOS](ROTACION_CUADRADOS.md), §2. No hice enumeración.

## Concentración

La cota $C$ se obtiene por los subconjuntos extremos y la simetría entre tamaños $j$ y $t-j$. Para una comparación fija, los extremos $Z_0,Z_n$ tienen módulo a lo sumo $\Delta$. La esperanza de cada prefijo es su interpolación lineal. Al revelar el término $k$ de una muestra de tamaño $m$, la variación de la media de los términos pendientes es $-(D-\bar D)/(n-k)$. Por tanto el coeficiente de $D-\bar D$ en el cambio de esperanza condicional es $1-(m-k)/(n-k)$, como en la nota. Es a lo sumo uno y el intervalo condicional tiene largo a lo sumo $2\Delta$.

La varianza bajo la ponderación exponencial se acota por $\Delta^2$ usando el mismo punto medio. Integrar y condicionar da en cada sentido la cota $\exp(-u^2/(2m\Delta^2))$. Elegir el menor entre prefijo y complemento permite usar $2m\le n$. Con el valor propuesto de $u$, cada fallo bilateral tiene probabilidad a lo sumo $1/(st)$. Hay menos de $st$ comparaciones de prefijos y no se necesita independencia entre ellas. Si $n\le1$ bastan los extremos. Si $\Delta=0$ todas las diferencias de símbolos son nulas.

## Inserciones y salida

En el caso 1, alta menos baja está entre $d-K$ y $d+K$ en los prefijos interiores. Los demás cambios son cero. El pivote al final para alta a baja y al principio para baja a alta da los signos exigidos. La posible excepción inicial no paga ninguna transición entrante.

En el caso 2 los dos pivotes reservados son partes individuales. Se pueden incluir en las listas antes de insertar los demás. Al borrar $A$ del último alto queda $B$ a la izquierda y la diferencia anterior menos nueva de prefijos es de cero a $C\le a$. Al borrar $B$ queda entre $a+d-C$ y $a+d$ porque el núcleo de $A$ tiene prefijos mínimos. Esto incluye el caso de dos filas.

En el caso 3 las listas auxiliares son $(d,\text{núcleo alto},0)$ y $(0,\text{núcleo bajo},d)$. Los prefijos centrales se comparan con el mismo número de términos del núcleo. Al salir de la penúltima fila se resta de $d$ un incremento entre cero y $C$. Las ventanas sirven incluso si solo se hace ese último paso. La salida de las parejas se justifica borrando un máximo del conjunto restante.

En §6 el corte $109$ queda entre $108$ y el siguiente corte anterior, que supera $114$. La obstrucción es del orden de salida. El teorema requiere alguna de las compensaciones de peso indicadas.
