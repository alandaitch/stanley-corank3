# El árbol de la recta tropical y la única corrección central

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Pregunta y respuesta

En el ortante entero de dimensión tres use cualquier partición monótona en sectores.
La etiqueta $s(v)=i$ se conserva al subir por el eje $i$ o bajar por los demás.
Ponga $\psi(v)=v+e_{s(v)}$, $Y=\mathbb N^3\setminus\psi(\mathbb N^3)$ y $Y_l=\{v\in Y:|v|=l\}$.
Use en $Y$ el orden coordenada a coordenada.

Fije el grado $L=D-2$ y elija un conjunto no vacío de marcas $V\subseteq Y_L$.
Sea $A$ el ideal de orden de sus divisores **en $Y$**.
Nos interesa cuándo $A$ tiene la serie de la contracción en [Sectores múltiples](SECTORES_MULTIPLES.md), §3.
Sean $r_1,\ldots,r_p$ las masas deseadas, positivas de suma $D$, con $p\ge2$.
Hasta grado $L$ se requieren
$$
       |Y_l\setminus A|=\sum_j(l+1-D+r_j)_+.                           \tag{1}
$$
En efecto, $|Y_l|=l+1$ por inyectividad de $\psi$.

**Resultado candidato a mano.**
Cada grado $Y_L$ lleva un árbol con a lo sumo tres brazos.
Al borrar las marcas mire las componentes restantes.
Una componente de $h$ vértices aporta normalmente una masa $h+1$.
Solo la componente del centro puede requerir otra regla.
Entonces, en lugar de esa masa, se usan dos masas positivas y se resta una.
La masa restada debe cancelarse con un aporte de otra componente.
La comparación del multiconjunto resultante con las masas requeridas de tamaño al menos dos decide (1).

La prueba da las tres masas de la corrección.
Permite tratar un relleno puro en $Y$ sin prescribir centros ausentes de antemano.
En una inserción todavía se debe verificar la compatibilidad con el certificado previo.

## 2. El árbol

Para $u\in Y$ de grado $l\le L$ ponga
$$
                      I(u)=\{v\in Y_L:v\ge u\}.
$$
Ninguna posición exterior al cono de $u$ entra en él por $\psi$.
En efecto, tal entrada por el eje $i$ forzaría $s(u-e_i)=i$, bajando los demás ejes.
Cada posición de grado $l$ en $Y$ tiene por ello exactamente dos sucesores en $Y$, los distintos de su imagen.
Por diferencia de los tamaños del cono en grados $L,L-1$,
$$
                           |I(u)|=L-l+1.                             \tag{2}
$$
Además $\min I(u)=u$ coordenada a coordenada.
Para mantener fija una coordenada se puede subir en otra en cada paso, pues hay dos sucesores.

Use como vértices los de $Y_L$.
Por cada $u\in Y_{L-1}$ una sus dos sucesores.
Para $L=0$ no hay aristas.
Vamos a describir todo el grafo y los conjuntos $I(u)$.

Tome la palabra de [Tres cadenas](TRES_CADENAS.md), §2, para la caja de lado $L$.
Léala **al revés**, desde las letras menos preferidas, en orden creciente dentro de cada eje.
Así $s(v)$ es el eje de la última de las tres letras $(i,v_i)$.
Sea $b$ la terna de cantidades de letras por eje en las primeras $L$ posiciones.
Tiene suma $L$ y pertenece a $Y_L$.
En efecto, cada letra disponible $(i,b_i)$ viene después de esas posiciones.
Si $b_i>0$, su antecesora $(i,b_i-1)$ ya apareció y no puede ganar frente a las otras dos disponibles.

Para cada $i$ construya un brazo con $b_i$ pasos desde $b$.
En el paso $q$, con $1\le q\le b_i$, la coordenada $i$ vale $b_i-q$.
Las otras dos se obtienen de $b$ añadiendo las primeras $q$ letras posteriores al prefijo que no sean del eje $i$.
Llame $v^i_q$ al punto así obtenido y $v^i_0=b$.
Hay suficientes letras porque cada cadena tiene $L+1$ posiciones.

Cada $v^i_q$ pertenece a $Y$.
Las dos letras disponibles de los otros ejes siguen pendientes al terminar esas $q$ letras.
La del eje $i$ ya pasó y no gana.
Al reemplazar una de las dos letras pendientes por su antecesora, esta tampoco gana.
La misma demostración funciona si se baja aún más la coordenada $i$.
Los puntos de brazos distintos son diferentes fuera de $b$, por el eje en que quedan por debajo de $b$.
Hay $1+\sum b_i=L+1$ puntos y por tanto se agotó $Y_L$.

Dos puntos consecutivos del brazo tienen mínimo en $Y_{L-1}$.
Se obtiene del anterior bajando la coordenada $i$ en una unidad.
Lo anterior cubre también el primer paso, pues en $b-e_i$ las dos letras de los otros ejes siguen pendientes.
Así se tienen las $L$ aristas del grafo, porque cada elemento de $Y_{L-1}$ aporta exactamente una y las parejas son distintas.
Es un árbol con centro distinguido $b$, aunque algún brazo esté vacío.

## 3. Subárboles y componentes

Si $u\in Y$ y $u\le b$, el conjunto $I(u)$ contiene a $b$ y, en cada brazo $i$, los primeros $b_i-u_i$ vértices después del centro.
Si $u\not\le b$, solo puede ocupar un brazo.
En efecto, en el brazo $i$ la condición $v^i_q\ge u$ exige $u_i<b_i$.
Si dos brazos $i,j$ aportaran puntos, el tercer eje $k$ tendría $u_k>b_k$.
Las letras $(i,u_i),(j,u_j)$ estarían dentro del prefijo y la letra $(k,u_k-1)$ vendría después.
Así $s(u-e_k)=k$, contradicción.
Dentro de un brazo $I(u)$ es un intervalo porque una coordenada decrece y las otras dos no decrecen.
Por (2) nunca es vacío.

Más aún, todo intervalo $[p,q]$ de un brazo, $1\le p\le q\le b_i$, se obtiene de esta forma.
Tome el mínimo de sus extremos.
Es $v^i_p$ con la coordenada $i$ rebajada a $b_i-q$, así que pertenece a $Y$.
El intervalo completo domina a ese mínimo y la cantidad (2) es justamente $q-p+1$.

Por tanto cada ausente $u\in Y_l\setminus A$ tiene $I(u)$ contenido en una sola componente sin marcas.
Una componente que no contiene a $b$ es un intervalo de brazo de longitud $h$.
Sus intervalos de longitud $L-l+1$ son exactamente los conjuntos $I(u)$ que contribuyen en grado $l$.
Cada uno determina a $u$ por el mínimo.
El aporte es
$$
                   (h-L+l)_+=(l+1-D+(h+1))_+.                        \tag{3}
$$

## 4. Componente central

Solo queda el caso $b\notin V$.
Llame $g_i$ a la longitud del tramo inicial sin marcas del brazo $i$.
La componente central consta de $b$ y de los tres tramos.
Ponga
$$
                \alpha=b-g,\qquad h=1+\sum_i g_i,
                \qquad r=h+1=D-|\alpha|.
$$
La componente es exactamente $\{v\in Y_L:v\ge\alpha\}$.
Por la propiedad del mínimo en (2), $I(u)$ queda contenido en ella si y solo si $u\ge\alpha$.
Cuando $\alpha\in Y$, el aporte en grado $l$ vuelve a ser (3) por (2), aplicado con grado superior $l$.

Si $\alpha\notin Y$, hay un único $i$ con $s(\alpha-e_i)=i$.
Escriba $j,k$ para los demás ejes.
Cuente las letras de $j,k$ estrictamente anteriores a la letra $(i,\alpha_i-1)$ de la palabra creciente.
Reste $\alpha_j,\alpha_k$ de esas cantidades y llame $m,n$ a las diferencias, respectivamente.
Ambas son positivas porque gana $i$.
Además
$$
                         m\le g_j,\qquad n\le g_k,                    \tag{4}
$$
pues la letra ganadora está dentro del prefijo de longitud $L$.

En el cono de $\alpha$ hay que descontar, además de las imágenes internas, las que entran desde fuera.
Una entrada por otro eje daría una segunda preimagen de $\alpha$.
Las entradas por $i$ son exactamente
$$
            \alpha+x e_j+y e_k,\qquad 0\le x<m,\quad 0\le y<n .
$$
Esto se lee comparando las dos letras con $(i,\alpha_i-1)$.
Por diferencia entre tamaños de conos y resta de esas entradas, la serie de los ausentes de esta componente hasta grado $L$ es la truncación de
$$
 \frac{t^{|\alpha|}}{(1-t)^2}-t^{|\alpha|}[m][n]
   =\frac{t^{|\alpha|+m}+t^{|\alpha|+n}-t^{|\alpha|+m+n}}{(1-t)^2},
 \qquad [m]=1+t+\cdots+t^{m-1}.
$$
Así las masas son $r-m,r-n$ con signo positivo y $r-m-n$ con signo negativo.
Por (4) las tres valen al menos dos y la última es estrictamente menor que ambas positivas.

Multiplicar (1) en forma de serie por $(1-t)^2$ determina cada multiplicidad de masa al menos dos.
La masa negativa debe cancelarse con una componente diferente.
Las masas uno no aparecen en (1).
Su cantidad se recupera restando de $D$ la suma de las demás masas tras las cancelaciones.
Sin lista previa, también se debe exigir que esa diferencia sea no negativa.
Esto completa la demostración. $\square$

## 5. Control del autor

[Programa](control_tripode_de_sectores.py) y [registro](tripode_de_sectores.log).
Para $L=0$ se usó una palabra y para $L=1$ todas las palabras.
Para $2\le L\le9$ se tomaron 36 palabras por grado con semilla fija.
Se reconstruyeron los árboles por las parejas de sucesores y por los brazos.
Se comprobaron las cantidades, los mínimos, la conectividad y todos los intervalos de brazo.
Se recorrieron todos los conjuntos no vacíos de marcas para cada palabra.
La segunda diferencia del perfil de ausentes coincidió con la lista firmada en cada caso.
El registro distingue los casos con corrección y aquellos donde el término negativo se cancela.
Estos controles no intervienen en la prueba.
