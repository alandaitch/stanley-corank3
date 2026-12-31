# Revisión independiente de Intercambios en el cociente de las fases

31 de diciembre de 2026. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Primera vuelta

Revisé [CDFX1](COCIENTE_DE_FASES.md) suponiendo el resultado
de [PTFX1](PERIODO_DE_LAS_FASES.md). No encontré fallas.

* La pareja terminal permite desplazar la segunda fase por cualquier
  múltiplo de $D$. El valor de cada par de pasos es cero porque los
  dos montos son opuestos módulo $D$. Esto permite realizar los
  intercambios iniciales con monto entre cero y $D-1$.
  El caso de monto cero da la identidad, y en el resto $t-c\ge D$
  basta para el contacto.
* No hace falta que un levantamiento del circuito cierre en la primera
  vuelta. Entre dos finales con la misma terna de fases módulo $c$
  hay un ciclo con el valor de una cantidad positiva de vueltas.
  La desigualdad opuesta proviene de levantar el recorrido inverso
  en el cociente. Esto evita exigir reversibilidad a los levantamientos
  que se eligieron en la ida.
* Con $x=a-u$ e $y=u-d$, la primera traslación cambia el par a
  $(x-2,y+1)$ y la segunda a $(x-1,y-1)$. Los valores respectivos
  son $\Delta f(x-1)$ y $\Delta f(x+y-1)+\Delta g(y)$.
  Igualar los dos órdenes da la ecuación de segundas diferencias.
  La suma en $x$ implica $\Delta^2g=0$ y deja $\Delta^2f$ constante.
  La suma cíclica anula esa constante. Las dos funciones se anulan
  por periodicidad y por su valor en cero.

## Segunda vuelta

Sin cambios en el argumento, cotejé el uso de PTFX1 con su enunciado.
El divisor es $D=\gcd(t,c)$ para ambas funciones, con los signos de
las parejas en el orden $b,p,t$. Los casos $D=1$ y $D=c$ están
incluidos. En la recuperación de fases módulo $c$, los rodeos de
[DMPX](DOS_MINIMOS.md), §3, solo requieren el intercambio terminal
y los contactos de la primera pareja, donde el ancho que queda a la
izquierda no interviene. No encontré objeciones adicionales.

## Control finito

Preparé el [programa](revision_cociente_de_fases/revision.py)
sin consultar código ni registros del autor.
Para $2\le c\le20$ y $c+2\le t\le3c+1$ recorre las tres operaciones
y todas las fases con la central normalizada en cero por traslación.
Comprueba 264 594 levantamientos, incluidos los ajustes previos y
las desigualdades de contacto. El ancho $b$ no interviene en estas
comprobaciones.

Además, para $1\le D\le20$ aplica las operaciones a los dos órdenes
de las traslaciones. Construye las ecuaciones en las coordenadas libres
de dos funciones impares sin usar la fórmula de segundas diferencias.
Por eliminación entera obtiene rango $2\lfloor(D-1)/2\rfloor$,
igual al número de incógnitas. No se encontraron discrepancias.

El [registro](revision_cociente_de_fases/revision.log) se reproduce
desde la carpeta de la nota con Python 3.10 o posterior y aserciones
activas.

~~~sh
python3 -B revision_cociente_de_fases/revision.py | diff - revision_cociente_de_fases/revision.log
~~~
