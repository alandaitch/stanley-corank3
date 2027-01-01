# Segunda lectura del penúltimo nivel frecuente

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [PENULTIMO_NIVEL_FRECUENTE](PENULTIMO_NIVEL_FRECUENTE.md) a mano. Verifiqué en particular las modificaciones de las bases y de las listas binarias.

## 1. Las dos ramas

En la rama modificada con $d=h-1$ se agrega a la base la antigua prueba residual. Por tanto se gana $\lambda_{h-1}v/2$ de media en la base, sin modificar la ley del valor completo. En el último nivel las dos contribuciones a la probabilidad de la base son $\lambda_h v^{h-1}$ y $\lambda_{h-1}v^{h-1}/2$. Solo la primera permite subir. De ahí el factor $\theta$ del residuo.

En cualquier base inferior se puede usar la mezcla de las ramas ordinarias con $d=h,h-1$ y masa total $\Lambda$. Ambas admiten el valor de base pedido. Cada una deja una última prueba independiente. En un compacto interior esto da las cotas inferiores de las probabilidades conjuntas de esa base con cualquiera de los dos residuos. La hipótesis da $\Lambda\ge\eta$ porque $1/h\le1/2$ y $1/(h+1)\le1$. También se cumple $\alpha'\ge\Lambda$. En altura uno se conserva el modelo binario.

## 2. Bordes y correcciones

En $v=1$ la media de $g(f)$ de una columna no binaria es la de $1+f$ menos $\Lambda$. Resulta $1+m-\alpha-\lambda_h$. La pérdida conjunta de los términos $\lambda_h$ se repone con el aporte de las bases superiores. Cuando $\theta\le1/2$, incluso si la esperanza $E$ es pequeña, la cota $X\le E/\eta$ da probabilidad de éxito acotada inferiormente. Los controles de alta probabilidad se pueden exigir a la vez. Cuando $\theta>1/2$ cada subida efectiva hasta la última base agrega más de un medio en la suma ponderada con $\theta$. El máximo fraccional admite el residuo uno allí. Subir una base nunca perjudica el otro control inferior.

En una columna con prohibición de altura máxima en el borde, pasar de $h-2$ a $h-1$ sigue permitiendo el valor común $h-1$. La pérdida en la esperanza del máximo común se acota con $v^{h-1}\le v$ y $\lambda_h<\epsilon/4$. Para las filas ordinarias extremas la pérdida se acota con $(1-\theta)\Lambda=\lambda_{h-1}/2$. Los márgenes son suficientes con el orden de elección de parámetros indicado.

El ajuste interior de sumas de fila en bases cero respeta las dosis del nivel superior de las no binarias. Las demás fuentes de error de esa dosis son de orden $O_H(\epsilon\theta n)$. En los bordes hay prohibición si $\theta<\epsilon/4$ y una cantidad acotada de filas si $\theta\ge\epsilon/4$. La corrección individual de orden $O_{H,\eta}(\epsilon\theta)$ cabe en el intervalo fijo de ajuste. El cambio de suma no obliga a más de dos vectores centrados por banda ordinaria. La solución fraccional solo necesita respetar las cotas auxiliares hasta aplicar el flujo entero de [BANDAS_BINOMIALES](BANDAS_BINOMIALES.md).

## 3. Listas y presupuesto final

En el extremo exterior con $B>n/2$ y $B\le10n$, la elección $a=\lceil 2B/n\rceil$ da $2\le a\le20$ y $n/4<B/a\le n/2$. Los redondeos mantienen las longitudes lejos de las cargas individuales y del estado anterior. Para $B\le n/2$ bastan los casos indicados, incluyendo el alargamiento cuando $B<n/5$. Los cuatro saltos de la rama $B>10n$ superan $2F/n$ para $n$ grande.

Si $y_h=0$, hay al menos $m$ unidades en la última lista de cada bloque y $T=o(n)$ para $m$ fijo. Entre $1$ y $m/3$ hay opciones suficientes para $d$ después de excluir coincidencias directas y reflejadas con las longitudes previamente elegidas de escala pequeña. Se tiene $d<T-d$ y $T-d\ge T-m+1$, cota superior de la mayor carga. El criterio binario de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), §3, se reduce a esa única comparación y la suma total, pues hay dos saltos. Las listas anteriores alcanzan todas la fila completa de $m$ unos antes de que empiece la última. La lista final no tiene que alcanzar esa fila para que el anidamiento dé las bolsas correctas.

En las $2m$ columnas escogidas solo una fracción $o(1)$ de puntos pertenece a grupos de altura $h$, pues $x_{i,h}=o(n)$ y $h$ está acotado. El resto aporta a la media doble a lo sumo $h-1$. Los cuatro saltos finales combinados de los dos bloques cubren el error $o(1)$ en $2E/n$. Así el número entero total de saltos alcanza el techo de $2(F+E)/n$, que da el piso requerido para la suma máxima de las filas restantes.

La prueba es asintótica para $H,\eta$ fijos. No elimina la condición de frecuencia conjunta en los dos niveles superiores de las columnas no binarias.
