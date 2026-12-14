# Revisión independiente del residuo común

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para la versión corregida de [RESIDUO_COMUN](RESIDUO_COMUN.md). Revisé a mano la prueba, incluida la separación del caso de una marca.

## 1. Corrección y reservas

En el primer intento, con $r=1$, $n$ par y $f_1=n/2$, el prefijo de longitud $T=1$ no pagaba ninguna pareja. La marca pedía $n$ unidades en su piso y solo quedaban $n-1$. Es un caso posible. Basta poner a través de la marca una partición de los ordinarios en parejas y completar las rectas faltantes por pares. El nuevo §2 usa $T=0$ para una marca. Caben las $f_1$ parejas por $2f_1\le n$. El resto de la pila usa la retícula ordinaria y mejora la capacidad. La corrección resuelve el problema.

Para $r\ge2$, con $T=r$, se paga a lo sumo una fusión por marca en cada piso del prefijo. La última fila queda abierta porque $u_i\le T-1$. Todos los intervalos reservados conservan sus extremos durante el prefijo. En su región posterior los cortes son congruentes entre filas. En la última fila cada parte mide a lo sumo $M$ y no impide ningún corte al borrar la primera marca.

En una fila de marca, si $f_i\ge T-1$ se obtiene $U\ge 2(T-1)-T=T-2$ por $2f_i+d_i\le n$. En otro caso basta $n-T-d'\ge n-2r+1$. Por la elección del incompleto y $2B\ge M+2$, solo el último bloque puede tener una marca. Cada hueco entre bloques mide un entero entre cero y $2(D+1)$. Su suma $G$ es a lo sumo $r(D+1)$ y $G+d'\le r(D+2)-1\le n-T$. Con a lo sumo $T-2$ huecos alcanza para las paridades si sobran parejas. Si se agotan alcanza la masa libre.

## 2. Cortes en las filas de marca

Las unidades de cálculo se convierten a pesos originales multiplicando por $w$. La ventana se verifica directamente para los cortes. Un intervalo prohibido de longitud uno en esas unidades podría contener un corte si no se controlase su residuo.

Las parejas fusionadas preceden a los bloques de partes separadas. Para la pareja de masa $h$ en posición $j$ quedan en la fila siguiente al menos $2j-1$ marcas de peso al menos $h-b$. Se necesitan al menos $j$ bloques para ellas. La primera parte del bloque nuevo $j$ alcanza $h-b$ desde el comienzo común. Ningún corte entra en la prohibición.

Una parte con una marca pesa más que $b$ solo si mide $b+1$. Para la primera parte basta que subsista el bloque correspondiente pues empieza igual y su primera parte mide al menos $B$. Para una segunda parte de tamaño $b+1$, también la primera anterior mide $b+1$. En el bloque nuevo completo, el final alcanza $s_j+2B\ge s_j+b+2$. El posible corte interior menos $s_j+b+1$ es entero. Si el nuevo bloque es incompleto, va último y todos los cortes posteriores a su comienzo tienen esa misma congruencia. Por tanto el abierto de extremos $s_j+b+1$ y $s_j+b+2$ queda libre en ambos casos.

Si ya no existe el bloque $j$, el anterior era un último bloque incompleto. En el piso nuevo los $j-1$ bloques son completos. Terminan a más tardar en $s_j$ y su masa total es congruente a $2(j-1)M$ módulo uno. Esa es la clase de $s_j$. Los cortes ordinarios posteriores no pueden caer en $(s_j,s_j+1)$. Para $j=1$ la comprobación usa $s_1=0$ y todos los cortes nuevos enteros. Se cubre así el borrado de la última marca.

## 3. Capacidad y cierre

El paso al sufijo y los interiores del sufijo tienen únicamente unidades y parejas en la retícula ordinaria. Se conserva el último piso de dos unidades sin fusionarlas. La capacidad para ternas libres pierde a lo sumo $rT$ unidades por las reservas y una por paridad en cada piso ordinario. La comparación de §4 se reduce a $n^2/9+n+1\le n(n-1)/6$, equivalente a $n^2-21n-18\ge0$. Se cumple desde $22$.

El balance se aplica directamente a las masas enteras originales. La prueba admite un residuo común cualquiera bajo sus dos cotas. No cubre varios residuos por el mismo control de ventanas.
