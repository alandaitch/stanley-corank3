# Segunda revisión de Centros con cociente acotado y sin límite de franjas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel, sin consultar código del autor ni otros dictámenes sobre esta nota. No hay prueba general.

Dictamen favorable para [Centros con cociente acotado](COCIENTE_ACOTADO.md).

## Ronda 1. Elección, cambio de orden y entrada

En el barrido, dos mínimos sucesivos distan más de $b/4$. Tanto el número de tramos cerrados como el total incluyendo el que admite auxiliares quedan por debajo de $s=\lceil4R\rceil+2$. En el primer tramo el umbral aumentado deja a lo sumo $2\xi b$ de ancho, y en los demás basta $\xi b$. Los intervalos correspondientes cumplen el ancho relativo de [Número de franjas](NUMERO_DE_FRANJAS.md). Si el barrido no fija auxiliares se puede aplicar allí la lista original completa. Si los fija después de tramos cerrados, la última clase anterior termina a lo sumo en $J-b/4+2\xi b\le J-b/8\le J-1$. Esto deja sin zona a cualquier bloque de uno de esos centros en el paso que incorpora $J$.

Con anteriores se conserva el orden hasta la palabra de $J$. La reserva adicional para $JH$ es ordinaria por la ausencia de tres centros colineales y es admisible en la última palabra de Número de franjas. Si no hay anteriores y $H$ era el segundo centro, basta la reserva de entrada. En la palabra de $H$ la reserva para el paso siguiente es distinta del bloque de $J$ por la misma razón y se puede colocar al otro lado. Al incorporar $H$ se deja a $J$ en el extremo opuesto. Su masa de bloque no supera $H$ por la separación elegida.

Si no había anteriores y se adelantó $H$ respecto del segundo centro $y$, necesariamente $w(y)<J+\xi b$. De lo contrario el primero que superaba o alcanzaba el umbral de $\xi b$ era $y$. Por la búsqueda especial $H\ge J+2\xi b$, y $w(y)\le H-1$. Ahora la secuencia $J,y,H$ preserva la reserva de la entrada real. Al agregar $y$ se protege desde un extremo su bloque por la reserva $yH$ y desde el otro el bloque de $J$ por el bloque antiguo de $J$, incluso si $w(y)=J$. Al agregar $H$ el bloque antiguo de cualquiera de los dos extremos sirve para la zona de longitud a lo sumo uno, y los demás bloques son inocuos. Los posteriores que faltan pesan al menos $w(y)$, por lo que cada uno es máximo entre los interiores al incorporarse.

Se incluye la posibilidad de que no queden posteriores y la primera palabra con ambos auxiliares sea ya la final. El peso libre nunca se incorpora como letra de una fila. Si existen posteriores de peso inferior a $H$, la comparación final de §6 considera explícitamente las zonas de $H$. No se presupone que las letras de toda la palabra tengan peso a lo sumo el avance.

## Ronda 2. Colores y relleno

En una fila con $n>0$ interiores, las posiciones del color $i$ se espacian con los puntos medios de $n_i$ intervalos iguales. Si se detiene el prefijo en el último parámetro incluido, aun partiendo un empate, se cumple $|k_i-xn_i|\le1$. Sumando y luego reemplazando $x$ por $u=k/n$ se obtiene $\sum_i|k_i-un_i|\le2l$. La desviación de un bloque respecto de la media de su color está en $[-h-1,h+1]$. Aplicando [Balance por color](BALANCE_COLORES.md) a esas desviaciones se obtiene el error $E$ porque $4+2\sqrt2<7$. Al invertir el orden sirve el complemento del prefijo y el error conserva su valor absoluto. La sustitución de los aportes de cada color por su parte proporcional respecto de todos los interiores cuesta a lo sumo $2l$.

La suma de los aportes de base adheridos se acota por $n+2$. Queda suficiente masa ordinaria para $L_n$. Si se prescribe el hueco de rango $j$ en el sentido de la comparación actual, tiene rango $n-j$ en el sentido inverso. En la fila siguiente hay un hueco de ese último rango porque aumentó la cantidad de interiores. Los objetivos acumulados son no decrecientes y el último agota todos los ordinarios. Al completar con bloques de masa a lo sumo uno, el error de redondeo se acota por uno.

En una lectura reflejada, para $k<n$ se excluye exactamente el relleno original hasta el rango $n-k-1$. El excedente completo se cuenta si y solo si $j>n-k-1$, equivalente a $k\ge n-j$. El cambio del componente repartido cuesta $(U-L_n)/n\le6$, incluido $n=1$. Con el redondeo el error es a lo sumo siete. En $k=n$ se usa la masa total. Las dos contribuciones de los auxiliares valen a lo sumo dos, dando el error $E+2l+9$ en (1). Para $n=0$ el único hueco tiene relleno $U$ y $|U-L_0|\le Z_0\le4$, por lo que no hay división por cero.

## Ronda 3. Intercalación y límites de las zonas

Los puntos medios para el color incorporado $p$ entrelazan estrictamente a los anteriores. Si un parámetro nuevo de ese color ocupa la posición de interés, el número de parámetros propios antes es igual en ambas listas. Las otras posiciones quedan cortadas en el mismo lado incluso ante empates, porque en una única comparación ambas palabras se leen en el mismo sentido físico y con el mismo desempate. Si la posición es de otro color $i$, su lugar relativo en la lista sin $p$ es fijo. La diferencia de cantidades de $p$ antes de ella es cero o uno. En el segundo caso, para completar los $k$ interiores antiguos hay que tomar precisamente el bloque de ese lugar de color $i$. Éste es el único intercambio. El argumento también cubre un color $p$ inicialmente vacío.

La variación de la media de $p$ multiplicada por la cantidad antigua cuesta a lo sumo $h$ por el promedio tras una inserción. En el intercambio, el bloque nuevo peligroso de color $i$ contiene una letra de peso en $(W-1,W]$. La diferencia de medias nuevas de $i,p$ es a lo sumo $2h+1$. Los otros sumandos de (1) cuestan a lo sumo cinco por el componente proporcional y dos por el excedente, pues sus indicadores coinciden exactamente. En $n=1$ se usa $k=0$ y el componente proporcional desaparece en ambas palabras.

Al restituir el primer auxiliar en cada fila se agrega error a lo sumo uno respecto de $H-J$. Sumando se obtiene
$$
 2(E+2l+9)+(3h+1)+5+2+1=2E+4l+3h+27.
$$
Con $E\le9(Rb/\sqrt l+\sqrt l)$, $Rb/\sqrt l\le\xi b/10^4$ y $1\le\sqrt l\le l\le\xi b/10^4$, esta expresión es a lo sumo $70\xi b/10^4<\xi b/2$. Se obtiene $0\le z-t\le b/4+\xi b/2\le b-1$. Al corte antiguo le sigue un bloque de masa al menos $b$, incluso cuando se han agotado los interiores y le sigue $H$. Ningún relleno permanece entre ese corte y el bloque. El inicio nuevo por $H$ tiene zona de longitud a lo sumo $H-J+1\le b$, y el de $J$ visto desde el otro lado a lo sumo uno. Ambos cuentan con bloques antiguos suficientes.

Se conservan en todas las palabras los grupos reales, la entrada original y las ventanas de la pila. No quedan objeciones.
