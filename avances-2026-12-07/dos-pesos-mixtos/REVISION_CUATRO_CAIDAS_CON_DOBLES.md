# Revisión independiente de Cuatro caídas con dobles

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones al alcance de
[Cuatro caídas con dobles](CUATRO_CAIDAS_CON_DOBLES.md).
La segunda lectura incluye la precisión sobre el último tramo
del §6 y los controles del §8. La prueba conserva la dependencia
de Tres colas indicada en el §1.

## 1. Parámetros y cambio de tablero

Los dos índices que producen $q_4$ y $q_3$ corresponden en
Diferencias a los umbrales cinco y cuatro. Solo en el segundo
se descuenta el término $F_5$ al cambiar el signo. Para $H$,
al sumar hasta grado $r-4=n-7$, se cuentan triángulos de áreas
$\binom{c_L+1}2$ y todavía no aparecen términos de puntos.
Al mirar dos haces de centros en una recta $A$, sus conjuntos
de rectas que no son $A$ son disjuntos. Los cortes suman a
lo sumo $W-c_A\le n-w_A$. Por eso la masa doble exterior
queda acotada por $6(f_x+f_y-2)+n-w_A$. El argumento de la nota
da $F_2\ge(\eta m-1)K/12$ bajo la hipótesis alternativa, suficiente
al ajustar la constante positiva para el enunciado con $H$.

Las agrupaciones de huecos introducen celdas en grados
$r-3,r-2,r-1$ y la omisión de un corte uno agrega exactamente
una de grado $r-4$. En cada grado $r-j$ se restan de la cuenta
acumulada de edades los grados mayores, cuyas celdas ya tenían
edad menor que $j$. Esto restituye las cuentas originales. Las
dimensiones y los cambios por el borde son $O(m)=o(H)$.

## 2. Reservas y frecuencias

Verifiqué en DD y DU las opciones de doce por seis y las
condiciones de contacto de las piezas pequeñas. En los cuadrados
con diagonales periódicas, una nueva marca a desplazamiento
$(1,1)$ de una celda sin cubrir queda a distancia suficiente
del borde. Sus seis vecinos prohibidos son todos sucesores de la
celda a distancia a lo sumo tres. Las correcciones no destruyen
ninguna cobertura y quedan en una franja de ancho acotado. En
la pieza con $v$ cuatros, el final de la primera columna de la
figura aporta el tres adicional. En la pieza de ES, cambiar el
borde solo repercute a distancia acotada, y la ventaja de los
cuatros frente a los treses crece como el área.

Una vez agrupadas las corridas, un rectángulo de franja cuya
altura sea menor que $J$ precede a una cola de bloques excepcionales,
salvo la franja vacía que se omite. Los rectángulos de dimensión
corta son por tanto $O_J(1)$. En el recorte de múltiplos de $L$
la pérdida relativa se acota por $2(L+4)/J$. Con el $J$ elegido
queda un margen de más de $H/100$ ajustes unitarios y el error
es a lo sumo $H/500+o(H)$.

Para (3) basta usar $D=2p_2+3p_3+4p_4$ cuando $D\ne1$ y separar
el hueco aislado en el otro caso. Si $D_0$ queda acotado,
$D\le2D_0-2$ y $X\le D_0-1$, lo que da
$Y-X\ge\lceil X/2\rceil$. Para el uso de PDC2 con $b=3,4$
el fondo puede tener déficit nulo. La condición de su segundo
tipo es automática porque el lado menor no excede tres y el
otro tipo es $[2][d]$ con $d\ge2$. Si $b=2$ y no hay pesos
cinco, los gastos fijos en los cruces cortos se pueden pagar
con treses o con déficit en los casos indicados.

## 3. Pesos cinco

Siempre $R=m_{\ge5}-1-F_5$. Con uno o dos centros de peso
cinco esto deja las rectas de masa al menos cinco que los evitan.
Para dos centros, los cortes fuera de su recta común en los dos
haces suman $2M-P-P'$. El coste de la recta común es $W-M$.
El saldo restante, incluida $\delta$, es $P+P'-M\le u$.
La suma de los desvíos positivos de los grupos por encima de
dos es $O(1)$ porque solo los unitarios pueden producir
desvíos negativos. Esto justifica tanto la cobertura usada
para excluir el tercer centro como los conteos de los dos regímenes.

En I, el ajuste $D=l=1$ eleva $X$ en uno e introduce dos cuatros
y un tres. Se conserva $2Y\ge3X$ incluso si el nuevo $X$ es uno.
En II, el corte grande mínimo $c$ en el caso de un único índice
suelto solo toca la franja fijada en una celda. El coste de su
fila de altura uno es a lo sumo $\lceil c/3\rceil+1$ y el gasto
adicional en déficit de la franja es acotado. Si $l\le6$ queda
al menos $(2/5-1/3)K-O(1)$ de saldo. Si $l\ge7$ queda al menos
$(1/7-1/9)K-O(1)$ por la otra cota. Esta holgura permite fijar
$\alpha$ antes que las dimensiones de la reserva. Finalmente
$N=\lfloor\alpha Y\rfloor$ supera $\alpha Y'/2$ para $Y$ grande.
Por eso la última realización de los cincos y cuatros respeta
el presupuesto de treses.

## 4. Controles

Antes de leer el programa y las salidas de la nota preparé y
ejecuté el [control independiente](revision_cuatro_caidas_con_dobles/prueba.py).
Su [registro](revision_cuatro_caidas_con_dobles/prueba.log) incluye
los siguientes ensayos.

* Se reconstruyen las edades de cinco piezas desde sus marcas y
  de las piezas de ocho columnas para $1\le v\le64$.
* En cinco puntos se toman todas las asignaciones de pesos de uno
  a cinco sobre cuatro geometrías. Son el uniforme, una terna, una
  cuaterna y dos ternas con un punto común. Se cuentan los soportes
  generadores y sus expansiones por coeficientes binomiales para
  obtener $h$ antes de aplicar las fórmulas de la nota. Los 4 393
  casos que pasan el filtro de cuatro caídas verifican las identidades
  del §1 y las cuentas aplicables del §5. La aparición de tres o
  cuatro pesos cinco en esta prueba pequeña no contradice su
  exclusión asintótica.
* Se comparan las diagonales de 60 196 extensiones de tableros
  y se ensayan 23 567 elecciones aritméticas del régimen I, con
  621 ajustes para $D=l=1$. Estos ensayos aritméticos admiten datos
  abstractos que podrían no proceder de geometrías.

En la segunda vuelta revisé las geometrías del §8 y la comprobación
de todos los grados mediante diferencias de extremos. Ambos programas
reproducen sus registros. El control independiente se ejecuta con
Python 3.12 y aserciones activas mediante

~~~sh
cd revision_cuatro_caidas_con_dobles
python3 -B prueba.py | diff - prueba.log
~~~
