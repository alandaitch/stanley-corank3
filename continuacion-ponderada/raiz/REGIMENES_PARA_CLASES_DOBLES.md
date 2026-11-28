# Varias clases dobles en una geometría arbitraria

Sean $t≥1$ clases dobles y unitarias todas las demás clases del dual simplificado.
Sean $A,B$ dos rectas distintas con los dos mayores pesos $K,J+2$, respectivamente.
Tomamos $k=n-K$, siendo $n$ el peso total.

**Teorema.** Hay un certificado puro si se cumple alguna condición siguiente.

- $J≥100(t+1)$.
- $k≥8(t+1)(J+2)^2$.
- $t=2$ y $J≥17$.

Para $2≤t≤4$ queda una cantidad finita efectivamente acotada de geometrías.
El resultado también admite dilatar simultáneamente todos los pesos.

## Conteos

Sea $e$ la cantidad de rectas sin clases dobles.
Sea $d_A$ la cantidad de clases dobles sobre $A$.
Fuera de $A$ hay $U=k-2(t-d_A)$ puntos unitarios.
Definamos $D$ como el conjunto de clases dobles.
Sea $m_L=|L∩D|$.
El [presupuesto para multiplicidades uno y dos](UNA_CLASE_DOBLE.md) vale
$$
 b'=e+t-1-Δ,\qquad Δ=\sum_{m_L>0}(m_L-1)≤\binom t2 .
$$
La identidad cuenta las incidencias en $D$.
La desigualdad usa $m-1≤\binom m2$ para $m≥1$ y unicidad de la recta por pareja.
Para $t=2$ la única contribución a $Δ$ viene de la recta común.
Así $b'=e$.

La intersección de $A,B$ pesa hasta dos, luego $J≤k$.
La igualdad exige soporte contenido en $A∪B$.
Ese caso admite [todos los pesos](DOS_RECTAS_COMPLETO.md) por especialización del punto exterior formal a cero.
Desde aquí usamos $J<k$.
Para $J=0$ las cadenas vacías dan todas las partes unitarias.
Para $J≥1$ basta $b'≥T+\binom J2$, con $T≤\lfloor k/2\rfloor$.
Para $J≥2$, además
$$ T≤(k+1+\sqrt{δ_2})/3,\qquad δ_2=\#\{L≠A:w(L)≥3\}.$$
En efecto, la diferencia entre las dos primeras demandas vale $δ_2$.
Las demandas se calculan sólo con rectas, pues los pesos puntuales son hasta dos.
Así se aplica literalmente el [conteo de rondas con prefijo unitario](../geometry/UN_PESO_Y_MUCHOS_PUNTOS.md).
Como por cada clase pasan a lo sumo $n$ rectas, $δ_2≤e+tn$.

Cada unitario exterior a $A$ se une a $K-2d_A$ unitarios sobre $A$.
A lo sumo $t-d_A$ uniones pasan por un doble exterior.
Cada recta útil tiene un solo punto sobre $A$ y hasta $J+1$ fuera.
Por tanto
$$ e(J+1)≥U(K-t-d_A),\qquad U>0\implies e≥K-t-d_A. \tag{1}$$
Por cada doble, sus rectas particionan los $U$ unitarios exteriores.
Cada grupo tiene hasta $J+1$ puntos, pues una recta distinta de $A$ pesa hasta $J+2$.
Si el doble pertenece a $A$, esa misma recta aporta cero puntos exteriores.
Las parejas bloqueadas por sus grupos suman a lo sumo $UJ/2$.
Cada recta útil cubre hasta $\binom{J+2}2$ parejas. Así
$$e(J+2)(J+1)≥U(U-1-tJ). \tag{2}$$

Retiremos de $A,B$ sus dobles y su posible intersección.
Quedan $u,v$ unitarios exclusivos con $u,v≥J+1-2t$.
Sus $uv$ parejas determinan rectas distintas.
Cada doble exterior a ambas invalida hasta $\min(u,v)$ parejas.
En efecto, sus rectas inducen un emparejamiento entre los lados.
Los dobles sobre $A∪B$ no invalidan ninguna.
Cuando $J+1≥3t$ obtenemos
$$e≥(J+1-2t)(J+1-3t). \tag{3}$$

## Los dos rangos generales

Si $J≥100(t+1)$, (3) da $e≥0.95J^2$.
Como $k>J$, tenemos $U>0$.
Por (1), $K≤e+2t≤1.01e$.
También $k≤2t+e(J+1)/(J+2-2t)≤1.06e$.
En efecto, $2t≤0.01e$ y el cociente es como máximo $1.03$.
Entonces $n≤2.07e$ y $δ_2≤(1+3t)e≤e^2/100$.
La cota de rondas implica $T≤0.4e$, usando $e≥25$.
Además $\binom J2<0.53e$ y $\binom t2<0.001e$.
La suma de los tres términos queda bajo $e$.

Si $k≥8(t+1)(J+2)^2$, entonces $U≥3k/4$ y $U-1-tJ≥3k/4$.
En efecto, $2t+1+tJ≤k/4$.
Por (2), $e≥9k^2/(16(J+2)^2)≥4.5(t+1)k$.
Ahora $\binom J2≤k/16$ y $\binom t2≤tk/2$, porque $k≥t$.
Incluso con $T≤k/2$ resulta suficiente.

## Dos clases dobles

Para $t=2$ mejoramos (3) cuando $J≥17$.
Escribamos $a=d_A$, $b=d_B$.
Sea $h$ el indicador de un doble compartido.
Sea $s$ el indicador de un unitario compartido.
Entonces $u=K-2a-s$, $v=J+2-2b-s$.
Quedan $d=2-a-b+h$ dobles exteriores.
Así $e≥uv-d\min(u,v)$.
Reducir $K$ hasta $J+2$ sólo baja esta cota, porque $u,v≥d$.
Si $h=0$, podemos tomar $s=1$ para minimizar.
Pongamos $z=J+1$ y ordenemos $a≥b$.
Para $(a,b)=(0,0),(1,0),(1,1),(2,0)$ resultan respectivamente
$$z(z-2),\quad(z-2)(z-1),\quad(z-2)^2,\quad(z-4)z.$$
Si $h=1$, $s=0$, las posibilidades son $(1,1)$ y $(2,1)$.
Sus cotas son $J(J-1)$ y $(J-2)J$.
Todas dominan $(J-3)(J+1)$ para $J≥17$.
Por tanto $e≥(J-3)(J+1)≥252$.

Por (1) tenemos $K≤e+4$, $k≤4+e(J+1)/(J-2)≤4+6e/5$.
Entonces $δ_2≤e+2n≤27e/5+16≤(3e/20)^2$.
La última desigualdad vale en $252$ y su diferencia crece a partir de allí.
La cota refinada da $T≤9e/20+5/3$.
También $\binom J2≤34e/63$, porque $5J^2-73J-204≥0$ para $J≥17$.
Ahora $9e/20+34e/63+5/3<e$ para $e≥252$.
Esto establece el tercer caso.

## Reducción finita

Fijemos $2≤t≤4$ y supongamos fallidas las dos condiciones generales.
Entonces $J<100(t+1)$ y $k<8(t+1)(J+2)^2$.
Si $U=0$, hay a lo sumo cuatro clases fuera de $A$.
Esas geometrías admiten [todos los pesos](../local/CUATRO_EXTERIORES.md).
Si $U>0$ y el presupuesto básico falla,
$$e<k/2+\binom J2+\binom t2,\qquad K≤e+2t.$$
La suma $K+k$ queda acotada explícitamente en función de $t$.
Existen finitas familias de subconjuntos de un conjunto etiquetado acotado.
Esta reducción no enumera los casos residuales.
La dilatación común sigue del [lema de dilatación](UNA_CLASE_DOBLE.md). □

El [primer control](muchas_clases_dobles.py) incluyó planos afines y pares de rectas largas.
Ejecutó el algoritmo sobre 1.325 casos cubiertos por presupuesto. [Registro](muchas_clases_dobles.log)
El [verificador independiente](../geometry/rev_varias_dobles.py) construyó histogramas directamente desde las incidencias.
Incluyó 145 casos dentro de los rangos suficientes, hasta 6.679 clases. [Registro](../geometry/rev_varias_dobles.log)
