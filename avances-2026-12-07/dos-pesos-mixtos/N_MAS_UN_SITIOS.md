# Un sitio más que puntos de la base

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Una coloración con $n+1$ colores

Tomemos las hipótesis de [Sitios unitarios](SITIOS_UNITARIOS.md), en adelante SU. En un matroide simple de rango tres hay $n\ge1$ puntos de una base $Q$ de peso común $w$ y un conjunto no vacío de centros. Ninguna recta contiene tres centros y toda recta mixta de al menos tres puntos es una terna. En $Q$ se permiten rectas arbitrarias. Los pesos son enteros positivos. Se ordenan los centros por peso no decreciente salvo el último, de peso libre. Los demás pesan al menos $w$. En cada fila $a$, los centros anteriores emparejados con una letra de $Q$ son los de $F_a$. Las parejas ordinarias de la fila están formadas por dos letras de $Q$.

**Teorema.** Si se puede asignar cada centro a uno de $n+1$ sitios de manera que los de cada $F_a$ ocupen sitios distintos, el vector $h$ del dual de la expansión es una O-sucesión pura. No se pide condición adicional sobre los pesos de los centros de un mismo sitio.

Por tanto basta una coloración con $n+1$ colores del grafo que une a los centros que concurren en algún $F_a$. Esto incluye el caso de [Una clase adicional en el primer sitio](SITIO_DOBLE.md) sin pedir que los pesos de la clase retirada coincidan.

**Prueba.** En unidades de $w$, usamos los sitios de SU con exceso inicial **uno** y exceso final **cero**. En cada fila hay un sitio sin adherencia, pues $|F_a|\le n$. Omitimos la unidad del primero de ellos. Los sitios anteriores tienen estado $11$ y su única unidad va adherida. El omitido tiene estado $10$. A partir de ahí seguimos SU, agrupando los primeros $2p$ sitios libres restantes de dos en dos si hay $p$ parejas ordinarias. Escribimos cada pareja completa en el primero de sus dos sitios. Quedan exactamente $n-|F_a|$ unidades disponibles para parejas ordinarias y sueltas.

Con indicadores $L,R$ en sus bordes, cada sitio aporta $1+R-L$ unidades. La suma es $n+1-1=n$. En lectura directa, antes de un sitio hay tantas unidades como sitios anteriores **menos uno más $L$**. Al invertir, usamos $(1-R,1-L)$ y hay tantas unidades como sitios ahora anteriores menos $R$, es decir, menos uno más el nuevo indicador izquierdo. Así las dos lecturas tienen una constante común a ambas filas, y el sitio empieza en $C+L$ y termina en $C+S+1+R$ como en SU, §4, con $S$ la masa de sus centros.

Todos los inventarios y reglas locales son los de SU, §§2–4. La constante restada no cambia las zonas abiertas de los bloques ni los avances entre filas. Las comparaciones se hacen sobre las palabras completas, también en sitios extremos o vacíos. Se conserva la entrada de SU, §5, pues la primera fila aún contiene exactamente $n$ unidades en bloques de una o dos. Las ventanas y la cuenta por rayos reales prueban el teorema. $\square$

## 2. Variante con más sitios y condición por fila

Se pueden intercalar entre los $n+1$ sitios anteriores otros de capacidad nominal cero. Los originales tienen capacidad nominal uno. La siguiente condición se ha obtenido también en la revisión de la cuestión del sitio doble.

Fijamos sitios ordenados y una asignación de centros con a lo sumo una adherencia por sitio en cada fila. Para cada fila buscamos indicadores de cero o uno en las fronteras, con inicio uno y final cero. El sitio de capacidad nominal $c$ debe aportar $c+R-L$ unidades y los inventarios deben cumplir lo siguiente.

- Con $c=1$ se usan exactamente los tipos de SU. Los estados $00,11$ dan una unidad adherida o suelta, $01$ una pareja ordinaria y $10$ ninguna unidad.
- Con $c=0$ se admiten $00,11$ sin unidades y $01$ con una unidad adherida o suelta.
- Cada adherencia exigida se realiza en su sitio y el total de parejas ordinarias es el pedido en la fila.

**Proposición.** Si existe esta elección en cada fila, se obtiene la misma conclusión. Se verifica la condición recorriendo los sitios y conservando como datos el último indicador y la cantidad de parejas ordinarias ya colocadas.

**Prueba.** La cuenta en los dos sentidos de lectura es la anterior sustituyendo el número de sitios anteriores por la suma de sus capacidades nominales. Los sitios de capacidad uno reciben exactamente la prueba de SU. Para un sitio de capacidad cero los estados sin unidades no exigen regla alguna. En $01$ con mixta, leemos desde el lado en que el centro nuevo no precede al sitio y ponemos la mixta primera en esa lectura. El estado sigue siendo $01$ al invertir. Como el indicador izquierdo nuevo es cero, la zona abierta empieza en $C$ y mide a lo sumo uno. El comienzo viejo está en $C$ o $C+1$, y dos cortes viejos distintos distan al menos uno, por lo que se evita toda la zona. Una unidad suelta no prohíbe cortes. Estos sitios no necesitan preparación para la comparación siguiente. Las condiciones que usa SU sobre el resto de la palabra se conservan. La suma de unidades sigue siendo $n$. $\square$

[Revisión independiente](REVISION_N_MAS_UN_SITIOS.md).
