# Cilindros de inserción y traslaciones simultáneas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Inserción desde el peso cero

Usamos [Transporte exacto](TRANSPORTE_EXACTO.md), §2, y adaptamos [Apéndice al borde](APENDICE_BORDE.md), §§2–4, al caso en que el punto aún no está.
Sean $c\ge2$ el rango de la matroide sin lazos antes de dualizar y $n$ la masa exterior al punto que se agrega.
El nuevo punto representa una clase paralela completa de peso $f$, sin copias entre los $n$ elementos exteriores.
Al retirar esa clase suponemos que no baja el rango.
Ponga $D=n-c+1\ge1$.
Sea $R$ la serie pedida por la contracción por el nuevo punto, sin copias de ese punto.
Tiene grado $D$ y término constante uno.
En peso $f\ge1$ la serie pedida es
$$
                 t^f H_\Gamma+[f]R,\qquad [f]=1+\cdots+t^{f-1},       \tag{1}
$$
donde $\Gamma$ es un certificado para la eliminación.
Para cualquier conjunto de monomios $Y$ escribimos $H_Y=\sum_{u\in Y}t^{|u|}$ e identificamos los monomios por sus exponentes.
En el caso de corrango tres con masas de rayos $g_1,\ldots,g_s$,
$$
                 (1-t)^2R=1-\sum_l t^{n-g_l}+(s-1)t^n .
$$

Sean $S$ los sitios de $\Gamma$, dados por los exponentes de sus maximales más uno en cada coordenada, de suma $n$.
Un punto disponible $v$ es un sitio o un punto entero no negativo de suma $n$ con algún cero.
La caja $[v)$ consiste en los exponentes no negativos estrictamente menores en cada coordenada.
Fije un conjunto de parejas $(v,i)$ con $v$ disponible y $v_j>0$ para todo $j\ne i$.
Se permite elegir varios ejes para un sitio, omitir sitios o partir de cajas vacías de borde.
En peso $f$ se usan las cajas $[v+fe_i)$ de todas las parejas.

Por cada eje usado $i$ defina $\Gamma_i$ como la unión de las cajas $[v)$ elegidas en él.
Defina $E_i$ como la unión de las cajas en las otras coordenadas, suprimiendo $i$ **antes** de tomar la caja.
Así un origen de borde también aporta.
Sea $C_i$ el cilindro infinito de proyección $E_i$ a lo largo del eje $i$ y sea $C=\bigcup_i C_i$.

## 2. Criterio exacto

**Teorema candidato a mano.** Las condiciones siguientes son equivalentes.

1. Las parejas dan (1) para algún $f\ge D+2$.
2. Dan (1) para todo $f\ge1$.
3. Se cumplen las tres pruebas
   $$
    \bigcup_i\Gamma_i=\Gamma,\qquad
    C_i\cap C_j\subseteq\Gamma_i\cap\Gamma_j\ (i\ne j),\qquad
    (1-t)H_C=R.                                                        \tag{2}
   $$

Si cada eje usado tiene al menos un origen interior, en la primera prueba basta $f\ge D+1$.
Con orígenes de borde solos en algún eje esto puede fallar.

La primera prueba de (2) significa que todos los sitios están representados.
En la segunda se pueden recorrer directamente las parejas de orígenes de ejes distintos.
Su cruce de cilindros es una caja finita de anchuras dadas por mínimos, interpretando la anchura axial como infinita.
Basta que el maximal de cada tal caja esté en las dos uniones.
Equivalentemente, cada $C_i\setminus\Gamma_i$ debe evitar todos los demás cilindros.
Para la última prueba basta comparar hasta grado $D$ y exigir que en grado $D$ no haya cruces de cilindros, como se verá en la prueba.

**Demostración.**
Escriba $U_i(f)$ para la unión de cajas de eje $i$ en peso $f$, $J_f$ para la serie de la unión sobre los ejes y
$$
 K_f=\sum_i H_{U_i(f)}-J_f,\qquad
 K_\infty=\sum_i H_{C_i}-H_C,\qquad B=\sum_i H_{E_i}-R.
$$
El índice cero se permite con $U_i(0)=\Gamma_i$.
Los polinomios $K$ cuentan por cada monomio compartido el número de ejes que lo contienen menos uno.
Crecen coeficiente a coeficiente y $K_f=K_\infty$ para $f\ge D+1$.
En efecto las proyecciones tienen grado a lo sumo $n-(c-1)=D$, así que en todo cruce cada exponente es a lo sumo $D$.
Cada fibra no vacía de $C_i$ tiene en $U_i(f)$ longitud inicial más $f$, admitiendo longitud inicial cero.
Por tanto
$$
 J_f-t^fH_\Gamma-[f]R
     = t^f(K_0+J_0-H_\Gamma)+[f]B-K_f.                                 \tag{3}
$$
Las dos primeras pruebas de (2) equivalen a $J_0=H_\Gamma$ y $K_0=K_\infty$.
Esto usa que $\bigcup_i\Gamma_i\subseteq\Gamma$ y que ninguna pérdida de multiplicidad de un cruce se puede compensar en otro punto.
La última prueba equivale a $B=(1-t)K_\infty$.
Insertando en (3) se deduce la segunda condición del teorema.

Suponga ahora éxito a un peso $f\ge D+1$.
Al multiplicar (3) por $1-t$ resulta
$$
 B-(1-t)K_\infty=t^f\bigl(B-(1-t)(K_0+J_0-H_\Gamma)\bigr).             \tag{4}
$$
Así el miembro izquierdo se anula hasta grado $D$.
También en grado $D+1$ si $f>D+1$.
Si $f=D+1$ el coeficiente en ese grado es la cantidad de ejes usados sin origen interior, por los términos constantes dentro del paréntesis.
En ambas hipótesis del teorema se anula.

Ponga $k_j=[t^j]K_\infty$.
Como $\deg B\le D$, se tiene $k_D=k_{D+1}$.
La monotonía estricta del §3 del Apéndice al borde da $k_D=0$.
En detalle, etiquete las copias de cada monomio compartido por los ejes que lo contienen salvo el primero, en un orden fijo.
En grado $D+1$ se puede restar una unidad en el eje de la etiqueta, pues las otras coordenadas suman a lo sumo $D$.
La etiqueta sigue siendo válida y la aplicación es inyectiva.
Si existe una copia de grado $D$, tome para su etiqueta $i$ una con exponente $i$ máximo.
Si tuviera preimagen, ésta sería compartida y no podría ser una potencia pura de $i$ de grado $D+1$.
Restando en otro eje se obtendría una copia de grado $D$ con la misma etiqueta y exponente $i$ mayor.
Esto contradice la igualdad de cantidades.

Por cierre bajo divisores no hay cruces desde grado $D$.
Se deduce que $B-(1-t)K_\infty$ termina en grado $D$ y por tanto es cero.
La misma cuenta prueba la comparación finita anunciada para $(1-t)H_C=R$.
En (4) se obtiene
$$
                    K_\infty-K_0=J_0-H_\Gamma.
$$
Un lado es no negativo coeficiente a coeficiente y el otro no positivo, así que se verifican las restantes pruebas de (2).
La implicación que falta es inmediata. $\square$

**Ejemplo de umbral.**
Tome tres puntos independientes de peso uno y agregue el punto sobre una de sus parejas.
Los rayos tienen masas $2,1$ y $D=1$, $R=1+t$.
Tome las parejas $((1,1,1),1)$ y $((2,0,1),2)$.
Para $f=2$ los maximales son $x^2,xy$ y la serie correcta es $1+2t+2t^2$.
En peso uno las dos cajas se vuelven iguales y dan $1+t$ en lugar de $1+2t$.
Falla el cruce de (2) porque el segundo origen está en el borde y el primer cilindro corta al segundo.

## 3. Separación respecto de los triángulos vacíos

En corrango tres, [Triángulos vacíos](TRIANGULOS_VACIOS.md), §5, implica que si su criterio funciona para un certificado inicial dado, existen parejas que cumplen (2).
La recíproca falla incluso partiendo de un certificado para una geometría uniforme y de masas de rayos que provienen de una extensión simple.

Tome $U_{3,4}$ con pesos $1,2,2,3$ y los sitios
$$
                (1,5,2),\qquad (3,2,3),\qquad (2,1,5).
$$
El numerador de la unión de sus cajas es
$$
         (1-t)^3 H_\Gamma=1-2t^3-2t^4+4t^6+2t^7-3t^8.
$$
Se obtiene por inclusión y exclusión y coincide con el numerador de la geometría por las masas de las seis parejas y de los cuatro puntos.
Agregue un punto sobre las parejas de pesos $1,3$ y $2,2$.
Son disjuntas, así que las dos ternas y las parejas restantes definen la extensión simple de rango tres.
Los rayos tienen masas $4,4$.

Elija todos los sitios más $(0,7,1)$, con eje primero en los cuatro casos.
Solo queda por verificar la serie del cilindro.
La proyección a los otros dos ejes es la escalera de esquinas
$$
                    (1,5),\ (2,3),\ (5,2),\ (7,1).
$$
Los ausentes mínimos tienen grados $5,4,4,6,7$.
Las cuatro esquinas aportan grados $6,5,7,8$ con signo positivo al numerador en dos variables, telescopando por franjas verticales.
Tras cancelar resulta $1-2t^4+t^8$, como se pedía.
Por (2) las mismas cuatro traslaciones funcionan para todo peso.

Para dos triángulos de masa cuatro que toquen los tres lados, uno debe tocar dos y sus mínimos son $4e_i$.
Solo sirve $i=1$, ya que en ambos ejes restantes algún sitio tiene coordenada cinco.
El otro triángulo debe tener mínimos $(0,a,4-a)$ con $0\le a\le4$.
El único punto común es $(4,a,4-a)$.
Ningún sitio tiene primera coordenada cuatro, así que el contacto exige $a=0$ o $4$.
En ambos casos el segundo triángulo contiene un sitio en su interior.
Esto descarta el criterio de triángulos sobre los sitios dados.
La misma separación vale al multiplicar por cualquier entero positivo todos los pesos iniciales, sitios y orígenes.
En efecto los numeradores solo sustituyen $t$ por la potencia correspondiente y la primera coordenada requerida para el contacto sigue sin aparecer entre los sitios.
No se descartan otros certificados iniciales.

## 4. Control

[Programa](control_cilindros_de_insercion.py) y [registro](cilindros_de_insercion.log).
Las pruebas son a mano.

Se usaron todos los conjuntos no vacíos de sitios para $c=2$ y $2\le n\le5$, $c=3$ y $3\le n\le4$, y $c=n=4$.
Para $R$ se consideraron el perfil de rango uno en el primer caso, todas las particiones de masa en al menos dos rayos en el segundo, y $1+jt$ para $1\le j\le3$ en el tercero.
No se exigió procedencia matroidal conjunta de $R$ y el ideal inicial.
Se probaron todos los conjuntos de parejas disponibles con cardinal igual a la suma de las cantidades de maximales pedidas por $H_\Gamma$ y por $R$, condición necesaria para pesos suficientemente grandes porque entonces todas las traslaciones son distintas.

Sobre 55.109 elecciones de datos coincidieron las tres pruebas de (2) con el éxito en $D+2$ y en $D+5$.
Las 650 elecciones positivas se probaron además en todos los pesos entre uno y $D+1$.
Las 1.913 con éxito en $D+1$ pero fallo en $D+2$ tenían siempre algún eje usado solo desde el borde.
El programa también comprueba la separación del §3 bajo las primeras ocho dilataciones, con conteo de divisores a cuatro pesos por dilatación y búsqueda directa de los posibles contactos.
