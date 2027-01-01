# Una losa inicial para tres centros independientes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un caso denso

Sea $N$ simple de rango tres.
Distinga tres centros independientes $p,q,r$ con pesos enteros positivos arbitrarios.
Los demás puntos tienen peso común entero positivo y forman el núcleo $Q$.
Suponemos que $Q$ tiene rango tres y $n$ puntos.
Se cuentan solamente puntos de $Q$ en cada recta.
Cada recta del centro define un rayo mediante sus puntos de $Q$, salvo intersección vacía.
Se llama privado si la recta no contiene otro centro.

Sean $K\ge M$ los dos mayores tamaños de recta de $Q$, contando multiplicidades.
Quite una recta de tamaño $K$ al hacer el siguiente conteo.
Denote por $B_i$ la cantidad de las restantes con tamaño mayor que $i$.
Ponga $H$ igual al mayor tamaño de rayo entre los tres centros.

**Teorema candidato a mano.**
El vector $h$ del dual de la expansión es una O-sucesión pura bajo estas hipótesis.

1. Se cumple $H\ge20$, $n\ge K^2/2+2K$ y $B_H\ge4n/5$.
2. Cada centro tiene dos rayos privados de tamaño $H$ como mínimo.
3. Ninguna recta entre centros contiene exactamente un punto de $Q$.

El §5 prueba este enunciado mediante un criterio numérico más flexible.
La construcción emplea una primera losa de varios pisos iguales.
Repetir una sola escalera baja el grado plano de la primera sección.
Así entran simultáneamente los rayos de la tercera pared.
Antes de repetirla es necesario descontar su contribución de las demandas restantes.
Usamos la fórmula de [Pisos de cara](PISOS_CARA.md), §2.

**Corolario.**
En cualquier plano proyectivo de orden $q_0\ge20$, quite hasta $\lfloor q_0/5\rfloor-4$ puntos cualesquiera.
Elija tres centros independientes entre los restantes.
Se admite cualquier elección de los cuatro pesos indicada arriba.

En efecto, escriba $a$ para el número de puntos quitados.
Cada centro tiene al menos $q_0-1-a\ge2$ rayos privados de tamaño $q_0$.
Así $H=q_0$.
Cada lado conserva al menos $q_0-1-a$ puntos del núcleo.
Se tiene $n=q_0^2+q_0-2-a$.
Las rectas que evitan los centros y los puntos quitados tienen tamaño $q_0+1$.
Se conservan al menos
$$
                  q_0^2+q_0+1-(a+3)(q_0+1)
$$
de esas rectas.
Por tanto $K=q_0+1$, $B_H\ge4n/5$ y $n\ge K^2/2+2K$.
Esto prueba el corolario.

## 2. El criterio de la losa

Seguimos con las hipótesis de rango y la notación geométrica del §1.
No presuponemos las condiciones numeradas.
Use peso común uno hasta la dilatación final.
Llame $d,u,v$ a los tamaños sobre $pq,pr,qr$, respectivamente.
Pueden valer cero.

Elija un espesor entero $\tau\ge2$ y ponga
$$
        n'=n-\tau,\qquad k=n'-K,\qquad J=M-2,\qquad
        L(a,i)=a+(i+1)\binom a2 .
$$
Suponemos $J\ge1$ y $k\ge J+1$.
Elija en $p,q$ sendos rayos distintos del común $pq$, de tamaños
$\tau+w_p,\tau+w_q$ respectivamente.
Pida $w_p,w_q\ge1$ y $\tau+w_p\ge u,\ \tau+w_q\ge v$.
Acorte cada rayo elegido en $\tau$ unidades dentro de su lista.
Cada lista nueva suma $n'$.

En las listas acortadas aparte en $p$ un rayo **no acortado** de tamaño $A$.
En $q$ aparte el rayo común, sin retirar nada cuando $d=0$.
Denote por $P,S$ las dos listas restantes respectivamente.
Exija
$$
                    A\ge\max(d,\max P,\max S).
$$
El rayo apartado en $p$ puede ser el común si es positivo.

Elija una composición $\pi$ de $n'$ con al menos dos partes.
La primera debe medir $w_p$ y la última $w_q$.
Las interiores valen uno o dos.
Ordene los rayos de $r$, empezando por $pr$ si $u>0$.
Termine por $qr$ si $v>0$.
Para cada corte propio $l$ de $\pi$ pida un corte propio de ese orden en
$$
                                      [l,l+\tau].                    \tag{1}
$$

Para $c\ge2$ defina
$$
 \begin{aligned}
  F_c &= \sum_{z\in\pi}[z\le c<z+\tau]-(|\pi|-1)[c<\tau],\\
  t_c &= B_c-F_c,\qquad R_i=\sum_{c>i}t_c\quad(i\ge1).
 \end{aligned}                                                       \tag{2}
$$
Aquí los corchetes indican condiciones y $|\pi|$ cuenta partes.
Exija $t_c>0$ para $2\le c\le J+1$ y $t_c=0$ para $c>J+1$.
Para cada $2\le i\le J$ pida
$$
 Z_i:=R_i-k+i>0
 \quad\Longrightarrow\quad
    t_i\ge 2i+1,\qquad Z_i\le L(t_i-2i+1,i).                          \tag{3}
$$
En (3) las dos conclusiones dependen de la misma hipótesis.

Para las paredes sea $s=\max(1,\max P-2,\max S-2)$.
Use las cantidades
$$
                 D_i=R_i-\sum_{g\in P}(g-i-1)^+ .
$$
Pedimos $s\le J$ y
$$
           D_s\ge k,\qquad
           D_{i-1}-D_i\ge2i\quad(2\le i\le s+1).                     \tag{4}
$$
Esta última versión se puede aflojar para $i=s+1$.
Si $D_{s+1}\le k-(s+1)$, omita esa última comparación.

**Criterio candidato a mano.**
Bajo las condiciones del apartado basta además la desigualdad
$$
 E':=Kk+\binom k2-\sum_{c\ge2}c\,t_c
       \ \ge\ \lfloor k/2\rfloor+\binom J2+2J+1.                      \tag{5}
$$
Se obtiene entonces la conclusión sobre Stanley del §1.

El cálculo de $E'$ admite una forma sencilla.
Si $E$ cuenta las rectas de $Q$ salvo una máxima, entonces
$$
                  E'=E+\#\{z\in\pi:z\ge2\}-1 .                       \tag{6}
$$
En efecto, las parejas de $Q$ cubiertas por esas $E$ rectas suman
$\binom n2-\binom K2=E+\sum_{c\ge2}c B_c$.
Extendiendo $F_c$ al índice uno se obtiene
$$
 \sum_{c\ge1}c F_c=\tau n'+\binom{\tau}2,\qquad
 F_1=1-\#\{z\in\pi:z\ge2\}.
$$
La primera cantidad es $\binom n2-\binom{n'}2$.
Esto prueba (6).

## 3. Cadenas y torres después de la losa

Usaremos [Dos prefijos](PREFIJOS_DOBLES.md), en adelante DP, y
[Torres por corridas](TORRE_POR_CORRIDAS.md), en adelante TC.
No necesitamos una geometría en $n'$ puntos con las frecuencias $t_c$.
Verificamos los pasos donde esos argumentos usan datos geométricos.

**Pago de las cadenas.**
El tablero de DP tiene $K$ filas de largo $k$.
Hay una fila adicional de cada largo desde uno hasta $k-1$.
Se pagan las demandas $R_i$ de (2), con dos filas por etiqueta del primer nivel.
Cada etiqueta de los demás niveles necesita una fila.
Se aplican las reglas de DP, §§2–4, con el índice $s$ anterior.

En efecto, se cumplen $J\le\min(k-1,K-2)$, el balance y el presupuesto de DP por (5).
La diferencia $R_{i-1}-R_i$ es $t_i$ para $2\le i\le J$.
Siempre que $R_i>k-i$ se tiene $t_i\ge2i+1$ por (3).
Es la cota usada al comparar un nivel con el anterior en ambas rondas iniciales.
En particular funciona en el índice especial de DP si es al menos dos.
También funciona en su sucesor cuando allí queda resto positivo.
No se necesita una diferencia para el nivel uno.

En la prueba de DP, §3, considere $i\ge2$ aún activo tras la primera ronda.
Su primer pago regular fue al menos $k-i$.
Sea $l$ la cantidad posterior de pagos regulares inferiores a $k$ en ese nivel.
El argumento de filas disponibles da
$$
                  L(l,i)<R_i-k+i .
$$
En detalle, un pago regular inferior a $k$ tiene valor a lo menos uno.
Si quedaban $a$ pagos de ese tipo, incluido ese, alcanza $1+(i+1)(a-1)$.
En efecto, una oferta comprimida $b<k$ implica hasta $i+b$ filas disponibles.
Lo mismo vale si se paga la fila libre de índice $i$, enumerando desde cero.
Cada uno de esos pagos retira al menos $i+1$ filas.
Sume las cotas y use que queda demanda positiva.

Por (3) resulta $l\le t_i-2i$.
Esto sustituye exactamente la cota de DP, (6), usando $t_i$ como diferencia inicial.
La primera ronda pierde hasta $i$ en la diferencia.
La segunda pierde hasta $i$, contando uno entre los $l$ si hubo pérdida.
Las posteriores pierden hasta uno por pago inferior a $k$.
La diferencia pendiente es al menos $t_i-i-l-(i-1)\ge1$.
Si un nivel salió pagando menos que su oferta, salieron también los posteriores.
Así se conserva el orden.
El conteo de filas de DP, §4, solo usa ya el presupuesto (5).
Se obtienen los dos prefijos de DP, (2), para nuestras demandas.

**Las torres residuales.**
Como en DP, §5, ponga la primera cadena en el extremo de $q$.
La segunda corresponde a $p$.
Las composiciones resultantes tienen sumas $n'-1,\ldots,n'-k$ y respetan las ventanas de uno.
En conjunto contienen $t_c$ partes de tamaño $c\ge2$.
En efecto, cada nivel $i$ cuenta las partes de tamaño al menos $i+1$.
La diferencia está dada por (2).
Ninguna parte alcanza $K$, así que hay al menos dos por piso.

Por (4) se tiene $R_i\ge k$ para $1\le i\le s$.
La primera cadena paga $k$ en todos esos niveles.
Por ello admite cualquier orden de los descensos completos de $S$.
Use orden por tamaños no crecientes.
En el primer piso residual la parte correspondiente mide al menos $\max S-1$.

Para $P$ usamos TC, §§2 y 4, con su segunda cadena.
Se mantiene la cota de tiempos para descensos completos.
En efecto $P$ suma $n'-A$ y $A\ge s+2$ si $\max P\ge3$.
El pago de la primera cadena vale $k$ en los niveles de ajuste hasta $s$.
Solo resta justificar la estimación que en TC usa incidencias.

Escriba $b=\max P$ y $T_j$ para la etiqueta de la segunda cadena en $j-1$.
Si $b\le2$ sirven los descensos completos.
En otro caso, para $2\le j\le b-1$ ponga
$$
             U_j=\sum_{g\in P}(g-j)^+,\qquad Y_j=D_{j-1}-k .
$$
Durante el ajuste se tiene $T_j=U_j+Y_j$.
Para verificar las actualizaciones de TC, (3), tome $j+1\le\ell\le b$ con $T_\ell>0$.
Ponga $i=\ell-1$.
La primera cadena pagó $k-\delta$ en $i$, con $0\le\delta\le i$.
Esto vale incluso si $i=s+1$ por la oferta de la primera ronda.
Si $i=s+1$, entonces $U_\ell=0$ y $D_i=R_i>k-i$ por $T_\ell>0$.
Por tanto se exigió la comparación de (4).
Para $i\le s$ también se exigió.
Las demás diferencias anteriores hasta $j$ son no negativas.
Así
$$
         T_\ell-U_\ell\le D_i-k+\delta
                 \le Y_j-2i+\delta\le Y_j-j .
$$
Si el primer miembro es positivo, su cociente por $\ell$ redondeado hacia arriba
no supera $\lfloor Y_j/j\rfloor$.
Esta es la cota requerida por TC para todas las actualizaciones.
Por consiguiente la torre cumple la inclusión y la cobertura de defectos.
En el primer piso residual la parte correspondiente mide al menos $b-1$.
En efecto la segunda cadena paga positivamente todos los niveles hasta $b-2$ por (4).
Si $b\le2$ basta cualquier parte.
Las dos torres comienzan con sus valores máximos y terminan en cero.

## 4. Pegado

Use los ejes $x,y,z$ para $p,q,r$, respectivamente.
Para $0\le z<\tau$ use la misma escalera de $\pi$ en el plano $xy$.
Un corte propio $l$ corresponde al rectángulo $x<l,\ y<n'-l$.
Sobre la losa vaya poniendo los pisos residuales del §3, una vez cada uno.
El primer corte nuevo mide al menos $w_p-1$ porque $w_p$ figura en $P$.
Desde la derecha se tiene la cota análoga con $w_q-1$.
En el interior las partes de $\pi$ miden hasta dos.
Por tanto cada corte nuevo $l$ tiene un corte de $\pi$ en $[l,l+1]$.
Resulta un ideal puro de grado $n-3$.
El último piso tiene suma $K$ y los aportes de la losa son los $F_c$.
La identidad (2) y [Pisos de cara, §2](PISOS_CARA.md) dan la serie de $Q$.

Para la pared de $r$ use su escalera en el orden de (1).
La condición sobre cortes contiene la proyección del núcleo.
La longitud en $y$ vale $n-u$ si $u>0$.
En $x$ vale $n-v$ si $v>0$.

Para $p$ anteponga a su torre residual los valores
$$
                \tau+w_p-1,\ \tau+w_p-2,\ \ldots,\ w_p .
$$
Se recupera exactamente el multiconjunto de valores requerido antes del acortamiento.
El valor residual inicial es al menos $w_p-1$.
Por eso no hay descenso excesivo en el enlace.
La altura en la columna $a$, contando desde uno, es $n-a$ menos el valor.
En toda la losa es $n'-w_p$, exactamente la exigida por la proyección.
Así incluso una esquina deficiente del enlace tiene cobertura.
Después se conservan las alturas de la torre residual, con el desplazamiento en $z$.
Las longitudes en $y,z$ son $n-\tau-w_p\le n-u$ y $n-A\le n-d$.

Para $q$ haga lo mismo con $w_q$.
Su longitud en $x$ no supera $n-v$.
En $z$ alcanza $n-d$ cuando $d>0$.
Si $d=0$ se omiten las columnas vacías finales.
En ambos casos el multiconjunto determina la serie de la contracción por TC.
Se satisfacen así todas las condiciones de [Cubo](../h-salto/CUBO.md).
Dilate núcleo y paredes por el peso común como en [Tres colas](TRES_COLAS.md).
Se conservan inclusiones, longitudes requeridas y cobertura de esquinas deficientes.
El pegado prueba el criterio del §2. $\square$

## 5. Prueba del caso denso

Bajo las condiciones del §1 tome $\tau=H-2$.
Elija los dos rayos iniciales privados de tamaño $H$, uno en cada centro $p,q$.
Así $w_p=w_q=2$.
Aparte otro privado de tamaño $A=H$ en $p$ y el común en $q$.
Se tienen $\max P\le H$, $\max S=H$ y $s=H-2$.
El segundo privado máximo de $q$ permanece en $S$.
Como $B_H>0$, se tiene $K\ge M\ge H+1$.
Además $k=n-H+2-K\ge K^2/2$.
En particular $k\ge J+1$.

**La composición.**
Ordene los rayos de $r$ con los extremos prescritos.
Cuando falte una prescripción use un privado de tamaño $H$ en ese extremo.
Una posición de corte propia incumple (1) solo si es $l=b+1$,
siendo $b$ el comienzo de un rayo de tamaño $H$.
También vale la descripción junto a los extremos.
En efecto, los cortes impropios cero y $n$ nunca caen en la ventana.
Las posiciones prohibidas distan al menos $H$ entre sí.
Ni $2$ ni $n'-2$ está prohibida pues ambos extremos tienen tamaño superior a uno.
En efecto, prohibir $2$ requeriría un prefijo de masa uno.
El otro caso es el reflejado.

Tome las dos partes extremas de tamaño dos.
Desde el corte $2$ avance hasta $n'-2$ por pasos de dos siempre que pueda.
Use uno si el paso salta el destino o cae en una posición prohibida.
Nunca se bloquea por la separación indicada.
Si hay $a$ doses y $f$ unos en total, entonces
$$
      f\le n/H+1,\qquad 2a+f=n',\qquad a+f\le n/2+n/(2H).
$$
Con esta composición
$$
 F_c=
 \begin{cases}
    1 & 2\le c<H-2,\\
    a+f & c=H-2,\\
    a & c=H-1,\\
    0 & c\ge H .
 \end{cases}
$$
En particular, para $2\le i<H$ se tiene
$$
 t_i\ge
 \begin{cases}
     4n/5-1 & i<H-2,\\
     11n/40 & i=H-2,H-1 .
 \end{cases}                                                        \tag{7}
$$
Por tanto las frecuencias tienen el soporte y los signos requeridos.
El presupuesto (5) resulta de (6) y de DP, (4), pues $a\ge1$.

**Diferencias para las cadenas.**
Si $2\le i<H$, se cumple
$$
                         t_i\ge 2i+\frac n{i+1}.
$$
En efecto $2i/n\le 4/H\le1/5$.
En los dos índices altos basta $1/(i+1)\le1/19$.
En los otros basta $1/(i+1)\le1/3$.
Por el balance de área y (5),
$$
              (i+1)R_i\le\sum_{c\ge2}c t_c < n^2/2 .
$$
Así $L(t_i-2i+1,i)\ge (i+1)(t_i-2i)^2/2>R_i$.
Esto da (3) en esos niveles.

Para $H\le i\le J$ se tiene $R_i\le t_i(K-i-1)$.
Si $t_i\le2i$, entonces
$$
              R_i+i\le2i(K-i)-i\le K^2/2\le k .
$$
Si $t_i=2i+x$ con $x\ge1$, se tiene
$$
 \begin{aligned}
 R_i+i-L(x+1,i)
   &\le(2i+x)(K-i-1)+i-L(x+1,i)\\
   &=(2i+x)(K-(2i+x)/2)-i-1-5x/2-i\binom x2\\
   &\le K^2/2\le k .
 \end{aligned}
$$
Esto completa (3).

**Diferencias para las paredes.**
Como $P$ suma hasta $n$, para $2\le i\le H-1$ vale
$$
          D_{i-1}-D_i=t_i-\#\{g\in P:g>i\}\ge t_i-\frac n{i+1}\ge2i .
$$
Finalmente
$$
             D_s\ge B_{H-1}+B_H-a-n/H\ge 8n/5-n/2-n/H\ge k .
$$
Se ha probado (4).
El criterio del §2 concluye. $\square$

## 6. Controles

Los controles son datos y no intervienen en las pruebas.
El [programa](control_losa_inicial.py) importa el de [Dos prefijos](control_prefijos_dobles.py).
Véase el [registro](losa_inicial.log).

Se probaron los planos proyectivos de órdenes primos desde 5 hasta 43.
Se retiraron puntos sucesivos en un orden fijo.
Se usaron hasta nueve retiradas, sin superar el orden menos tres.
Además se tomaron espacios afines tridimensionales de órdenes $5,7,11$.
Se trabajó siempre con el matroide de rango tres dado por puntos y rectas.
En los afines se retiró un punto de cada rayo privado del tercer centro.
Se ensayaron también hasta tres retiradas adicionales.

En ambos casos se eligieron tres centros independientes y se comprobaron las condiciones numéricas.
En los planos se tomó espesor $H-2$ y en los afines $H-3$.
Se empleó una sola elección de los datos geométricos en cada prueba.
Cuando no cumplía el criterio se descartaba, sin concluir imposibilidad.

Se obtuvieron 111 casos admitidos, 30 de ellos por el §1.
En ocho alguna parte extrema de la losa superaba dos.
Se construyeron las cadenas y las composiciones.
Se comprobaron las ventanas, las torres, las proyecciones y las aristas de los centros.
Se contaron 84 078 composiciones, contando una vez la losa de cada prueba.
Se verificó la cobertura de 3179 maximales deficientes.

La serie del núcleo se calculó directamente por las composiciones.
Para la serie total se tomaron pesos $3,5,7$ en los centros y dos fuera.
Se sumaron las ocho contribuciones de Cubo mediante sus numeradores.
Ambas series coincidieron con las calculadas por incidencias en las 111 pruebas.

[Revisión independiente](REVISION_LOSA_INICIAL.md).
