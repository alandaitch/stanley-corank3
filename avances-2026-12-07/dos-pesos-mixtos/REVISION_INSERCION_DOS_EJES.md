# Revisión independiente de la inserción por dos ejes

19 de diciembre de 2026. Revisión por IA, Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Inserción por dos ejes](INSERCION_DOS_EJES.md). Revisé la demostración sin consultar código del autor. El [programa independiente](rev_dos_ejes.py) usa solo Python 3. El [registro](rev_dos_ejes.log) incluye los máximos concretos de cada ideal construido.

## Ronda 1. Cierre, serie y pureza

Los rayos particionan los puntos de $Q$. Al exigir soporte generador en el complemento, los complementos que evitan $f$ dejan disponibles sus $w$ copias para el independiente dual. Esto aporta el desplazamiento $t^w$. Para los que incluyen $f$ hace falta generar rango dos sobre sus rayos. La primera clase de rayo que interviene deja elegir una clase posterior. Se obtiene $[w]t^{s_{i-1}}[d_i][D-s_i]$, como en la identidad citada. Si $Q$ tiene rango dos, ningún complemento contenido en $Q$ genera rango tres y su sumando es cero.

La ausencia en la altura inicial excluye el cuadrante superior derecho en toda la banda, por cierre hacia abajo. La presencia en la altura final incluye todo el rectángulo inferior izquierdo. Cuando una parte es cero ese rectángulo es vacío. La última banda exige una sección vacía. A alturas $y\ge D$ esto también vale por el grado del ideal anterior.

La intersección con $x<r(y)$ sigue siendo ideal porque $r$ no crece. Lo mismo vale con $z<q(y)$. Al trasladar cada una de estas partes solo hace falta rellenar la losa que falta bajo el traslado, y hacerlo sobre columnas vacías tampoco rompe el cierre. En altura fija, el solapamiento antes y después es exactamente el rectángulo $[0,r)\times[0,q)$. Su serie es $[r][q]$. Por inclusión y exclusión, el incremento sobre $t^w H_{G_y}$ es
$$
 [w]([r]+[q])-(1-t^w)[r][q]=[w]([r]+t^r[q])=[w][r+q].
$$
La suma de las contribuciones de las alturas de cada banda da la fórmula de la nota.

Para la pureza, en $A$ se tiene $r_i>0$. Si $z<q_i+w$, el punto extremo de la nota existe incluso para $q_i=0$, cuando está en la losa. Si $z\ge q_i+w$, todo máximo antiguo que domina a $(x,y,z-w)$ tiene altura $b\ge y$ y tercera coordenada al menos $q_i\ge q(b)$. Por la exclusión del cuadrante debe quedar en la parte trasladada por $z$. Su traslado domina el punto inicial. Esto cubre también la igualdad en el umbral. Intercambiar $x,z$ cubre la segunda parte. Todos los dominantes exhibidos tienen el grado final. La prueba cubre $G$ vacío, incluidas dos letras originales de peso uno.

## Ronda 2. Lista exacta de máximos

Se pueden evitar las secciones para producir el nuevo certificado. Sea $L$ el número de máximos de $G$. La siguiente lista tiene exactamente $L+m-1$ puntos distintos y da todos los máximos del resultado.

1. Cada máximo $(x,y,z)$ da $(x,y,z+w)$ si $x<r(y)$ y $(x+w,y,z)$ si $z<q(y)$. Se toman ambos cuando corresponde.
2. En cada banda $i<m$ con $q_i=0$ se añade $(r_i-1,s_i-1,w-1)$. En cada banda $i<m$ con $r_i=0$ se añade $(w-1,s_i-1,q_i-1)$.

En efecto en las bandas con ambas partes positivas el vértice $(r_i-1,s_i-1,q_i-1)$ ya es máximo antiguo porque pertenece al ideal y tiene grado $D-3$. Es el único máximo antiguo de la banda en las dos partes, pues domina todos los puntos de su intersección. Por tanto sus dos traslados aportan los dos vértices necesarios. Los vértices restantes son los del punto 2. La prueba de pureza garantiza que la lista domina el ideal completo. Cada punto listado está en el ideal y tiene grado $D+w-3$.

No hay coincidencias dentro de un mismo traslado. En $A$ las losas adicionales tienen $z<w$ y los trasladados $z\ge w$, y las alturas terminales de bandas distintas son distintas. En $B$ vale lo mismo usando $x$. Ningún máximo está en ambas partes, porque la intersección tiene grado a lo sumo $D-3$. En total se obtiene un punto por máximo antiguo y uno adicional por cada banda no final, ya sea por el doble traslado o por un vértice de losa. Esta lista permite repetir el método sin expandir los pesos.

## Ronda 3. Decisión y ejemplos

Para una suma acumulada $s$, todo candidato interior satisface la segunda prueba de (2) en altura $s-1$. Se obtiene por tanto de un máximo antiguo. Las dos opciones de eje se agregan aunque la lista antigua esté vacía. La ausencia de (2) puede comprobarse mirando los $L$ máximos por candidato. Cada transición entre subconjuntos tiene así coste $O((L+2)^2)$ y la cantidad de transiciones es a lo sumo $m2^m$. El orden parcial requerido depende solo del último par. No se presupone que un certificado concreto de $Q$ tenga que permitir la inserción.

Para seis puntos probé las seis permutaciones de ejes y todas las particiones de las alturas. El obstáculo de los tres cubos subsiste. Con los mismos pesos e incidencia, si se quitan en cambio $(1,0,2),(0,3,0)$ se puede usar $(1,2),(0,0)$ en los dos rayos. La pertenencia exigida es $(0,2,1)$. Este cambio de ideal permite comprobar también una construcción positiva de ese tamaño.

Para siete puntos reproducen la obstrucción de proyección las tres coordenadas posibles. En grado cuatro quedan cuatro, cuatro o cinco puntos en el plano, mientras que $[3][4]+t^3[3][1]$ tiene coeficiente tres. Probé todas las particiones y órdenes de los rayos. Ninguna construcción de un solo eje sirve sobre ese ideal. La lista de la nota sí satisface ambas condiciones. Para el obstáculo a la pila real comprobé todas las formas de la palabra penúltima con seis unidades y a lo sumo una pareja, contra los tres órdenes de masas finales. Los dos cortes prohibidos son distintos y la penúltima palabra solo puede haber perdido uno.

## Ronda 4. Verificación directa de ideales

Para cada construcción positiva tomé $w=1,2,5,9$. Generé por separado el conjunto de puntos por secciones y los divisores de la lista de la ronda 2. Comparé los conjuntos, verifiqué cada divisor inmediato, extraje todos los máximos y comprobé sus grados. Para la serie calculé el polinomio del complejo de independientes duales por definición. Si $n$ es la masa total y $S$ el soporte de un complemento generador, el coeficiente de grado $n-k$ en $\prod_{i\in S}((1+t)^{a_i}-1)$ cuenta los independientes de tamaño $k$ con ese soporte complementario. Sumé sobre todos los soportes que tienen al menos tres puntos y no están contenidos en una recta. Con los recuentos $f_k$ usé $\sum_k f_k t^k(1-t)^{n-3-k}$. Esta cuenta es independiente de la identidad de inserción.

Además de los dos ejemplos anteriores revisé una base de tres puntos independientes de pesos $2,3,5$, una base colineal de pesos $2,3,1$ y dos puntos de pesos uno. Los 20 ideales finales pasaron las comprobaciones. El programa registra los $9$ máximos del ejemplo positivo de seis, los $15$ del de siete y todos los máximos de los casos adicionales.
