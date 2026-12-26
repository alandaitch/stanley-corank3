# Continuación del 19 de diciembre

Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

No hay prueba general. Siguen vigentes el [relevo anterior](CONTINUAR_18.md) y la [concordancia](CONCORDANCIA_NOV_DIC.md), salvo los cambios que siguen. Las revisiones son de otras instancias de IA. Para cada avance consultar la nota, el registro y el informe de revisión enlazados.

**Relevo del 20 de diciembre.** Leé primero el [relevo del 20](CONTINUAR_20.md): ningún sistema de 10 puntos es malo mínimo en el modelo de un lado.

**Lectura rápida.** Para el criterio local más amplio de esta etapa, ver [Un solo predecesor](PREDECESOR_UNICO.md). Para las otras líneas de investigación, ver [Por dónde continuar](#por-dónde-continuar) al final.

## Pesos con base libre

[Base libre](BASE_LIBRE.md) responde al intento 5 del relevo anterior para rectas de hasta tres puntos. Prueba a mano. Se puede quitar la cota sobre la base y admitir comparaciones no estrictas entre sumas de igual cantidad de letras. El test central del §1 pide una sola comparación por índice. La elección del paso doble cambia en $a_g=2a_r$. Ver el ejemplo del §3 antes de intentar la regla antigua.

Para seguir, buscá qué comparaciones del test central pueden omitirse cuando solo dos parejas exceden la ventana. La obstrucción del Fano obliga a cambiar de último punto en parte de los pesos. El [control](control_base_libre.py) se ejecuta con Python 3 desde esta carpeta. No usa catálogos.

## Entregas

Seguí las [reglas del proyecto](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Conservá la rama de trabajo. Mantené el tope de doce del Teorema 4 y no inicies el recorrido completo de ternas de diez puntos sin autorización de Alan. Separá pruebas a mano, cómputos y ejemplos. Pedí revisión independiente antes de publicar teoremas. Controlá el consumo según la orden vigente de Alan.

## El lema local de dos pasos es falso

[Dos palabras sin parejas](DOS_SUELTAS.md) da una obstrucción a mano de 18 puntos, sin cómputo para ese tamaño. Falla aun con la letra intermedia aislada. Descarta también imponer que la palabra intermedia agrupe cada pareja futura en lugares consecutivos. Dos palabras consecutivas sin parejas sí permiten unir cualquier disposición anterior con cualquier disposición posterior. Para una sola, la pila D y los pesos concretos en orden creciente ya daban la libertad necesaria. Para D2 hay que poder cambiar la disposición anterior. El [control](control_dos_sueltas.py) revisa solo las construcciones positivas.

## C7 y los sistemas de siete puntos

[Fano y orden puro](FANO_CORTES.md) resuelve C7. El criterio incluye empates y masas que distan de ser casi iguales. Cubre también las tres filas sin la terna que termina en 3. El [control](control_fano_cortes.py) y la revisión clasifican todos los sistemas de hasta siete puntos para todo peso positivo ordenado. Al agregar una letra liviana hay que estudiar de nuevo las ventanas. El prefijo de siete puntos y los siete más pesados son restricciones distintas.

## Ocho puntos

[Clasificación de ocho](OCHO_CORTES.md). Los 97 sistemas sin pila de dominancia bilateral se separan en dos familias de 15 y 67 casos universales para pesos numéricos. Los 30 casos se tratan a mano a partir de Fano y cortes. El [control](control_ocho_cortes.py) lee todos los sistemas y verifica la equivalencia en z3. El revisor repitió la prueba con otra arquitectura. La cima puede no ser llena en los pesos concretos ya con ocho puntos. En el modelo de un lado sigue abierta la pregunta de paridad.

## Un obstáculo para órdenes prescritos

[Fano con aislados](FANO_AISLADOS.md) decide las seis filas con cualquier cantidad de aislados al principio. Hace falta considerar diferencias de sumas de subconjuntos. El problema de existencia de pila en orden puro es NP-completo con pesos binarios incluso sobre el plano de Fano con aislados y pesos distintos. Esto deja intactas las vías con orden libre. En esta familia conviene usar la Proposición F de PEGADOS_Y_DOMINANCIA y anteponer los aislados. El resultado no da un contraejemplo a Stanley.

## G1 con parejas

[G1 con parejas](G1_PAREJAS.md) impide generalizar literalmente la Proposición 5. Con una sola pareja en la palabra de $b$ ya puede hacer falta cambiar la disposición posterior. El criterio exacto de la nota decide la construcción por apertura con una cantidad lineal de comparaciones. Falta decidir si siempre se puede conservar el pasado hasta $b$. El [control](control_g1_parejas.py) trata las 3600 posibilidades del ejemplo, la reparación y dos muestras del criterio.

## Ampliación y restricción

[Ampliación real](AMPLIACION_REAL.md) da una pila en un eje sin conocer los pesos, tras agregar a lo sumo una cantidad cúbica de puntos. El §5 baja a cuadrática para ternas. Es una ampliación geométrica con copias de igual peso, distinta de la ampliación previa por tablero firmado. El orden impuesto no baja en general. La suma de los pesos agregados impide usar el Lema H′. El primer borrador ignoraba las ternas inducidas entre las copias. El §3 prueba cómo iniciar la pila.

## Inserciones simultáneas

[Hilos simultáneos](HILOS_SIMULTANEOS.md) permite agregar un punto de grado uno por cada par libre admitido por **una misma pila**, en cualquier rango anterior al segundo extremo. El par 34 del ejemplo del §6 del puente ya estaba ocupado. El nuevo ejemplo con par libre de ocho puntos descarta las dos puntas y muestra el uso de un hilo interior. Queda por estudiar qué pares libres admite alguna pila y cómo tratar los puntos que entran después de ambos extremos.

## Saturaciones sin margen

[Paquetes](PAQUETES.md) resuelve para cada cantidad fija de clases suficientemente grandes todos los tipos de ternas salvo $AAi$ con $i<A$. Incluye $Aij$ con $i\le j<A$ y $AAA$, con cualquier mezcla de saturaciones, sin requisitos sobre el orden en que aparecen. Prueba a mano y dos revisiones. El promedio por paridades y el lema de Dickson reducen la reordenación a una cantidad acotada de pasos. Para incorporar $AAi$ hay que poder emparejar una letra entrante desde el momento de su llegada, incluso en los cambios de perfil. Tampoco se ha eliminado la hipótesis de multiplicidad.

## Menos copias

[Diseños transversales](TD_AMPLIACION.md) mejora la cota general de la ampliación a $n(n-1)\sqrt n$. Al permitir intersecciones entre las rectas de la restricción auxiliar se debe probar el arranque. Las piezas de diseño transversal producen al salir las listas abiertas necesarias. La cota cuadrática general queda pendiente.

## Todos los tipos de ternas, sin margen

[Todos los tipos](TODOS_LOS_TIPOS.md) incorpora también $AAi$ simultáneamente, en todo sistema de ternas con una cantidad fija de clases suficientemente grandes. Es un teorema por pilas virtuales, a mano. [Anclas](ANCLAS.md) permite pagar una pareja incluso en una llegada usada para reordenar. El [corolario](EXTREMOS_TIPOS.md) libera por completo el tamaño de la primera clase, acepta rectas largas internas allí y un punto adicional de cualquier peso al final. [Tres revisiones](TODOS_LOS_TIPOS.md#11-corolario-controles-y-revisión) y un control de operaciones locales. El umbral depende de la cantidad de clases. Queda estudiar clases intermedias pequeñas y rectas largas fuera de la primera clase.

## Capas para la ampliación

[Copias compartidas por capas](AMPLIACION_NUEVE_CUARTOS.md) da cota cuadrática para cualquier longitud máxima fija. Para longitud arbitraria el §8 da $O(n^{9/4}/\sqrt{\log n})$. La prueba de [hasta cuatro puntos](CUATRO_AMPLIACION.md) tiene una constante explícita menor. Estas cotas mantienen el orden prescrito y un certificado anterior a la elección de los pesos en la ampliación. No descienden a la restricción.

## Tres parejas sin exigir siempre las dos puntas

[Paso doble](TRES_PAREJAS_DESPLAZADAS.md) amplía la condición de pesos de TRES_PAREJAS. La pareja mayor puede quedar en el interior si se anticipa su transición siguiente. El §6 da pesos donde ese desplazamiento es necesario. Sigue abierta la condición más débil de pedir solo $z+t\le b$ en todos los índices.

## Recorrido directo de G1

El [registro de nueve puntos](control_g1_nueve.log) confirma la respuesta afirmativa de G1 con pila de un lado en 25 726 932 pares de sistema y punto de grado uno. El [programa](control_g1_nueve.py) genera los sistemas sin catálogos. El dato de diez puntos del [puente, §6](DOMINANCIA_DE_UN_LADO.md) conserva su excepción para sistemas malos mínimos. No se amplió el recorrido a diez puntos.

## Las dos primeras clases

[Dos primeras](DOS_PRIMERAS.md) deja libres los dos primeros tamaños para todas las ternas bajo un nuevo umbral en las clases a partir de la tercera. Con tres clases alcanza que la de mayor peso sea grande. La [revisión, §5](REVISION_DOS_PRIMERAS.md) da fórmulas sin tabla para entregar la segunda clase a un emparejamiento arbitrario de la primera fila de la tercera. Para liberar más clases hace falta controlar a la vez los pagos de la clase que se libera y el emparejamiento de salida hacia la que sigue.

## Tres pesos y una terna con el máximo repetido

[Una terna](UNA_AAT.md) admite cualquier tamaño de la clase superior si a lo sumo una terna tiene exactamente dos puntos allí. Esto cubre la clase superior de dos puntos con todos los tipos. [Dos arriba](DOS_ARRIBA.md) trata también ese caso directamente y su [revisión, ronda 2](REVISION_DOS_ARRIBA.md) enseña a dejar juntas las dos sueltas impares en la frontera. En la prueba generalizada se reservó una última fila con cupo suficiente. Para varias ternas hay que programar en qué filas se concretan las parejas con una letra superior.

## Tablas para tres pesos

[Reducción a tablas](TRES_PESOS_TABLA.md). Para cada tamaño superior $a$ basta una familia de condiciones en inventarios reducidos de hasta $2a+2$ letras por color inferior. La [revisión, §7](REVISION_TRES_PESOS_TABLA.md) resuelve las entradas de la tabla con a lo sumo un pago mixto de letra superior bajo la cota de pares internos. Quedan otras entradas, que pueden pedir más que los datos de matroides reales. No se calculó un umbral útil para la búsqueda.

## Perfiles de tres clases

[Perfiles](PERFILES_TRES.md) acota a mano las diferencias de los perfiles completos de TT por recorridos alternados. Tras quitar los mínimos, el residuo por cada color inferior es a lo sumo cinco y el superior a lo sumo cuatro. Con desempate y un cálculo reproducido por otra IA, la suma de los tres residuos es a lo sumo diez y aparecen hasta nueve perfiles distintos. Se quitan todos los mínimos antes de devolver puestos para paridades y llegadas. No basta para cerrar el problema de las ventanas.

## Todas las ternas con promedio entero de mixtas

[Mixtas constantes](MIXTAS_CONSTANTES.md) evita toda cota de tamaño si $Z=\#ABC=as$ con $s$ entero y caben las parejas puras inferiores sobre las letras restantes a ese promedio. El reparto de $Z$ no tiene que ser uniforme en el matroide. Se aceptan todos los tipos con dos puntos superiores en cualquier cantidad. La [frontera](FRONTERA_TRIPLES.md) resuelve el problema de recuperar parejas en los colores de tamaño residual impar. El siguiente paso es hacer variable la cantidad de mixtas sin perder los pagos de los extremos del intervalo.

## Un pago por fila superior

[Un pago por fila](UN_PAGO_POR_FILA.md) cubre $\#AAB+\#AAC\le a-1$ sin imponer condiciones sobre $\#ABC$, si $\#AAA=0$ o si $a\ge22$. [Doce calendarios](DOCE_CALENDARIOS.md) reduce el umbral de la segunda rama a doce. La primera rama es a mano. La segunda usa un cálculo finito en calendarios abstractos, reproducido por el revisor con un programa independiente. Las transiciones se hacen desde cualquier orden anterior de bloques que tenga los cupos previstos.

## Dos tramos

[Dos lados](DOS_LADOS.md) permite preparar una o dos parejas mixtas con una pareja pura a cada lado, para residuos inferiores pares donde estén disponibles. [Dos tramos](DOS_TRAMOS.md) da el lema numérico con un extremo de cada tramo disponible solo en las filas finales. Faltan justificar los pasos de apertura para aplicarlo a frecuencias de ternas distintas de las ya cubiertas. Los dos resultados tienen pruebas a mano y revisión independiente.

## Pagos finales

[Dos tramos finales](DOS_TRAMOS_FINALES.md) y [Seis finales](SEIS_FINALES.md) refuerzan el calendario de dos tramos. Puede exigirse la misma fila de pago en ambos lados. Se precisa el límite con dos demandas máximas. [Cinco finales](CINCO_FINALES.md) usa un auxiliar para dos demandas altas. Son lemas para un reparto de llegadas. Las revisiones están enlazadas al final de cada nota. El control independiente de siete capacidades o más comprueba 304 520 tuplas numéricas.

## Dos residuos nulos

[Dos ceros](DOS_CEROS.md) trata $D=0,1,2,4$ para $R_B=R_C=0$ al liberar mixtas. En dos capacidades se compensan los pagos intercambiando miembros de pares permanentes contiguos. [Cinco rondas de revisión](REVISION_DOS_CEROS.md), con correcciones en dos bordes.

## Tres pesos con las dos clases inferiores de igual paridad

[Paridad inferior](PARIDAD_INFERIOR.md) trata todos los tipos con $b\equiv c\bmod 2$ y $D=a-1-2\sum_i\lfloor P_i/a\rfloor\ge5$. La división de $Z$ no necesita ser exacta. Con una mixta inicial se recuperan parejas al correr un cobro de un permanente al extremo del tramo. Con dos, la única conversión directa delicada se resuelve exigiendo un pago o eligiendo el permanente que recibe la llegada. [Revisión 1](REVISION_PARIDAD_INFERIOR.md), [revisión 2](REVISION_PARIDAD_INFERIOR_B.md).

[Tres capacidades y dos demandas grandes](TRES_CEROS.md) cubre $D=3$, $d\ge m\ge n\ge a/2$. Entra en particular el caso de dos residuos inferiores nulos con esas demandas. [Revisión](REVISION_TRES_CEROS.md).

**Cierre de igual paridad.** [Resultado conjunto](TRES_PESOS_IGUAL_PARIDAD.md). [Cuatro capacidades](CUATRO_CAPACIDADES.md) quita la restricción en $D$ usando [Tres ceros](TRES_CEROS.md) para una de las franjas. Incluye la corrección de $m=h$ en §4 y la entrada directa cuando $a=1$. [Primera revisión](REVISION_CUATRO_CAPACIDADES.md) y [segunda revisión](REVISION_CUATRO_CAPACIDADES_B.md).

## Paridades distintas

[Entrada desigual](ENTRADA_DESIGUAL.md) permite pedir la suelta de un color junto a una o dos mixtas y una pareja del otro lado. Una variante da tres letras consecutivas. [Revisión](REVISION_ENTRADA_DESIGUAL.md) y control de los 297 cortes. Se usa que una posible pérdida de un cierre inferior queda cubierta por $Z>0$.

[Triple desigual](TRIPLE_DESIGUAL.md) refuerza la entrada de paridades distintas. Al permitir más órdenes en la última palabra de la clase intermedia se pueden exigir simultáneamente los dos contactos de la suelta impar. [Revisión](REVISION_TRIPLE_DESIGUAL.md).

[Sin permanentes](DESIGUAL_SIN_PERMANENTES.md) trata $P_B,P_C<a$ con $a\ge13$ y paridades inferiores distintas. La [revisión](REVISION_DESIGUAL_SIN_PERMANENTES.md) incluye una variante desde diez. Se equilibran las mixtas en tres niveles y se cobran los pagos sin coste en niveles opuestos según el color. El auxiliar de capacidad uno permite que las dos demandas sean máximas.

[Desigual doce](DESIGUAL_DOCE.md) completa $P_B,P_C<a$ sin restricciones de tamaño ni paridad. Las 38 806 tuplas de clase superior de 3 a 12 se tratan por dos programas independientes y dos casos a mano. Los números cuentan calendarios aritméticos, sin recorrer sistemas de ternas. [Revisión](REVISION_DESIGUAL_DOCE.md).

[Una permanente en el lado impar](PERMANENTE_IMPAR.md) da el caso $q_J>0$, $s\ge2$, $R_T\ge2$, $R_J\ge1$. También cubre $\Delta=2a-1$ con $q_J>0$ incluso para $R_J=-1$, usando una sola mixta adicional en la primera fila. [Revisión independiente](REVISION_PERMANENTE_IMPAR.md).

[El lado par sin plazas libres](IMPAR_PERMANENTE_T_CERO.md) cubre $q_J>0,R_J\ge1,R_T=0$ con $s\ge2$ y $\Delta\le2a-2$. [Una mixta](UNA_MIXTA_J.md) cubre $0<Z\le a$ cuando el color con suelta tiene permanentes y el otro no. Cada nota incluye sus revisiones. No hay restricción en $D$.

[Residuo negativo](RESIDUO_NEGATIVO.md) trata $R_J=-1$ y $\Delta\le2a-2$, incluso para $R_T=0$. La llegada de capacidad baja usa una letra liberada. Se admite que esa letra aparezca en la fila intermedia anterior a la liberación completa. [Revisión 1](REVISION_RESIDUO_NEGATIVO.md), [revisión 2](REVISION_RESIDUO_NEGATIVO_B.md).

## Resultado conjunto para tres pesos

**[Tres pesos y todos los tipos de ternas](TRES_PESOS_TODAS_LAS_TERNAS.md)**. Se admiten hasta tres pesos, sin cotas de tamaño, con todas las rectas de cuatro o más puntos en la clase de peso mínimo. En paridades distintas, elegir $r=\lceil Z/a\rceil$. Si el color con $b_i-r$ par tiene $P_i\ge a$, se usa $s=r+1$ invirtiendo las paridades. En caso contrario sirve $s=r$. [Revisión del armado](REVISION_TRES_PESOS_TODAS_LAS_TERNAS.md) y [segunda revisión](REVISION_TRES_PESOS_TODAS_LAS_TERNAS_B.md) con una tercera comprobación independiente de los calendarios finitos. Quedan abiertos los pesos arbitrariamente numerosos y las rectas largas mezcladas.

[Dos repartos a mano](DESIGUAL_A_MANO.md) sustituyen la enumeración de calendarios. El caso desigual sin permanentes se reduce a una cota cuadrática y ocho pares pequeños, además del tratamiento separado de tamaño tres. [Revisión en tres rondas](REVISION_DESIGUAL_A_MANO.md). Así todo el [teorema de tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md) cuenta con una prueba a mano. El cálculo independiente se conserva como comprobación.

## Hacia cuatro o más pesos

[Dos puntos de pesos propios sobre dos colores](DOS_SOBRE_DOS.md). Sobre $B,C$ con $\beta\ge\gamma$ se añaden $a,f$ de pesos $\alpha\ge\beta,\varphi>0$. Se admiten todas las ternas y las rectas largas en $C$. El lema de tres palabras usa una tabla de 48 casillas y otra de 40 con una repetición interior. En la última fila se marca una $B$ y se la cambia a peso $\alpha$. [Revisión](REVISION_DOS_SOBRE_DOS.md).

[Una sucesión de puntos con pesos propios sobre dos colores](EXTERIORES_PESOS.md). Si cada terna contiene a lo sumo un punto superior, se permiten tantos como se quiera, en cualquier orden, con el último peso libre. El resto pesa al menos $\beta$. Una misma entrada sirve a todos los perfiles y el lado de inserción sigue el cambio del número de mixtas. [Revisión](REVISION_EXTERIORES_PESOS.md).

[Tres pesos y un punto final](PARES_Y_PUNTO_FINAL.md) y [entrada sin cota de BBC](PARES_Y_PUNTO_FINAL_SIN_COTA.md) para $a\ge2$, $b,c,s$ pares, $Z=as$, $P_i=aq_i$ y cantidades pares de parejas mixtas de cada tipo en la fila de $f$. Se comparan dos emparejamientos mediante caminos de a lo sumo tres aristas. [Revisión de los caminos](REVISION_PARES_Y_PUNTO_FINAL.md) y [de la entrada](REVISION_PARES_Y_PUNTO_FINAL_SIN_COTA.md).

[Ternas arbitrarias por el punto final](PARES_Y_PUNTO_FINAL_PARIDADES.md) permite todas las parejas en la última fila, incluidas las mixtas impares. Se mantienen $a\ge2$, $b,c,s$ pares, $Z=as$, $P_i=aq_i$. [Revisión independiente](REVISION_PARES_Y_PUNTO_FINAL_PARIDADES.md).

[Rectas internas entre los centros](A_INTERNA.md). Si las rectas que cruzan la base son ternas con un solo centro, se admiten grupos internos colineales de pesos propios o con geometría arbitraria de peso común. Se alternan grupos por los extremos de sus frecuencias de ternas arcoíris. [Revisión](REVISION_A_INTERNA.md).

[Tres puntos de pesos propios sobre dos colores](TRES_SOBRE_DOS.md). Pesos $\delta\ge\alpha\ge\beta\ge\gamma$ y uno libre. Sin restricciones en las ternas, rectas de cuatro puntos o más solo en $C$. La reducción usa marcas interiores simultáneas para reponer varias palabras binarias. Dos programas verifican 143 054 listas, con 3448 excepciones colineales tratadas a mano y 583 segundos intentos. [Primera revisión](REVISION_TRES_SOBRE_DOS.md) y [segunda revisión](REVISION_TRES_SOBRE_DOS_B.md), con recuento independiente.

[Repeticiones de mixtas](RESERVA_POR_VALLES.md). Para $h$ centros y su última fila de base, con holgura de inventario en un color, basta una pareja por valle en las demandas reducidas. Queda una tabla de núcleos de a lo sumo $\max(h-1,1)+3$ letras por color. La reserva es óptima en el peor caso para prefijos autónomos. [Revisión](REVISION_RESERVA_POR_VALLES.md).

[Decisión con filas fijas](FILAS_FIJAS.md) y [extensión](FILAS_FIJAS_LARGAS.md). Para un número fijo de centros y colores, sin rectas con tres ordinarios, los perfiles realizables y los que tienen pila de dominancia con base primero son efectivamente semilineales. La prueba lee todas las filas en paralelo. [Revisión del caso de ternas](REVISION_FILAS_FIJAS.md) y [de rectas largas](REVISION_FILAS_FIJAS_LARGAS.md).

[Un punto de peso libre antes de los grupos de centros](F_ANTES.md). Base $Q=C\cup\{f\}$ de geometría arbitraria, con $C$ de peso constante, más grupos de centros de peso al menos el de $C$. Toda recta no trivial que toca ambos es terna con solo un centro. A mano si por $f$ hay a lo sumo ternas, y por Pared de H en el resto. [Revisión](REVISION_F_ANTES.md).

[Emparejamientos de centros exteriores](MATCHING_EXTERIORES.md). Con la base de Exteriores y pesos propios superiores se permiten parejas disjuntas de centros que forman terna con un punto de la base. Admite un centro aislado final de peso libre. Dos programas verifican 149 terminales y 767 transiciones. [Revisión independiente](REVISION_MATCHING_EXTERIORES.md).

[Reposiciones en marcas arbitrarias](MARCAS_CON_RESERVA.md). Se corrigen los avances en los cortes con una reserva de hasta $N-1$ mixtas y $N-1$ parejas puras en $N$ filas, independientemente de las repeticiones. Con avances iguales se pueden usar a lo sumo $N-2$ puras y ninguna mixta de reserva para $N\ge2$. [Revisión](REVISION_MARCAS_CON_RESERVA.md).

[Bosques de estrellas de centros](ESTRELLAS.md). Una marca común para todas las aristas sobre dos pesos, sin cota de grado. Se permiten aislados con una suelta de ese color. La fila de máxima cantidad de mixtas conecta dos familias de comparaciones opuestas. [Revisión con segundo control](REVISION_ESTRELLAS.md), 130 casos de entrada.

[Tres bandas](TRES_BANDAS.md). En el plano afín de nueve puntos, tres bandas arbitrariamente estrechas y separadas impiden seguir su orden, aun permutando cada banda. Para $n$ copias a distintas escalas, toda pila exige quitar al menos $\lceil n/2\rceil$ puntos del orden para volver a ordenar por bandas. [La cota es exacta](COTA_BANDAS.md) en la unión disjunta. Ambas pruebas a mano. [Revisión inferior](REVISION_TRES_BANDAS.md) y [superior](REVISION_COTA_BANDAS.md).

[Ternas de dos superiores](SITIOS_SUPERIORES.md). Sin ternas de tres superiores se acepta el grafo arbitrario de parejas superiores con letras de base, bajo desigualdades de capacidad de los dos colores. Incluye sitios de un solo color y activación tardía. [Revisión independiente](REVISION_SITIOS_SUPERIORES.md).

[Caminos con ambos colores](CAMINOS_RANURAS.md). Las aristas entre centros cambian libremente de marca si no hay ternas $aBC$, o con alguna de dos condiciones de capacidad. [Revisión independiente](REVISION_CAMINOS_RANURAS.md).

[Inserción por dos ejes](INSERCION_DOS_EJES.md). Dos condiciones por rayo sobre el ideal anterior, con puntos y rectas de tamaños arbitrarios. La nueva lista de maximales sale directamente. Un ideal en siete puntos admite el criterio aunque fallen las tres proyecciones axiales y toda pila real con el mismo punto final. La elección del ideal importa ya con seis puntos. [Revisión y control directo](REVISION_INSERCION_DOS_EJES.md).

[Activación por la derecha](ACTIVACION_SIN_SALVEDAD.md). Ya se elimina la salvedad de Sitios superiores, §6. No cambian la capacidad ni la entrada. [Revisión y 204 transiciones](REVISION_ACTIVACION_SIN_SALVEDAD.md).

[Dos rayos iniciales](FAMILIA_DOS_EJES.md). En un haz con dos rayos de masa máxima mayor que el doble del peso máximo fuera del vértice se separan los dos ejes de las tres proyecciones de la misma pila y de toda pila real con el vértice final. Admite una cola con geometría arbitraria si cumple las dos condiciones de §3. [Revisión y corrección de la cara](REVISION_FAMILIA_DOS_EJES.md).

[Estrellas con aislados arbitrarios](AISLADOS_ESTRELLAS.md). Se retira la hipótesis de reserva en todo aislado. Se conserva una sola marca en las aristas. [Revisión independiente](REVISION_AISLADOS_ESTRELLAS.md) con 788 comparaciones del prefijo, 51 del sufijo y 18 entradas explícitas.

[Pegado por dos proyecciones](DOS_CARAS_ARBOL.md) de certificados con núcleo común de rango arbitrario. En particular se pueden encadenar bolsas de cuatro a siete puntos consecutivas por pares, con todas las ternas interiores, [incluido Fano](CARAS_FANO.md), pesos arbitrarios y bolsas no consecutivas disjuntas. [Revisión del pegado](REVISION_DOS_CARAS_ARBOL.md) y [de Fano](REVISION_CARAS_FANO.md), cada una con control independiente en C++17.

[Dos ejes en el plano afín de nueve puntos](AG_DOS_EJES.md). Un cono abierto de pesos de la restricción admite inserción del punto 4 por dos ejes aunque fallen las tres escaleras de proyección de esa pila y todas las pilas reales con último punto 4. El peso del 4 es libre. [Revisión a mano](REVISION_AG_DOS_EJES.md).

[Estrellas con las dos marcas](DOS_MARCAS.md). Si las clases son pares e iguales se puede cambiar la marca de una estrella a otra. Pesos propios de los centros y aislados arbitrarios. [Revisión y 98 comparaciones](REVISION_DOS_MARCAS.md).

[Bolsas de tamaño arbitrario](BOLSAS_SIN_COTA.md). Dos pesos por bolsa, o tres con hipótesis de masa en los pares de unión. Rectas largas en la clase menor. El criterio de retención de §3 también admite una pila en cualquier orden con pesos propios bajo las cotas indicadas. [Revisión](REVISION_BOLSAS_SIN_COTA.md).

[Hasta nueve con último punto fijado](GIRO_NUEVE.md). En sistemas de ternas se resuelve por dominancia en un solo eje con cualquier último punto hasta ocho. De los 21 286 940 sistemas rotulados de nueve, 84 fallan para el punto 8 en el eje original y admiten el último paso por otra proyección. Ordenamos los otros puntos por peso a efectos del rótulo y el peso del punto 8 es libre. [Revisión independiente](REVISION_GIRO_NUEVE.md).

[Orden de rayos en el plano afín de nueve puntos](AG_ORDENES.md). Con un cambio de eje y cualquier último punto, se puede poner al final el rayo del punto más pesado de la restricción, penúltimo el del más pesado exterior a ese rayo y los demás en cualquier orden. Con orden libre de los rayos se puede empezar la inserción por el más pesado. [Revisión y 2520 testigos](REVISION_AG_ORDENES.md).

[Estrellas de ambas marcas con tamaños pares](MARCAS_PARES.md). Ya pueden ser distintos los tamaños. Se conserva una sola marca en cada componente. [Revisión de las comparaciones](REVISION_MARCAS_PARES.md).

[Clase pesada impar mayor](DESFASE_B.md) y [menor](DESFASE_B_MENOR.md). Con ambas marcas en componentes distintas alcanza ahora que la clase ligera tenga tamaño par. [Revisión de la primera rama](REVISION_DESFASE_B.md) y [de la segunda](REVISION_DESFASE_B_MENOR.md) con control común de 198 comparaciones.

[Hasta nueve con rectas arbitrarias y último punto fijado](GIRO_LARGAS.md). Entre los 28 879 413 sistemas rotulados con rectas largas de nueve puntos, en 36 hacen falta dos ramas en el método. Basta comparar el cuarto peso de la restricción con la suma de los dos menores. [Revisión independiente](REVISION_GIRO_LARGAS.md).

[Obstrucción al giro por máximos](MAXIMO_RAYOS.md). Diez puntos, incluso cambiando los primeros dos rayos. Se puede reparar intercambiando los rayos segundo y tercero. La obstrucción por dominancia persiste al agregar puntos más ligeros. [Revisión](REVISION_MAXIMO_RAYOS.md).

[Árboles con intersecciones en pares](ARBOLES_PARES.md). [Sin máximo privado](ARBOLES_SIN_PRIVADO.md) con $m$ mínimo global, $\sigma$ la mayor masa de las intersecciones y máximo de cada bolsa entre $\sigma-m$ y $2m$. A lo sumo tres pesos en cada bolsa y rectas largas entre mínimos locales. [Giro hasta nueve por bolsa](ARBOLES_GIRO.md) con pesos próximos y un punto privado de peso acotado. [Revisión](REVISION_ARBOLES.md).

[Clase liviana impar mayor](DESFASE_C_MAYOR.md) y [menor](DESFASE_C_MENOR.md) con clase pesada par. Ya se puede variar la marca de una estrella a otra si al menos una clase de la base tiene tamaño par. [Primera revisión](REVISION_DESFASE_C_MAYOR.md) y [segunda](REVISION_DESFASE_C_MENOR.md).

[Cuatro centros sin condición de componentes](CUATRO_SIN_COMPONENTES.md). Base uniforme ponderada, toda terna con un centro y dos puntos de la base. Basta que dos centros alcancen el máximo de la base. Si los cuatro emparejamientos son perfectos basta la amplitud. [Revisión](REVISION_CUATRO_SIN_COMPONENTES.md).

[Un orden del giro no se puede decidir solo por los rayos](SEIS_RAYOS.md). Seis sistemas con los mismos cinco rayos y orden de pesos excluyen las 120 permutaciones por dominancia. Un séptimo excluye también la libertad de los primeros dos rayos. [Revisión](REVISION_SEIS_RAYOS.md).

[Dos grupos de centros con caminos y ciclos](DOS_GRUPOS_DE_CICLOS.md). Se extiende el lema de dos proyecciones a tantos centros como se quiera con una terna por cada pareja de un emparejamiento por centro. En cada grupo el grado conjunto sobre el uniforme es a lo sumo dos y un centro puede quedar debajo del peso máximo de la base. [Revisión](REVISION_DOS_GRUPOS_DE_CICLOS.md).

[Ambos tamaños impares](MARCAS_IMPARES.md). Se completa la prueba sin condiciones de paridad para una marca por estrella. [Orugas en tamaños impares](ORUGAS_IMPARES.md) amplía el resultado a caminos con marcas arbitrarias y hojas laterales con la marca de salida del progenitor. [Primera revisión](REVISION_MARCAS_IMPARES.md) y [segunda](REVISION_ORUGAS_IMPARES.md).

[Sustitución de la geometría de los centros después de un giro](CENTROS_SOBRE_DOS_EJES.md). La sección justo antes del traslado de los centros es una sola escalera. Se admite toda geometría de cuatro centros, y con hasta nueve por cómputo o tres pesos a mano se extienden las reglas de dos grupos y de la base de dos colores. Las ternas mixtas usan un solo centro. [Revisión](REVISION_CENTROS_SOBRE_DOS_EJES.md).

[Máximos sin cota](ARBOLES_MAXIMO_LIBRE.md) en la raíz, en enlaces por las dos letras más ligeras y en [BC con máximo único](BC_COMPLETO.md). Cada bolsa hija mantiene una letra alta fuera del par y se conserva la cota sobre la masa de las intersecciones. [Revisión del pegado](REVISION_ARBOLES_MAXIMO_LIBRE.md) y [del caso saturado](REVISION_BC_COMPLETO.md).

[Orugas con tamaños pares](ORUGAS_PARES.md). Se cubre el caso de tamaños iguales y el de tamaños desiguales sin saturación en los vértices no aislados. [Revisión](REVISION_ORUGAS_PARES.md).

[Caminos BC](CAMINOS_BC.md) y [CB](CAMINOS_CB.md) con marcas arbitrarias cuando la clase más numerosa tiene tamaño impar y la menor par. [Revisión BC](REVISION_CAMINOS_BC.md) y [revisión CB](REVISION_CAMINOS_CB.md).

[Aristas en la sección](ARISTAS_EN_LA_SECCION.md). Bajo una condición de proyección para la base se admiten emparejamientos con hasta ocho centros arbitrarios y caminos en un uniforme con marcas de peso no creciente, con cotas de pesos de centros. [Revisión](REVISION_ARISTAS_EN_LA_SECCION.md).

[Giros para el enlace BB](BB_GIROS.md) para bolsas de tres pesos y máximo único. Se admite este enlace para tres o más letras de peso intermedio, y también para dos salvo si hay una terna entre ambas y el máximo y ninguna terna BCC. [Revisión](REVISION_BB_GIROS.md).

Orugas de marca saliente constante por vértice para tamaños pares sin restricciones de saturación, con [exceso de la clase liviana](ORUGAS_PARES_C.md) o [de la pesada](ORUGAS_PARES_B.md). [Revisión](REVISION_ORUGAS_DESIGUALES.md).

[Intervalos de centros](INTERVALOS_SECCION.md) con pasos de un grupo a otro. Con aristas disjuntas se admiten dos pesos sin separación por intervalos y largas en el mínimo. [Obstrucción de grado](OBSTRUCCION_SECCION.md) a las esquinas de la sección con cinco centros. [Revisión](REVISION_INTERVALOS_SECCION.md).

[Orugas con mínimo impar y máximo par](ORUGAS_MINIMO_IMPAR.md). Con los resultados por paridad de esta fecha se cubren **todos los caminos** con dos pesos en la base y marcas arbitrarias. Se mantienen el umbral de peso de centros y la exclusión de ternas entre tres centros. [Revisión](REVISION_ORUGAS_MINIMO_IMPAR.md).

[Bosques ponderados](BOSQUES_PONDERADOS.md). Centros sin ternas internas sobre un uniforme de pesos arbitrarios. Un camino a distancia máxima dos de todos los vértices por árbol o una raíz de pesos crecientes por árbol. Se pide cota por las masas de los bloques inferiores. [Revisión](REVISION_BOSQUES_PONDERADOS.md).

[Árboles con rectas compartidas](ARBOLES_RECTAS.md). Se permiten intersecciones de distintos tamaños y rango dos, hasta tres pesos en cada bolsa, con condiciones de masa y de colinealidad mínima. [Revisión](REVISION_ARBOLES_RECTAS.md).

[Aristas de pesos propios por discrepancia](MARCAS_POR_DISCREPANCIA.md). Si la base tiene n puntos de peso común w y ninguna recta contiene tres centros, se admiten todas las ternas mixtas simultáneamente. Basta peso de orden w por raíz de n log n salvo en el último centro. [Revisión](REVISION_MARCAS_POR_DISCREPANCIA.md).

[Sitios compartidos](SITIOS_COMPARTIDOS.md). Con holgura proporcional en el número de aristas entrantes por fila se obtiene un umbral logarítmico. Si el grafo de conflictos admite n colores basta el doble del peso común de la base. [Revisión](REVISION_SITIOS_COMPARTIDOS.md).

[Paquetes móviles](PAQUETES_MOVILES.md) para bosques de pesos propios. En ausencia de ternas de un centro basta una cota en las hojas anteriores a los retornos. Con ternas de un centro se consideran las componentes de las parejas de base. [Obstrucción de registros](OBSTRUCCION_REGISTROS.md) y [revisión de ambas notas](REVISION_PAQUETES_MOVILES.md).

En [árboles con ternas compartidas](ARBOLES_RECTAS.md) basta localmente la terna mínima o el máximo único, con las mismas cotas de masas. [Giros mixtos](RECTAS_MIXTAS.md), [enlace BBB](RECTAS_BBB.md) y [revisión](REVISION_RECTAS_MIXTAS.md).

[Orugas BC](ORUGAS_BC.md) y [CB](ORUGAS_CB.md). Con el tamaño mayor impar y el menor par se incluyen muchos casos de hojas de marca saliente común por vértice. Hay condiciones sobre saturados. [Revisión BC](REVISION_ORUGAS_BC.md) y [CB](REVISION_ORUGAS_CB.md).

[Orugas BC sin excepción](ORUGAS_BC_COMPLETO.md). Con tamaño pesado impar mayor que el liviano par se admiten todas las componentes de la familia. [Revisión, ronda 3](REVISION_ORUGAS_BC.md).

[Orugas CB con pesos separados](ORUGAS_CB_SEPARADAS.md). Todas las componentes de la familia con peso mayor al menos doble del menor. Resta levantar la excepción con pesos más cercanos. [Revisión, ronda 3](REVISION_ORUGAS_CB.md).

[Sitios bicolores](SITIOS_BICOLORES.md). Se colorean los centros de cada lado según los conflictos. Se reserva una letra de cada peso por sitio. Con núcleo pequeño se omiten las paridades y la división por lados. [Revisión](REVISION_SITIOS_BICOLORES.md).

[Bosques por postorden](POSTORDEN_BOSQUES.md). Sin ternas de un solo centro se suprimen todas las condiciones de pesos si la base tiene proyección en la escalera de algún orden individual, en particular si es uniforme. [Revisión](REVISION_POSTORDEN_BOSQUES.md).

[Sitios unitarios](SITIOS_UNITARIOS.md). Bajo la coloración por n sitios basta peso w de los centros salvo el último, incluso con todas las ternas de un centro y dos letras de la base. [Revisión](REVISION_SITIOS_UNITARIOS.md).

[Ciclos por postorden](CICLOS_POSTORDEN.md). En el resultado para bosques sin cotas de peso cada componente también puede ser un ciclo simple. [Revisión](REVISION_CICLOS_POSTORDEN.md).

[Postorden con paquetes](POSTORDEN_PAQUETES.md). Con ternas de un centro se admite una marca por componente de parejas de la base y grupo de hermanos, con cota de redondeo. [Revisión](REVISION_POSTORDEN_PAQUETES.md).

[Un sitio doble](SITIO_DOBLE.md). Se permite retirar un vértice cualquiera o una clase independiente de un solo peso antes de colorear en n sitios. [Revisión y variante de pesos por tramos](REVISION_SITIO_DOBLE.md).

[Un sitio adicional](N_MAS_UN_SITIOS.md). Bastan n+1 colores sin más restricciones. [Varios dobles](VARIOS_DOBLES.md) admite otros repartos con ejemplos de número cromático cuadrático. [Revisión del primero](REVISION_N_MAS_UN_SITIOS.md) y [del segundo](REVISION_VARIOS_DOBLES.md).

[Dos órdenes alternados](DOS_ORDENES_CENTROS.md). Con dispersión de sumas de igual cardinal a lo sumo w se eliminan las restricciones sobre el grafo en centros de peso mínimo suficiente. [Revisión](REVISION_DOS_ORDENES_CENTROS.md).

[Franja de ancho fijo](FRANJA_FIJA_CENTROS.md). Se elimina la dependencia del tamaño de la base en la condición sobre la dispersión. La [revisión](REVISION_FRANJA_FIJA_CENTROS.md) amplía el ancho de w/11 a w/6.

[Dos franjas](FRANJAS_CENTROS.md). Pesos de ambos lados en intervalos de ancho proporcional al peso mínimo dividido por el tamaño de la base. [Revisión](REVISION_FRANJAS_CENTROS.md). [Pocas adherencias](POCAS_ADHERENCIAS.md). Con base monocroma y hasta raíz de n sobre cuatro aristas entrantes basta peso w salvo el último centro. [Revisión](REVISION_POCAS_ADHERENCIAS.md).

[Masa media por centro](MEDIA_POR_CENTRO.md). No hay cota de dispersión en la base. Si K es la mayor masa de grupo de base y Δ la dispersión de los centros salvo el último, alcanza mínimo 28Δ+84K. Se admiten rectas mixtas largas bajo la condición de entrada. [Primera revisión](REVISION_MEDIA_POR_CENTRO.md), [segunda](REVISION_MEDIA_POR_CENTRO_B.md) y [control](rev_media_por_centro.log).

[Franjas sucesivas](FRANJAS_SUCESIVAS.md). Se puede iterar Masa media por centro con pesos arbitrarios dentro de cada intervalo permitido y ternas entre franjas. [Revisión y mejora del extremo terminal](REVISION_FRANJAS_SUCESIVAS.md).

[Mejora para dos franjas](FRANJAS_TRES.md). Se reduce el umbral a tres veces el máximo de la base más la dispersión de sumas. [Revisión](REVISION_FRANJAS_TRES.md). La fórmula (5) anterior se precisó para k positivo.

[Centros recientes](CENTROS_RECIENTES.md). Se permite dispersión ilimitada de los pesos de centros con mínimo cinco veces K, base de masa al menos (r+2)K o cota por fila. [Revisión y variante por máximos](REVISION_CENTROS_RECIENTES.md).

[Dos tramos](ORUGAS_CB_TRAMOS.md) y [eliminación de la última excepción](ORUGAS_CB_COMPLETO.md). Quedan cubiertos todos los tamaños para orugas con marca saliente constante en cada progenitor. [Revisión de los tramos](REVISION_ORUGAS_CB_TRAMOS.md) y [del cierre](REVISION_ORUGAS_CB_COMPLETO.md).

[Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md). Centros en intervalos de ancho E desde los primeros M múltiplos positivos de U. Alcanza U≥100M(4E+12K) por la [revisión](REVISION_MULTIPLOS_APROXIMADOS.md), ronda 3.

[Orugas con marcas libres](ORUGAS_MARCAS_LIBRES.md). Para dos tamaños impares iguales se pueden mezclar las dos marcas entre los hijos de un mismo vértice. [Revisión](REVISION_ORUGAS_MARCAS_LIBRES.md).

[Umbral por número de franjas](NUMERO_DE_FRANJAS.md). Para s pesos distintos de centros, o s intervalos de ancho relativo suficientemente pequeño según s, basta mínimo al menos F(s) por la mayor masa de grupo de la base. Sin proporciones obligatorias ni umbrales de multiplicidad. [Revisión](REVISION_NUMERO_DE_FRANJAS.md).

[Dos auxiliares](DOS_AUXILIARES.md) para tramos con separación aditiva y variación local de masa acotada. [Revisión y corrección del cambio de media](REVISION_DOS_AUXILIARES.md). [Orugas con las dos clases impares y mayoría liviana](ORUGAS_LIBRES_C.md) con todas las marcas permitidas. [Revisión](REVISION_ORUGAS_LIBRES_C.md).

[Balance por color](BALANCE_COLORES.md) con error de orden raíz del número de colores y [revisión](REVISION_BALANCE_COLORES.md). [Dos cotas de masa](TRUNCAR_FRANJAS.md) con factor dos sobre la ordinaria mayor y [revisión](REVISION_TRUNCAR_FRANJAS.md). [Dos tramos activos](CUATRO_AUXILIARES.md) y [revisión](REVISION_CUATRO_AUXILIARES.md).

[Cociente acotado](COCIENTE_ACOTADO.md). Para cualquier R fijo se cubre el intervalo entero de B a RB con umbral sobre B/K que solo depende de R. [Primera revisión](REVISION_COCIENTE_ACOTADO.md) y [segunda](REVISION_COCIENTE_ACOTADO_B.md).

[Orugas de mayoría pesada impar sin saturación exterior](ORUGAS_LIBRES_B.md) y [con saturación y cambios de orientación](ORUGAS_LIBRES_B_CAMBIO.md). [Primera revisión](REVISION_ORUGAS_LIBRES_B.md) y [segunda](REVISION_ORUGAS_LIBRES_B_CAMBIO.md).

**[Umbral absoluto](UMBRAL_ABSOLUTO.md)**. Sin tres centros colineales, con proyección de la base y K máxima masa de grupo de base, basta mínimo CK salvo el último centro. C explícita independiente de todos los datos. Hay [dos](REVISION_UMBRAL_ABSOLUTO.md) [revisiones](REVISION_UMBRAL_ABSOLUTO_B.md) y [control local](rev_umbral_absoluto.log).

[Dos cambios en orugas](ORUGAS_LIBRES_B_DOS.md). En la mayoría pesada impar solo hace falta hipótesis en pares de progenitores especiales consecutivos. [Revisión](REVISION_ORUGAS_LIBRES_B_DOS.md) y [control](control_orugas_libres.log).

[Salida máxima en NF](SALIDA_MAXIMA_NF.md) y [en la rama con auxiliares de CA](SALIDA_MAXIMA_CA.md). Ambos casos dejan en un borde de la última palabra un bloque de masa máxima. [Revisión de NF](REVISION_SALIDA_MAXIMA_NF.md) y [de CA](REVISION_SALIDA_MAXIMA_CA.md).

**[Separación por terna](SEPARACION_POR_TERNA.md)**. Sin base distinguida y con rectas de longitud arbitraria basta Lx≤y para cada terna colineal de pesos x≤y≤z. Se puede dejar para el final cualquier punto de peso máximo y exponer un bloque máximo. [Primera revisión](REVISION_SEPARACION_POR_TERNA.md) y [segunda](REVISION_SEPARACION_POR_TERNA_B.md).

[Orugas con marcas libres](ORUGAS_LIBRES_B_COMPLETO.md). Cubiertos todos los pares de tamaños impares, con reserva libre para cada hijo. [Revisión](REVISION_ORUGAS_LIBRES_B_COMPLETO.md).

[Testigo intermedio](TESTIGO_INTERMEDIO.md) para separar pesos, también con el testigo fuera de la recta. [Revisión](REVISION_TESTIGO_INTERMEDIO.md). [Obstrucción de siete puntos](OBSTRUCCION_SIN_TESTIGO.md) a fijar el máximo final solo con separación de los extremos. [Revisión](REVISION_OBSTRUCCION_SIN_TESTIGO.md).

[Orugas con tamaños pares](ORUGAS_LIBRES_PARES.md). Con ambos tamaños iguales no hay restricción sobre las marcas. Si son desiguales se pide índice menor que el tamaño mínimo en los no aislados. [Revisión](REVISION_ORUGAS_LIBRES_PARES.md).

[Testigos anteriores por peso](DOS_PREDECESORES.md). [Primera revisión](REVISION_DOS_PREDECESORES.md) y [segunda](REVISION_DOS_PREDECESORES_B.md). [Un límite de las dos últimas filas en T3](MAXIMO_T3_DOS_FILAS.md) con [revisión](REVISION_MAXIMO_T3_DOS_FILAS.md).

**[Un solo predecesor](PREDECESOR_UNICO.md)**. También en rectas largas se conserva el primer superior y se deja un bloque máximo expuesto. [Revisión](REVISION_PREDECESOR_UNICO.md).

## Por dónde continuar

1. Para las familias con pesos arbitrarios empezá por [un predecesor](PREDECESOR_UNICO.md), [separación por terna](SEPARACION_POR_TERNA.md) y [umbral absoluto](UMBRAL_ABSOLUTO.md). Las tres pruebas son a mano y la última controla todos los cocientes sin tres centros colineales. Seguí las referencias a los dos lemas de salida máxima, [cociente acotado](COCIENTE_ACOTADO.md) y [balance](BALANCE_COLORES.md). Las constantes siguen siendo muy grandes.
2. Queda abierto prescindir del predecesor en la segunda alternativa. Con rectas de hasta tres puntos basta garantizar en la salida la masa del mayor peso individual. Un máximo final muy separado puede juntar parejas de masas comparables. Con rectas mayores revisá primero la [obstrucción de siete puntos](OBSTRUCCION_SIN_TESTIGO.md). Allí falla exigir el máximo al final en una pila real. Probá cambiando el último centro o mediante [dos ejes](INSERCION_DOS_EJES.md).
3. Para eliminar toda separación en familias con pocos pesos leé [tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md), [tres sobre dos](TRES_SOBRE_DOS.md), [todos los tipos](TODOS_LOS_TIPOS.md) y [dos primeras](DOS_PRIMERAS.md). Para las orugas con marcas libres faltan las paridades distintas y eliminar las hipótesis restantes de saturación cuando ambos tamaños son pares desiguales.

No hay candidata completa de la conjetura. Ningún humano revisó estas notas.

[Control de la salida con un predecesor](control_predecesor.log). Se probaron 8800 listas sintéticas en la última fila del régimen de promedios.

[Primer punto arbitrario y dos parejas pesadas exteriores](F_PRIMERO.md). Para ternas se puede colocar al principio un punto de peso arbitrario y admitir dos parejas pesadas fuera de su bloque cuando su aporte se mantiene, o bajo la desigualdad de la nota. Prueba a mano y revisión al final.

[Límite de primer punto arbitrario](F_PRIMERO.md). Eliminar la desigualdad de las dos parejas falla con siete puntos incluso dejando libres todos los bloques. Solo se descarta un orden.

[Hilo de bloques](HILO_DE_BLOQUES.md). Para insertar primero a un punto con peso libre y rectas arbitrarias basta y hace falta una pila del resto con dos desigualdades en las marcas. Equivale a probar un solo peso mayor que la masa del resto.

[Pesos libres en toda una recta inicial](HILOS_RECTA.md). Equivalencia con una pila del exterior con marcas simultáneas, incluso con posiciones ausentes y sin hipótesis de posición general. Da un criterio para la situación de Fichas, §2.4.

[Compatibilidad por pares](HILOS_RECTA.md). Fijada la pila exterior, se decide en tiempo polinómico si hay marcas y orden común de la recta.

**[Filas sueltas como conectores](FILAS_SUELTAS.md)**. Cuatro teoremas a mano. Una clase de $a$ puntos de peso común admite otros $S$ puntos de pesos cualesquiera si $a\ge6S+4$, con una condición sobre las rectas. Con rectas de hasta tres puntos, hasta cuatro de esos puntos pueden pesar más que la clase, sin otra condición. Basta agregar $\lfloor(S-4)/2\rfloor$ puntos libres a un sistema de ternas de $S$ puntos para tener pila real con todo peso. Se admite cualquier cantidad de clases si $3d\le m-7$ en cada punto. En orden por peso se admiten filas pesadas aisladas o de a dos. [Revisión independiente por IA](REVISION_FILAS_SUELTAS.md) y [control](control_filas_sueltas.log).
