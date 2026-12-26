# Sitios de una unidad con centros desde el peso de la base

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Usamos las hipótesis geométricas de [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md). En un matroide simple de rango tres la base $Q$ tiene $n\ge1$ puntos de peso común $w$. El conjunto complementario $T$ de centros es no vacío. Ninguna recta contiene tres centros y toda recta mixta de al menos tres puntos es una terna. Dentro de $Q$ se admiten rectas arbitrarias.

Ordenamos los centros por peso no decreciente salvo el último, que es libre. Sea $F_a$ el conjunto de centros anteriores que forman con $a$ y una letra de $Q$ una terna. Los centros son de pesos enteros positivos propios.

**Teorema.** Supongamos que los centros salvo el último pesan al menos $w$. Si se pueden asignar a $n$ sitios de manera que los miembros de cada $F_a$ estén en sitios distintos, el vector $h$ del dual de la expansión es una O-sucesión pura.

Esto baja de $2w$ a $w$ el umbral de la coloración de [Sitios compartidos](SITIOS_COMPARTIDOS.md). En particular basta que el número de centros que figuran alguna vez en los $F_a$ no supere $n$. Más generalmente basta $1+d(h-1)\le n$ para $h=\max_a|F_a|\ge1$ y $d$ el número máximo de conjuntos $F_a$ que contienen a un mismo centro, por coloración voraz. No hay condiciones adicionales sobre las ternas con un solo centro.

## 2. Inventarios de los sitios

En cada fila de centro $a$ se escriben los centros anteriores según sus sitios, concatenados en orden fijo de sitios. El orden interior puede cambiar. En unidades de $w$ los pesos de los centros que aparecen son al menos uno, posiblemente fraccionarios. En la transición siguiente se agrega un centro $g$ de peso $W$ al menos igual al de cualquiera de los centros ya presentes.

Asignamos una unidad ordinaria de $Q$ a cada sitio. Los miembros de $F_a$ llevan adherida la de su sitio. Entre los sitios aún libres tomamos los primeros $2p$ en su orden, donde $p$ es el número de ternas de $a$ con dos letras de $Q$. Alcanzan por disjunción en la fila. Reunimos sus unidades de dos en dos y escribimos cada pareja ordinaria completa en el **primero** de sus dos sitios. Las unidades restantes son individuales. Esto reproduce los pesos de todos los rayos reales y deja las parejas indivisibles.

En cualquier frontera el número de unidades ya escritas es el número de sitios completados más un exceso de cero o uno. Para cada sitio sean $L,R$ los excesos en sus bordes izquierdo y derecho. El sitio aporta $1+R-L$ unidades. Además de sus centros tiene uno de estos inventarios.

| $LR$ | Unidades ordinarias |
|---|---|
| $00$ o $11$ | Una, suelta o adherida a un centro |
| $01$ | Una pareja ordinaria de masa dos |
| $10$ | Ninguna |

En una fila el bloque de un centro con unidad adherida se llama mixto. En cada sitio puede haber a lo sumo una pareja, ordinaria o mixta.

## 3. Regla que se conserva

Llamamos apto a un bloque que mide uno o al menos dos. Para un sitio con centros denotamos por $M$ el máximo peso de sus centros presentes. Sin centros usamos $M=0$.

- En $00$ pedimos que el primer bloque sea apto o que el último mida al menos $M$.
- En $11$ pedimos que el último bloque sea apto o que el primero mida al menos $M$.
- En $01$ ponemos la pareja ordinaria en el extremo próximo al borde exterior desde el que se medirá el sitio en la próxima transición. Si el próximo centro que se incorpora a la palabra cae en un sitio de la derecha, ponemos la pareja a la izquierda. Si cae a la izquierda, a la derecha. Si cae en el sitio mismo o no hay próxima transición, se elige libremente entre los dos extremos.

El $10$ no tiene regla. Cuando una unidad queda suelta en $00$ o $11$ se pone en el extremo que pide aptitud. La primera fila, sin centros presentes, cumple las reglas.

## 4. Inducción sobre las filas

Para cada sitio por separado leemos las palabras desde la izquierda si $g$ se agrega en ese sitio o más a la derecha. Si se agrega más a la izquierda, leemos ambas palabras desde la derecha. Dar la vuelta reemplaza cada avance $v$ por $W-v$, equivalente para la ventana $[0,W]$. En el sentido invertido se usan los indicadores $(1-R,1-L)$, de modo que $00$ y $11$ se intercambian. En efecto en ese sentido el número de unidades anteriores al sitio es el número de sitios anteriores menos $R$, o sea ese número menos uno más el nuevo indicador izquierdo. El término constante menos uno es común a ambas filas. Los inventarios y reglas de §3 se conservan con esta convención.

En cualquiera de los sentidos existe una coordenada $C$ común tal que el sitio empieza en $C+L$ en cada fila, con su respectivo indicador. Esto usa que $g$ no precede al sitio en el sentido de lectura. Si $S$ es la masa de sus centros, termina en $C+S+1+R$. Cuando $g$ se incorpora en el sitio mismo, también podemos elegir cualquiera de las dos lecturas.

La única prohibición de una pareja nueva de masa $H$ e inicio $s$ es que haya un corte viejo en
$$
 (s,s+H-W)
$$
por el [lema de zonas](G2_CON_PESOS.md). El intervalo tiene longitud a lo sumo uno si no es vacío. Los bloques individuales no prohíben cortes. Todos los bloques viejos miden al menos uno.

### Pareja mixta en destino

Sea $b$ el peso de su centro, con $1\le b\le W$. Intentamos ponerla primera en la lectura indicada. El inicio es $C+L_{\rm nuevo}$.

Si $L_{\rm nuevo}=L_{\rm viejo}$, hay un corte viejo en el inicio. Si el indicador baja en uno, hay un corte viejo una unidad después del inicio. En ambos casos el intervalo abierto no contiene cortes viejos, aun junto a un sitio vacío.

Si el indicador sube en uno, el sitio viejo es $00$ o $01$ y mide al menos uno. Si su primer bloque es apto, hay un corte viejo en el inicio o la primera parte vieja cubre toda la zona. En $01$ esto se cumple por la preparación de §3 cuando $g$ está fuera. Si $g$ entra en el sitio podemos leer de modo que el sitio nuevo sea $00$ y el indicador no suba.

Solo queda el caso viejo $00$ con primer bloque no apto, nuevo $11$, y $g$ exterior. El último bloque viejo mide al menos $M$. Ponemos la pareja nueva **última**. La masa de centros $S$ no cambia, luego $b\le M$. El sitio viejo termina en $A=C+S+1$ y el nuevo en $A+1$. La zona queda en
$$
 (A-b,A+1-W)\subseteq (A-b,A).
$$
No hay corte viejo en su interior.

Falta conservar §3. Una pareja puesta primera es apta y sirve siempre en $00$. En $11$ si su masa alcanza $M$ también sirve. Si no lo alcanza, ponemos al final un centro de peso $M$, que será apto porque supera $b+1\ge2$. La pareja puesta última en la excepción de $11$ es apta por sí misma. Esto incluye las lecturas invertidas.

### Pareja ordinaria en destino

Debemos poder elegir libremente cualquiera de los dos extremos. Si la ponemos primera, el inicio es $C$, pues el destino es $01$. Hay un corte viejo en $C$ o en $C+1$ y basta la separación mínima de una unidad. Si $g$ se incorpora en este sitio, leyendo por el extremo elegido siempre estamos en este caso.

Supongamos que $g$ es exterior y la ponemos última. El sitio nuevo acaba en $C+S+2$ y el viejo en $A=C+S+1+R_{\rm viejo}$. Midiendo distancias hacia atrás desde $A$, la zona es
$$
 (W-1+R_{\rm viejo},\,1+R_{\rm viejo}).
$$
Si $R_{\rm viejo}=0$ no hay corte a distancia estrictamente entre cero y uno. Si vale uno, la zona es $(W,2)$. Todo bloque viejo es individual de peso a lo sumo $W$ o pareja de masa al menos dos. La suma de dos o más bloques mide al menos dos. Tampoco aquí hay corte prohibido. Este argumento usa la lista completa, incluso si el sitio viejo está vacío.

Las parejas nuevas pueden situarse así simultáneamente. Los bordes se determinan solo por los inventarios, y el argumento excluye todos los cortes viejos de cada zona, incluidos los exteriores al sitio. Esto completa la inducción.

## 5. Entrada y conclusión

La entrada en la primera fila es la de [Marcas por discrepancia, §5](MARCAS_POR_DISCREPANCIA.md). Antes de dilatar, el ideal monocromo de la base tiene grado máximo $n-3$ cuando la base tiene rango tres, y es vacío en rango menor. La escalera de la primera fila, con saltos a lo sumo dos en unidades, recibe la proyección en cualquier orden. Las ventanas dan el pegado por losas con las masas de las contracciones reales. Resultan la serie del dual y la pureza por el [Teorema 1 de la raíz](../../RESULTADO.md). $\square$

[Revisión independiente](REVISION_SITIOS_UNITARIOS.md).
