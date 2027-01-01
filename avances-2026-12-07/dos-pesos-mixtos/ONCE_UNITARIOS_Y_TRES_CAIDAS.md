# Once unitarios y tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y criterios

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos, con $u=11$ clases unitarias y $b\ge3$ dobles, sin otros pesos.
Suponga que los unitarios no son colineales y que toda recta deja al
menos seis puntos de la simplificación fuera. Sea $r=u+2b-3$.
Si el vector $h$ del complejo de independencia del dual satisface
$h_{r-3}\ge h_{r-4}$ y $h_{r-3}>h_{r-2}$, es una O-sucesión pura.

**Corolario candidato.** Se admite todo $u\ge11$ por
[Doce unitarios](DOCE_UNITARIOS_Y_TRES_CAIDAS.md), abreviado DU.

Usamos las referencias de DU, entre ellas
[Trece unitarios](TRECE_UNITARIOS_Y_TRES_CAIDAS.md), TU,
[Franjas](FRANJAS_PARA_TRES_CAIDAS.md), FT, y
[Tres caídas](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md), TC.
Sean $I,J$ las cantidades de unitarios y dobles de una recta, $w=I+2J$
su masa y $c=(w-5)_+$ su corte. En sumas sobre las rectas omitimos el
índice. Sean $m_s$ la cantidad de rectas de masa $s$ y $Q(x)=x(x-1)/2$.
Mantenemos la notación de FT, §1. En particular
$$
\begin{gathered}
 W=u+2b-5\ge12,\quad B=\max c,\quad K=W-B\ge6,\quad D=W+K,\quad
 \delta=W-\sum c\ge0,\\
 H=h_{r-3}\ge WK/2,\quad k=H-h_{r-2}=m_{\ge5}-1-\delta>0,\\
 C=h_{r-2}-h_{r-1}=2k+m_4+\delta,\quad M=m_3,\quad F=\sum I-u,\\
 2H=8C+3M+F-k,\qquad 4F=uW-\sum Ic+\theta,\qquad
 \theta=\sum I(5-w)_+\ge 2M .
\end{gathered}                                                       \tag{1}
$$
La penúltima identidad sale porque por cada unitario las cantidades
$w-1$ en las rectas incidentes suman $W+4$. Si $\tau$ cuenta las rectas
sin unitarios y de masa al menos cinco, la prueba de (2) de TC conserva
$$
                  F-M\ge8,\qquad F-M-k\ge9-\tau+\delta.              \tag{2}
$$

Trabajamos en el tablero de TC, §2. Contamos $q$ cuadrados completos
alineados de dos por dos, $L=H-4q$ celdas perdidas y $a$ cuadrados
incompletos de cardinal impar. Así $8(C-q)=2L+k-F-3M$.
Una vez puestos todos los treses en piezas protegidas de lados pares,
con aportes $C_0,M_0,F_0$, se puede terminar por dominós si
$$
   C_0\le C,\qquad C-q\le C_0-\text{área ocupada}/4,\qquad
                     M_0\le M,\qquad F_0-M_0\le F-M-2a.              \tag{3}
$$
Es TC, (6), con $2S=F-M-k$. La alternativa por colores de TC, (5),
requiere las tres primeras condiciones y que las piezas ocupen un
ideal. Para la última condición se sustituye $F_0\le F-D+2$,
donde $D$ puede reemplazarse por la cantidad de filas más columnas con
celdas pendientes. En efecto, al extender el ideal con los cuadrados
ordinarios necesarios no aumentan esas cantidades. La cuenta de
sucesoras ausentes se hace sobre las celdas pendientes.

Usaremos el [catálogo](piezas_once_unitarios.txt) de 150 piezas de
ancho y altura pares. Cada registro da ancho, altura, $k,F,C$ y la
palabra de edades por filas desde arriba, cada fila de derecha a
izquierda. Se comprobó cada pieza según DU, §3, incluida la recurrencia
de las edades, los bordes superior y derecho de edades a lo sumo uno y
$$
             M\le0,\quad F\ge0,\quad C\le2k,\quad
                      4C\ge\text{área}+k.                           \tag{4}
$$
La búsqueda amplió la de DU admitiendo también $F>0$. Solo se usan los
certificados.

## 2. Si $F<D$ y hay una recta con diez unitarios

### Parámetros locales

Durante este apartado redefinimos $B$ como el corte de esa recta $A$,
$K=W-B$ y $D=W+K$. No se necesita que el corte sea máximo. La hipótesis
$F<D$ sigue válida. Sean $l$ sus dobles, $z$ los dobles exteriores y
$d=z+1$ los puntos exteriores. Tenemos $B=5+2l$, $K=2z+1\ge11$.

Se cumplen las cotas
$$
\begin{gathered}
 l\ge l_0=\max\big(\lfloor K/4\rfloor+5,\ 10d-Q(d)-2K+5\big),\\
 k\le\min\big(Q(d),10\lfloor d/2\rfloor+K+z\big),\qquad
 C\ge \max(2k,k+lz-K),\\
 M\ge m=\max(0,l-z,l+9z-10-2k-2K),\\
 F\ge f=\max\big(9+l+10d-Q(d),\ 9+l+\lceil9K/4\rceil,\ k+m+9-K,
                 \lceil(9K+45+4l+m+k)/5\rceil\big).
\end{gathered}                                                       \tag{5}
$$
Para los dos primeros términos de $f$ aplicamos el conteo de TU, §2,
fijando $A$. Cada unitario de $A$ ve grupos entre los $d$ exteriores,
perdiéndose en total a lo sumo $Q(d)$ grupos frente a los unitarios
aislados. Además el grupo de una recta de corte $c$ pesa a lo sumo
$4+c$. Si $c_U$ suma los cortes de las rectas distintas de $A$ por un
unitario de $A$, resulta $4F\ge10K+4(9+l)-c_U$, donde el unitario de
fuera aporta al menos $9+l$ a $F$. Se tiene $c_U\le K$ y
$\tau\le K-c_U$. Al aplicar (2) solo y sumado a esta desigualdad se
obtienen los otros términos. Usando $F<D$ resulta la cota de $l$.

Toda recta de masa al menos cinco distinta de $A$ usa por lo menos dos
puntos exteriores. Por cada unitario de $A$ hay a lo sumo
$\lfloor d/2\rfloor$ de esas rectas. Para las demás, o pasan por el
unitario exterior y hay a lo sumo $z$, o consumen corte positivo sin
unitarios. Esto da la cota de $k$. Para $C$ se aplica TU, (2), que solo
usa el presupuesto de cortes restantes.

De los $l$ pares de un doble de $A$ con el unitario de fuera dan rectas
de masa tres al menos $l-z$. Consideremos además los $10z$ pares de
un unitario de $A$ con un doble exterior. A lo sumo diez dan rectas
de masa cuatro, porque necesitan al unitario de fuera. Las pérdidas
en rectas de masa al menos cinco son a lo sumo $2+c/2$ por recta.
Hay a lo sumo $k+\delta$ de esas rectas distintas de $A$, con suma de
cortes a lo sumo $K-\delta$. Por tanto se pierden a lo sumo $2k+2K$
pares en ellas, lo que prueba la cota para $M$.

### Tres columnas de borde

Coloque $B$ al final en el orden de Ajustes de sombras de FT, §§1–2.
Como $W$ es par y $B$ impar, se ponen los cortes pares al principio y
se aparean los impares, contando provisionalmente las posiciones libres
como impares de longitud uno. Se puede dejar al final el par de $B$
con $B$ en el último lugar sin cambiar el número de pares mixtos.
La fórmula de la pérdida usa solo las sumas de longitudes y paridades.
Así $L\le L_* = W+\lfloor(K+2)/2\rfloor$. El tablero contiene el
rectángulo de ancho $K$ y alto $B$, incluso si otro corte es mayor.

Ponga
$$
 s=4\lfloor(l-3)/4\rfloor,\quad h=\min(k,s-1),\quad
 X=\lfloor(2L_*+k-f-3m)_+/8\rfloor.
$$
Aquí $s\ge4$ por (5). Use las $2s$ filas inferiores completas. En las
primeras $K-3$ columnas se comienza con cuadrados ordinarios. En las
últimas tres columnas coloque pisos de dos filas, con estas edades
leídas de izquierda a derecha y empezando por la fila superior.

| Pisos | Arriba | Abajo |
|---|---|---|
| Los $h$ inferiores | 210 | 321 |
| Los $s-h$ restantes | 100 | 211 |

Se verifica la recurrencia, pues el dos de arriba a la izquierda en
cada piso del primer tipo tiene un tres o un dos encima y no hay
sucesoras más allá de la columna final. El último piso es del segundo
tipo. Las edades mayores que uno se conservan al añadir marcas por
encima. Los valores iniciales son
$$
       k_0=h,\qquad C_0=sz+h,\qquad M_0=s-2h,\qquad F_0=s-h .
$$
La ganancia frente a los cuadrados ordinarios completos es $h$.

Use ahora
$$
 p=\max\big(0,\lceil(X-h)/3\rceil,\lceil(k-h)/12\rceil,
            \lceil(k-2h-f+D-s-2)/9\rceil\big),\quad
 n=\lfloor(K-3)/8\rfloor,\quad P_b=ns/4 .
$$
Las condiciones suficientes son
$$
\begin{gathered}
 m\ge s-2h,\qquad f+s+h\ge D,\qquad p\le n\lfloor B/8\rfloor,\\
      \max(2k,k+lz-K)\ge sz+h+3p+16(p-P_b)_+.                      \tag{6}
\end{gathered}
$$
En efecto ponga $p$ piezas de ocho por ocho de TC, (7), con $k-h$
treses en las primeras $8n$ columnas por filas desde abajo, de izquierda
a derecha. Las primeras $P_b$ posibles reemplazan cuadrados ordinarios.
Las demás, si hacen falta, extienden el ideal por encima de las $2s$
filas. El coste adicional de $C$ es $3p+16(p-P_b)_+$ y la ganancia
adicional frente a los cuadrados es $3p$, por lo que se puede llegar
al $C$ pedido con cuadrados ordinarios. Se puede extender el ideal en
la cuadrícula de dos por dos pues por encima de las $2s$ filas se
ocuparon solo cuadrados completos en un ideal de esa cuadrícula.

El aporte adicional a $M$ es no positivo y a $F$ es
$\max((k-h)\bmod3,k-h-9p)$. Así se puede usar el criterio por colores
con a lo sumo $D-2s$ filas más columnas pendientes. En efecto, el
primer término del máximo se paga por $f+s+h\ge D$ y el segundo por la
última cota de $p$.

### Verificación de (6)

Si $11\le K<120$ y $l<4K+16$, se recorren los impares $K$, todos los
$l,k$ de (5) en ese rango y se comprueba (6) cuando $f<D$.

En el resto, si $h=k$, el último término de $m$ da
$m+2h\ge l+5z-12\ge s$ y si $h=s-1$ basta $m\ge0$.
Tenemos $f+s-D\ge K/4-2$ por $s\ge l-6$. Usando $m\ge l-z$,
$$
 X\le\left\lfloor(k+9K/4+3/2)/8\right\rfloor,\qquad
 k\le4K+2,\qquad p\le5K/12+2 .
$$
Para la última basta sustituir las dos anteriores y $f+s-D\ge K/4-2$.
Si $K\ge120$,
$$
              P_b\ge (K-10)(K/4-2)/32\ge5K/12+2.
$$
Si $l\ge4K+16$ basta $P_b\ge s/4\ge K+2$.
Solo queda verificar $3p\le k-h+(K-3)/2$, que implica la última
condición de (6) por $l-s\ge3$. En el término de $X$ usamos
$$
 X-h+2\le k-h+\left\lfloor(9K/4-11/2)/8\right\rfloor+2
               \le k-h+(K-3)/2.
$$
La última desigualdad se comprueba en once y vale sin redondear
desde trece. Los otros términos de $3p$ no superan
$(k-h)/3+3$ por $f+s+h\ge D$.

## 3. Los otros casos de $F<D$

Volvemos a la notación global. Sea $i$ la cantidad máxima de unitarios
por recta. DU, §2, excluye $i=9$ porque quedan dos exteriores. Podemos
suponer $i\le8$.

### Exceso de incidencias

Llamamos grandes a las rectas con $I\ge4$. No puede haber siete
grandes. Si las hubiese, tomando siete y contando en cada unitario $x$
sus incidencias $b_x$ entre ellas, se tendría
$\sum Q(b_x)\le Q(7)$ y $2b_x\le Q(b_x)+3$, luego
$\sum b_x\le27<28$. Si hay seis grandes, el mismo cálculo da $\sum b_x\le24$. Para
$j\le5$ grandes, la desigualdad
$\sum I\le11+Q(j)$ por intersecciones, junto con $i\le8$ para $j=1$,
da
$$
                    \sum (I-3)_+\le6 .
$$
Sea $o$ el número de cortes impares. Como $W$ es par usamos el orden
de Ajustes de sombras con
$$
   2a=|o-\delta|,\qquad L\le W+\lfloor\delta/2\rfloor .
$$
De las rectas sin unitarios contadas en $\tau$, cada una consume al
menos un corte y aporta $3c\ge3$ a $\sum(3-I)_+ c$. Cada otra recta
no grande con corte impar tiene $I$ par y aporta al menos uno. Resulta
$$
 R=3\delta+2\tau+(o-6)_+,\qquad
 \sum Ic\le 3W+6B-R,\qquad
 4F\ge8W-6B+R+\theta .
$$
Por $F\le D-1$ se deduce $R+\theta\le2B-4$, en particular $B\ge2$.
La misma deducción permite usar $3\delta+3\tau$ en lugar de $R$
si se omite el aporte de las demás impares. Poniendo $e=\lfloor(2B-4)/3\rfloor$, resulta
$$
\begin{gathered}
 \tau,\delta\le e,\qquad 2a+\tau\le2B+2,\qquad
 F\ge f=2K+\lceil B/2\rceil,\qquad L\le L_*=W+\lfloor e/2\rfloor,\\
 F-M\ge2K+1+R/2,\qquad
 k\le D+e-10,\qquad
 F-M-2a\ge g=\max(2K-B-3,k+7-2B).
\end{gathered}                                                       \tag{7}
$$
Para $F-M$ usamos $2M\le\theta\le2B-4-R$. Después combinamos
$R\ge2a-6$ con $a\le B+1$, y usamos además (2) con $2a+\tau\le2B+2$.

### Rango de $K$

Para cualquier recta con corte positivo $c$ y $v=11-I$ se tiene por
el conteo exterior de TC, §6,
$$
 4D>4F\ge(I-1)(W-c)+2v(c+I+3).
$$
Si $I=0$ el primer término negativo no estorba, pues basta el aporte
de los unitarios exteriores. Equivalentemente, la comparación con
$4D$ exige
$$
          K>2c+\frac{2v(I+3)+(6-v)(B-c)}{v-2}.                          \tag{8}
$$
En particular $K>2B$. Además (1) da $\sum (I-3)_+c\ge4B+4$.
Si alguna grande con corte positivo tiene $I\ge5$, en (8) para
$I=5$ se usa $c\ge2$ por paridad y para $I=6,7,8$ basta $c\ge1$.
En todos los casos $K\ge27$. De lo contrario alguna recta con $I=4$
tiene corte al menos $(4B+4)/6$, y al ser impar alcanza tres.
Entonces $B-c\le c/2-1$ y $K>19c/10+99/5$. Si $c\ge5$ esto basta.
Para $c=3$ se sigue $B=3$, de modo que $K$ es impar y alcanza 27.

### Criterio de piezas

Use
$$
\begin{gathered}
 c_*=\max\big(2k,\lceil(KW+k-4(D-1)+3(2K+1))/8\rceil\big)\le C,\\
 P=\sum_{8\mid x,\ 1\le x\le K}
        \lfloor\max(B,K-x+1)/8\rfloor,\qquad
 p=\max\big(1,\lceil(k-2)/9\rceil,\lceil(2L_*+k-f-7)/24\rceil\big).
\end{gathered}
$$
La primera cota viene de (1) y (7). La cantidad $P$ se garantiza por
el rectángulo y el triángulo de TC, §2. Basta
$$
        p\le P,\qquad 19p\le c_*,\qquad
               8p-\lfloor k/3\rfloor+(k\bmod3)\le g .                \tag{9}
$$
En efecto $3p\ge C-q$ por integridad. Usamos las $p$ piezas de ocho
por ocho como en DU, §2, con $F_0=k\bmod3$ y
$M_0=-8p+\lfloor k/3\rfloor$. Así se cumple (3).
Si $K\ge104$ se cumple (9) directamente. En efecto,
$k\le17K/6$, $2L_*-f\le13K/12$ y por tanto
$p\le17K/54+1\le K/3$. Tenemos
$$
 P\ge Q(\lfloor K/8\rfloor)\ge(K-7)(K-15)/128\ge K/3,\qquad
 c_*\ge K^2/8-K/2\ge19K/3 .
$$
La última condición se deduce de
$$
 8p-\lfloor k/3\rfloor+(k\bmod3)
 \le\max(5k/9,13K/36)+11
 \le\max(3K/2-3,k+7-K)\le g.
$$
Para la desigualdad central basta revisar el punto de cruce
$k=5K/2-10$ de las dos rectas de la derecha, por sus pendientes.

Para $27\le K<104$ se recorren $2\le B<K/2$ con $W=K+B$ par,
$1\le k\le D+e-10$. Si no basta (9) se comprueba $k\ge2L_*-f$ y
se usan las piezas de ancho seis del catálogo, sin transponer.
En cada franja de seis columnas que termina en $x=6,12,\ldots\le K$
se admite una sola pieza, de altura a lo sumo $\max(B,K-x+1)$, o se
deja vacía. Se calcula el coste mínimo $F_0-M_0$ para cada suma de
treses comenzando con cero a coste cero. En cada franja se conservan
las sumas anteriores y se prueban también las obtenidas sumando una
pieza permitida a cada suma anterior, minimizando el coste. Para
aceptar se exige llegar a $k$ con coste a lo sumo $g$. Esto da (3)
por (4) y $C-q\le k/4$.
## 4. Si $F\ge D$

### Adaptaciones del barrido de DU

Por las mismas reducciones de TU, §3, basta considerar
$6\le K<104$ y $W$ par entre $\max(12,K)$ y $21K-1$. Repita los cuatro
niveles de DU, §§3–4, con $u=u_0=11$. Las capacidades de FT, §3, para
las franjas solas siguen válidas con la salvedad ya tratada en DU, §4.
En efecto, para $K=6,7$ cabe una sola franja, para $K\ge9$ basta el
triángulo y para $K=8$ se tiene $B\ge6$ salvo si $W=12$. En esta
excepción hay al menos cuatro filas completas. Si la primera franja
no alcanza seis filas, ambas tienen capacidad dos. Para $k=3$ se usa
la pieza de seis por cuatro con $C=6,M=S=0$ citada en TC, §3.
La excepción de $k=1$ de FT sigue entrando en el triángulo o en el
rectángulo de cuatro o más filas.

En el nivel cero, cuando $B=0$ y falla el ensayo, con
$f=\max(\lceil11W/4\rceil,k+8-K)$ se descarta el caso si
$15k+8W+f>2H$. De lo contrario se repite el ensayo usando
$C\ge2k+W$, pues $\delta=W$.

### Dos órdenes finales y anchos mezclados

Si al recorrer una partición completa fallan los cinco órdenes de DU,
se prueban dos órdenes más. Manteniendo el corte $B$ a la derecha,
se ponen los demás cortes de mayor a menor, o de menor a mayor, y
luego todas las posiciones libres inmediatamente antes de $B$.
Se usan el área y la pérdida exactas, con alturas $a_x$ reales y la
numeración de DU. La altura del tablero es $a_1$. Sean $f',m,c'$
las cotas de $F,M,C$ del nivel dos. Ponga
$$
           X=\lfloor(2L+k-f'-3m)_+/8\rfloor .
$$

* Si $k=9,\ K\ge10,\ a_4\ge10,\ a_{10}\ge4,\ c'\ge19,\ f'\ge D+1$
  y $X\le3$, se pone a la izquierda la pieza de cuatro por diez del
  catálogo con $k=6,C=12,F=2$. A su derecha va la de seis por cuatro
  de TU con $k=3,C=7,F=1$. La ganancia total es tres y se termina por
  colores con $F_0=3$.
* Para $W\le48$, $k\le160$ y $X\le\lceil k/4\rceil$, se prueba el
  catálogo con ambas orientaciones. Se encadenan rectángulos apoyados
  en la fila inferior, desde la izquierda y en orden no creciente
  de altura. Se acepta si entran en el tablero con un total de $k$
  treses y coste $F_0\le f'-K-a_1+2$. Por (4) el consumo de $C$ no
  pasa de $2k$ y la ganancia entera es al menos $\lceil k/4\rceil$.
  Ocupan un ideal, por lo que se termina por colores.

Para la segunda prueba se guarda el mínimo coste de cada anchura usada,
altura máxima permitida para la próxima pieza y suma de treses.
Se inicia con anchura y suma cero, altura $W$, coste cero, infinito en
lo demás. Se procesa en anchura creciente. Antes de pasar a la próxima
pieza se permiten rebajas de la altura máxima sin costo. Para cada
pieza se usa la entrada con altura permitida igual a la de la pieza y
se exige que el tablero alcance esa altura en la nueva columna final.
Se suman la anchura, los treses y el coste, dejando como nueva altura
la de la pieza. Se minimiza entre todas las anchuras y alturas al llegar
a $k$ treses. Basta con alturas y anchuras pares.

## 5. Resultado y reproducción

En el §2 hubo 4 450 824 ternas, de las que 4 387 453 pasaron el filtro
$f<D$ y 149 necesitaron pasar por encima del rectángulo inicial.
En el §3 hubo 196 437 ternas, de las que 1 275 usaron las piezas de
ancho seis.

En el §4 hubo 68 845 366 ternas en el nivel cero, 71 853 casos en
el nivel uno y 2 656 656 en el dos. Se repitió el ensayo sin cortes
en diez casos. Pasaron al nivel final 29 206 casos, con 6 554 436
particiones ensayadas después de los filtros. En los dos órdenes
finales bastó la construcción especial para nueve treses en cuatro
casos. Los anchos mezclados terminaron 32 606 y 6 casos respectivamente.
No quedó caso pendiente, lo que completa la prueba candidata.
$\square$

El [programa C++17](control_once_unitarios_y_tres_caidas.cpp) necesita
el catálogo, con las aserciones activas. Se reproduce el
[registro](once_unitarios_y_tres_caidas.log) desde la carpeta de la nota.

~~~sh
c++ -O3 -std=c++17 control_once_unitarios_y_tres_caidas.cpp -o control_once_unitarios_y_tres_caidas
./control_once_unitarios_y_tres_caidas | diff - once_unitarios_y_tres_caidas.log
~~~
