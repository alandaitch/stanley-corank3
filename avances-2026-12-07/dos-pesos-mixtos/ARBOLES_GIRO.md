# Giro en bolsas de un árbol con rectas arbitrarias

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Corolario asistido por cómputo.** En el árbol de [Árboles sin privado, §1](ARBOLES_SIN_PRIVADO.md) supongamos que cada bolsa tiene de cuatro a nueve puntos. Admitimos cualquier sistema de rectas, con las hipótesis globales sobre las intersecciones y la pertenencia de cada recta de tres o más puntos a una bolsa. En cada bolsa $Q$ se distingue un punto $f_Q$ que no pertenece a ninguna otra bolsa. Sean $m>0$ y $\delta\ge0$ tales que todos los puntos no distinguidos pesen entre $m$ y $m+\delta$, y que el peso $K_Q$ de cada punto distinguido satisfaga
$$
 m+5\delta\le K_Q\le 2m-4\delta .
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. Las rectas largas pueden contener pesos distintos, incluso el del punto distinguido.

**Prueba.** Si $\sigma$ es la masa máxima de las intersecciones, tenemos $\sigma\le 2m+2\delta$, luego $K_Q\ge\sigma-m$. Se verifican las cotas de máximos de Árboles sin privado. El argumento de esa nota solo usa que $m$ sea una cota inferior positiva de todos los pesos. Basta verificar sus propiedades (2) y (3) en cada bolsa, pues todos los hijos tienen una letra alta fuera de su unión con el padre. Solo se requiere el paso del §6 de esa nota.

Sea $n$ el tamaño de la bolsa, $D$ su masa, $K=K_Q$ y $f=f_Q$. Usamos [Giro con rectas largas](GIRO_LARGAS.md) para que el último centro sea $f$. Ponemos el espesor de la losa de $f$ en el eje $y$. Si la bolsa es de rango inferior a tres, se usa el ideal vacío y no hay desigualdades que comprobar.

En cada maximal de este ideal, $x+1$ y $z+1$ son las masas de dos conjuntos disjuntos y no vacíos de puntos distintos de $f$. En la losa de $f$ vienen de un prefijo propio y el sufijo complementario de la palabra de rayos. En el resto, antes de trasladar en $y$, las tres coordenadas más uno del maximal son las masas de una partición en tres partes no vacías de la bolsa sin $f$. En efecto la pila real divide los puntos entre el espesor acumulado hasta ese centro inclusive y las dos partes de su palabra en el corte propio de la esquina. El giro solo permuta los ejes. Así el traslado en $y$ agrega $f$ a la parte correspondiente a $y$, sin cambiar los dos conjuntos de $x,z$. La antigua coordenada $y$ puede consumir todas las letras restantes aparte de esos dos conjuntos. No se requiere ninguna letra adicional.

Fijemos un par de la bolsa de masa $r$ correspondiente a una arista y un número $\tau$ entre $2m$ y $\sigma$. Sea $W$ cualquier lista de pesos individuales del complemento del par empezando por $K$. Sea $X$ el conjunto de puntos de masa $x+1$ del maximal, $t=|X|$. Se cumple $1\le t\le n-2$ porque entre las $n-1$ letras anteriores al centro queda al menos una para $z+1$. Tomemos el corte $q$ tras las primeras $t$ letras de $W$, incluido el corte final si $t=n-2$.

La suma $q+r$ es $K$ más la masa de un conjunto $A$ de $t+1$ letras no distinguidas. En efecto se agregan a las $t-1$ letras del prefijo distintas de $f$ las dos letras del par omitido. Tras cancelar la intersección de $A$ y $X$ quedan $j+1$ letras en $A$ y $j$ en $X$, con
$$
 j\le\min(t,n-t-2)\le3 .
$$
Para la penúltima cota usamos que fuera de $A$ hay solo $n-1-(t+1)$ letras y para la última que $n\le9$. Por tanto
$$
 K-m-(j+2)\delta
 \ \le\ q+r-\tau-(x+1)\
 \le K-m+(j+1)\delta.
$$
El extremo izquierdo es no negativo y el derecho no supera $m$. Esto incluye $t=1$, donde $q=K$, $A$ es el par y las cotas más desfavorables son $K-m-3\delta$ y $K-m+2\delta$. Para $t=n-2$ se tiene $j=0$.

Como $z+1\ge m$ y los maximales tienen grado $D-3$, obtenemos
$$
 x<q+r-\tau\le (x+1)+(z+1)=D-y-1.
$$
El argumento para $z$ con $\tau=r$ es idéntico, intercambiando $x,z$. Un corte que sirve en un maximal sirve en todo punto que este domina. Se puede usar la misma lista $W$ para ambas caras y para todos los $\tau$. Ambas listas empiezan por $K$, lo que verifica además los requisitos sobre sus primeras letras. Esto prueba el corolario. $\square$

[Revisión independiente](REVISION_ARBOLES.md) de la [primera versión](ARBOLES_PARES.md), la [extensión sin punto privado](ARBOLES_SIN_PRIVADO.md) y el [corolario con giro](ARBOLES_GIRO.md).
