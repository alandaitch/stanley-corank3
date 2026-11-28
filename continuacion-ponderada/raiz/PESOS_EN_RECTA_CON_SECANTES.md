# Pesos libres sobre una recta con secantes exteriores

Sea $L$ una recta de una matroide simple de rango tres.
Los puntos exteriores tienen un peso común $b$.
También podemos dejar cualquier cantidad de puntos de $L$ con ese peso.
Llamamos centros a los puntos restantes de $L$. Sus pesos son enteros positivos.

Cada centro $v$ divide los puntos exteriores según su recta por $v$.
Sea $h_v$ el tamaño de un grupo máximo.
Tras apartarlo, pedimos que los grupos restantes tengan uno o dos puntos.
Sea $d_v$ la cantidad de parejas entre esos grupos.
Las rectas que evitan los centros pueden tener cualquier tamaño.

**Teorema.** Ordenemos los centros con $h_1\ge h_2\ge\cdots\ge h_s$.
Denotemos sus pesos por $a_i$. Para cada $i<s$ alcanza una de estas dos condiciones:
$$
a_i\ge b,\qquad
d_{i+1}\le d_i+\left\lfloor (h_i-h_{i+1})/2\right\rfloor .
$$
Entonces el vector $h$ del dual admite un ideal puro.

En particular, con $b=1$ todos los pesos de $L$ son libres.
Para cualquier $b$ también son libres si los $h_i$ son iguales: ordenamos los $d_i$ decrecientemente.
Lo mismo vale si cada centro tiene hasta un grupo exterior no individual.
Cuando todos los grupos exteriores tienen hasta dos puntos, ordenamos primero los centros con parejas.
Entre éstos usamos $d_i$ decreciente. Los demás tienen $h_i=1$ y $d_i=0$.
Así también en este caso la recta completa admite pesos arbitrarios para cualquier $b$.

## El primer centro

Si el exterior es colineal, todo el soporte está contenido en dos rectas.
En ese caso sirve la [construcción con dos rectas portadoras](../local/MARCO_SIN_INTERIOR.md).
Un exterior con hasta dos puntos queda incluido.
En adelante, el exterior tiene rango tres.

El núcleo $Q$ contiene el exterior y los $g$ puntos comunes que dejamos sobre $L$.
Hay $m$ puntos exteriores. Escribimos $n=m+g$, $V=bm$ y $N=bn$.
Sean $K,K_2$ las dos mayores longitudes de rectas en $Q$, contando empates.
Tenemos un certificado simple con anchuras $x\le n-K_2$ y $z\le n-K$ simultáneas.
En efecto, la [construcción simple](../../continuacion-2026-11-27/informe.md) tiene sólo $n-K$ pisos.
Pongamos primera la cadena de su primera ronda.
En el primer piso ocupa $K_2-1$ posiciones, una más que sus $K_2-2$ etiquetas.
Para $K_2=2$ sirve una unidad inicial.
En cada piso siguiente esa parte disminuye a lo sumo una posición.
Así la anchura opuesta al primer corte nunca supera $n-K_2$.
Este es también el [lema del primer ladrillo](../local/PARED_EN_NUCLEO_SIMPLE.md).

Los grupos de tamaños $g,h_1$ pertenecen a rectas distintas de $Q$ cuando ambos tienen tamaño dos o mayor.
Las magnitudes menores que dos satisfacen automáticamente la cota de cualquier recta.
Por tanto asignamos las dos cotas entre $x,z$ para obtener, tras dilatar por $b$,
$$X\le V,\qquad Z\le N-bh_1.$$
Todas las anchuras son múltiplos de $b$. Cada caja satisface $X+Z\le N-b$.
Estas propiedades alcanzarán para colocar el primer centro.

## Cómo encajan las proyecciones

Antes de insertar $v_i$, sea $N$ la masa existente, incluyendo los centros anteriores.
La masa exterior $V$ permanece fija.
En la contracción ordenamos primero el grupo exterior de tamaño $h_i$.
Después van los demás grupos exteriores, con sus tamaños multiplicados por $b$.
Al final ponemos el grupo de $L$ cuando su masa $N-V$ es positiva.

Los cortes interiores $c$ de esta lista dan rectángulos de anchuras $(c,N-c)$ en $x,z$.
Una caja previa $(X,Y,Z)$ cabe en esa proyección si algún corte pertenece a $[X,N-Z]$.
En el primer paso, si $X<bh_1$, usamos $bh_1$ por la cota sobre $Z$.
Ese corte existe porque el exterior tiene rango tres.
Si $X\ge bh_1$, el primer corte mayor o igual que $X$ queda a distancia hasta $b$.
En efecto, $X$ está alineado con la grilla y los saltos interiores miden hasta $2b$.
Si $g>0$, también $V$ es un corte.
Si $g=0$, el último salto puede terminar en el extremo excluido $V$.
En ese caso $X\le V-2b$, porque las otras dos anchuras iniciales miden al menos $b$.
Así la elección anterior siempre da un corte interior admisible.
La desigualdad $X+Z\le N-b$ completa el primer paso.

La identidad de [eliminación y contracción](MARCAS.md) permite insertar $a_i$ copias del centro.
Trasladamos las cajas anteriores en $y$ por $a_i$.
Agregamos las cajas $(c,a_i,N-c)$ de todos los cortes interiores.
Las proyecciones anteriores estaban contenidas en la escalera de rectángulos.
Así la proyección resultante coincide exactamente con esa escalera.
La contención asegura cierre por divisores y todos los maximales tienen el grado correcto.
La identidad citada calcula su polinomio. Esto también prueba el paso inductivo.

Consideremos ahora una esquina proyectada previa, correspondiente al corte $c$.
Al insertar el siguiente centro buscamos un corte en $[c,c+a_i]$.
Siempre $bh_i\le c\le V$ y $bh_{i+1}\le bh_i$.
La nueva lista contiene $V$ porque ya insertamos un centro.
Si $a_i\ge b$, el primer corte que alcanza $c$ dista a lo sumo $b$.
Los saltos interiores son $b$ o $2b$, y $c$ pertenece a la grilla.

En el segundo caso podemos conservar literalmente cada corte exterior anterior.
Dividimos el grupo inicial $h_i$ en uno de tamaño $h_{i+1}$ y un resto.
En ese resto formamos $\max(0,d_{i+1}-d_i)$ parejas y completamos con unidades.
La desigualdad del teorema asegura espacio suficiente.
En los otros grupos conservamos $\min(d_i,d_{i+1})$ parejas anteriores.
Las parejas sobrantes se dividen en individuales.
La composición resultante tiene exactamente las longitudes pedidas en la siguiente contracción.
Podemos asignar sus grupos reales siguiendo cualquier orden de longitudes iguales.
Todos los cortes anteriores continúan presentes.
Así $c$ pertenece a su propia ventana, incluso cuando $a_i<b$.
La inducción termina después del último centro. $\square$

## Controles

El [constructor por incidencias](recta_con_secante.py) verifica cada prefijo contra su numerador geométrico.
Ensayó 225 espacios genuinos, 905 inserciones y 152 transiciones con salto menor que $b$.
Contrastó 29.028.522 monomios sumados sobre los prefijos. [Registro](recta_con_secante.log)

Una [implementación independiente](../hall/rev_colineales_un_grupo.py) reconstruyó los cortes en orden inverso.
Incluyó núcleos colineales y casos sin puntos comunes iniciales sobre $L$.
[Registro de los 200 espacios](../hall/rev_colineales_un_grupo.log)
