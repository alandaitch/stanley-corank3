# Revisión independiente de tres capacidades y demandas altas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [Tres ceros](TRES_CEROS.md) en papel y no consulté código del autor. El argumento utiliza $s\ge2$, $D=3$ y $d\ge m\ge n\ge h$. No requiere que ambos $R_i$ sean cero. Las hipótesis de rango y rectas y los recuentos de pares son los de Paridad inferior.

## Ronda 1. Cuentas y cronología

De $3=a-1-2(q_B+q_C)$ se obtiene $a=2h$, $h\ge2$ y $q_B+q_C=h-2$. La terna de capacidades $x,h,v$ usa el centro y una pareja complementaria. No hay colisiones porque $h+1\le x\le2h-1$ y $v=2h-x\in[1,h-1]$. El resto se distribuye en exactamente $h-2$ pares complementarios. Esto también cubre $h=2$, cuando no hay permanentes.

Para el lado de $M$, $\min(x,d)\ge m$ permite el pago en las filas liberadas. Si $x=d$ se puede reservar esa fila. Si $x>d$, necesariamente $m=n=h=d$, y la letra de capacidad $h+1$ entra una fila antes de la liberación sin pagar. La pareja del color $M$ pierde a lo sumo $m$ de sus $d$ oportunidades puras.

En el segundo lado se deja de contar la pareja pura en cuanto entra $A_h$, aunque en alguna fila las dos letras superiores se emparejen entre sí. Esto deja $d-h\ge d-n$ lugares. Si $m>h$, entonces $3f\le h+v-n\le v$, lo que da simultáneamente $f\le v$ y $h+v-2f\ge n$. Si $m=h$, también $n=h$ y $v=h-1$. La cota $2\lfloor h/3\rfloor\le h-1$ vale por inspección para $h=2$ y por $2h/3\le h-1$ desde tres. En las filas con dos letras superiores hay una pareja interna posible o dos pagos de color disjuntos. Las $f$ parejas internas reducen en $2f$ los $h+v$ lugares de pago. Se pueden elegir $n$ de los restantes sin fijar identidades. Abrir parejas internas sobrantes no crea la obligación de pagar de nuevo.

## Ronda 2. Conversión de las dos mixtas

Para $\Delta\le2a-2$ se puede usar un prefijo de $s$ mixtas seguido de los pares puros, porque los dos residuos iniciales son pares. Reservar las dos primeras deja todos los permanentes a su derecha. Con $\epsilon=1$ la fila $d+1$ es posterior a la inicial y no están todavía $A_h,A_v$. El paso hasta $BXC$ y su salida usan los dos órdenes abiertos del borrador. El bloque intermedio se reorienta sin tocar cortes. La posible llegada exterior en la propia fila $d+1$ no paga allí.

Con $\epsilon=0$, solo hace falta comprobar aparte el corte entre las dos mixtas. Si la letra entra a la derecha, el corte tras $BB$ tiene avance $\beta-\gamma$. La entrada dentro de un par liberado solo puede ser la de $A_h$, con $d=h$. En tal caso $m=n=h$, por lo que el desempate deja $N=C$. La letra se inserta entre las dos $C$, después del corte usado. La masa de las cuatro letras inferiores se conserva y los dos bordes viejos reciben en abierto los desplazamientos cero y $\alpha$ por la inserción interior. Si la llegada es exterior por la izquierda, se tiene $M=B$, $d=x$. El pago de $A_x$ con la primera $B$ garantiza el corte tras esa letra, con avance $\alpha-\gamma$. Los otros cortes se sirven por el orden maestro. El desempate es útil incluso en el borde $h=2$.

## Ronda 3. Déficit máximo y cierres

Con $\Delta=2a-1$, el perfil de $s-2$ mixtas tiene $2q_i+R_i+2$ letras puras por color. Son pares positivas. Se pueden reservar dos parejas contiguas y reflejar la entrada completa si se desea. La única fila con una mixta adicional es la $a-1$, así que la suma es $a(s-2)+1=Z$. Antes de esa fila está la inicial y después hay al menos dos, pues $a\ge4$. Al cerrarse la mixta central aún faltan las dos letras interiores de capacidades $h,v$, dado que $a-1>h$. Si $A_x$ ya paga se limita a una de las dos letras exteriores y es disjunta de la pareja central.

Excluida esa fila, cada lugar reservado tiene $d=a-1$ oportunidades puras antes de descontar los pagos exteriores y la inserción interior. Descontar $m$ y $h$ respectivamente sigue dejando al menos $d-m,d-n$. Las parejas exteriores no usadas en los permanentes aportan $aR_i/2$ por color sin intervenir en las conversiones. Esto alcanza por la cuenta de incidencias. Las aperturas independientes y el resultado de la pila virtual se aplican en las hipótesis declaradas.
