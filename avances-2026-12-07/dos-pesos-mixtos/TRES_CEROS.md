# Apéndice de tres capacidades y dos demandas al menos iguales a la mitad

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Usamos las hipótesis sobre las rectas y la notación de [Paridad inferior](PARIDAD_INFERIOR.md). Suponemos $s\ge2$, $D=3$ y $a=2h$, con $h\ge2$. Ponemos $\Delta=as-Z=2d+\epsilon<2a$ con $\epsilon=0,1$. Sea $m\ge n$ la lista de los residuos $m_B,m_C$. Escribimos $M,N$ para sus colores respectivos. Si $m=n$, elegimos $M=B$, $N=C$.

**Proposición.** Si $d\ge m\ge n\ge h$, el vector $h$ del dual de la expansión es una O-sucesión pura. En particular esto cubre el caso $R_B=R_C=0$, $n\ge h$, pues la cuenta de pares da
$$
 U_i+m_i\le aR_i/2+d,\qquad
 F\le f=\left\lfloor\frac{3h-m-n}{3}\right\rfloor .
$$
Los $R_i$ pueden ser cualesquiera enteros pares no negativos compatibles con esas hipótesis.

## 2. Capacidades

Elegimos
$$
 x=\max(h+1,m),\qquad v=2h-x,\qquad W=\{x,h,v\}.
$$
Se tiene $1\le v<h<x\le a-1$. Todas las capacidades restantes son pares complementarios. Hay $h-2=q_B+q_C$ pares. Se pagan los permanentes de [Mixtas constantes](MIXTAS_CONSTANTES.md) y se dejan íntegras las $aR_i/2$ activaciones de las parejas puras exteriores no elegidas.

Numeramos las filas desde el final. Tras liberar las dos mixtas distinguidas dispondremos de una pareja $BB$ y otra $CC$, en ese orden. La letra $A_x$ de capacidad $x$ se coloca al exterior de la pareja del color $M$, contra la letra más alejada del otro color. Paga $m$ veces en $[1,\min(x,d)]$. Si $d=x$ incluimos ese pago en la fila $d$. Hay lugar porque $x,d\ge m$. En el color $M$ quedan al menos $d-m$ oportunidades de pareja pura en los lugares liberados.

Del color $N$ usamos las dos letras liberadas en orden
$$
 N,\ A_h,\ A_v,\ N
$$
omitiendo las ausentes. Desde la llegada de $A_h$ se renuncia a contar la pareja pura en ese lugar. Como $h\le n$, antes de esa llegada quedan al menos $d-h\ge d-n$ oportunidades. Se tiene
$$
 f\le v,\qquad h+v-2f\ge n. \tag{1}
$$
En efecto, si $m>h$ entonces $3f\le h+v-n\le v$. Si $m=h$ se tiene $n=h$, $v=h-1$, $f=\lfloor h/3\rfloor$ y $2f\le h-1$.

Cerramos $A_h A_v$ en $f$ filas de $[1,v]$. En las demás, cada una de las dos letras presentes puede pagar contra su extremo de color $N$, por separado o ambas simultáneamente. La segunda desigualdad de (1) da al menos $n$ lugares. Elegimos exactamente $n$. Si $F<f$ abrimos el exceso sin reponer pagos.

## 3. La liberación y la entrada

**Si $\Delta\le2a-2$**, usamos [Dos arriba, §1](DOS_ARRIBA.md) para recibir $s$ parejas $X=[BC]$ al principio y después las parejas puras. Elegimos las primeras dos $X$ para la liberación y todos los permanentes quedan a su derecha. En las últimas $d$ filas usamos $B,B,C,C$ con las inserciones de §2. Si $\epsilon=1$ en la fila $d+1$ usamos $B,X,C$ sin pagos sobre esas letras. Esta fila no es la inicial pues entonces $\Delta\le2a-3$. La reorientación interna de la $X$ intermedia permite el orden maestro en ambos pasos, según [Paridad inferior, §4](PARIDAD_INFERIOR.md). Las capacidades $h,v$ solo llegan después de la liberación o en su misma fila.

Si la conversión es directa, queda por comprobar el antiguo corte de en medio de $XX$. Las llegadas en la derecha dejan el corte tras $BB$ con avance $\beta-\gamma$. Esto incluye las llegadas en permanentes, la llegada exterior del color $C$ y la llegada interior a $CC$. La única posibilidad de llegada interior en la conversión es $d=h$, pues $v<h\le d$. Entonces $m=n=h$ y elegimos $N=C$, de modo que esa llegada es precisamente interior a $CC$. Una llegada exterior por la izquierda tiene $M=B$ y $d=x$. El pago exigido deja el corte tras la primera $B$ con avance $\alpha-\gamma$. Para los demás cortes basta el orden maestro fuera del bloque de masa conservada.

**Si $\Delta=2a-1$**, entramos con $s-2$ mixtas. Por [Dos arriba](DOS_ARRIBA.md) se puede reservar una frontera de parejas puras $BB,CC$, reflejando toda la entrada si hace falta. Hay dos letras puras adicionales de cada color, destinadas a estos lugares. En la fila $a-1$, segunda en orden de inserción, cerramos por una única fila las dos letras centrales en $X$. Así se obtiene $a(s-2)+1=Z$. La elección de esa fila evita interferir con los pagos interiores. En efecto $a-1>h$, por lo que ninguna de $A_h,A_v$ está presente todavía. Si $A_x$ paga en esa fila solo usa la letra exterior del color $M$. Se conserva el orden maestro en todas las transiciones.

Aun descontando la fila $a-1$, se tienen $a-1=d$ oportunidades de cada pareja reservada antes de los descuentos de §2. Las disponibilidades puras y los cupos de las capacidades quedan comprobados también en este caso.

Se eligen exactamente $U_i$ activaciones puras entre las disponibles. Las cuentas de la pila virtual y la pureza son las de Paridad inferior. $\square$

[Revisión independiente](REVISION_TRES_CEROS.md).
