# Revisión de una segunda recta con muchos ordinarios

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable tras la corrección de la ventana.** Revisé [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md), incluidos el balance de las partes y los casos de salida. La primera versión que leí dejaba las unidades liberadas a la derecha. El texto revisado las deja a la izquierda en el tramo de masa constante. Este cambio es necesario para el argumento dado.

## 1. Balance

Una recta sin centro de tamaño $\ell$ contiene a lo sumo un ordinario de $L$. Borrando los puntos exteriores a $L$ aparecen las masas $(\ell-1)w,\ldots,w$ una vez cada una, aun si queda ese ordinario. Un centro de $L$ sigue presente hasta el final. Un grupo exterior de tamaño $g$ aporta sus $g$ valores desde $g-1$ hasta cero en la torre. Las torres conservan así todas sus multiplicidades. Las masas de los pisos fijan el número global de unidades ordinarias tras realizar las partes de tamaño al menos $2w$. Esto basta por el balance de pilas con espesor constante. La presencia de al menos dos centros conserva al menos dos partes por piso.

## 2. Tramo de masa constante

El origen del tramo baja en $w$. Si el corte pedido está en la posición local $y$, el testigo local anterior tiene que estar en $[y-w,y]$. El cero local está permitido porque la primera parte sigue siendo positiva. Un corte nuevo a distancia $w$ **después** del antiguo comienzo de una parte usa ese comienzo. En cambio, un corte a distancia $w$ antes del antiguo final no podría usar ese final.

Para una tanda de anchos $u$ disjuntos, acortar a la izquierda cumple la ventana, incluso en el último intervalo. Todos terminan en unidades sueltas al cabo de la duración máxima. La siguiente tanda solo quita cortes. Además $u\ge2$ implica $u^2\le4\binom u2$. La unicidad de la recta por dos puntos fuera de $M$ permite sumar esas cotas. Si la siguiente tanda empieza en $b$, la suma de cuadrados de la precedente supera o iguala $bt/2$. Para $b\le t/2$ se usa que sus anchos son al menos $b$ y suman más de $t-b$. Para $b>t/2$ basta un ancho. Se justifica la cota de $5t$.

## 3. Centros

Con máximo $b$ y valor positivo $j$, el tramo afectado contiene $b-j$ unidades a la izquierda, el centro de masa $a_v+jw$ y $t-b$ unidades a la derecha. El extremo derecho del centro queda fijo durante los descensos hasta cero. Cada descenso crea el corte inicial nuevo usando el anterior. Después, al trasladar una unidad suelta, el nuevo extremo derecho del centro era ya un corte o el final del tramo. El comienzo usa el testigo a distancia $w$ por la izquierda. Esto sirve para todo $a_v>0$.

Al terminar quedan las $t$ unidades a la derecha inmediata del próximo centro que se procesará. Los $m$ valores positivos ocupan $m\le t$ pisos porque cada grupo tiene a lo sumo un punto de $M$. Incluyendo la llegada a cero y los traslados restantes se usan $m+1+t-b\le2t$ pisos si $m>0$. Para $m=0$ bastan $t$. Hay espacio incluso en la variante de solo $K-1$ pisos. Si $t=0$ no se necesita ninguna tanda ni traslado.

## 4. Salida

Sin centro en $M$ hay $t+1$ unidades iniciales al llegar al piso $K-1$. Se quitan $t+1-d$ y quedan $d$. Con centro en $M$ hay $t-d$ valores para sus otros grupos. En la posición $i$ se cumple $j\le t-d-i$, pues aún deben verse los valores inferiores de ese grupo. Sean $j'$ el valor anterior y $j$ el actual. Se tiene $j'\le j+1$ incluso al salir de cero en el primer paso. Por tanto cada corte del segmento inicial tiene otro $w$ más a la derecha en el piso anterior. El extremo derecho del segmento siempre es propio porque queda otro centro. Así la salida usa correctamente la ventana en coordenadas globales.

La prueba cubre la desigualdad indicada. No supone que las dos rectas se corten ni que los pesos propios superen al común.
