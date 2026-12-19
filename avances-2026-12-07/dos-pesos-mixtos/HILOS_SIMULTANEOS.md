# Agregar simultáneamente puntos de grado uno en el orden por peso

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general de Stanley ni de G1.

Usamos el orden por peso puro y rectas de hasta tres puntos. Fijamos una pila de un lado de un sistema $T$. Todo lo que sigue vale también si se toma en todo momento dominancia de dos lados. El punto más liviano tiene disposición vacía.

Llamamos *alcanzable* a un prefijo de una disposición si le llega un hilo desde el prefijo vacío de la primera disposición. Es el hilo del Hecho 7 del [puente](DOMINANCIA_DE_UN_LADO.md). Cada prefijo del hilo sirve al anterior. Se cuentan tanto el prefijo vacío como el total. Los alcances se calculan avanzando una vez por la pila. Para cada prefijo nuevo solo hay que probar los dos tamaños anteriores posibles.

Un par $a<b$ es libre si ninguna terna de $T$ contiene a ambos. Así $a$ es suelta en $D_b$. Sean $L$ y $R=L\cup\{a\}$ los prefijos justo antes y justo después de $a$ en $D_b$. Decimos que la pila *admite el par* si en la disposición inmediatamente anterior a $D_b$ hay un prefijo alcanzable $P$ al que sirven tanto $L$ como $R$. Por tamaños, $|P|=|L|$. Esta prueba es la de los dos servidores mencionada después de la Proposición 4 del puente. Si $a$ es primera o última, sirve el hilo de los vacíos o el de los totales.

**Proposición.** Sea $F$ cualquier conjunto de pares libres admitidos por una misma pila de $T$. Por cada $ab\in F$, agregamos un punto distinto $z_{ab}$ con única terna $\{a,b,z_{ab}\}$. Los puntos nuevos pueden intercalarse en cualquier orden entre los antiguos, con la única condición de que $z_{ab}$ preceda a $b$. El orden nuevo admite pila del mismo tipo.

Los pares no tienen que ser disjuntos. No se pide que los hilos se hayan elegido compatibles de antemano. Lo importante es que se trate de la misma pila.

## 1. Insertar un punto

Fijamos un par admitido $ab$ y escribimos $z=z_{ab}$. Sea $h$ el centro que sigue a $z$ en el orden ampliado. Tenemos $h\le b$. Denotamos por $Q_i$ los prefijos del hilo que llega a $P$ en el centro anterior a $b$.

- Conservamos las disposiciones anteriores a $z$.
- En $z$ abrimos en letras sueltas todos los bloques de $D_h$, en cualquier orden interno. Si $z$ va primero queda la palabra vacía.
- Desde $h$ hasta antes de $b$ ponemos $z$ después de $Q_i$.
- En $b$ cambiamos la letra $a$ por $[a\,z]$.
- Después de $b$ continuamos desde $R$ por un hilo de servidores en la pila dada. Insertamos $z$ después del prefijo del hilo en cada disposición.

Hasta antes de $b$ vale el Hecho 7. Si $h=b$, la transición a $b$ es la de la Proposición 4. Si $h<b$, la palabra anterior a $b$ tiene los prefijos antiguos hasta $P$ inclusive y los antiguos unidos con $z$ desde $P$ inclusive. En $D_b$ se conservan hasta $L$ y reciben $z$ desde $R$. Para un prefijo estrictamente menor que $P$, todo servidor antiguo está contenido en $L$ por tamaño. Para uno estrictamente mayor, todo servidor contiene $R$. A $P$ lo sirve $L$, y a $P\cup\{z\}$ lo sirve $R\cup\{z\}$. Agregar la misma letra a ambos lados conserva el servicio. Para el paso siguiente se aplica la cuenta de la Proposición 4 desde $R$. Luego vale el Hecho 7.

## 2. Lo que se conserva de los hilos

Todos los prefijos alcanzables de $D_h$ se conservan alcanzables en la palabra de $z$, pues abrir no borra sus bordes y el centro anterior a $z$ es el que antes precedía a $h$. Si $h$ era el primer centro, solo se trata del vacío.

Afirmamos que para $h\le i<b$ cada prefijo alcanzable $X$ de $D_i$ conserva todos sus representantes en la disposición nueva. Si $X\subseteq Q_i$ conserva $X$. Si $X\supseteq Q_i$ conserva $X\cup\{z\}$. En la igualdad conserva los dos.

Para $i=h$, en la palabra de $z$ se alcanza $X$. Este tiene por servidores $X$ o $X\cup\{z\}$, según existan en la disposición nueva de $h$. Para el paso inductivo, sea $j$ el centro anterior a $i$ y sea $Y$ un prefijo alcanzable de $D_j$ servido por $X$.

- Si $X\subsetneq Q_i$, entonces $|Y|\le|X|\le|Q_i|-1\le|Q_j|$. Por inducción se alcanza $Y$, luego $X$.
- Si $X\supsetneq Q_i$, entonces $|Y|\ge|X|-1\ge|Q_i|\ge|Q_j|$. Se alcanza $Y\cup\{z\}$, luego $X\cup\{z\}$.
- En la igualdad elegimos $Y=Q_j$. Se alcanzan los dos representantes.

## 3. Conservar todos los demás pares con segundo punto a lo sumo b

Sea $a'b'$ otro par admitido, con $b'\le b$. Sigue siendo libre. Denotamos por $L',R',P'$ sus dos servidores y su prefijo alcanzable antiguo. Si $b'<h$, nada cambia. En los demás casos la letra $a'$ queda antes o después de la nueva letra $z$ en la disposición del centro $b'$. Esto incluye $b'=b$, pues $a'\ne a$ en ese caso.

Si $b'=h$, el nuevo centro anterior es $z$. Tanto $L'$ como $R'$ son alcanzables ahí por §2, pues ambos lo eran en $D_h$.

- Si $a'$ va antes de $z$, se necesita servir a $L'$ por $L'$ y $R'$. Vale porque $a'<z$ en el orden de pesos: todas las letras antiguas de $D_h$ preceden a $z$.
- Si $a'$ va después, se necesita servir a $R'$ por $L'\cup\{z\}$ y $R'\cup\{z\}$. Vale por la misma razón.

Supongamos $h<b'$ y llamemos $j$ al centro anterior a $b'$. Sea $Q$ el prefijo antiguo justo antes de insertar $z$ en $D_{b'}$. Para $b'<b$ es $Q_{b'}$ y para $b'=b$ tomamos $L$. En ambos casos $|Q_j|\le|Q|\le|Q_j|+1$.

- Si $a'$ va antes de $z$, $R'\subseteq Q$. Entonces $|P'|=|R'|-1\le |Q_j|$. Se alcanza $P'$ por §2, y los servidores $L',R'$ siguen ahí.
- Si $a'$ va después, $L'\supseteq Q$. Entonces $|P'|=|L'|\ge |Q_j|$. Se alcanza $P'\cup\{z\}$ por §2. Sus dos servidores son $L'\cup\{z\}$ y $R'\cup\{z\}$.

En $b'=b$, la segunda posibilidad tiene $L'\supseteq R$ y por eso ambos servidores con $z$ existen a pesar de la pareja. Esto prueba la conservación.

Insertando los puntos de mayor a menor segundo extremo $b$, con cualquier desempate, todas las inserciones siguientes mantienen su hipótesis. En cada paso tomamos el orden inducido por el orden final. Esto prueba la proposición.

## 4. Por qué conviene permitir hilos interiores

El ejemplo del párrafo «Intento de prueba de G1» del puente muestra una dificultad para prescribir una punta. Con $a=3$ y $b=4$ en aquel ejemplo, el par no es libre por la terna $345$. No se puede agregar otra terna por ese par. El siguiente ejemplo es libre.

Sea $T$ sobre $0,\dots,7$ con ternas $026,057,127,136,145,235,467$. El par $37$ es libre. Las últimas palabras son
$$
 W_5=[14],[23],0,\qquad W_6=[02],[13],4,5,\qquad W_7=[05],[12],[46],3.
$$
Ninguna pila de un lado de $T$ tiene 3 primera en $D_7$. Si la tuviera, $D_6$ no podría empezar por 4 ni por 5, pues su prefijo unitario necesitaría dominarse por 3. Si empezase por una pareja, el prefijo de tamaño 2 exigiría quitar la mayor letra a la unión de 3 y la primera pareja de $D_7$. Queda $03$, $12$ o $34$. Ninguno es dominado por $02$, así que $D_6$ debería empezar por $13$. Entonces $D_5$ no puede empezar por 0, porque $1>0$, ni por una pareja porque ninguna de $14,23$ es dominada por $13$. Por inversión tampoco sirve una pila con 3 última.

Sin embargo, sirve
$$
 D_5=0\ [14]\ [23],\quad D_6=[02]\ [13]\ 4\ 5,\quad D_7=[05]\ [12]\ 3\ [46],
$$
precedida de las disposiciones crecientes. En efecto, el corte $3$ de $D_4$ con letras $012$ para llegar a $D_5$ se sirve con $014$. El hilo que llega a $P'=0123$ en $D_6$ puede usar el prefijo de tamaño 2 en $D_4$ y el de tamaño 3 en $D_5$. En $D_7$, tanto $0125$ como $01235$ sirven a $0123$. Así el mismo par permite insertar un punto de cualquier rango anterior a 7 por la proposición.

## 5. Control y revisión

El [control](control_hilos_simultaneos.py) cubre las inserciones de uno y dos puntos privados en todas las pilas iniciales de dos a cuatro puntos, con pares admitidos y rangos autorizados. En cada modo son 384 casos de un punto y 2718 de dos. También comprueba el ejemplo y una muestra de 2359 casos entre los dos modos, hasta doce puntos finales. El [registro](control_hilos_simultaneos.log) separa las dos pruebas. La [revisión independiente](REVISION_HILOS_SIMULTANEOS.md) se hizo sobre el argumento a mano.
