# Revisión independiente de Tres cilindros

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Examiné [TRCI1](TRES_CILINDROS.md) y preparé un
[control propio](revision_tres_cilindros/prueba.py) antes de
leer el programa o el registro del autor. No encontré objeciones.

* En el §2 las cajas semiabiertas hacen constante la elección de
  copia de cada marca potencial. El orden de formas homogéneas
  de pendientes enteras entre $-5$ y cinco solo cambia en razones
  de denominador reducido a lo sumo diez. Las primeras $c$ cuentas
  del histograma muestran separación. Cada marca da a lo sumo
  $j+1$ celdas nuevas a edad $j$ y solo se alcanza el total si
  no se pierde ninguna, incluyendo las que verían dos copias.
* En el §3 el margen inferior admite los triángulos de las
  primeras marcas. El superior inicia los suyos después del
  corte. Una celda que perdió su destino puede subir a la primera
  fila nueva en a lo sumo $3c-2$ pasos. Allí la cota adicional
  $2c-2$ da $5c-4\le B$. Las marcas de la derecha están en
  abscisas locales al menos $c$. La parte de la izquierda no
  se acorta. Para alturas grandes basta escribir
  $mc+r=(m-r)c+r(c+1)$ con $0\le r<c$. En la comparación con
  los dos rectángulos el borde del primero tiene edad a lo sumo
  $2c-u-1$, menor que el ancho contiguo. Ambos aportan el
  mismo producto por pieza antes del cierre.
* En el §4 los productos nulos implican $F(2c)=F(3c)=0$.
  Las dos holguras de I son no negativas por bandas y su suma es
  no positiva. Se puede sustituir $F(2c+j)$ por $G(j)$ para
  $1\le j<c$. II y III dan las desigualdades indicadas, incluso
  si $2u=c$. Para $j=u$ se usa III y para $j=c-u$ se usa II.
  En ambos casos la desigualdad del par opuesto da
  $G(2j\bmod c)\ge2G(j)$. Un valor positivo daría valores sin cota
  en una lista finita. La anulación llega por segundas diferencias
  a $3c-2$, suficiente para el enunciado.
* La consecuencia del §1 usa PLAR dentro de su rango de ancho
  para las bandas de alturas múltiplos. En el recorte de AETE
  el ancho izquierdo inferior es $Mc-2c\ge c$ y el superior
  $Mc-c-1\ge c$. Al cerrar arriba con cuadrados y dejar más de
  $B$ filas se mantiene la región recortada intacta. El margen
  de relleno tiene solo edades de valor nulo. Son las condiciones
  que permiten continuar el descenso de AETE, §3.

El control independiente compara exponentes como pares enteros
de coeficientes de $c,u$. Para cada uno de once intervalos
racionales comprueba en ambos extremos que el orden de los
cortes y cada mínimo elegido siguen siendo válidos, lo que
basta por linealidad dentro del intervalo. La comparación
de los numeradores no identifica formas lineales distintas.
En los extremos positivos, si coinciden dos cortes las cajas
que se anulan aportan cero por cancelación y las demás conservan
las elecciones admisibles. Se comprobaron 814 cajas. Además
recalculé las edades directamente en 216 períodos y por
sucesoras en 300 bloques y 50 comparaciones con rectángulos.
En total son 3 360 956 celdas, sin diferencias.

## Segunda vuelta

Leí el programa del autor y cotejé el dominio, las coordenadas
de las marcas y cada numerador. Sus 16 extremos positivos y
16 muestras interiores cubren todas las posibilidades del §2,
incluyendo el intervalo junto a cero. Reproduje ambos registros
sin diferencias. No encontré objeciones adicionales. El lema
trata de anulación de funcionales en espacios reales.

El [registro independiente](revision_tres_cilindros/prueba.log)
se reproduce en la carpeta del control con aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
