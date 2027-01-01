# Revisión de Triángulos vacíos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura independiente

Conforme con [Triángulos vacíos](TRIANGULOS_VACIOS.md), §§1–6. Los tres brazos son equivalentes al criterio de contacto, aun cuando un punto del borde reciba dos hojas o un brazo no tenga pasos propios. Las masas positivas suman exactamente la distancia que hay que recorrer entre el centro y los tres lados. Esto excluye triángulos colgantes y obliga a empezar cada paso en el vértice correspondiente. Si dos triángulos comparten un punto disponible, al cortar el camino de ambos por cualquier nodo intermedio de punto, ese punto tiene que ser el único común a las dos uniones por la igualdad de anchuras. No se fuerza por ello que los contactos con el árbol de los demás sitios sean estrictos. La perturbación se encarga de tales empates, asignando a cada sitio ajeno al árbol como máximo un triángulo del que haya que sacarlo.

En los centros triangulares la separación garantiza tres sitios distintos, uno por mínimo. Tras dilatar, cada predecesor inmediato de ese mínimo vectorial pertenece al ideal. La identidad multigraduada fuerza una cara de la red y la ausencia de empates fuerza sus tres incidencias. Cada paso ordinario usa el único descenso en el eje correspondiente, que no se pierde al simplificar la red. Los pasos terminales de masa evanescente llegan a descensos de borde y permiten incluirlos en el mismo argumento.

## 2. Segunda lectura

Verifiqué la posición de los sitios para un peso variable. En la red con marcas, al contraer las prolongaciones y las aristas que desdoblaron vértices, los desplazamientos se reducen al reparto antiguo más múltiplos enteros del nuevo peso en cada eje. La misma elección de marcas y de repartos permite todos los pesos positivos. Un coeficiente negativo sería entonces imposible y su suma es uno. Queda una traslación en un solo eje por vértice y cada sitio antiguo tiene al menos una preimagen. Pasando a una subsucesión se fijan simultáneamente los datos discretos. El límite de la inclusión y exclusión no conserva cajas de puntos de borde. Las tres masas de límite cero se cancelan con el aumento en la cuenta de sitios. El grado superior del numerador cuenta las posiciones interiores distintas con signo negativo. Su constancia para todo peso implica que dos traslaciones diferentes que sobreviven nunca coinciden, pues para pesos mayores que la masa original ya eran distintas.

## 3. Control propio

Preparé y ejecuté [el programa](revision_triangulos_vacios/control.py) antes de consultar el del autor. Reproduje sin diferencias [mi registro](revision_triangulos_vacios/control.log) y el del autor en la segunda vuelta.

Tomé todos los conjuntos no vacíos de sitios interiores de masas tres, cuatro y cinco. La primera búsqueda genera conjuntos conexos de triángulos distintos sin imponer igualdad de anchuras durante el crecimiento. Encontró 9.243 familias que cubren los tres lados y agotan la masa. El conjunto de perfiles de masas resultante coincide con el obtenido por caminos desde cada centro. Para cada una de las 360 parejas de sitios y perfil, el programa busca además una elección fija de traslaciones que cubra los sitios antiguos y verifique (3). Lo hace por inversión desde los ideales puros en peso uno, enumerando los posibles orígenes de los sitios y volviendo a contar los divisores en pesos mayores. En 327 de las primeras soluciones encontradas interviene el borde.

Comprobar los pesos $1,\ldots,n-1$ y $3n+1$ basta para esta última verificación en todos los pesos enteros. En efecto, para $f\ge n$ cada mínimo de una coordenada en una intersección de cajas es una constante en $[0,n]$ o una de esas constantes más $f$, según haya o no una caja sin desplazar en ese eje. En la inclusión y exclusión todos los exponentes son entonces $k f+c$ con $0\le k\le3$ y $0\le c\le3n$, con coeficientes independientes del peso al agrupar por pareja. Lo mismo vale en (3). El peso $3n+1$ separa todas esas parejas. El control es ilustrativo y la prueba del criterio no depende de la enumeración.
