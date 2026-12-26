# Orugas con la clase liviana impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado parcial

Tomamos el marco de [Orugas impares](ORUGAS_IMPARES.md) con $c>b=2n$, $c$ impar, $n\ge1$. Los centros pesan al menos $\beta\ge\gamma$. En cada componente se orienta un camino con hojas adicionales salientes, con una misma marca por progenitor en todas sus aristas salientes. Se permiten aislados. Los hijos sin hijos propios, incluida la última punta si corresponde, se llaman hojas. Usamos [Caminos con la clase liviana impar y más numerosa](CAMINOS_CB.md), en adelante CB. El índice de un centro es $j=\#aBC$ y el centro es saturado si $j=2n$.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura bajo la condición siguiente. En cada vértice interior no saturado que recibe marca $C$ y tiene algún hijo saturado, se pide que tenga también alguna hoja no saturada.

Aquí un interior es un vértice con arista entrante e hijos propios. La condición permite cualquier cantidad de saturados, incluso interiores. En particular sirve si ningún centro saturado está unido a otro no saturado, o si todas las aristas dirigidas a saturados tienen por origen raíces o interiores de entrada $B$ o saturados. Para los caminos sin condición adicional se aplica CB.

Si no hay mixtas superiores se usa la frontera de [Orugas con mínimo impar, §1](ORUGAS_MINIMO_IMPAR.md). En adelante usamos la cola fija y la entrada inferior de CB. En la parte activa quedan $2n,2n+1$ letras de $B,C$.

## 2. Estados y reservas

Tomamos los patrones $f,H,g$ de CB, §2, en ese orden. Entre palabras de un mismo patrón se admiten ambos signos, entre patrones consecutivos se sube con $+$ y se baja con $-$. La palabra $E=CX^{2n}$ sigue $H$. Es la de todo centro saturado en el recorrido habitual. Su única reserva es $C$. Para un saturado con aristas entrante y saliente la segunda $C$ libre se recupera abriendo una pareja de la cola como en CB.

Las raíces ordinarias de índice menor que $2n$ y todos los interiores no saturados usan las palabras regulares de patrón $f$ de CB, §3, salvo dos excepciones descritas abajo. Las abreviaturas para $j<2n$ son
$$
 h=n-1-\lfloor j/2\rfloor,\qquad W=X^j,\qquad T=(SL)^h,\qquad U=(LS)^h .
$$
La primera excepción es que **todo interior $BC$** usa el patrón $H$ de aquella tabla, con reserva derecha $B$. Puede recibir de $f$ o de otro corte situado en $H$ usando signo positivo. La segunda excepción, en §4, solo interviene al reordenar el comienzo de alguna componente.

Tras cada progenitor se recorren sus hojas y luego el hijo interior si existe. Para $B$ la reserva siempre va a la derecha y para $C$ normalmente a la izquierda. El primer pago pide $+$ a la derecha y $-$ a la izquierda. Al conservar el progenitor con la reserva en los demás hijos, insertando por fuera de él, basta cualquier signo compatible según [Estrellas, §2](ESTRELLAS.md).

## 3. Las listas de hijos

### Para marca $B$

El progenitor sigue $f$. Los hijos interiores tienen patrón $f$ para $BB$ y $H$ para $BC$. Ponemos primero las hojas impares en orden de índice no decreciente, usando $XS X^{j-1} U B$, y luego las hojas pares con $SWCUBB$. Como en CB, §5, los cortes de las impares siguen $f$ o $H$ y las pares siguen $f$. Se llega con $+$ desde $f$. Entre las impares se usa $-$ pues al aumentar el índice se sustituyen copias de $LS$ por $XX$. Para continuar hacia $f$ vale $-$ y hacia $H$ vale $+$. Si el único hijo es el interior, se llega con $+$ directamente.

### Para marca $C$ desde $f$

Primero ponemos las hojas no saturadas de índice par, en orden no decreciente, con $CSWUL$. Siguen las impares con $CTCWB$ de patrón $f$. Por último las hojas saturadas, todas con $E$, y después el hijo interior si existe. Ese hijo usa $E$ si está saturado y el patrón $f$ en otro caso.

Las llegadas desde $f$ a las hojas no saturadas admiten $-$ por CB, §5. Entre las pares se usa $-$ por los reemplazos de $LS$ por $XX$. Desde ellas se llega a $f$ con $+$. Si la palabra siguiente es $E$, también se admite $+$, pues los cortes impares de $CSWUL$ valen $-1$ o $-3$ en la coordenada $z$ de CB y en $E$ valen $-1$. Los cortes pares positivos antiguos tienen valor $-2$ y usan el corte siguiente de $E$, de valor $-1$. Desde $f$ se llega a $E$ con $+$ por ser $E$ de patrón $H$. Desde $E$ se sigue a $f$ o $E$ con $-$.

Por tanto solo es necesario impedir que **el primer hijo sea saturado** en esta regla. En un interior de patrón $f$ que emite marca $C$ la condición del teorema lo garantiza, pues recibe marca $C$. El caso de raíz se resuelve en §4.

### Para marca $C$ desde $H$

Primero ponemos las hojas impares con $CTCWB$. Siguen las pares no saturadas en orden no decreciente con $CSLTW$ y después las saturadas con $E$. A continuación va el hijo interior si existe, con patrón $f$ o con $E$.

Antes de llegar al hijo interior todas las palabras tienen sus cortes en $f$ o $H$. Se llega con $-$ a cualquier primera hoja. Para pasar de una impar a una par se admite $+$, y entre las pares no saturadas también vale $+$ por los reemplazos de $SL$ por $XX$. Se sigue a $E$ con $+$ y al hijo interior de patrón $f$ con $-$. Si el hijo interior es el primero se llega con $-$ en ambos casos.

## 4. Raíces y enlaces

Si una raíz no saturada con salidas de marca $C$ tiene algún hijo saturado pero ninguna hoja no saturada, se ajusta el recorrido solo al comienzo de su componente.

- Si no tiene hojas, su único hijo es un interior saturado. Se lo toma como raíz y la raíz antigua se convierte en hoja suya. Esto mantiene la marca saliente porque las únicas aristas de un saturado son de marca $C$. Se puede usar la regla desde $H$.
- Si tiene hojas, todas son saturadas. Se toma una de ellas como raíz con palabra $E$. El vértice antes inicial se coloca a continuación. Si no le quedan hijos se le asigna la palabra de hoja no saturada para llegada desde $H$. Si conserva hijos pero ya no tiene hijos saturados se usa la palabra $CC$ de patrón $f$. Si le queda algún hijo saturado se usa **excepcionalmente** la palabra $CC$ de patrón $g$ de CB, §3. Puede recibir desde $E$ con $+$ y reserva derecha $C$. El primer hijo siguiente usa $E$, con reserva izquierda $C$, y recibe desde $g$ con $-$. En efecto, tras quitar la nueva raíz o queda una hoja saturada o el único hijo restante es saturado. Entre hijos posteriores se vuelve a las reglas habituales. Desde $E$ se sigue con $-$ hacia $E$ o $f$.

Cada componente empieza así con una raíz de patrón $f$ o con $E$. La entrada inferior es la correspondiente de CB, §6. Las componentes se pueden encadenar en cualquier orden. El extremo de salida tiene cortes en $f$ o $H$, o es una hoja $CSWUL$. En el primer caso se pasa con $-$ a una raíz ordinaria y con $+$ a $E$. En el segundo se usa $+$ en ambos casos como en §3.

Los cierres en las llegadas de marca $C$ usan solo que los bloques de origen pesan al menos $\gamma$. Para marca $B$ el bloque antiguo final de un progenitor de patrón $f$ pesa al menos $\beta$, pues acaba en $L$ o $B$. La regla de [Orugas impares, §4](ORUGAS_IMPARES.md) permite cerrar después de abrir el pago previo. Las capacidades de las palabras de raíces e interiores son las de CB. Todas las hojas tienen las capacidades de CB, §5. La segunda letra libre de cada interior ordinario se justifica por unicidad de la recta por cada par. El descenso, la proyección, la cuenta de serie y la pureza concluyen como en las referencias. $\square$

El [control de prefijos](control_orugas_cb.py) comprueba comparaciones de los nuevos órdenes para $n=1,2$.

[Revisión independiente](REVISION_ORUGAS_CB.md) y [registro del control del autor](control_orugas_cb.log).
