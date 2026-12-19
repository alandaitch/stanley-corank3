# Revisión de Dos marcas con ambos tamaños impares

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para [Marcas impares](MARCAS_IMPARES.md). Revisión en papel sin leer códigos ni registros del autor. El [control independiente](rev_marcas_impares.py) repite las fórmulas y el [registro](rev_marcas_impares.log) contiene 995 comparaciones locales para esta nota y 1438 para Orugas impares. Se ejecuta con Python 3 sin argumentos. Prueba tamaños activos impares positivos de diferencia cero o dos con suma hasta doce. El argumento de esta revisión cubre cualquier tamaño.

### Dominio e inventarios

Se mantienen las hipótesis de Dos marcas y las referencias allí indicadas para una sola marca y para la frontera sin mixtas superiores. El aislado sin letras libres usa un número impar de mixtas porque el resto de las $B$ se consume de dos en dos. Retirar a la cola pares completos de la clase mayor conservando dos letras de exceso mantiene las posibilidades con una reserva de cualquiera de las marcas. Los cierres en la cola, por fuera de las listas de centros, cuestan a lo sumo $\beta$. Las ventanas los absorben por el inicio de cada pareja.

Con $2n+1$ el tamaño menor, al restar las $j$ mixtas las longitudes residuales de cada color tienen la paridad de su correspondiente cantidad inicial menos $j$. Para $P,Q$ se consume fuera de puros exactamente una letra individual, $C,B$ si $j$ es par y $B,C$ si es impar. Para $U,V$ las individuales son $B,C$ con $j$ par y $C,B$ con $j$ impar. En $N$ no hay individuales. Así se alcanzan los máximos de puras tras descontar la reserva, incluso para los índices superiores de cada tabla. En la entrada inferior con $k>0$ par, la $C$ de $P_k$ sigue inmediatamente a $X$. Con $k$ impar no hay $C$ suelta. Para $c=1<b$ y $k=1$, $XB$ tiene dos $B$, una $C$ y ninguna pura exigible. Los casos $b=1$ y $b=c=1$ dan $k=0$. La realización de la base en rango menor que tres se admite en Exteriores con pesos propios, §5.

### Patrón y pasos

La relación $2\Delta d=\Delta z+\Delta m$ da las condiciones de signo del texto. Al faltar una longitud interior por cierre de una pareja se tienen ambos vecinos. Verifiqué los patrones sin abrir las $X$, que nunca se abren. Para $b\ge c$, los tramos $X$ en $P$, $CQ$ y $V$ dan valor cero en longitudes pares. $LS$ desde el residuo 1 recorre $0,1,0,-1$ y $SL$ desde el residuo 3 recorre $0,-1,0,1$. Las letras de los extremos terminan en el valor prescrito, incluido el $2$ final con exceso de $B$. El último paso de 1 a 2 tiene diferencia uno, igual que los pasos del patrón periódico.

Para entrar en $N$ o $NL$, las longitudes pares de residuo 2 conservan el cero. En los múltiplos de cuatro se acepta el valor cero o 2, respetando el extremo final del caso de exceso. Los impares de valor $-1$ suben al cero siguiente y los de valor 1 suben a cero o 2. Para salir, en longitudes pares el patrón de destino conserva o reduce en dos el valor antiguo. Si falta la longitud par se usa el impar anterior con diferencia absoluta uno. Los impares de origen son de valor 1 y admiten el valor del patrón o el cero de la longitud anterior. En $N$ el paso a un índice impar mayor reemplaza tantos $LS$ por $XX$ como indique la semidiferencia. El signo negativo vale en cada copia, incluidos todos los cortes abiertos del origen.

Con exceso de $C$, $CU$ tiene los valores $F$ del texto, mientras que anteponer $S$ traslada el patrón de igualdad dos posiciones y resta dos, dando $G$ desde la longitud 2. El corte inicial y el de longitud 1 concuerdan por separado. La diferencia $F(m)-G(m)$ vale cero o dos, y $F(m+1)-G(m)$ vale uno o menos uno. Esto da las dos transiciones entre patrones con los signos indicados. En $SN$ se reciben los cortes pares de $CU$ con diferencia cero o menos dos y los impares en la longitud anterior con diferencia uno o menos uno. La salida a $SP_s B$ y el paso entre dos $SN$ se reducen al caso de igualdad, con el $S$ abierto de partida sirviéndose por el principio de la pareja para signo negativo.

Los signos libres dentro de cada grupo con reserva permiten la transición obligada de cada raíz a su primera hoja. Las hojas siguientes usan la regla de Estrellas, §2. La entrada, el descenso, la cuenta y la proyección cumplen las hipótesis de las referencias. No encontré objeciones.
