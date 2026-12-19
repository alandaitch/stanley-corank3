# Revisión de tres pesos y punto final con paridades pares

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen.** Favorable para las hipótesis de [Pares y punto final](PARES_Y_PUNTO_FINAL.md). No encontré obstrucciones en el empalme, las capacidades, la descomposición de emparejamientos ni el préstamo excepcional. Revisé el argumento sin leer programas del autor. Incluyo los casos que más podrían afectar la conclusión.

## Ronda 1. Hipótesis y entrada

Los recuentos de pares siguen valiendo al apartar $f$. En particular $2U_i+2P_i+Z\le a b_i$ da $2U_i\le aR_i$ y $\binom a2\ge P_B+P_C+3F$ da $Da/2\ge3F$. Las ternas por $f$ pueden gastar pares adicionales. Esto solo reduce los presupuestos necesarios. La paridad de $b,c,s$ permite retirar dos letras de cada color por grupo $XX$ y otras dos por permanente del color correspondiente. La paridad de las demandas mixtas de $f$ se usa en la formación de aristas azules y en la elección de la letra final.

Comprobé el límite $s=b$, donde $S(b)=S(b-1)$ con $S(t)=bt-t(t+1)/2$. Aun así el mínimo $k$ es a lo sumo $b-1$. Con $s=0$ la hipótesis obliga a $k=0$. Para $k$ par, tras copiar $k/2$ grupos quedan $b-k\ge2$ letras de $B$ para elegir el grupo especial. Para $k$ impar se tiene $s\ge k+1$, por lo que sobra un $XX$ para $CX$. La posición arbitraria del grupo especial es válida. Antes se compara $CCBB$ con $XX$ y después $BBCC$ con $XX$ con ventaja inicial $\beta$. En este segundo caso los tres avances son $0,\gamma,0$. Con $CCB$ especial los avances tras las tres letras son $\beta,\beta-\gamma,\beta$. Con $CX$ son $\beta,\beta$.

Las $C$ puras tienen una suelta solo para $k$ impar, en cuyo caso toca una $X$. Las $B$ puras tienen a lo sumo una suelta. Antes de la primera caída se pueden consumir estas últimas, abriendo de a una pareja si hace falta. Para la segunda caída y siguientes, la fórmula de $h_r$ deja todas las $B$ en mixtas. Al caer junto al único grupo impar de $C$ el nuevo grupo queda par incluso al unirse con otro par. Deshacer una $X$ sin grupo impar crea uno solo. Así no se pierde cupo por tener las $X$ separadas. Verifiqué la aplicabilidad de [Cinco tipos en tres colores, §2](CINCO_TIPOS_TRES_COLORES.md) a los cupos y de [Extremos](EXTREMOS_TIPOS.md) incluso para la base de rango inferior.

## Ronda 2. Capacidades y estructura de los caminos

Para $D=2r$ y $a=2h+1$ las menores de las parejas centrales tienen suma $\sum_{j=0}^{r-1}(h+r-1-2j)=rh$. Para $D=2r+1$, $a=2h$ y $r\ge1$ dan la misma suma y se deja libre $h-r$. En ambos casos alcanza $Da/6$ porque $h\ge1$ y, en el segundo, $3r\ge 2r+1$. Esto incluye los extremos $D=0$ y $D=a-1$ que correspondan. En $a=2$ necesariamente $D=1$ y $F=0$. La oferta es independiente del emplazamiento de los pares porque ambas letras de cada par ocupan lugares consecutivos tan pronto están las dos.

Al apartar $g$ si $a$ es impar, o al agregarlo a la letra reservada si es par, el número de vértices de cada color es exactamente el mismo en los dos repartos. Se pueden identificar las aristas comunes sin exigir identidad física de los puntos. Los tres tipos de arista restantes se reparten en dos conjuntos disjuntos. Si uno usa un solo tipo $xz$, cada arista suya puede tener, en cada extremo, una prolongación del otro reparto hacia $y$ y después nada más. Así se excluyen ciclos y todos los caminos de longitud mayor que tres.

Para las dos aristas de tipos $xy,xz$ verifiqué los cuatro órdenes de pesos de la tabla sumando los prefijos. Si se empatan los máximos, las instrucciones que posponen $z=A$ y anteponen el par ligero cuando $x=A$ son compatibles con las desigualdades débiles. En el camino con dos rojas el primer y tercer avance valen ambos $\max(z-y,y-x)$, entre cero y $\alpha$ por $x\le z$. El central es $z-x$. En el de dos azules verifiqué los cinco avances de cada fila. La separación de un par de $A$ a cada lado de dos $X$ cuando $y=A$ deja al retirar todas las $A$ el grupo $XX$ requerido en la entrada.

La otra separación, cuando $y=C$, requiere mover una $B$. Desde $CCBBCC$ abierto a $[CC][AB][CC]B$ los avances tras los cinco primeros símbolos son $\gamma,0,\alpha,\alpha-\beta,\alpha-\beta+\gamma$. Sirven incluso con ambos $CC$ cerrados arriba. No se había contabilizado el $BB$ para los pagos puros. En cada paso llega una única capacidad. Por tanto dos movimientos de este tipo nunca compiten en la misma fila. Los demás grupos usan el orden maestro a cada lado.

Si $a$ es par, el vértice de $g$ no lleva arista roja. En el camino más largo solo puede estar en el caso con dos azules y $y=A$. Uno de los dos pares de $A$ puede ser el último. Con dos aristas el vértice es $z=A$ y con una azul sola queda al final por el orden de pesos. Aislado se puede posponer sin condición. Retirar la última letra provisional conserva el testigo del corte anterior porque se comparó el par abierto.

## Ronda 3. Préstamo y cierre

En $D=1$, $F>0$ se tiene $h\ge3F$, de modo que $1\le h-2F<h<h+2F\le2h-1$. Se retiran tres capacidades estables en conjunto por complemento, y quedan $h-2$ pares para los otros permanentes. La pareja prestada paga $2h+2F-2F=a$. Si no se separa, cabe hacer los $F$ cierres antes de la última fila. Si todos los permanentes se separan, el grupo elegido no contiene a $g$ y puede ir primero.

Verifiqué por separado los dos órdenes con $[AA]$ en la última fila. Hacia $[AC][BC][AC][BC]$, el orden con $B$ inmediatamente después de $[AA]$ requiere $2\gamma\le\alpha$ en ese corte. Para $2\gamma>\alpha$ se traslada esa $B$ al final. En la transición desde la penúltima fila la segunda $B$ vieja alcanza el final del nuevo $CC$ con avance $2\gamma-\beta$, en $[0,\alpha]$ por $2\gamma>\alpha\ge\beta\ge\gamma$. La $C$ siguiente alcanza el final con avance $\gamma$. Los cortes anteriores se sirven incluso con $AA$ cerrado y los dos $CC$ cerrados. La capacidad uno se agrega en otro grupo a la derecha, también cuando $h=3,F=1$ y ella es precisamente la suelta reservada. No se pierde ninguna oportunidad pura.

La apertura final de puras sobrantes solo añade testigos. La cuenta por último punto exterior de Extremos justifica las series y la pureza con $f$ de cualquier peso positivo. Su peso no interviene en la última ventana.

## Control adicional

Como contraste de las cuentas a mano, formulé de modo independiente las desigualdades lineales de cada transición local. Para prefijos viejos $p$ y nuevos $q$, busqué pesos ordenados enteros positivos que permitiesen algún $p$ tal que para todo $q$ valiera $q<p$ o $q>p+w$, sumando al prefijo nuevo la ventaja inicial correspondiente. También comprobé la diferencia de masas al final. No apareció contraejemplo en las nueve comparaciones de entrada ni en las 55 comparaciones de los caminos y movimientos especiales, incluyendo las seis asignaciones de colores en las reglas con $x,y,z$ y ambos órdenes de los bloques según su masa. Este control es suplementario. Las comprobaciones de prefijos anteriores bastan para la revisión.
