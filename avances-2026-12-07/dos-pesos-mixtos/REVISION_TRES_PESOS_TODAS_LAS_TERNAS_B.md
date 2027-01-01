# Revisión del armado para tres pesos y todos los tipos de ternas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable para la familia enunciada.** Leí [Tres pesos y todas las ternas](TRES_PESOS_TODAS_LAS_TERNAS.md), sus reducciones y los enunciados utilizados en la serie. Revisé los rangos, la cuenta común y las transiciones extremas. Para el cálculo finito escribí una verificación propia y no consulté programas de los autores ni la revisión paralela. Traté como resultados previos D′ y los lemas de entrada y calendarios. En particular esta revisión del armado no constituye una revisión independiente de mi propia construcción para $R_T=0$, que es una de las dependencias.

## 1. La base y la serie

Con un peso la referencia necesaria es el teorema A del informe de D′ y la dilatación de §6.1, que admite todo entero positivo y conserva el número de variables. Con dos pesos, si hay al menos dos puntos de peso superior se los puede dividir en dos clases no vacías de pesos coincidentes. No se requiere que los tamaños de las dos partes coincidan. Ninguna recta larga se corta en esa división. Los empalmes permiten $\alpha=\beta$.

Si hay un único punto superior, sus ternas emparejan puntos distintos de la clase liviana sin repeticiones. Por ello la única fila posterior a la base tiene bloques de uno o dos puntos livianos. En general, para una base monocroma de $c$ puntos de peso $\gamma$ y rango tres, su ideal dilatado proyecta en coordenadas $z,y$ con
$$
 \lfloor z/\gamma\rfloor+\lfloor y/\gamma\rfloor\le c-3.
$$
El intervalo entero desde $\lfloor z/\gamma\rfloor+1$ hasta $c-1-\lfloor y/\gamma\rfloor$ tiene al menos dos posiciones consecutivas. Alguna es corte de esa primera fila, suficiente para incluir la proyección. Si la base tiene rango menor, no hay soportes generadores del rango tres enteramente en ella y se empieza con el vacío. Esto incluye tanto una recta larga como uno o dos puntos. En las aplicaciones posteriores a tres clases la primera fila de $B$ satisface la misma condición.

Para verificar el uso de Todos los tipos, §2, basta la identidad de las filas virtuales. Con todas las parejas abiertas, los soportes generadores que salen de la base se cuentan por su último punto exterior, necesitando además dos puntos anteriores distintos. Los que dejan de generar al introducir las ternas exteriores son exactamente los de soporte simplificado igual a una de esas ternas. En efecto, cualquier soporte de cuatro o más puntos con uno exterior tiene rango tres por la condición sobre rectas largas. Las ternas exteriores no se cuentan dos veces. En $T(1,x)$ la eliminación de cada uno de esos soportes resta el producto de sus tres factores, pues la elección no vacía entre $u$ copias aporta $x^u-1$ y se divide por $(x-1)^3$.

La fusión virtual hace la misma resta. Si $u,v$ se fusionan tras masa $L$ en una fila de masa $M$, desaparece el rectángulo con coordenadas
$$
 [L,L+u-1]\times [M-L-u-v,M-L-u-1].
$$
Su producto de dos factores se multiplica por el del espesor del centro. Los desplazamientos por filas posteriores se cancelan al invertir la serie al grado total. La monotonía de las proyecciones por ventanas y el grado de las esquinas dan la pureza como en Extremos. No se usa aquí ningún umbral de tamaño de Todos los tipos ni de Dos primeras.

## 2. Las primeras reducciones

Los $A$ de una terna $AAi$ usan dos pares entre clases y un par de $A$. Las ternas $Aii$ usan dos pares entre clases y las $ABC$ uno para cada $i$. Las $AAA$ usan tres pares de $A$. Las rectas largas internas de $C$ no alteran estos recuentos. De aquí salen (1) y
$$
 D=a-1-2(q_B+q_C)\ge0,\qquad
 m_B+m_C+3F\le Da/2.
$$
Un cociente positivo exige $a\ge D+3$.

- Para $Z=0$, la cota $U_i\le a\lfloor b_i/2\rfloor$ se obtiene en los centros reales y da exactamente la hipótesis de Mixtas constantes para $s=0$.
- Con paridad igual, el enunciado conjunto acepta pesos iguales, rectas largas internas de $C$ y clases no vacías. Los dos rangos $D\le4$ y $D\ge5$ cubren incluso $a=1$.
- Si ambos cocientes son cero, se tiene exactamente $P_B,P_C<a$. La referencia pertinente es el resultado conjunto al pie de Desigual doce en la serie. Cuando $a=1$ basta el perfil real de ese centro y el lema de Dos primeras, §1, que no impone tamaño a $A$. Con $a=2$ vale Dos arriba, incluida la posible única terna con las dos $A$. De tres a doce se aplica la comprobación de §4 de este informe. Desde trece, Desigual sin permanentes usa $\binom a2\ge7a-14$, cierta ya en trece y con diferencia creciente. El argumento no depende del refinamiento opcional desde diez.

## 3. Elección de $s$ y cierre de los rangos

Sea $\rho=ar-Z$, con $r=\lceil Z/a\rceil$ y $0\le\rho\le a-1$. Para $s=r$ se obtiene $\Delta=\rho$ y para $s=r+1$ se obtiene $\Delta=a+\rho$. El primero de estos niveles no siempre da un permanente del lado impar. Si $q_{T_0}>0$, la desigualdad estricta $2P_{T_0}+Z>a(r+1)$ garantiza $b_{T_0}\ge r+2$. El otro lado está al menos en $r+1$ por paridad. Se puede subir incluso con $r=1$ y cuando $b_{J_0}=r+1$. El lado impar pasa a ser precisamente el antiguo $T_0$. Si $q_{T_0}=0$, se tiene $q_{J_0}>0$. Con $r=1$ el color $T_0$ tiene tamaño impar y $J_0$ par, y Una mixta J admite todo $0<Z\le a$, sin exigir equilibrio. Para $r\ge2$ no hace falta subir.

En los casos pendientes quedan $s\ge2$, $s\le\min(b,c)$, $q_J>0$ y $\Delta<2a$. Como $aR_i+\Delta\ge0$, ningún $R_i$ puede ser $-2$ o menor. De aquí salen exactamente las cuatro ramas.

1. Si $\rho=a-1$ y se subió, $\Delta=2a-1$. En Permanente impar, §4, $Z=a(s-2)+1$, por lo que se permite $s=2$ con una única mixta en todo el calendario. Con $s-1$ mixtas iniciales quedan $b_T-s+1=2q_T+R_T+1\ge1$ letras de $T$ y $b_J-s+1=2q_J+R_J+1\ge2$ de $J$. Con solo $s-2$ mixtas fijas los residuos de letras son $R_T+2\ge2$ y $R_J+2\ge1$. La primera fila pierde una oportunidad de $T$, permitida por la cota entera de aquella nota. La pareja de recuperación de $J$ permanece disponible incluso con $R_J=-1$.
2. Si $\Delta\le2a-2$, $R_T\ge2$ y $R_J\ge1$, hay pareja exterior en $T$ y al menos tres letras puras en $J$. La variante con $R_J=1$ usa los auxiliares de Permanente impar, §3. Para la única colocación exterior en $D=3$ con demanda mayor de $J$ se tiene $m_J-h\le d$ por (1) en tamaño par. El auxiliar de capacidad $h$ basta y la llegada puede pagar al convertir si ello es necesario. No se exige holgura adicional en $R_J$.
3. Si $R_T=0$, $R_J\ge1$ y $\Delta\le2a-2$, se cumplen exactamente las hipótesis de Impar permanente T cero. En especial $m_T\le d$, incluida la eventual falta de pareja exterior. La prueba abarca el doble máximo y todo $D$.
4. Si $R_J=-1$ y $\Delta\le2a-2$, la cota de $J$ fuerza $\Delta\ge a$ y $m_J\le\lfloor(\Delta-a)/2\rfloor$. Residuo negativo admite todo $R_T\ge0$, incluso $R_T=0$, y los casos extremos de $D$. La letra faltante queda disponible a tiempo, incluso en el caso impar con llegada en la fila intermedia.

En particular $\Delta=0$ y $\Delta=a$ caen dentro de los rangos, y la extremidad $\Delta=2a-1$ se distingue antes de considerar los signos de los residuos. No se supone que la distribución real de $ABC$ por centro tenga máximo $s$.

## 4. Reproducción del cálculo finito

El [verificador independiente](verificar_calendarios_ternas.py) y su [registro](verificar_calendarios_ternas.log) trabajan exclusivamente con capacidades y filas de tamaño superior entre 3 y 12. En cada partición de capacidades se computa el máximo de cierres internos sin construir una lista de pagos por orden de prioridad.

Tras apartar un eventual pago obligatorio y eliminar las filas prohibidas o vacías, queden $k$ pagos, al menos $g$ en filas gratuitas. Descartamos la partición si faltan filas o si no caben los pagos gratuitos. Sean $O$ y $O_g$ los números de filas disponibles de tamaño impar, totales y gratuitas. La pérdida mínima de parejas internas es
$$
 \max(0,k-O,g-O_g).
$$
Cada uno de los tres términos es cota inferior. Para alcanzarla usamos hasta $g$ impares gratuitas, completamos las $g$ si es preciso con pares gratuitas y luego tomamos las impares restantes antes de cualquier par. Los dos tramos son independientes una vez fijada la partición y el auxiliar. El pago exigible de $T=B$ y el prohibido de $J=B$ en la caída directa se determinan por la capacidad que llega, incluido el auxiliar exterior.

Para $a\ge4$ hay $a^2(\binom{a+1}2+a-1)$ parámetros por tamaño, contando dos orientaciones solo en $y=0,z>0$. Para $a=3$ queda fuera el par de demandas $(2,2)$ por los pares internos. El total es 38 806. El cálculo da 38 804 éxitos ordinarios y exactamente los dos casos escritos con $a=3,x=2,m=2,n=1$. En ambos $F=0$ y existe la pareja exterior de $T$.

- Con $y=1$, el orden I, II, I permite el cobro gratuito de $J$ al final, deja el cierre puro de $J$ en II y hace los dos pagos de $T$ en la liberada y la exterior. Se puede volver a I cerrando las mixtas en el mismo orden de letras.
- Con $z=1$ y $J=B$, reflejar la entrada pone la suelta de $B$ a la derecha. La letra de capacidad dos paga dos veces en la pareja exterior de $C$, y la de capacidad uno llega a la derecha en la conversión. Se conservan ambas parejas liberadas y el corte tras $BB$ sirve al antiguo corte central.

El cálculo no presupone cota en los tamaños inferiores ni en los pesos. Sumado a los otros rangos confirma la cobertura anunciada, sin extenderla a más de tres pesos o a rectas largas que mezclen clases.
