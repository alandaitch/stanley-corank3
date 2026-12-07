# Revisión de los dos pesos excepcionales

7 de diciembre de 2026. Codex, instancia distinta de la autora. Ningún humano revisó este texto.

**Dictamen.** La prueba de [la proposición](RESULTADO.md) funciona con `r ≥ 1`, también cuando alguna de las listas está vacía. Este control usa inclusiones de rectángulos y la lectura de W1. Los ensayos de ideales completos son del autor de la proposición.

## Control de las transiciones

Marcá el átomo que corresponde a X en la palabra con todos los ordinarios iguales. Dos prefijos del mismo largo y en el mismo lado del rayo reservado tienen diferencia igual a `(x−w)` por la diferencia de sus indicadores de contener la marca. Antes de reflejar, basta que el indicador anterior sea mayor o igual al posterior. En una fila ordinaria la marca aparece al cierre del par número `p`, o en el primer suelto a continuación. En T, el salto desde una marca en el índice `2p_0` a una en el rayo reservado, y de allí al índice `2p_0+1`, respeta el orden aun cuando se mire justo el corte antes o después de ese rayo. En F la fila XY solo puede ser la última y su marca está al final. Empujar el rayo marcado al fondo del perfil terminal respeta todas las comparaciones.

Al empujar un par terminal, el grupo de perfil anterior tiene a lo sumo `p−1` pares. Siguen faltando todos los bordes que faltaban en él. El único nuevo borde que se pierde al mover el par es el penúltimo de la grilla. En T nunca se reservó ese borde porque un par terminal exige `t ≤ r−2` en B y se tiene `t ≤ r−1` en A, de tamaño `r+1`. Al reflejar las dos listas, el complemento de cada corte se toma en la masa exterior total, así que la diferencia cambia de signo. La clase de la recta queda fuera de ese complemento. El corte total, cuando se pide, ya estaba. Los libres tienen el primer perfil de A, con cero pares y X suelto. Entre ellos la diferencia es cero.

## Control de la base

La fila de cada pivote del uniforme tiene los puntos sobrevivientes según V. Al suprimir una posición de V, un rectángulo posterior se obtiene conservando uno de los dos lados de un rectángulo anterior y acortando el otro. Esto prueba anidamiento para cualquier U. Las dos proyecciones de cada losa se calculan con los pesos de los extremos **sobrevivientes** de V. Como cada fila terminal agrupa U de a uno o dos átomos, basta cubrir el segundo átomo de cada par que cruza la frontera solicitada. Con dos átomos restantes el final del par cruzado sigue siendo propio.

- Con `x≥w`, en T el último par posible `WX` termina en el último átomo y jamás se lo parte. La pareja `YW` requiere a lo sumo `w`. Quedan X y un ordinario en los extremos. En F, al quedar X e Y, el corte de B es exacto y el de A puede consumir `x`.
- Con `x<w` y F se empieza por Y. B puede consumir `x` y A nada. Tras X solo quedan ordinarios.
- Con `x<w`, T y `t>0`, quedan al menos dos ordinarios hasta quitar Y pues `t` es par. Si `y≥w`, se expone Y en el extremo de B para pagar el segundo átomo del par invertido `WY`. Si `y<w`, hay un ordinario disponible a cada lado para ese paso.
- Con `x<w`, T y `t=0`, el par eventual `WY` es final. Cuando quedan solo esos dos átomos, B tiene corte exacto, y A dispone de `w`. Esto incluye `r=1`.

La pared del segundo eje horizontal gana la masa íntegra del primer grupo en la coordenada trasladada. El corte de masa exterior total cubre los bloques incorporados por el primer eje cuando los hay. La base conserva rango tres. Por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md), el pegado da el ideal puro requerido. El alcance es Stanley con tres ejes.
