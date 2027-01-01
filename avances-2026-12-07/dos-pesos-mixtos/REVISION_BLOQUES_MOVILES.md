# Revisión independiente de los bloques móviles

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [BLOQUES_MOVILES](BLOQUES_MOVILES.md). Revisé a mano la independencia entre pasos, el presupuesto de posiciones y las ventanas, incluido el último bloque.

## 1. Órdenes

Si hay $k$ parejas en $P$, sobreviven al menos $2k-1$ de sus marcas. Por tanto los $k$ índices requeridos existen en $R$ para $k>0$. Hasta el índice $l$ de parejas de $R$, la cota $2B\ge M+5$ absorbe cualquier residuo. En los índices posteriores, las masas individuales de $P$ no aparecen en los prefijos que se piden. Las parejas de $R$ figuran todas juntas allí. Esto permite elegir independientemente el orden de las parejas de cada fila para la transición de salida y el de las individuales para la transición de entrada.

Cuando las marcas de $F_{i+1}$ son una unión de parejas de $F_i$, se igualan las masas de los dos primeros conjuntos de $l$ bloques. A continuación, cada pareja que se abre conserva su masa de marcas hasta la que pierde al pivote siguiente. Esta se ha dejado última. En el caso $l=0$ sigue valiendo la misma regla.

En el segundo criterio, si $H_j<t+1$, ninguna marca de peso al menos $t+1$ queda fuera de los $j-1$ primeros bloques de $R$. Se usa aquí el orden de las individuales por peso de la marca sin su unidad adherida. Las $2j-2$ marcas identificadas de las parejas sin peso próximo a $b$ ocupan todos esos espacios. La pareja de masas $u,v$ deja al menos un miembro en los bloques restantes. Para cada miembro que queda, el otro pesa a lo sumo $b$. Resulta $0\le u+v-b-t\le H_j-t$. El residuo de esa cantidad no la supera.

## 2. Presupuesto

Con $T=r+2$, la cota $n\ge r(D+r+9)$ da $n\ge2T+r$. El uso de $\min(T-1,f_i)$ pisos de prefijo deja $U_i\ge T-2=r$ unidades sueltas en cada piso de marca. En el último piso del prefijo se han abierto todas las marcas. Mientras se usen dos posiciones consecutivas la distancia inicial puede bajar en menos de $2(r-1)$, por lo que queda espacio para ambas partes y el hueco interior. El inicio de cada posición baja y conserva el residuo necesario.

Para una fila con $m\ge1$ bloques, al restar las masas de las $2(m-1)$ primeras marcas ocupantes del último comienzo, la cota de coste hasta allí es $2r+(m-1)(2D+5+2r)$. En el último bloque se gastan a lo sumo $D+3$ unidades. Como $2m\le r$, el total está acotado por $rD-D+r^2+5r/2-2$. Es menor que $n-T$. Cada hueco viene antes de una parte marcada distinta. Alcanza con $r-1$ unidades de paridad si sobran parejas, y con el presupuesto de masa si se agotan. Si no quedan marcas no hay posiciones que reservar.

## 3. Ventanas

Para una pareja fusionada anterior el retroceso es exactamente el residuo del test. El primer tramo nuevo llega al extremo superior del abierto prohibido. Para una individual con unidad, ese abierto mide a lo sumo uno. Si es la primera del bloque, un retroceso menor que dos deja margen por $B\ge5$. Si es la segunda y el bloque nuevo está fusionado, su final alcanza la posición relativa $2B-2\ge M+3$. Si sigue habiendo dos individuales, el retroceso del comienzo del bloque está en $[1,2)$ porque su índice excede $k$. La variación del desplazamiento interior es menor que uno en valor absoluto. Así el segundo inicio retrocede entre cero y tres y la masa nueva basta.

Si desaparece el bloque, la última parte de $P$ con marca era la única de su bloque. Si se pierde la segunda individual pero queda la primera sola, también se está examinando la última parte marcada de $P$. En ambos casos todo corte nuevo posterior a $x$ deja a su derecha solo masa ordinaria, luego es congruente a la masa de $R$. La misma congruencia vale para $x+h-b$. No puede haber tal corte en el abierto de longitud a lo sumo uno. Esto incluye el piso que borra la última marca.

En las regiones ordinarias la capacidad basta porque $rT\le n-7r$ y $n\ge22$. El balance se hace en las masas originales enteras. No se necesita una retícula común de paso uno para los cortes en toda la pila.

## 4. Obstrucción

En el ejemplo de seis marcas, los prefijos en el índice dos son $19.7$ y $19.8$. Dan $\{-0.1\}=0.9$ y la masa mínima pedida es $10.6>9.8$. Al poner primero las individuales de $R$ los dos residuos pasan a cero y $0.1$. El primer pedido queda en $9.7$ y el segundo en $9.8$. Se satisface la ventana de ese paso. El fallo de la primera disposición es del orden impuesto.
