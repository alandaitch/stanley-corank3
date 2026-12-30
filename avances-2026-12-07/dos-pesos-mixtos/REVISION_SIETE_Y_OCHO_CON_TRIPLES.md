# Revisión de Siete y ocho unitarios con triples

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Siete y ocho unitarios con triples](SIETE_Y_OCHO_CON_TRIPLES.md), abreviado SO. Usé mi [revisión independiente previa](REVISION_TABLEROS_DE_DOS_TRIPLES.md) de [Tableros de dos triples o de uno](TABLEROS_DE_DOS_TRIPLES.md), abreviado TD. Escribí el [control independiente de SO](revision_siete_y_ocho_con_triples/prueba.cpp) antes de consultar el programa de SO. Usé la tabla de maximales como dato.

### Reducción y tamaños hasta 43

Con $U\le4$ se puede aplicar [Cuatro impares mixtos](CUATRO_IMPARES_MIXTOS.md) incluyendo los antecedentes que allí se indican. Con $5\le U\le8$ se usa [Cinco a ocho impares](CINCO_A_OCHO_IMPARES.md), abreviado CI. Con $u\ge9$ se usa TD. El complemento, después de las reducciones geométricas y de cantidad de clases, tiene precisamente los tres pares de SO. Se cumple $U\ge9$ y $V\ge1$, lo que da $W=U+2V\ge11$. Hay al menos un doble. El rango tres en ambos conjuntos de puntos se obtiene como en TD.

No puede haber $R=J-D=0$ en esos pares, pues el argumento del §1 de TD deja un solo doble y al menos diez unitarios. La cota sobre $R$ solo usa la existencia de un doble y $t\le2$. Las disposiciones de marcas y las franjas de TD funcionan con el tablero y los valores de $D,y$ independientemente de $u$. Los límites del primer filtro provienen de los §§2 y 5 de [Uno o dos triples](UNO_O_DOS_TRIPLES.md) o de las cuentas locales de TD. No usan $u\ge9$ salvo para reemplazar $U$ por una constante en (4) de TD. La nueva constante 9 da $F\ge136-W$ si $y\le-127$, mayor que $W+T-2$ para todo $W\le43$. Por arriba $y\le 2W\le86$. El límite de 23 dobles en el control de SO también alcanza. Las seis cantidades de parejas del §5 de TD y su distribución se conservan sin cambio.

En mi control de TD modifiqué las dos enumeraciones de tamaños, la constante del filtro, los límites para el grado en la lectura de la tabla y el inicio del recorrido. Verifiqué los vectores de la tabla descendiendo grado por grado desde el conjunto de maximales, con eliminación de repeticiones en cada grado. Para obtener los vectores exigidos por el barrido conté cada diagonal del tablero de [Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md), abreviado AS, y usé (1) de TD para el final. La comparación de los dos conjuntos es en ambas direcciones.

| Etapa | Cantidad |
|---|---:|
| Listas de cortes | 2 124 980 |
| Ternas que pasan el primer filtro y los criterios directos | 6 803 937 |
| Ternas luego de la primera interpolación | 2 531 526 |
| Ternas luego del filtro de parejas | 2 580 |
| Ternas luego de la segunda interpolación | 140 |
| Vectores distintos de la tabla | 140 |
| Coeficientes comprobados | 2 296 |

### Dos recuentos y tamaños de 44 a 65

La cuenta (1) de SO usa $U$ para los impares y $V+2$ para los de peso al menos dos. Al contar en ambos a cada triple, la masa sigue siendo $i+2j$. Si se elige una recta de $\mathcal S$, la masa exterior es $v+2z$ y la cantidad de puntos exteriores es a lo sumo $v+z$. Por ello $z\ge z_0$. En el presupuesto de cortes de las demás rectas, tras descontar uno por cada impar, cada término de $\mathcal S$ conserva al menos $2(j-2)$. Resulta la cota de $f$ con $z$ en vez de $z_0$ y bajar $z$ en una unidad no puede elevar la cota, pues $a\ge h_0$. Si no hay recta elegida, el factor $a-2$ y el de la resta se anulan. En ambos casos la corrección a $U(U-2)$ en $K$ es al menos $a(a-2)+(a\bmod 2)$. Esto da $g_0$. La cota inferior de $K$ usa la no colinealidad de los impares como en TD.

Enumeré primero $U,V,a,B$. Para $c=T-l$ recorrí $o-(B\bmod2)$ con la paridad de $c$, entre cero y $c+1-(B\bmod2)$ inclusive. Esto cubre exactamente las posibilidades del §4. El mínimo de $g_0$ fue 8 y el de $f+3g_0-2W-\sigma$ fue cero, sobre 1 820 929 tuplas. Luego $D\le q$. Con $T=7$ quedan exactamente cinco unitarios y un doble en el exterior. El número de puntos de peso al menos dos de la recta máxima es $V+1$, de donde $F\ge5V$.

Tras retirar las tuplas que funcionan directamente quedan 273 con $p=1$ y 36 con $p=2$. Para comprobar el espacio acumulé uno por cada rectángulo de ancho seis y altura doce con sus protecciones de dos celdas en cada dirección mediante las dos inclusiones de AS, §5. Para el área desconté sucesivamente el mayor corte posible al presupuesto $W$. Es la peor elección por convexidad. En estas tuplas verifiqué $g_0\ge8p$, $f+3g_0-2W-\sigma\ge24p$ y $2H_0-4(W+T-3)+3A_0\ge192p$. Por (5) de AS y $8D=2H-4F+3A$ se sigue, en la rama $F\le W+T-3$, que $q-D\ge3p$ y $D\ge24p$. Si $b=q-3p-D$ se dispone de $27p+b$ cuadrados y
$$
          4(F-F_0-2b)=3(A-\sigma+8p)\ge0.
$$
Con esto se cumplen todas las condiciones de AS, §3.

## 2. Segunda lectura

Para $W\ge66$ tenemos $V\ge28$. En (2) de CI la demostración algebraica admite $U=9,10$, y los dos márgenes que se requieren son positivos. En la rama $a\le6$ el descuento de un punto por impar permite usar $2(W-l-o)$ como cota de la resta de (1) de SO. La diferencia de la cota resultante con $V+U/2+\max(l,o)+5$ es al menos $2V-5U/2-5>0$. Para $a\ge7$ y $v=1$, la diferencia es al menos $4z-2-U/2-5>0$ por $z\ge5$. Para $v\ge2$ es al menos $V+z-8-U/2-5>0$. Se obtienen $F\ge F_0+4$ y $F\ge l+8$. Si $T=7$, $5V\ge2W+7$. Si $T\ge8$, en AS, §5, solo intervienen esas dos cotas, $g\ge0$, $A\ge o-l+3$, $W\ge66$ y las identidades del tablero. En particular el empleo de $g\ge0$ queda cubierto por CI.

Volví a recorrer las reducciones y los dos tramos finitos de SO. La comparación con el programa de TD confirma los cambios indicados en el §6 de SO. Las divisiones enteras con numerador potencialmente negativo en $z_0$ y en la resta de $f$ quedan bajo un máximo con cero, por lo que no alteran las cotas. El [registro independiente](revision_siete_y_ocho_con_triples/prueba.log) se reproduce desde su carpeta con aserciones activas.

~~~sh
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba ../maximales_siete_y_ocho.txt | diff - prueba.log
~~~

También ejecuté el control de SO y obtuve su registro. Coincidieron los recuentos de listas y ternas después de los criterios directos, los vectores necesarios, la tabla y los márgenes del §4 en ambas verificaciones. No quedaron observaciones abiertas en la segunda lectura.
