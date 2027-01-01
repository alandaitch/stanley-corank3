# Revisión del orden y del pegado en dos ejes

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** Revisé [RECTA_PERFILES](RECTA_PERFILES.md) por lectura. La primera prueba de la condición 1 fallaba. Propuse separar las listas y usar el Lema de Dos Caras. En la versión con esta reparación revisé ambas condiciones. No encontré errores matemáticos. Participé en la reparación, por lo que esta parte no es una revisión independiente de la idea nueva.

## 1. El intento de una lista

Con seis puntos exteriores de peso tres, un centro de peso uno puede tener los rayos $123,456$ y uno de peso tres los rayos $14,25,36$. Ningún par exterior aparece dos veces. Completar con los pares sueltos da un espacio lineal.

En la primera versión se pedía convertir cada tres sobrante en un bloque $(2,1)$ al llegar al centro de peso tres. Los tres doses disponibles no aportan ningún uno. Las únicas composiciones son $(3,3)$ y $(2,2,2)$. En ese orden el salto de extremos en $j=3$ cuesta seis. En el inverso, el salto en $j=2$ cuesta tres. Se exceden los pesos de llegada, tres y uno respectivamente. Así falla la prueba incluso con un solo liviano.

## 2. Los órdenes reparados

Una cadena admite cualquier composición final. En una transición hacia atrás, reservar $t$ de los $t'$ treses deja $t'-t+b'$ oportunidades de formar un dos. Bastan por la segunda desigualdad del perfil. El número de unos está forzado por la suma. Cada extremo de la composición de llegada sigue presente en la refinada. Por tanto el nuevo extremo siguiente es menor o igual al de llegada en cada posición. Esto verifica (1) sin comparar pesos.

Para una llegada de peso al menos $w$ basta una diferencia de extremos de a lo sumo uno. Con los treses al principio y $t$ no decreciente, el bloque común de los primeros $t$ treses da diferencia cero. Fuera de él, la composición de salida avanza a lo sumo dos posiciones y la de llegada al menos una. Lo mismo vale si a los treses los precede un tramo de suma dos en ambas. En ese tramo se pueden mezclar $(1,1)$ y $(2)$ sin violar la cota.

- **Condición 1.** El último liviano puede tener todos sus treses al principio. Eso permite refinar hacia atrás y seguir hacia delante por $t$ creciente. Sin livianos basta tomar todos los centros en una lista por $t$ creciente y todos los treses al principio. La otra lista, cuando existe, tiene estrictamente menos ternas en cada composición que el último liviano. Si el Lema de Dos Caras impone el corrimiento dos, cada composición tiene al menos tres puntos fuera de sus ternas. De ellos se pueden apartar dos como una pareja o dos puntos sueltos.
- **Condición 2.** Si ambas cadenas alcanzan $r=\lfloor n/3\rfloor$ ternas, los perfiles que las alcanzan forman un sufijo en cada cadena. En su unión hay un mínimo por número de pares. El prefijo de la cadena que contiene ese mínimo puede ir delante de toda la unión ordenada. El otro prefijo se conserva. Si queda vacío se usa solo la primera lista. Si $r=0$ todos los perfiles están en una cadena. Si hay segunda lista con $q_2>0$, solo en su composición final se necesita poder anteponer dos posiciones. Hay lugar porque $3q_2\le n-3$.

## 3. Hipótesis geométricas y pegado

Leí el [Lema 3 de TRES_MAS_UNO](TRES_MAS_UNO.md) y su [revisión](REVISION_TRES_MAS_UNO.md). Con rango tres de $Q$ y alguna terna, $n\ge4$. Cada rayo de tres es una recta de tamaño exactamente tres en la restricción. Dos centros no comparten ninguna de esas ternas. Así $q_1+q_2\le L_3(Q)$. La partición del último centro de la primera lista da $q_1\le\lfloor n/3\rfloor$. La cota de la segunda quedó verificada arriba. No se requiere ninguna unidad presente. Sin ternas finales sirve [D′](../../continuacion-2026-11-27/informe.md), también con tres puntos no alineados.

Para la junta de la primera lista, la altura requerida para un punto $(j,y,0)$ dilatado es $w(y+1)$. La última escalera ofrece $w(n-e_P(j))$. La diferencia puede ser positiva solo cuando $y=n-3-j$ y $e_P(j)=j+3$. Son exactamente las unidades omitidas en esa cara. El intercambio de $y,z$ da el mismo cálculo en la segunda junta. Por (1) las alturas no crecen entre tramos de un brazo. Un descenso en una coordenada de traslado entra en la caja o en el brazo correspondiente. Una lista vacía no exige esa junta.

Dentro de cada brazo un maximal debe estar al final de un tramo, en el techo y al final de una parte. Si la parte acaba en $e$ se tiene $x=we-1$ y $f_i(x)=W-we$. Incluso con $e=n$ se obtiene $x+f_i(x)=W-1$. Tras el traslado el grado es $W+A-3$. La esquina de la caja y los maximales trasladados de $G_Q$ tienen ese grado. Esto basta porque cada maximal de la unión es maximal de su propia pieza.

Verifiqué la serie por la clasificación de [REVISION_SUBSISTEMA](../h-salto/REVISION_SUBSISTEMA.md). Con al menos dos puntos de $T$ en el soporte, la selección genera si toca $Q$. La escalera de pesos de $T$ se descompone en un rectángulo y las dos escaleras trasladadas, que aportan el factor esperado para esos soportes. Para el centro $p$ en la lista $i$, el factor del brazo es $u^{A_i-a_p}[a_p]$. El traslado aporta $u^{A-A_i}$. El producto corresponde al soporte único en $p$ y requiere dos rayos de $Q$. Finalmente, sin centros la selección debe generar en $Q$ y aporta $u^A H_Q$.

El enunciado de ese pegado tiene restricciones de rango cuando $Q$ es colineal. La cuenta anterior verifica directamente los casos adicionales. Si un centro ve un solo rayo, su escalera y el aporte de ese soporte único son vacíos. Con $n=1$ solo sobrevive $[w]H_J$. Si $T$ se divide en dos listas de un solo punto cada una, sus escaleras de pesos son vacías y la caja aporta la parte correspondiente a los dos centros. Ningún caso pide una pieza de rango tres para $T$.

**Alcance.** La revisión cubre la deducción del teorema a partir de D′ y del Lema de Dos Caras. No repetí los controles de esos resultados ni hice una búsqueda de ideales. La prueba solo se refiere a Stanley bajo las hipótesis de la nota.
