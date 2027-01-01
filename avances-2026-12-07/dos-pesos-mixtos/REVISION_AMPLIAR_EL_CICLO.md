# Revisión independiente de Todos los ciclos de ternas y sus recubrimientos

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [CTRX1 y CTRX2](AMPLIAR_EL_CICLO.md) en dos vueltas.
No encontré errores en el argumento de unión ni en el control finito.
Las tablas y el retiro tienen control entero independiente.
Para siete a nueve puntos, CTRX2 invoca el [Teorema 2](../../RESULTADO.md).
Verifiqué su alcance, sin repetir su cálculo.
No consulté el código ni el registro del autor.

## Primera vuelta

### Fibras

En la frontera de un triángulo suma, cada sumando aporta el lado correspondiente.
Sobre el lado 1 cambia el vértice ganador de 3 a 2 al aumentar $Y$.
En el lado 2 cambia de 1 a 3 al disminuir $X$.
En el lado 3 cambia de 2 a 1 al aumentar $X-Y$.
Los órdenes son por tanto los de $y,-x,z$ crecientes, respectivamente.
Cualquier par de esas formas da coordenadas independientes.
Las dos ordenaciones estrictas describen un abierto no vacío.
Los empates de la tercera forma constituyen una unión finita de hiperplanos propios.
En la construcción interna sin ternas quedan así tres listas válidas.
En los cruces externos sin ternas también debe respetarse la tercera lista.
El argumento de contactos de [ATRX1](ASIGNAR_TRES_RAYOS.md) se aplica sin cambios.

Al invertir el retiro, ningún paso anterior usó el papel reservado.
Los otros dos papeles pueden completarse antes de fijar ese papel.
La disjunción permite invertir la primera lista sobre las ternas del cruce.
La tercera coordenada entonces fuerza incomparabilidad.
Para la versión más amplia, el orden producto sobre parejas distintas admite extensión lineal.
Invertir esa extensión en la lista reservada funciona porque allí no hay repeticiones.
Las familias de ternas se eligen por separado para cada terna base.
Los órdenes ya fijados se conservan en todos los pasos.

### Certificado y unión

Comprobé las tres filas iniciales comunes y los coeficientes de prolongación.
Al pasar de un bloque al siguiente se sustituye $s$ por $t$.
El arrastre nunca utiliza más de tres posiciones del bloque siguiente.
Las 145 posiciones cumplen el empate y las desigualdades estrictas en el origen.
Los coeficientes del empate también coinciden.
Los términos en $s$ se deducen de $1-(-1)=2$.

No hay repeticiones de términos constantes en una fila del mismo bloque.
Entre dos bloques vecinos, al menos uno tiene longitud diez.
Comprobé las 4 350 comparaciones, incluidas 192 coincidencias de términos constantes.
En todas esas coincidencias se cumple $D_1+D_2\ne g$.
Esto cubre los dos bloques vecinos que comparten ambos parámetros.
Los no vecinos tienen parámetros disjuntos y cada forma depende de alguno.
Con un solo bloque basta verificar la distinción interna.

Sugerí explicitar los parámetros mediante potencias de una base entera.
También pedí precisar cuántos puntos intervienen en una ventana de 31 letras.

## Segunda vuelta

La versión revisada toma la base 64.
Tras agrupar parámetros iguales el coeficiente de cualquier diferencia tiene magnitud máxima dieciséis.
Una entrada con parámetros coincidentes usa directamente $g$.
El primer coeficiente no nulo tiene magnitud al menos uno.
La cola relativa es menor que $16/63$.
Esto preserva los signos y da centros enteros tras multiplicar por $64^h$.

La ventana centrada en $i$ solo utiliza los puntos desde $i-15$ hasta $i+18$.
Para $q\ge5$ hay al menos sesenta puntos, sin identificaciones locales.
Una ventana que toca el bloque distinguido usa hasta treinta letras exteriores por lado.
Está contenida en tres bloques de diez, el distinguido y tres bloques de diez.
Su copia circular con $q=5$ conserva todas las letras.
Las demás ventanas tienen diez fases posibles.
El programa comprueba también la igualdad exacta de los conjuntos de ventanas.
Al retirar una ronda se descartan tres posiciones de cada extremo.
Tras cinco rondas la posición central puede decidirse con certeza.
En cada ventana desapareció y ningún punto central usó tres papeles.

## Control independiente

Consultá el [programa](revision_ampliar_el_ciclo/revision.py)
y el [registro](revision_ampliar_el_ciclo/revision.log).
El único dato externo del programa es la tabla en la nota.

* Comprobé 325 ventanas distintas, incluidas las diez fases periódicas.
* Construí centros en bases 64 y 32 para 140 tamaños.
  Usé cada $r$ desde diez hasta diecinueve.
  Usé $q=0,\ldots,10$ y también $20,50,100$.
  El retiro tardó tres rondas en 57 tamaños y cuatro en 42.
  En los otros 41 tardó cinco rondas.
* Para $q\le5$ ensayé recubrimientos perfectos con cuatro puntos por fibra.
  Los sesenta ensayos incluyeron 9 480 ternas.
  Otros sesenta ensayos usaron familias parciales con fibras de uno a siete puntos.
  Incluyeron 2 702 ternas.
  Reconstruí las listas, comprobé las anticadenas y realicé dos órdenes por fibra.

Los ensayos de recubrimientos verifican los datos de entrada de ATRX1.
No recalculan los numeradores.
Reproducí el registro con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_ampliar_el_ciclo/revision.py | diff - revision_ampliar_el_ciclo/revision.log
~~~
