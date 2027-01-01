# Revisión independiente de una sola terna con dos puntos de la clase superior

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una laguna en [Una AAT](UNA_AAT.md) bajo las convenciones de [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md), en adelante SC. Se entiende que el matroide es simple de rango tres y se parte en tres clases no vacías, con pesos enteros positivos $\gamma\le\beta\le\alpha$. La única excepción de longitud de las rectas está dentro de $C$. La prueba es virtual. Revisé en papel las ventanas de SC, las de [Pares inferiores](TRES_COLORES_PARES_INFERIORES.md), en adelante PI, y la última transición. No leí código del autor ni ejecuté programas de verificación.

## 1. Reserva de la última fila

Si no hay terna con dos puntos de $A$, basta SC. Si hay una, sus dos centros no pueden usar en otra pareja de sus contracciones al tercer punto, de color $T$. En efecto, se repetiría un par de puntos. En particular $a\ge2$ y en esos dos centros originales $m_T-s_i\ge1$.

Para $V=T,U$ pongo $C_V(s)=\lfloor(m_V-s)/2\rfloor$. Si los dos valores extremos de $s$ difieren en al menos tres, transferir dos unidades del mayor al menor mantiene ambos entre cero y $\min(m_T,m_U)$. La suma de cuadrados baja estrictamente. La paridad de cada fila se conserva y $C_V$ aumenta una unidad en una de ellas y disminuye una en la otra. Por tanto el proceso termina con amplitud a lo sumo dos, conservando las dos sumas de cupos y la suma de mixtas.

Quitar una letra $T$ del inventario puro de una fila cuesta un cupo si $m_T-s$ es par y ninguno si es impar. Si en alguno de los centros originales afectados esa cantidad era par, la demanda de $TT$ ya presenta al menos una unidad de holgura. Se puede elegir como última una fila de mínimo global. El promedio de $s$ es a lo sumo $m_T-2/a$, de modo que en esa fila todavía hay una letra para la pareja $AT$. Si ambas cantidades originales eran impares, tras equilibrar sigue habiendo al menos dos filas con esa paridad. Se elige la de menor $s$ entre esas dos y se conserva la totalidad de los cupos.

En las dos alternativas hay otra fila con valor de $s$ mayor o igual al reservado. Ordenar las otras $a-1$ filas de menor a mayor deja para el último paso una caída de cero, una o dos. El argumento sirve incluso si el mínimo global solo se alcanza en la fila reservada. En ese caso el mínimo que se usa para entrar desde $B$ se vuelve a calcular entre las $a-1$ filas iniciales.

## 2. Sentido de SC y PI

Uso el orden de inserción. Las filas iniciales tienen todas la misma masa inferior sobre $B,C$. A un corte viejo $c$ de esa parte le hace falta un corte nuevo en $[c,c+\alpha]$. En la orientación de borrado de SC se exige que un corte de $P_f$ tenga testigo en $P_e$ con $e\ge f$. Por tanto, para inserción se pasa de $f$ a $e$, en orden **creciente**. El caso más exigente usa la fila de partida con las parejas puras abiertas y la de llegada con las parejas puras cerradas. Las mixtas permanecen cerradas en ambas.

Para controlar una diferencia represento cada prefijo por $(n,j)$, donde $n$ cuenta todas las letras individuales y $j$ las de color $B$. La masa es $n\gamma+j(\beta-\gamma)$. Si ambas coordenadas aumentan cero o uno, la diferencia está entre cero y $\beta\le\alpha$. Se puede ignorar el mismo prefijo de parejas mixtas en las dos palabras.

**PI.** Cuando el número de mixtas que necesita el primer piso de $B$ en borrado no supera el mínimo de las $a-1$ filas, se usa [CT](CINCO_TIPOS_TRES_COLORES.md) para la entrada. Tras separar el mínimo común, las palabras de PI son $C^{q-e}X^eB^{p-e}$ con $X=[BC]$ y $0\le e\le2$. Fuera del tramo de $X$ de la palabra nueva las cuadrículas puras coinciden y basta avanzar, a lo sumo, una letra. En el tramo de $X$ se elige el primer corte nuevo cuyo $n$ alcanza el del corte anterior. Para $0\to1$ los índices antiguos después de $q-1$ y hasta $q+1$ son $q,q+1$. El número de $B$ pasa de $0,1$ a $1,1$. Para $0\to2$ los cuatro índices desde $q-1$ hasta $q+2$ tienen cantidades $0,0,1,2$ y testigos con $1,1,2,2$. Para $1\to2$ se omite el índice $q$, interior de la mixta anterior. Las cantidades restantes pasan de $0,1,2$ a $1,2,2$. Los empates de índice de columna se resuelven avanzando como máximo una letra en una pareja pura.

**SC.** Si hacen falta más mixtas para la entrada en $B$, se usa la tabla completa de SC. Escribo $L=[BB]$, $S=[CC]$. Para cada columna de la tabla siguiente, las cifras sucesivas indican **el índice del bloque de llegada** cuyo final sirve a cada corte propio de partida, en orden. El bloque inicial tiene índice uno. Los extremos coinciden y se omiten. Los índices están referidos a las palabras residuales de SC, antes de reponer el prefijo común. Un guion indica que no existe $P_2$ en esa fila.

| $(p,q,l)$ | $P_0$ | $P_1$ | $P_2$ | $0\to1$ | $0\to2$ | $1\to2$ |
|---|---|---|---|---|---|---|
| $(2,1,1)$ | CL | BX | — | 12 | — | — |
| $(2,2,1)$ | SL | BCX | XX | 123 | 112 | 11 |
| $(2,3,1)$ | CLS | BXS | XXC | 1223 | 1122 | 122 |
| $(3,1,1)$ | BCL | LX | — | 112 | — | — |
| $(3,2,1)$ | BSL | LCX | BXX | 1123 | 1223 | 122 |
| $(3,3,1)$ | BCSL | LSX | BXCX | 11223 | 12234 | 1223 |
| $(3,2,2)$ | BSL | LCX | BXX | 1123 | 1223 | 122 |
| $(3,3,2)$ | BCLS | LXS | BXXC | 11223 | 12233 | 1233 |
| $(4,2,2)$ | LSL | BLCX | LXX | 12234 | 11223 | 1122 |
| $(4,3,2)$ | CLSL | BXSL | XLCX | 122334 | 112234 | 12234 |
| $(4,3,3)$ | CLSL | BXSL | XLCX | 122334 | 112234 | 12234 |
| $(4,4,3)$ | LSLS | BLCXS | LXXS | 1223445 | 1122334 | 112234 |
| $(5,3,3)$ | BCLSL | LXSL | BXLCX | 1122334 | 1223345 | 123345 |
| $(5,4,3)$ | BSLSL | LCXSL | BXXSL | 11233445 | 12233445 | 1223445 |

Para obtener la tabla abrí solo $L,S$ en la partida y elegí el primer final de bloque con al menos la cantidad de letras del corte pedido. En todas las filas las dos diferencias de coordenadas de los testigos son cero o uno. Para $e=f$ basta el final del propio bloque. Las tres extensiones de SC agregan la misma parte pura a las dos palabras superiores. Los cortes interiores de esas extensiones avanzan a lo sumo una letra para cerrar su pareja y el resto se traslada por la misma masa. La entrada desde $B$ mediante $P_0$ se comprueba por separado en la [revisión de Dos primeras, §§1 a 4](REVISION_DOS_PRIMERAS.md). Esta revisión de las columnas usa la tabla de SC, no una sustitución que solo controle $P_0$.

En las primeras $a-1$ filas, la cola de $A$ aumenta en una letra por paso. Su origen no se desplaza. El corte antiguo es un múltiplo de $\alpha$ y la próxima frontera de la nueva composición en unos y doses está a distancia cero o $\alpha$. Esto incluye el extremo final anterior.

## 3. Última transición con todos los cupos puros

Escribo $t,u$ para los pesos de $T,U$, respectivamente, sin suponer un orden entre ellos. Se pasa de $s$ mixtas a $s-j$ y se hace exactamente una pareja $AT$. Si antes había $n=m_T-s$ y $m=m_U-s$ letras puras, en la fila nueva quedan $n+j-1$ y $m+j$ para los cupos puros. Las sustituciones siguientes se hacen sobre bloques cerrados al máximo antes de decidir cuántos se abren. Para cada corte antiguo se toma el final de todo lo que reemplaza al prefijo correspondiente. Basta comprobar que los incrementos parciales estén en $[0,\alpha]$.

- **$j=0$.** Hay $n\ge1$. Si $n$ es impar se alarga la suelta $T$ a $AT$. Si es par se sustituye una pareja $TT$ por $AT,T$. Se consume exactamente un cupo en el segundo caso. El único incremento es $\alpha$.
- **$j=1$.** Hay al menos una $X$. Se la reemplaza por $AT$, con incremento $\alpha-u$. Si $m$ es impar, la suelta de $U$ se convierte en $UU$ con incremento $u$. Si $m$ es par se coloca una suelta de $U$ junto al $AT$ y el incremento conjunto es $\alpha$. Los dos incrementos separados admiten cualquier orden. El cupo de $T$ se conserva y el de $U$ crece uno exactamente cuando $m$ es impar.
- **$j=2$, $n$ par.** Se puede tener $n=0$. Las dos $X$ se sustituyen por $AT$ en una posición y $UU,T$ en la otra. Los incrementos son $\alpha-u$ y $u$. Los $n$ puntos puros anteriores de $T$ conservan sus parejas y el nuevo queda suelto. Se gana un cupo de $U$.
- **$j=2$, $n$ impar.** Se necesita una pareja pura adicional de cada color. Si la suelta $T$ es exterior a las dos $X$ elegidas, de su lado hacia el otro se ponen $TT,UU,AT$. Las sumas parciales de los incrementos en ese sentido son $t,u,\alpha$. Al invertir el orden son $\alpha-u,\alpha-t,\alpha$. Si la suelta está entre los dos bloques y $u\le t$, se ponen $AT,UU,TT$ en ese orden. Las sumas son $\alpha-u,\alpha+u-t,\alpha$, todas admisibles. Si $u>t$, se cambia la suelta por $TT$, una $X$ por $UU$ y la otra por $AT$. Los incrementos $t,u-t,\alpha-u$ son no negativos y suman $\alpha$, con independencia del orden.

Los bloques intercalados sin tocar repiten la última suma parcial. En particular, las verificaciones no necesitan que las dos mixtas elegidas sean vecinas ni que ocupen un prefijo especial.

## 4. Aperturas y empalme de la cola final

Es importante distinguir un bloque que se conserva de uno sustituido. Si se conserva una pareja pura cerrada en las dos filas, no hay corte interior que servir. Si se abre en ambas filas, su corte interior se traslada por el mismo incremento parcial de los dos bordes. Si se cierra en la anterior y se abre en la última se agregan testigos. Esos tres estados dan dos, cero y una activaciones, respectivamente. No se usa el estado abierto antes y cerrado después, que podría perder un corte.

El único bloque puro viejo que puede ser reemplazado es $TT$ para $j=0$. Si se abre en la penúltima fila, el corte a distancia $t$ del comienzo usa el final de $AT$ a distancia $\alpha+t$. No hay desplazamiento previo en ese caso. Abrir parejas nuevas solo agrega cortes. Así, para cada color, las parejas repetidas aportan intervalos enteros $[0,2]$ de pagos y las restantes $[0,1]$. Las sumas cubren todos los enteros hasta la suma de cupos. SC y PI admiten cualquier elección previa, incluso la impuesta por esta prioridad en la penúltima fila. Los dos colores se asignan de forma independiente.

La cola final contiene $a-2$ letras de $A$, igual que la anterior, y su origen se desplaza en $\alpha$. Cada corte antiguo usa el mayor corte nuevo local que no lo excede. La diferencia local es cero o $-\alpha$, con lo que la diferencia global es $\alpha$ o cero. Esta prueba admite elecciones independientes de parejas internas en ambas colas y el caso $a=2$, con colas vacías.

## 5. Capacidad interna y conclusión

La cota $3F+1\le\binom a2$ cuenta los pares internos de $A$ ocupados por las ternas internas y por la terna distinguida. La suma de capacidades de las colas es $k(k-1)$ para $a=2k$ y $k^2-1$ para $a=2k+1$. En el primer caso tres veces la capacidad supera o iguala $\binom a2-1$ por $(k-1)^2$. En el segundo, tres veces la capacidad supera o iguala $\binom a2-3$ por $k(k-1)$. La diferencia de dos unidades se absorbe por integralidad. Para $a=2$ o $3$ la capacidad es cero y la cota obliga a $F=0$.

Cada corrección por una terna se paga una vez. La base de $C$ incluye sus propias rectas largas y admite la primera fila de $B$ por la proyección de [Extremos](EXTREMOS_TIPOS.md), aun en rango bajo. Las ventanas verificadas permiten el pegado puro y la serie es la de la expansión por la identidad de soportes. La prueba no da este resultado para dos o más ternas con exactamente dos puntos de $A$.
