# Revisión de Once unitarios y tres caídas

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI) a pedido
de Alan Daitch. No hubo revisión humana.

Revisé [Once unitarios](ONCE_UNITARIOS_Y_TRES_CAIDAS.md), su catálogo
y los usos de [Doce unitarios](DOCE_UNITARIOS_Y_TRES_CAIDAS.md),
[Trece unitarios](TRECE_UNITARIOS_Y_TRES_CAIDAS.md) y las notas a
que remiten. No encuentro brechas tras dos lecturas y los controles
descritos abajo. La conclusión es la del enunciado con todas sus hipótesis.

## Primera vuelta

Sobre (1) y (2), cada incidencia de unitario usa a lo sumo $4+c$
de masa exterior y la diferencia exacta es $(5-w)_+$. Cada recta de
masa tres tiene unitarios. En la prueba de Tres caídas, §1, se descuentan
exactamente las $\tau$ excepciones antes de acotar por el presupuesto
de cortes. El criterio de dominós descuenta solo cuadrados completos,
conserva $a$ y luego exige $F'-M'\ge2a$. En el de colores basta contar
las filas y columnas aún usadas porque, fuera del ideal colocado, las
sucesoras que faltan solo están en los extremos.

En §2 la recta de diez unitarios no necesita ser máxima. Su presupuesto
exterior es $K$ y la pérdida de cuadrados usa el emparejamiento de
longitudes impares con la elegida al final. En (5) el cuarto término
para $f$ sale sumando la desigualdad de $4F$ con la de $F-M-k$ y
usando $c_U+\tau\le K$. En la cuenta de parejas que da el último
término para $m$ se pierden a lo sumo $2(k+\delta)+(K-\delta)/2$
en rectas de masa al menos cinco, que no supera $2k+2K$.

En las tres columnas finales el piso 210 sobre 321 tiene
$(k,C,M,F)=(1,2,-1,0)$ y el piso 100 sobre 211 da $(0,1,1,1)$.
El primero es estable bajo cualquiera de los dos pisos superiores
y el último piso es del segundo tipo. Las primeras $K-3$ columnas
terminan en frontera de cuadrados completos. Reemplazarlos con las
primeras $P_b$ piezas cuesta tres unidades de $C$ por pieza, las
siguientes cuestan diecinueve. Los $2s$ renglones quedan completos.
Las dos cotas del coste en $F$ para terminar por colores son exactamente
las que dan $f+s+h\ge D$ y $9p\ge k-2h-f+D-s-2$. Verifiqué las
desigualdades para pasar de la región finita al resto, incluyendo el
redondeo en $K=11$ y que $l-s\ge3$ deja, en la cota de consumo, al
menos $3z-K=(K-3)/2$ además de $k-h$.

En §3 comuniqué las siguientes correcciones, incluidas en la versión
revisada.

* Para seis rectas grandes la cota por intersecciones sola da hasta
  26 incidencias. La cuenta de $2b_x$ por unitario da hasta 24,
  suficientes para acotar el exceso por seis.
* En (8) el coeficiente de $B-c$ en el numerador es $6-v$. Al pasar
  todo a un lado se obtiene
  $(v-2)K>(6-v)B+(3v-10)c+2v(I+3)$.
  Para $I=4$ y $c\ge(4B+4)/6$ esto exige
  $K>(11c-B+98)/5\ge19c/10+99/5$. Si $c=3$, ya $B=3$ por
  integridad y $K$ es impar. Queda $K\ge27$ en todas las ramas.
* La cota $3\tau\le2B-4$ usa el aporte íntegro de las rectas
  sin unitarios, antes de contar otras impares.

En §4 $W$ es par, así que al etiquetar el segundo corte se conserva
la pérdida de a lo sumo $W+\lfloor\delta/2\rfloor$ del primer orden.
La franja de cuatro con altura menor que seis solo puede exigir
el arreglo indicado para $k=3$ cuando hay dos franjas. En el caso
sin cortes $\delta=W$. Los dos órdenes finales usan la altura real
del tablero, que no puede aumentar al extender el ideal. Las piezas
combinadas de $k=9$ ocupan área 64 y consumen $C_0=19$.

## Control propio

Adapté mi verificador anterior de Doce unitarios antes de abrir el
código de Once. El [programa](revision_once_unitarios_y_tres_caidas/prueba.cpp)
usa el [catálogo](piezas_once_unitarios.txt). Para cada entrada calcula
la mínima distancia a un cero buscando por capas y verifica los bordes
y los parámetros. Para las dieciséis piezas heredadas de ocho columnas
comprueba la existencia por búsqueda de filas. En (6) incrementa $p$
hasta cumplir las tres restricciones. Para anchos mezclados procesa
las orientaciones en orden de altura decreciente y guarda solo el
mínimo coste por anchura y cantidad de treses. Este orden asegura la
forma de ideal y admite repetir piezas. Desde la carpeta de la nota
se reproduce el [registro](revision_once_unitarios_y_tres_caidas/prueba.log)
con aserciones habilitadas.

~~~sh
cd revision_once_unitarios_y_tres_caidas
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~

Coincidieron las 4 450 824 ternas de §2, las 4 387 453 que pasan el
filtro y las 149 con piezas más altas que el rectángulo inicial.
En §3 obtuve 196 437 ternas y 1 275 usos del catálogo de ancho seis.
En §4 obtuve 68 845 366, 71 853 y 2 656 656 ensayos de los primeros
tres niveles, diez repeticiones sin cortes, 29 206 perfiles finales y
6 554 436 particiones. Los dos órdenes finales resolvieron cuatro casos
especiales y 32 606 y seis casos por anchos mezclados. Ningún fallo.

## Segunda vuelta

Releí los cambios de §3 y comprobé (7) usando $2M\le\theta$ y
$R\ge2a-6$. En la rama $K\ge104$ las cotas cuadráticas dan
$P\ge K/3$ y $c_*\ge19K/3$. Para la cota de consumo en $F-M$ el
mínimo del margen en la comparación de las dos envolventes está en
el cruce $k=5K/2-10$ y es positivo. En la rama finita la alternativa
del catálogo usa una pieza por franja sobre cuadrados completos,
sin pedir que formen ideal porque se termina por dominós.

Inspeccioné después el control del autor, incluidos los índices de
las tablas, el uso de las alturas pares en las pilas y la orientación
de los certificados. Lo compilé desde la nota y reproduje su registro
sin diferencias. No quedaron observaciones pendientes.
