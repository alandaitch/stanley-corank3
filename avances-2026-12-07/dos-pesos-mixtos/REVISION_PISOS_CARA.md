# Revisión de la cara entera para espacios grandes

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** No encontré un error en la demostración de [PISOS_CARA](PISOS_CARA.md) para $v\ge1024$. La revisé a mano contra las definiciones de [BANDAS](BANDAS.md), §§1 a 3, [CARA_RESERVADA](CARA_RESERVADA.md), §2, la [pila virtual con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md), §1, y [D′](../../continuacion-2026-11-27/informe.md), §§1 a 4. La revisión es de la misma familia de modelos que la prueba. No es una formalización.

## 1. Incidencias

La cuenta de las rectas que cortan a la mayor usa $x-1\le\binom x2$ para cada una. Así se llega a $(q-1)(K-1)<(q-1)(q+1/2)$. Como $K$ y $q$ son enteros y $q\ge2$, resulta $K\le q+1$. Además $\sum x^2\le Kq+q(q-1)=q(v-1)$. Por Cauchy se obtiene $K^2\le (L-1)(v-1)/q<6v$. Verifiqué las dos sustituciones sucesivas de $q$ en la cota. Para $v\ge1024$ dan $K<1{,}81\sqrt v$ y $q>0{,}94v$.

Para una unidad $u$ del núcleo de la traspuesta de la matriz de incidencia restringida se obtiene directamente
$$
 u^{\mathsf T}D u
 =(K-1)\Big(\sum_xu_x\Big)^2+
 \sum_x\big((K-1)(r_x-1)+e_x\big)u_x^2\ge v-K.
$$
La suma de los cuadrados de las entradas de $D$ es $(K-1)^2\sum_x e_x +\sum_x e_x^2$. El núcleo tiene dimensión al menos $v-t$. Si $t>v$, la cota es trivial. Las rectas cortas dan $\sum e_x\le i(i-1)(L-t)$ porque los pares son disjuntos entre rectas. Así sale (1). El factor $3(1{,}81^2+1)/0{,}94^2$ es menor que $15$. La desigualdad estricta y la integridad permiten excluir la recta mayor sin perder otra unidad en (2).

## 2. Serie y pisos

Con $N=v-1$, la serie residual de BANDAS exige el numerador $1-\sum_{|A|\ge3} y^{N-|A|}$ hasta grado $N-3$. El término inicial telescópico de las escaleras absorbe una sola recta de tamaño $K$, incluso si hay empates. El resto tiene que dar $B_c$ al sumar con signo opuesto los coeficientes de masas mayores que $c$, para $c\ge2$. La diferencia de esas sumas consecutivas recupera cada masa $j\ge3$. Los términos de partes no tocan el coeficiente constante porque $w+r\le N-1$.

Recalculé cada aporte multiplicando la serie de la escalera por las alturas del piso. Si $z$ es su altura inicial, $W=N-z-r$. Tras multiplicar por $(1-y)^3$ queda
$$
 y^z(1-y^r)\left(1-\sum_w y^{W-w}+(p-1)y^W\right).
$$
El balance acumulado para $c=2,3,4,5$ es el siguiente.

| Espesor | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|
| $2$ | $a+\epsilon$ | $a$ | 0 | 0 |
| $4$ | 1 | 1 | $b+\epsilon$ | $b$ |

El término de $p-1$ es esencial para obtener los dos unos. No hay aporte para $c\ge6$. Se sigue (4). Las dos cotas para $t_c$ se cumplen en $1024$ y la diferencia con cada umbral crece con $v$.

En los pisos gruesos todo entero par en $[2,W-1]$ es un corte. Para $1\le l\le W-2$ hay un par entre $l$ y $l+1$. Esto cubre también el paso al primer piso fino. Cada escalera repetida tiene sus máximos posibles en la última altura del piso. Su grado allí es $(W-2)+(z+r-1)=N-3$.

## 3. Aplicación de D′

La demanda ponderada $2R_1+R_2+\dots+R_J$ es $\sum_{c\ge2}ct_c$. Al quitar un piso grueso del tablero se pierden $rW+\binom r2$ casillas. La tabla da disminuciones de demanda $5a+2\epsilon$ y $5+9b+4\epsilon$ respectivamente. Las ganancias netas son $a-1$ y $b-1$. Luego $M=L-7-\epsilon$. Al sumar $L\ge v$ y $L\ge2+(J+1)^2$ se obtiene la cota del borrador para $2M-k-J(J+1)$. Es no negativa porque $J\ge4$ y $K\ge J+2$.

El Lema 2 de D′ permite sustituir su $b$ por $M$. En el primer fallo hipotético, con $p$ niveles activos, las reservas previas son a lo sumo $J-p$. La descripción del área libre y el reparto del desperdicio usan solo las filas y las reglas de las rondas anteriores. Con $J<k$ la demanda ponderada pendiente sería a lo sumo $p-J\le0$. Esto descarta el fallo sin exigir monotonía de las diferencias iniciales.

**Índice.** Para $i\ge6$,
$$
 R_i=\sum_{A\ne L_0}(|A|-1-i)^+,
 \qquad \beta_i=\#\{A\ne L_0:|A|\ge i+2\}= B_{i+1},
 \qquad t_i=B_i=\beta_{i-1}.
$$
La cota de incidencias se aplica con $B=\beta_i$, mientras que el salto inicial $R_{i-1}-R_i$ vale $t_i$. La resta de siete en el largo del tablero exige sumar siete a la cota original. Si $B\ge2$, entonces $iB\ge12$. Si $B=1$, el nivel paga menos que $k$ y sale en la primera ronda, pues $R_i\le K<k$.

Para un nivel $i\ge2$ aún activo con resto positivo, los dos niveles vecinos fueron regulares en las rondas previas. Cada pago del nivel $i$ inferior a $k$ restó uno al salto. Los demás lo dejaron intacto. Si hubo $c$ pagos inferiores a $k$, el salto es $t_i-c$.

- Para $2\le i\le5$ se retiraron al menos $(i+1)c$ filas distintas de las $v-8$ iniciales. Basta la cota de (4).
- Para $i\ge6$ y al menos una ronda previa, la primera pagó $k$. Cuando faltaban $d$ pagos contados, incluido el actual, quedaban a lo sumo $i+u_i$ filas y hacían falta al menos $(i+1)d$. Al sumar resulta $c+(i+1)\binom c2\le R_i-k\le\binom B2$. Así $c<B\le t_i$. En la primera ronda el salto ya es positivo.

La Proposición 4 usa el orden estricto de los restos positivos y el descenso de las ofertas en cero o uno. Esas dos condiciones bastan para colocar las salidas, incluso la salida doble del primer nivel. Los ceros solo pueden formar un sufijo. La construcción de D′, §4, necesita las cadenas, las filas suficientes y $J+1<K$. El conteo de ladrillos de tamaño al menos $c$ da $R_{c-1}$ para $c\ge2$, aunque las diferencias $t_c$ aumenten en algún paso. No hace falta la identidad de D′ para $t_1$.

Finalmente, el traslado del ideal residual una unidad en $z$ y la unión con $F$ conservan el cierre y dan grado maximal $v-3$. El casi lápiz queda cubierto por $F$ solo. La conclusión se limita al rango indicado de F′.
