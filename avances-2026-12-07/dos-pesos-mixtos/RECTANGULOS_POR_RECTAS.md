# Rectángulos por rectas y orden forzado de las parejas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un tablero para las parejas

Sea $N$ una geometría de rango tres sobre $E$.
Ordene sus $s$ puntos y escriba $a_i$ para sus pesos enteros positivos.
Ponga $c_i=\sum_{k\le i}a_k$, con $c_0=0$ y $c_s=n$.
Escriba $w(A)$ para la masa de un subconjunto.

Use el tablero entero
$$
 D=\bigcup_{i<j}[c_{i-1},c_i)\times[n-c_j,n-c_{j-1}).
$$
Sus celdas representan parejas de copias de puntos distintos.
En cada bloque la coordenada horizontal corresponde al punto anterior.
La vertical corresponde al posterior.
Los intervalos son semiabiertos.

Queremos recubrir $D$ exactamente una vez mediante rectángulos con lados enteros positivos.
Si $R=[x,x+b)\times[y,y+d)$, llame etiqueta a $x+b+y+d$.
Pida además estas dos condiciones.

1. El balance de los lados, con símbolos unitarios por masa positiva, es
$$
 \sum_R([b+d]-[b]-[d])=\sum_L[w(L)]-\sum_i d_i[a_i].                  \tag{1}
$$
Aquí las $L$ son las rectas y $d_i$ es su cantidad por el punto $i$.
2. La etiqueta de la celda es débilmente creciente al avanzar a la derecha o hacia arriba.

Esto basta para Stanley en corrango tres.
Permita elegir el orden de los puntos según los pesos.

**Teorema candidato a mano.**
Suponga que la única representación de $n$ como suma de pesos usa cada punto una vez.
Incluso sin pedir la condición 2, todo recubrimiento exacto con (1) tiene estas propiedades.

- Cada recta tiene un árbol binario de intervalos en el orden inducido sobre sus puntos.
  Las hojas son sus puntos.
  Cada bifurcación da un rectángulo.
  Su anchura suma los pesos del hijo izquierdo y su altura los del derecho.
- Cada extremo de intervalo de un rectángulo es suma de pesos de un subconjunto.
  Las mismas fórmulas recubren exactamente el nuevo tablero para **cualquier** cambio de pesos positivos.
  El orden de los puntos se conserva.
- La condición 2 puede perderse al cambiar los pesos.
  Basta verificarla por contactos en los pesos solicitados.
  La perturbación del §5 permite descenderla al problema original.

Siempre se pueden satisfacer el recubrimiento y (1).
Falta asegurar la condición 2 simultáneamente, permitiendo cambiar los árboles y la colocación.
No exigimos que todo certificado admita este modelo.

## 2. Suficiencia del tablero

Use [Abanicos y piezas de Ferrers](ABANICOS_FERRERS.md), §§5–6.
El tablero completo $E_n$ tiene celdas $(u,v)$ con $u+v\le n-2$.
El complemento de $D$ en $E_n$ consta de los triángulos $E_{a_i}$ trasladados por $(c_{i-1},n-c_i)$.
Para $a_i=1$ el correspondiente triángulo es vacío.
En cada triángulo use columnas completas como piezas.
Sus esquinas tienen etiqueta $n$ en la convención de este texto.
Como $D$ es un ideal, la condición 2 da monotonía sobre todo $E_n$.

Cada triángulo aporta $C_{a_i}$ al perfil de la referencia.
El rectángulo de lados $b,d$ aporta $(1-t^b)(1-t^d)/(1-t)^2$.
Por (1), la suma de estos últimos polinomios es $\sum_L B_L$.
Los términos constantes del numerador coinciden al evaluar (1) con todos los símbolos iguales a uno.
Los restantes coinciden término a término.
Así resulta el perfil (5) de la referencia.
Cada rectángulo con etiqueta menor que $n$ aporta el sitio
$$
                 (n-x-b-y-d,\ x+b,\ y+d).
$$
La referencia demuestra que dan el certificado requerido.

El modelo incluye siempre la siguiente colocación sin afirmar la monotonía.
Fije una columna de anchura $a_i$.
Agrupe los puntos posteriores por las rectas que determinan con $i$.
Apile un rectángulo por grupo, en cualquier orden, de altura igual a su masa.
Llenan exactamente la columna.
En cada recta, la separación de su primer punto y el resto se repite sobre ese resto.
El telescopaje de las bifurcaciones da (1).

## 3. Bosque y orientación forzada

Suponga la unicidad del §1.
Cualquier subconjunto tiene entonces representación única por pesos, agregando su complemento.

En (1) empareje por valor
$$
            \sum_R[b+d]+\sum_i d_i[a_i]=\sum_L[w(L)]+\sum_R([b]+[d]).
$$
Cada recta exige una raíz de su masa.
Cada nodo interno representa una suma $b+d$, con dos lugares de hijo $b,d$.
Los puntos dan las hojas.
En efecto, una recta no tiene la masa de un punto.
Las masas crecen hacia los padres, luego todos los caminos terminan en raíces.
Cada raíz reparte sus puntos sin repeticiones por unicidad.
Oriente cada bifurcación con la anchura a la izquierda y la altura a la derecha.
Denote por $P,Q$ los conjuntos de sus hijos.

Cada pareja de puntos distintos queda separada exactamente en una bifurcación de su única recta.
Oriente la pareja de $p$ a $q$ si allí $p\in P$ y $q\in Q$.
Por ahora falta probar que coincide con el orden del tablero.

Corte verticalmente $D$ en cualquier columna unitaria del bloque $i$.
Los rectángulos presentes reparten su altura $n-c_i$ mediante sus conjuntos $Q$.
Por unicidad, esos conjuntos particionan los puntos posteriores a $i$.
Fije $q$ y sume las anchuras de los rectángulos con $q\in Q$.
Contando columnas donde aparece $q$, la suma vale $c_{q-1}$.
Contando bifurcaciones, es la suma de pesos de los puntos orientados hacia $q$.
La unicidad da
$$
                        p\longrightarrow q\quad\Longleftrightarrow\quad p<q.
$$
Por tanto en cada bifurcación todos los puntos de $P$ preceden a todos los de $Q$.
Desde la raíz hacia abajo cada nodo es un intervalo en su propia recta.
No hace falta que sea intervalo de $E$.

## 4. Transporte del recubrimiento

El corte horizontal del bloque $j$ reparte análogamente los puntos anteriores a $j$.
Sea $R$ un rectángulo de partes $P,Q$.
Una fila que lo atraviesa expresa $x$ como suma de pesos de un subconjunto $X$.
Se toman los conjuntos horizontales de las piezas anteriores en esa fila.
Son disjuntos entre sí y con $P$.
El conjunto $X$ no depende de la fila elegida, por unicidad.
Un corte vertical da igualmente $y=w(Y)$, con $Y$ disjunto de $Q$.

Para dos indeterminadas $U,V$ use la identidad
$$
 \sum_R (U^x-U^{x+b})(V^y-V^{y+d})
 =
 \sum_{i<j}(U^{c_{i-1}}-U^{c_i})(V^{n-c_j}-V^{n-c_{j-1}}).            \tag{2}
$$
Se obtiene multiplicando las series de celdas por $(1-U)(1-V)$.
Cada exponente de cada variable corresponde a un subconjunto.
La igualdad entre dos exponentes en un mismo eje equivale a la identidad de sus subconjuntos.
Por tanto (2) sigue valiendo al sustituir todas las masas por las de cualquier otro peso.
Dividir nuevamente por $(1-U)(1-V)$ prueba el recubrimiento exacto, incluida la disjunción.

En particular $X,P,Y,Q$ son disjuntos dos a dos.
En efecto, $w(X)+w(P)+w(Y)+w(Q)\le n$ vale para todos los pesos.
Si algún punto apareciera dos veces, bastaría aumentar solo su peso para contradecirla.
También se pueden anular algunos pesos en (2), eliminando rectángulos degenerados.
Así el recubrimiento exacto se restringe a cualquier subconjunto de puntos.
La monotonía no se deduce de (2).

## 5. Contactos y descenso

Si $R$ toca por su derecha a $S$ en un tramo positivo, basta pedir
$$
                    y_R+d_R\le y_S+d_S+b_S .
$$
En efecto, $x_R+b_R=x_S$.
Si $R$ toca por arriba a $S$, pida $x_R+b_R\le x_S+b_S+d_S$.
Son todas las comparaciones necesarias porque la condición 2 se verifica entre celdas vecinas.
Los contactos deben calcularse con los pesos en uso.

**Pérdida de monotonía.**
Tome el uniforme de rango tres con cuatro puntos en el orden $1,2,3,4$.
Apile las piezas del §2 desde abajo.
Use los órdenes $2,3,4$ en la columna uno y $4,3$ en la dos.
La tercera contiene solo el punto cuatro.

Empiece con $a_i=64-2^{i-1}$.
El total $241$ exige cuatro sumandos, por las cotas $56,63$.
Sus cuatro potencias restadas suman quince y son distintas por la escritura binaria.
Hay unicidad.
En la columna dos, la primera pieza termina a altura $56$, dentro de la primera de la columna uno.
La diferencia $62-56$ no supera la anchura $62$.
La segunda pieza de la columna dos termina a altura $116$.
Incluso la altura total $178$ de la columna uno queda cubierta con el margen $62$.
La tercera columna solo toca la primera pieza de la segunda, con igual altura.
Hay monotonía.

Ponga ahora $(a_1,a_2,a_3,a_4)=(1,1,1,4)$.
En la columna uno, las alturas superiores son $1,2,6$.
En la dos son $4,5$.
En la fila de índice dos, la diferencia $6-4$ supera la anchura uno.

**Descenso.**
Para pesos dados, tome $a'_i=D a_i+2^s-2^{i-1}$ con $D=8n2^s$.
Aquí la letra $D$ representa la escala de [Ciclos](DESCENSO_CICLICO.md), §4.
Esos pesos tienen representación única.
Si existe una colocación con ambas condiciones para ellos, use el §4 para regresar a $a$.
Toda coordenada de extremo regresa por $z\mapsto\lfloor z/D\rfloor$.
Lo mismo vale para la etiqueta porque suma subconjuntos disjuntos.
Cada celda $(u,v)$ recibe la pieza original de $((u+1)D-1,(v+1)D-1)$.
Así la monotonía se conserva, incluso si cambian los contactos.

En consecuencia, para una geometría fija basta conseguir estas colocaciones con pesos de representación única.
No es necesario prefijar el orden de los puntos antes de conocer los pesos.

## 6. Control

El [programa](control_rectangulos_por_rectas.py) produce el [registro](rectangulos_por_rectas.log).
Los controles no intervienen en la prueba.
Se usó Python 3.12 con aserciones activas.
Se fijó el orden de los puntos numerados desde uno.
Los pesos iniciales fueron $128-2^{i-1}$.
Hasta cinco puntos, comparar el total con los pesos extremos fuerza exactamente $s$ sumandos.
En efecto, $(s-1)127<128s-2^s+1<(s+1)(128-2^{s-1})$.
La escritura binaria de $2^s-1$ da entonces unicidad.

Se recorrieron todas las geometrías etiquetadas de tres a cinco puntos.
Hasta cuatro se probaron todos los árboles binarios ordenados en cada recta.
Con cinco se probaron únicamente los que respetan el orden del tablero.
Para cada bosque se cubrió siempre la primera celda libre por orden de fila y después columna.
Toda pieza que la cubra debe empezar en esa celda.
Se verificaron la orientación, la disjunción de los cuatro subconjuntos y (2).
Las columnas finales cuentan colocaciones monótonas para tres elecciones de pesos.
Cada recubrimiento inicial se transportó sin cambiar los subconjuntos.

| Puntos | Geometrías | Bosques | Recubrimientos | Iniciales | Unos | $3^{i-1}$ |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 8 | 3 | 3 | 3 | 3 |
| 4 | 5 | 448 | 107 | 90 | 107 | 77 |
| 5 | 31 | 106 | 15732 | 9099 | 15526 | 5562 |
