# Revisión independiente de las posiciones fijas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [POSICIONES_FIJAS](POSICIONES_FIJAS.md). Revisé a mano los cuatro apartados de la prueba. No hice una enumeración de geometrías.

## 1. Escala y series

La dilatación multiplica la serie evaluada en $t^w$ por $[w]_t^3$. También se verifica directamente en una pila de contracciones reales. Los desplazamientos se multiplican por $w$, los espesores satisfacen $[cw]_t=[w]_t[c]_{t^w}$ y cada escalera se dilata en sus dos ejes. El grado de cada esquina pasa de $D-3$ a $w(D-3)+3(w-1)=wD-3$.

Para una terna, el par de letras de pesos $x,y$ aporta en (2) de [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md) el factor
$$
 t^{-x}+t^{-y}-t^{-x-y}-1=-t^{-x-y}(1-t^x)(1-t^y).
$$
De aquí se obtiene la variación indicada, simétrica en los tres pesos. Por eso una fila de pivote ordinario puede pagar varias ternas que en la geometría usarían ordinarios diferentes como pivote. Se usan unidades distintas en la fila y se paga cada terna una sola vez.

## 2. Reservas en los pisos de marca

En cada piso las ternas con dos o tres marcas consumen disjuntamente marcas posteriores. Un uso repetido obligaría a repetir el par formado con el pivote. Las unidades consumidas por ternas de dos marcas son a lo sumo $d_i$, que incluye también casos ya pagados. El prefijo paga $u_i$ de las $f_i$ ternas y deja $2(f_i-u_i)$ unidades comprometidas en parejas. Si $f_i\ge T$, el saldo es al menos $n+T-d_i-2f_i\ge T$. Si $f_i<T$, es al menos $n-T-(r-1)\ge T+1$. Los pisos iniciales permiten todos los pagos simultáneos porque quedan al menos $n-T\ge T+r$ ordinarios.

## 3. Posiciones y ventanas

Las primeras $j$ partes marcadas de un piso proporcionan $j$ marcas distintas de peso al menos $P_j/2$. La cota incluye la parte formada por una marca y una unidad. Se deduce $P_j\le2a_j$. Los intervalos prescritos son disjuntos y terminan a más tardar en $2A=T$. La reserva de unidades sueltas alcanza para llenar todos los huecos interiores, sin tener que dividir parejas.

Para la transición en que se retira una marca de peso $b$, una parte anterior de tamaño $h\le b+1$ no impide ningún corte entero. Si $P_j>b+1$, las primeras $j$ partes son parejas de marcas, dado que cada marca aún presente pesa a lo sumo $b$. Se obtienen $2j$ marcas de peso al menos $P_j-b$. Sobreviven al menos $2j-1$ en la fila siguiente. Su reparto en grupos de a lo sumo dos exige por lo menos $j$ partes de ese tamaño mínimo. Así existe el nuevo intervalo de índice $j$ y cubre todo el abierto prohibido anterior, incluso cuando cambia la cantidad total de partes marcadas. Como $0<x$ y $x+b$ es menor que la masa anterior, ningún extremo global puede actuar como testigo de un corte propio.

## 4. Parejas ordinarias y cierre

La suma libre toma las longitudes $n-1,\ldots,2$ y resta $r$ en las primeras $T$. En cada fila se descarta a lo sumo una unidad por paridad. Quitar también la pareja final deja capacidad al menos $(\binom n2-rT-n-1)/2$. Para $n\ge12$ se usa $rT\le n^2/16$ y $n^2/16+n+1\le n(n-1)/6$, con igualdad en la segunda cota para $n=12$. Para diez y once ordinarios se tiene $rT=4$. Para nueve las capacidades efectivas son $3,3,2,2,2,1,0$. Suman trece frente al máximo de doce ternas.

Las partes reservadas del prefijo no cambian de posición. Al abrir una se crea un corte una unidad antes del extremo anterior. Los demás cambios ordinarios solo encuentran partes anteriores de tamaño uno o dos fuera de las reservas. La transición de salida del prefijo tiene ancho $a_1$ y todas las partes miden a lo sumo $a_1+1$. Al salir de la última marca solo quedan partes de tamaño uno o dos. La exclusión de la última pareja garantiza dos partes incluso en el piso de masa dos. La serie y la pureza se siguen de los pisos así obtenidos.

La hipótesis de divisibilidad permite trabajar con cortes enteros tras normalizar. El presupuesto de unidades y la cota de tres puntos por recta son hipótesis de esta prueba.
