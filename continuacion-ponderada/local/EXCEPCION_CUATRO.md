# Una recta exterior arbitraria y todas las demás de hasta cuatro puntos

**Teorema.** Sea $p$ una clase de una matroide de rango tres.
Sus otras clases tienen una multiplicidad común, elegida arbitrariamente.
Toda recta que evita $p$ tiene hasta cuatro puntos de la simplificación, salvo posiblemente una.
Ninguna cota limita esta excepción ni las rectas por $p$.
El vector $h$ del dual es una O-sucesión pura para cualquier multiplicidad de $p$.

Usamos la palabra de diagonales y el lema de sombras de DIAGONALES.
Basta construir la palabra para multiplicidades exteriores unitarias.
Su último párrafo justifica toda dilatación exterior.
El exterior de rango dos se resuelve por producto.
Cuando todas las rectas exteriores tienen hasta cuatro puntos, aplicamos CUATRO_EXTERIORES.

Escribamos $L$ para la recta excepcional y $K=|L|\ge5$.
Pongamos $W$ para los puntos exteriores y $k=W-K\ge1$.
Como antes, reservamos el sufijo de profundidades $k,\ldots,W-2$ para $L$.
La palabra allí es $0,1,\ldots,K-2$.
Veamos el prefijo $0,\ldots,k-1$ con área $B'=\sum_{j<k}f_j$.
Siempre $f_j\ge K-1$ dentro del prefijo.
En efecto, sus extremos satisfacen $f_0\ge K-1$ y $f_{k-1}\ge K-1$.
La sucesión es cóncava por su fórmula en DIAGONALES.

Llamemos $e_2,e_3,e_4$ a las cantidades de las restantes rectas exteriores.
Entonces $B'=e_2+3e_3+6e_4$.
Necesitamos $e_3+2e_4$ sitios con etiqueta uno y $e_4$ con etiqueta dos.
Pongamos
$$P=\binom{k}{2}-\sum_{i=1}^s\binom{g_i-1}{2}.$$
Al menos $g_i-1$ puntos del grupo $i$ están fuera de $L$.
Los pares entre ellos no pueden pertenecer a rectas exteriores.
Un triple secundario tiene al menos dos puntos fuera de $L$.
Un cuádruple secundario tiene al menos tres y genera tres pares entre ellos.
Como cada par determina una sola recta, $e_3+3e_4\le P$.
Por tanto podemos usar las cotas suficientes
$$T_1=\min(\lfloor B'/3\rfloor,P),\qquad
  T_2=\min(\lfloor B'/6\rfloor,\lfloor P/3\rfloor).$$

Consideremos dos palabras para el prefijo.
La palabra periódica tiene $c_j=j\bmod3$.
Cuando $k\equiv1\pmod3$ y $k\ge4$, también usamos la palabra modificada.
Sus últimas cuatro posiciones cambian desde $0,1,2,0$ hasta $0,1,0,1$.
Ambas palabras son admisibles y preceden al cero inicial del sufijo.

## Prefijos de al menos 24 posiciones

Escribamos $A_1,A_2$ para las capacidades periódicas de uno y dos.
El segundo numerador del prefijo es
$$
 (1-t)^2\sum_{j<k} f_jt^j
 =(s-1)-\sum_i t^{g_i}-(K-1)t^k+Kt^{k+1}.
$$
En efecto, quitamos del numerador total el sumando
$t^k((K-1)-Kt+t^K)$, correspondiente al sufijo triangular.
Sumando los coeficientes en exponentes congruentes con dos módulo tres obtenemos
$$
 B'-3A_1=-\#\{i:g_i\equiv2\}-(K-1)\mathbf1_{k\equiv2}
                  +K\mathbf1_{k\equiv1}.
$$
Para $k\not\equiv1$, la palabra periódica proporciona $A_1\ge B'/3$.
Para $k\equiv1$, la modificación suma $f_{k-1}\ge K-1$ a $A_1$.
Esto compensa la pérdida máxima $K/3$.

Llamemos $A'_2$ a la capacidad de dos en esa palabra elegida.
Cada terna periódica completa satisface $f_j+f_{j+1}+f_{j+2}\le3f_{j+2}+3$.
Usamos $f_{j+1}\ge f_j-1$, por la fórmula de DIAGONALES.
Cuando $k\equiv0$, esto implica $B'-3A'_2\le k$.
Cuando $k\equiv2$, los dos términos finales suman a lo sumo $2K+1$.
En efecto, $f_j\le W-1-j$.
Cuando $k\equiv1$, el último término vale como máximo $K$.
Además, la modificación resta $f_{k-2}\le K+1$ de $A_2$.
En todos los casos concluimos
$$B'-3A'_2\le k+4K+3.$$
Para $k\ge24$ y $K\ge5$ tenemos $k(K-3)\ge8K+6$.
Basta comprobarlo en $(24,5)$ y aumentar sucesivamente ambas variables.
Luego $B'\ge k(K-1)\ge2k+8K+6$.
Así $A'_2\ge B'/6$. Quedan alcanzadas las dos demandas.

## Prefijos cortos

Para $k=1$, no hay triples ni cuádruples secundarios.
Para $k=2$, tampoco hay cuádruples y hay a lo sumo un triple secundario.
La palabra $0,1$ alcanza su demanda.

Para $3\le k\le23$, la palabra periódica ofrece al menos $\lfloor k/3\rfloor$ diagonales por etiqueta.
Cada una tiene capacidad al menos $K-1$.
Si $\lfloor k/3\rfloor(K-1)\ge\binom{k}{2}$, cubre ambas demandas.

Quedan finitamente muchos pares $(k,K)$.
El siguiente certificado comprueba todos sus perfiles de grupos posibles.
Escribamos $h_i=g_i-1$. Los valores cero no influyen en los conteos.
Los $h_i$ son no negativos y $\sum h_i=W-s\le k$, pues $s\ge K$.
Por tanto enumeramos cada partición entera $h$ de un entero entre cero y $k$.
Su cantidad de partes positivas no puede exceder $s=K+k-\sum h_i$.
Para $0\le j<k$ calculamos
$$f_j=K+k-1-j-\sum_i(h_i-j)^+.$$
Con estos valores calculamos $B',P,T_1,T_2,A_1,A_2$ por sus fórmulas.
Comprobamos al menos una de dos desigualdades dobles:
$$
 (A_1,A_2)\ge(T_1,T_2)
 \quad\text{o}\quad
 (A_1+f_{k-1},A_2-f_{k-2})\ge(T_1,T_2).
$$
Sólo habilitamos la segunda cuando $k\equiv1\pmod3$ y $k\ge4$.
Las comparaciones son por coordenadas.

excepcion_cuatro.cpp implementa esta enumeración con aritmética entera.
La recursión agrega partes positivas en orden no decreciente, sin superar el saldo.
Comprueba cada prefijo, incluida la partición vacía.
Por unicidad de la lista ordenada, cada partición aparece una sola vez.
El registro contiene 630.229 perfiles.
La palabra periódica cubrió 546.652 perfiles. La modificada cubrió los restantes 83.577.
Ningún perfil quedó fuera. Esto termina la comprobación finita y el teorema.

## Incidencias y segunda revisión

Sea $q\ge5$ primo. Tomemos los $5q$ puntos $(x,y)$ con $x\in\mathbf F_q$ y $0\le y\le4$.
Las verticales serán los grupos de la contracción en el centro nuevo.
La fila $y=0$ es la recta excepcional de $q$ puntos.
Para $a\ne0$ y $b\in\mathbf F_q$ incluimos $y=ax+b$ restringida a $1\le y\le4$.
Cada una tiene cuatro puntos. Hay $q(q-1)$ rectas de esta forma.
Rectas distintas comparten como máximo un punto. Completamos los pares restantes con rectas ordinarias.
El teorema admite cualquier peso central y cualquier multiplicidad exterior común.

incidencia_excepcion4.py comprueba cada incidencia y reconstruye los histogramas de siete miembros.
El mayor tiene 506 cuádruples exteriores, una recta de 23 puntos y 6.325 casillas.
La enumeración independiente rev_excepcion4.py produjo exactamente los mismos tres conteos finitos.
