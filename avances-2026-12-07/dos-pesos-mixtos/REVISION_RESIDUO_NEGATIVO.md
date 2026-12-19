# Revisión de la pareja permanente incompleta

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una laguna matemática en [Residuo negativo](RESIDUO_NEGATIVO.md) para $R_J=-1$, $2\le s\le\min(b,c)$, $Z>0$ y $0\le as-Z\le2a-2$, bajo las demás hipótesis de la nota. Revisé los dos órdenes de letras, las ventanas y las elecciones temporales de las capacidades, incluidas las prestadas. No consulté código del autor.

## Ronda 1. Inventarios y límites

Como $R_J=-1$, hay $2q_J-1$ letras puras de $J$ al entrar. Esto implica $q_J\ge1$ y deja exactamente $q_J-1$ parejas completas y una suelta. En $T$ la desigualdad $2(U_T+P_T)+Z\le ab_T$ y la paridad impiden $R_T<0$. Por $P_T+P_J+3F\le\binom a2$ se obtiene $D\ge0$ y $a\ge D+3$. Las cantidades $p=m_J$ y $t=m_T$ no necesitan estar ordenadas.

De $2(U_J+p)\le\Delta-a$ se sigue $\Delta\ge a$. Con $a=2h$ resulta $g=d-h$. Con $a=2h+1$ resulta $g=d-h-1$ si $\epsilon=0$ y $g=d-h$ si $\epsilon=1$. El tope $\Delta\le2a-2$ da $g\le h-1$. Por tanto
$$
 0\le p\le g,\qquad d=h+g+\eta\ge h+p,\qquad n=\min(p,t)<h.
$$
Si $\epsilon=1$, el índice $d+1$ es a lo sumo $a-1$, de modo que la fila intermedia sigue a la entrada. Si $R_T=0$, necesariamente $t\le d$. Si $R_T\ge2$ hay una pareja de $T$ disponible para cobros tempranos tras seleccionar sus $q_T$ permanentes.

La primera opción de [Entrada desigual](ENTRADA_DESIGUAL.md) da las posiciones requeridas. Para $J=B$ es $BXXS$ y para $J=C$ es $LXXC$, omitiendo la pareja exterior cuando falte. La suelta $J_3$ no tiene que conservar un contacto con otra pareja pura de $J$. Los demás pares de $J$ ya se gastan en los permanentes completos.

## Ronda 2. Disposiciones I y II

**Disposición I.** $A_w$ queda al exterior de $J_3$. Puede cobrar incluso antes de la liberación. $A_v$ se introduce entre las dos letras de $J$ liberadas y paga en $J_2$. El tramo de $J$ puede estar presente antes de la liberación, pues está al exterior de $XX$ y espera hasta las últimas $d$ filas para pagar en $J_1$. En las filas donde también se usa $J_2$ no hay competencia por la misma letra. Contando conservadoramente la pérdida de las $v$ oportunidades desde que entra la letra interior y las $p$ de los cobros del tramo, quedan $d-v-p\ge g-p$. Si hay salto directo, $v\le h+\eta-1$, por lo que $v<d$ y se puede abrir una pareja más.

**Disposición II con exceso de cero a dos.** En $J_3,A_w,A_v,J_1,W_J,J_2$ los dos pagos permanentes y el eventual pago del tramo tienen tres letras inferiores distintas. Por $w>v$ y $w+v\le a+2$ se tiene $v\le h$ para $a$ par y $v\le h+1$ para $a$ impar. En estos usos de II, $h\ge2$ y el máximo del tramo que separa $J_1$ de $J_2$ es $u\le p+1$ cuando paga. Entonces $u\le h$ y $u<d$. Sin pagos ese tramo está ausente.

El coste conservador en las $d$ activaciones puras es a lo sumo $\max(u,v)$. Hace falta $\max(u,v)\le h+\eta+p$, con una unidad adicional de margen si se necesita abrir $BB$ en el salto directo. Para $p>0$ el margen sigue de $v\le h$ en tamaño par y de $\eta=1$ en tamaño impar con salto directo. Para $p=0$ no existe el tramo interior. Si $v=h$ en tamaño par, el exceso es positivo. Si $v=h+1$ en tamaño impar, la suma es exactamente $a+2$. En ambos casos se omite el pago de $A_v$ o se hace $AA$ en la última fila. Así $J_1J_2$ queda cerrable allí y devuelve una unidad. Para $v$ menor la cota directa ya alcanza.

**Intento de ruptura con $v>d$.** El único caso en los repartos de exceso hasta dos es
$$
 a=2h+1,\quad \epsilon=1,\quad g=p=0,\quad d=h,\quad v=h+1,\quad w=h+2.
$$
La fila $v$ usa $BXC$ y la letra exterior del lado de $J$ es precisamente $J_1$. Leída desde ese lado, la nueva $A_v$ se inserta entre $A_w$ y esa letra exterior. No tiene que abrir la mixta central. Cobra con $J_1$ mientras $A_w$ sigue cobrando con $J_3$. Al pasar a la fila $d$, la mixta intermedia se orienta para dar $BBCC$, preservando $J_1$ y su contacto exterior. No existe $W_J$ que deba introducirse antes de tiempo. Aquí $U_J=0$ por (1). El emparejamiento interno de la última fila sigue siendo posible porque ambas capacidades ya están presentes. Así se alcanza la suma de pagos incluso en el único índice que excede $d$.

## Ronda 3. Ventanas y compatibilidad de la elección del permanente

Con $\epsilon=1$ el orden abierto puede leerse primero como $BCBC$ y luego como $BBCC$ por la orientación de la mixta que queda cerrada en $BXC$. La inserción de $A_v$ en I cuando $v=d$ ocurre justamente al liberar ambas letras, sin alterar su orden relativo. En II la única inserción dentro del par liberado es la del tramo $W_J$, posterior a la conversión.

En el salto directo el corte antiguo entre las mixtas tiene avance $\beta-\gamma$ hasta el final de $BB$ si se inserta por la derecha. Si se inserta por la izquierda se usa el corte tras la primera $B$ liberada, de avance $\alpha-\gamma$. Para $J=B$ quedan comprobadas la apertura adicional y las cotas de §2 de la nota. Para $T=B$ la llegada de su tramo con demanda positiva exige un pago en esa fila. En ausencia de demanda se traslada el tramo a la derecha. Si llega una letra de un permanente completo de $T$ basta cobrar el cierre puro omitido en la pareja de ese permanente en la fila inicial. Ese lugar estaba fuera de la oferta de $aR_T/2+d-t$.

Si $T=B$ y la capacidad $d$ corresponde a un permanente de $J=C$, se coloca ese mismo par en el lugar incompleto. Si otro permanente de $J$ recibe el préstamo, hay por definición al menos dos permanentes del color y el prestado puede ir en una pareja completa. Si el prestado contiene $d$, el control de la disposición II en cada préstamo permite colocarlo en el lugar incompleto. El reparto de capacidades no depende de la posición de los otros permanentes del mismo color. Las operaciones no requieren permutar letras previamente insertadas.

## Ronda 4. Hasta dos capacidades

Para $D=0$ se anulan los dos residuos y $F$. Todos los permanentes son complementarios. En particular, el único tamaño $a=3$ posible se gestiona por I, aunque la segunda llegada coincida con la apertura en un paso por $BXC$.

Para $D=1$, $p+t+3f\le h$. De $p+2f=h$ se seguiría $t=f=0$ y $p=h$, imposible. En el préstamo estricto las tres capacidades $h+p+2f,h,h-p-2f$ son distintas y dejan pares complementarios. La última alcanza para $t$. Se retiran dos pagos por cada uno de los $f$ cierres internos, quedando $a+p$ en el prestado. Si este ocupa el lugar incompleto, la segunda capacidad $h$ entra a tiempo y deja, al faltar el cobro en las últimas $f$ filas, al menos $d-h+f$ lugares puros. La diferencia respecto de $g-p$ es $p+f>0$. En la rama $p+2f=0$ el permanente incompleto es ordinario.

Para $D=2$ la elección y transposición de [Cuatro capacidades, §3](CUATRO_CAPACIDADES.md) conserva la oferta interna y da excesos de cero a dos. El lado de $J$ recibe capacidad a lo sumo $p+1$ si hay demanda. Si $p=0$, la capacidad que no tenga función puede ir a la cola. En $T$ cambiar una de las filas finales por $d$ cuando $d$ es su propia llegada garantiza el corte requerido y no demanda una fila temprana si $R_T=0$. El caso sin residuos usa la pareja central para los cierres internos y deja complementarias para todos los permanentes.

## Ronda 5. Tres capacidades y préstamos

Para $a=2h$ y $m<h$, $m\ge2n$, se tiene $n+f\le h$. El tramo menor dispone de dos letras en $[1,h]$ y puede reservar allí los $f$ cierres separados de sus $n$ pagos. Si es el de $T$ y llega una letra en $d>h$, la sustitución saca un pago de ese intervalo y no reduce la oferta. Para $d=h$ se reserva el pago y se ubican los cierres en las otras filas. Si es el de $J$ se mantienen todos los pagos en $[1,h]\subseteq[1,d]$.

En la rama $m<h$, $m<2n$, se cumple $p<2t$ aun si $p$ resulta ser el mayor, y por tanto
$$
 p+2f\le2h+(p-2t)/3<2h.
$$
Así $w=2h-f>v=p+f$. Como $p>0$ y $1\le f<h$, las prestadas son distintas de sus complementarias y la única coincidencia posible con la capacidad reservada para $T$ es $v=h$. En el reparto sin coincidencia, si el préstamo ocupa la pareja incompleta, $v\le p+h-1<d$. No hay tramo interno de $J$. El coste de $v$ oportunidades deja el margen de una apertura adicional aun con $g=p$.

Si $v=h$ y $f\ge2$, las capacidades corregidas son $2h-f+1,h+1$ con complementarias $f-1,h-1$. Son dos altas distintas, dos bajas distintas y ninguna coincide con $h$. Esto usa $f<h$ y $f\ge2$. El par prestado tiene suma $a+p+2$ y el cierre interno en la última fila deja los $a+p$ pagos requeridos. Ahora la segunda llegada $h+1$ es a lo sumo $d$ porque $p\ge1$. El $AA$ final permite el cierre puro de $J_1J_2$ y la pérdida neta queda en $h\le h+p-1$. En particular, en el borde $p=1,d=h+1$ la llegada puede coincidir con la conversión. En tal caso el sitio de inserción es exterior al par de letras liberadas y el margen sigue siendo válido.

Para $v=h,f=1$ se tendría $p=h-1$ y $3\le3h-p-t\le5$, con $t\le h-1$. Esto obliga a $h=3,p=t=2$. El reparto $3$ para $T$, $4,2$ para $J$ y $5,1$ para el permanente incompleto da los pagos en $1,2$ y $2,3$ respectivamente, con el $AA$ de $J$ en 1. Aquí $d=5$ y el salto directo, si se usa, recibe por la derecha la capacidad 5 cuando $J=C$. Si $J=B$ la disposición I permite la apertura requerida.

Cuando $m\ge h$ necesariamente $t=m$ y $p=n$. Las transposiciones de Cuatro capacidades, §4, dan excesos de cero a dos. Para $p\ge2$ se tiene $u=p$ en el tramo de $J$. Para $p=1$ se tiene $u=2$ y para $p=0$ el par que hace un $AA$ está fuera del tramo. Los dos casos en que el mayor cobra en $2,\ldots,t+1$ necesitan comprobar que la fila más temprana no exceda $d$. Si $t=h$ y $p\ge2$, se cumple $d\ge h+p\ge h+2$. Si $t=a-2,p=h-1$ se tiene $d=a-1$. Para $p\le1,t=h$ la capacidad $h+1$ paga las últimas $h$ veces, con posible sustitución por $d=h+1$. Se conserva el pago necesario en la llegada de $T=B$ sin interferir con los cierres internos.

## Ronda 6. Cuatro o más capacidades y cierre

En $D=4$ y $m\ge h$, el mayor es $T$. La capacidad individual $m$ cabe en la construcción respectiva de Cuatro capacidades. La terna del menor admite todos sus pagos en las últimas $d$ filas por $d\ge h+p\ge2p$. En $0<m<h$, la terna $a-m,a-m-1,m+1$ tiene las últimas $m+1$ filas impares y ofrece $a-m-1$ cierres antes de cualquier traslado. Cuando el menor es $T$ y se necesita sustituir una fila, la pérdida es a lo sumo uno y hay margen porque $a-2m+n-3\ge1$ para $n>0$. Cuando $n=0$ la terna queda sin pagos y puede ir a la cola. Para $m=n=0$ la lista $1,2,a-2,a-1$ ofrece $(a-2)+1=a-1$ cierres.

Para $D\ge5$, los calendarios de cinco, seis y más capacidades se aplican sin sus ramas de dos demandas grandes. En cinco capacidades la rama auxiliar requiere $n>h$, y las dos máximas de los otros casos también contradicen $n\le p<h$. El pago exigible en $d$ para el tramo de $T$ forma parte de los calendarios ordinarios. La cuota de pagos tardíos en $J$ es $\min(d,p)=p$. La de $T$ cubre todos sus pagos si $R_T=0$ y en otro caso hay una pareja exterior para los tempranos.

Verifiqué en una segunda lectura la simplificación de $n\le p<h$, la precisión de las filas del caso $h=3$ y la oferta exacta de $a-1$ cierres con cuatro capacidades sin residuos. Una vez elegidas las inserciones, abrir un $AA$ sobrante no implica reponer los dos pagos omitidos, de modo que siguen libres las letras inferiores contadas para recuperar parejas puras. Los cierres puros se eligen hasta alcanzar exactamente $U_T,U_J$. La entrada y la cuenta de la pila virtual dan la serie y la pureza bajo las hipótesis declaradas.
