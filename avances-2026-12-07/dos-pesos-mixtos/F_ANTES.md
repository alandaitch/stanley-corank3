# Un punto de peso libre antes de los grupos de centros

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ simple de rango tres sobre la unión disjunta de una clase no vacía $C$ de $c$ puntos de peso $\gamma$, un punto $f$ de peso $\alpha$ y un conjunto $B$ no vacío. Todos los pesos son enteros positivos. Escribamos $Q=C\cup\{f\}$.

- La geometría de $Q$ es arbitraria, incluso sobre las rectas por $f$.
- Cada recta de tres o más puntos que toca $B$ y $Q$ es una terna con un solo punto de $B$.
- Los puntos de $B$ pesan al menos $\gamma$. Hay una partición de $B$ en grupos tales que toda recta de tres o más puntos dentro de $B$ está contenida en un grupo. Cada grupo es colineal, o bien de peso común con geometría arbitraria. Se incluyen como colineales los grupos de uno o dos puntos.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura. Cuando cada recta por $f$ dentro de $Q$ tiene a lo sumo tres puntos la prueba es a mano. Para las rectas más largas por $f$ usamos el lema de [Pared de H, §1](PARED_H.md), que remite al [cierre asistido](CIERRE_H.md).

En particular se puede tomar una clase $B$ de peso común $\beta\ge\gamma$, con rectas internas arbitrarias tanto en $B$ como en $C$. Se admiten libremente las ternas $fBC$, $BCC$ y las incidencias en $Q$. No se admiten $fBB$ ni $BBC$. Para $B$ colineal de al menos tres puntos, esta exclusión es automática si toda recta mixta tiene hasta tres puntos.

[Colores](COLORES.md) usa la cuadrícula como base de una inducción por colores ordenados. Aquí $\alpha$ puede superar a todos los pesos de $B$. [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) impone una cota de tres puntos en la clase intermedia. [Pared de H, §2](PARED_H.md) trata dos centros excepcionales, con mayor libertad en la recta común. Aquí se permite una clase exterior entera. La prueba conserva una sola posición para $f$.

## 2. La cara de $Q$

La escalera de una composición de masa $D$ es la unión de los rectángulos $[0,l)\times[0,D-l)$ en coordenadas $(z,y)$ sobre sus cortes $l$, que incluyen los extremos. Para $Q$ tomamos $D=\alpha+c\gamma$.

**Lema.** Se puede elegir un mismo ideal para todas las palabras siguientes. Es puro, tiene la serie requerida en rango tres y se toma vacío en rango menor. Su proyección en $(z,y)$ cabe en toda escalera de una palabra
$$
 f\,C^c
$$
con cualquier conjunto de fusiones disjuntas de letras vecinas, incluidas las que fusionan $f$ con la primera $C$.

Basta construirlo con estas cotas.
$$
 \begin{aligned}
 0\le z<\alpha &\ \Longrightarrow\ y<(c-1)\gamma,\\
 z\ge\alpha &\ \Longrightarrow\
 \lfloor(z-\alpha)/\gamma\rfloor+\lfloor y/\gamma\rfloor\le c-3.
 \end{aligned} \tag{1}
$$
En el primer tramo el primer corte positivo mide a lo sumo $\alpha+\gamma$. En el segundo, para $j=\lfloor(z-\alpha)/\gamma\rfloor$, el primer corte mayor que $z$ mide a lo sumo $\alpha+(j+2)\gamma$. Esto también vale si se fusionó $f$. Las dos alturas bastan.

**Versión a mano.** Supongamos que las rectas por $f$ en $Q$ tienen hasta tres puntos. En la losa $0\le z<\alpha$ tomamos sobre $(x,y)$ la escalera de las letras de $C$ con las parejas reales que induce $f$. En $z\ge\alpha$ ponemos el ideal unitario de $C$ de [D′](../../continuacion-2026-11-27/informe.md) dilatado por $\gamma$ y trasladado en $\alpha$ por $z$. Si $C$ tiene rango menor que tres se usa el vacío. Se puede hacer el pegado porque en el ideal dilatado la suma de los cocientes enteros de dos coordenadas es a lo sumo $c-3$. La escalera de partes de una o dos unidades admite esa proyección, como en [Extremos](EXTREMOS_TIPOS.md). Las esquinas de la losa y los maximales trasladados tienen grado $D-3$. La serie es la de la inserción real de $f$. La altura de la escalera no supera $(c-1)\gamma$ y la pieza trasladada cumple la segunda cota de (1).

**Rectas arbitrarias por $f$.** Si $C$ tiene rango tres usamos el par de ideales del lema de Pared de H, §1, con $C$ de peso unitario. Permutamos los ejes de modo que la pared esté en $(x,y)$ y dilatamos por $\gamma$. Hacemos el mismo pegado, usando la pared dilatada en la losa. Su altura no supera $(c-1)\gamma$ porque antes de dilatar la serie de la contracción de rango dos tiene grado a lo sumo $c-2$. Los maximales de grado inferior a $c\gamma-2$ en la pared dilatada pertenecen a la proyección de la pieza dilatada de $C$. No originan maximales en la losa. La segunda cota de (1) se conserva por el grado unitario de la pieza de $C$. La fórmula por soportes que usan $f$ o lo evitan da la serie requerida. Si $C$ tiene rango menor que tres y $Q$ alcanza rango tres, $f$ está fuera de la recta de $C$ y basta la versión a mano. Si $Q$ tiene rango menor que tres, la proyección vacía cumple el lema. $\square$

## 3. Agregar los grupos

Para cada $b\in B$, el emparejamiento real sobre $Q$ admite el orden del lema. Si $f$ tiene pareja se la coloca primera entre las $C$. Las parejas restantes tienen dos pesos $\gamma$. Se conservan sus cantidades exactas en la fila de cada centro.

En cualquier transición de una palabra de ese tipo a otra, todo corte viejo o se conserva o queda en el interior de una pareja nueva. En este último caso su final queda exactamente $\gamma$ más adelante. La segunda letra de una pareja siempre es una $C$, cualquiera que sea $\alpha$. Esto da el signo positivo para todo par de palabras en cualquier orden, con avance acotado por $\gamma$.

Usamos el [criterio de grupos internos](A_INTERNA.md), con todos los grupos a la derecha del núcleo y sin ordenar las cantidades de parejas mixtas. Precisamos qué se usa de esa prueba. Procesamos los grupos de uno en uno. Tras la palabra de $Q$ va la composición de los centros anteriores del grupo activo. Después vienen las listas de pesos individuales de los grupos terminados en orden inverso de terminación. Dentro de un grupo colineal la composición es una sola parte de la masa anterior, vacía al comenzar. Para un grupo de peso común se usan las composiciones dilatadas de D′ en sentido de inserción, completando los pisos de rango bajo con una parte o con la lista vacía. En cada cambio de grupo la composición activa pasa a la lista de letras individuales de todo su grupo. Pasan los extremos en el caso colineal y todos los múltiplos del peso común en el otro.

Cada corte del núcleo recibe el avance de cero o $\gamma$ comprobado arriba. Los de la composición interna usan su ventana de inserción porque el núcleo conserva la masa $D$. Los de grupos terminados avanzan en el peso del centro insertado. Esto da todas las inclusiones. La primera fila recibe la proyección de §2. El pegado por losas da el ideal puro de grado igual a la masa total menos tres.

Para la serie, con todas las letras anteriores de $B$ individuales se obtiene la geometría que sustituye por pares las rectas internas de $B$. Es la inserción real de los centros sobre $Q$, pues solo se fusionan los rayos sobre $Q$. Restaurar un grupo $G$ de masa $D_G$ cambia únicamente los soportes contenidos en él. En la serie el cambio es el de su restricción, con factor $t^{D_{\rm total}-D_G}$. Las composiciones internas producen exactamente ese factor por la identidad de concatenación de [Grupos internos, §4](A_INTERNA.md). El cálculo vale incluso para grupos colineales, cuya serie interna de rango tres es cero. Esto prueba el teorema. $\square$

El último centro de un grupo colineal final puede tener peso menor que $\gamma$ porque no interviene en ninguna ventana. Se incluye un grupo unitario final.

[Revisión independiente](REVISION_F_ANTES.md).
