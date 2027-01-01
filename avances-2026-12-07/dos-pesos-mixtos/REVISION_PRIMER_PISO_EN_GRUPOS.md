# Revisión independiente de Agrupación de rayos en el primer piso

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera revisión a mano

Leí [Primer piso en grupos](PRIMER_PISO_EN_GRUPOS.md) y revisé las
dependencias de [Tres colas](TRES_COLAS.md) y [Cubo](../h-salto/CUBO.md).

En §1 la propiedad de ideal obliga a descender a lo sumo uno al pasar
a la columna siguiente de la torre. La inclusión y la cobertura de defectos
obligan a descender al menos uno después de todo término positivo interior
del tramo. El eventual uno final de cada tramo solo pide un cero ficticio.
La identificación de los rayos largos usa las multiplicidades positivas.
Con $u=1$ el cero inicial ocupa una posición real del primer tramo.
Con $v=1$ el último término anterior al cero terminal debe ser cero, así
que el último tramo admite todavía esa unidad prescrita. Recíprocamente
el relleno antes del último descenso garantiza exactamente el extremo
en $x$, incluso para $v=1$. La cota para las parejas usa que, si se pierde
una unidad por cada una de las $m$ divisiones, quedan al menos $2P-1$
unidades utilizables en número par. La pared del ejemplo de §2 tiene
defectos admisibles y ningún conjunto puro de cortes sirve.

En §3 el caso $b=0$ de Dos colas tiene capacidad incluso para los dos
duplicados, incluidos los umbrales $x=k-1,k$. Con $b=1$, la cota del
desperdicio da una rebaja nula. En Tres colas con $e$ pequeño, si
$v=e$ se usa $\chi\ge e+1$. Con $1\le v<e$ los extremos $1,e-1$ dan
la estimación publicada. En el extremo $e-1$ la holgura es
$(e-2)(e-3)/2$. En el lema de capacidad basta separar los índices
$i\le e$ de los restantes. Las ampliaciones aritméticas se tratan en §2
de esta revisión. Se mantiene el tamaño máximo del primer piso porque
solo se fusionan parejas de unidades y se conserva cada demanda desde dos.
En los casos iniciales sin rebaja vale directamente la construcción
ordinaria. Las dos orientaciones de las torres dan las cotas de extremo.

En §4 la cuenta (2) permite la asignación por tamaños decrecientes
porque en cada umbral hay por lo menos tantos tramos interiores
admisibles como rayos aún por asignar de esos tamaños. En el segundo
caso si el tramo máximo es interior admite la lista de capacidad $M-u$
y queda libre el primer extremo para el rayo común. La inclusión de las
proyecciones y la igualdad en las aristas de masa positiva coinciden
con las condiciones de Cubo. No se necesita igualdad para las de masa cero.

## 2. Control propio y segunda vuelta

Antes de leer el programa del autor preparé los dos controles siguientes
para Python 3.12 con aserciones activas.

- [Costos](revision_primer_piso_en_grupos/costos.py) y su
  [registro](revision_primer_piso_en_grupos/costos.log) verifican la parte
  asistida por cómputo. Para la ampliación de (14) se usaron los 30 casos
  y se eliminó la parte entera multiplicando por seis. Para (16) se usó
  el techo entero de la raíz por división, con 127.000 extremos distintos
  de tres rectas y 254.000 de cuatro. No se repiten extremos de un intervalo
  puntual. Para $J=4,5$ se recorrió cada valor de $E$ desde la cota inferior
  hasta 199 y se verificó (12) en los 50 casos de cota de rebaja positiva.
- [Pisos](revision_primer_piso_en_grupos/pisos.py) y su
  [registro](revision_primer_piso_en_grupos/pisos.log) comparan la capacidad
  con los ideales planos por conteo directo de monomios en cada grado.
  Para $3\le n\le10$ se incluyen todas las composiciones de al menos dos
  partes del primer piso, las particiones de rayos de al menos dos partes
  y todas las prescripciones lícitas de extremos por tamaño, permitiendo
  omitir uno o los dos. La asignación trata también las parejas y unidades
  por búsqueda exacta. Coincidieron las 159.460 consultas, con 64.918
  respuestas afirmativas. En 66.278 se fijó algún extremo de tamaño uno
  y en 8.528 se fijaron los dos de ese tamaño. Esto ilustra el §1.

Revisé la versión final, incluido el tratamiento de $v=1$, y reproduje
los tres registros. Sin objeciones pendientes.
