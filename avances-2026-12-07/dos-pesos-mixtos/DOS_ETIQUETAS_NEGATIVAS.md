# Redondeo con dos etiquetas negativas posteriores

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Use las hipótesis de [Partes consecutivas](PARTES_CONSECUTIVAS.md), con pesos
enteros y algún sitio no entero. Conserve la relación
$$
                    I+P=J+R
$$
de [Redondeo con dos alturas iguales](REDONDEO_CON_DOS_ALTURAS_IGUALES.md).
En esta ocasión se admite cualquier número de sitios nacidos en $j$.
Las letras $I,J$ son los espesores no enteros de las filas consecutivas $i,j$.
Las etiquetas positivas anteriores a $i$ forman $P$ y las negativas posteriores
a $j$ forman $R$. No hay positivas posteriores, por $U_{jk}=-M\rho_k\ge0$
para $k>j$ y $M>0$.

**Teorema candidato a mano.** Si $|R|=2$, ambos redondeos del texto citado
dan certificados enteros. Se redondea una coordenada horizontal hacia arriba,
la otra hacia abajo y se ajusta la altura de cada sitio conservando suma $n$.

**Corolario.** Use [Haces y recta dominante](HACES_Y_RECTA_DOMINANTE.md),
§1, con $\operatorname{rg}D=r$, $r\le4$ y pesos enteros. Se puede pasar
de sitios reales a enteros mediante el mismo redondeo.

En efecto, cada exterior determina $K$ rectas al unirlo a los puntos de $L$.
A lo sumo $r-1<K$ de ellas contienen otro exterior.
Luego cada exterior aparece solo en algún rayo y se aplica la conclusión
sobre partición de un peso de Haces. Si los sitios no son ya enteros,
Partes consecutivas exige al menos una etiqueta anterior a $i$, dos posteriores
a $j$ y dos etiquetas negativas posteriores distintas. Con $d=r+1\le5$ quedan
forzados $r=4$ y $|R|=2$.

## 2. El conteo de tramos

Sea $N$ el número de sitios nacidos en $j$. Cada negativo nace allí.
Por tanto $N\ge n_*\ge M$, contando con $M$ los positivos que usan dos pasos
de $j$. Los demás positivos usan un paso de $j$.
Los nacidos en $j$ que no son negativos son neutros, pues carecen de $i$.
Cada uno de estos últimos requiere un paso de $j$ y el hueco contiene
su destino, necesariamente posterior a $j$.
En efecto, el destino debe estar en su intervalo de duración y no puede
ser $x$ porque faltaría $i$.

Como en el §3 de Redondeo con dos alturas iguales, en un tramo entre heredadas
o auxiliares consecutivas de la fila $j$ los huecos suman $I+Q$.
Solo uno contiene $I$ o $J$, comparando el coeficiente de $J$ tras sustituir
$I=J+R-P$. Los huecos sin esas etiquetas proceden de positivos o de neutros
nacidos en $j$, así que contienen algún destino posterior. Por tanto en
los tramos con $I$ no hay nacimientos.
En los tramos con $J$ se tiene $Q=P$ y las etiquetas posteriores se reparten
entre los huecos formando una partición de $R$. Hay exactamente $M$ tramos
así, pues solo los primeros pasos de $j$ en los positivos con dos pasos de $j$
dejan $J$ en el hueco.

Cada hueco de estos últimos tramos contiene al menos una etiqueta posterior.
Con $|R|=2$ puede haber a lo sumo dos huecos en cada tramo.
Resulta $N\le M$ y por tanto $N=n_*=M$. Todos los nacidos en $j$ son
negativos y todos los positivos usan dos pasos de $j$. Hay un nacimiento
en cada tramo con $J$. Escriba $R=\{u,v\}$.
Los huecos de cada uno de esos tramos son
$$
                         u,\ J+v\qquad\text{o}\qquad v,\ J+u,
$$
sin fijar el orden horizontal. Si un positivo tiene destino $u$, los huecos
de sus dos pasos de $j$ son $J+u$ y $u$. Sus pasos son consecutivos.
Lo mismo ocurre con destino $v$. Por $U_{ju}=U_{jv}=M$ hay $M/2$ positivos
de cada destino. También hay $M/2$ tramos de cada tipo.

Todas las esquinas de $i$ sobreviven al pasar a $j$.
Vale la misma prueba por suma de cuadrados del §3 de la nota citada.
Cada uno de los $M$ tramos con $J$ da $Q=P$ y cada uno de los $M$
negativos aporta un hueco $P$ en $i$. El resto de las correspondencias
de aquella prueba queda intacto. En concreto, cada neutro con paso de $j$
usa inmediatamente un paso de $i$ con hueco $Q$. Los pasos neutros de $i$
sin paso de $j$ aportan exactamente las edades de las esquinas que desaparecieran.
La fusión de huecos daría un aumento estricto de la suma de cuadrados
si hubiese alguna desaparición.

## 3. Emparejamiento de signos

Cada esquina nueva de $j$ tiene exactamente una coordenada horizontal
no entera. Dé signo positivo a las que tienen ordenada no entera y negativo
a las de abscisa no entera. Use el desplazamiento del §5 de Redondeo con dos
alturas iguales con $0<t<1/2$. La variación de altura es el signo por $t$.

En las filas $k\in R$ todos los huecos son enteros. Los negativos no tienen
pasos de esas filas y en los otros caminos los pasos de espesores no enteros
aparecen por parejas consecutivas o faltan ambos. En la primera fila de $R$
están activas todas las esquinas nacidas en $j$, pues la fuente de cada
negativo contiene $R$. En la lectura de paridades
$X_0,Y_1,X_1,\ldots,Y_{l+1}$ solo cambian las paridades en esas esquinas.
Los signos son por tanto alternos, la mitad de cada clase.

En cada fila $k>j$ fuera de $R$, los únicos huecos no enteros son los de
los negativos activos. Son iguales, de masa
$$
                 I+P+\sum_{j<l<k,\ l\notin R} b_l ,
$$
por el mismo argumento del §4 citado. El orden de los pasos de índices
fuera de $R$ es decreciente porque $U_{kl}=0$ si $l>k$ está fuera de $R$.
Al leer paridades en esa fila, cada cambio en una esquina se cuenta con
signo contrario al de su variación de altura. Cada cambio en un hueco
tiene el signo de su variación de masa. La lectura empieza y termina en
paridad entera. Hay tantos cambios de esquina como de hueco.
Así las variaciones de los huecos coinciden como lista con las de las alturas
de las negativas activas, y se pueden asignar por igualdad de las masas originales.

Como hay tantos tramos de un tipo como del otro, y tantos de un signo como
del otro, se emparejan en parejas de tipo y signo contrarios.
En efecto, el número del primer tipo y signo positivo es igual al número
del segundo tipo y signo negativo, y recíprocamente.
A cada pareja se asigna un positivo de destino $u$ y uno de destino $v$,
respetando los valores de sus huecos.

Ahora en cada pareja se aplica el §6 de Redondeo con dos alturas iguales
con conjunto intermedio vacío. El tramo que sube tiene huecos $a,J+b$
y el que baja $b,J+a$, donde $\{a,b\}=\{u,v\}$.
Al sustituir $I,J$ por $I-t,2t,J-t$, el positivo de destino $a$ sustituye
$J,J$ por $J-t,J-t,2t$ y el de destino $b$ por $J-t,2t,J-t$.
El negativo que sube sustituye $I$ por $2t,I-t$ y el que baja por $I-t$.
La tabla de tramos de ese apartado se aplica por separado porque todos
los extremos heredados se conservan. Fuera de las parejas cada neutro
reemplaza $J,I$ por $J-t,2t,I-t$ si los tenía.

Se recuperan todos los destinos y se usa cada hueco una vez.
Se concluye por continuidad al llegar a $t=1/2$ y por el coeficiente en $n$,
como en la nota citada. El intercambio de ejes da el otro redondeo.
$\square$

## 4. Control

Ejecute `python3 control_dos_etiquetas_negativas.py`.
Vea `dos_etiquetas_negativas.log`.
El programa verifica las cantidades de parejas para distribuciones de
dos tipos con signos alternos, los balances en las lecturas de paridades
y los cambios de caminos en parejas de tramos. Son controles locales.
