# Una pila fija no siempre se extiende en la Proposición 5 sin la hipótesis sobre b

19 de diciembre de 2026. Ningún humano revisó este texto. Codex (OpenAI), a pedido de Alan Daitch. [Revisión independiente por IA](REVISION_G1_PAREJAS.md). No hay prueba general.

Usamos el orden puro y las pilas de un lado del [puente](DOMINANCIA_DE_UN_LADO.md), §3. Escribimos $X\preceq Y$ para conjuntos de igual tamaño si, al ordenar sus elementos de menor a mayor, cada elemento de $X$ es menor o igual que su correspondiente en $Y$. En (ii) basta quitar la letra más pesada del prefijo nuevo. Es porque el centro anterior es la letra más pesada disponible.

Consideremos el sistema de ternas $036,567,148,358,028$ en $0,\ldots,8$. Ningún par de puntos se repite. Sea $z=7$, de grado uno, con $a=5$ y $b=6$. Es el punto siguiente a $b$. Al quitar $z$ hay una pila con las dos últimas disposiciones
$$B=2\ 5\ 1\ [03]\ 4,\qquad A=6\ [14]\ [35]\ [02].$$
Para los centros $i<6$ tomamos el orden $2,5,1,0,3,4$ restringido a las letras menores que $i$. Hasta $5$ solo se agrega una letra por paso. De $5$ a $6$ solo se pierde el corte entre $0$ y $3$, una vez agregada la letra $5$. En concreto, los prefijos de $D_5=2\ 1\ 0\ 3\ 4$ de tamaños $1,2,3,4,5$ se sirven en $B$ con los tamaños $1,3,3,5,6$, respectivamente. Los prefijos de $B$ de tamaños $1,2,3,5,6$ se sirven en $A$ con tamaños $1,3,3,5,7$.

## 1. Obstrucción
 No hay disposición $Z$ de $7$ que dé $B\to Z\to A'$ donde $A'$ se obtiene de $A$ insertando $7$ en cualquier frontera. Así no se puede suprimir la hipótesis sobre la palabra de $b$ en la Proposición 5 manteniendo la conclusión sobre *toda* pila dada. No se refuta G1.

*Prueba.* La única pareja de $Z$ es $[56]$. Sea $r$ la posición de su primera letra, contando desde $1$. Escribimos $Z_j$ para el prefijo de $j$ letras cuando existe. Si $r=1$, el primer prefijo de $B$ solo puede servirse con $56$, imposible porque $5>2$. Si $r=3,4,6$, el corte $r-1$ de $B$ contiene $5$. Necesita $Z_{r-1}$ que lo domine, ya que no hay $Z_r$. Pero $Z_{r-1}$ no contiene ni $5$ ni $6$.

- $r=5$. El prefijo $01235$ de $B$ requiere $Z_6\setminus\{6\}\preceq01235$. Por tanto $Z_4=0123$. Si el $7$ se inserta antes de $[14]$, el corte $3$ de $Z$ requiere $146\preceq Z_3$, imposible. Si se inserta después, el corte $2$ de $Z$ requiere $14\preceq Z_2$, imposible.
- $r=2$. El prefijo $2$ de $B$ requiere $2\preceq Z_1$. El prefijo $25$ exige $Z_3\setminus\{6\}\preceq25$, luego $Z_1=2$ y $Z_3=256$. Si el $7$ se inserta después de $[35]$, el corte $3$ de $Z$ requiere $256\preceq146$, imposible. Si se inserta antes de $[35]$, el corte $4$ de $Z$ requiere $Z_4\preceq1467$, así que $Z_4$ contiene $0$ o $1$. El corte $5$ requiere $13456\preceq Z_5$, imposible porque $Z_5$ ya contiene dos letras menores que $3$.

En cada uso de $A'$ solo hay uno de los dos tamaños posibles, pues el otro cae en medio de una pareja. $\square$

Esta obstrucción requiere una pareja en la palabra de $b$ y no requiere más que una. Cambiar la disposición de $8$ da una pila con el pasado intacto. Por ejemplo, $Z=2\ [56]\ 1\ 0\ 3\ 4$ y $A'=6\ [14]\ 7\ [02]\ [35]$.

El ejemplo es de un lado. Para dominancia de dos lados la transición inicial de $B$ a $A$ ya falla en el corte de tamaño 5.

## 2. Criterio exacto para la construcción de la Proposición 5 con parejas

Sea un sistema de ternas en orden puro. Suponemos que $z$ tiene grado uno. Fijamos uno de los dos tipos de pila del puente, de un lado o de dominancia de dos lados. $B=D_b$, $A=D_c$ en la pila del sistema sin $z$. La terna es $\{a,b,z\}$ con $a<b<z<c$, y $b,z,c$ son sucesivos. La letra $a$ es suelta en $B$ por la condición de dos rectas. Buscamos extender la pila tomando $Z$ igual a $B$ con las parejas partidas y $[ab]$ en lugar de $a$. Insertamos $z$ en $A$ tras una frontera de $q$ letras, incluido el comienzo o el final. Para todas las palabras posteriores seguimos un hilo desde esa frontera.

Por el Hecho 8, $B\to Z$ vale para ambos tipos de pila. Solo queda la transición de $Z$ a $A'$.

Sea $j$ el tamaño de un prefijo de $Z$. Hay un único prefijo posible $P$ salvo si el corte cae entre las dos letras de una pareja partida, en cuyo caso hay dos opciones. Sea $V_i$ el prefijo de tamaño $i$ de $A$ si existe. Definimos dos indicadores.
- $R_j$ vale si algún $P$ posible tiene por servidor a $V_j$ o $V_{j+1}$, con centro anterior $z$.
- $L_j$ vale si algún $P$ posible tiene por servidor a $V_{j-1}\cup\{z\}$ o $V_j\cup\{z\}$, con centro anterior $z$.

Se excluyen los términos con $V_i$ inexistente. Se usa la relación de servicio del tipo de pila fijado.

**Criterio.** Se puede extender la pila por esta construcción si y solo si hay una frontera $q$ de $A$ que cumple para todo corte $j$ de $Z$ lo siguiente.
- Si $q>j$, vale $R_j$.
- Si $q<j$, vale $L_j$.
- Para $q=j$, se verifica directamente con las mismas opciones de $P$. Se admiten los servidores sin $z$ de tamaño a lo sumo $q$ y los servidores con $z$ de tamaño mayor que $q$.

*Prueba.* Toda elección de orden en una pareja partida cambia un solo prefijo, el interior a esa pareja. Todas esas elecciones son independientes. Para cada $j$, los únicos tamaños que lo sirven son $j$ y $j+1$. Con $q>j$ solo pueden aparecer prefijos sin $z$, con $q<j$ solo los que tienen $z$. Cuando $q=j$ quedan $V_j$ y $V_j\cup\{z\}$. Si cada prefijo puede elegirse, todas las elecciones forman simultáneamente una disposición $Z$. El Hecho 7 completa la pila. $\square$

Por tanto los $R_j$ falsos imponen $q\le j$ y los $L_j$ falsos imponen $q\ge j$. Solo quedan las fronteras entre esas cotas. Cada una requiere a lo sumo un control de corte. El número de comparaciones de dominancia es lineal en la cantidad de letras, aunque $B$ y $A$ tengan cualquier cantidad de parejas.

**Condición suficiente más simple para un lado.** Para cada pareja $[xy]$ de $B$, con $x<y$ y $U$ el prefijo que la precede, sea $k=|U|+1$. Basta que se cumpla al menos una de las dos condiciones
$$ U\cup\{x\}\preceq V_k, \qquad V_{k+1}\preceq U\cup\{y,b\}. $$
Una expresión con prefijo inexistente es falsa. Esta condición equivale a poder partir todas las parejas de $B$ conservando la transición a $A$. En cada nuevo corte $k$ basta probar la letra menor para (i) y la mayor para (ii). De nuevo se elige de manera independiente. La Proposición 5 da entonces la construcción, pues en su prueba solo se usa que la lista de letras sueltas tiene transición a $A$. Para la transición de $b$ a $z$ basta conservar los prefijos originales de $B$. No se exige una pila con la palabra de $b$ cambiada.

El antecedente de la apertura independiente para pesos concretos está en [Replicar pilas, §4](REPLICAR_PILAS.md) y [Teorema de conos, §2](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md). El §4 de la revisión da un ejemplo de siete puntos donde la condición simple falla y el criterio exacto acepta. La construcción estudiada solo considera las disposiciones de $Z$ que se obtienen partiendo $B$ y formando la pareja indicada. El ejemplo de §1 permite cualquier disposición en $Z$.

## 3. Controles

El [programa](control_g1_parejas.py) comprueba las transiciones de los ejemplos y recorre todas las inserciones posibles en el de nueve puntos. Compara el criterio por fronteras con la enumeración de orientaciones y posiciones. El [registro](control_g1_parejas.log) separa los dos tipos de dominancia. Los argumentos de los §§1 y 2 son a mano.

El revisor pidió explicitar el grado de $z$ y observó que $q=j-1$ ya usa solo los servidores con $z$. Los dos cambios están incorporados. En el informe de revisión, OBSTRUCCION y CRITERIO identifican los borradores de los §§1 y 2.
