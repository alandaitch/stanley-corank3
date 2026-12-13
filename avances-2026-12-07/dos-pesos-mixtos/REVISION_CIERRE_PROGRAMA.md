# Auditoría del programa de cierre de H

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [CIERRE_H](CIERRE_H.md) y [cierre_h.cpp](cierre_h.cpp). Ejecuté el programa y escribí un [segundo control](control_cierre_h.cpp) sin reutilizar su código. Ambos descartan todas las condiciones necesarias de fallo en el rango de [UMBRAL_H](UMBRAL_H.md). La conclusión abarca un punto de peso propio y todos los demás de peso común. La parte computacional verifica desigualdades enteras.

## 1. Rondas y créditos

En ambos tableros las filas del primer prefijo miden $k$. Si $q$ baja, nunca vuelve a subir. Al aparecer $u_1<k$ se retiran todas las filas de largo $k$ que queden. Esto permite contar tramos finales. Para $t<a$, la primera ronda contada deja menos de $te$ de demanda del primer nivel. El resto del nivel $t+1$ era cero o menor que $u_1$, y su diferencia con el primero no aumentó. Para $t=a$ el pago inicial ya da esa reducción.

En las últimas $l$ rondas cada pago del primer nivel cubre por lo menos el número de filas libres menos uno. Dos retiros por ronda aportan $l^2$. Para cada $j<t$ hay al menos $(l-K_j)^+$ retiros adicionales de la fila de índice $j+1$. El retiro en la ronda número $r$ del tramo aporta $r$ al conteo. Sumar los primeros enteros da (1). Así se usa $K_t-1$ al evaluar un prefijo inicial de longitud $t$.

El crédito común es admisible. Para $2\le i\le a$ vale $v=\beta_i\ge2a+1$. En $c=3(v-1)/5$ la diferencia entre $c+3\binom c2$ y $\binom v2-2v$ vale $(v^2+28v+21)/25>0$. La diferencia aumenta desde allí. La primera ronda no redujo el salto entre demandas internas. Quedan por tanto más de $4a/5$ unidades enteras admisibles de crédito, como exige la §3. En la concentración en una frontera, el incremento antes de truncar es $u-(s+1)d$. Tras la primera truncación ya no aumenta el costo. Esto da el máximo usado en P, incluso con empates o $u<d$.

El margen de cada tablero original es al menos $e-1$. Para una cota entera $F$ el fallo exige $e-1<F$, de donde $e\le F$. La prueba de la fila movida usa directamente su margen $e+w-2$ y conserva la desigualdad estricta.

## 2. Cobertura del tramo corto

En §4.1 supongamos primero que las rectas se cortan. Las secantes que evitan la intersección son distintas. Las nuevas rectas que pasan por la intersección se cuentan aparte. Si las dos iniciales son exteriores, a lo sumo $\min(w,M-1)$ secantes son rayos y se suman al menos $B$ exteriores contando las iniciales. Esto da ambas cotas de (2). Si una inicial es un rayo, todas las secantes son exteriores y se agregan al menos $B$ exteriores. Las rectas disjuntas dan cotas mayores.

Con $S=(J+1)^2$ las bandas comienzan en $E_-=S+B+m(J+1)$. Para cada $B$ son consecutivas y basta $-1\le m\le2J$. El valor común de $E$ excede el final de la banda en $J+1-B$. La monotonía en $E$ permite esa ampliación.

- Si $A\ge M$, vale $m\ge x$ y aumentar $A$ a $M+m$ solo aumenta (4). Aquí $h=L-2$.
- Si $A<M$, vale $A=L$ y $h=J$. Se usa (5) solo con $B<A$. Si $A=M$ se aplica la rama anterior, incluidos los empates.

Revisé el extremo $L=4$. El primer borrador del programa llegaba hasta $y=J-3$. La versión comprobada llega hasta $y=J-2$, como exige la nota. El segundo control recorre directamente $4\le L\le M$. Los dos conteos finales no cambian al incluir el extremo.

Para dos rayos en el índice que impide el pegado se requiere $3i\ge 2J+2-y$. La división entera con dos unidades añadidas calcula el techo. Para tres o más rayos, tras los primeros $B-c$ huecos hay dos posiciones no huecas por separación como mínimo. Esto da los dos valores de $D$. La cota previa $R+J(B-1)$ domina (3). Con $r=\min(x,\lfloor n/D\rfloor)$, la suma de $\min(x,\lfloor j/D\rfloor)$ para $0\le j<n$ es $D\binom r2+(n-rD)r$. El programa sustituye el tope de los primeros $J-b$ índices por $\min(y,c-2)$. Así obtiene (3). Para (4) separa el sumando constante $A-B$.

En (5), $z_2+1$ está disponible al elegir la segunda fila forzada. Es mayor que $z_2$ y no supera $z_1\le k$. El número de filas superiores sigue alcanzando. Si un intervalo incluye la nueva longitud y $r-1$ huecos más, estos son los siguientes por orden. Para $2\le r\le B-1$, entre $z_2$ y $z_r$ hay al menos $(r-2)+\min(r-2,C-3)$ posiciones no huecas. Para $r>B-1$ se deduce $j\ge B+C-6$. Solo en $j=B+C-6,B+C-5$ puede faltar una unidad por índice. De ahí el adicional de dos. Descartar cuando $F_4+2\le S+B-2$ conserva correctamente la igualdad.

También comprobé los dos ensayos de §7. Al omitir los sumandos de (1) en el primero resulta $R=82$ y el par $(F_1,F_4)=(133,132)$. En el segundo, los valores de $K_t-1$ son $11,15,18,21,23,24$. Así $R=71$ y $(F_1,F_4)=(120,121)$. La condición (5) descarta este segundo caso.

## 3. Tramo largo y aritmética

Las bandas largas tienen anchos $J,2J,4J,\ldots$ y se tocan sin superponerse. Para $h<J$ se aumenta $g(b_4,h)$ a $g(b_4,J)$ dentro del máximo. Los $y$ términos añadidos en la suma del cuarto tablero aportan al menos $Jy/2$ sin recurrir a las reservas. Al duplicar esa cota se cancela la posible pérdida $Jy$ del primer tablero. Sustituir $Jx$ por $e-e_0$ da (6). En la banda se debilita su lado izquierdo con $e-e_0\ge mJ$, y se aumenta el derecho con el extremo superior $E$. Se verifica estrictamente la negación de esa condición debilitada.

La búsqueda binaria arranca en un valor admisible. Para $t>1$ es $K_{t-1}-1$, pues el nuevo término se anula allí. En el rango explorado $l-K_j\ge-1$, así que se puede expandir el doble del costo como en §6. El extremo $128J$ es imposible por $l^2<tE$, $E<6J^2$ y $t\le2024$. En las bandas cortas $E\le3(J+1)^2-1$. En las largas $E=2(e_0+mJ)-e_0+J-1<6J^2$.

Cada producto grande queda por debajo de $4\cdot2025(128\cdot2025+1)^2$. Incluso la suma de los valores absolutos de los cuatro términos expandidos cabe en 64 bits con signo. Los productos entre índices de 32 bits también caben. Los índices de las tablas estáticas llegan a 149. En cada banda y para cada $B$ se escribe todo el rango $B\le h\le J$ de la fila anterior de R antes de leerla. La fila cero de R y las sumas vacías de la tabla de huecos quedan en cero.

## 4. Segundo control y ejecución

El [segundo programa](control_cierre_h.cpp) usa diferencias finitas. Llamemos $T_t(l)$ al lado izquierdo de (1) y $l_t=K_t-1$, con $l_0=0$. Al pasar a $t+1$ se añade un término que vale cero en $l_t$ y $l_t+1$. Se conservan el valor y la diferencia primera. Para $l\ge l_{t-1}$ la diferencia segunda hacia delante de $T_t$ es $t+1$. Así se obtiene cada máximo por incrementos, sin búsqueda binaria ni sumas de cuadrados de los $K_j$.

También evalué P por las pérdidas de cada frontera, acumulé las sumas de (3) término a término y recalculé (4) sin la tabla tridimensional. En el tramo largo sumé las cotas antes de simplificar el cuadrado de (6). Con $x=y=0$ en esas expresiones, comparé el doble de la primera más cuatro veces la segunda con $6e-4(e-e_0)$ en el extremo inferior de cada banda.

Ejecuté ambos por la cola, con un tope de 100 segundos por ejecución. Para el original usé C++17 con Clang, optimización de nivel dos y los controles de operaciones indefinidas e índices mediante la opción `-fsanitize=undefined,bounds -fno-sanitize-recover=all`. Para el segundo usé C++17 con optimización de nivel tres. Ambos terminaron con código cero. No hubo avisos de los controles.

| Comparaciones finales | Original | Segundo control |
|---|---:|---:|
| $4\le J<150$ | 13.529.095 | 13.529.095 |
| $150\le J<2025$ | 23.738.536 | 23.738.536 |

Para repetir el segundo control, compilar en esta carpeta con `c++ -std=c++17 -O3 control_cierre_h.cpp -o control_cierre_h` y ejecutar `./control_cierre_h` por la cola. Los conteos son comparaciones después de las podas. No corresponden a una cantidad de matroides.
