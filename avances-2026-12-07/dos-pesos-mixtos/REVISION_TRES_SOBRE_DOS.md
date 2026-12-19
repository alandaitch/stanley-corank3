# Revisión independiente de Tres sobre dos

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [Tres sobre dos](TRES_SOBRE_DOS.md) a mano y con un [programa independiente](rev_tres_sobre_dos.py) escrito desde la descripción matemática. No consulté los programas ni registros de otros. El [registro](rev_tres_sobre_dos.log) corresponde a la versión final de mi programa. Trabajé con los perfiles formales, sin enumerar geometrías ni valores numéricos de pesos.

## Primera ronda. Perfiles y comparación de prefijos

Las tres parejas de centros $ad,af,df$ dan las únicas demandas que no son puramente inferiores. Si $adf$ es terna, ninguno de esos pares puede estar en otra y necesariamente $q=A$. Si no lo es, cada par determina a lo sumo una letra de la base. Por ello se tienen $3^3+1=28$ datos ordenados. Para el último perfil hay que conservar cuál de los símbolos corresponde a $d$, pero su posición en la palabra se puede elegir una vez obtenida. Si hay dos iguales, cualquier asignación sirve.

En $P$ las reservas de $q$ y $r_1$ no se solapan, aun si tienen el mismo color. De coincidir en una letra $v$, la recta de $a,v$ contendría también $d,f$. Ninguna de esas reservas puede intervenir en una pareja inferior de $P$. En $Q$ la reserva de $r_2$ está fuera de las parejas inferiores y del símbolo de $q$ por la misma unicidad aplicada a $d,v$. Así las tres filas admiten todas las aperturas necesarias para los emparejamientos reales. Los topes $p_i,z_i\le2$ incluyen la letra ausente de $R$. Los inventarios que admiten menos geometría de la que sugiere esta prueba solo agrandan la tabla.

La base de una columna de prefijo de tipo $(n,m,e)$ se cuenta por
$$
 \gamma n+(\beta-\gamma)m+(\alpha-\beta)e+
    (\delta-\alpha)\mathbf1_d.
$$
Las diferencias de indicador son cero o uno por el único paso en que aparece $d$. La suma de coeficientes activos vale $\beta,\alpha,\delta$ sucesivamente. Esto justifica los tres anchos, incluidos los empates y el caso de pesos muy desiguales. En particular es correcto contar $Z$ con $m=1$. La apertura de una pura en la fila objeto solo añade cortes, y cerrarla en la fila origen solo retira condiciones.

## Segunda ronda. Reducción, marcas y cálculo

Al restar el mínimo común de mixtas se conserva cada resto puro y al menos una coordenada queda en cero. Si el máximo alcanza cinco, los dos tamaños valen al menos cinco, y los términos no reducidos de ambos máximos son a lo sumo $1+2$. Los que se reducen bajan exactamente dos. Por tanto el paso es válido y al detenerse basta recorrer hasta cuatro. Achicar luego los tamaños en pares no puede rehabilitar un paso descartado.

Los soportes se anidan porque la modificación actúa siempre sobre todas las cantidades de al menos dos. Una coordenada que abandonó el soporte acaba en cero o uno. Una coordenada que tuvo estrictamente más reducciones es, antes de ellas, estrictamente mayor que la que tuvo menos, aunque los dos restos finales se ordenen al revés. Para empates decide el resto. Así $x_i+2j_i$ detecta exactamente las comparaciones necesarias, incluida la excepción colineal. Comprimir las multiplicidades conserva la lista de soportes distintos y cada uno fue usado por lo menos una vez. Por eso puede devolverse una copia antes de buscar el núcleo mayor. Pedir las mismas marcas aunque se haya usado la única copia de ese tipo aumenta la exigencia.

Para restaurar un grupo interior, sean $N,N'$ las longitudes de las marcas. Un corte estrictamente anterior a la primera tiene longitud a lo sumo $N-1$, luego su testigo llega a lo sumo a $N\le N'$. Un corte posterior tiene longitud al menos $N+1\ge N'$ y su testigo también. Al añadir ambos grupos puede conservarse incluso un testigo que antes coincidía con la marca, eligiendo el borde apropiado. Los interiores se comprueban con el desplazamiento de marcas y los finales conservan ese desplazamiento por igualdad de inventarios. Esto da una inducción en el número de copias de una o varias palabras.

La tabla de comparaciones locales se verifica sumando $B=(1,1,0)$ y $C=(1,0,0)$, con $X=B+C$. Para $XX$ contra $LS$ el corte medio avanza en la segunda coordenada en uno más el desplazamiento, y contra $SL$ en uno menos. En el sentido opuesto se usan ambos extremos de los bloques según la primera coordenada. Para $LS$ contra sí misma o $SL$ contra sí misma, si los dos desplazamientos coinciden se cierra hacia el final con cero y hacia el principio con uno. El tercer incremento no cambia. Verifiqué también por programa cada condición suficiente de las siete filas para todas las diferencias de marca, las nueve reposiciones de borde y las cinco interiores.

La suelta de $C$ requiere atención incluso si inicialmente no hay ninguna $X$. En ese caso queda primera y la marca justo detrás. Si se ponen $XX$ en el interior se hacen preceder a las puras en la marca y se obtiene el contacto. Si solo entran mixtas por el prefijo, quedan antes de la primera $C$. Si ya había contacto, separar el corte de contacto con nuevas $X$ sigue dando contacto. La única pieza interior con puras en $R$ es $0101$ y en su presencia se certificó un contacto que no cruza la marca. Los sufijos no rompen ninguna de estas condiciones.

El programa genera las permutaciones distintas de cada multiconjunto. Para buscar una cadena de cuatro palabras codifica los prefijos por $64n+4m+e$. Un conjunto de bits registra las demandas abiertas y otro las cubiertas por los prefijos cerrados de la palabra siguiente. Los tres campos no colisionan en el dominio usado y se controlan sus cotas. El recorrido con retroceso conserva el corte de la marca y las diferencias de la segunda coordenada. El resultado solo se reutiliza para los mismos inventarios y las mismas condiciones de marcas y contacto. Después se reconstruyen los tres inventarios de prefijo y se verifica directamente cada comparación, sin codificación de bits. También se comprueban reservas, letras, contacto y marcas del testigo.

| Parámetro | Cantidad |
|---|---:|
| Datos superiores ordenados | 28 |
| Órdenes de rangos antes de filtrar | 75 |
| Núcleos irreducibles con datos superiores y restos | 7 130 |
| Listas con órdenes de rangos admisibles | 143 054 |
| Excepción colineal | 3 448 |
| Cadenas directas | 139 023 |
| Cadenas al reponer una copia | 583 |
| Listas sin cubrir | 0 |

Las últimas tres contribuciones positivas suman 143 054. La segunda comprobación se hizo sobre 23 884 testigos distintos con sus requisitos. El programa usa solo la biblioteca estándar de Python y se ejecuta con aserciones habilitadas.

## Tercera ronda. Excepción y base

En la excepción $adf$ es la única terna que usa más de un punto superior. Las dos filas previas a $f$ se pueden intercambiar para dejar las cantidades de mixtas monótonas, incluso en los empates del extremo. Se usan las palabras y la entrada de [Exteriores, §§3 y 4](EXTERIORES_PESOS.md). El programa verifica por suma de prefijos las seis disposiciones del paquete especial y los dieciocho núcleos de entrada, con apertura de todas las puras del origen. Los paquetes ordinarios tienen los dos estados $LS,XX$. Pasar de $XX$ a $LS$ admite el avance positivo, y pasar de $LS$ a $XX$ el negativo. En la reducción de entrada, añadir un prefijo $XX$ bajo un ordinario permite cualquiera de sus dos estados. El sufijo $LS$ bajo un ordinario admite las comparaciones inversas por el desplazamiento del final. En la reposición de pares fijos no se modifica ninguna mixta. La única retirada inicial que puede dejar $k=0$ con posterior reposición de mixtas por delante tiene $k=2$ y $c$ par, así que no se necesita contacto de una suelta. Estas comprobaciones usan solo pesos de base y la cota por el centro saliente.

Con el bloque superior a la derecha los cortes de la base no reciben desplazamiento y se usan los avances positivos. Con el bloque a la izquierda se agrega el peso del centro que sale a los avances locales de $[-\beta,0]$. En el último paso el bloque de un centro pasa a ser el de ambos, sin corte interior previo que requiera testigo. Sus bordes siguen en las ventanas. Esta es la razón por la cual intercambiar los centros sirve aun si el primero es más pesado que el segundo. El argumento usa los lemas locales de Exteriores y permite la terna $adf$ por esta comprobación adicional.

En la base, las cotas para $H=\#BBC$, $Y=\#BCC$ y $F=\#BBB$ son las de [Dos sobre dos, §5](DOS_SOBRE_DOS.md). En particular $k$ existe incluso con $b=1$, donde vale cero. El valor $r-h_r=1$ se presenta a lo sumo dos veces. De $3\lfloor t/2\rfloor\ge t$ salvo $t=1$ se deduce capacidad de $BB$ por $3F+H\le\binom b2$ e integridad. Para $c$ par la pérdida de plazas de $CC$ es a lo sumo $H$. Para $c$ impar y $H\le b-1$ no hay pérdida. Para $c$ impar y $H>b-1$ la pérdida es a lo sumo $H-(b-1)$, suficiente por $2(H+Y)\le bc$.

En la bajada desde $R$ se puede retirar la suelta de $B$ o deshacer una pareja cuando el número de mixtas se mantiene. Si baja por primera vez, el contacto de la $C$ suelta permite emparejarla con la recién liberada. Antes de la segunda bajada ya no hay $B$ puras. En adelante se prolonga el único grupo impar de $C$ hacia una mixta vecina o se crea uno si todos eran pares. Se conserva en cada paso la capacidad máxima de parejas de ambas clases. La ordenación de los bloques de $R$ no requiere un prefijo único de mixtas.

El arranque y la serie usan [Extremos](EXTREMOS_TIPOS.md). Una base de rango menor que tres contribuye inicialmente con el vacío, y las rectas largas internas de $C$ están contabilizadas en la pieza monocroma cuando tiene rango tres. Cada terna exterior corrige exactamente el producto de sus tres factores. Las letras superiores se asignan a los símbolos del tipo que corresponde en cada fila, independientemente del orden hallado. El peso de $f$ solo determina el espesor de la última losa. No encontré hipótesis adicionales ni un caso abierto dentro del enunciado.
