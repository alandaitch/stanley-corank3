# Revisión de la recta de centros con hasta tres exteriores por otra recta

13 de diciembre de 2026. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

Controlé la [prueba de conjunto](RECTA_TRES_ASINTOTICO.md) y sus empalmes con las notas anteriores. Es una revisión a mano. No se ejecutó una búsqueda de matroides.

## La división por escalas

La negación de la concentración de §2 permitiría tomar índices crecientes con una fracción positiva por debajo de $n/j$. La diagonal cumple la hipótesis de MEZCLA_HUECOS_BANDAS. La división entre margen y ausencia de margen funciona al bajar $\rho$ en las tres cotas simultáneamente. Sin margen, en el intervalo de $\sigma$ entre una constante positiva y $1/5$, separar según $\mu\le2/5$ deja siempre una de las dos holguras. De ahí que la masa bajo $1/5$ sea despreciable. El máximo individual puede seguir siendo proporcional. Por eso hace falta §5.1.

## Composición de las tablas

- Las longitudes del bloque binario de §3 tienen media al menos $n/2$ si el coste llega a $n$. En la suma de las mayores, la media solo sube. Para coste menor, la primera longitud cubre la carga máxima o es el coste completo.
- En el caso con margen, las reservas de ambos lados solo comparten instantes fuera de los bordes y después del primer quinto. Las filas de borde pueden moverse en $o(n)$ posiciones. Las dos longitudes finales ajustan la suma exacta y dan holgura en ambos extremos de la comparación centrada. Si $\tau=0$ y la segunda lista es corta, su longitud mayor cubre la carga mayor porque las demás cargas suman al menos $M-1$. No se exige que esa segunda lista tenga cardinal $M$.
- Verifiqué las extensiones de §5.1 frente a BANDAS_CON_MARGEN y TRANSPORTE_INTERIOR. Sin margen se conserva el máximo admisible $2W$. Los errores en las filas y los bordes se pueden fijar con la misma tolerancia porque solo la cota superior de la última banda dependía del margen adicional. En el transporte se elige el cardinal en el intervalo de la variante sin margen. El coste interior es todavía $o(n^2)$. Con un intervalo de ajuste de longitud proporcional bastan las mismas dos igualdades enteras y la cota de longitud de la otra variante. Otra instancia de Codex controló también este paso por separado.

## Los saltos externos

Sin margen se pueden retirar tantos centros de igual $t$ como una constante previamente elegida. Fuera de las cercanías de los dos extremos de $t/n$ se verificaría la condición de margen. El valor de la constante se fija después de los bordes.

Cuando $D_0/n$ diverge, la primera construcción de §6 da $k$ de orden $\sqrt{D_0}$ y por tanto mucho mayor que $D_0/n$. Separar $R$ deja al menos tantos unos como doses entre los libres del triángulo, ya sea por retirar todos los doses o por $3V'\ge R$. La segunda construcción usa $M=O(D_0/n)=o(S)$. La longitud máxima sobre la lista de $t$ es menor que la mínima sobre la de $s+t$. El redondeo con las dos mitades mantiene estrictamente esa separación. Si $\bar t<S/4$ la lista truncada de tamaño inicial $\lfloor S/2\rfloor$ funciona por comparación con la carga máxima.

En §7 el uso de $n$ columnas libres de carga uno se descuenta una vez del coste libre. El tramo de saltos extra sigue teniendo al menos nueve décimos de ese coste. Las longitudes de las tres regiones, del tramo pequeño, del adicional y de la tabla binaria, no chocan entre sí. Al ajustar el cardinal, si $D_0/n$ diverge el tramo adicional de §6 paga más que el término $2D_0/n$. Si es acotado se paga aumentando la constante de retiro. Se cubren así las dos unidades adicionales del intervalo de TRANSPORTE_INTERIOR.

## Cierre

Las dos unidades izquierdas desde la fila dos dan los comienzos de las ternas de la cadena grande. Los de la pequeña ocurren en las últimas $o(n)$ filas y tienen la reserva derecha. Las dos cantidades de fusiones se descuentan de sumandos distintos. En §4, si hay una cadena de perfil $(1,1)$, su coste aporta al menos una terna y el último piso tiene dos unidades contiguas en el extremo. Las paredes reinsertan solo después de comprobar estas condiciones. Se conservan al menos dos centros en la recta.

No encontré una brecha en el alcance declarado. La prueba invoca los lemas anteriores de bandas y perfiles. No proporciona una cota efectiva para los tamaños finitos.
