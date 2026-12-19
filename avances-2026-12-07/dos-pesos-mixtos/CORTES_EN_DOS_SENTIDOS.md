# Transportar las parejas inferiores entre los cortes de una clase

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado para cuatro colores

Usamos [CUATRO_COLORES_INTERNAS](CUATRO_COLORES_INTERNAS.md), abreviada CI. Las clases no vacías $A,B,C,D$ tienen pesos $\alpha\ge\beta\ge\gamma\ge\delta$ y tamaños $a,b,c,d$. Toda recta mixta de al menos tres puntos es una terna con puntos de tres clases distintas.

**Teorema.** Las clases $A,D$ pueden tener geometrías internas arbitrarias. Supongamos que $C$ tiene primer piso libre en el sentido de CI. En $B$ pedimos un primer piso libre y una pila unitaria con cortes en dos sentidos como en §2, en la misma construcción. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. Se permite **cualquier** cantidad realizable de ternas $BCD$.

En particular, basta que las rectas internas de $B,C$ tengan hasta tres puntos y se cumpla, en cada una de esas clases de tamaño $n\ge2$ con $f$ ternas, la desigualdad
$$
 f\le\lfloor(n-2)^2/4\rfloor .
$$
Esto es automático para $n\ge9$. Con un punto no se impone condición. Por ejemplo, se admiten simultáneamente todas las ternas mixtas compatibles con las incidencias, aunque los cuatro colores tengan además ternas internas y cada clase tenga al menos nueve puntos. La prueba es a mano.

## 2. El transporte

Sean $P,R$ listas de enteros positivos de masas $k,k-1$. Usamos los cortes incluidos los extremos, también para la lista vacía. Pedimos ambas condiciones.

1. Para cada corte $r$ de $R$ hay un corte $p$ de $P$ con $p-r\in\{0,1\}$.
2. Para cada corte $p$ de $P$ hay un corte $r$ de $R$ con $p-r\in\{0,1\}$.

La primera es la ventana usual. Las dos valen automáticamente si todas las partes de ambas listas son unos o doses. En efecto no pueden faltar dos enteros consecutivos entre los cortes. En los extremos se usa cero o la masa total. De aquí y de CI, §2, resulta el criterio numérico del §1.

Multiplicamos las partes por $\beta$. En cada corte de $P$ podemos intercalar una lista de partes adicionales. Pueden ser masas arbitrarias. Cada una se traslada al corte de $R$ de índice numérico $g(p)$ en unidades, donde $g(p)$ es una elección cualquiera de la segunda condición. Como $g(p)\in\{p-1,p\}$, la elección es no decreciente. En los empates respetamos el orden previo de todas las partes intercaladas.

**Lema.** Cada corte de la lista nueva ampliada tiene un corte de la anterior ampliada en la ventana de ancho $\beta$.

**Prueba.** Si el corte nuevo está junto a una parte intercalada usamos el mismo lado de esa parte antes de trasladarla. El total intercalado anterior a esa posición se conserva. La diferencia es $\beta(p-g(p))$.

Supongamos que en el corte $r$ de $R$ no hay partes intercaladas. Por la primera condición hay un corte $p=r$ o $r+1$ de $P$. Todas las partes intercaladas antes de $p$ llegan estrictamente antes de $r$, pues su destino es a lo sumo $r$ y ninguna llega a $r$. Todas las posteriores llegan estrictamente después por el mismo argumento. Si había partes en $p$, llegan todas al mismo lado de $r$. Usamos el corte tras ellas si llegaron antes y el corte delante de ellas si llegaron después. Así se vuelve a contar la misma masa intercalada. El aumento es $\beta(p-r)$. Esto prueba el lema. $\square$

El mismo test vale si al final se fusionan partes intercaladas que llegan consecutivas. Solo se quitan cortes nuevos. En particular se pueden transportar parejas ya fusionadas y hacer otras fusiones después.

## 3. Aplicación

Se conservan la construcción de las columnas de $A$ y la salida de la última columna de CI. Al abrir su palabra y quitar la primera letra de $B$ se tienen $\min(c,d)$ parejas disjuntas marcadas entre $C,D$, consecutivas en la palabra resultante. El primer piso interno de $B$ usa todas las letras de $B$ restantes por separado.

Elegimos las activaciones de las parejas marcadas de forma creciente durante los $b$ pisos de $B$. Si se requieren $Y$ ternas de tipo $BCD$, escribimos $Y=ub+v$ con $0\le v<b$. Mantenemos $u$ parejas fusionadas desde el principio. Si $v>0$ fusionamos otra desde los últimos $v$ pisos. Alcanza por $Y\le b\min(c,d)$. Este primer piso de $B$ cabe en la columna final de $A$ como en CI, §4.

Tomamos como partes intercaladas las letras de $C,D$ o sus parejas cerradas. Aplicamos el lema de §2 en cada paso interno de $B$. Dos letras de una pareja marcada todavía abierta estaban inicialmente en el mismo corte de $B$, sin nada entre ellas. Viajan juntas porque se elige un solo destino por corte y se conserva el orden global. Cuando llega su activación siguen consecutivas. Después viajan fusionadas. Las listas de partes se conservan salvo por las fusiones previstas y por la evolución interna de $B$.

En el último piso de $B$ no quedan letras de esa clase. Se cumple la misma salida a $C$ de CI, §4. Abrimos las parejas y borramos una letra de peso $\gamma$. La primera lista individual de $C$ admite el resto de la pila y la pieza de $D$. La cuenta de la serie en CI solo usa los multiconjuntos de partes de cada piso. Por tanto sigue valiendo con los nuevos órdenes. Esto prueba el teorema. $\square$

## 4. La condición adicional importa

Sean $P=(1,1,1,1)$ y $R=(3)$. La primera condición vale. Para el corte 2 de $P$ no hay destino porque faltan en $R$ los cortes 1 y 2. Intercalemos una parte de peso diez en ese corte con $\beta=1$. En $(1,1,10,1,1)$ los cortes propios son $1,2,12,13$. Si en la nueva lista va primero diez se pide $[10,11]$ y si va primero tres se pide $[3,4]$. Ninguna ventana contiene un corte anterior. El ejemplo limita el lema de transporte con partes arbitrarias. No excluye otros pegados ni afirma que una pareja del §3 pueda pesar diez cuando $\beta=1$.

[Revisión independiente](REVISION_CORTES_EN_DOS_SENTIDOS.md).
