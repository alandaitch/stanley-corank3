# Revisión independiente de una cuaterna por centro

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [UNA_CUATERNA_POR_CENTRO](UNA_CUATERNA_POR_CENTRO.md). Revisé a mano las modificaciones a [RECTAS_LIBRES_ACOTADAS](RECTAS_LIBRES_ACOTADAS.md), [RECTA_TRES_ASINTOTICO](RECTA_TRES_ASINTOTICO.md) y las tablas previas. En particular controlé los recuentos en las ramas con dos paredes ocupadas.

## 1. Paredes y extensión del especial conservado

El coste especial es $6+(s-1)=s+5$. La cuaterna aporta las tres alturas y las parejas los otros $s-1$ unos. Las longitudes de los saltos son $1,2,s+2$. Con el cuatro primero, la última pareja empieza tras $4+2(s-2)=2s$ posiciones si $s\ge2$. Para $s=1$ basta el soporte del cuatro. El refinamiento a dos pares en el cuatro admite hasta $s+1$ pares en el primer ordinario binario de la reinserción. Debe usarse aquí el menor especial de la cadena.

La pared de tres saltos de §2.2 tiene tres unidades en las últimas filas antes de las fusiones. El corte interior que sobrevive en la penúltima fila queda en dos y llega al extremo en tres al pasar a la última. La parte inicial de uno que requiere la cuaterna reservada está incluida en el resto de los unos, de modo que el gasto adicional es $W-6$.

En §2.3, si $D=2s_2+1>s_1+2$, hay exactamente $D-s_1-2$ filas con una unidad anterior al especial. La cantidad es a lo sumo $s_2-1$. Se paga con los pares del especial retirado, sin disminuir el número disponible de cuaternas. Al aparecer la unidad el extremo de la parte anterior avanza $w$. Al desaparecer la unidad ya había un corte en $w$ y el extremo en $w+a$. El nuevo extremo sigue en $w+a$. Como $a<w$ cubre ambos cortes. En estos pasos el estado que se entrega tiene ahora el salto de longitud $D$ en vez del de longitud $s_1+2$. Se conservan los otros dos. El primer índice de la extensión es positivo porque $D\le n-1$. La pared llega a los tamaños requeridos incluso si solo se reinsertan perfiles $(1,1)$.

## 2. Coste positivo y bloques grandes

En §4.1, $L$ es constante en la subsucesión y las longitudes elegidas para los binarios superan $n/2$ desde cierto índice. Las $L$ mayores cargas quedan mayorizadas, también al completar con cargas libres de uno. Se gastan los $B$ unos de los binarios exactamente una vez.

Si hay menos de dos activos en §4.2, los dos centros del núcleo pueden ir en columnas reservadas. Los saltos de cada una tienen longitud a lo sumo $2n/3$. Para el ordinario se usa $t+s\le2n/3$, para el especial $s+2\le n/2+1$. Su coste conjunto es $O(n)$. En esa rama el fondo inicial es de orden $n^2$ y admite columnas artificiales grandes aun tras la reserva. Si las dos paredes exigían longitud $n-1$ a la vez, los especiales de máximo $s=n/2-1$ se refinan a $n/2$ pares. Solo esos especiales pasan a la cadena binaria. La pared opuesta queda con una necesidad estrictamente menor. Las seis longitudes prescritas son distintas. Cada cuaterna reservada corresponde a un centro retirado distinto.

En §4.3 se descuentan las ternas y cuaternas reservadas antes de calcular el fondo y el triángulo. De $R$ solo se gasta el complemento de unos de esas paredes. La reserva del especial retenido como columna no se convierte en partes libres. La sustitución de hasta tres longitudes de la izquierda por longitudes mayores evita sus saltos y se financia con a lo sumo $3n$ unos. Los cambios aumentan las sumas por fila y el lema binario permite pagar la diferencia con columnas de carga uno.

Se pueden elegir los bordes y las sustituciones sin tocar las dos paredes ni las columnas reservadas. Las longitudes para los pasos nuevos hacia atrás tienen una región de tamaño proporcional a $n$ antes de los bordes y de los saltos del intervalo $[1,K]$. El gasto de las paredes y los binarios es a lo sumo $(6+L)n$, el de las sustituciones iniciales a lo sumo $3n$ y el de los ajustes de borde en ambos lados a lo sumo $4bmn$. La cota de $D_0$ permite cubrir todo esto con $R-2V_{\rm ext}$ unos. Tras la pérdida de paridad quedan al menos $(R-(L+10+4bm)n)/2$ posiciones para doses. Alcanzan para $V_{\rm ext}\le\lceil(R+Jn)/3\rceil$.

El estado de la derecha puede coincidir con el de la izquierda en saltos de la reservada derecha. Esos instantes superan $n/4$. Hasta allí la diferencia $k_r$ no baja. Después se usa $\min(r,n-1-K)+O(1)$, positiva desde cierto índice pues $K/n\to\beta<1$. Los extremos $A$ y $A+k$ conservan incrementos cero o uno. Se puede aplicar la tabla de bandas.

## 3. Concentración sublineal y fondo pequeño con margen

La pared derecha de §5 consume tres saltos superiores y menos de $3n$ unos además de la cuaterna reservada. La longitud inicial de las franjas pasa a $n-4$. La cadena de activos de la izquierda conserva los doses de arranque. Con $F'\ge(10^6-2)Jn$ se cumple $(F'-11001n)/2\ge(F'+(J+3)n)/3$. Se mantienen el cierre de huecos y las dos reinserciones.

En §6 la reducción de unos de §2.3 conserva el orden de las cantidades libres por altura. Las longitudes de ese fondo alcanzan a lo sumo $n/3+o(n)$. Al alargar la mayor en $B<0.45n$ sigue por debajo de $4n/5$ y se agregan exactamente $B$ filas de demanda uno. Los otros casos de $B$ usan longitudes disjuntas que mayorizan las cargas. La única posible excepción en el intervalo inicial del transporte es el salto de longitud $D$. Cada una de las dos regiones usadas para elegir intervalos tiene, aun al retirar un punto, un subintervalo de longitud superior a $\epsilon n/20$ desde cierto índice. Así caben el transporte y el ajuste de cardinal y coste. La estimación de ambos objetivos no depende del comienzo del intervalo elegido.

## 4. Fondo pequeño sin margen

En §7.1, cuando $C_s/n$ está acotado, el número de especiales con $s\ge n/10$ es acotado. Los restantes retirados solo exigen soporte durante a lo sumo $n-3$ filas desde cierto índice. Las reservas uno y dos quedan disponibles para la izquierda. Cuando se retiran todos con $C_s/n\to\infty$, se omiten esos dos instantes izquierdos. Para los conservados se recuperan las tres longitudes de entrada al cambiarlas después de cada columna. Las sustituciones son a longitudes mayores, cuestan solo unos y los $3+3l$ saltos finales cuestan a lo sumo $C_l n$.

Con $H_0=\sqrt{D_0}$, en la rama triangular se tiene $H_0=o(n)$ y $H_0\to\infty$. El menor $k$ pedido da $10^7H_0\le L_0<10^7H_0+k$. En particular $L_0=o(n)$ y financia el triángulo sin otra cadena. Como $k\ge H_0/2$, se consigue $k\ge3D_0/n$ desde cierto índice. Si se usa el tramo alternativo de RT, el corte $\eta<1/100$ mantiene sus longitudes por debajo de $n/20$.

El coste $C_e$ incluye los especiales conservados, los movimientos y la pared. El coste $C$ de franjas se calcula sin las partes ya reservadas. El complemento $U$ se obtiene descontando también $L_0$ y el coste binario. Antes de estos usos el coste en unos y doses es al menos $E_*$ en la rama de $K>0$. En la otra rama se usa $s+2\ge(s+5)/2$ y se descuenta tres por la cuaterna reservada. La elección de $K$ o la divergencia de $C_s/n$ cubre el consumo de unos. La cota $3V\le U+(J+C_l+1)n$ da $(T_0-n)/2\ge V$ con $T_0\ge9U/10$ y las reservas de §7.4. Los doses de la cadena de grandes siguen disponibles.

Las nuevas longitudes entre $0.81n$ y $0.83n$ no afectan el intervalo inicial del transporte y son disjuntas de las binarias. El resto de las separaciones se mantiene por las cotas de las franjas y del tramo adicional. Al restar el déficit de cardinal a la cota de instantes extremos queda al menos
$$
 U/n+|J_*|-2(D_0+C_e+L_0)/n .
$$
Para $D_0/n$ acotado se usa la elección reforzada de $K$ de §7.5 o $U/n\to\infty$. Si $D_0/n\to\infty$ se usa $|J_*|\ge3D_0/n$. Así se alcanzan los dos instantes de margen de la tabla de transporte.

El resultado exige la forma especial del rayo de cuatro, el peso común exterior y una cota fija sobre los tamaños de las rectas libres. No se concluye para perfiles generales de altura tres.
