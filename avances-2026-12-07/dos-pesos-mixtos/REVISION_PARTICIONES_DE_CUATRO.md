# Revisión independiente de PCTT1 y PCTT2

**Dictamen.** Las dos construcciones dan una O-sucesión pura para todo $g\ge2$ bajo las hipótesis de [Particiones en grupos de hasta cuatro dobles](PARTICIONES_DE_CUATRO.md). Incluyo el caso $g=3$ de PCTT1 sin restricción adicional sobre las ternas libres. Revisé primero los argumentos y los datos de marcas. Luego contrasté las fórmulas con el texto final. Escribí programas propios sin consultar el código ni los registros de la búsqueda.

## Masas y series

Cada pareja exterior pertenece a un grupo a lo sumo una vez. De ahí $L\ge2y$ para geometrías reales. Basta $L\ge0$ en los bloques formales. Las parejas restantes de dobles suman $L+dy$, con $d=g-2$. Cada terna libre consume tres. Las masas de igual valor se cuentan con repetición.

Puede deducirse (1) directamente. Un conjunto del dual es independiente cuando su complemento genera $N$. Por definición de h,
$$
(1-z)^3h(z)=\sum_{S\text{ genera }N}z^{n-|S|}(1-z)^{|S|}.
$$
La suma sobre todos los subconjuntos vale uno. Los de tamaño hasta dos no influyen módulo $z^{n-2}$. Cada conjunto no generador de tamaño mayor tiene rango dos por la cota sobre los pesos. Está en una única recta. La suma sobre los subconjuntos de una recta de masa $m$ vale $z^{n-m}$. Esto prueba (1) sin depender de otras notas.

En una celda de edad $j$ la columna termina en grado $n-3-j$. Al multiplicar su serie por $1-z$ se resta $z^{n-2-j}$. Con $G=n-1$, la franja de ancho $a$ precedida por $P$ columnas aporta a $(1-z)^2E$ el término
$$
z^P-z^{P+a}-z^{G-a}+z^G.
$$
El telescopaje incluye el rayo final de altura cero. Cada ancho resta una recta de masa $a+1$. Para cada histograma $D$ de masa $m$ del §2, los coeficientes leídos desde la edad $m-2$ hasta la edad uno son $1,2,\ldots,m-2$. Por tanto
$$
(1-z)^2 z^{m-2}D(1/z)\equiv1\pmod{z^{m-2}}.
$$
Así se recupera el numerador requerido. Ambas series se agotan en grado $n-3$.

## Descomposición

En PCTT1 comprobé las congruencias de cada partición y las cuatro ramas del §4. Para $T$ congruente con uno o dos módulo tres, las cotas mínimas respectivas son $(4,2)$ y $(8,1)$. Las excepciones $f=3$ y $f=2$ dejan segunda coordenada nula. Las demás restas dejan cero o al menos dos. Se admiten los ocho tipos y el resto vacío.

En PCTT2 el control independiente representa $(s,p,t,b)$ por el índice $p+58(t+39b)$. El tamaño fija $s$. Para $y\le38$ se tiene $p\le57,t\le38,b\le28$. No hay acarreos. Partiendo del bit cero, tres rondas de desplazamientos por los índices de todas las particiones de $y$, con unión en cada ronda, dan exactamente las sumas buscadas.

Una segunda tabla parte del vector cero. Para cada tamaño $y$ se unen los conjuntos alcanzables a tamaño $y-y_i$ desplazados por el índice del bloque $i$, para todos los bloques con $y_i\le y$. Las 121 060 sumas admisibles están cubiertas. Se descartaron dos entre 121 062 distintas.

Si una partición no permite extraer masa doce con partes iguales, suma a lo sumo $11+10+9+8=38$. La elección puede variar entre las tres particiones. Para tamaño $v$ se tiene $L\ge v(v-6)/2$ porque $\binom{k}{2}\le3k/2$ para $k\le4$. La cota sirve para ambas piezas de tamaños doce e $y-12$ y justifica el filtro finito solo para $y<6$.

## Márgenes y capacidad

En el §3 el orden no decreciente limita la exposición lateral a las primeras $(6-2y_i)_+$ filas. Cualquier camino a una marca externa por la derecha alcanza la última columna de una de esas filas. Le falta al menos un paso. Allí una marca local cuesta a lo sumo uno. Los tableros pequeños satisfacen esta condición. El mismo argumento de borde sirve en los cuadrados marcados.

En un cuadrado borrado del §4, toda marca dominante interior al rectángulo tiene ambas coordenadas al menos iguales a las de la esquina borrada, por paridad. Necesita dos pasos adicionales y una vecina los alcanza. Salir exige tres unidades adicionales en una coordenada. El cambio en las cuatro edades equivale a reemplazar tres parejas por una terna. Se trata de una identidad global de histogramas.

Verifiqué los dos patrones de borrados. Con un lado tres la capacidad es exactamente un tercio del área en cuadrados. Con ambos lados al menos siete la holgura es al menos $4/3$. Para $j\ge2$ bloques mayores, $4\binom j2/3\ge2j/3$ compensa toda pérdida por redondeo. Con a lo sumo uno, los productos cruzados son múltiplos de tres. Se pueden agotar primero las capacidades locales porque su suma no supera $\lfloor L/3\rfloor$. Los borrados admiten cualquier subconjunto.

## Aumento de la recta inicial

Al subir las marcas $2d$ filas se preservan las edades previas. Las nuevas franjas de dos y tres filas de cuadrados tienen capacidades $y-1$ e $y$. Como $y\ge3$ en PCTT1, dan en total al menos $\lceil dy/3\rceil$ cuando $d\ge2$. Para PCTT2 se mantienen todas las marcas.

Revisé en particular el §6 para $d=1$. Una marca superior que acortase el recorrido a la vecina derecha tendría, antes del traslado, coordenadas locales horizontales y globales verticales con $x\ge2j-1$, $v\ge1$ y $x+v<2j+2$. Las únicas posibilidades son $(2j-1,1),(2j,1),(2j-1,2)$. En los bloques no finales la paridad de las dos primeras filas las excluye. Se pueden usar los índices impares menores que $y_i$.

En el último bloque recorrí los candidatos en orden creciente. Acepté cada índice permitido salvo si acababa de aceptar su predecesor. Para los tipos $(3,0),(3,1),(4,2),(4,3),(8,1),(8,2),(0,2),(0,3)$ con capacidad interna máxima se obtienen respectivamente $1,3,5,7,4,7,3,5$ índices. En todos los casos alcanzan $\lceil y_i/3\rceil$. En cada frontera se conserva el último cuadrado. La suma de capacidades cubre $\lceil y/3\rceil$ y completa el intervalo de ternas.

## Controles reproducibles

El programa propaga el máximo exponente de la tercera variable desde el norte y el este. Cuenta los grados de los divisores por intervalos y compara cada coeficiente con tres sumas parciales del numerador deducido de las masas. En bloques sueltos comprueba también el histograma. En parejas ensaya una distribución por valor de $q$. El argumento de márgenes justifica la independencia de la distribución.

| Control con dos dobles iniciales | Casos | Coeficientes |
|---|---|---|
| PCTT1 bloques sueltos | 112 | 3 656 |
| PCTT1 parejas ordenadas y valores de q | 4 208 | 229 256 |
| PCTT2 bloques sueltos | 98 | 1 916 |
| PCTT2 parejas en orden no decreciente | 5 318 | 180 360 |

Para $d$ de uno a seis se probaron 1 251 casos de PCTT1 y 588 de PCTT2. Para $d=1$ el primer ensayo se detiene en $\lfloor L/3\rfloor$. Un control especial accede desde ese valor hasta $\lfloor(L+y)/3\rfloor$ en los ocho bloques y sus 64 parejas ordenadas. Son 39 y 545 casos respectivamente.

Desde la carpeta de esta nota, con Python 3.10 o posterior y aserciones activas, ejecutar

~~~sh
python3 -B revision_particiones_de_cuatro/control.py particiones_de_cuatro/ternas.txt particiones_de_cuatro/formas.txt
python3 -B revision_particiones_de_cuatro/franjas.py particiones_de_cuatro/ternas.txt particiones_de_cuatro/formas.txt
python3 -B revision_particiones_de_cuatro/franja_unica.py particiones_de_cuatro/ternas.txt particiones_de_cuatro/formas.txt
~~~

Los registros están junto a los programas con extensión `.log`. Las pruebas sobre parejas y franjas son controles adicionales. El argumento de ensamble vale para toda longitud y todo $g\ge2$.
