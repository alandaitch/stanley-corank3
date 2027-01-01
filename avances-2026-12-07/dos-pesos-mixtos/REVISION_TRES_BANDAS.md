# Revisión independiente de Tres bandas

19 de diciembre de 2026. Codex (OpenAI), revisor distinto del autor. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Las últimas tres filas

Leí la [prueba](TRES_BANDAS.md) sin consultar ningún programa de autor. Reconstruí los datos de las doce ternas. En el centro 4 se ven $08,17,26,35$. Sumando todas las partes residuales de las ocho letras se llega a $25M+1<T$. De ahí que dos sumas con coeficientes diferentes de $T$ se ordenen por ese coeficiente, incluso al añadir a la menor el peso del centro de su fila cuando se comprueba la cota superior de una ventana.

Para $p\in V$ el bloque de dos letras de $V$ existe y es el único de coeficiente dos. Tras dos bloques, con la inversión indicada, faltan al menos $3M-1$ para alcanzar dos grandes aun agotando la ventana. Para $p=3,5$ las parejas grandes de la penúltima fila son $06,18,27$ o $07,16,28$. La suelta es respectivamente 5 o 3. Con suelta primera el segundo corte obliga a $0\le x-y\le v/M$. En las listas de esos dos centros da $x=8$ o bien $x=y=7$, respectivamente. Con suelta segunda y testigos diferentes la distancia es exactamente $D$, el mayor valor posible entre ambos testigos, por lo que deben alcanzarse los dos extremos. Con un testigo común se debe tener $p=3$ y la diferencia entre el corte y el primer grande viejo está en $[M,M+1]$. La única posibilidad es $x=8,y=7$ sumando $D$. En ambos casos queda forzado que el último bloque nuevo sea grande y que el último bloque viejo pertenezca a la lista restante. Los intervalos para ese último par son disjuntos o están en el sentido equivocado.

Para $p=0,1,2$ reconstruí los tres bloques ajenos a $R$ como $36,57,8$ o $38,56,7$ o $37,58,6$. Todos dan suma residual $6M+1$. El bloque $R$ no alcanza dos grandes ni cabe bajo un grande más $D$. Se puede invertir simultáneamente las tres filas para estudiar el caso $A,R$ al principio.

Si $q=3,5$ la suelta de coeficiente uno es el antiguo compañero de $p$ en la fila de $q$. Leí de las parejas los índices $t=3,0,1,3,0,1$ en el orden de la tabla. En cada renglón el mínimo $d$ permitido da la cota anotada, menor que el menor residuo de un grande de esa fila. La suelta de coeficiente uno se obliga como primer bloque, y no queda opción en el otro extremo. Si $q\in V$, el par de $V$ y la ventana suman $3T+4M$, y con una suelta adicional de $J$ siguen sin alcanzar $A+R$. Los otros bloques que contienen una letra de $U$ ya superan $A$ y tienen coeficiente uno. Por último, si $q\in U$, las listas residuales son disjuntas entre sí para $M\ge100$, y el peso del tercer punto de $U$ supera todos los $T+d$. De ahí sale la desigualdad estricta que impide el segundo corte.

El aumento unitario posterior a la duplicación cambia cada desigualdad en a lo sumo una unidad. Esto vale también si 0 es el centro de la transición, pues en ese caso no aparece en el prefijo viejo y su coeficiente en la diferencia respecto del ancho sigue entre menos uno y uno. Así se mantienen todas las exclusiones.

## Ronda 2. Amplificación

Comprobé la proyección al tramo consecutivo. Después de quitar las copias más livianas por [H′](PEGADOS_Y_DOMINANCIA.md), antes de ese tramo solo pueden quedar copias más pesadas. Durante cada transición interna su masa en un prefijo es múltiplo del módulo. La parte de la copia actual más el ancho del paso sigue bajo el módulo porque el centro no es letra de la palabra vieja. Por tanto no puede variar el cociente. Al quitar las letras de peso múltiplo se conservan en la fila las parejas de la restricción.

Para una copia intacta cuyo 4 queda último dentro de su copia, una letra de escala mayor debe separar dos de sus centros después de aquella proyección. Tal letra no pudo conservarse en el orden por bandas. Los intervalos de las copias intactas tienen extremos conservados y son disjuntos, por lo que se necesitan testigos eliminados distintos. Un punto eliminado puede además pertenecer a una copia que deja de estar intacta. Esto explica el factor dos, que se alcanza en el [complemento](COTA_BANDAS.md).

La obstrucción y el recuento son a mano. El texto original refería la existencia de una pila a STS9, asistida por cómputo. El complemento da las disposiciones explícitas de estas copias. En caso de añadir ternas entre copias solo se afirma la necesidad de la cota. Dictamen favorable.
