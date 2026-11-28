# Un lápiz de rectas pesadas e inserciones de centros

Sea $N$ una geometría de rango tres, simplificada y con pesos enteros positivos.
Fijemos un punto $p$ de peso $a≥2$.
Llamemos $U$ al conjunto de puntos unitarios diferentes de $p$.
Los otros puntos $q$ son pesados y tienen pesos $w_q≥2$.
Los rayos son las rectas que pasan por $p$, quitando $p$.

**Teorema.** Supongamos estas dos condiciones.

- En la restricción a $U\cup\{p\}$, cada recta que evita $p$ tiene hasta siete unitarios.
- Para cada pesado $q\ne p$, toda recta $L$ por $q$ que evita $p$ cumple $w(L)-w_q≤3$.

Entonces el vector $h$ dual admite un ideal puro.
Las rectas que pasan por $p$ pueden contener arbitrariamente muchos puntos pesados.
También se permite una dilatación común positiva.

**Corolario.** A toda geometría con masa lineal máxima cinco podemos agregar una clase arbitraria de peso $a≥2$.
La nueva clase puede incorporarse mediante cualquier extensión simple de rango tres antes de ponderarla.
En efecto, la eliminación de esa clase cumple las dos condiciones.
También se admite que la eliminación tenga rango dos.
El [teorema de masa cinco](../hall/MASA_LINEAL_CINCO.md) está contenido en este método.
Para aplicarlo a un espacio con algún peso mayor que uno, elegimos ese punto como $p$.
Si todos pesan uno, usamos el [teorema del dual simple](../../continuacion-2026-11-27/informe.md).

## Las dos dimensiones necesarias

Medimos las cajas por sus anchuras positivas $(x,y,z)$.
Contienen exponentes desde cero hasta $(x-1,y-1,z-1)$.
En una geometría de peso $W$, cada caja maximal del ideal tiene $x+y+z=W$.
Una partición de masa $W$ determina una escalera plana.
Para cada corte propio $c$, ésta contiene el rectángulo de anchuras $(W-c,c)$.
Por tanto la proyección de una caja cabe exactamente cuando algún corte satisface
$$y≤c≤W-x.$$

Al agregar una clase de peso $b$, los grupos son las rectas por ella, quitando el centro.
Si todas las proyecciones caben en su escalera, apilamos $b$ copias bajo el ideal anterior.
Las cajas antiguas ganan $b$ en su tercera anchura.
Cada corte agrega una caja $(W-c,c,b)$.
Todas tienen suma $W+b$ y las proyecciones garantizan cierre por divisores.
El polinomio resulta correcto por [el pegado de eliminación y contracción](MARCAS.md).
En particular, la nueva anchura normal es al menos $b$.

Coloquemos una parte distinguida de peso $G$ primero.
Si la caja tiene $x≤W-G$ y $z≥d$, su ventana alcanza $G$ por la derecha.
Su longitud es $z+1≥d+1$. Como $x,y≥1$, está entre uno y $W-1$.
Si contiene $G$, ese corte sirve.
Si empieza después, basta que cada parte posterior pese hasta $d+1$.
Una brecha entre cortes, incluyendo el extremo final $W$, tiene hasta $d$ enteros sin corte.
Por lo tanto siempre cabe la proyección.

## Semilla sobre los unitarios

Pongamos $u=|U|$ y $r=\max_G|G\cap U|$.
Si $U\cup\{p\}$ tiene rango tres, existe una semilla cuyas cajas satisfacen
$$x≤u-r,\qquad z≥a.$$
Cuando $U$ es colineal, los rayos son individuales.
El producto de la escalera de esos unitarios por un intervalo de anchura $a$ sirve.
Cuando $U$ tiene rango tres, usamos [el teorema de siete exteriores](../hall/SIETE_EXTERIORES.md).
Detallamos la orientación requerida en sus dos construcciones.

En las construcciones por marcas, un rayo máximo puede colocarse en un extremo.
Reflejando el orden e intercambiando los ejes, lo colocamos primero.
El primer corte mide $r$, luego toda anchura $x$ vale hasta $u-r$.
El pegado del centro introduce $a$ capas, garantizando $z≥a$.
Las construcciones por diagonales admiten cualquier orden.
Las que usan un intervalo en el rayo mayor lo colocan en un extremo.

En la rama del [tablero de rayos](TABLERO_DE_RAYOS.md), hay hasta $u-r$ pisos.
Usamos esa coordenada como $x$.
Colocamos primero la parte distinguida $a+d_s$ en cada piso, como permite su construcción.
Si pierde una unidad, el desprendimiento queda después de la parte.
Si ninguna parte disminuye, sobra una unidad no distinguida para borrar.
Así todos los cortes son al menos $a$.
Usamos como $z$ la anchura del rectángulo igual al corte.
Esto demuestra ambas condiciones simultáneamente.
Este argumento sólo exige cotas en las cajas producidas por ese tablero.

## Orden de inserción

Ordenemos los rayos que contienen pesados por número decreciente de unitarios iniciales.
Procesemos consecutivamente todos los pesados de un rayo antes de pasar al siguiente.
El orden dentro de un rayo es libre.
Antes de insertar $q$, sea $S$ la masa ya presente fuera de $p$.
Sea $s$ la masa ya presente en su rayo, también sin $p$.
La parte distinguida de la contracción por $q$ tiene masa $a+s$.
La ponemos primero. La capacidad horizontal disponible es $S-s$.

Estas capacidades nunca disminuyen.
Dentro de un rayo aumentan $S$ y $s$ en la misma cantidad.
Al cambiar de rayo, el nuevo $s$ cuenta únicamente sus unitarios iniciales.
Su cantidad no supera la cantidad inicial del rayo anterior.
La semilla satisface el primer límite porque $u-r≤u-s$.

Si la restricción inicial tiene rango menor, posponemos la escalera hasta alcanzar rango tres.
Todos los puntos presentes pertenecen entonces a una recta por $p$.
El pesado $q$ que eleva el rango está en otro rayo, todavía vacío.
La restricción nueva es el producto de aquella escalera por un intervalo de anchura $w_q$.
En la escalera de la recta colocamos $p$ primero.
Sus cajas tienen $x≤S$ y $z=w_q$. Aquí $s=0$.
El orden fijado permite continuar con las mismas capacidades no decrecientes.
El rango final asegura que esta transición existe.

En cada inserción posterior, la ventana alcanza la parte distinguida $a+s$.
Todas las partes restantes pesan hasta tres. La anchura normal vale al menos dos.
Por el lema anterior, la proyección cabe en la nueva escalera.
Las nuevas cajas horizontales tienen $x≤S-s$ por la elección del primer corte.
Las antiguas conservan aquella cota.
La inducción y el pegado prueban el teorema.
La dilatación sustituye cada casilla por un cubo del mismo lado entero. □

**Versión dependiente del orden.** En cada inserción basta controlar las partes ya presentes.
Las partes posteriores a la distinguida pueden pesar hasta uno más que la anterior anchura normal mínima.
Después de un pegado esa anchura mínima es el peso recién insertado.
La misma prueba aplica estas condiciones paso por paso.

El [constructor](rayos_concurrentes_pesados.py) probó 270 geometrías y 3.012 pegados.
Hubo 2.912 partes distinguidas demasiado grandes para el límite ordinario. [Registro](rayos_concurrentes_pesados.log)
El [auditor independiente](../hall/rev_lapiz_excesivo.py) reconstruyó las semillas y verificó los coeficientes.
Probó 88 geometrías y 946 inserciones. [Registro independiente](../hall/rev_lapiz_excesivo.log)
