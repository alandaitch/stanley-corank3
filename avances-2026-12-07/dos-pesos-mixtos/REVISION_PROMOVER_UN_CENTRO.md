# Revisión de Promover un centro y liberar una cara

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura y casos previos

Revisé [Promover un centro](PROMOVER_UN_CENTRO.md), abreviado PC, junto con [Canje de rayos](CANJE_DE_RAYOS.md), CR, [Exceso de parejas](EXCESO_DE_PAREJAS.md), EP, y [Formas de cuatro](FORMAS_DE_CUATRO.md), FC. El corolario se reduce a PC con $a=1$ y $b=2$. Si tras la reducción de FC queda un solo unitario entre al menos dos centros distintos de $p$, hay al menos un triple y vale el caso 1 de EP. Si quedan al menos dos unitarios, FC, (3), da el presupuesto de PC, incluido el caso sin triples.

Para $t=0$ y $B<s$ conté de nuevo la longitud a colocar en $V,W$. Las entradas de valor uno cuestan tres y las otras a lo sumo dos veces su valor. Si se envían $\lceil l/3\rceil$ ternas a $W$, en $V$ queda un coste de a lo sumo $2(R-l)+2l$. Las dos capacidades restantes permiten perder hasta dos posiciones por paridad ya que la masa total sin unos es $2B-R\le2s-2$. Las partes que siguen a $p$ en su eje miden a lo sumo tres. El último corte de llegada que no pasa de un corte exterior anterior está a distancia a lo sumo dos, cubierta por el peso de $p$. En el otro eje se refina la primera composición.

En el exterior impar con $B\ge s$ y $o\le u$ se obtienen $B\ge R+m$ y $us-2B+R\ge u-o$ sin usar $t>0$. La construcción de EP, §2, por subdivisión de la parte impar sigue funcionando. Cuando $t=0$ no crece ninguna parte y el mismo núcleo conserva su cuenta de parejas. En el exterior par con una sola parte larga, una pérdida por paridad solo puede darse en su fila y en ese caso hay un uno disponible por la paridad del total. Si $R=0$ faltan largas de las filas de peso $a$ y el posible coste exacto de $2s$ se trata por FC, §3.

## 2. Identidad de la promoción

Con $B\ge s$ y al menos dos entradas, la primera fila nueva de peso $a+b$ ocupa a lo sumo $2R$ posiciones con las partes no unitarias. Las filas de peso $a$ alcanzan para $B-s$ doses. En el único caso impar que llega a este paso, $u<o\le R\le s/2$ da $R+u-1\le s$.

Tras la dilatación y las inserciones, el numerador invertido se puede comparar con el original dejando de lado el subespacio generado por $1,X,X^2$, con $X=x^b$. Esto funciona incluso cuando no se prescribe la cuenta de parejas de la nueva lista. La parte del núcleo de grado superior a dos en $X$ queda determinada por sus coeficientes simples de grados hasta $d-3$ antes de dilatar. Las correcciones de la inserción de CR, (4), cancelan las longitudes de los grupos comunes y de las partes de tamaño al menos tres que aparecen en el núcleo.

La contribución de $p$ antes del signo menos era $\sum_{k\in P_p}(X^{k+2}-X^2)$. Así el término de una parte unitaria de $p$ también exige excluir un cono de longitud tres. La expresión de PC, (3), vale por expansión para cada $q$ en ambas clases de filas. El cambio conjunto en esa expresión es cero por $X-1-(X^2-1)+X(X-1)=0$. Solo se suman comparaciones en el subespacio citado. La diferencia final es de la forma $A+BX+CX^2$ y se anula a orden al menos tres en uno, de modo que es nula.

## 3. Capacidades, proyección y segunda lectura

La capacidad de abscisas de la cara $X=0$ es $s-1-r_*$. Si falta la primera parte de tamaño $k$ tras el prefijo colocado, hay menos de $k$ posiciones sin usar y por ello queda a lo sumo $r_*+k$ de longitud. El prefijo colocado contiene a $M$, así que $d_p\ge M+k-2$. El margen de la cara $Z=0$ después de colocar lo pendiente de $P_p$ y apartar $R_0$ es al menos $2R-4-2r_*\ge0$. Esto vale también si $r_*=0$, cuando en $Y=0$ solo puede requerirse el cono común.

Para separar los conos los exponentes de $Y$ fuera del común de la primera cara llegan a lo sumo a $r_*-1$. En las demás caras empiezan en $r_*$ o más. Entre $X=0$ y $Z=0$ se deja una posición intermedia en la abscisa $X$. El común usa el generador $Z^s$, de modo que su mínimo común múltiplo con uno de la tercera cara tiene grado al menos $d-1$. En la prueba de pureza los dos productos de un monomio de grado a lo sumo $d-4$ no pueden exigir ese grado. Verifiqué por separado los otros dos destinos del producto por $Z$ y la incompatibilidad con el producto por $X$, incluida la cota de $Y$ frente al común.

Un monomio de grado a lo sumo $d-3$ que queda fuera de la proyección exigida en la escalera tendría el intervalo $[x+1,d-z-1]$ sin corte. Sería múltiplo del generador de la parte larga correspondiente en $Y=0$. Esto da la primera inclusión y los cortes dilatados la preservan. En la transición de $a+b$ a $a$ la pérdida de un punto en la búsqueda del corte anterior se cubre con el peso de salida. Las demás inclusiones siguen de los refinamientos. La segunda lectura no dejó objeciones.

## 4. Control independiente

Escribí el [programa](revision_promover_un_centro/prueba.py) antes de ver el del autor. El [registro](revision_promover_un_centro/prueba.log) se reproduce desde esa carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

El programa construye particiones sobre exteriores numerados mediante una selección con semilla fija. Comprueba que ninguna pareja se use dos veces, completa las rectas de dos puntos y calcula el numerador original. En la construcción promovida mantiene la altura en $Y$ por cada posición de $X,Z$. Controla la separación de conos por mínimos comunes múltiplos, el cierre y la pureza del núcleo y de todas las inserciones. Compara el numerador final completo con el de las rectas iniciales.

| $u$ | $t$ | Ideales con $s$ par | Ideales con $s$ impar |
|---:|---:|---:|---:|
| 2 | 0 | 288 | 276 |
| 2 | 2 | 360 | 336 |
| 3 | 1 | 360 | 288 |
| 4 | 0 | 288 | 192 |

Se usaron $6\le s\le19$, las tres opciones de $g$ y los cuatro pares de pesos de PC, §5. Entre los casos hay centros de igual peso y rectas largas originales sin centros. Verifiqué 2 388 ideales y 114 879 coeficientes. Reproduje también el registro del autor con sus 648 ideales y 35 721 coeficientes.
