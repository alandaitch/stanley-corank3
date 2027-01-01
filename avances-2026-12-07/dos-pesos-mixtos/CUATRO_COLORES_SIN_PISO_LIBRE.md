# Cuatro colores con ternas internas sin restricción de tamaño

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Hay cuatro clases no vacías $A,B,C,D$, de tamaños $a,b,c,d$ y pesos enteros positivos $\alpha\ge\beta\ge\gamma\ge\delta$. Toda recta mixta de al menos tres puntos es una terna con puntos de tres clases distintas.

**Teorema.** Si las rectas internas de $B,C$ tienen hasta tres puntos, el vector $h$ del dual de la expansión es una O-sucesión pura. Las clases $A,D$ admiten geometría interna arbitraria. No hay restricciones sobre los tamaños de las cuatro clases ni sobre las cantidades realizables de ternas.

En particular, con rectas de hasta tres puntos, se permiten todas las ternas monocromas y todas las de tres colores distintos. Falta el tipo mixto que repite color. La prueba es a mano.

Usamos [CUATRO_COLORES_TERNAS](CUATRO_COLORES_TERNAS.md), abreviada CT, [CUATRO_COLORES_INTERNAS](CUATRO_COLORES_INTERNAS.md), abreviada CI, y [CORTES_EN_DOS_SENTIDOS](CORTES_EN_DOS_SENTIDOS.md), abreviada CS. Vamos a prescindir del primer piso libre aun para una clase colineal de tres puntos o un plano de Fano de siete puntos.

## 2. Entrada con parejas desde el primer piso

Tenemos una palabra $P$ con $k\ge1$ letras de un mismo peso máximo $w$ y otras letras de pesos a lo sumo $w$. Distinguimos las $k$ letras aunque haya empates con las demás. La lista anterior puede fusionar cualquier colección de parejas disjuntas de letras contiguas de $P$.

Queremos retirar una de las $k$ letras y usar en las que quedan **cualquier** composición de $k-1$ en unos y doses, dilatada por $w$. Las demás letras se conservan y pueden tener parejas prescritas disjuntas. Pedimos que los miembros de cada pareja prescrita sean contiguos al quitar de $P$ la **primera** letra distinguida y abrir todas las fusiones anteriores.

**Lema.** Se puede construir la lista nueva con esas masas y con las parejas prescritas, y cada uno de sus cortes $l$ tiene un corte de la lista anterior en $[l,l+w]$.

**Prueba.** Abrimos todas las fusiones de la lista anterior. Vemos $P$ como la lista de $k$ unidades de peso $w$ con las letras restantes intercaladas. El corte $p$ precede a las letras que tienen exactamente $p$ distinguidas antes de ellas. Aplicamos el transporte de CS, §2, hacia la composición elegida. Los cortes están en ambos sentidos porque las dos listas sin intercalaciones tienen partes de tamaños uno o dos en unidades. Elegimos $g(0)=g(1)=0$. Siempre es posible, incluso si $k=1$.

Los miembros de cada pareja prescrita estaban en un mismo corte o a los dos lados de la primera letra distinguida. En este último caso estaban en los cortes 0 y 1. Al transportar se conservan juntos porque la aplicación es no decreciente y se conserva el orden de las letras intercaladas. Podemos fusionarlos.

La prueba de CS da algo más que la ventana. Para cada corte nuevo $l$ hay un corte en la **palabra abierta** exactamente en $l$ o $l+w$. En efecto se conserva el peso intercalado hasta ese corte y el número de unidades anteriores varía en cero o uno. Si el corte elegido ya existía en la lista fusionada sirve. Si dividía una pareja y estaba en $l$, usamos su extremo final. Si dividía una pareja y estaba en $l+w$, usamos su inicio. El salto que se hace en cada caso es el peso de una sola letra, a lo sumo $w$. Así se obtiene la ventana contra la lista fusionada. $\square$

## 3. Composiciones internas

En una clase de $n$ puntos con rectas de hasta tres puntos y $f$ ternas tenemos
$$
 f\le\sum_{r=1}^{n-1}\lfloor r/2\rfloor .
$$
En efecto, en cualquier orden de borrado, cada terna se cuenta en el primer punto que se borra de ella, y sus dos puntos restantes forman una pareja. Son disjuntas en cada contracción. Este recuento se sigue hasta el final aun cuando ya se haya llegado a rango dos.

Podemos repartir las $f$ parejas en composiciones de unos y doses de masas $n-1,\ldots,0$. El orden de partes es libre. En pasos internos valen los dos sentidos de CS. Cada pareja paga la corrección por terna interna. No es necesario dejar sin parejas la lista inicial.

## 4. Aplicación a las cuatro clases

Conservamos las columnas de $A$ de CI, §3, con su cuenta de frecuencias y su pieza de $A$ por [D′](../../continuacion-2026-11-27/informe.md). En la elección de CT, §3, podemos hacer que el primer pivote designado de $B$ sea la primera letra de esa clase en la palabra final abierta. En efecto, si hay un camino excepcional $C,B,D$ lo colocamos al principio como una componente entera. Sus dos extremos se emparejan entre sí y no necesitan ninguna componente vecina. En los demás casos se admitía cualquier primer pivote. En particular quedan marcadas $\min(c,d)$ parejas de $C,D$ que son consecutivas al quitar esa primera letra de $B$.

Para entrar en $B$ aplicamos §2 a la última columna de $A$ con $k=b$ y $w=\beta$. Tomamos la primera composición de $B$ elegida en §3. Transportamos todas las parejas marcadas conservando juntas sus letras, y fusionamos las que se requieren desde el primer piso. Si $Y$ es la cantidad de ternas $BCD$, se cumple $Y\le b\min(c,d)$. Repartimos las $Y$ activaciones sin reabrir parejas, como en CS, §3. Desde el segundo piso de $B$ se usa el transporte ordinario de CS. Las parejas aún abiertas están en un mismo corte y siguen consecutivas hasta su activación.

La última palabra de $B$ está formada solo por letras de $C,D$ con algunas fusiones entre ellas. Aplicamos de nuevo §2 con $k=c$ y $w=\gamma$, sin parejas prescritas entre las letras de $D$. Ya podemos usar la primera composición de $C$ de §3. Durante los demás pisos de $C$ trasladamos las letras individuales de $D$ por CS. Al salir queda la escalera de todas las letras de $D$ sueltas que recibe la pieza de $D$ dilatada.

La verificación de serie de CI, §4, sigue valiendo, pues solo importa el multiconjunto de partes de cada piso. Se pagan todas las correcciones internas de $B,C$ y las $Y$ mixtas. La inclusión en la última columna de $A$ se obtuvo en la primera aplicación de §2. Las ventanas restantes y el pegado de CI dan el ideal puro. $\square$

## 5. Límite de la entrada

Para una primera composición con una parte de tres unidades el transporte puede ser imposible. En la transición de cuatro unidades a una parte de tres, un corte 2 con letras intercaladas no tiene destino. Véase [CS, §4](CORTES_EN_DOS_SENTIDOS.md). El motivo exacto es que las coordenadas 1 y 2 faltan simultáneamente. El ejemplo numérico de CS utiliza una masa intercalada arbitraria. Solo se señala aquí el fallo del transporte prescrito.

[Revisión independiente](REVISION_CUATRO_COLORES_SIN_PISO_LIBRE.md).
