# Revisión de las fases reversibles

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto. No hay prueba general.

Revisé [Fases reversibles](FASES_REVERSIBLES.md) en dos vueltas.
Tomé como antecedentes las piezas de [Fases por unidad](FASES_POR_UNIDAD.md) y
las bandas de [Rotar por diagonales](ROTAR_POR_DIAGONALES.md).
Preparé el control sin consultar programas ni registros del autor.

## Primera vuelta

### Contactos y conectividad

Fijemos las fases reducidas $a,b,d$ de la terna.
La primera altura positiva de la tercera columna vale $D(q-[b-d]_q)$.
Tras el paso se sustituye $b$ por $b+r$.
La columna derecha de la pareja sube hasta $Y+D[r-p]_q$ en ambas piezas.
La esquina derecha de IFC supera en suma la esquina izquierda.
En efecto, $2Y+D[r-p]_q>Y+c$.
También supera las sumas de las marcas intermedias.
Por tanto sirve el mismo contacto exterior que para IAL.

Con $b=a-\tau-r$ se obtienen $[b-d]_q=x$ y $[b+r-d]_q=y$.
Si $Z\ge Y$, basta comprobar las dos desigualdades de FRVX2.
El ajuste de la última pareja usa la unidad $[Z/D]_q$.
Así se puede cambiar $b$ manteniendo $a$ y la suma.

Si $2p<q$, el monto $p$ cubre $[p,5p]$ con los dos tipos.
El primer contacto no exige altura adicional.
Para el regreso basta $y\le2p$.
En la región restante los dos enlaces tienen el mismo $y=\alpha-2p$.
Su valor no supera $p$.
Para cada monto $s$ se cumple $p\le s\le q-p$.
Por tanto $[y-s]_q$ da el contacto de ida.
Si $y=s$, la altura de contacto vale $Dq$.
En el segundo enlace hay que sustituir $t$ por $t-3p$.
Ambos llegan a la misma primera fase.

Si $2p>q$, pongamos $s=y-x$ como entero.
Cuando $|s|\le q-p$, se tiene $-q\le\pm s-p<0$.
Los residuos valen entonces $q\pm s-p$, incluidos los extremos de valor cero.
Bastan $x,y\le p$.
Los enlaces de montos $r,r-1$ cambian $(x,y)$ en $(x-1,y-2)$.
Para $t=1$ y $q-p\ge2$ sirven $(3,2)$ y $(2,0)$.
Si $q-p=1$, el desplazamiento por $2p$ reduce al enlace directo.
Esto incluye $q=3$.
El caso $2p=q$ exige $q=2$ porque $p$ es unidad.

### Registros enteros

En el circuito terminal, cada monto no nulo aparece dos veces.
Para $q$ impar cada progresión recorre todo el grupo.
Para $q$ par cada progresión recorre una paridad dos veces.
La orientación contraria anula la cuenta inicial, incluso con anchos diferentes.
Repetir una involución dos veces agrega montos opuestos en la misma orientación.
El monto $q/2$, cuando existe, se agrega dos veces.

Para invertir un envío desde $X$ basta reajustar $W,V,U$.
Para invertir uno desde $Z$ basta reajustar $V,U$.
En ambos casos se obtiene $h=c$ antes de invertir.
La inversión deja intactas las fases del sufijo reajustado.
Sus contactos de regreso siguen válidos porque solo dependen de columnas hacia la derecha.
El desvío agrega una suma de registros simétricos.
Por tanto el regreso completo representa el negativo módulo esas sumas.
La corrección posterior mediante circuitos terminales restaura la igualdad entera.

Cambiar la primera columna activa tampoco cambia el ajuste de las cuatro últimas.
Ambos recorridos dejan el mismo registro auxiliar antes de invertir el segundo.
La resta da el registro de la pareja pedida.
Los múltiplos de $q$ permiten eliminar las coordenadas negativas sin cambiar la congruencia.
La fila de referencia se obtiene por suma nula en cada monto.

### Orden de las listas

Al ordenar temporalmente el sufijo permanecen al final las dos columnas mayores.
Se pueden fijar sus identidades en caso de empate.
El prefijo solo necesita rotaciones de altura menor que $u+c$.
La penúltima columna alineada las protege.

Dos particiones con dos grupos como máximo tendrían a lo sumo cuatro intersecciones.
Cada intersección tiene tamaño a lo sumo uno.
Luego solo una lista puede requerir el comienzo alineado.
En las demás existe un grupo sin las dos columnas finales.
Retirar su último índice deja incremento final a lo sumo $u$.
El siguiente grupo especial empieza con incremento al menos $u$, si tiene parte anterior.
Con las dos especiales separadas, la mayor absorbe la bajada final de hasta $v$.
Con ambas juntas, los incrementos consecutivos posibles al final son $u+v,v,0$.
Las comparaciones se mantienen si faltan partes o se omiten rectángulos de altura cero.

## Segunda vuelta

Comprobé dos precisiones incorporadas en la versión revisada.
Se agregan múltiplos positivos de $q$ a las coordenadas negativas.
La rotación terminal precede a las bases definitivas y deja separación ordinaria.
Las dos fases de esa pareja permanecen iguales cuando se requiere restaurar su orden.
Cada identidad abre y cierra con las contribuciones de sus propias parejas.
El registro principal cumple así ambas condiciones de FRVX1, §4.
Los circuitos previos terminan alineados y solo trasladan el trabajo principal.
La reserva queda acotada como en FPUX, §6.

No encontré objeciones pendientes a esta prueba candidata.

## Ampliación a tres columnas distinguidas

### Primera vuelta de FRVX3

En FRVX2 basta exigir las unidades de las dos últimas columnas.
El primer ancho solo interviene en la extensión de la pieza hacia la izquierda.
El control del orden y las listas ya dispone de esas dos unidades.

Para construir $B_{LP}$ basta corregir registros simétricos entre distinguidas.
Para $B_{PL}$, fijemos una preparación reversible por cada órbita de monto.
En la orientación $P,L$, cada repetición agrega el registro pedido entre esas columnas.
El ajuste intermedio de $V,U$ y su regreso solo agregan simétricos entre distinguidas.
La preparación completa y su regreso agregan sumandos $B_{LV}$ y $B_{VU}$.
Esto vale incluso sin repeticiones interiores.
En efecto, cada paso reaparece con monto opuesto sobre la misma pareja orientada.
Sea $k_s$ el total de sumandos $B_{LV}$ en la órbita de $s$.
Estos números se fijan antes de elegir las repeticiones.

La igualdad $B_{LV}(s)+B_{PL}(s)=B_{PV}(s)$ elimina el coste que afecta a $L$.
Basta tomar $k_s$ repeticiones por órbita y una adicional en la órbita pedida.
Quedan los simétricos entre distinguidas.
Si $2s=0$, la coordenada de $L$ cuenta dos veces cada sumando.
La igualdad anterior se mantiene sin dividir registros en el argumento.

### Segunda vuelta de FRVX3

La versión revisada identifica $P$ como la columna interior.
También precisa el conteo de sumandos por órbita.
Confirmé la conectividad eligiendo una columna de referencia fuera de las cinco reservadas.
Estas cinco son las dos primeras y las tres distinguidas.
Para comparar con $V$ terminamos en $P,U$.
Para comparar con $U$ terminamos en $P,V$.
Las dos primeras quedan disponibles en ambos casos y sus anchos no superan a $P$.
Para cada otra comparación terminamos en $V,U$ y elegimos dos columnas restantes ordenadas.
Así obtenemos todas las filas necesarias con la misma referencia.
No encontré objeciones pendientes a FRVX3.

## Control independiente

Usé Python 3.12 con un proceso.
Desde el directorio de esta nota, ejecutá el [programa](revision_fases_reversibles/comprobar.py)
y compará el [registro](revision_fases_reversibles/comprobar.log).

~~~sh
cd revision_fases_reversibles
python3 -B comprobar.py | diff - comprobar.log
~~~

* Verifiqué 422 124 enlaces simples o dobles.
  Tomé todos los módulos de 2 a 127, unidades $p$ y residuos $t$.
  Calculé los contactos directamente con anchos iguales en la última pareja.
  Incluí escalas $D$ y desplazamientos comunes de fase.
* Recorrí 1 584 grafos reversibles.
  Conté 373 482 estados y 937 152 arcos sin bucles.
  Incluí todos los módulos de 2 a 19, unidades y sumas.
* Construí 80 registros de pareja con seis columnas y semilla fija.
  Se ejecutaron 329 444 transferencias de monto no nulo.
  En 99 regresos el contacto directo fallaba y funcionó el desvío.
  Usé 11 612 correcciones de registros simétricos.
  El programa comparó el registro entero con el objetivo en cada columna.
* Recorrí las 26 367 particiones de seis a nueve índices.
  Comprobé 68 554 órdenes con todos los recortes admisibles para una elección de anchos.
  Tomé el desnivel inicial máximo cuando hubo recorte.

Para FRVX3 comprobé 17 listas mixtas, incluido el ejemplo de la nota.
Construí 312 registros simétricos de ambos signos y 86 comparaciones con referencia común.
El programa contabilizó 739 618 transferencias, incluidas las preparaciones de prueba.
Para las comparaciones reutilicé los registros simétricos ya verificados.
El programa comparó las entradas enteras de cada registro con las previstas.

Estos controles comprueban fases, registros y comparaciones de esquinas.
La construcción del ideal de orden utiliza los antecedentes citados.
No hubo discrepancias imprevistas.
