# Revisión de dos tramos con pagos obligatorios en las filas finales

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Revisé de forma independiente el argumento a mano, sin consultar programas del autor. No encontré fallas en el lema para $D\ge7$. Su alcance es el calendario numérico. En el caso separado de dos demandas máximas hay un pago simultáneo aunque $d\le a-2$. Los pagos en las $d$ filas obligatorias de cada color sí se hacen en filas distintas dentro de ese color. Conviene precisar esta diferencia en §6.

## 1. Pagos y sustituciones

Una capacidad $w$ contribuye una letra exactamente en $w$ filas. Las parejas complementarias y el centro dan $Da/2$ letras en total. Quitado un pago desde cualquiera de los extremos, el resto de cada tramo se sigue pudiendo emparejar a dos letras por activación hasta dejar solo una suelta en cada fila impar. El número de impares iniciales es la suma alternada de las capacidades decrecientes porque se cuentan los intervalos sucesivos de cardinal impar.

Con $z$ pagos en filas distintas, se alcanzan al menos $O+z-H$ impares. Esto da $L\le2H-O-z$, además de las cotas $H$ y $O+z$. La oferta $G=(S-L_M-L_N)/2$ es entera. Luego $G\ge\lfloor S/3\rfloor$ equivale a $3G\ge S-2$, es decir $3(L_M+L_N)\le S+4$. El reparto usual da $L_M\le a-m$ para cualquier elección de los pagos.

Solo hace falta sustituir una fila cuando $0<z<d\le H$. Todos los pagos se mantienen en $[1,d]$ en ese caso. Si $d\le z$ ya se usa la fila $d$ siempre que sea positiva. Si $d>H$ el requisito sobre esa fila no se aplica. Las sustituciones de los dos tramos son independientes porque sus letras son disjuntas.

Para $n=0$ los $D\ge8$ dan $S\ge3a+1$ y basta $L_M\le a-1$. Si $D=7$, la simetría en número impar de capacidades da $O_M=h$. Para $m\le h$ se tiene $3(a-1)\le7h-m+4$. Para $m\ge h$ la cota $3h-2-m$ exige solo $m\ge h-5$.

## 2. Siete, ocho y nueve

**Siete.** En la rama $E\le h$, el máximo del segundo tramo es $a-2$ y cubre $n$. La suma de pérdidas $h+2+E$ alcanza si $4E\le4h-2$. Para $E=h$ se puede conservar la fila 1 del primer tramo, pues $m\ge2$. Esa coincidencia baja dos unidades. No condiciona el pago del segundo.

En la otra rama los impares iniciales de $N$ son $1,2,[4,h],a-2$. Con $h=4$ ya se tienen cuatro filas distintas, $1,2,4,6$. Desde $n=3$ una sustitución puede retirar la fila par 3. Con $n=2$ se conserva al menos una impar y con $n=1$ no hace falta conservar ninguna. Para $n\le h$ la cota $3h-E+2$ exige exactamente $E\ge h+1$. Para $n>h$ basta $h+2$ por $S\ge3h+3$.

**Ocho.** Con dos pares complementarios consecutivos por lado se tienen $O_M=O_N=2$, con primeras impares 2 y 4. El máximo del segundo es $a-3\ge a/2$ porque $a\ge9$, así que se cubre $n$ en todos los usos de esta rama. La cota $E+4$ alcanza para $E\le a-2$. Cuando $E=a-1,a$ y $n\ge4$, conservar las dos primeras impares da $L_M+L_N\le E$, incluso si hay dos sustituciones. La fila 1 se puede quitar en ambos tramos.

En el reparto usual el segundo tiene $H=a-2$, $O=a-6$. Para $E\ge a+1$ la cota $2a+2-E$ exige precisamente $E\ge a+1$. Si $E=a-1,a$ y $n\le3$, la otra estimación da $2a-E$, suficiente ya para $E\ge a-2$.

**Nueve.** Con $E\le3h-2$ el segundo máximo cubre $n$ porque $2(a-3)\ge3h-2$ desde $h=4$ y aquí $h\ge5$. En $M$ los impares iniciales son $1,[3,h],a-1$. Quitar 2 si $m\ge2$ evita reducir la cantidad de coincidencias. Para $m=1$ alcanza la cota cero. La suma de pérdidas es a lo sumo $h+4$ si $m\le h$, suficiente por $E\le2h$. Para $m\ge h$ se obtiene $E-h+4$, que exige $4E\le12h-8$.

En la otra rama $N$ es simétrico de cardinal impar. Las posiciones reflejadas tienen el mismo signo, por lo que su suma alternada da $h$. Con $L_M+L_N\le5h-4-E$ basta $E\ge3h-8$, más débil que la hipótesis.

## 3. Diez en adelante y excepción de dos máximos

Para diez, $O_N=4$ porque las cuatro capacidades mayores aportan dos unidades a la suma alternada y las cuatro menores otras dos. Para $n\le a-4$ la condición suficiente se reduce a $2n-m\le a-4$. Para $n\ge a-3$ se reduce a $E\ge2a-14$, asegurado por $E\ge2a-6$. Para once, las dos cotas por simetría exigen respectivamente $2n-m\le h+2$ y $E\ge2h-8$. Para $D\ge12$ basta $3(2a-m-2)\le6a-E+4$ por $E\le2m$. Todas estas cuentas valen para filas prescritas arbitrarias dentro de la oferta.

En el caso $m=n=a-1$ las $k=D-4$ capacidades centrales están entre 3 y $a-3$. Después de quitar una letra quedan en cada fila tantas letras como capacidades centrales presentes. La oferta de parejas es la suma de las posiciones pares de la lista central decreciente. Para $k=2r$ esa suma es $r(a-1)/2$ y basta $r(a-3)\ge4$. Para $k=2r+1$ es $ra/2$ y basta $(r-1)a\ge4$ salvo $r=1$, en que la parte entera buscada vale exactamente $a/2$.

El segundo color usa $a-2$ filas distintas y cobra una vez más en la fila 1 con auxiliar. Si $d\le a-2$ se cubren las $d$ filas finales aun sin contar el pago adicional. Nunca hay aquí $a-1$ filas distintas de pago del segundo color. Cuando $d\ge a-1$ requerir $a-1$ filas distintas de ambos colores fuerza los dos pagos en la fila $a-1$, donde hay una sola letra. La excepción y la limitación del enunciado son necesarias.

## 4. Control aritmético

Escribí un control independiente, [revision_final_tramos.py](revision_final_tramos.py), que forma directamente los tramos, contempla las sustituciones posibles y cuenta en cada fila la parte entera de la mitad de las letras restantes. No usa las cotas de impares. Para $7\le D\le14$, $D+1\le a\le27$ con la paridad exigida, recorrió 304 520 tuplas $(D,a,m,n,d)$, limitando $d\le a-2$ en el caso excepcional. Ninguna contradicción. Los índices son parámetros aritméticos, sin enumerar matroides. Este control acompaña la prueba a mano.
