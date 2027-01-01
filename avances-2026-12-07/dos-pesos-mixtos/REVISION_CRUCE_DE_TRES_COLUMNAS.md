# Revisión del cruce de tres columnas

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata de CTRCX1 a mano, revisada por IA.
El corolario usa un antecedente asistido por cómputo.
Ningún humano revisó este texto.
No hay prueba general.

Revisé [Cruce de tres columnas](CRUCE_DE_TRES_COLUMNAS.md) en dos vueltas.
Usé un programa propio sin leer programas ni registros del autor.
Tomé como antecedentes las fórmulas de FPUX, DMPX, CDFX1 y AETE1.

## Primera vuelta

### Contactos y separación

Escribamos $p=c+1$ y $m=\lceil(t-c)/c\rceil$.
Así $mc<t\le(m+1)c$.
Las abscisas de las columnas son $1-b,\ldots,0$, $1,\ldots,p$
y $p+1,\ldots,p+t$.
Llamemos $M$ a la suma de las coordenadas de un destino.
Desde una celda fija basta comparar $M$ entre los destinos alcanzables.

Las esquinas de base tienen sumas
$$
             r,\qquad p,\qquad p+t+c-mc\le p+2c .
$$
La marca $(r,c)$ tiene suma $c+r$.
Cuando $r>0$ esta suma alcanza al menos $p$.
Cuando $r=0$ no puede alcanzarse desde la columna de ancho $p$.
La siguiente marca de abscisa $c$ tiene suma $2c+r+1$.
La esquina de abscisa $p$ tiene suma $3c+r+2$.
Todas las marcas diagonales tienen suma $p+2c$.
Estas comparaciones impiden atajos desde las regiones ordinarias inferiores.
Tampoco puede mejorarse una capa anterior más profunda mediante los nuevos destinos.

En la columna izquierda el tramo hasta la fila $c$ usa $(r,c)$.
Su edad máxima es $b+c-2$.
La esquina siguiente queda en $(0,2c)$.
Su suma es menor que la de la marca de abscisa $c$.
Desde esa fila hacia arriba las marcas externas alcanzables
exigen al menos $c$ pasos horizontales desde el borde.
En la tercera columna solo son alcanzables marcas propias.
En la segunda las marcas externas quedan debajo de su cima.
Esto mantiene las continuaciones ordinarias.

### Histograma de la columna central

En las abscisas $1,\ldots,c$ hasta la fila $c+r+1$,
usemos primero el rectángulo completo con esquina $(c,c+r+1)$.
La marca $(r,c)$ mejora exactamente el rectángulo inferior de ancho $r$ y altura $c$.
La mejora es de $p$ pasos.
La diagonal no mejora ningún destino porque $2c+r+1<p+2c$.
Resulta
$$
              [c][c+r+1]+(1-z^p)[r][c]=R_p+[r][c].
$$
La edad máxima de esta parte es a lo sumo $2c-1$.
Para las celdas fuera del recorte y debajo de su techo
la peor abscisa es $r+1$.

La franja final completa de altura $c$ da $R_p$.
La esquina de la tercera columna tiene suma $p+t+2c>3c+r+2$.
Por eso no mejora la esquina propia.
En la abscisa $p$ quedan las filas desde uno hasta $c+r+1$.
Las primeras $c$ filas llegan a $(p+c,c)$.
Las demás llegan a $(p,2c+r+1)$.
Así se añaden $z^c[c]+z^c[r+1]$.
El total central es
$$
                            2R_p+[p][r]+D_r,
                  \qquad D_r=z^c([c]+z^r).
$$
Las nuevas edades tampoco superan $2c-1$.
La cuenta incluye $r=0$ y $r=c-1$.

### Histograma de las otras columnas

La columna izquierda aporta $z^r[b][c-r]$.
En la tercera usemos coordenadas locales desde uno y altura relativa al techo.
En la banda superior de altura $c$ se usa la esquina superior propia.
En cada banda inferior de altura $c$ hay una marca de abscisa local $ic$,
con $1\le i\le m$, al nivel superior de la banda.
En cada fila, sea $v$ la distancia vertical hasta ese nivel superior.
Las primeras $ic$ celdas dan $z^v[ic]$.
Las restantes usan la esquina del techo y dan $z^{v+ic}[t-ic]$.
Así cada banda aporta $R_t$ y el total es $(m+1)R_t$.
La edad máxima es $t+c-2$.

La cuenta completa conserva los empates hasta la edad $c-1$.
En efecto, los términos $[p][r]-[b][r]$ y $D_r$ desaparecen en esos grados.
Por tanto los triángulos iniciales son internos y disjuntos.

### Errores y cierre de fases

Las alturas incorporadas son $c-r,2c+r+1,(m+1)c$.
Restando las tres referencias queda
$$
                 ([p]-[b])U_r+D_r-R_p/c .
$$
Así el error vale $w(D_r-R_p/c)$ por CDFX1.
La suma de fases aumenta una unidad.
El paso empieza en $(r,0,0)$ y termina en $(0,r+1,0)$ módulo $c$.
Se puede pasar al índice siguiente mediante IAL inicial de monto $a=c-r-1$.
Si $a>0$, la primera altura positiva de la tercera columna es $a$.
El contacto pide $t+a\ge c+a$.
Para $a=0$ no hace falta ajuste.
Este procedimiento recorre todos los residuos incluso cuando $3\mid c$.

Las operaciones de una fila menos de UMTX, §4,
dan la desigualdad opuesta por índice.
La condición de contacto solo usa $t\ge c+2$.
La extensión a $b>2c$ mantiene la cota de edad $b+c-2\le t+c-2$
en la izquierda y no afecta el contacto terminal.
El cierre mediante CDFX1 conserva la suma de fases entre operaciones.
Por tanto todos los valores $w(D_r-R_p/c)$ son cero.

## Segunda vuelta

### Anulación de los anchos restantes

Con $w(R_p)=0$, las igualdades del ciclo anulan $g_0,\ldots,g_{c-1}$.
Tampoco queda una contribución libre de los grados menores que $c$.
En efecto, los empates reducen esa contribución al valor de $R_p$.

Tomemos $L=b$ o $L=t$ y pongamos $s=L-p\ge c$.
Con la normalización temporal, $F_{pL}(1)=0$ implica
$$
                W_L=c\,w([L]-[p])=c\sum_{i=1}^s g_i .
$$
El relleno derecho de separación $c$ mantiene protegidas las columnas anteriores.
La primera abscisa posible en el relleno es $c$ en coordenadas locales.
Los grados del relleno llegan solo hasta $2c-1$.
Comparando igual área y aplicando inserción se obtiene $W_L\ge0$.

Revisé independientemente el reemplazo de anchos $p,L$ por $c,L+1$.
La primera columna nueva tiene altura por bloque $L$.
En su borde derecho cuesta a lo sumo $L-1$ subir a la marca.
La otra columna nueva exige al menos $L$ pasos horizontales.
En esta última las dos marcas de cada bloque tienen distancia de separación $c$.
Entre la segunda y la primera siguiente hay retroceso horizontal uno y avance vertical $c$.
Así no se pierden celdas de los triángulos iniciales.
Los bloques conservan sus edades y satisfacen la cota $L+c-2$.

La expresión de su histograma admite una reducción directa.
En la diferencia con $2R_L$, los términos desde el grado $L$ se cancelan.
Queda
$$
             Q=2R_L-z^{2c-1}[L-2c+1].
$$
El término restado tiene valor $\sum_{i=c-1}^s g_i=W_L/c$.
Esto incluye $s=c$, cuando solo quedan dos grados en el término restado.
En una altura común múltiplo de $c,L,2c-1$ obtenemos
$$
             \frac{c}{L}W_L+\frac{c}{2c-1}(2-1/c)W_L\le W_L .
$$
De aquí $W_L\le0$.
La prueba vale también cuando $b=t$ y no requiere distinguir las dos copias.
Los dos signos dan $W_L=0$.

La normalización temporal coincide entonces con la inicial.
La suma de los tres rectángulos ya tiene valor cero y área positiva.
Para AETE, §3, la anchura total satisface $b+p+t\ge t+2c+2$.
Se dispone de la anulación necesaria hasta $2c-1$ y de los tres valores rectangulares.
La ampliación y la separación de conos completan CTRCX1.

### Aplicación a la recta

Para $b=p$ se usa DMPX1.
Para $p<b\le2c$ se usa RAEX1.
Los tres intervalos cubren los anchos posibles con $p\le b\le t$.
En particular se admiten repeticiones y divisores comunes.

Con al menos seis exteriores y al menos tres grandes,
elijamos el peso $p=c+1$ y dos grandes más.
El carácter entero de los pesos asegura que ambos son mayores o iguales a $p$.
AETE1 permite aplicar el resultado a la lista completa.
Si hay seis exteriores o más y a lo sumo dos grandes, sirve SEG1.
La única pareja posible de grandes determina una sola recta.
Así como máximo una lista los reúne en el mismo grupo.
Los centros de peso $c$ cuentan para el intervalo de SEG1.
Con masa exterior fija solo hay finitas listas de pesos.
Se puede tomar una cota común para la cantidad suficiente.

La versión revisada explicita estas condiciones.
También identifica el antecedente asistido por cómputo para hasta cinco exteriores.
Verifiqué el alcance de ese antecedente en [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
La revisión actual toma ese resultado como antecedente y no repite su cómputo.
No encontré objeciones pendientes a CTRCX1 ni CTRCX2.

## Control reproducible

El [programa](revision_cruce_de_tres_columnas/revision.py) reproduce
el [registro](revision_cruce_de_tres_columnas/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_cruce_de_tres_columnas
python3 -B revision.py | diff - revision.log
~~~

Verifiqué todas las ternas con $2\le c\le6$,
$c+2\le b\le2c+2$ y $b\le t\le2c+3$.
Para $7\le c\le9$ añadí por cada $c$ las parejas
$$
                   (c+2,c+2),\ (2c,2c),\ (2c+1,3c),\ (3c,4c+1).
$$

* Las 117 ternas incluyen 30 con $\gcd(c,b,t)>1$.
* Construí 581 cruces y 464 intercambios de alturas no triviales.
* Verifiqué 1 875 215 celdas.
  De ellas, 250 947 corresponden a operaciones fuera de los tramos ordinarios.

En cada ciclo partí de las fases nulas.
Puse márgenes ordinarios y completé las tres columnas a la misma altura $H$.
Verifiqué la separación mediante diferencias de coordenadas.
Calculé las edades mediante mínimos de las vecinas superior y derecha.
Comparé cada celda ordinaria con su edad propia y cada tramo especial con su histograma.
También verifiqué la identidad global
$$
 cQ=H(R_b+R_p+R_t)+2([p]-[b])\sum_{r=0}^{c-1}cU_r
                      +c(c+1)z^c[c]-cR_p .
$$
El factor dos cuenta la aparición de cada monto en cruces y ajustes.
La verificación usa todos los coeficientes sin aplicar el funcional $w$.
