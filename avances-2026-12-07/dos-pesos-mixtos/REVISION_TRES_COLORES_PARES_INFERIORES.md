# Revisión de las parejas del color inferior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [TRES_COLORES_PARES_INFERIORES](TRES_COLORES_PARES_INFERIORES.md). No usé enumeración.

## 1. Separar el mínimo

Al transferir dos parejas mixtas desde una cantidad $u$ a otra $v$ con $u-v\ge3$, la suma de cuadrados baja en $4(u-v-2)>0$. La suma y las paridades se conservan. En cada color la capacidad de parejas iguales de la columna donante aumenta en uno y la de la receptora disminuye en uno. Las capacidades siguen siendo no negativas. Las asignaciones de $BB$ y $CC$ son independientes una vez fijadas las cantidades de $BC$.

Separar $r$ parejas comunes deja en la columna $i$ exactamente $(b-r)-(r_i-r)=b-r_i$ letras de $B$ fuera de parejas mixtas, y análogamente $c-r_i$ de $C$. Se conservan las capacidades. El prefijo separado tiene los mismos cortes y longitud en todas las columnas. En el resto las caídas son de a lo sumo dos. La comparación de extremos de [ESCALONES](ESCALONES.md), §2, solo requiere aquí $\gamma\le\beta\le\alpha$. En particular $2\gamma\le\beta+\gamma$, y en la franja derecha solo aparecen $k=1,2$. Por tanto sirve también con empates. Con un solo color restante las grillas omiten a lo sumo un corte consecutivo y con tramo vacío no hay que comparar nada más.

## 2. Entrada y transporte

El último tramo ya no contiene parejas mixtas. En la apertura de la lista completa se obtienen $\lfloor r/2\rfloor$ parejas consecutivas de $C$ en los bloques $B,C,C,B$. La cola de letras $C$ tiene longitud $c-r+(r\bmod 2)$. La suma de las dos capacidades es exactamente $\lfloor c/2\rfloor$, incluso si $r=0$, $r=c$ o $c=1$. Ninguna pareja marcada requiere atravesar una letra de $B$.

En la palabra abierta cada pareja marcada está en un solo corte de la lista de $b$ letras distinguidas. El transporte a la primera composición de $b-1$ en unos y doses conserva el orden y manda todo un corte al mismo lugar. Deja juntas las dos letras aunque se difiera su fusión. Esto incluye $b=1$, con destino único cero. Cada corte nuevo antes de cerrar parejas tiene respaldo en la palabra abierta en $l$ o $l+\beta$, por [CORTES_EN_DOS_SENTIDOS](CORTES_EN_DOS_SENTIDOS.md), §2. Si el respaldo divide una pareja original, en el primer caso se usa su final y en el segundo su inicio. Cada letra pesa a lo sumo $\beta$. Así se obtiene la ventana respecto de la lista original fusionada, como exige [CUATRO_COLORES_SIN_PISO_LIBRE](CUATRO_COLORES_SIN_PISO_LIBRE.md), §2.

Los pisos siguientes conservan la adyacencia por el mismo transporte. Cerrar una pareja solo quita un corte. Escribir $Y=ub+v$ con $0\le v<b$ permite cerrar $u$ parejas desde el comienzo y otra en los últimos $v$ pisos si $v>0$. La cota sobre $Y$ garantiza disponibilidad. El número de ternas internas de $B$ cabe por el conteo de emparejamientos al borrar sus puntos, sin reservar libre el primer piso.

## 3. Proyección y serie

En la última escalera, las coordenadas unitarias de la pieza de $C$ suman a lo sumo $c-3$. El intervalo indicado contiene al menos dos enteros consecutivos entre 1 y $c-1$. Como las partes son unos o doses, alguno es corte, lo que da la inclusión. En rango menor esa pieza es vacía.

El pegado exterior es válido porque ninguna recta mixta usa dos letras de $A$. Cada fusión resta el producto de los tres factores de peso en Tutte. Las parejas de $BB,BC,CC$ en las columnas superiores conservan sus tres totales. En los pisos de $B$ se cuentan separadamente las internas y las de $BCC$. Las piezas de $A,C$ aportan sus geometrías internas. Esto verifica la serie sin identificar las fusiones virtuales con puntos concretos. Las ventanas y las proyecciones dan el cierre y la pureza. La prueba no incluye los tipos $BBC$ ni los que repiten $A$.
