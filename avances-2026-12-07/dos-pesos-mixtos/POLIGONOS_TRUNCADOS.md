# Polígonos truncados y cajas de monomios ausentes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio con tres direcciones

Fije $n\ge3$. Use el triángulo real
$$
        T_n=\{x\in\mathbb R^3_{\ge0}:x_1+x_2+x_3=n\}.
$$
Una pieza $C$ se especifica mediante un mínimo entero $b\ge0$ y tres enteros $d_i\ge0$.
Ponga $M=n-\sum_i b_i>0$, $p_i=b_i+M-d_i$ y exija
$$
       d_i+d_j\le M\quad (i\ne j),\qquad d_i<M .
$$
La pieza está dada por
$$
                 C=\{x\in T_n:b_i\le x_i\le p_i\text{ para todo }i\}.
$$
Se obtiene al truncar tres esquinas de un triángulo de lado $M$.
El lado superior $i$, con $x_i=p_i$, tiene longitud $d_i$.
El inferior $i$, con $x_i=b_i$, tiene longitud $M-d_j-d_k$ para los otros dos índices.
Medimos en pasos de la red.
Los lados de longitud cero solo indican un punto.
Todas las piezas tienen área positiva porque $\sum d_i\le 3M/2$ y cada máximo supera al mínimo respectivo.

Tome una partición finita de $T_n$ en tales piezas con interiores disjuntos.
Incluya entre los vértices de la partición los de todas las piezas.
Exigimos una sola regla de contacto.

- Ningún lado superior tiene un vértice de la partición en su interior relativo si su longitud es positiva.

Así todo lado superior de longitud positiva se apoya entero en un lado inferior de otra pieza.
En efecto $p_i>0$, por lo cual ese lado está fuera del borde salvo sus extremos.
Al otro lado se tiene una sola pieza porque no hay vértices intermedios.
Un lado inferior puede recibir varios lados superiores consecutivos.

Tome como sitios todos los vértices interiores de la partición.
Sea $G$ la unión de los divisores de los monomios $X^{v-(1,1,1)}$ de esos sitios $v$.

**Teorema candidato a mano.**
En los grados hasta $n-3$, el complemento de $G$ es la unión disjunta de las cajas
$$
                b_i\le u_i<p_i\quad(i=1,2,3)                          \tag{1}
$$
de todas las piezas, recortadas a esos grados.
En particular, si $N$ tiene rango tres sin lazos, con pesos $a_q$ en los puntos que suman $n$, basta construir una partición como arriba que satisfaga
$$
 \sum_C\big([M_C]-\sum_i[d_{C,i}]\big)
     =\sum_L[w_L]-\sum_q(f_q-1)[a_q].                                  \tag{2}
$$
Aquí $L$ recorre las rectas de la simplificación, $w_L$ es su masa, $f_q$ cuenta las rectas por $q$ y $[s]$ es un símbolo por entero positivo, con $[0]=0$.
Basta incluso la igualdad en símbolos de índice al menos tres.
Entonces $G$ certifica la conjetura de Stanley para el dual de $N$.

A diferencia de la triangulación de [Abanicos](ABANICOS_FERRERS.md), solo se admiten lados paralelos a los del triángulo.
El criterio permite varios contactos en un lado inferior.
La construcción de la partición sigue abierta para un perfil arbitrario.

## 2. Existencia de una caja

Para $u$ entero no negativo de grado hasta $n-3$ escriba
$$
                    V=\{x\in T_n:x_i>u_i\text{ para todo }i\}.
$$
Es un triángulo abierto.
El monomio $X^u$ es ausente exactamente cuando no hay vértices de la partición en $V$.
Los vértices son enteros y los del borde de $T_n$ no pueden estar en $V$.

Suponga que no hay vértices en $V$.
Elija una pieza $C$ cuyo interior corte $V$, posible porque $V$ es abierto.
Sus máximos superan a $u_i$.
Si también $b_i\le u_i$ para todo $i$, se tiene (1).

Solo un índice puede tener $b_i>u_i$.
En efecto, si lo tuvieran dos índices $i,j$, el extremo de la pieza con coordenada $k$ máxima estaría en $V$, ya que $p_k>u_k$.
Aquí y en adelante $i,j,k$ son distintos.

Suponga $b_i>u_i$.
Sobre la recta $x_i=b_i$, el segmento abierto que pertenece a $V$ no es vacío, pues $b_i+u_j+u_k<n$.
Este segmento corta el lado inferior $i$ de $C$.
En efecto tome un punto de $V$ en el interior de $C$, baje $x_i$ hasta $b_i$ y reparta el incremento entre las otras coordenadas hasta sus máximos.
Hay espacio porque $b_i+p_j+p_k\ge n$.
El segmento abierto está entonces íntegramente en el lado, pues los extremos del lado son vértices y no están en $V$.
No puede haber subdivisiones dentro del segmento por la misma razón.

La pieza vecina $D$ en ese segmento tiene máximo $p_i(D)=b_i(C)$.
Su interior corta $V$.
Sus otros mínimos cumplen $b_j(D)\le u_j$ y $b_k(D)\le u_k$, tomando límites en los dos extremos del segmento.
Si $b_i(D)>u_i$, repita.
En cada paso disminuye estrictamente el mínimo entero de la misma coordenada.
Por tanto se llega a una pieza con (1).

## 3. Suficiencia y unicidad

Suponga ahora (1) para $C$.
Su interior corta $V$, pues se puede aumentar cada $u_i$ estrictamente sin alcanzar $p_i$ y obtener suma $n$.
En efecto $\sum u_i<n<\sum p_i$.

En la propia pieza $C$ no hay vértices en $V$.
Cada vértice propio tiene alguna coordenada mínima.
Para comprobarlo, si tiene dos máximas, la tercera está forzada a su mínimo por $d_i+d_j\le M$.
Los otros vértices de la partición sobre la pieza solo pueden estar en lados inferiores por la regla de contacto.

Tome $x\in V$ fuera de $C$.
Necesariamente $x_i>p_i$ para algún $i$.
El lado correspondiente tiene longitud $d_i>0$, porque
$$
                x_j+x_k<n-p_i=b_j+b_k+d_i
$$
y $x_j>b_j$, $x_k>b_k$.
Pase a la pieza $D$ cuyo lado inferior $i$ contiene ese lado entero.
Los extremos del lado superior dan
$$
 \begin{aligned}
 b_i(D)&=p_i(C)>u_i,\\
 b_j(D)&\le b_j(C),& p_j(D)&\ge b_j(C)+d_i(C),\\
 b_k(D)&\le b_k(C),& p_k(D)&\ge b_k(C)+d_i(C).
 \end{aligned}
$$
Así $x$ está estrictamente entre los límites de $D$ en $j,k$, y por encima del mínimo en $i$.
Si $x_i>p_i(D)$, repita sobre el lado superior $i$ de $D$.
Se conservan $b_j,b_k$ a lo sumo $u_j,u_k$ y se incrementa estrictamente el mínimo en $i$.
De nuevo se termina.
Al llegar, $x$ está en el interior de una pieza o en el interior relativo de un lado superior sin subdivisiones.
Por tanto no es un vértice.

Esto demuestra que todo $V$ queda libre de vértices.
Además toda otra pieza cuyo interior corte $V$ tiene un mínimo estrictamente mayor que la coordenada de $u$ correspondiente.
Para verlo aplique el recorrido a un punto de ese interior en $V$.
En consecuencia ninguna otra caja puede contener a $u$.
Se ha demostrado la descomposición disjunta.

## 4. Perfil

La serie de una caja sin recortar multiplicada por $(1-t)^3$ es
$$
              t^{n-M}\prod_i(1-t^{M-d_i}).
$$
Los términos de dos o más factores no constantes tienen grado al menos $n$ por $d_i+d_j\le M$.
En los grados hasta $n-3$ quedan solo los términos correspondientes a $[M]-\sum_i[d_i]$, entendiendo $[s]$ como $t^{n-s}$ cuando $s\ge3$.
Por (1), la suma da el numerador del complemento en esos grados.
Por la identidad de [Abanicos, §5](ABANICOS_FERRERS.md) el lado derecho de (2) es exactamente el numerador requerido para los ausentes en los mismos grados.
Así las series coinciden en todo el intervalo.
Fuera de él ambas series de monomios presentes se anulan.
Todos los sitios generan monomios de grado $n-3$.
Esto prueba el criterio. $\square$

## 5. Los dos primeros índices

La igualdad en (2) para índices desde tres implica la igualdad para todos.
Esta observación procede de la revisión independiente.
Para un perfil $\sum_s c_s[s]$ considere los momentos $\sum_s c_s s$ y $\sum_s c_s s^2$.

En una pieza la contribución al primero es $M-\sum_i d_i$.
Para cualquier índice fijo $i$ es la longitud del lado inferior menos la del superior.
Al sumar se cancelan los lados interiores, aun en los lados inferiores subdivididos.
Queda $n$.
Para el segundo momento la contribución es el área con la normalización que asigna uno al triángulo unitario.
El total es $n^2$.
En las rectas se obtienen $n$ por suma de incidencias y $n^2$ porque además cada pareja de puntos distintos pertenece a una sola recta.
Las diferencias en los índices uno y dos quedan determinadas por los dos momentos. Deben ser cero.

## 6. Alcance finito y un límite

El [programa](control_poligonos_truncados.py) enumera particiones para $3\le n\le6$.
Véase el [registro](poligonos_truncados.log).
Se controlan también todos los conjuntos de sitios para los mismos tamaños.
Se incluye el conjunto vacío con serie cero.

| $n$ | Piezas posibles | Particiones | Conjuntos de sitios obtenidos | Series obtenidas | Series de conjuntos arbitrarios |
|---|---:|---:|---:|---:|---:|
| 3 | 50 | 248 | 2 | 2 | 2 |
| 4 | 157 | 32 296 | 8 | 4 | 4 |
| 5 | 398 | 17 920 432 | 61 | 10 | 10 |
| 6 | 876 | 42 394 429 808 | 880 | 26 | 27 |

**Método.**
Las posiciones de los triángulos unitarios de la red son sus mínimos coordenados $q$.
La suma de las coordenadas es $n-1$ en una orientación y $n-2$ en la otra.
Cada uno tiene máximos $q_i+1$.
Por tanto está en una pieza exactamente si su mínimo cumple (1).
Como los lados de la pieza siguen las líneas de la red, los triángulos así seleccionados la llenan.
Se recorren todos los mínimos y truncamientos enteros del §1.
La condición de área se comprueba para cada pieza.

Para elegir una partición se toma el primer triángulo pendiente, en orden fijo, y se prueba cada pieza compatible que lo contiene.
Se exige que todos sus triángulos sigan pendientes y se prohíben vértices en los interiores de lados superiores, en ambos sentidos.
Basta controlar los puntos enteros de esos lados y recordar los vértices interiores, pues el interior relativo de un lado superior está dentro de $T_n$.
Así cada partición se cuenta una vez.
Se reutilizan los resultados con iguales triángulos pendientes, vértices interiores, puntos prohibidos y unión de las cajas recortadas.

En cada transición se comprueba la disjunción de las cajas y al final su coincidencia con los ausentes calculados por divisibilidad.
Para cada pieza se comprueba también por separado la serie del §4.
Todos los perfiles posibles de sitios se determinan recorriendo los subconjuntos de los puntos interiores enteros, hasta $2^{10}$ en $n=6$.

**Resultado candidato asistido por cómputo.**
En $n=6$ falta únicamente la serie de coeficientes $(1,3,6,3)$.
La realizan, por ejemplo, los tres sitios $(1,2,3),(2,3,1),(3,1,2)$.
Así las particiones del §1 no dan todas las series de ideales puros de tres variables.

**Por qué el ejemplo no refuta el criterio para matroides.**
Suponga que la serie fuera la de un matroide de corrango tres.
Quite sus colazos, lo cual preserva la serie y el corrango.
El grado final es el rango sin colazos y por tanto queda un matroide de rango tres con seis elementos.
El primer coeficiente tras el constante fuerza seis elementos no lazos.
La identidad $h_2=f_1-2f_0+3$ da $f_1=15$, es decir, todas las parejas son independientes.
La suma de los coeficientes es trece, así que de las veinte ternas hay siete dependientes.

En un matroide simple de rango tres cada terna dependiente está en una recta.
Una recta de al menos cinco puntos ya da diez ternas.
Si una recta tiene cuatro puntos, aporta cuatro ternas y fuera de ella hay a lo sumo una más.
En efecto toda terna dependiente adicional necesita los dos puntos restantes, cuyo cierre corta la primera recta en a lo sumo un punto.
Si todas las rectas miden hasta tres, hay a lo sumo cinco ternas por la cuenta de parejas.
En ningún caso se llega a siete.

Los controles del §6 no se utilizan para probar el criterio de los §§1 a 5.
