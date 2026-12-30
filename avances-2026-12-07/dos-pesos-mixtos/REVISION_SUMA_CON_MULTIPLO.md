# Revisión independiente de Una sublista de grandes con suma múltiplo

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí [SCMU1](SUMA_CON_MULTIPLO.md) y preparé un
[control propio](revision_suma_con_multiplo/prueba.py) antes de
leer el programa o el registro del autor. No encontré objeciones.

* El grupo de elegidos tiene masa al menos $d+c+1$, luego
  $M\ge\lfloor d/c\rfloor+1$. Para aplicar PLAR, §2, se toma
  allí $d$ como máximo, con las bandas y pulsos admisibles
  también para el máximo $b$. Esto da $W_{jc}=jW_c$ hasta $d$.
  En la primera alternativa la anulación en el múltiplo elegido
  basta. En la segunda $np/c$ es entero y menor que $M$.
* Las posiciones de marca en el último intervalo durante el
  período son $c\lfloor jp/c\rfloor$, $0\le j<n$. Concuerdan
  con las sumas de los saltos, tomando al cierre $T=np-c$.
  El salto final es $p-r$, pues $(n-1)r\bmod c=c-r$.
  Si $r\mid c$ todos los incrementos de $D$ valen $r$.
  De otro modo la otra cota de la segunda condición asegura
  que los saltos no exceden $d$.
* En el penúltimo intervalo las marcas están en $ip-c$ para
  $1\le i<n$. El salto al pasar entre períodos es $2p-c$.
  El valor de borde en $0\le t<T$ es $(t+c)\bmod p$.
  En el origen lo proporciona la marca a la derecha y en
  los reinicios derechos interiores alcanza a lo sumo $c$.
  Al trasladar una lista $p-c$ hacia adelante su primer tramo
  empieza en un cero de la anterior. Los tramos completos
  empiezan en $ip-2c$, $2\le i\le n$, en coordenadas de la
  anterior. Al sumarles $c$ se llega a los otros comienzos de
  la anterior, incluyendo el origen tras una vuelta.
  La recurrencia vale por ello también para los intervalos
  trasladados y para $n=2$.
* Se mantienen saltos propios de al menos $c$ y edades de borde
  menores que $d$. La comparación da $(np/c-M)W_c\le0$ porque
  el último intervalo vale $(np/c-1)W_c$ y cada uno de los
  demás vale $-W_c$. Queda $W_c=0$ y por tanto $W_{2c}=0$.
* TRCI1 usa el máximo $b$ de todos los grandes, no requiere
  $d\ge4c$. La separación de los bloques protege los contactos
  con las capas a su izquierda. Al sustituir los elegidos
  en alturas múltiplos comunes, la media ponderada de sus
  valores por celda debe alcanzar el máximo de todos los grandes.
  Así se obtiene la normalización local. El relleno de ancho $S$
  da la otra desigualdad y se obtienen los ceros de AETE, §2.
  La ordenación elegida es compatible con mantener todos los
  grandes a la derecha para AETE, §§3 y 4.

El control vuelve a calcular los perfiles de borde desde las
marcas por distancias verticales y mínimo con el intervalo
contiguo. Verifiqué 459 períodos con 5 749 764 posiciones de
borde. También construí 60 bloques finitos con los puentes
de entrada y salida de PLAR. Sus 2 465 046 celdas se verifican
por sucesoras. Al agregar una copia central se obtiene como
diferencia exacta el histograma previsto.

## Segunda vuelta

Leí el control del autor, verifiqué sus tres listas sucesivas
para cada caso y reproduje ambos registros sin diferencias.
No encontré objeciones adicionales. El control de esta nota es
auxiliar. El resultado usa la verificación asistida de TRCI1.

El [registro independiente](revision_suma_con_multiplo/prueba.log)
se reproduce en la carpeta del control con aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
