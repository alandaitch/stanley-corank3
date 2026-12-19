# Revisión independiente de Máximos locales grandes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Máximos locales grandes](ARBOLES_MAXIMO_LIBRE.md). Revisión matemática sin lectura de programas del autor.

## Primera ronda. Pegado en la rama

Releí [Árboles sin privado, §§4 y 6](ARBOLES_SIN_PRIVADO.md). El primer peso $v$ de la palabra exterior del hijo es al menos $H$ gracias a la hipótesis sobre una letra alta fuera del par. El alcance de los desplazamientos sigue siendo $[-m,H]$ porque solo se cambian pesos de intersecciones. Si llega al final una racha negativa se tiene $s<\tau$, como exige el control de la primera letra del hijo. Ninguna letra de peso mayor que $v$ tiene que adelantarse. La pieza de $A$ recibe el margen de la masa exclusiva de $B$, que es al menos $v$. Se puede por tanto usar el corte construido para $E_U(x)$ incluso si subsisten saltos enormes dentro de la palabra.

La raíz solo necesita las palabras desplazadas. En una bolsa de máximo grande la última escalera admite todas las palabras complementarias en $x$, pues los saltos no superan $K$ y el último corte llega al inicio del intervalo pedido. La primera letra puede ser de peso $K$ ya que en una intersección ambos pesos son a lo sumo $H\le2m<K$. El orden inverso de inserción entrega la otra cara cuando se omiten las dos letras menores, con el mismo primer peso. Vale también con la base inicial monocroma.

## Segunda ronda. El giro al salir de la primera B

Para una bolsa con enlace $BC$ comprobé por separado la primera losa y el traslado del ideal de $C$. En la losa, el mayor prefijo de $C$ tiene masa a lo sumo $(c-1)\gamma$. En el tramo trasladado, la diferencia de los extremos del intervalo requerido en unidades de $\gamma$ es $c-i-j-2\ge1$. Se dispone de los cortes en los dos primeros índices de ese intervalo salvo a lo sumo uno eliminado por una pareja. Para $c=1$ la pieza inicial es vacía. En $b=1$ la única letra intermedia puede ir en una punta de la palabra de $f$. El uso del eje $x$ en la primera inserción deja la cara por $z$ en la escalera inicial de $C$ y las inserciones siguientes en $z$ solo anteponen su peso a esa lista. La proyección en $x,y$ de la última fila se conserva.

## Tercera ronda. Transporte y cupos

El parámetro $k$ y el reparto $h_j$ son los de [Exteriores, §5](EXTERIORES_PESOS.md). Para $J\ge b-1$ se tiene $h_1=1$. La primera mixta permanece en el extremo en el transporte con prefijo común. Comprobé las dos fórmulas según la paridad de $k-s$ de [Revisión de Dos primeras, §5](REVISION_DOS_PRIMERAS.md). En la variante impar con una $C$ intercalada se elimina primero la mixta situada junto a ella. Si solo hay una mixta y $s=0$, el orden explícito $C^{c-1}XB^{b-2}$ la deja en la punta después de retirar la cola de $B$.

Para $J\le b-2$ se tiene $h_1=0$. En los transportes de la nota una $C$ que tenía $j$ letras $B$ anteriores pasa a tener $j$ o $j-1$. La función es no decreciente. Por ello los cortes abiertos se recuperan en la posición o una $\beta$ más adelante y los cortes interiores de parejas superiores se corrigen con el extremo indicado. En la lectura por la izquierda el primer grupo de $C$ conserva al menos una $B$ delante por la hipótesis $s<b$ y el mínimo de dos letras $B$ antes del transporte. El transporte reflejado conserva al menos una $B$ a la derecha en el caso de cola no vacía en $C$. Si no hay $C$ en la cola el extremo ya queda libre. Las $B$ se retiran desde el lado opuesto. Las aperturas indicadas dejan las $C$ emparejables, incluido el contacto de la eventual suelta con la mixta que se libera.

En el caso saturado con la última $B$ individual aparte, el transporte afecta a las otras $p-1$ y no consume un segundo lugar fijo. Al sumar la oferta con $2p$ letras se pierden $\lceil J/2\rceil$ posiciones sobre $(p-1)^2$, y con $2p+1$ se pierden $\lfloor J/2\rfloor$ sobre $p(p-1)$. Insertando el peor $J\le b-2$ se obtienen las cotas indicadas. En el límite $p=5$ basta que el déficit ante la cota de pares sea de a lo sumo dos, pues cada terna cuesta tres pares. Esta prueba solo necesita las condiciones parciales declaradas. El [complemento para BC](BC_COMPLETO.md) da otra salida en el caso saturado y tiene su revisión separada.
