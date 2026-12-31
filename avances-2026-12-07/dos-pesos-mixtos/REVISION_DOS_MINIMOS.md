# Revisión independiente de Dos mínimos

31 de diciembre de 2026. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Resultado

Revisé el argumento de [Dos mínimos](DOS_MINIMOS.md) para DMPX1.
No encontré una falla que impida la conclusión bajo las hipótesis
de los resultados citados. Preparé el control independiente antes de
leer código del autor.

## Primera vuelta

* En el orden $t,p,p$, el ancho $t$ solo cambia el factor del error
  del primer intercambio. En el cuadrado de recorridos el contacto
  sigue determinado por $p,p$. Si $r\ne0$, las alturas
  $c-\overline{k-r}$ y $c-k$ bastan para los dos sentidos.
  El monto cero se implementa con la identidad.
* En $p,p,t$ la altura requerida por el contacto para un monto
  positivo es $\bar r-(t-c)$. Los rodeos del §3 usan la condición
  más fuerte $h\ge\bar r$. En particular, para las dos primeras
  fases iguales, después de trasladar resulta $a=0$ y $m=c-1$.
  Si $0<d<m$, el primer paso de etiquetas da $(d+1,m,0)$
  y el segundo, tras permutar, da $(1,d,m)$. Como $m\equiv-1$,
  la permutación final transfiere una unidad incluso en este caso.
* En el paso positivo con $j\ge2$, la traslación vertical $1-mc$
  deja a la primera marca de la diagonal en la fila uno.
  Las otras están a altura no positiva. La esquina siguiente en
  la columna central tiene suma $3c+3$, mayor que $3c+2$.
  Por tanto solo se modifica la edad prevista en la primera columna.
  En la corrección $A_0$ el borde derecho de la pareja usa a lo sumo
  $c-1$ pasos y la tercera columna no altera el histograma.
* Las diferencias de $V_j$ generan los cambios de suma cero entre
  los grados $c$ y $2c-1$, y $V_0$ controla el coeficiente constante.
  La sustitución en la desigualdad de la última sección da
  $\mu S(2p-L)\ge0$ con $2p-L>0$.
  Se cumplen las cotas de ancho para invocar AETE, §3.

Sugerí explicitar el carácter auxiliar de la traslación de fases y
la elección de fases iniciales en el ciclo que comienza por el
paso positivo. Estos detalles evitan suponer disponibilidad de una
división por tres módulo $c$.

## Segunda vuelta

Comprobé que el texto incorporó ambas precisiones.
El ciclo parte de las fases que pide el paso positivo por la regla
de inserción del §2. La corrección admite cualquier suma y el ajuste
final restaura las tres fases. No encontré objeciones adicionales.

## Control finito

Para $2\le c\le9$, los valores comprobados de $t$ son
$c+1,\ldots,2c+2$ y $3c+1$.
El [programa](revision_dos_minimos/revision.py) recorre en los dos
sentidos el grafo de fases de cada suma, verifica los rodeos de
la primera pareja y los contactos del cuadrado.
Para 13 484 tramos calcula las edades a partir de las sumas mínimas
de coordenadas de marcas alcanzables. Incluye intercambios y
operaciones de ambos signos con márgenes ordinarios.
Comprueba la fórmula de error por coeficientes tras multiplicar por
$c$ y la conservación de cada edad ordinaria exterior.
No hubo discrepancias. Es un control auxiliar de la prueba a mano.

El [registro](revision_dos_minimos/revision.log) se reproduce desde
la carpeta de la nota con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_dos_minimos/revision.py | diff - revision_dos_minimos/revision.log
~~~
