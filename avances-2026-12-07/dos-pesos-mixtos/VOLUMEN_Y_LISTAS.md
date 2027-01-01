# Igualdad de volúmenes y característica de Euler en todas las listas

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Dos conteos

Use $r\ge1$ filas. En cada fila $i$ hay un conjunto finito de letras $E_i$.
Considere disjuntos esos conjuntos, distinguiendo las copias por fila.
Se da una colección finita $\mathcal P$ de productos $P=\prod_i P_i$,
con partes no vacías $P_i\subseteq E_i$.
Sea $X$ su unión como conjunto de tuplas de letras.
Sea $K$ el complejo de los productos de símplices correspondientes y todas sus caras.
Una celda de $K$ tiene partes no vacías $A_i\subseteq P_i$ para algún producto común.
Su dimensión es $\sum_i(|A_i|-1)$.
Una lista por fila restringe el complejo a las celdas contenidas en esas listas.

Para pesos enteros no negativos por letra escriba $a(B)=\sum_{e\in B}a_e$.
Defina
$$
 U(a)=\sum_{v\in X}\prod_i a_{v_i},\qquad
 V(a)=\#\bigcup_{P\in\mathcal P}\prod_i \{0,\ldots,a(P_i)-1\}.
$$
Una parte de tamaño cero da una caja vacía.

**Teorema candidato VYLSX1.**
La diferencia $U(a)-V(a)$ es no negativa y no decrece en cada peso.
Son equivalentes las siguientes afirmaciones.

1. $U(a)=V(a)$ para algún vector de pesos estrictamente positivos.
2. $U(a)=V(a)$ para todos los pesos. En particular basta ensayar todos unos.
3. Toda restricción no vacía por listas tiene característica de Euler uno.

Así la hipótesis de [TTRGX2](TIPOS_EN_TODO_RANGO.md)
se decide por una igualdad de cardinales.
Basta contar una vez las tuplas y una vez los puntos en las cajas de tamaños.
No se requiere que el complejo sea inducido por los vértices.

## 2. La pérdida al sustituir partes por segmentos iniciales

Interprete $U(a)$ como la unión de los productos después de replicar cada letra.
Reemplace en una fila cada parte por el segmento inicial de igual tamaño.
En una fibra, fijadas las demás coordenadas, se cambia la unión de varias partes
por un segmento de longitud igual al máximo de sus tamaños.
El tamaño no aumenta.
Hágalo en las $r$ filas para obtener $V(a)\le U(a)$.

Aumente ahora en una unidad el peso de una letra $p$ de la fila $i$.
El aumento de $U$ cuenta la unión de las proyecciones de los productos
que contienen $p$ en esa fila, con las demás letras replicadas.
El aumento de $V$ es a lo sumo el tamaño de la unión de las cajas proyectadas
de esos mismos productos.
En efecto, cada fibra cubierta por alguna proyección crece a lo sumo una unidad.
Por la desigualdad anterior en las filas restantes, el aumento de $U$ domina al de $V$.
En una fila, la proyección vacía de coordenadas cuenta una tupla si hay producto.
Esto prueba la monotonía.

Ambos conteos son homogéneos de grado $r$ al multiplicar todos los pesos por un entero.
Para $V$ se puede subdividir cada celda unitaria en un bloque de igual tamaño.
Todo vector está por debajo de algún múltiplo de un vector estrictamente positivo.
Por tanto la primera condición implica la segunda.

## 3. De una igualdad a todas las listas

Suponga la segunda condición.
También vale después de restringir a listas.
Basta anular los pesos exteriores e ignorar las cajas vacías.

Primero, el complejo es inducido por sus vértices.
En efecto, tome un producto completo de vértices presentes.
Restrinja cada fila a la parte correspondiente $A_i$ y use pesos uno.
La unión de cajas cabe en el paralelepípedo de lados $|A_i|$.
Debe llenarlo porque el número de tuplas coincide con su volumen.
Cubrir su esquina superior exige que alguna celda use todas las partes completas.

Ahora pruebe la condición de Euler por inducción en $r$.
Para una fila todo complejo no vacío inducido por sus vértices es un símplice.
Para más filas tome cualquier restricción no vacía y proyecte olvidando la primera fila.
El complejo proyectado es la colección de todas las caras proyectadas.
La igualdad de volúmenes se conserva a pesos uno en esa proyección.
En efecto, reemplace primero la fila olvidada por segmentos iniciales.
Luego reemplace las demás filas.
Ningún paso puede perder volumen.
En esos últimos pasos tampoco se pierde volumen en el nivel cero de la primera fila.
Cada paso solo puede reducir el tamaño en ese nivel.
Allí se realiza precisamente el reemplazo de las filas del complejo proyectado.
Esto demuestra la igualdad y, por inducción, la característica uno de la proyección.

Para cada celda $B$ de la proyección, tome las letras $e$ de la primera fila
que completan la celda $(\{e\},B)$.
Forman un conjunto no vacío $M_B$.
Las primeras partes posibles son todos sus subconjuntos no vacíos,
porque el complejo es inducido por sus vértices.
El aporte de estas celdas a la característica es
$$
       (-1)^{d(B)}\sum_{\varnothing\ne A\subseteq M_B}(-1)^{|A|-1}
                          =(-1)^{d(B)}.
$$
La característica es la misma que en la proyección, como se quería.
La prueba por proyección se simplificó durante la revisión independiente.

## 4. De las listas a las cajas

Suponga la tercera condición.
A pesos uno [TTRGX2](TIPOS_EN_TODO_RANGO.md) da la serie de las cajas.
Al evaluar sus variables en uno solo contribuyen los vértices del complejo.
Su cantidad es $|X|$, lo que prueba la primera condición.
Esto concluye VYLSX1. $\square$

## 5. Fórmula para las réplicas

Suponga la condición de Euler.
Para cada conjunto de letras $D$ la suma de los signos de las celdas contenidas allí
indica si $D$ contiene alguna tupla de $X$.
Al reemplazar cada letra por sus copias se conserva la condición de Euler.
En efecto, para una letra con $b>0$ copias permitidas la suma de signos adicionales
por sus elecciones no vacías es
$\sum_{j=1}^b\binom bj(-1)^{j-1}=1$.
Si ninguna copia está permitida se elimina esa letra.

Sea $H$ la serie de las cajas, contando cada punto una vez por su grado.
Aplique TTRGX2 al complejo replicado y multiplique por $(1-t)^r$.
Una celda replicada de dimensión $d$ aporta $(-1)^d(1-t)^{d+r}$.
Agrupe por celda original y sume las elecciones de copias.
Cada letra original usada aporta
$\sum_{j=1}^{a_e}(-1)^{j-1}\binom{a_e}j(1-t)^j=1-t^{a_e}$.
Por tanto
$$
      (1-t)^r H(t)=\sum_{c\in K}(-1)^{d(c)}
                    \prod_{e\text{ usado en }c}(1-t^{a_e}).          \tag{1}
$$

## 6. Una aplicación sin hipótesis de intercambio

Sea $\mathcal B$ una colección no vacía de partes de tamaño $r$ en un conjunto $E$.
Elija una familia de coloraciones sobreyectivas de $E$ en los $r$ colores.
Pida que las transversales sean exactamente los miembros de $\mathcal B$.
Exija que cada miembro reciba un único orden de colores entre todas sus apariciones.
Llame generador a un conjunto que contiene algún miembro de $\mathcal B$.

**Corolario candidato VYLSX2.**
Suponga que a pesos uno la unión de las cajas tiene cardinal $|\mathcal B|$.
Entonces para cualquier elección de pesos enteros positivos, con $n=a(E)$,
la serie $H$ de las cajas satisface
$$
       (1-t)^r H(t)=\sum_{S\text{ generador}}
                   t^{n-a(S)}\prod_{e\in S}(1-t^{a_e}).               \tag{2}
$$
Basta también la igualdad de volumen para un solo vector positivo,
con cardinal requerido $\sum_{B\in\mathcal B}\prod_{e\in B}a_e$.

**Demostración.**
Tome una copia de cada punto en cada fila para aplicar VYLSX1.
Cada tupla representa un único miembro de $\mathcal B$ y recíprocamente.
El volumen de las tuplas es el requerido por el orden único.
Así vale (1).
Ahora iguale $z_{ie}=t^{a_e}$ entre todas las copias de cada punto.
En cada celda las etiquetas de sus distintas filas son disjuntas.
Por ello el resultado sigue siendo multiafín en las variables comunes $t^{a_e}$.
Por la condición de Euler, en un vértice da uno si las etiquetas elegidas contienen un generador.
La interpolación multiafín da (2). $\square$

Cuando $\mathcal B$ es el conjunto de bases de una matroide sin lazos,
las tres pruebas de cobertura, orden único y volumen son también necesarias
por [ICOLX4](INDEPENDENCIA_DE_COLORACIONES.md).
El criterio sirve además para sistemas sustitutos con el mismo número
de conjuntos generadores por tamaño, a pesos uno.
Con pesos arbitrarios se requiere comprobar la igualdad de la expresión (2) correspondiente.
No se demuestra aquí la existencia de tales sustitutos.

## 7. Una lista de Fano con seis pesos libres

**Ejemplo candidato VYLSX3.**
Numere los puntos de cero a seis y escriba las ternas por concatenación.
Las rectas de Fano son
$$
           012,\quad034,\quad056,\quad135,\quad146,\quad236,\quad245.
$$
En las ternas excluidas reemplace $056,135$ por $156,035$.
Tome como $\mathcal B$ las otras 28 ternas.
La colección nueva no es de bases de una matroide.
En efecto, toda pareja aparece en alguna terna permitida.
Las ternas excluidas $034,035$ obligarían a excluir $045$ por colinealidad,
pero está permitida.

Considere estas ocho listas de colores, ahora numerados de cero a dos.
Cada posición da el color del punto correspondiente.
$$
\begin{array}{cccc}
0100021 & 0100221 & 0100222 & 0102222 \\
0110121 & 0110221 & 0112221 & 0112222
\end{array}
$$

Verifiquemos las tres condiciones de VYLSX2 a mano.
Para cada punto de color dos, la tabla da las parejas ordenadas posibles
de colores cero y uno, sin repeticiones.

| Punto de color dos | Parejas en orden de colores cero y uno |
|---|---|
| 3 | 01, 02, 06, 21 |
| 4 | 01, 02, 06, 21, 26, 31, 32, 36 |
| 5 | 01, 02, 04, 06, 21, 26, 31, 32, 34, 36, 41, 46 |
| 6 | 01, 02, 21, 31 |

Se obtiene la tabla uniendo los productos de las dos primeras clases
en las listas que dan el último color al punto indicado.
Al olvidar el orden se obtiene una vez cada terna de $\mathcal B$.
Las cajas a pesos uno tienen anchuras
$$
 (4,2,1),(3,2,2),(3,1,3),(2,1,4),
 (2,4,1),(2,3,2),(1,3,3),(1,2,4).
$$
Por alturas sucesivas en la tercera coordenada sus áreas se calculan
uniendo los rectángulos en las dos primeras coordenadas.
Se obtienen las áreas 12, 8, 5 y 3, de suma 28.

Todo conjunto de cuatro puntos es generador para ambas colecciones.
En la nueva, ninguna pareja de ternas excluidas que comparte dos puntos
se completa hasta las cuatro ternas excluidas sobre esos cuatro puntos.
Por tanto en (2) solo cambian los cuatro términos de tamaño tres del intercambio.
La diferencia de numeradores, modelo nuevo menos Fano, se factoriza como
$$
 t^{n-a_5}(1-t^{a_5})
        (t^{-a_0}-t^{-a_1})(t^{-a_6}-t^{-a_3}).
$$
En efecto, en la suma del modelo se agregan $056,135$ y se quitan $156,035$.
Cada terna $ijk$ aporta $t^n(t^{-a_i}-1)(t^{-a_j}-1)(t^{-a_k}-1)$.
Por tanto la lista funciona exactamente si $a_0=a_1$ o $a_3=a_6$.
Los demás pesos quedan libres.
Por simetría de Fano se puede prescribir cualquier pareja de pesos iguales.
En la representación por vectores no nulos de tres coordenadas binarias,
cada pareja se extiende a una base vectorial, lo que da esa simetría.

Es una lista fija sobre ese dominio de pesos.
La existencia de certificados para Fano con pesos individuales ya se conocía.
Con todos los pesos libres, [TPLNX1](TRIANGULOS_EN_PLANOS.md)
excluye una única familia universal.

## 8. Controles

El [programa](volumen_y_listas.py) recorre colecciones de productos
con dos letras por fila, quitando las redundancias por inclusión.
Usa dos filas sin cota y tres filas con hasta cuatro productos maximales.
Contrasta Euler y los dos conteos en 48 y 4 399 complejos, respectivamente.
El [registro](volumen_y_listas.log) verifica también las condiciones del ejemplo
y cinco numeradores completos, incluido un fallo fuera de las igualdades.
Los controles no intervienen en las pruebas.

~~~sh
python3 -B volumen_y_listas.py | diff - volumen_y_listas.log
~~~
