# Revisión de las secantes y de la continuación con orden prescrito

13 de diciembre de 2026. Instancia independiente de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Dictamen favorable a [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md), incluido el lema de §5. Revisé a mano las modificaciones a las pruebas citadas.

## 1. Soportes y prefijo

Cada aparición de una secante sustituye una aparición de cada una de sus marcas en el mismo piso. En los $S$ pisos iniciales se consumen $S-S_v$ ceros de cada marca $v$. Al extenderlos hasta $t$ se consumen $t-S_v$. Quedan exactamente $n-t$ posiciones para cada torre. Una secante con $g$ ordinarios aporta exactamente $g$ partes por el orden real de borrados. Las coincidencias de ordinarios entre secantes no cambian la suma de las series porque el espesor es constante y la masa del piso queda fijada. En la transición entre secantes la marca de mayor peso ya está en todo prefijo no vacío de marcas. El corte anterior en $A+jw$ dista entre cero y $w$. Para los cortes que siguen a las marcas la alineación es entera en unidades ordinarias.

Por $SK=o(n)$ y $S=O_r(K)$ resulta $S^2=o(n)$. Si $e=O(nS)$, entonces $\sqrt S=o(n/\sqrt e)$. Las cotas $K=O(\sqrt e)$ y $e\ge(1-o(1))n$ permiten elegir los anchos $h,D$ de §4. En el intervalo fijo se gasta $O(nS/h^2)=o(n)$ en cada tamaño. Las franjas exteriores agregan $O_r(SK+S^2)$. Volví a comprobar que [PREFIJO_TRIANGULO, §§4.4 y 4.5](PREFIJO_TRIANGULO.md) solo exige entonces ancho inicial máximo $o(D)$, masa asintótica a $n$ y los límites allí indicados sobre $D$. Se resta una unidad de masa por piso. La zona fija anterior cuesta $O_r(KD)=o(n)$. Los topes de $3n/4+o(n)$ y $5n/8+o(n)$ dejan una fracción positiva de margen en la comparación con (3).

## 2. Continuación

Las posiciones de los descensos de una torre solo dependen de sus entradas positivas. La última queda alejada del final por (5). Las masas ordinarias de los pisos que faltan suman $\binom k2$. Restando los incrementos y las partes ordinarias no unitarias todavía pendientes quedan exactamente $e-U$ unidades. Esto se obtiene sumando sobre pares, incluso si el prefijo contiene partes ordinarias no unitarias.

Con $e=\Theta(n^2)$ el residuo de demandas es la parte positiva de $D_i-k+3(i+1)$ en el rango de tamaños. Se anula antes del final y es convexo, con lo cual es no creciente y sus diferencias también. Para $i\ge5\sqrt n$ retuve el término $t$ en la comparación de incidencias. Cuando $f\ge4$ y $f\le i/10$, se tiene $\binom f2+t\le(f-3)(i+1)$ para $n$ suficientemente grande pues $t=o(\sqrt n)$. El caso de menos restantes activas usa $K=o(n)$. La primera cadena y las torres caben por separado con costes de a lo sumo un tercio y la mitad de la masa de cada piso. La pérdida de un piso para preservar la entrada no altera el margen cuadrático.

Con $e=o(n^2)$ las colas tienen el mismo tablero que [TORRES_DISPERSAS](TORRES_DISPERSAS.md) con $d=0$. En las fronteras sin rebaja la cuenta es incluso más fuerte que en [TRIANGULO_DISPERSO](TRIANGULO_DISPERSO.md). Queda $t=o(b_i)$ en los niveles que sobreviven al primer pago. En las fronteras afectadas, $\sqrt{K b_i}=o(b_i)$ por la hipótesis uniforme. La dispersión de niveles de índice comparable a $\sqrt e$ usa la demanda original. Para recuperar el desplazamiento, cada pedido de las torres libera una unidad, incluidos sus últimos descensos. El número de corridas especiales sigue acotado. Si $K$ es comparable a $\sqrt e$ hay $\Omega(e)$ partes de toda longitud fija y el margen para la rebaja inicial proviene de (4). Omitir el primer piso de los rectángulos de recuperación es admisible pues allí el atraso es cero.

El orden de las torres no interviene en estas cotas. La ventana y la serie no requieren divisibilidad por $w$. En §6 dejé explícito que lo usado es $t=o(\sqrt n)$, sin necesitar la igualdad $t=S$ para el lema de §5. El paso desde el prefijo y el encaje del núcleo marcado son obligaciones separadas.
