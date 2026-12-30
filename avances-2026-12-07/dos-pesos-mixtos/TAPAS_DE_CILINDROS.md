# Tapas de los tres cilindros

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Lema candidato TPCIL1.** En las dos afirmaciones de
[Tres cilindros](TRES_CILINDROS.md), TRCI1, y en el teorema
[Una sublista de grandes](SUMA_CON_MULTIPLO.md), SCMU1,
se puede sustituir $b\ge4c$ por $b\ge2c$.
En SCMU1 la nueva cota ya se deduce de $b\ge d\ge2c$.
La mejora es a mano. Subsiste el uso del control de los
numeradores en TRCI1.

La única dificultad es cerrar los cilindros del §2 de TRCI
sin superar la edad $3c-2$. En efecto en el resto de la prueba
basta que $R_{2c}$ y los productos de lados $c+u,2c-u$ tengan
edades permitidas. Al poner estos últimos en dos intervalos
contiguos se cierran arriba con una capa de cuadrados de lado
$c$. Las cuentas solo pueden acortarse en las filas próximas
a ese cierre. En AETE, §3, la ampliación en ancho $Mc$ requiere
$Mc-2c\ge c$, como se cumple por $M\ge3$.

## 2. Abajo

En los tres cilindros usamos las coordenadas de TRCI, con
$1\le u\le c/2$. Arrancamos en una fila elegida, dejamos
$c-1$ filas vacías debajo de ella y repetimos el período hacia
arriba. Basta comprobar que en la fila elegida las edades son
a lo sumo $2c-1$, pues se puede subir desde las filas vacías.

* En I tomamos la fila $2c$, con marca en abscisa $2c$.
  Las últimas $c$ columnas usan la marca de abscisa $3c$
  que está $c$ filas más arriba.
* En II tomamos la fila $c$, con marcas en $c,3c-u$.
  Las últimas $u$ columnas usan la marca en $3c$ situada
  $2c-u$ filas por encima.
* En III tomamos la fila $3c-u$, con marca en $2c-u$.
  Las últimas $c+u$ columnas usan la marca en $3c$ situada
  $u$ filas más arriba. Basta $c+2u-1\le2c-1$.

## 3. Arriba

Tras un número arbitrariamente grande de períodos, cortamos
después de una fila de residuo cero. Trasladamos para que esa
fila sea $y=0$. Se conserva $(3c,0)$ y agregamos arriba la
capa de cuadrados con marcas $(c,c),(2c,c),(3c,c)$.
La separación se mantiene por las distancias verticales.

Las celdas de las últimas $c$ filas del cilindro, con
$1-c\le y\le0$, llegan a la capa con a lo sumo $2c-1$ pasos
verticales y $c-1$ horizontales. Consideremos $y\le-c$.
Todo destino omitido de suma de coordenadas al menos $3c$
se puede reemplazar por $(3c,0)$. Para los demás destinos
omitidos usamos lo siguiente.

* En I solo hay que considerar $(2c,u)$. Desde $x\le2c$
  se llega a $(2c,-c)$ con suma menor.
* En II los destinos son $(c,c)$ y $(2c,c-u)$.
  Para $x\le2c-u$ se llega a $(2c-u,-c)$, de suma menor.
  Si $2c-u<x\le2c$ y $y\le-2c+u$ sirve $(3c-u,-2c+u)$.
  Si $x>2c-u$ e $y>-2c+u$, la distancia a $(3c,0)$
  es a lo sumo $3c-2$.
* En III solo hay que considerar $(c,c-u)$.
  Desde $x\le c$ se llega a $(2c-u,-u)$, de suma menor.

Esto prueba la cota también en el cierre superior.
El largo entre ambos cortes difiere de un múltiplo del período
en una constante. Su efecto y el de las filas modificadas son
acotados al aumentar la cantidad de períodos. Para completar a la
izquierda con intervalos de ancho $c$ se vuelve a usar una
cantidad acotada de alturas $c+1$ y el resto de alturas $c$.
El argumento de límite de TRCI da las mismas desigualdades.
Esto prueba TPCIL1. $\square$

## 4. Comprobación auxiliar

El [programa](control_tapas_de_cilindros.py) ensaya los cierres
de los tres cilindros para todo $2\le c\le30$ y cada $u$.
No interviene en la demostración. El [registro](tapas_de_cilindros.log)
se reproduce con aserciones activas.

~~~sh
python3 -B control_tapas_de_cilindros.py | diff - tapas_de_cilindros.log
~~~
