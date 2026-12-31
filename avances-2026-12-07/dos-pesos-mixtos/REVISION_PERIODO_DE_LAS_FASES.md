# Revisión de los períodos de los valores de intercambio

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [PTFX1](PERIODO_DE_LAS_FASES.md).
Antes había explorado una comparación por cuadrados para $h$.
El texto revisado usa traslaciones y trenzas.
Preparé mis propios programas sin consultar código ni registros del autor.

## Primera vuelta

- Para un monto positivo $v$, la cima relativa de la segunda columna
  es $p+\overline{v-p}=c+\bar v$.
  La tercera columna exige $H(y)\ge\bar v-k$.
  Con $v=0$ la identidad siempre sirve.
- Tras IFC las fases son $(B+1,A-1,C)$.
  El monto siguiente es $1-r$ y queda $(A-1,B+1,C)$.
  Los contactos de ida y vuelta se evalúan en $y,y-r,y-1$.
  En I, $H(y-r)=H(-e)\ge c-e$ basta para ambos montos intermedios.
  En II use $y-r=-r-e=1-r-(e+1)$ y $e+1\le k$.
- En la pareja terminal se envían $-y-k$ e $y+2k$.
  Por imparidad el valor es $K_k(y)=g(y+2k)-g(y+k)$.
  Las repeticiones elegidas dependen solo de $l,c,k$.
  Cada regreso invierte los pasos y sus valores.
- Para comparar los dos órdenes reste sus valores.
  Resulta $\Delta f(r)-\Delta f(r+l)+K_l(y-1)-K_l(y)$.
  Se anula por reversibilidad.
  En $l=k$ e $y=r-k$ resulta
  $\Delta K_k(y)=\Delta g(r+k)-\Delta g(r)$.
  Esto prueba el período de $\Delta h$.
  La diferencia de $h$ con su trasladada es constante y suma cero.
- Si $d<k$, los dos puntos de partida dan la misma diferencia de $\Delta f$.
  Los parámetros de contacto son $d,0$ y $d+1,1$.
  Los valores consecutivos de $\Delta K_d$ coinciden.
  Su suma cíclica se anula.
- Si $d=k<c$, la segunda comparación usa II y luego I.
  Da $J(r)=J(r-1)$ para $2\le r\le k$.
  En las trenzas, $k\le r\le c-2k$ garantiza los tres contactos.
  Sus valores son $D(2f-h)$ y $D(-f-h)$.
  El período de $h$ anula $D(h)$.
  Ambas desigualdades dan $D(f)=0$.
  Solo se necesita la orientación indicada de cada trenza.
- Sugerí explicitar el caso vacío $c=2k$.
  Entonces $k=-k$ módulo $c$ y la imparidad basta.
  Para $c\ge3k$, las trenzas sobre los múltiplos dan $f(k)=0$.
  También $f(2k)=0$ en ambos casos.
  La suma telescópica anula el valor común de $J(1),\ldots,J(k)$.
  La reflexión y la iteración cubren los residuos restantes.

## Segunda vuelta

Releí la distinción del caso $c=2k$.
La igualdad $f(k)=-f(k)$ usa solo imparidad.
La nota conserva los intervalos y los contactos de la primera vuelta.
No encontré objeciones pendientes al enunciado de PTFX1.

## Control de los contactos

El [control de contactos](revision_periodo_de_las_fases/contactos.py)
usa fases absolutas, con la segunda inicial nula en las comparaciones.
Comprueba la cima relativa contando intervalos de ancho $c$.
Exige el contacto en cada intercambio inicial no trivial.
Registra los montos con signo y aplica solo la imparidad.
Verifica el cierre en fases y la identidad en esos registros.

Se toma $2\le c\le20$ y $2\le k\le2c+1$.
Se verifican 16 145 comparaciones en ambos sentidos.
Para las trenzas se toma $k\mid c$ con $k<c$.
El ancho medio recorre $c+1,\ldots,c+k$ y se ensayan 295 trenzas.

## Control independiente por el grafo de fases

El [segundo control](revision_periodo_de_las_fases/grafo.py) evita elegir previamente los circuitos.
Solo usa el orden $b,p,t$ después de imponer imparidad.
Reste la tercera fase a todas.
Los vértices son pares de residuos.
Incluya cada intercambio no trivial cuyo regreso también cumple el contacto.
Registre una coordenada por pareja y monto hasta $\lfloor(c-1)/2\rfloor$.
Cada monto opuesto resta en esa coordenada.
Los montos iguales a sus opuestos tienen valor cero.

En cada componente guarde los registros de caminos desde un vértice fijo.
Para cada arco compare los dos caminos hasta su destino.
Reste el registro guardado al que llega mediante el arco.
Así se obtiene un circuito en el grafo trasladado.
Puede terminar con un traslado común de las tres fases originales.
Al repetirlo $c$ veces se recuperan todas las fases.
Los contactos y los montos son invariantes por traslación común.
Por reversibilidad, el valor del registro inicial ya era cero.

Se calcula el rango de esos registros por eliminación entera.
Se prueban $2\le c\le20$ y $c+2\le t\le2c+1$.
El primer ancho no modifica los contactos.
El programa trata los valores de ambas parejas como incógnitas formales.
En los 209 casos se obtuvo rango $2\lfloor(c-1)/2\rfloor$.
Por tanto en esos casos las funciones impares se anulan.
Esta comprobación finita no interviene en la prueba de los períodos.

Reproduzca los [contactos](revision_periodo_de_las_fases/contactos.log)
y los [rangos](revision_periodo_de_las_fases/grafo.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_periodo_de_las_fases
python3 -B contactos.py | diff - contactos.log
python3 -B grafo.py | diff - grafo.log
~~~
