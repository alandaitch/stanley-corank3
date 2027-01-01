# Revisión del ensamblaje de tres pesos con todos los tipos de ternas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una laguna en el ensamblaje de [Tres pesos y todas las ternas](TRES_PESOS_TODAS_LAS_TERNAS.md). Comprobé que la división en casos cubre las hipótesis, que las construcciones citadas admiten los parámetros que reciben y que la cadena de resultados utilizados no exige el propio enunciado. Revisé las referencias matemáticas sin consultar código del autor. La parte finita de los calendarios sin permanentes fue reproducida con una implementación independiente en [la revisión de Desigual doce](REVISION_DESIGUAL_DOCE.md).

Esta revisión evalúa el ensamblaje y las condiciones de aplicación de sus lemas. Usa como antecedentes las demostraciones de la base monocroma y de los calendarios específicos. No constituye una formalización de esas demostraciones ni una revisión humana.

## 1. Pesos y rectas largas

Con un peso común las hipótesis son exactamente las del teorema A y la proposición 5 de [D′](../../continuacion-2026-11-27/informe.md). El ideal inicial en tres variables tiene maximales de grado $n-3$ para $n$ puntos simples. Con peso común $w$ la dilatación multiplica la serie por $[w]^3$ tras sustituir la variable por su potencia $w$ y los maximales pasan a grado $wn-3$. Aquí se usa la variante matemática D′, sin depender del algoritmo D original.

Con dos pesos y al menos dos puntos de peso mayor se puede dividir esa clase en dos partes no vacías. La clase mínima completa queda en $C$. Las rectas largas siguen dentro de $C$. Las comparaciones de masas permiten igualdad de pesos y solo importa que las letras del paso tengan peso a lo sumo la anchura correspondiente. Las etiquetas $A,B$ distinguen inventarios aun cuando sus factores de la serie coincidan.

Con dos pesos y un único punto exterior alto, las ternas por él forman un emparejamiento de los puntos inferiores. Una coincidencia de extremos daría una recta de al menos cuatro puntos fuera de la clase mínima. La única fila del punto alto tiene solo unos y doses en unidades del peso de la base. El argumento inicial de [Extremos](EXTREMOS_TIPOS.md) le da la proyección requerida. Si la restricción inferior tiene rango dos, la base vacía es correcta porque ningún soporte enteramente inferior genera el rango tres. Con menos de dos puntos inferiores sería imposible el rango tres del matroide completo en este caso.

## 2. La serie y la pureza al pegar las clases

Verifiqué la compatibilidad de las convenciones de [Todos los tipos, §2](TODOS_LOS_TIPOS.md), [Paquetes, §2](PAQUETES.md), [Pares saturados, §2](PARES_SATURADOS_POR_DOBLES.md) y Extremos. Las filas se leen en orden de inserción al comparar cortes. El índice inverso de una capacidad solo enumera las filas en que está presente. De una fila con masa anterior $M$ a otra con masa anterior $M+w$, un corte $l$ con servidor $l'\in[l,l+w]$ da simultáneamente $l'\ge l$ y $M+w-l'\ge M-l$. Esto asegura inclusión de los rectángulos de la escalera, incluso si la escalera anterior era vacía.

Para la primera fila tras $C$, si la base tiene rango tres, el ideal dilatado proyectado verifica
$$
 \lfloor z/\gamma\rfloor+\lfloor y/\gamma\rfloor\le c-3.
$$
El intervalo entero desde $\lfloor z/\gamma\rfloor+1$ hasta $c-1-\lfloor y/\gamma\rfloor$ tiene dos enteros consecutivos como mínimo. Con saltos de uno o dos hay un corte en él. Esto justifica la inclusión para cualquier orden de esos bloques y también para la reflexión de toda la entrada. Si la base tiene rango menor, no hay condición de proyección. La losa de espesor $w$ y el ideal anterior trasladado conservan el cierre por divisores y los maximales de ambos tienen el nuevo grado común $M+w-3$ cuando existen.

Para verificar la serie conviene separar los soportes contenidos en $C$ de aquellos con un último punto exterior. Sin imponer las ternas exteriores, un soporte de este último tipo genera cuando toca al menos dos puntos anteriores distintos. Este criterio vale aunque los puntos anteriores estén todos en una recta. Con menos de dos anteriores no hay contribución. Los soportes generadores enteramente en $C$ ya se cuentan en el ideal inicial. Al reponer las rectas exteriores de tres puntos dejan de generar exactamente los soportes formados por esos tres puntos, ya que ninguna recta exterior tiene cuatro. La corrección en $T(1,x)$ es
$$
 \frac{(x^u-1)(x^v-1)(x^w-1)}{(x-1)^3}
 =[u]_x[v]_x[w]_x .
$$
Si se expresa en el polinomio $h$ del dual se invierte la variable y queda el factor de desplazamiento correspondiente a la masa total. Ambos métodos dan la misma corrección por fusión. Esto permite reunir los pagos por tipo de pesos, sin imponer identidades de puntos entre distintas filas. Las rectas largas internas de $C$ nunca se descuentan otra vez.

## 3. Reducciones previas

* Con $Z=0$, la condición adicional de [Mixtas constantes](MIXTAS_CONSTANTES.md) para $s=0$ se cumple porque cada centro de $A$ admite hasta $\lfloor b_i/2\rfloor$ parejas de color $i$. No se requiere que los residuos ya sean pares.
* Para $b\equiv c\pmod2$, el [resultado conjunto de igual paridad](TRES_PESOS_IGUAL_PARIDAD.md) tiene el mismo alcance sobre pesos, tamaños y rectas. El entero $D=a-1-2(q_B+q_C)$ es no negativo por $P_B+P_C\le\binom a2$. [Paridad inferior](PARIDAD_INFERIOR.md) cubre $D\ge5$ y [Cuatro capacidades](CUATRO_CAPACIDADES.md) cubre $D\le4$, con el apéndice de [Tres ceros](TRES_CEROS.md) para $D=3,\ d\ge m\ge n\ge a/2$. El apéndice permite cualquier $R_i$ par no negativo en ese rango.
* Para $q_B=q_C=0$ se tiene exactamente $P_B,P_C<a$. Comprobé el **resultado conjunto al final de la versión publicada** de [Desigual doce](DESIGUAL_DOCE.md). Con paridades distintas incluye $a=1$ por el lema de entrada de [Dos primeras, §1](DOS_PRIMERAS.md), $a=2$ por [Dos arriba](DOS_ARRIBA.md), $3\le a\le12$ por su proposición y $a\ge13$ por [Desigual sin permanentes](DESIGUAL_SIN_PERMANENTES.md). No se necesita un tamaño mínimo de las clases inferiores. Para $a=1$ las únicas parejas de la fila superior proceden del emparejamiento real de ese centro. Con $a=2$ los pares de $A$ permiten a lo sumo una terna que contenga ambos puntos y la prueba de Dos arriba permite esa terna.

La verificación finita trata 38 806 datos de calendario, con 38 804 resoluciones ordinarias y dos a mano. Ambas excepciones tienen $a=3,x=2,m_T=2,m_J=1$. El cambio de orden de niveles o la reflexión del núcleo dejan los totales de ternas intactos. Los límites de $a$ son solo para esa franja de la demostración. Las cantidades geométricas adicionales están tratadas por las desigualdades y por la entrada, sin recorrer los tamaños inferiores ni los pesos.

## 4. Elección de $s$ e intercambio de los colores

Sea ahora $Z>0$, con paridades distintas y $q_B+q_C>0$. Se sigue $a\ge3$. Escribamos $\delta=ar-Z$ para $r=\lceil Z/a\rceil$. Entonces $0\le\delta\le a-1$ y $1\le r\le\min(b,c)$ por los pares entre clases. Los colores $T_0,J_0$ quedan determinados sin ambigüedad según la paridad de $b_i-r$.

Si $q_{T_0}>0$, entonces $P_{T_0}\ge a$ y
$$
 ab_{T_0}\ge2P_{T_0}+Z\ge 2a+a(r-1)+1=a(r+1)+1.
$$
Por tanto $b_{T_0}\ge r+2$, mientras que $b_{J_0}\ge r+1$ por paridad. Se puede tomar $s=r+1$ aun en $r=1$. Esto hace $J=T_0$, $T=J_0$, $q_J>0$ y $\Delta=a+\delta\in[a,2a-1]$. No se ha exigido a las filas reales que tengan máximo $s$.

Si $q_{T_0}=0$, el otro cociente es positivo. Para $r=1$, $b_{T_0}$ es impar, $b_{J_0}$ par, $P_{T_0}<a\le P_{J_0}$ y $0<Z\le a$. Estas son exactamente las condiciones de [Una mixta J](UNA_MIXTA_J.md). Para $r\ge2$ se toma $s=r$, con $J=J_0$, $T=T_0$, $q_J>0$ y $\Delta=\delta<a$. En esta rama no puede darse $R_J=-1$, porque $aR_J+\Delta$ sería negativo.

En el caso de Una mixta J el uso directo de $a-d=Z$ filas con una mixta no requiere conservar la paridad de las cantidades reales por centro. El lado impar en tamaño total, $T$, tiene $U_T\le a\lfloor b_T/2\rfloor$ por centro y el otro lado satisface $q\le p_J$ por $Z>0$. El permanente junto a la suelta recupera al menos
$$
 a-v+\min(d,v)+\max(0,d-w)\ge\lfloor(a+d)/2\rfloor
$$
lugares antes de los pagos del tramo, para los pares de capacidad $w+v=a$ o $a+1$. Cuando todos los excesos son dos se usa la orientación diferente del par $a-1,3$, cuya oferta $a-2+\mathbf1_{d>0}$ alcanza el mismo objetivo. El auxiliar de $T$, cuando se usa, supone $m_T>\lfloor d/2\rfloor$, lo que fuerza la existencia de su pareja exterior. Las peticiones de pago temprano de $J$ y tardío de $T$ son compatibles con los calendarios invocados allí.

## 5. Verificación de la tabla del caso central

Tras las elecciones pendientes se tiene $2\le s\le\min(b,c)$, $q_J>0$ y $0\le\Delta<2a$. Los residuos $R_i=b_i-s-2q_i$ admiten los límites
$$
 0\le 2(U_i+m_i)\le aR_i+\Delta.
$$
Así $R_i>-2$ y la paridad fija los mínimos en $0$ para $T$ y $-1$ para $J$. Las cuatro filas son disjuntas y exhaustivas.

| Rama | Control de la aplicación |
|---|---|
| $\Delta=2a-1$ | [Permanente impar, §4](PERMANENTE_IMPAR.md) permite todos los $R_i$ anteriores. Se entra con $s-1$ mixtas y se retienen $s-2$. El inventario libre de $T$ es $R_T+2\ge2$ y el de $J$ es $R_J+2\ge1$. Con $R_J=-1$ se fuerza $m_J<a/2$. La pérdida inicial de una pareja de $T$ está descontada. |
| $\Delta\le2a-2,\ R_J\ge1,\ R_T\ge2$ | [Permanente impar, §§2 y 3](PERMANENTE_IMPAR.md) tiene disponible la pareja exterior de $T$ y la de recuperación de $J$ porque $2q_J+R_J\ge3$. Los casos auxiliares para $R_J=1$ están incluidos. |
| $\Delta\le2a-2,\ R_J\ge1,\ R_T=0$ | [Impar permanente con lado par agotado](IMPAR_PERMANENTE_T_CERO.md) requiere precisamente $m_T\le d=\lfloor\Delta/2\rfloor$ y un triple contiguo de $J$. Lo primero viene del recuento anterior y lo segundo de Entrada desigual o Triple desigual según el peso de $J$. El caso $q_T=0$ admite omitir la pareja exterior. |
| $\Delta\le2a-2,\ R_J=-1$ | [Residuo negativo](RESIDUO_NEGATIVO.md) no exige positividad estricta de $R_T$. Aquí $\Delta\ge a$, $m_J\le\lfloor(\Delta-a)/2\rfloor<\lfloor a/2\rfloor$ y $d\ge\lfloor a/2\rfloor+m_J$. La llegada excepcional de la capacidad $d+1$ se sirve en la fila intermedia cuando corresponde. |

Comprobé en una segunda lectura la aclaración del texto sobre las hipótesis de cada fila. Los papeles de $T,J$ se eligen antes de aplicar la tabla y no cambian los pesos de $B,C$. Ninguna construcción exige simultáneamente dos de estas ramas.

## 6. Dependencias lógicas

La dirección de las implicaciones importa porque hay referencias de ida y vuelta entre las notas. Separé los hechos usados de las menciones históricas y de las remisiones de notación.

1. La base usa D′ y la dilatación común. La serie para los soportes exteriores y las ventanas se justifican con la pila virtual y el argumento elemental de Extremos. No se requiere el umbral de clases grandes de Todos los tipos.
2. El lema de entrada de Dos primeras depende de los empalmes inferiores de Cinco tipos en tres colores y Cinco tipos sin cota. Su §1 permite un perfil abstracto y no usa la conclusión asintótica de Dos primeras. La frontera reforzada de [Entrada desigual](ENTRADA_DESIGUAL.md) y [Triple desigual](TRIPLE_DESIGUAL.md) solo cambia la última palabra y la gestión de los emparejamientos inferiores. La posible pérdida de un $CC$ usa $Z>0$, disponible en todas las aplicaciones del unificador que requieren esa entrada.
3. Los calendarios de capacidades se reutilizan por sus desigualdades, sus órdenes de inserción y las restricciones temporales explícitas. Las aplicaciones con paridad distinta verifican aparte la disponibilidad de los extremos y las activaciones puras. No se aplican los teoremas de igualdad de paridad a clases de paridades opuestas.
4. Tres ceros toma de Paridad inferior la notación y el mecanismo de pegado. Cuatro capacidades usa ese apéndice en una rama concreta. Ninguno necesita la conclusión conjunta de igual paridad. El corolario final de Desigual doce remite a la igualdad de paridad solo para esa paridad y desarrolla el otro caso con sus propios calendarios.
5. Las tres pruebas para $s\ge2$ con $q_J>0$ y la de una sola mixta usan la infraestructura anterior. No requieren el enunciado de Tres pesos y todas las ternas para justificar sus hipótesis. Sus remisiones a la pila virtual conservan los límites de rango y de rectas largas.

Comprobé la existencia de los destinos de los enlaces del unificador en la carpeta de la serie. El resultado obtenido cubre a lo sumo tres pesos y permite rectas de cuatro o más puntos exclusivamente en la clase mínima. La revisión no extiende esa conclusión a más pesos ni a las rectas largas que salen de dicha clase.
