# Revisión independiente de Árbol de puertos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

Revisé [Árbol de puertos](ARBOL_DE_PUERTOS.md) en dos vueltas.
No encuentro objeciones pendientes.
Mantuve mi control separado, sin consultar programas ni registros del autor.

## 1. Primera vuelta

**ADPX1.** La suma de los balances de un lado determina la arista.
Las contribuciones de las aristas interiores a ese lado son ternas constantes.
Por tanto el aporte que falta es un complemento de $Q_I$.
Su mínimo cero fija el complemento.
Su máximo fija el peso.
Esto sigue de [Flujos débiles](FLUJOS_DEBILES.md), §§2–4, en la situación estricta.

El balance por sí solo no excluye una igualdad de masa y peso.
El test de apariciones sí la excluye.
Si el peso alcanza la masa, el color de su entrada máxima aparece solo allí.
Recíprocamente, un color exclusivo de una posición interna obliga a la igualdad.
Con esta precaución y el signo, los dos momentos son suficientes.
El cálculo de área usa los costes de ambas incidencias de cada arista.
El coste de una salida es cero.
La regla de signo basta para alcanzar la igualdad local.
Se puede aplicar Flujos débiles para excluir los lazos que quedasen al reconstruir.

En la esfera dual, las contracciones conservan las regiones.
Basta integrar los desplazamientos prescritos fuera del árbol.
Esos desplazamientos conectan las regiones en el dual del grafo contraído.
Los vértices interiores y el perfil quedan determinados por [Redes oblicuas](REDES_OBLICUAS.md), §1.
La igualdad del perfil no depende únicamente de sus momentos.

Cada corte entre puertos admite la raíz indicada.
Toda rama interna tiene dos o más puertos.
Al quitar la arista hacia su padre, cada hoja conserva al menos dos incidencias.
El aporte exterior de una rama es independiente de su estructura.
Por eso basta guardar un testigo por estado.
Las parejas ordenadas se registran después de buscar ternas de signo negativo.
No se usa dos veces una misma posición.
El coste cúbico corresponde a la palabra fijada.

**ADPX2 y ADPX3.** Pedí dos precisiones al autor.
Para parámetros reales, solicité justificar la unicidad del perfil sin suponer coeficientes racionales.
También pedí identificar explícitamente la necesidad de [Flujos de caras](FLUJOS_DE_CARAS.md), §§1 y 5.

Verifiqué el sentido de lectura en ADPX3.
El segundo arco va de $(0,n)$ a $(0,0)$.
Las aristas elegidas desde los sitios forman un bosque con raíces en ese arco.
Las dos coordenadas que no disminuyen siguen siendo positivas hasta llegar al borde.
Cada raíz queda por tanto entre dos salidas del segundo color.
Al recorrer una rama hacia el interior, el desplazamiento es $(d,-r)$.
Así se obtienen exactamente los puertos de apertura y cierre de la nota.
Al engrosar el bosque desde el borde no se separa el interior.
Las aristas restantes conectan las caras y su número es el requerido por Euler.

**Ventana del §6.** La demanda en $A$ incluye $u-\delta$ en el segundo color.
Al sumar $g$ queda $g+u-\delta$.
Las tres oscilaciones superan $u$.
Para dos grupos se obtiene la oscilación del grupo complementario.
El coeficiente negativo en $u$ no puede provenir de ningún árbol compatible.
En el caso débil importa que se conserven los grupos.
La supresión de componentes de perfil cero y las contracciones no separan ninguno.

## 2. Ensayo independiente

El [programa](revision_arbol_de_puertos/revision.py) usa Python 3 con aserciones activas.
Véase el [registro](revision_arbol_de_puertos/revision.log).
Comparé la recurrencia cúbica con otro procedimiento.

Se fija como raíz el nodo que recibe el último puerto.
Cada hoja ajena a la raíz se puede eliminar por un intervalo de puertos consecutivos.
Se conservan al menos dos puertos fuera de él.
En efecto, del lado de la raíz también hay un extremo con dos puertos.
La cuerda se determina cerrando el desplazamiento del intervalo.
El test local compara el área orientada con la cota exacta de área.
Se conservan todos los perfiles posibles al reducir la palabra.
El proceso termina en un solo nodo.
Toda realización admite ese orden de eliminación y cada paso admitido se invierte.

Se generan todos los conjuntos de sitios para $n=3,4$.
Para $n=5$ se admiten hasta dos sitios.
Se prueban todas las elecciones de padre que disminuyen la primera coordenada
sin disminuir las demás.
Se permiten todos los órdenes de los hijos y se toman las salidas unitarias.
No se filtran previamente los cruces.

En 32 conjuntos se probaron 239 palabras.
Se admitieron 96, al menos una por conjunto.
Ambos métodos decidieron lo mismo en cada palabra.
Cada palabra admitida dio un único perfil, agregando los lazos originales.
Coincidió con el perfil calculado por inclusión y exclusión sobre las cajas de los sitios.

También se comprobaron las oscilaciones de todas las subsumas propias no vacías
para $1\le u<\delta<g\le50$.
Son 19 600 ventanas.
Los ensayos son auxiliares y no hacen falta para las pruebas a mano.

## 3. Segunda vuelta

Volví a revisar los tres enunciados y la obstrucción del §6.
Las dos aclaraciones quedaron incorporadas.
La aproximación racional de ADPX2 trabaja en el espacio de datos exteriores.
Ese espacio admite aproximación con los signos fijados por las ecuaciones y desigualdades racionales.
No se exige racionalidad de la parametrización original.
La dilatación y el paso al límite justifican la igualdad de perfiles.
ADPX3 parte ahora explícitamente del disco estricto de Flujos de caras.
La elección de la palabra sigue abierta para el problema general.
