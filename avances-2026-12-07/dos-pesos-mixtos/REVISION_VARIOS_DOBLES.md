# Revisión de Dos adherencias en varios sitios y número cromático mayor que la base

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

## Ronda 1. Hipótesis e indicadores

Dictamen favorable para [Varios dobles](VARIOS_DOBLES.md). Revisión en papel, sin consultar programas ni registros del autor. Verifiqué la transición de sitios no dobles con las reglas de [Sitios unitarios](SITIOS_UNITARIOS.md).

Se entiende $n\ge1$ como en la referencia. Los antiguos centros son las únicas letras de centro de cada fila. Por el orden de pesos nunca aparece como letra el último centro de peso libre. Los pesos normalizados de todas las letras individuales de una comparación están entre uno y el peso entrante $W$. Las parejas pesan al menos dos. La realización de las unidades es legítima porque las aristas de un mismo centro usan puntos distintos de $Q$, las parejas ordinarias son disjuntas también de esos puntos y todos los puntos de $Q$ pesan lo mismo.

Cada doble obliga a pasar de cero a uno. Hasta el siguiente doble o hasta el final es obligatorio un sitio vacío para volver a cero. Un sitio simple no cambia el indicador y cada pareja ordinaria necesita un cambio adicional en ambos sentidos. De ahí las dos desigualdades en (1). En el tramo inicial se usan pares de vacíos en su orden, y tras cada doble se consume el primer vacío y luego se usan pares de vacíos. Las posiciones sobrantes conservan el indicador. Esto cubre $q=0$, los tramos iniciales sin vacíos y cualquier cantidad de parejas ordinarias hasta el cupo indicado. La suma telescópica da $n$ unidades. En particular dos dobles sin vacío interpuesto quedan excluidos por la hipótesis.

Si en un sitio a lo sumo dos centros son activos alguna vez y en el destino el sitio es doble, cada activo anterior pertenece al par de destino. Su peso alcanza al menor de los dos. La misma conclusión de (2) vale si el doble incluye un mínimo de todo el sitio. Cuando no había activos previos en ese sitio, la condición es vacía.

## Ronda 2. Preparaciones y zonas de un doble

Invertir las palabras intercambia las reglas de $00,11$ y conserva $01,10$. En un sitio viejo doble, ambas parejas de los extremos miden al menos dos. En la llegada a un sitio no doble el argumento de Sitios unitarios para el antiguo $01$ solo usa la aptitud del primer bloque cuando el centro se agrega fuera y la dicotomía de masas de los bloques. Son ciertas también para un antiguo doble. El máximo individual junto al extremo final, si hace falta, deja intactas ambas parejas. Con dos parejas y un solo individual la posición requerida es única y sirve desde cualquier lado.

En un sitio de una unidad suelta y al menos dos centros se pueden poner los dos más pesados en el extremo opuesto a la unidad y junto a ella. Si hay una mixta, el mayor individual pesa al menos $M_2$. Una mixta de masa menor que $M_2$ se puede poner en el extremo apto, porque en su propia llegada la ventana alcanzaba a todos los centros presentes y esa mixta no tenía zona prohibida. Si se deja la mixta en el extremo contrario y no llega al peso máximo, el propio máximo individual del otro extremo pesa más de dos y es apto. Esto respeta simultáneamente la inducción de Sitios unitarios y la preparación para dobles. En $10$ se admiten los dos máximos en extremos opuestos y en $01$ ordinario el individual máximo frente a la pareja.

Para un nuevo doble su pareja inicial empieza en $C$ en el sentido elegido. Hay un corte antiguo en $C$ o $C+1$ y la separación mínima descarta todo corte en la zona abierta, de longitud a lo sumo uno. Para la pareja final se elige el menor peso activo $b$. El extremo nuevo es $A'=C+S+e+2$ y el viejo $A=C+S+1+R$. Pasando de $t$ a $u=A-t$ se obtiene
$$
 A'-(b+1)<t<A'-W,
$$
es decir, exactamente $W-1+R-e<u<b+R-e$. Si $e=W$ este intervalo se contiene en $(-1,0)$ o $(0,1)$, o es vacío. El uso de distancias negativas cubre los cortes exteriores al sitio. Si $e=0$ ambos activos nuevos ya estaban presentes y $b\le M_2$.

- Con $R=0$ el último bloque antiguo en la lectura elegida mide al menos $M_2$, tanto en $10$ como en $00$. En $00$ esto incluye la posibilidad de una mixta en ese extremo, por la regla sobre las mixtas demasiado pequeñas. La zona $(W-1,b)$ queda libre.
- Con $R=1$ la zona es $(W,b+1)$. Una unidad final va precedida de un bloque de masa al menos $M_2$. Para un centro individual final se tiene masa entre $M_2$ y $W$ y toda distancia positiva adicional suma al menos uno. En particular el antiguo $01$ ordinario tiene su pareja al principio en la lectura exigida, ya que el centro se agrega fuera.
- Para una mixta final de centro $x$ con $w_x\ge b$ la primera distancia positiva alcanza el extremo superior. Con $w_x<b$, por (2) se tiene $w_x+1\le W$. En un antiguo doble uno al menos de los dos activos nuevos era individual y por ello el mayor individual antiguo pesa al menos $b$. Es el que se deja junto a la última pareja. En un antiguo $11$ con mixta final ambos activos nuevos eran individuales. Se puede mantener el mayor en el extremo opuesto y poner al segundo mayor junto a la mixta final, incluso con exactamente tres centros en ese sitio. Así el segundo incremento evita toda la zona. No se invoca un segundo individual cuando no existe.

Solo la posición extrema relevante de cada pareja interviene en su propia zona. Ordenar los individuales dentro del tramo intermedio no altera esas zonas. Las elecciones que requieren conocer el paso siguiente usan el lugar del centro que va a entrar y los pesos de los activos, fijados de antemano. No hay dependencia circular. El argumento permite empates, $W=1$ y pesos normalizados fraccionarios. La entrada y el pegado se conservan como en la referencia.

## Ronda 3. Ejemplo de crecimiento cuadrático

En el ejemplo con $q$ primo y $n=2q-1$, cada sitio usado corresponde a un valor $v$ y los últimos $q-1$ quedan sin futuros activos. En las filas de pares hay un solo doble y dispone de vacío posterior. Al pasar de un par de valores $y,y'$ al siguiente se pasa del último sitio del cuerpo al primero, que es distinto incluso para $q=2$. Así el sitio doble no tenía activos en la fila previa, y no hay dobles en las filas afines. No se necesitan parejas ordinarias.

Cada centro inicial tiene $q-1$ incidencias en las filas de pares y $q$ en las afines. El grado es $2q-1$ y los centros posteriores tienen grado dos o $q$. La regularización bipartita por aristas adicionales con multiplicidad es válida al igualar las cardinalidades y los déficits totales. Los sucesivos emparejamientos perfectos por Hall dan las marcas de las aristas originales sin repetir un par. Al completar las ternas con rectas ordinarias se conserva el rango tres. Los centros iniciales de sitios diferentes concurren en la fila de la única función afín que toma los dos valores prescritos, y dos del mismo sitio concurren en su fila de par. Los otros centros son aislados en el grafo de conflictos. Resulta número cromático $q^2=(n+1)^2/4$. Se puede respetar el orden con pesos enteros distintos y razones arbitrariamente próximas a uno haciendo crecer $w$ para cada tamaño. La cota por grado $n(n-1)$ vale por las a lo sumo $n$ incidencias de cada centro. No encontré objeciones.
