# Todas las marcas en orugas con tamaños impares

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** En [Marcas libres](ORUGAS_MARCAS_LIBRES.md), en adelante ML, se admite cualquier par de tamaños impares positivos $b,c$. No se impone restricción a las marcas de aristas, fuera de las que da la geometría.

En particular las aristas de una misma oruga, incluso las que salen de un mismo vértice, pueden llevar ambas marcas. Los pesos de los centros son arbitrarios en $[\beta,\infty)$ con $\beta\ge\gamma$, los pesos de las clases $B,C$ respectivamente. El matroide es simple de rango tres, las rectas de al menos cuatro puntos están en $C$, no hay ternas con tres centros y el grafo de centros es unión de orugas y aislados. Se concluye que el vector $h$ del dual de la expansión es una O-sucesión pura.

Para $b=c$ se tiene ML y para $b<c$ véase [Exceso de la clase liviana](ORUGAS_LIBRES_C.md). Supongamos $b>c=2n+1$. Usaremos [Cambios de orientación](ORUGAS_LIBRES_B_CAMBIO.md), en adelante CO, y [Dos cambios consecutivos](ORUGAS_LIBRES_B_DOS.md), en adelante DC. Al orientar el camino de cada oruga y las aristas de las hojas como en ML, cada progenitor tiene a lo sumo un hijo interior. Un progenitor **especial** tiene al menos una hoja, todas sus hojas reciben $B$, y tiene un hijo interior de entrada $C$ con al menos una salida $C$. Si $c=1$ no hay especiales y ya basta DC. El objetivo es suprimir la condición (1) de DC cuando varios especiales se suceden.

## 2. Un paso desde el patrón alto

Usamos los patrones $f,K$ de CO, §2, las palabras $D$ de DC, §2, y **solo** las palabras $Y$ de DC, §4, también cuando su centro sea especial. Se usan la misma parte activa con $2n+3,2n+1$ letras y la misma cola fija exterior que en CO. Para entrar a $D$ además del signo $+$ desde $f$ sirve el signo $-$ desde $K$.

En efecto, en un corte interior de longitud $m$ del origen $K$, el exceso $z$ de letras $B$ sobre $C$ es $2,1,0,1$ en los residuos $0,1,2,3$ módulo cuatro, respectivamente. Para el signo $-$ sirve en $D$ la misma longitud con exceso $z$ o $z-2$, o la longitud anterior con exceso $z\pm1$. Por la tabla de DC, §2, todas las longitudes de residuo 1 están presentes. Las longitudes de residuo 2 pueden faltar o valer 2.

- En residuo 0 interior se usa la misma longitud si está, con exceso 0, y si falta se usa la anterior de exceso 1.
- En residuo 1 se usa la misma longitud, de exceso $1$ o $-1$.
- En residuo 2 se usa siempre la anterior, de exceso $1$ o $-1$.
- En residuo 3 se usa la misma longitud con exceso 1 o, si falta, la anterior de exceso 2.

Aquí dos longitudes consecutivas nunca faltan porque los bloques tienen una o dos letras. Los extremos del recorrido conservan longitud y exceso. El argumento vale con todas las $L$ reales cerradas y con cualquier apertura permitida de las $S$.

## 3. Qué exigimos al salir de $Y$

En un paso ordinario de cambio de orientación, un especial en patrón $f$ emite sus hojas a derecha usando $+$, las primeras en patrón $f$ y la última en la palabra $D$ con su reserva $B$ derecha. Desde $D$ se pasa al hijo interior por $Y$ de DC, §4, con reserva $C$ derecha y signo $+$. Leemos en adelante en la orientación opuesta.

La verificación de ese paso y de la salida de $Y$ en DC, §4, solo requiere que el centro de $Y$ tenga dos incidencias $C$ y que **su primer hijo emitido reciba $C$**, a izquierda en la orientación nueva, por la primera fila de la tabla de CO, §2. Ese hijo puede ser un interior adelantado. La palabra $Y$ termina físicamente, en la orientación anterior, en la letra $C$ que permite el cierre. No se exige que $Y$ pase a seguir $f$ tras invertir. Basta la primera transición a la palabra de reserva $C$ izquierda, que sí sigue $f$.

Cuando el centro de $Y$ no es especial, esto ya está garantizado en DC. Recordemos que si tiene una hoja $C$ se la pone primero, y si su único hijo es de marca $C$ también se lo pone primero. Si tiene hojas todas de marca $B$ y solo su hijo interior recibe $C$, al no ser especial ese hijo emite únicamente $B$, de modo que se adelanta según ML, §5.

## 4. Procesar de a dos

Sean $x,y$ especiales consecutivos y sea $z$ el hijo interior de $y$. Se tiene $x\to y\to z$ con ambas marcas $C$ y $z$ emite alguna arista $C$. Para $x$ admitimos $f$ o la situación de $Y$ del §3. Usamos este orden de filas después de $x$:
$$
 y,\quad \text{hojas de }x,\quad \text{hojas de }y,\quad z.
$$

1. Emitimos a $y$ a izquierda en patrón $f$ con reserva $C$. Es el primer hijo de $x$, tal como exige §3 si venimos de $Y$. Emitimos después todas las hojas de $x$ con reserva $B$ izquierda en patrón $K$. Exactamente como en ML, §5, a la primera se entra con $+$, quedando $y$ a la derecha, individual y junto a la parte activa. Las hojas siguientes usan $-$ por fuera de $x$.
2. Pagamos por $y$ a derecha en cada una de sus hojas. La primera comparación inserta a la última hoja de $x$ por la izquierda y usa $-$. Si hay varias hojas de $y$ la primera recibe en patrón $f$ como en ML. Si es la única recibe directamente en $D$ por el §2. El cierre con $y$ es válido en ambos casos. En efecto, si $M$ es la masa activa, el corte eliminado por el cierre en la llegada es $M$ y con signo $-$ solo podía servir al propio $M$. Lo sustituye $M-\beta$, presente antes de la reserva $B$ en ambas palabras. El avance con el peso insertado $w$ se vuelve $w-\beta\ge0$. Los cortes exteriores se sirven como en ML. No se compara el peso de la hoja con el de $y$.
3. Si hay más hojas de $y$, se sigue a derecha con $+$ en patrón $f$ salvo la última, que recibe en $D$ con $+$. En todos los casos la última está ahora en $D$ y se emite a $z$ por $Y$ con $+$, invirtiendo la lectura según §3. Se mantiene a $y$ en el borde del pago hasta $z$ inclusive. La primera hoja de $y$ no obligó a adelantar otro hijo suyo.

Este argumento prolonga el adelanto de ML, §5. Que todas las salidas de $y$ sean $B$ era suficiente en ML. Aquí basta una primera hoja $B$ para iniciar el mismo adelanto y se sabe continuar hasta la arista $C$ final. No quedan pagos aplazados al llegar a $z$. Las hojas que median entre $y$ y su primer hijo son todas de $x$ y no tienen arista con $y$. Cada fila sigue pagando exactamente la arista con su progenitor.

## 5. Paridad de la racha

Desde $K$ se aplica siempre ML a izquierda, aun a un especial. Este caso no exige nuevas palabras. Desde $f$, si toca procesar un especial, contamos los especiales consecutivos a partir de él, en el sentido del camino, hasta el siguiente progenitor no especial. El último especial tiene un hijo interior de modo que el siguiente progenitor existe.

- Si la cantidad es impar procesamos el primero solo, por el paso ordinario del §3. Si es par no hacemos este paso.
- Procesamos todos los restantes de a dos por el §4.

Cada paso, de uno o dos, entrega al siguiente progenitor en $Y$ con la lectura invertida. Si aún quedan especiales en la racha, quedan al menos dos y el §4 empieza por un hijo $C$ como se exigía. Si se agotó la racha, el siguiente progenitor cumple el §3. Por tanto todos los compromisos se satisfacen. Fuera de estas rachas se mantienen ML y CO, incluido el adelanto de ML que solo procesa un interior de salidas $B$ y por eso no omite un nuevo especial.

Se conservan las entradas desde las clases inferiores y entre componentes, los aislados y la cola de CO. Las inversiones de lectura no trasladan los centros exteriores ni la cola. Todos los bloques tienen las masas prescritas por las contracciones y se verificaron las ventanas. La proyección, la serie y la pureza se siguen como en ML. $\square$

[Revisión independiente](REVISION_ORUGAS_LIBRES_B_COMPLETO.md).
