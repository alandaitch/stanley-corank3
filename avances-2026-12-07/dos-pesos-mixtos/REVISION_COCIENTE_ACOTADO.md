# Revisión de Centros con cociente acotado y sin límite de franjas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Cociente acotado](COCIENTE_ACOTADO.md) a mano y sin programas del autor. Comprobé las aplicaciones de [Número de franjas](NUMERO_DE_FRANJAS.md), [Balance por color](BALANCE_COLORES.md) y [Masa media por centro](MEDIA_POR_CENTRO.md) en los casos de borde.

## Primera ronda. Elección de centros y umbrales

En la escala de la prueba la cantidad $\xi b$ es al menos $10^4 l$, en particular mayor que uno. Los tramos cerrados tienen ancho menor que $2\xi b$ porque terminan antes del primer punto que alcanza el umbral, o porque ese punto no existe. Los mínimos al pasar al siguiente tramo están separados en más de $b/4$. Desde $b$ hasta $Rb$ esto permite menos de $\lceil4R\rceil+2$ tramos. El caso $R=1$ no necesita auxiliares.

Cada tramo cerrado de mínimo $A$ cabe en un intervalo $[A,(1+\eta_s)A]$ porque $2\xi b\le\eta_s A$. Sus referencias cumplen $A\ge F_s$ después de normalizar. Si no se eligen auxiliares, NF cubre la lista entera. Si se eligen, los anteriores pesan a lo sumo $J-b/4+2\xi b\le J-b/8\le J-1$. Por eso tras adelantar $H$ y comenzar los pasos interiores el centro que se incorpora es máximo entre los interiores, aunque no necesariamente sea máximo entre ambos auxiliares.

## Segunda ronda. Entrada y adelanto de $H$

Cuando hay anteriores, al usar NF con $J$ como último libre el primer centro y su segundo coinciden con el orden inicial. Esto vale también con un solo anterior, pues entonces $J$ era precisamente el segundo. Los empates se pueden resolver en el mismo orden. La reserva $JH$ en la palabra de $J$ es ordinaria y de masa a lo sumo uno. Como la recta no contiene otros centros, tampoco absorbe centros de grupos inferiores en la construcción interna de NF. Se aplica su salida con reserva ordinaria.

Si no hay anteriores y $H$ ya era segundo, la reserva de entrada cubre el bloque de $J$ en la palabra de $H$. En ambos casos los bloques de los anteriores miden a lo sumo $J$ incluso si son mixtos. La reserva con el siguiente centro es distinta del bloque de $J$ por la ausencia de tres centros en una recta. Al pasar a la primera palabra con ambos auxiliares, $H$ se cubre con esa reserva y $J+1\le H$. No hay condiciones sobre los interiores.

En el caso restante $y$ se conserva en segundo lugar, de modo que se conserva la proyección original. La razón por la que se adelanta $H$ en este caso implica $w(y)<J+\xi b$ y $H-J\ge2\xi b$. Así $H-w(y)>1$. En la palabra de $H$ se usa el extremo preparado de $y$ y el otro extremo para $J$. Aunque $w(y)=J$, la segunda zona mide a lo sumo uno y en el mismo extremo ya estaba un bloque de centro. En la palabra posterior, al entrar $H$, las dos puntas antiguas tienen bloques de centro. Cualquiera cubre la zona de $H$, mientras que $J,y$ no tienen zona. El centro $y$ pertenece al interior y no vuelve a incorporarse. Funciona también si la palabra con ambos auxiliares es la última.

## Tercera ronda. Intercalación y cambio de color

Para un color con $n_i$ posiciones, antes y después de un empate con parámetro $x$ el recuento difiere de $x n_i$ en a lo sumo uno. Es cierto en todos los cortes, incluidos los extremos. Dado un prefijo de $k$ interiores y $u=k/n$, esto da
$$
 \sum_i|k_i-u n_i|\le \sum_i|k_i-x n_i|+|xn-k|\le 2l .
$$
Los aportes medios adheridos están entre cero y uno. El error por reemplazar la suma de esas medias por $u\sum_i V_i$ está por tanto controlado sin importar el tamaño de las clases.

Para aplicar Balance por color se puede restar de cada masa de bloque el borde izquierdo de su intervalo de pesos de centro. Las diferencias quedan en $[0,h+1]$. La asignación permuta bloques enteros del mismo color, sin perder la correspondencia de cada letra con su grupo. El factor $7\sqrt l+2$ domina el del lema y se conserva al invertir porque el error total sobre todos los centros es cero.

La secuencia de parámetros del color que aumenta entrelaza estrictamente a la anterior. Para $n_p=1$ la lista vieja de ese color es vacía. Si el bloque de interés es del propio color $p$, antes de su parámetro aparecen las mismas cantidades de cada color en ambas listas al cortar en el rango indicado. Los posibles empates de otros colores se cortan en el mismo lugar por la prioridad fija. Si es de otro color, la diferencia en el número de $p$ que preceden a esa posición fija es cero o uno. La alternativa de uno significa que el antiguo prefijo de $k$ interiores termina exactamente en esa posición de color $i$. Esto sigue valiendo en empates con una posición de $p$ y con el orden de desempate invertido.

La variación de la media de $p$ multiplicada por el recuento antiguo está acotada por $h$, ya que una sola letra nueva se incorpora al color. Si hay intercambio, la letra de la mixta que interesa difiere de $W$ en menos de uno por su zona no vacía. Las respectivas medias nuevas difieren por tanto en a lo sumo $2h+1$. En total se pagan a lo sumo $3h+1$, incluso al cambiar de intervalo de pesos.

## Cuarta ronda. Hueco distinguido y rangos extremos

Con $n$ interiores como máximo $n+2$ unidades de base están adheridas. Hay suficientes ordinarios para $L_n$, incluso con $D<2(n+2)$. Cada meta del relleno puede redondearse por defecto con error a lo sumo uno. La última usa toda la masa ordinaria, pues no hay restricción sobre el número de bloques del hueco.

Si el hueco distinguido tiene rango $j$ en la lectura original, en la inversa tiene rango $n-j$. Para $k<n$ el relleno acumulado al final del hueco invertido es el total menos el acumulado original al final del hueco $n-k-1$. De aquí
$$
 1-[n-k-1\ge j]=[k\ge n-j].
$$
El término grande $L_n$ queda exactamente del lado correcto, también para $j=0,n$. La corrección de la parte uniforme cuesta a lo sumo $(U-L_n)/n\le 2(n+2)/n\le6$. Con el error de redondeo original, la cota siete sirve en ambas lecturas. En $k=n$ vale el total. Si no hay interiores solo hay un hueco, con $|U-L_0|\le4$, cubierto por la cota de (1).

La elección sucesiva del mismo rango en el sentido de la comparación siempre es posible porque en la nueva hay una posición más. Por tanto los dos indicadores de los términos grandes coinciden. Tanto $L_n$ como $Z_n$ cambian en a lo sumo dos. En los términos con fracciones, para $n\ge2$ el cambio se acota por $2+2(n+1)/n\le5$. Para $n=1$ el único prefijo nuevo pertinente tiene $k=0$, así que no se divide por cero.

## Quinta ronda. Margen y cierre

Los errores de ambas palabras en (1) aportan $2E+4l+18$. Se añaden $3h+1$ por las medias, cinco y dos por los términos uniformes y distinguidos, y uno por la diferencia entre las adhesiones de los auxiliares iniciales. Resulta $2E+4l+3h+27$. Para verificar la desigualdad de escala usamos
$$
 2E\le18(Rb/\sqrt l+\sqrt l),\qquad
 Rb/\sqrt l\le\xi b/10^4,\qquad
 \sqrt l\le l\le\xi b/10^4.
$$
También $h\le Rb/\sqrt l$ y $1\le l$. En total basta $70\xi b/10^4<\xi b/2$. El avance desde el corte antiguo hacia el inicio nuevo es no negativo y a lo sumo $b/4+\xi b/2\le b-1$. El siguiente bloque antiguo, que en el último hueco es el auxiliar de cierre, pesa al menos $b$. La zona de la mixta interior cabe en ese bloque antiguo.

La zona del auxiliar inicial $H$ puede ser más larga que uno al haber adelantado su incorporación. Está acotada por $H-J+1\le b/4+1\le b$, y el bloque inicial antiguo tiene masa al menos $b$. La del auxiliar opuesto $J$ se controla desde el otro extremo con longitud a lo sumo uno. Los ordinarios no tienen zona. Así se sirven los cortes de la palabra entera, con extremos abiertos permitidos en las zonas y sin exigencias nuevas sobre la proyección inicial o la cantidad de centros.

**Dictamen favorable.** No encontré objeciones pendientes.
