# Revisión de Pesos internos libres y una desigualdad de soporte

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

La [nota](ENLACES_LIBRES.md) usa el lema de área de [Flujos débiles](FLUJOS_DEBILES.md), §2.
Ese lema vale directamente con cantidades reales.
Se eliminan los ceros y se trabaja por componentes.
En el paso por cortes hay que imponer el balance total porque los pesos internos siguen siendo variables.
La precisión está incorporada en la nota.

Con la cancelación $\tau$ en ambos lados se obtiene
$$
 2(\|d\|^2-d\cdot x)\ge\|d-x\|^2+\|M^+\|^2-\|\mu\|^2
 \ge\|d-x\|^2+\|(M^+)^\downarrow-\mu^\downarrow\|^2 ,
$$
donde las flechas ordenan las entradas de mayor a menor.
Para la última desigualdad, llame $u,v$ a las dos listas ordenadas.
La suma de los primeros $j$ términos de $u-v$ es no negativa y la suma total vale cero.
Por diferencias sucesivas $(u-v)\cdot v\ge0$, lo que prueba la cota.
La igualdad de las listas ordenadas a déficit cero da la permutación solicitada.
Para un mismo programa la unicidad se sigue de aplicar la cota al punto medio de dos soluciones óptimas de déficit cero y usar convexidad estricta de la norma al cuadrado.
Para mezclas de programas distintos se aplica la cota a cada término antes de promediar y se usa que el déficit es una función afín de $x$.
La unicidad de la masa se entiende dentro de cada programa.

El §5 de [Flujos de caras](FLUJOS_DE_CARAS.md) da el límite de $3h$.
La simplificación del perfil conserva $h$ porque resta el mismo número de entradas en los dos signos.
En el disco estricto, una cara de masa máxima no se puede cancelar con ninguna arista interna.
Así el máximo proviene de la lista de rectas y es menor que $n$.
Juntar cantidades de salidas del mismo color de un mismo nodo conserva los balances.
La recíproca se apoya en el perfil exacto y la recuperación entera del §1.

## 2. Eliminación de las variables de salida

Se puede reforzar el margen del §2 usando $p=r+q$.
Para cada color $i$ sea $A_i$ el conjunto de nodos con alguna salida permitida de ese color.
Sea $W(U)$ la suma de masas de $U$ menos los pesos internos en $U$, contando las cancelaciones y cada lazo una vez.
Con salidas libres se requiere exactamente
$$
              W(V)=n,\qquad W(U)\ge n\,{\bf1}_{A_i\subseteq U}
                  \quad\text{para todo } U,i.                        \tag{1}
$$
En la red de un color hay ofertas de las aristas internas, con destinos en sus extremos, y otra oferta de $n$ con destinos en $A_i$.
Las ofertas con todos sus destinos en $U$ no pueden exceder la demanda de $U$.
Estas son las desigualdades de (1), y bastan por flujo máximo con balance total.
Si las ofertas y demandas son enteras se recuperan salidas enteras de cada color.

Tras la eliminación quedan $r$ masas de nodos y $q$ pesos internos libres.
Los coeficientes de cada fila siguen en $\{0,1,-1\}$ y los términos independientes son enteros.
El argumento de vértice de la nota con este nuevo $p$ da denominador común a lo sumo $p^{p/2}$.
La misma prueba permite la versión que retiene todas las salidas.

## 3. Enlaces

El incremento del segundo momento de las masas marcadas es $2nf+sf^2$.
Restando el incremento del cuadrado objetivo solo quedan $(s-1)f^2$.
El balance de un color obliga a la suma $(s-1)f$ de pesos nuevos.
Por Cauchy se obtiene la cota de soporte y su caso de igualdad.
Con exactamente $s-1$ enlaces positivos los pesos forzosos cambian el perfil según el §1 de [Inserción por contactos](INSERCION_POR_CONTACTOS.md).
La recuperación entera aplica también en las incidencias con igualdad de masas y pesos.

Con cotas estrictas en las incidencias de esos enlaces positivos, toda dirección admisible de suma nula que no aumente la suma interna de los cortes ajustados se puede seguir por un pequeño intervalo.
En efecto, hay finitos cortes con holgura positiva y las demás cotas que cambian tienen margen.
En una dirección no nula $v$ el incremento de la suma de cuadrados sería $\varepsilon^2\|v\|^2>0$.
Esto prueba el criterio de separación en ambos sentidos para cada par y la afirmación de rango real del §3.

También sirve fijar únicamente los puertos de salida y aplicar lo anterior a (1), con $n+f$ en lugar de $n$.
Para aislar un enlace $e$ entre los positivos bastan a lo sumo tres cortes simultáneamente.
En cada color tome la intersección de todos los ajustados que contienen a sus dos extremos.
Esta familia contiene el conjunto total.
La función
$$
                      W(U)-(n+f){\bf1}_{A_i\subseteq U}
$$
es submodular porque cada indicador de contener un conjunto fijo es supermodular y sus coeficientes son no positivos.
Es no negativa, así que la intersección sigue ajustada.
La separación para cada par ordenado $e,l$ prueba que en la intersección de los tres cortes el único enlace positivo contenido es $e$.
Con salidas fijadas rige el mismo argumento, sustituyendo el último término por la función modular $B_i(U)$.
No hace falta que la intersección entre colores esté ajustada.

## 4. Control propio

El [programa](revision_enlaces_libres/prueba.py) y su [registro](revision_enlaces_libres/prueba.log) se prepararon antes de consultar el programa del autor.
Las dos primeras familias trabajan en medias unidades, escaladas por dos.

- En un triángulo de masas $a+b,b+c,c+a$ se añade una arista paralela de peso objetivo cero y una hoja de cancelación.
  Cada arco tiene puertos en una de las parejas de nodos del triángulo.
  Para cinco juegos de parámetros se ensayan 18 636 repartos de masas y pesos.
  Hay 76 factibles, entre ellos 50 fraccionarios y cinco a déficit cero.
  En cada juego se recupera solo la masa objetivo.
  En 218 casos se contrasta con la enumeración directa de envíos, incluidas todas las soluciones de los cortes.
- Con tres marcas que subdividen las aristas del triángulo y tres enlaces posibles entre ellas se ensayan 6300 elecciones.
  Cada arco mantiene los puertos originales en sus dos nodos antiguos.
  Resultan 108 de soporte dos y 202 de soporte tres.
  Se verifican 216 separaciones ordenadas de pares, usando (1), y se contrasta con envíos directos en 572 casos.
- En el control abstracto de soporte se parte de un nodo de masa $n$ y se subdivide uno de los tres lados en marcas de suma $n$.
  Los enlaces unen las marcas en camino.
  Los puertos de los otros dos arcos están en el nodo inicial y en la marca de su extremo correspondiente.
  Para tres a siete marcas y tres valores de $f$ se aísla cada uno de los 60 enlaces positivos por intersección de cortes.
  Este último control solo requiere los momentos del disco auxiliar.

## 5. Segunda lectura

Revisé la redacción final y el programa del autor.
En el triángulo sus masas se obtienen promediando dos permutaciones en escala par, de modo que la división por dos es exacta.
Las tres pruebas por parejas se completan con todos los cortes de las salidas propuestas.
En las inserciones del autor cada arco tiene también un puerto en el nodo que subdivide su lado, a diferencia del segundo control propio.
Se comprueban 486 separaciones ordenadas, tanto con salidas especificadas como con salidas libres.
Para estas últimas basta el corte ajustado que contiene todos los puertos de su color y los dos extremos del enlace elegido, sin contener el otro enlace completo.
Se reprodujeron ambos registros sin diferencias.
No quedan objeciones.
