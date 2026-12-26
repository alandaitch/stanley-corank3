# Tolerancia en las sumas de fila de las bandas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Lema

Usamos el lema de [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md), abreviada BR, con las correcciones relativas de [PARES_PROPORCIONALES](PARES_PROPORCIONALES.md), abreviada PP. El objetivo de esta nota es separar dos constantes de la cota inferior sobre los tamaños de las columnas.

Fijemos $0<\rho<1/10$. En una sucesión con $n\to\infty$ las $p$ columnas tienen parámetros
$$
 1\le t_i\le s_i,\qquad 2s_i+t_i\le n,\qquad
 \tau_i=t_i/n,\quad \sigma_i=s_i/n,\quad
 \mu_i=2\tau_i+\sigma_i,\quad W=\sum_i\mu_i .
$$
Suponemos $n/8\le W\le n/2$ y que al menos $\rho n$ columnas tienen $\sigma_i\ge\rho$. Elegimos un conjunto $C$ de al menos $\rho n$ de ellas. Consideramos dos variantes.

- **Con margen.** Para cada $i\in C$ se cumple
$$
 \mu_i\le 1-\rho,\qquad \max(1/2-\mu_i,\tau_i)\ge\rho .
 \tag{1}
$$
- **Sin margen.** No se exige (1).

Hay constantes $\epsilon>0$ y $z>0$ que dependen solo de $\rho$, iguales para ambas variantes. Para cada $\eta>0$ fijo podemos elegir los bordes $v_j$ y el entero par $b$ de BR, en función de $\rho,\eta$, con primer borde $v_1=\epsilon$. Suponemos $\sigma_i\ge\eta$ en **todas** las columnas. Usamos filas $r=0,\ldots,n-1$. Se dan enteros no negativos $A_r,k_r$, con $\sum k_r=nW$. Las sucesiones $A,A+k$ tienen incrementos cero o uno. En cada intervalo de $2b$ pasos alrededor de una fila $h_j$ con $h_j/n\to v_j$, la sucesión $k$ es constante y $A$ sube entre $b/3$ y $2b/3$ en cada mitad. Pedimos además

- con margen, $|k_r-2Wr/n|\le zn$ uniformemente,
- sin margen, $|k_r-2Wr/n|=o(n)$ uniformemente y $k_r\le2W$.

**Conclusión.** Desde cierto índice hay una tabla de las columnas en algún orden, cada una con $t_i$ doses, $s_i$ unos y los demás valores cero. Sus sumas de fila son $k_r$. Para cada prefijo la suma de ese prefijo más $A_r$ aumenta en cero o uno por paso.

## 2. Cotas que no usan $\eta$

Conservamos la receta continua de PP, §2. En una columna de parámetros $\tau,\sigma,\mu$ ponemos
$$
 q=\mu v,\quad U=\frac{((2\mu-1)^+)^2}{4\mu},\quad
 \theta=\frac{\tau-U}{\mu/2-U},\quad
 f=(1-\theta)(2q-1)^++\theta q .
$$
En base uno el residuo es $a=f/q$. En base cero es $d=(q-f)/(1-q)$. Por $U\le3\tau/4$ y $\sigma\ge\mu/3$ se cumple
$$
 \frac{\tau}{2\mu}\le\theta\le\frac{6\tau}{\mu},\qquad
 1-\theta\ge1/3,\qquad
 \frac{\tau}{2\mu}\le a\le\frac{12\tau}{\mu}.
 \tag{2}
$$
La última cota usa $(2q-1)^+/q\le6\tau$. Se tiene $f\le12\tau$. El valor medio de una entrada es $2\mu v$ y la probabilidad de ser positiva vale $2q-f\le2\mu$.

En el intervalo $I=[1/4,3/8]$ de las correcciones de columna se cumple
$$
 a=\theta,\quad 1-a\ge1/3,\quad
 \mu/12\le d\le3/5 .
 \tag{3}
$$
En todo compacto interior de $v$ los márgenes $d,1-d$ para las columnas de $C$ tienen cotas positivas que solo dependen de $\rho$ y del compacto. Esto incluye el límite $\tau=0$ por PP, §2.

Fijamos de momento $0<\epsilon<1/20$. En §§3 a 5 usaremos estimaciones $O_\rho(\epsilon)$, con factores independientes tanto de $\eta$ como de $\epsilon$. Precisaremos al final cuándo se eligen $\epsilon,z$ y los tamaños de la partición.

## 3. Las posiciones de base uno

Tomamos las dos bandas extremas de longitud $\epsilon$ de BR y los turnos de BR, §3, en los demás intervalos. Para la banda inicial usamos base cero. Para la final modificamos PP de la siguiente manera.

- Si $\mu_i<\rho/2$ usamos base cero. En la solución fraccional la entrada máxima será $4\mu_i$.
- Si $\rho/2\le\mu_i\le3/4$ conservamos la base de la última banda interior. El máximo será uno en base cero y $1+w_i$ en base uno, con $w_i=\min(1,20\tau_i)$.
- Si $\mu_i>3/4$ usamos base uno y máximo dos.

La fila mínima es la de bases. En la solución fraccional interpolaremos entre esa fila y la máxima con un mismo coeficiente por fila.

En cada banda interior pedimos las concentraciones de BR, §3, y PP, §§3 y 4. Controlamos además las cantidades de bases uno en $C$, en las tres clases anteriores y en sus intersecciones con $\tau_i\ge\epsilon/12$. En la última banda controlamos la suma de los máximos. Para cada $\eta$ fijo hay $p=O_\eta(n)$ columnas. Los errores frente a las esperanzas son $o(n)$ simultáneamente con probabilidad tendiente a uno. Los errores de aproximación frente a $q_i=\mu_i v$, por el redondeo y la malla, se pueden hacer menores que cualquier constante por $n$ tomando $M,R$ suficientemente grandes en función de $\rho,\eta,\epsilon$ y esa constante. Aquí y en lo que sigue usamos las letras $M,R$ para los parámetros de BR, §3.

### Extremo final

La suma mínima queda por debajo de $2W(1-\epsilon)$ con margen al menos $c_\rho n$ para cierto $c_\rho>0$. En efecto, en la primera clase la diferencia individual es $2\mu_i(1-\epsilon)$. En la segunda es $\mu_i(1-\epsilon)$ salvo errores de malla. En la tercera es al menos $2(3/4)(1-\epsilon)-1$. Basta contar las columnas de $C$ para el margen.

La suma máxima esperada es al menos $2W$. En la primera clase sobra $2\mu_i$. En la tercera sobran $2(1-\mu_i)$. En la segunda, si $p_i$ es la probabilidad de base uno en la banda final, la cuenta de PP, §3, da
$$
 1+p_i w_i-2\mu_i\ge w_i/10 .
$$
En la variante con margen, cada columna de $C$ aporta una holgura uniforme. En la segunda clase usamos (1), que da $1-2\mu_i\ge2\rho$ o $w_i\ge\min(1,20\rho)$. Así el máximo supera $2W$ en al menos $c'_\rho n$ desde cierto índice con las concentraciones pedidas. En la variante sin margen pedimos adicionalmente que el total de la segunda clase sea al menos la suma de sus $2\mu_i$. Esto tiene probabilidad al menos $1/10$ como en PP, §3. En efecto, si el objetivo después de descontar los unos es positivo, el exceso esperado es al menos un décimo de la suma de los $w_i$ y el exceso está acotado superiormente por esa suma. Si es no positivo no hay restricción. Se pueden satisfacer todos los controles. Con $z$ suficientemente pequeño en función de $\rho$ queda cubierta toda la banda final.

### Bordes

Como en PP prohibimos doses en los bordes si $\tau_i<\epsilon/12$. En los bordes interiores, antes de los errores, el mínimo es $Wv_j$ y el máximo es
$$
 p+\sum_{\tau_i\ge\epsilon/12}\mu_i v_j .
$$
El objetivo $2Wv_j$ tiene holgura al menos $\epsilon n/8$ por abajo y $3\epsilon p/4$ por arriba. En el primero basta el máximo $p$. En el último, el conjunto de bases uno puede perder las de la primera clase y gana todas las que le faltan de la tercera. Para el mínimo la unión cuenta a la primera clase como en el interior y a la tercera como en la banda final. Para el máximo la intersección no cuenta a la primera clase, que aporta solo uno al máximo. Esto alcanza pues $2\mu_i\le\rho$ allí. Las otras dos clases conservan la cuenta anterior. También aquí hay margen al menos una constante positiva por $n$ que solo depende de $\rho,\epsilon$. Elegimos $z$ y los errores de malla menores que esos márgenes, con holgura. Podemos fijar filas enteras y repetirlas como en BR.

## 4. Ajuste de filas y errores por columna

En las filas ordinarias iniciales usamos las entradas $\mu_i k_r/W$. Son no negativas y a lo sumo $3\epsilon\mu_i$ si $8z<\epsilon$, o desde cierto índice sin margen. En las finales usamos la interpolación de §3. Son válidas en $[0,2]$ con las bases elegidas. Los doses fraccionales por posición son a lo sumo $20\tau_i$, pues en la última clase $\tau_i>1/6$.

En cada fila ordinaria interior empezamos por los valores de §2 según la base. Ajustamos la suma **solo en las columnas de $C$ que tienen base cero**. Hay al menos $\rho\epsilon n/2$ de ellas por las concentraciones. Cada ajuste se puede hacer de valor absoluto a lo sumo $\epsilon$ y dejando, además, al menos la mitad de los márgenes para $d$ de §2. Primero se elige $z$ suficientemente pequeño en función de $\rho,\epsilon$ y de esos márgenes. Después se reducen los errores de malla. El ajuste es común a las columnas que intervienen.

Como en BR, la dosis de dos es el residuo sobre una base uno y es cero en las demás posiciones. La dosis de cero es uno menos la entrada sobre base cero y es nula sobre base uno. En total, en cada columna los errores en las dos cantidades pedidas son respectivamente
$$
 O_\rho(\epsilon)\tau_i n,\qquad O_\rho(\epsilon)\mu_i n.
 \tag{4}
$$
Damos detalles de la uniformidad.

- Las bandas extremas cuestan $O(\epsilon)\tau_i n$ en doses por los topes de §2 y §4. En ceros comparamos por las dosis de entrada positiva, que son uno menos las de cero. El modelo continuo usa a lo sumo $2\mu_i$. En la banda inicial las dosis reales son a lo sumo $3\epsilon\mu_i$. En la final son a lo sumo $4\mu_i$ o, en las otras dos clases, a lo sumo $1\le2\mu_i/\rho$.
- Las filas repetidas cuestan $O(bN)$ por columna, con $N$ el número de bandas. En las columnas de $\tau_i<\epsilon/12$ no se usan doses allí. Los valores continuos de esas dosis están acotados por $12\tau_i$. En las restantes $\tau_i\ge\epsilon/12$ y en todas $\mu_i\ge\eta$. Desde cierto índice estos errores están dentro de las dos cotas con coeficiente $\epsilon$.
- En el interior el ajuste de fila solo afecta a los ceros de columnas de $C$, con cambio total de a lo sumo $\epsilon n\le(\epsilon/\rho)\mu_i n$. Antes del ajuste, para cada $\eta,\epsilon$ fijos se aplica PP, §5. Las dosis de doses se aproximan por puntos medios con error a lo sumo $\epsilon\tau_i n$ eligiendo $M,R$ grandes. Para $\tau_i<\epsilon/12$ se usa que $f_i/\tau_i$ es lineal allí con pendiente a lo sumo seis. Para las otras columnas basta la cota Lipschitz dividida por $\epsilon/12$. El redondeo de los turnos cuesta como máximo $12\tau_i/\eta$ por la fracción que se yerre. En los ceros basta error absoluto $\epsilon\eta n$. En estas aproximaciones sí podemos hacer depender la malla de $\eta$.

## 5. Recuperar exactamente los márgenes

Sea $J$ el conjunto de filas ordinarias en $I$. Para cada columna hay al menos $\mu_i n/64$ posiciones de base uno y $n/20$ de base cero en $J$. En efecto la fracción de turnos en base uno en cada intervalo está entre $\mu_i/4$ y $3\mu_i/8$ salvo el redondeo. Como $\mu_i\ge\eta$, basta tomar suficiente cantidad de turnos y luego $n$ grande. Corregimos las dos dosis distribuyendo los defectos por partes iguales en sus posiciones de la base respectiva, con el signo de PP, §5. Por (4) el cambio en base uno es $O_\rho(\epsilon)\tau_i/\mu_i$ y en base cero $O_\rho(\epsilon)\mu_i$. Son admisibles con margen por (2) y (3) si $\epsilon$ se eligió suficientemente pequeño en función de $\rho$.

En cada fila hay a lo sumo $n$ posiciones de base uno en $J$ por las concentraciones y $W\le n/2$. El exceso $e_r$ que se produce en la suma de una fila es $O_\rho(\epsilon)n$, pues $\tau_i/\mu_i\le1$ y $\sum\mu_i=W$. Dos filas cualesquiera de $J$ tienen al menos $\rho n/5$ columnas de base cero en común **dentro de $C$**. Esto sigue del control sobre $C$ y $v\le3/8$ en $J$. Transferimos los excesos solo por esas posiciones comunes como en BR, §5. En una pareja $r,s$ con $l_{rs}$ de esas posiciones, cada una gana en $r$ y pierde en $s$ la cantidad
$$
 (e_s-e_r)/(|J|l_{rs}).
$$
Las sumas de columna por base no cambian. Las de fila quedan exactas por $\sum e_r=0$. El último cambio individual es $O_\rho(\epsilon)$ y cabe en la holgura restante de (3) sobre $C$.

Esto precisa el orden de las constantes. Los factores de (4) y de los cambios de §5 pueden tomarse solo en función de $\rho$. Elegimos $\epsilon$ para que esos cambios respeten los márgenes de (2) y (3). Elegimos $z$ por §§3 y 4. Solo después se eligen los parámetros de malla con el valor fijo de $\eta$, y finalmente los tamaños suficientemente grandes. En particular podemos pedir que un intervalo fijo anterior a $\epsilon$ no contenga ningún borde cualquiera sea $\eta$.

Cada banda ordinaria sigue teniendo sus vectores de filas de la forma de PP, §5. El ajuste de §4 usa en cada banda un vector indicador fijo. Los de §5 no varían entre filas de una misma banda porque los excesos de fila de esa etapa solo dependen de las bases. Los vectores y escalares son acotados por constantes absolutas. En las bandas inicial y final se usan respectivamente el vector de los $\mu_i$ y la interpolación entre base y máximo. Podemos usar dimensión $3N$ y la cota de PP, §5, con $b=1000(N+1)$. Se aplica el orden de Steinitz y el flujo entero con suavización de BR, §6. Esto prueba el lema. $\square$

**Límite.** Sin (1), el tope $2W$ no se puede aumentar uniformemente. Si todos los perfiles tienen $t_i=s_i=n/3$, entonces $W=p$ y ninguna fila admite más de $2p$ unidades. No basta una aproximación con error $o(n)$ en la última fila.

[Revisión independiente](REVISION_BANDAS_CON_MARGEN.md).
