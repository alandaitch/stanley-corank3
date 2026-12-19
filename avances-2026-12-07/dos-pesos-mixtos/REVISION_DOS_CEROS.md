# Revisión independiente de dos residuos nulos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable sobre la versión corregida.** Revisé [Dos ceros](DOS_CEROS.md) en papel sin consultar código del autor. Comprobé los casos $D=0,1,2,4$ y los empalmes. Encontré dos bordes en la primera versión, tratados en las rondas 3 y 5. Las correcciones ya incorporadas los cubren.

## Ronda 1. Incidencias y mezcla de filas

En cada color inferior $i$, la desigualdad $2U_i+2P_i+Z\le ab_i$ y la igualdad $b_i=s+2q_i$ dan $2(U_i+m_i)\le\Delta$. Por otra parte $P_B+P_C+3F\le\binom a2$ da $E+3F\le Da/2$. En particular se tiene $d\ge m\ge n$, $D\ge0$ y $f\ge F$.

Con $a\ge2$ y $\Delta\le2a-2$, las disposiciones de la entrada de Dos primeras permiten las $s$ mixtas iniciales, seguidas de parejas puras abiertas. Como los dos inventarios puros son pares, se pueden conservar los lugares de todas esas parejas para las llegadas permanentes. Se cumple $d+\epsilon\le a-1$, por lo que $0\le y\le d$. El número de filas con algún lado liberado es exactamente
$$
 H=\Delta-y=\min(d+n+\epsilon,a-1)\ge\min(E,a-1).
$$
Así $H\ge m$, incluso cuando $E>a-1$. El ahorro de mixtas es $z+2y=\Delta$.

Con $r=d-y$ se tiene $0\le r\le n$. Si $r>0$, los dos conjuntos de $r$ pagos, uno por lado, comparten la última fila y por tanto ocupan como máximo $2r-1$ filas. Es posible marcar esa unión y la primera fila de la zona de $H$ como $BXC$ dentro de las $z=2r+\epsilon$ filas. El resto se completa sin restricciones porque $z\le H$. Si $r=0$ y $z>0$, $z=1$ y basta marcar la primera. En las $y$ filas de $BBCC$ se pierden a lo sumo $m_i-r$ parejas puras por color. Quedan las $d-m_i$ garantizadas. Si un color se paga en los permanentes podemos usar $y=d$, $z=\epsilon$, $H=d+\epsilon$, suficientes para el único lado restante.

El paso $XX$ a $BXC$ y los pasos en ambos sentidos entre $BXC$ y $BBCC$ admiten las dos orientaciones internas de la mixta, pues intercambiar sus letras sin abrirla no altera los cortes. En el salto directo solo es especial el corte interior de $XX$. Una llegada a la derecha permite usar la frontera entre las parejas puras con avance $\beta-\gamma$. Una llegada a la izquierda permite el corte tras la primera $B$ con avance $\alpha-\gamma$ siempre que no esté cerrada la nueva $BB$. Se garantiza mediante un pago de $B$. Toda llegada permanente está a la derecha del prefijo en este caso. Una zona sin pagos que generaría un conflicto se puede mover como cola libre a la derecha.

Si $\Delta=2a-1$, en la entrada con $s-2$ mixtas hay $2q_i+2$ letras puras de cada color. Una frontera entre dos parejas de distinto color existe porque ambos inventarios son positivos y pares. La posible reflexión conserva los contactos. Las primeras $a-1$ filas tienen $s-2$ mixtas y la última $s-1$, en total $as-(2a-1)$. El cambio final usa el orden maestro y, aun descartando esa fila, se alcanzan $d-m_i$ parejas puras.

## Ronda 2. Cero o una capacidad

Para $D=0$ la cuenta da $m=n=F=0$ y se pagan todos los lugares permanentes por pares complementarios. Para $D=1$, $a=2h$ y $q_B+q_C=h-1$. Si $a=2$, solo se puede exigir una pareja de color y cabe en la última fila. Si hay una se tiene $d\ge1$. Para $h\ge2$ existe el lugar permanente del argumento.

En $0<r+2f<h$ las tres capacidades indicadas son distintas y se componen de una pareja complementaria y el centro. La menor es al menos $r'+f$ por $r+r'+3f\le h$. Las otras dos tienen suma $a+r+2f$ y se pueden usar para $f$ pagos internos en su intersección de $h$ filas. Dejan $a+r$ pagos del color correspondiente. Si $r+2f=0$ no se exige nada adicional en el lugar permanente. Si $r+2f=h$, la misma cuenta implica $f=r'=0$ y $r=h$. El uso de $r-1$ produce capacidades $2h-1,h,1$ distintas porque $h\ge2$. El pago restante de capacidad uno cae en la última fila disponible. En los tres casos basta el recuento de un solo lado activo.

## Ronda 3. Dos capacidades y necesidad del ajuste de la caída

Si $m=n=0$, la pareja central de capacidades consecutivas ofrece $\lfloor a/2\rfloor\ge\lfloor a/3\rfloor$ activaciones internas. Si $m>0$, los tres repartos dan $1\le v<w\le a-1$, $w+v\le a$. Con $T=a-E$, la pérdida $w+v-E$ es cero o uno salvo para $m=1,n=0$. Con pérdida uno y $T\ge1$ basta $\lfloor(T-1)/2\rfloor\ge\lfloor T/3\rfloor$. Con pérdida dos, $T$ es par y se comprueba en $2,4$ o se usa $(T-2)/2\ge T/3$ desde seis.

Era necesario explicitar la salvedad de §2 para el pago de un único color. Por ejemplo, con $a=3$, $b=c=s=2$, $\alpha=\beta=2$, $\gamma=1$, se pueden tomar las ternas
$$
 A_1 A_2 B_1,\quad A_3 B_1 B_2,\quad A_1 B_2 C_1,\quad A_2 B_2 C_2.
$$
Ningún par se repite. Entonces $d=2$, $\epsilon=0$, $m_B=1$, $m_C=0$, $U_B=1$. Pagar solo en la última fila obliga a cerrar $BB$ al hacer la conversión con la primera $A$ a la izquierda. El corte viejo 3 no encuentra servidor entre 3 y 5 porque los dos cortes que lo rodean son 2 y 6. Pagar en la fila inversa 2 permite cerrar $BB$ en la última. Esta es una objeción a la primera redacción del calendario, no un contraejemplo a la proposición.

Con $n>0$ y $z=0$ se tiene $d=a-1$. Si $m>n$ las dos capacidades se usan siempre. En el empate la mayor $w=m+1$ podría entrar en la conversión sin pagar. Darla a $C$ garantiza la orientación necesaria.

En los permanentes, para $w\le h$ los dos huecos de la lista ordenada están en la mitad inferior. El índice del miembro menor aumenta cero, uno o dos según el tramo, con incremento uno precisamente para $v\le j\le w-2$. Para $w>h$ la diferencia de indicadores de §3 vale uno precisamente para $v\le j<a-w$. En los dos casos los miembros mayores de pares contiguos con exceso uno difieren en uno. El intercambio produce excesos cero y dos. La suma de excesos originales es $a-w-v$, por lo que quedan exactamente $\lfloor(a-w-v)/2\rfloor$ doses y a lo sumo un uno. Todo par está completo en la última fila. Allí se corrigen los excesos tal como se indica y abrir las activaciones sobrantes no obliga a restituir pagos.

## Ronda 4. Cuatro capacidades

La terna $x>y'>v$ ofrece una pareja a partir de la segunda llegada. En las últimas $H$ filas su número de tamaños impares es la suma alternada truncada de §4. Al pagar un extremo de una fila impar se mantiene el cupo de parejas. En las pares se pierde una. La última es impar y, si se exige un pago en la primera llegada de la zona, esa fila también es impar. En una caída directa con ambos lados activos, $z=0$ y no hace falta reservar simultáneamente la última. La oferta resultante es $y'-\max(0,n-O)$.

- Si $m<h$, las capacidades bajas $b_0,b_0+1$ caben y $\min(v,H)\ge n$. Para $m>0$ basta $3(a-m-1)+2\ge2a-m$, equivalente a $a\ge2m+1$. Para $m=0$ basta $a-2\ge\lfloor2a/3\rfloor$.
- Si $m=h$ y $n<h$, $\min(v,H)\ge n$. Para $n=h$ resulta $H=2h$ y $O=h$. La oferta $h+1$ basta.
- Si $m=h+1$ y $n\le h$ se obtiene $O\ge h$ ya con $H=h+1$. Si $n=h+1$ se tiene $H=2h$ y $O=h+1$. En ambos casos $f\le h$.
- Si $m>h+1$ y $m>n$ se tiene $1\le t\le h-1$ y $f\le\lfloor(a+t)/3\rfloor\le h$. Con $w=t+1$, $n\le a-t-1$ y $n+f\le\lfloor(2a-2t-2+a+t)/3\rfloor\le a-1$. Con $w=f$ se tiene $n+3w\le a+t$ y $w>t$, de donde $n\le a-w$. En ambas ramas $n+f+w\le a+t$. Si $n>O=a-2w+t$ la oferta es $a+t-n-w\ge f$. En caso contrario basta $w\ge f$.
- Si $h+1<m=n\le a-2$, $t\ge2$, el pago que excede el cupo de filas impares cuesta una pareja. Se tiene $t-1\ge\lfloor 2t/3\rfloor$.
- Si $m=n=a-1$, se fuerzan $d=a-1$, $U_i=0$ y $f=0$. Para $\epsilon=0$ la primera llegada paga en $B$ y cubre el salto directo. El pago doble de $C$ en la última fila usa las dos letras distintas de la pareja liberada. Para $\epsilon=1$ la primera fila excepcional con $s-1$ mixtas y las demás con $s-2$ realizan la suma correcta. Las sueltas iniciales están fuera de los permanentes. La $C$ de la mixta que se abre queda disponible para la última llegada. Esto no consume ninguna activación pura exigida.

## Ronda 5. Comprobación de las correcciones

Releí la versión con desempate, salvedad de la caída y caso $a=1$. Ahora se da $w$ a $C$ en el empate de $D=2$ y se contempla expresamente el traslado del pago de $B$ a la fila 2 si $n=0$, $m=1$, $w=d=2$. Así quedan cubiertos los dos conflictos de la ronda 3.

Con $a=1$ solo cabe $D=0$. Se tiene $\Delta=0$ o 1, y $q_i=U_i=m_i=F=0$. La primera versión habría prescrito para $\Delta=1$ una primera fila con $s-2$ mixtas y una última con $s-1$, aunque ambas son la misma fila. La versión actual usa directamente $s-\Delta$ en la única fila y deja las demás letras sueltas, lo que realiza exactamente las cuentas. No quedan objeciones a los casos enunciados.
