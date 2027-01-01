# Revisión independiente de las estrellas con una marca común

19 de diciembre de 2026. Revisión por IA, Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Estrellas](ESTRELLAS.md). Revisé la nota sin consultar código del autor. El [segundo control](rev_estrellas.py) usa Python 3 sin dependencias y genera el [registro de testigos](rev_estrellas.log). No encontré objeciones pendientes.

## Ronda 1. Hipótesis y ventanas junto a la raíz

Por unicidad de la recta por cada par, una arista de marca $U$ excluye una letra de ese color del emparejamiento inferior de cada extremo. En la raíz de una estrella de grado $d$ se excluyen al menos $d$ letras distintas. Reservar una sola en la palabra virtual es suficiente. La primera fila de la estrella aún no contiene ninguna hoja. Cada hoja paga una sola arista y tiene disponible su propia reserva. Los aislados tienen esa letra por hipótesis. Si no hay centros o no hay aristas vale la referencia [EP](EXTERIORES_PESOS.md).

En la posición I, escribamos la fila de una hoja como $P\,[a,U]\,YQ$, donde $a$ es la raíz y $UY$ la base. Al pasar a la hoja siguiente se inserta la anterior antes de $a$ para $-$ y después de la base para $+$. Ninguna de las dos opciones corta la pareja. Los cortes exteriores a la raíz conservan los desplazamientos cero o $w$, y el peso de la raíz se cancela al comparar los prefijos positivos de base. Para $-$, un corte positivo $t$ que usaba el cero satisface $v\le t\le\beta$ porque la primera letra de la base pesa $v$. El avance sustituto $w+v-t$ está entre cero y $w$. Para $+$ ese testigo no se usaba. Esto cubre raíces de peso mayor que todas sus hojas, incluidas las transiciones que cambian de familia. Al abandonar la estrella se agrega un corte de base al liberar la pareja. El paso de raíz a primera hoja es el cierre verificado en [EC, §2](MATCHING_EXTERIORES.md).

## Ronda 2. Orden de estrellas y composición de paquetes

La posición I impone el signo negativo únicamente al salir de una raíz hacia su primera hoja. Si el máximo se toma en una raíz, la salida usa la segunda familia en descenso. Si se toma en una primera hoja, la entrada usa la primera familia en ascenso. Un aislado de máximo puede separar ambos grupos. Los empates admiten ambas elecciones. El cambio puede ocurrir en la primera fila o en la última, pues coinciden las dos palabras completas en el máximo.

Quitar paquetes fijos conserva el mínimo disponible descontando la reserva. El color que era mayor sigue siendo estrictamente mayor, de modo que incluso tras descontar una letra sigue alcanzando al menor. Si hay ordinarios, $m\ge2$. El índice del terminal es 0 o 1 hasta agotar los ordinarios. Un índice al menos 2 requiere $t=h$, de manera que toda comparación que lo involucre con índice distinto sigue el orden de $s$. Los paquetes de masa constante permiten concatenar las comparaciones. Invertir $LS$ para obtener $SL$ invierte también los signos, porque las masas de los dos extremos del paso son iguales en el paquete.

## Ronda 3. Segundo control del §6

El programa genera todos los terminales admisibles dejando $U$ al principio y permutando los bloques restantes. Una pareja pura se abre al ser origen y se conserva cerrada al ser destino. Para cada corte de destino se añaden sus cuatro preimágenes posibles en la retícula de longitud y número de $B$. El conjunto debe cubrir todos los cortes de origen. El programa prueba todas las comparaciones requeridas en cada lista, incluidos empates y ambos sentidos entre 0 y 1. Busca dos listas compatibles con un mismo terminal en $e_*$.

Recorrí los 15 tamaños, los dos colores y todos los índices de cambio. Resultaron 72 casos cortos y 58 largos. Las listas iniciales aportan 160 terminales de entrada corta y 138 de entrada larga, contando las repeticiones entre casos. Se exigieron todas las entradas aplicables a cada terminal de la primera lista, con las mismas listas para cualquier $k$ de la rama.

En el registro las primeras cinco columnas dan $p,r,U,e_*$ y la rama C o L. Siguen las dos listas y una columna de palabras inferiores, ordenadas primero por índice de la primera lista y luego por $j$ creciente. En C se usa $j=0,\ldots,m-1$, añadiendo 1 cuando $r=1<p$. En L se usa $j=m,m+1$ y, dentro de cada valor, los destinos $LS,XX$ en ese orden. La barra vertical separa $V$ de $W$.

## Ronda 4. Entrada y fronteras

Con alguna mixta superior, [EC, §5](MATCHING_EXTERIORES.md) garantiza $k<M$ salvo el caso corto $c=1<b$. En la rama larga, $k\le m+2h-1$ y elegir $j$ por paridad deja $0\le u\le h-1$. La marca inferior del control cae entre bloques enteros. Se verificó directamente el signo positivo de $V$ hacia el terminal y de $W$ hacia el ordinario con el desfase inicial de la marca. Esta condición evita depender de testigos que pudieran cambiar de lado. Para cada $XX$ intercalado abajo, el desplazamiento interior suma cero o $\beta-\gamma$ al inicial cero o $\gamma$. El contacto de la suelta de $C$, si se necesita, se pide dentro de una de las dos partes.

En la excepción corta hay una $B$ entre las dos $C$ iniciales y $k=0$. Se puede borrar primero esa $B$. La cuenta de pares $BC$ deja margen para perder una sola $CC$ porque $c$ es par y hay alguna mixta superior. Al final de ambas entradas queda ventaja $\beta$, apropiada para los ordinarios restantes y los paquetes fijos.

Si no hay mixtas superiores, la frontera de [EC, §7](MATCHING_EXTERIORES.md) funciona aun cuando un color tenga una sola letra. Cuando hay que abrir una pareja de borde en un color par, el punto de la arista excluido del emparejamiento inferior garantiza capacidad suficiente. En los pasos entre hojas el cierre que contiene una raíz de peso grande permanece intacto. Los nuevos cierres solo usan las letras de peso a lo sumo la ventana.

La bajada de la última fila de $B$ tiene los requisitos de EP. La primera fila usa solo unidades y dobles del peso de $C$, como requiere la entrada de [Extremos](EXTREMOS_TIPOS.md), también en rango bajo. Las aristas se pagan con los dos pesos concretos de los centros y el del color común. Así la cuenta por último punto exterior y la pureza se aplican sin reordenar los pesos de los centros.
