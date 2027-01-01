# Revisión de Todos los tipos, Anclas y Extremos sin cota inferior

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Veredicto.** Revisé a mano los tres argumentos. No leí programas de los autores. No hallé una objeción matemática pendiente. Comprobé la versión que fija una cota común $V$ de excursiones, cuenta $L$ turnos marcados y toma $T=2L+2$ como cota de filas excluidas. Las precisiones sobre esos números y sobre la preparación de las piezas permanentes cubren también el caso sin excursiones reales.

## 1. Inventarios y variantes

Cada par entre un centro real de $A$ y una letra inferior se usa a lo sumo una vez. Si su terna tiene dos puntos en $A$, el compañero de $A$ cuenta en el perfil del centro aun cuando se inserte después. Por eso la suma de la columna $p_i$ es $2P_i$. La suma de $p_0$ vale $a(a-1)-2\sum_iP_i=2S$. Los pares de $A$ no consumidos en esos $P_i$ incluyen los $3F$ pares internos distintos exigidos. Es lícito que sobre alguno.

El promedio por paridades conserva las ecuaciones aun para parejas de dos letras del mismo color. Para la diferencia $X-Y$ basta trabajar dentro de su ortante. Si un sumando mínimo está apoyado donde también lo está otro, su producto escalar con el resto es positivo. La transferencia que disminuye los cuadrados deja cada entrada entre los valores de $X$ e $Y$. No presupone la realizabilidad geométrica de los perfiles. En una coordenada no pueden contribuir dos sumandos. Así la cota de las diferencias resulta uniforme en todos los segundos miembros de las ecuaciones. Si $\Delta$ las acota, $\sum l_i\ge n-r\Delta$. Incluso después del reparto en cuartetos cuando $J=0$, quedan al menos $l_J/6$ puestos de reserva. La suma residual $d$ está acotada en ambos casos.

Al eliminar las piezas comunes, el inventario inferior de la pieza variable es el mismo para todos los perfiles. Entre las letras de $A$ incluye $d$ móviles y $d$ tardías. Son dos conjuntos disjuntos. Contando también $g$, el número de letras de $A$ de todas las piezas es
$$
\sum c_i+(b-d)+2d+1=a.
$$
En las filas centrales, $\sum_{i>0,\ i\ne J}u_i\le d$. Si $J$ es real hay $d$ letras inferiores de puestos tardíos disponibles. Pertenecen a la pieza variable y sus propias $A$ siguen ausentes. Las móviles sobrantes pueden usar esas letras sin tocar las parejas inferiores ni duplicar letras. Al volver al perfil extremo se deshace este uso antes de toda llegada tardía. Si $J=0$, las móviles sobrantes quedan sueltas. Con $d=0$ sigue siendo posible cambiar las parejas inferiores residuales.

Para $i>0$ distinto de $J$, la paridad de $c_i$ hace entero $E_i/2=P_i-ac_i/2$. Si $X$ filas extremas estuvieron fijadas, gastaron a lo sumo $Xd_i^H$. Con $X+\lfloor h/4\rfloor\le h/2$ se pierde a lo sumo la mitad de $E_i$ al excluir esas filas y las reservadas. Esto vale también con $d_i^H=0$, aunque la oferta de $i$ recaiga por entero en perfiles raros. La suma de intervalos enteros que empiezan en cero no tiene huecos. El límite por fila para todos los colores juntos ya está en $\sum u_i\le d$. Así se pueden elegir los pagos por separado. Los pagos de las filas extremas dependen solo de su número por extremo y del orden inicial de las móviles.

## 2. Paquetes y transiciones

En el cuadro homogéneo de inventarios se necesita una cantidad por tipo de pieza y etapa. Las piezas completas no tienen tamaño cero. La posible pieza variable única y la letra $g$ de cada etapa se cuentan una vez. Al descomponer el cuadro cada una queda entera en algún paquete. No se están descomponiendo por separado los emparejamientos de variantes distintas. Precisamente por eso la misma operación local puede cambiar toda la variante.

Hay $\Omega_r(a)$ paquetes candidatos para cada clase por la cota de tamaño y la abundancia de los puestos no tardíos. Retirar los paquetes excepcionales y los ya elegidos para un número fijo de grupos no afecta esta conclusión. Cada grupo usa a lo sumo $r$ paquetes, por lo que $k$ se fija antes de elegir la cantidad de grupos. Cuando $J$ es real, también quedan $\Omega_r(a)$ piezas dobles centrales fuera de los grupos, suficientes para elegir las $d+1$ del ajuste y reservar por separado los puestos de las incorporaciones centrales. El tamaño de los otros colores puede ser arbitrariamente mayor.

En un camino alternado, el servidor de un corte dentro de una pareja está a distancia de una letra. En un ciclo de $2s$ letras, la diferencia del corte $j$ tras la rotación es el peso de la letra $2j+1$ menos el de la primera, mínima. Queda en $[0,w]$, incluso con empates. La vuelta usa exactamente los mismos cortes en sentido opuesto. Si se completan piezas entre ambas transiciones, al volver esas piezas ya están presentes a ambos lados del paso. En el empalme de clases, $g$ es suelta provisional. Su componente es un camino, quizá trivial. Ubicar $g$ al final y retirarla de la fila vieja deja el último corte servido por el total nuevo a distancia $w$. Después de ese paquete se usa la reflexión. No hay condición de que el emparejamiento viejo tenga alguna otra suelta.

El cambio de orden de dos bloques de masas $u,v\le2w$ tiene al menos una orientación posible. Si ambos superan $w$ difieren en menos de $w$. Si $v\le w$ sirve la derecha y si $u\le w$ sirve la izquierda. Por tanto alternar las orientaciones da tiempo para una transposición por paquete cada dos pasos. El límite $2k^2$ alcanza. Durante esos pasos se trabaja en los paquetes sin las anclas extraídas. En el primer y el último tramo, una llegada que completa una pareja prolonga una suelta. Una nueva suelta puede insertarse en un borde de bloque. Esto funciona aun cuando las disposiciones prescritas por los empalmes separen piezas que más tarde se reunirán.

## 3. Anclas

Al extraer una suelta $x$ a la izquierda, los cortes internos del tramo atravesado se desplazan en $x\le w$. El corte antes de la suelta puede usar el total del tramo. Al activarla en su sitio la masa cambia de $x$ a $U=x+w$. Todo el interior de la palabra a su derecha se desplaza en $w$. Las otras anclas quedan quietas o desplazadas en $w$. El orden de activación deja la suelta auxiliar en la posición requerida.

Revisé el transporte de $U,x$ a través de $v$. Para $v\ge U$ se trasladan los dos cortes en $v-U\in[0,w]$ y se permutan $x,U$. Para $v\le w$ las dos permutaciones que adelantan $v$ usan el total de cada par. Para $w<v<U$ son posibles los cruces de $x$ con $v$ en ambos sentidos. En el cambio
$$
(U,v,x)\longrightarrow(x,v,U)
$$
el primer corte usa $x+v$ y el segundo usa el total. Las diferencias son $v-w$ y $x$. Esto comprueba el caso en que permutar directamente $U,v$ podría fallar. Los extremos $v=w$ y $v=U$ ya están en los otros dos casos. Cuando $x=w$, solo cambian las desigualdades que pasan a ser igualdades.

Para colocar los bloques de derecha a izquierda, la auxiliar puede volver sobre todo lo ya atravesado en un paso. La primera marca está en el primer grupo de su lado y basta la preparación dentro de ese grupo. Al final, para adelantar un bloque de $G$ de masa al menos $U$, se cruza únicamente con masas en $(w,U]$. La diferencia queda entre cero y $w$. Los demás bloques de $G$ pesan a lo sumo $w$. La mezcla estable restituye el prefijo aun con listas vacías o lugares marcados contiguos. La cuenta $C+4CN+C+N+N^2$ cabe en $10(N+1)^2$, aparte de la activación final. La extracción requiere a lo sumo $N$ pasos. En la otra zona se reflejan las listas. Las últimas activaciones se pueden separar, manteniendo quieta la zona opuesta. Los bloques de reserva que sí viajan como anclas se conservan emparejados. Las piezas dobles del ajuste están fuera de estas zonas.

## 4. Calendario y ofertas

Calculé los recuentos independientemente. Sea $I=2(d+1)$ cuando $J$ es real e $I=0$ cuando es ficticio. Sean $e,f$ las cantidades fijadas para extracción y transporte, respectivamente, con sus pausas y con las dos activaciones finales incluidas en $f$ cuando correspondan. Se puede sobredimensionar ambas cantidades antes de conocer las variantes positivas. El prefijo extremo ocupa $1+d+I+e+D$ filas. El sufijo extremo ocupa $1+D+f+d$. La suma es $X$. Las $I$ llegadas preceden a la extracción y son turnos marcados.

Hay tres preparaciones de $D$ pasos fuera de las excursiones. Los dos cambios entre extremo y centro son derechos. Cada excursión, aun vacía, añade una ida derecha, una vuelta izquierda y $D$ pasos alternados. Por eso se precisan $(V+3)D/2+V$ puestos izquierdos y dos más a la derecha, aparte de la última activación de cada lado. La cota común $V$ permite fijar las mismas zonas para todas las clases. Con $v$ excursiones reales hacen falta
$$
1+v(D+1)+(V-v)(D+2)+D
$$
filas centrales $H_0$ antes de las repeticiones libres. El primer término es la llegada al centro. Una excursión real de multiplicidad uno ya cuenta su ida como la única fila de esa variante. La vuelta cuenta en $H_0$. En una excursión vacía las dos cuentan en $H_0$. Hay espacio por la reserva de $\lfloor h/4\rfloor$ filas.

En total se marcan
$$
2d+I+e+f+(V+3)D+2V+2=X+V(D+2)+D=L
$$
turnos. De ellos $2d$ son para las móviles y las tardías. Los demás se toman de la reserva no tardía. Al agrupar turnos positivos estrictamente menores que $a/2$ de dos en dos consecutivos con sus complementos, quedan fuera a lo sumo tres turnos. Se pierden a lo sumo cuatro por marca. En los cuartetos intactos caben los $n-b-d$ puestos ordinarios cuando $b+d\ge3+4L$. Tras elegir los cuartetos ficticios todavía se puede usar un único par de un cuarteto restante si la paridad lo exige. Los turnos sobrantes son $b+d-L$, exactamente los puestos no tardíos de reserva sin marcar. Estas asignaciones se hacen antes de ejecutar la pila.

En los tramos libres hay un orden común de letras restringido a las presentes. Puede prepararse antes de la primera ida incluso cuando $v=0$. Las anclas extraídas permanecen aparte. Las parejas de los cuartetos y las de las piezas centrales $J,A,A,J$ son entre letras consecutivas. Solo se cambian en filas entre dos pasos libres. En ambas transiciones contiguas vale el orden maestro, incluso si otra activación cambia en la fila vecina. Hay a lo sumo $2L+2$ filas excluidas. Esto evita exigir una vuelta por caminos o una permutación de bloques sobre un emparejamiento modificado.

Cada cuarteto proporciona dos parejas disjuntas desde los turnos $j+1$ y $a-j$. Sus capacidades son $a-j-1$ y $j$. La pérdida conjunta es a lo sumo $2T$. Para $J=0$, la oferta menos $S/3$ es al menos $a l_0/24-O_r(a)$. Es positiva porque $l_0$ es abundante. Para $J$ real, la oferta alcanza $\lceil ac_0/6\rceil$ en cuanto $a\ge3+6T$, por integridad de la oferta. Con $c_0=0$ no se exige ninguna activación allí.

El residuo $S'$ es entero y $2S'=\sum d_0^R\le ad$. Si $d_0^H=0$, se tiene $E=0$ aun cuando $S'$ sea pequeño. En caso contrario $E\le Xd_0^H\le S'/3$ para $h\ge6X$. Los turnos complementarios de los cuartetos sustraen exactamente $ac_0/2$ ocasiones de pago mixto. En todas las demás ocasiones, salvo las $E$ excepciones, cada $A$ mantiene un pago mixto por defecto. Esto incluye las llegadas de transporte y las anclas. Al descontar los colores ya pagados queda $P_J+S'-E$. Como $F'\le S'/3$, caben $F'$ sustituciones por $AA$ y $S'-E-2F'$ aperturas simples. Se ocupan $S'-E-F'\le ad/2$ ocasiones distintas. Las $(d+1)(a-T)$ disponibles en piezas centrales ya completas bastan. Esto cubre $S=0$, $S'=0$, $d=0$ y la saturación $3F=S$. En particular la pérdida por excluir filas extremas nunca se carga a una cantidad residual que podría ser nula.

## 5. Extremos sin cota inferior

Al omitir la primera etapa del cuadro, las etapas restantes siguen contando las letras de ese color. No se requieren reservas en la primera. Si existe el punto adicional $f$, su emparejamiento aporta una sola etapa de inventarios acotados por pieza y ninguna reserva. Las ternas de $f$ se ignoran al calcular los perfiles anteriores. El peso de $f$ solo afecta al espesor de su losa. La ventana para llegar a esa fila es la de la clase precedente.

Con base inicial de rango tres, la dilatación de D′ da $\lfloor z/b_1\rfloor+\lfloor y/b_1\rfloor\le m_1-3$. El intervalo entero del argumento tiene al menos dos elementos consecutivos. Como los saltos de la primera fila siguiente son de una o dos unidades, contiene un corte interior. En rango inferior la base vacía no exige cortes. Si $r=1$ y existe $f$, esta misma verificación sirve para su fila. Si falta también $f$, basta la base. La inclusión de la proyección da cierre y pureza por la misma inducción de losas.

Para comprobar la serie incluso en rango bajo, se puede clasificar por último punto de soporte al añadir los genéricos. Un soporte que contiene el genérico nuevo genera exactamente cuando toca al menos dos puntos anteriores distintos. Las dos letras distintas bastan aun si la restricción anterior es colineal. Su contribución es el factor del centro por la escalera de sueltas. Si hay menos de dos puntos anteriores, ambas contribuciones son cero. Los soportes anteriores que generan se trasladan por el espesor. Al reponer las ternas exteriores se quita exactamente el producto de los tres factores por terna. Las rectas largas están íntegramente en la base y ya se habían contado allí.

## 6. Alcance

La prueba sigue siendo virtual. La concentración de los perfiles no respeta en general las identidades reales de los puntos. El argumento paga las multiplicidades por tipos, que bastan para la serie. No deduce dominancia de las contracciones geométricas. La abundancia se usa tanto para las preparaciones como para los ajustes exactos. El corolario elimina esa exigencia solo en la base y permite un punto adicional. No se obtiene una cota uniforme para pesos todos distintos ni para rectas largas que salgan de la base.
