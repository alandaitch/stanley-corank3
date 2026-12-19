# Revisión de Cuatro centros con dos pesos libres y sin condiciones de componentes

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para [Cuatro sin componentes](CUATRO_SIN_COMPONENTES.md). Revisión en papel, sin consulta de programas ni registros de autor. Interpreto que los cuatro puntos se agregan en una simplificación de rango tres y que al comparar listas se admiten los cortes extremos de masa cero y total. Estos dos convenios conviene hacerlos explícitos. No hallé una objeción matemática bajo las hipótesis indicadas.

### Antecedentes y ejes

[Cuatro centros ponderados, §§1–4](CUATRO_CENTROS_PONDERADOS.md) ya permite preparar dos escaleras y añadir cuatro centros, pero allí ambas listas iniciales terminan en la parte del mismo máximo y las dos ventanas son positivas. Su §4.1 libera las componentes bajo otras condiciones, con la cota general $2(B-l)$ para los cuatro pesos en la especialización perfecta. El ejemplo de su §5 objeta prescribir ambos extremos en una lista y no contradice esta construcción. [Tres emparejamientos](TRES_EMPAREJAMIENTOS.md) y [Tres centros independientes](../../continuacion-ponderada/local/TRES_CENTROS_UNIVERSAL.md) admiten pesos arbitrarios para tres centros por proyecciones simultáneas. La nueva demostración usa dos orientaciones y no requiere una tercera proyección.

En el convenio de la nota, $E$ en $(u,v)$ usa el prefijo en $u$ y el complemento en $v$. En [la raíz, §§2–6](../../RESULTADO.md) corresponde leer los dos ejes como $(v,u)$. Por ello, para pasar de una lista de masa $L$ a otra de masa $L+r$ en el mismo plano, basta llevar cada prefijo $t$ a uno $t'$ con $0\le t'-t\le r$. Las dos anchuras crecen débilmente. Esta comparación funciona sin invertir su signo por cambiar las letras que nombran los ejes.

### Núcleo y extremos

Como $|Q|\ge3$, en cada emparejamiento hay al menos dos partes y el primer borrado existe. Se abre la primera parte de $N$ empezando con $q$, aun si su compañero es $p$. La omisión de $p$ en la secuencia de borrados no cambia su pertenencia a las filas mientras se retiran las otras letras. En el orden abierto de $M$ la parte de $p$ es última. Si contiene a $q$, queda solo $p$ tras el primer borrado. En otro caso la letra menor de esa pareja puede ir primero porque $p$ alcanza $B$, incluyendo el empate. Si $p$ es suelto tampoco falta ninguna condición.

Al retirar $q$ de $M$ cada frontera se comprueba recuperando el prefijo original o sumando $w_q$. Una pareja anterior partida deja pendiente su letra menor. En una posterior se retrocede desde la frontera recuperada por el peso de la menor, no mayor que $w_q$. En la parte de $q$ queda a lo sumo una letra. Si $t$ es un prefijo propio de la fila, $0<t\le t+w_q<D$, así que ninguno de estos testigos requiere un rectángulo degenerado. El mismo razonamiento de un borrado, ya sin parejas, anida todas las escaleras siguientes en la primera. La proyección en $(z,y)$ queda cubierta.

Hasta una fila de masa borrada acumulada $s$ se tiene $x<s$. La última letra superviviente del orden de la fila es $p$, luego $z<D-s-B$. En el prefijo de $N$ terminado en el pivote actual la única letra que pudo saltarse es $p$. Si no se saltó, se completa la parte por una masa a lo sumo $B$. Si se saltó, el prefijo tiene masa $s+B$ y se usa su frontera o se quita el propio pivote, de peso a lo sumo $B$, para volver al principio de la pareja. Esto da un corte en $[s,s+B]$. La última fila todavía deja dos letras incluyendo $p$, así que $s+B<D$. Vale incluso cuando $|Q|=3$ y solo hay una fila. La proyección en $(x,z)$ no requiere que $p$ esté al final de $N$.

### Componentes, empates y asignación

Cada vértice tiene grado a lo sumo dos y dos aristas incidentes llevan colores distintos. En un camino con número impar de vértices las aristas extremas son de distintos colores si hay aristas. Una letra nula cierra el ciclo, admitiendo las dos aristas de colores distintos entre el aislado y su auxiliar. En un camino de orden par falta el mismo color en ambos extremos. Se agregan dos letras nulas y la arista del otro color entre ellas. Esto incluye el camino de solo dos vértices. No se crean emparejamientos entre letras reales. La paridad alternante se conserva y los ciclos originales no requieren auxiliares.

La letra máxima de **su lado** elegida para $v_{2h}$ se puede fijar antes del recorrido. Su vecino por $F'$ fija $v_1$ y la arista de $F$ desde allí fija la orientación. Los dos prefijos tras $j$ partes difieren por reemplazar $v_{2j}$ por $v_{2h}$, sin cambio para $j=h$. Como ambos vértices pertenecen a un mismo lado, el exceso está entre cero y la amplitud de ese lado. El extremo solo necesita ser máximo local en esa clase. Un empate da adelanto cero. Concatenar componentes no acumula errores. En los ciclos perfectos no hay auxiliares, por lo que la cota vale $B-l$, incluso si es cero.

Se suprimen los auxiliares conservando los valores de todos los prefijos, incluidos cero y total. Una parte compuesta solo por auxiliares duplica una frontera y se puede omitir. Este detalle importa si el último camino tiene dos vértices y la arista real es de $F'$. Un prefijo propio de $F$ puede recibir como testigo el total de $F'$. Al invertir las dos listas las masas se sustituyen por sus complementos y el signo del exceso se invierte. El testigo extremo pasa a cero. En las inserciones ambos extremos quedan cubiertos, como se verifica abajo.

Para cada dupla, una pareja real cruza los dos lados de su componente. Si pertenece a otra componente tiene las dos letras fuera de $C_I$. De ahí que su mínimo esté acotado por $b_I$. El conjunto de letras reales fuera de $C_I$ no es vacío, pues si $p$ tiene vecino real ya hay uno y en el caso aislado están todas las demás letras. Eligiendo como $N$ la dupla de mayor $b_I$ se consigue $q\ne p$ de peso al menos el mínimo de toda pareja de $M$. En su lado todos los reales se encuentran fuera de $C_N$, de modo que $q$ es máximo allí y se lo puede poner primero por inversión. Los empates de $b_I$, los de máximos, los emparejamientos vacíos y la posibilidad de que todos los puntos no aislados estén en una sola componente no afectan esta asignación. Cambiar los nombres de las duplas no intercambia sus centros inicial y final.

### Los cuatro pasos

Los dos primeros centros tienen espesor en $x$ y listas $M,(M',a)$ en $(z,y)$. El núcleo entra por la primera proyección y el paso siguiente usa la ventana positiva de longitud $a$. Un testigo de masa $D$ de $M'$ resulta propio en $(M',a)$ porque $a>0$.

En la proyección siguiente sobre $(x,z)$, la franja $x<a'$ tiene $z<D+a$ y cabe bajo el corte $a'$ de $(a',a,N)$. Para $a'\le x<a'+a$ la cota es $z<D$, cubierta por el corte $a'+a$. Para $x\ge a'+a$ basta trasladar por $a'+a$ en $x$ los rectángulos de $E(N)$ que contenían la proyección del núcleo. Esto justifica la primera inserción en $y$.

La última lista es $(a',a,b,N')$. Los dos cortes iniciales se conservan. A partir de ellos la diferencia es $b+t'-t$ con $-b\le t'-t\le0$. Si el testigo local es cero se usa el corte global $a'+a+b$, propio. Se cubre toda la escalera de la pared anterior y por tanto la proyección completa. Ninguna otra condición de peso recae sobre $a',b'$. Las listas representan las contracciones correspondientes porque no hay rectas no ordinarias por dos centros. La raíz, Teorema 1′, da en cada paso ideal de orden, pureza y serie. El argumento funciona para dos centros iniciales de peso suficiente elegidos en dos duplas distintas y prueba ambas cotas del enunciado.
