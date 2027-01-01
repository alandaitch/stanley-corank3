# Revisión del umbral absoluto para centros

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Estudié [Umbral absoluto](UMBRAL_ABSOLUTO.md) sin consultar programas del autor ni otros informes sobre esa nota. Primero revisé la inducción, los extremos y las constantes en papel. Después hice un control propio de los dos pasos discretos de la comparación.

## Primera ronda. Entrada, salida y escala de la inducción

La hipótesis inicial de proyección permite cambiar los ejes si se invierte la lista inicial. Revisé la precisión de entrada de §2 en [Cociente acotado](COCIENTE_ACOTADO.md) y en su arranque por [Número de franjas](NUMERO_DE_FRANJAS.md). En el paso que agrega la primera letra de centro, la única zona posible es la de su grupo con la base. Medida desde el borde indicado llega exactamente a la masa del grupo. Para ese paso basta un bloque antiguo de masa al menos igual. En [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md), tanto con comienzo por dos sectores como con comienzo por la fila de un centro al final, se usa ese mismo argumento. En el ajuste de Cociente acotado que conserva al segundo centro antes de adelantar el auxiliar, tampoco se usa la identidad del grupo en la palabra inicial.

Para la salida con al menos un centro no libre, en Número de franjas el último paso de Múltiplos aproximados admite una reserva ordinaria a elección al final de la construcción. Esa reserva solo interviene como bloque ordinario de masa a lo sumo uno en la escala local. En la salida por dos auxiliares de Cociente acotado se tiene en ambos bordes masa suficiente aun si la palabra de salida es la primera que ya contiene a ambos. Esto permite la forma inductiva que pide únicamente un extremo que alcance la masa solicitada. Se conserva el primer centro al cambiar los órdenes y el último libre no entra como letra.

Cuando se aplica la inducción a un subconjunto de centros y a un último provisional sobre la base original, el máximo de grupo para esa aplicación no aumenta. Así el umbral de los centros no libres se conserva. La comparación de las masas para entrada y salida se hace antes de cualquier normalización, o en la misma escala a ambos lados. En particular no se exige que dos aplicaciones tengan la misma unidad de masa.

## Segunda ronda. Intervalos y corte en dos aplicaciones

Las constantes de Cociente acotado son finitas para cada argumento real finito $R\ge1$ y mayores que uno. En la recurrencia se van fijando $d_i$ y luego $a_i$, sin depender del matroide. Se tiene $0<a_i<d_i$ y los cuatro intervalos son disjuntos. El máximo no libre $W$ es mayor que el extremo superior de cualquiera de ellos.

Si un intervalo está vacío, cada peso no libre está estrictamente de un lado del corte. Hay al menos un superior, y si el conjunto inferior no está vacío tiene menos centros no libres que la instancia original. Con un solo inferior se conserva el segundo centro inicial, pues es el primer superior. La reserva de enlace pedida en la palabra de este primer superior es ordinaria y de $Q$ aun cuando el segundo centro siguiente sea el último libre original. No puede aparecer un inferior en la misma recta con esos dos centros.

Hay un borde de rango bajo que se puede tratar directamente. Si la restricción a la base, los inferiores y el primer superior no alcanza rango tres, su ideal previo es vacío en el convenio de las pilas. Con al menos un inferior hay a lo sumo uno en este caso, porque no se admiten tres centros colineales. La palabra de enlace consta de un solo bloque. No hay grupo que reservar para el siguiente centro, pues una recta por él, el primer superior y un punto de la base contendría también al inferior. Así este caso no necesita el teorema inductivo para matroides de rango menor.

En la base aumentada la masa de un grupo para un centro superior o el último libre sube en a lo sumo $a_iW$. No puede haber dos inferiores en esa recta. Por $W\ge1/a_i$,
$$
 C_{1/d_i}(1+a_iW)\le 2C_{1/d_i}a_iW=d_iW/5 .
$$
Todos los superiores no libres pesan entre $d_iW$ y $W$. El orden inicial y el extremo de enlace preparados antes sirven para la segunda aplicación. Cualquier grupo ordinario final de $Q$ que no contenga centros sigue siendo ordinario en la base aumentada y se le puede proporcionar la salida de §2. El enlace retiene el ideal anterior a la inserción del primer superior y su palabra, por lo que dicho centro se inserta una sola vez. Si no hay inferiores basta Cociente acotado directamente. Esto incluye el caso mínimo de un no libre.

## Tercera ronda. Adelanto del máximo y guardias

Ocupados los cuatro intervalos, ofrecen cuatro centros distintos, todos por debajo de $W/2$. Las desigualdades para $G,I,\Gamma,\gamma$ son inmediatas de los extremos respectivos. En particular $\Gamma$ está por encima de $\kappa W$, $\gamma$ por debajo y las dos guardias superan $a_2W$ o lo igualan. La inducción sobre los inferiores a $W/2$ con el máximo libre provisional mantiene la entrada original y admite la reserva con el centro que le seguirá, aunque los pesos máximos estén repetidos. El conjunto inductivo no incluye a los de peso exactamente $W/2$.

En la primera palabra tras la del máximo, el avance permitido es $W$. Solo su propio bloque puede excederlo y la salida de la inducción lo protege desde el extremo elegido. En adelante, para cada $w\ge W/2$, la zona de ese bloque fijo desde el mismo extremo mide a lo sumo $W+1-w\le W$. El bloque antiguo de ese centro alcanza. Las otras letras ya presentes antes del paso pesan individualmente a lo sumo $w$, pues el único máximo adelantado ya se trató. Toda zona restante mide a lo sumo uno. Un centro de peso menor que $W/3$ lleva un bloque de masa menor que $W/3+1<W/2$. Por tanto no presenta zona.

En el sentido de comparación desde el auxiliar móvil nuevo se cuentan en ambas listas la misma guardia de entrada y, si corresponde, el mismo máximo fijo. El auxiliar entra antes de ella solo en la nueva. La diferencia entre prefijos exteriores es su peso fijo más los cambios de adhesión de la guardia y del máximo y la adhesión del auxiliar nuevo. El error absoluto es a lo sumo tres. Esto no requiere invertir el orden interno de los bloques físicos al pasar de fila.

## Cuarta ronda. Dos regímenes y paquetes con colores compartidos

Todos los medianos y minúsculos ya están presentes en la primera palabra de esta parte. Los conjuntos de sus letras son fijos durante las comparaciones. En el caso P, $t$ incluye a $\gamma$ y hay $r\ge2t\ge2(t-1)$ medianos disponibles. Cada lista de tres bloques usa dos medianos propios y una minúscula. Su masa fija está entre $\kappa W$ y $(2/3+\kappa)W<W$. Su aporte de base puede cambiar en cada fila pero no excede tres. Los extremos son medianos en las dos orientaciones. Las otras letras interiores individuales tienen peso fijo de al menos $\kappa W$, incluida $\Gamma$. Ninguno de los tres bloques de un paquete tiene zona prohibida, aunque la suma del paquete sí pueda superar la ventana. Se conservan todos los cortes entre ellos.

En el caso M se cumple $S\ge Ct\ge r$ por $r<2t$ y $C\ge2$. Esto incluye $r=0$. El auxiliar móvil es ahora $\Gamma$ y los minúsculos incluyen a $\gamma$. Los interiores individuales miden al menos $W/3$ y la guardia final al menos $a_2W$. Los bloques libres de relleno tienen masa a lo sumo $\kappa W+1$.

**Comprobación particular de los colores compartidos.** Un paquete puede compartir color con un centro individual y su masa fija puede superar $w$. El orden por color clasifica por masa fija, de modo que al restar el borde izquierdo del intervalo las masas completas de todos los interiores de ese color están entre cero y $h+3$. Para [Balance por color](BALANCE_COLORES.md) basta permutar esos objetos conservando el orden físico dentro de cada paquete. Las sumas de prefijos se usan solo en fronteras de objetos completos. El error en el orden inverso se conserva por complemento.

Al crecer un color $p$, el conjunto previo de objetos fijos de ese color no cambia y se agrega una letra de masa fija $w$. La media sin adhesiones cambia en valor absoluto a lo sumo $h/n_p$ cuando antes no estaba vacío, pues $w$ y la media anterior están en el mismo intervalo. Cuando estaba vacío el prefijo antiguo no usa ese color. Para un intercambio con el color $i$ del bloque que tiene zona, este último bloque es necesariamente **individual** y su peso fijo está en $(w-1,w]$. Las medias nuevas de $p,i$ están por tanto a distancia a lo sumo $2h+1$, aunque entre en su cálculo un paquete. La suma de los dos costes es $3h+1$. No se necesita separar los paquetes en colores adicionales ni acotar su masa por $w$.

## Quinta ronda. Huecos, reservas de masa y complementos

En todos los casos $V$ mide solo adhesiones. Cuenta los puntos de base de cada interior, incluso hasta tres grupos de un paquete, y de los cuatro bloques exteriores. Así $V\le D$ y $V\le3n+4$. Puesto que $S\ge r$ en M y $D_*=D$ en P, se tiene $V\le Z_n$. En P toda la masa disponible de relleno es $D-V$. En M se tiene, antes de apartar los medianos,
$$
 D_*-V+P_*=D+S+P-V .
$$
Apartar el bloque colectivo de masa $P+v$ resta esa masa del salto de la fórmula (1), dejando un salto $L_n+r-v\ge0$. El relleno libre requerido es $D+S-V-v$, exactamente la masa de las minúsculas con sus adhesiones y los ordinarios libres. El redondeo opera sobre sus bloques enteros. Aunque $r$ sea grande y $v$ cambie entre filas no hay error por variación de los medianos.

En la inversión el final del hueco $k<n$ da el complemento de la masa acumulada hasta el final del hueco $n-k-1$. La identidad
$$
 1-[n-k-1\ge j]=[k\ge n-j]
$$
conserva el salto completo de masa fija en la posición reflejada. La fracción uniforme cambia en $1/n$, con coste a lo sumo $4(n+1)/n\le8$ y error de redondeo a lo sumo $q$. Para $k=n$ se usa el total. En el caso de cero interiores se usa un solo hueco, y la diferencia respecto de (2) es $Z_0-V$ en valor absoluto, a lo sumo cuatro.

El recuento por color en un prefijo de $k$ objetos satisface $\sum_i|k_i-(k/n)n_i|\le2l$ por los parámetros equiespaciados y la prioridad fija de los empates. Como $V_i/n_i\le3$, sustituir las fracciones de color por $k/n$ cuesta a lo sumo $6l$. Con las cuatro adhesiones exteriores y los ocho de la inversión se obtiene exactamente el error $E+6l+q+12$ de (2).

## Sexta ronda. Zonas y márgenes

Los parámetros del color creciente entrelazan a los anteriores y no cambia la prioridad física de los otros colores. Antes de un interior nuevo del color creciente, el número de posiciones anteriores de cada color se conserva a igual rango. Antes de uno de color fijo, la cantidad del color creciente aumenta en cero o en uno. En este último caso el prefijo antiguo de igual rango incluye justo la posición de ese color fijo. Esto prueba los dos casos usados en la cuarta ronda, también cuando el parámetro empata con el de otra clase.

En un paso con $n$ interiores nuevos el rango de un inicio pertinente está entre cero y $n-1$, incluidos los casos en que lo sigue la guardia final antigua. El hueco distinguido tiene el mismo rango en la lectura de comparación. Los cambios de $Z_n$ y $L_n$ son a lo sumo cuatro y $P_*$ no cambia. Para $n\ge2$ la variación de fracción es a lo sumo $1/n$ y $Z_{n-1}\le4n$, luego el segundo término de (2) varía en a lo sumo ocho. Si $n=1$ el rango requerido es cero. Los errores suman
$$
 2(E+6l+q+12)+(3h+1)+8+4+3
   = 2E+12l+2q+3h+40 .
$$
Con $h=W/l$, $\sqrt l\ge10^5/\varepsilon$ y $l\le\varepsilon W/10^5$ resulta
$$
 2E+12l+3h+42
 \le (72+12+3+42)\varepsilon W/10^5<\varepsilon W/10 .
$$
En P el avance entre el corte de comparación y el inicio nuevo está entre $0.9\varepsilon W$ y $\kappa W/100+\varepsilon W/10$. La última cota es menor que $\kappa W-1$. En M el avance es al menos $10^5\kappa W-2\kappa W-\varepsilon W/10$ y a lo sumo $a_2W/100+2\kappa W+\varepsilon W/10$. Se cumple $\kappa\le a_2/10^8$ y $\varepsilon W\ge10^5 l$, así que este último límite no supera $a_2W-1$.

Por tanto el intervalo abierto prohibido se encuentra dentro de un único bloque antiguo real. Al llegar al comienzo de un paquete el primer corte interior dista al menos $\kappa W$, también en la lectura inversa. Los otros cortes internos de paquetes anteriores ya están antes del corte de comparación. Las comprobaciones no han supuesto que se puedan eliminar los cortes del interior de un paquete. Se conservan todos los rayos y las ventanas de las contracciones.

## Séptima ronda. Control propio

El [control independiente](rev_umbral_absoluto.py) y su [registro](rev_umbral_absoluto.log) comprueban dos identidades locales. Para cuatro colores con a lo sumo doce posiciones, en las dos lecturas y con todas las elecciones del color que crece, comparé 107 016 prefijos, de los que 36 036 presentaron intercambio de colores. El segundo control examinó 216 216 cortes de relleno con y sin medianos, variando hueco distinguido, adhesiones, tamaño y masa libre. Verifica la cuenta de masas disponibles y la cota de error al reflejar. Estos ensayos prueban las identidades en esos ejemplos. No simulan las enormes constantes de la construcción ni sustituyen el argumento a mano.

**Dictamen favorable.** No encontré objeciones pendientes al umbral absoluto bajo sus hipótesis.
