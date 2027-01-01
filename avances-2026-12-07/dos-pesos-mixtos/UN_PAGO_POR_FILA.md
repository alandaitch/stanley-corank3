# Tres colores con a lo sumo un pago mixto por fila superior

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y antecedentes

Sea $N$ simple de rango tres con tres clases no vacías $A,B,C$ de pesos enteros positivos $\alpha\ge\beta\ge\gamma$ y tamaños $a,b,c$. Se permiten rectas arbitrarias en $C$. Las demás rectas tienen a lo sumo tres puntos. Escribimos
$$
 P_B=\#AAB,\qquad P_C=\#AAC,\qquad M=P_B+P_C,\qquad F=\#AAA.
$$
**Proposición.** Supongamos $M\le a-1$. Se obtiene una O-sucesión pura para el vector $h$ del dual de la expansión en cualquiera de estos casos.

1. $F=0$, sin otra hipótesis.
2. $a\ge22$, sin otra hipótesis.

La construcción da también un criterio para $a<22$, con el recuento de §6. La primera conclusión es a mano. La segunda requiere una recurrencia finita para los índices 22 a 29. El argumento desde 30 en adelante es por inducción.

**Antecedentes.** [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) cubre $M=0$. [Una AAt](UNA_AAT.md) da una prueba para $M=1$ sin restricción en $F$. El cubo de tres pesos admite los tres pares de colores sin ternas arcoíris. Siete tipos con reserva da condiciones suficientes mediante una separación de filas. [Dos primeras](DOS_PRIMERAS.md) permite todos los tipos para $a$ suficientemente grande. Aquí damos un calendario explícito bajo $M\le a-1$, incluso si hay saturaciones simultáneas. La entrada es la de [Dos primeras](DOS_PRIMERAS.md), con el orden de la primera fila superior que allí se obtiene. No se prescribe ningún orden intermedio.

## 2. Costo de cada pago

Cada fila de $A$ tendrá $x$ parejas $X=[BC]$. Un pago es una pareja $AT$ para $T=B$ o $C$. Elegiremos una etiqueta $0,C,B$ por fila superior según no haya pago o se haga el del color indicado. La primera etiqueta tiene que ser cero. Para $T=B,C$ ponemos
$$
 m_B=b,\quad m_C=c,\quad n_T=m_T-x,\quad Z_T=\#ATT .
$$
En una fila, sin pago de $T$, se ofrecen $\lfloor n_T/2\rfloor$ parejas puras $TT$. Pagar $T$ exige $n_T\ge1$. Cuesta una pareja pura si $n_T$ es par y ninguna si es impar.

Partimos de las cantidades $x$ de las contracciones reales de los $a$ puntos, conservando su suma $\#ABC$. Sea $o_T$ el número de $n_T$ impares y sea
$$
 L_T=\sum_{\rm filas}\lfloor n_T/2\rfloor-Z_T,\qquad D_T=\max(0,P_T-L_T).
$$
Se tiene
$$
 L_T\ge0,\qquad D_T\le\lfloor o_T/2\rfloor. \tag{1}
$$
En cada centro real las parejas $TT$ no usan las letras que intervienen en ternas $AAT$ por ese centro. Al sumar, cada una de estas últimas ternas consume dos letras. Por ello $2Z_T+2P_T\le \sum n_T$. Esto y la disponibilidad de los emparejamientos reales dan (1). Al cambiar la lista de $x$ preservando su suma, la segunda desigualdad de (1) sigue siendo automática. Solo se necesita verificar $L_T\ge0$.

Basta elegir $P_T$ filas distintas que admitan el pago de $T$, al menos $D_T$ de ellas de residuo impar. No se usará una fila para dos pagos.

## 3. Lista de cantidades mixtas

Equilibramos la lista de $x$ por transferencias de dos unidades desde la mayor hacia la menor cuando difieren en tres o más. Se preservan los dos $L_T$ y se termina por descenso de los cuadrados, como en [Tres colores con dos puntos del color inferior](TRES_COLORES_PARES_INFERIORES.md). Quedan a lo sumo tres niveles consecutivos. Ordenaremos las filas por $x$ no creciente.

Para discutir la disponibilidad, llamemos $I$ al color de menor tamaño y $J$ al otro, rompiendo empates libremente. Escribimos $n=m_I-x$. Los niveles de $n$ van en orden creciente. Damos los ajustes a la lista antes de elegir pagos.

**Hueco de dos unidades.** Si los únicos niveles son $p,p+2$, el menor aparece al menos dos veces y ambos colores exigen pagos, sustituimos una copia de cada nivel por dos de $p+1$. Toda capacidad que baje en uno corresponde a un color cuyos residuos eran todos pares. Antes tenía $L_T\ge P_T\ge1$. Por tanto (1) se mantiene. Si no hicimos este cambio y queda ese hueco, o bien la primera fila es la única del primer nivel o bien solo un color requiere pagos.

**Tamaños iguales y mínimo cero.** Si $b=c$ y el mínimo de $n$ es cero, sean $z,o,k$ los números de niveles $0,1,2$ contados con multiplicidad. Si $k+o<M$, sustituimos $h=M-k-o$ pares $0,2$ por $1,1$. Tenemos $h\le z-1$ por $M\le a-1$, y $h\le k$ por $2P_T\le 2k+o$ para ambos colores. La nueva capacidad pura de cada uno es $k-h=2k+o-M$. Alcanza porque
$$
 Z_T\le(2k+o)/2-P_T\le 2k+o-M.
$$
Queda al menos una fila de nivel cero y hay al menos $M$ filas positivas.

**Primera fila impar forzosa.** Si $n$ tiene mínimo impar $p$, las paridades de ambos colores coinciden y $D_B+D_C=o_B=o_C=o$, faltaría una fila impar al dejar libre la primera. En este caso $o$ es positivo y par y ambos $D_T=o/2$. Hay alguna fila par porque $o\le M<a$. Por la amplitud de los niveles, esta fila está en $p+1$.

Si el mínimo aparece una sola vez hay también un $p+2$. Cambiamos $p,p+2$ por $p+1,p+1$. Si aparece al menos dos veces cambiamos $p,p$ por $p-1,p+1$. En ambos casos los niveles son lícitos porque $p\ge1$ y $p+1\le m_I$. Los dos $L_T$ aumentan en uno y los $D_T$ bajan en uno. La primera fila es ahora par. Si aparece un cero, es único. Puede haber cuatro niveles, pero en ese caso el primer nivel consta de una sola fila. Cualquier hueco de dos creado así tiene una sola fila anterior.

## 4. Reparto de pagos

Descartamos la primera fila para los pagos. Si $n>0$ en todas las demás, ambos colores están siempre disponibles. Si $b=c$ y persisten ceros, descartamos todos los ceros. Quedan al menos $M$ filas disponibles por §3.

Con paridades iguales reservamos $D_B+D_C$ filas impares. Hay suficientes por (1) y el último ajuste de §3. Con paridades opuestas reservamos por separado los $D_T$, en conjuntos disjuntos. Una primera fila excluida de entre $o_T\ge1$ impares deja al menos $\lfloor o_T/2\rfloor$. Rellenamos los pagos faltantes en filas libres.

Resta el caso $b\ne c$ con mínimo $n=0$ y más de un cero. Entonces las demás filas de nivel cero solo admiten $J$. Los niveles son $0,1,2$. Llamemos $o,k$ a las cantidades de unos y doses. Se tiene $P_I\le k+\lfloor o/2\rfloor$.

- Si las paridades coinciden, pagamos $I$ en $\min(P_I,o-D_J)$ unos y completamos en doses. Hay bastante porque $o-D_J\ge\lceil o/2\rceil$. Se cubre $D_I$ y se dejan al menos $D_J$ unos libres. Completamos los pagos de $J$.
- Si las paridades son opuestas, pagamos $I$ en $\min(P_I,o)$ unos y completamos en doses. Si se usan todos los unos, cualquier fila restante es impar para $J$. Si sobra algún uno, no se gastó ninguna fila impar para $J$ salvo la primera excluida. En ambos casos hay lugar para $D_J$ y para completar.

Dentro de cada nivel ordenamos primero las filas sin pago, después las que pagan $C$ y por último las que pagan $B$. Si queda un hueco de dos con al menos dos filas antes del salto y un único color requerido, ponemos sus pagos al final de toda la lista. Se puede porque en tal caso solo hay dos niveles, las paridades no cambian y el residuo del color requerido crece. En particular cada salto de dos empieza sin pago o conserva el pago. Una eventual primera fila aislada de §3 ya está sin pago.

## 5. Cambios de fila en cualquier orden de bloques

Partimos de las parejas puras máximas de la fila exigida. Sus bloques no cambiados se mantienen en su lugar relativo. Escribimos $T,U$ para los dos colores inferiores, de pesos $t,u$. Una suelta o una pareja pura de un color solo interviene en estas reglas cuando se la menciona. En cada lugar modificado indicamos la lista de reemplazo. Salvo donde se calcula expresamente, la masa de cada lugar no disminuye y el incremento total es $\alpha$. Así los cortes anteriores de los bordes tienen servidores en sus nuevos bordes. El orden inicial de los lugares es arbitrario.

Una $A$ libre es la que no participa en un pago $AB$ o $AC$. Puede quedar suelta o formar $AA$. Mantenemos intactas las parejas $AA$ y las sueltas libres ya existentes. Las nuevas libres se dejan sueltas salvo indicación contraria.

**Sin variación de $x$.** Si la etiqueta no cambia, insertamos la $A$ libre. Si hay una libre suelta, se puede formar pareja con ella en su sitio. Si se pasa de cero a $T$, alargamos una $T$ suelta a $AT$ o, si no había suelta, cambiamos $TT$ por $T,AT$.

Solo queda pasar de $T=C$ a $U=B$, de modo que $t\le u$. Se cambia $AT$ por $AU$. El residuo puro antiguo de $T$ es $n_T-1$, descontando $AT$. Si era impar, la suelta $T$ se cambia por $TT$. Además se cambia una suelta $U$ por $A$ o, en ausencia de suelta, $UU$ por $U,A$. Los aumentos son $u-t,t,\alpha-u$. Si el residuo puro de $T$ era par, en vez de estos últimos cambios sustituimos la suelta $U$ por $T,A$, o $UU$ por $U,T,A$. Los aumentos son $u-t,\alpha+t-u$.

**$x$ baja una unidad.**

- Si no cambia la etiqueta se conservan los pagos. Según las paridades de las letras puras no afectadas a esos pagos, actuamos así. Si ambas son pares, $X$ se cambia por $T,U,A$. Si solo $T$ es impar, su suelta se vuelve $TT$ y $X$ se vuelve $U,A$. Si ambas son impares se cambia $X$ por $BB$, la suelta $B$ por $A$ y la suelta $C$ por $CC$. Los aumentos en el último caso son $\beta-\gamma,\alpha-\beta,\gamma$.
- De cero a $T$ cambiamos $X$ por $AT$ y la suelta $U$ por $UU$. Si no había tal suelta, $X$ se sustituye directamente por $AT,U$.
- De $T$ a $U$ cambiamos $AT$ por $A,TT$ y $X$ por $AU$. Los aumentos son $t,\alpha-t$.
- De $T$ a cero se ganan dos letras puras $T$ y una $U$. Si no había suelta $U$, cambiamos $AT$ por $A,TT$ y $X$ por $U,A$. Si había suelta $U$ y $t\le u$, cambiamos $AT$ por $A,TT$, $X$ por $UU$ y la suelta $U$ por $A$. Los aumentos son $t,u-t,\alpha-u$. Si había suelta $U$ y $t>u$, cambiamos $AT$ por $AA$, $X$ por $TT$ y la suelta $U$ por $UU$. Los aumentos son $\alpha-t,t-u,u$.

**$x$ baja dos unidades.** Si la etiqueta no cambia, mantenemos el pago eventual. De las dos $X$ retiradas cambiamos una por $BB$ y otra por $CC,A$. Los incrementos son $\beta-\gamma,\alpha+\gamma-\beta$. Solo queda el paso de cero a $T$.

En ese paso, sin suelta $T$, cambiamos una $X$ por $AT$ y la otra por $UU,T$. Si hay suelta $T$ y $u\ge t$, la cambiamos por $TT$ y las dos $X$ por $UU$ y $AT$, en cualquier orden. Si hay suelta $T$ y $u<t$ se necesitan estas disposiciones de [Una AAt](UNA_AAT.md).

- Si la suelta no está entre las dos $X$, en el orden desde la suelta ponemos $TT,UU,AT$. Las sumas parciales de los aumentos son $t,u,\alpha$. En el otro sentido también están entre cero y $\alpha$.
- Si la suelta está en medio ponemos $AT,UU,TT$. Las sumas parciales son $\alpha-u,\alpha+u-t,\alpha$.

El inventario de cada regla muestra que se alcanzan todos los cupos puros calculados. También se pueden abrir parejas para realizar cantidades exactas. Una pareja pura que se mantiene durante varias filas se cierra inicialmente y puede abrirse en cualquier sufijo de su vida. Esto realiza cualquier entero desde cero hasta la duración. No se obliga así a cerrar una antigua pareja abierta en medio de un traslado parcial. Si la regla sustituye una pareja pura antigua y esta se había abierto, los únicos casos son $TT\to T,AT$ o $UU\to U,A$ o $UU\to U,T,A$. El corte entre las dos letras tiene servidor tras la primera letra. Las aperturas nuevas solo añaden cortes. La regla de prefijos de vida sirve igualmente para las parejas $AA$, que una vez formadas no se vuelven a usar en los reemplazos. Los cupos de cada tipo son independientes.

## 6. Capacidad interna

Numeramos las filas $i=0,\ldots,a-1$. Sea $h_i$ el indicador de etiqueta no nula. En la fila $i$ hay $i-h_i$ letras $A$ libres. Sea $f_0=0$. Mantenemos $f_i=f_{i-1}$ salvo si el nivel y la etiqueta coinciden con los anteriores y $i-h_i\ge2f_{i-1}+2$. En ese caso hacemos $f_i=f_{i-1}+1$. Hay una suelta libre para la nueva $A$. No contamos ninguna creación de pareja en un cambio de nivel, ni siquiera la indicada en una regla de §5. Basta abrir esa pareja al crearla. La capacidad total es $\sum f_i$. Así la construcción basta siempre que $F\le\sum f_i$.

Hay a lo sumo tres niveles, salvo el caso de un primer nivel que consiste en la primera fila y otros tres niveles. En ese caso juntamos la primera fila con el siguiente nivel solo para la estimación. La transición hacia $i=1$ nunca podría crear pareja interna. El orden de etiquetas sigue siendo $0,C,B$ dentro del nivel. Por tanto el calendario se codifica con una lista no decreciente de símbolos $j_i\in\{0,\ldots,8\}$ que empieza en cero. Cada nivel usa tres símbolos consecutivos. Se tiene $h_i=\mathbf1_{3\nmid j_i}$ y los incrementos de $f_i$ solo miran si se repite el símbolo.

Por disjunción de pares $3F+M\le\binom a2$. Para todo calendario de longitud $a\ge22$ vale
$$
 3\sum_i f_i+\sum_i h_i\ \ge\ \binom a2. \tag{2}
$$
Damos la recurrencia y todo el cálculo finito para los tamaños necesarios. Para cada símbolo final y número de parejas guardamos el mínimo del lado izquierdo en los prefijos. Del estado $(j,f)$ se permite todo $l\ge j$ hasta 8. En la nueva fila $i$ se actualiza $f$ por la regla anterior y se suma $3f_i+h_i$. La inducción es exacta pues el costo futuro solo depende del estado y el índice.

~~~python
D = {(0, 0): 0}
for i in range(1, 29):
    E = {}
    for (j, f), costo in D.items():
        for l in range(j, 9):
            h = int(l % 3 != 0)
            g = f + int(j == l and i - h >= 2*f + 2)
            v = costo + 3*g + h
            E[l, g] = min(E.get((l, g), v), v)
    D = E
    if i >= 21:
        print(i + 1, min(D.values()) - i*(i + 1)//2)
~~~

| $a$ | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 |
|---|---|---|---|---|---|---|---|---|
| Mínimo menos $\binom a2$ | 3 | 12 | 23 | 33 | 45 | 56 | 69 | 81 |

Para la continuación se tiene $f_i\ge\lfloor(i-9)/2\rfloor$. En efecto, si hubo $d$ cambios de símbolo, se tiene incluso $f_i\ge\lfloor(i-d-1)/2\rfloor$. En un cambio el segundo miembro no sube. En una repetición, si la cota nueva aún no se alcanzaba, cabe crear la pareja, pues $h_i\le1$. Como $d\le8$ se obtiene la primera cota. Para todo índice $i\ge29$ vale $3\lfloor(i-9)/2\rfloor\ge i$. Por tanto al pasar de longitud $i$ a $i+1$ se conserva (2).

## 7. Entrada, serie y límite

El lema de [Dos primeras](DOS_PRIMERAS.md) da la primera fila de $A$ con todas sus parejas puras o con las aperturas pedidas, pues no hay pago en ella. Esa construcción ya recibe la base de $C$ y todas las ternas de $B,C$. Las transiciones de §5 no exigen un orden especial de esa primera fila. En total se pagan las cantidades exactas de $ABC,ABB,ACC,AAB,AAC,AAA$. La pila virtual de [Todos los tipos](TODOS_LOS_TIPOS.md) da la serie, el cierre y la pureza.

La prueba no decide todos los tamaños intermedios con $F>0$. La estimación de (2) considera calendarios que no necesariamente tienen que usarse. No se ha probado que el umbral 22 sea necesario.

[Doce calendarios](DOCE_CALENDARIOS.md) mejora el umbral de la segunda rama a doce mediante un cálculo finito. La [revisión independiente](REVISION_UN_PAGO.md) verificó las reglas de las dos notas y repitió los cálculos con un [programa propio](revision_un_pago.cc). [Registro](revision_un_pago.log).
