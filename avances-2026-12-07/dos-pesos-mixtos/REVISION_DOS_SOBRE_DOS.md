# Revisión independiente de Dos sobre dos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Verifiqué las 88 casillas del lema de las tres palabras y la prueba de que alcanzan. Revisé la bajada en las filas de la base y el cambio de peso de la letra marcada. No encontré un caso faltante ni una dependencia circular. El alcance es el del §1 de [Dos sobre dos](DOS_SOBRE_DOS.md). Esta revisión incluye un control finito independiente y argumentos para los parámetros sin cota. No leí el programa del autor.

## Ronda 1. Qué hay que pedir en los dos empalmes

Se usan cortes de las palabras en orden de inserción. De $R$ a $P$ entra la última letra corriente de $B$. De $P$ a $Q$ entra $a$. Antes de marcar la segunda entrada, ambos anchos son $\beta$.

Un corte que tiene $x$ letras $B$ y $y$ letras en total pesa $x(\beta-\gamma)+y\gamma$. Así las dos coordenadas de la diferencia de cortes deben estar entre cero y uno para que un mismo testigo funcione incluso en los extremos $\gamma=\beta$ y $\gamma/\beta\to0$. La suficiencia sigue por linealidad. El control emplea estas dos coordenadas directamente y mantiene cerradas todas las $X$.

Verifiqué el sentido de las aperturas. Se exige la comparación más fuerte de la fuente con sus puras abiertas y el destino con sus puras cerradas. Al elegir las parejas puras de $P$ se obtienen a la vez un conjunto de cortes mayor que el mínimo requerido para recibir $R$ y uno menor que el máximo permitido para entregar a $Q$. El argumento no requiere que los cortes testigos en los dos empalmes correspondan a los mismos lugares de $P$.

## Ronda 2. Cobertura de las reducciones

Al quitar $m=\min(k,s,t)$ el mínimo de $b$ y el de $c$ bajan exactamente $m$. En una reducción posterior, para $s>0$ y $k=0$, se tiene $b_0=\max(1,s,t-1)$ y $c_0=\max(s,t)$. Si $s\ge3$ o $t\ge4$, los términos que permanecen invariables después de bajar dos unidades de cada entrada de valor al menos dos ya caben en ambos mínimos reducidos. Quedan $1\le s\le2$ y $0\le t\le3$.

Para $t=0$, $k>0$, $s>0$, los dos máximos son $\max(k+1,s)$ y $\max(k,s)$. Con ambas entradas al menos dos, los dos máximos bajan dos. Si $k=1$ basta $s\ge4$, y si $s=1$ basta $k\ge3$. Quedan las cuatro filas $110,120,130,210$. Con las ocho anteriores dan las doce de la primera tabla. Si un paso extra es posible por sobrantes, cada una de las cinco posibilidades no vacías de la reducción está en la lista de extensiones.

Con $s=0$, si $k\ge t+2$ se pueden bajar $k,b,c$ en dos porque $b-2\ge k-1$ y $c-2\ge k-2\ge t$. Si $t\ge k+4$, se pueden bajar $t,b,c$ en dos porque $b-2\ge t-3\ge k+1$ y $c-2\ge t-2$. Se llega al caso puro o al intervalo indicado de $\rho$. Allí $b_0=k+\max(1,\rho-1)$ y $c_0=k+\max(0,\rho)$, lo que justifica trasladar ambos mínimos por $2u$. En $\rho=-1$ el arranque $k_0\ge1$ evita $t<0$. En $\rho=0$ con $k=t=0$ sirve directamente la palabra pura. El arranque $k_0=2$ sigue siendo válido para el resto de esa paridad.

Al restituir bloques idénticos, la diferencia inicial nula se conserva a la izquierda y la diferencia de una $B$ se conserva a la derecha. Los ocho patrones comprobados incluyen el prefijo común, las cinco extensiones de dos letras de cada clase y las dos de una sola clase. Los cortes sobre las uniones están incluidos. El prefijo añadido a $R$ consiste en mixtas y los sufijos añadidos a $R$ son puros. Por ello la suelta inicial de $C$ sigue siendo inicial o pasa a tocar una mixta. Las demás adyacencias que ya existían se conservan. En la rama sin mixtas se puede dejar la $C$ impar al comienzo del grupo y emparejar las posteriores.

## Ronda 3. Verificación independiente de todas las casillas

Escribí [un verificador propio](rev_dos_sobre_dos.py) que lee las dos tablas del texto y comprueba que incluye una sola vez las 22 filas previstas y sus cuatro columnas. Cuenta letras, parejas máximas por color y grupos impares de $C$ en $R$ después de abrir las puras. Si existe el grupo impar, comprueba que alguno de sus extremos permite la suelta requerida. La elección de la suelta para la bajada no altera los cortes de $R$ con las puras abiertas.

Para la segunda tabla separé prefijo, par repetido y sufijo. Los desplazamientos al entrar en la repetición se deducen de los prefijos. En cada copia los tres vectores aumentan en $(2,4)$ en coordenadas de letras $B$ y letras totales, de modo que las comparaciones de esa copia y del sufijo son independientes de su índice. La condición de contacto se ensayó con cero y una repetición. Con una o más, solo se alarga un grupo de mixtas en $R$.

| Revisión | Cantidad |
|---|---:|
| Casillas de la primera tabla | 48 |
| Casillas de la segunda tabla | 40 |
| Inventarios con el control de la suelta | 128 |
| Inventarios que requieren una suelta $C$ en $R$ | 64 |
| Cortes de la primera tabla | 424 |
| Cortes de prefijos de la segunda | 172 |
| Cortes de ciclos de la segunda | 320 |
| Cortes de sufijos de la segunda | 328 |
| Cortes en extensiones | 56 |

Los totales cuentan ambos empalmes y los extremos de cada pieza, aunque un extremo vuelva a aparecer en la pieza siguiente. Ninguna prueba falló. También rehice a mano las dos casillas comentadas en la prueba. En $013$ con $00$ obtuve avances $\gamma,0,\beta-\gamma,\beta$ y $\beta,\beta-\gamma,\beta,\beta$. En $(-1,2)$ con $00$ llegué al punto con $\beta-\gamma,0$ y verifiqué que se repiten los mismos avances iniciales tras cada copia. La advertencia sobre anteponer siempre $XX/LS/XX$ es correcta porque $2\beta>\beta+\gamma$ y $2(\beta+\gamma)-2\beta=2\gamma>\beta$ bajo las desigualdades indicadas.

## Ronda 4. Descenso desde una fila con varios grupos de mixtas

Consulté [Cinco tipos en tres colores, §2](CINCO_TIPOS_TRES_COLORES.md) y [Dos primeras, §1](DOS_PRIMERAS.md). Solo se usan las desigualdades de la base y las fórmulas de cupos. Las restricciones previas que involucran la primera columna superior en Cinco tipos no se necesitan para esos cálculos. Aquí se hace un empalme nuevo.

Sea $D(j)=bj-\binom{j+1}2$. Se tiene $D(b-1)=\binom b2$ y $D(c)\ge bc/2$ si $c\le b-1$. Esto da $k$ incluso con $b=1$. Para $k>0$, $v=H-D(k-1)$ está en $[1,b-k]$. Si $h_r$ no baja, $r-h_r\ge1$ antes de retirar la letra. Al quitar la suelta $B$, si existe, se mantienen todas las parejas puras posibles. Si todas las $B$ están emparejadas, basta quitar una de una pareja y dejar su compañera suelta. La suelta $C$ que tocaba una $X$ no se separa de ella.

En la primera bajada se libera la $C$ del extremo adecuado de la mixta para emparejarla con la suelta si la había. Las $X$ no tienen orientación interna forzada por los cortes de la tabla. Cuando vuelve a bajar $h_r$, la fórmula exige $r=h_r$ antes del descenso. En adelante no hay ninguna $B$ fuera de las $X$. Al quitar la $B$ de una mixta vecina del único grupo impar de $C$, el nuevo grupo tiene tamaño impar más uno más un tamaño par, que puede ser cero. Si no había grupo impar, se genera uno solo. El descenso no pierde plazas. La condición $k=0$ corresponde a ninguna bajada.

Para $F$ alcanza que $r-h_r=1$ aparezca a lo sumo dos veces, porque $3\lfloor d/2\rfloor\ge d$ salvo en $d=1$. Se obtiene $3\sum_r\lfloor(r-h_r)/2\rfloor\ge3F-2$, suficiente por integralidad. Para $Y$ con $c$ par la pérdida es a lo sumo $H$. Con $c$ impar y $H\le b-1$ la pérdida frente a $b\lfloor c/2\rfloor$ es nula. Con $H>b-1$ la acotan $H-(b-1)$ y por tanto $H-b/2$. Las plazas de los dos tipos son disjuntas y se pueden abrir las sobrantes. La ordenación de letras antes y después de cada retirada da testigos en la misma posición o adelantados en $\beta$. Si un testigo cae dentro de una pareja, se elige su final en el primer caso y su principio en el segundo. El factor que media hasta ese extremo pesa a lo sumo $\beta$.

Como control adicional ejecuté las reducciones para $0\le k,s,t\le12$ y sobrantes iniciales de cero a tres en cada clase. Terminaron 4424 casos en la rama pura y 30 728 en tablas. Para $1\le b,c\le6$ probé todos los $H$ admitidos por las desigualdades y todos los $s,t$ de los dos emparejamientos superiores abstractos. Fueron 4435 bajadas, 22 155 filas de $B$ y 7315 liberaciones de $C$. Verifiqué las ventanas entre filas vecinas y los cupos máximos simultáneos. No hubo fallos. El [registro](rev_dos_sobre_dos.log) recoge los totales. Estos controles adicionales ilustran la inducción. La revisión de las tablas mismas sí cubre todas las entradas de su prueba finita.

## Ronda 5. Identidades, geometría y serie

En $P$ se dispone del número real de mixtas y del máximo de parejas puras de ambos colores. Una vez ajustadas a sus cantidades efectivas, representan las ternas por $a$ que evitan $f$. En $Q$ se cuentan las ternas por $f$ incluyendo todas las que pasan también por $a$. La unicidad de recta por par garantiza que $a$ ocupa una sola posición, en una mixta, en una pura provisional o suelta. Si es suelta se abre el número de parejas necesario antes de escoger esa posición. Las demás letras pueden reasignarse por color. Ninguna condición de la pila virtual pide conservar sus identidades entre palabras.

Cada corte elegido en $Q$ aumenta en cero o en $\alpha-\beta$ al marcar $a$. La hipótesis $\alpha\ge\beta$ mantiene el extremo inferior y el extremo superior pasa de $\beta$ a $\alpha$. Como $\varphi$ entra solo en el espesor final, no se necesita compararlo con los otros pesos.

Revisé [Extremos](EXTREMOS_TIPOS.md) y [Todos los tipos, §2](TODOS_LOS_TIPOS.md). La recepción de la clase $C$ usa solo el ideal dilatado de D′ y una primera fila de unos y doses en unidades de $\gamma$. Si el rango interno es menor que tres se empieza con el vacío. Los soportes externos se cuentan por último punto y se resta una sola caja por cada terna no interna a $C$. No se invoca la existencia de paquetes grandes ni los umbrales de esos dos teoremas. Las rectas de cuatro o más puntos quedan dentro de $C$, exactamente lo necesario para esta cuenta. Concluyo que las dependencias locales bastan para la afirmación entera.
