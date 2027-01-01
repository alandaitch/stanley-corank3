# Revisión independiente de Diseños uniformes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Comprobación a mano

Leí [Diseños uniformes](DISENOS_UNIFORMES.md) y cotejé el uso de
[Suavizado](SUAVIZADO_POR_COLORES.md), [Interpolación general](INTERPOLACION_GENERAL.md)
y [Pulsos](PULSOS_DEL_PLANO.md). La condición de corte de los demás grupos
se deduce del suavizado por agregados para el primer estado $A'$.
En efecto cada tramo posterior tiene suma de entradas recortadas objetivo
a lo sumo la capacidad del hueco del tramo. La suma de estas capacidades
no supera la del hueco total con los topes sumados.

Para una suma fija de bloque, las longitudes positivas construidas son
consecutivas salvo a lo sumo una omisión interior. Si el bloque termina
en ceros y su menor positiva es dos, no hay omisión interior. Por tanto
el segundo incremento discreto de la función de exceso $f$ en el interior
del bloque no supera uno salvo un posible dos. En todo máximo positivo
de $g-f$, el segundo incremento discreto de $g$ es al menos uno porque
el estado $A'$ alcanzó ese nivel y continuó. Un intervalo de máximos
positivos no puede tener dos extremos con descenso hacia fuera. Un máximo
aislado exigiría dos unidades de descenso en un mismo índice y tampoco es
posible. Las desigualdades en los múltiplos del ancho bastan entonces para
comparar todos los excesos. El paso a las sumas de sufijos y a las
capacidades recortadas del complemento usa que cada estado y su diferencia
con $r$ en el sentido $r-A_r$ son no decrecientes.

En el diseño uniforme, la suma de incidencias por centro da la cota del
ancho del color uno. La concavidad da la estimación del §3 con diferencia
$R(R-1)\bar j(q-\bar j)/(2(q+1))$. Para el reparto pequeño de dos columnas
la distancia entre centros de los bloques es $c/2>2$ y la máxima desviación
de una de sus longitudes es uno. Por tanto los bloques encajan sin
repeticiones y sin alcanzar $n$. Verifiqué además las dos estimaciones
separadas con $q=2,3$. El máximo de $h'+q-2$ frecuencias distintas del
hueco se acota por la cuenta de saltos de longitud positiva, válida
también si se cuentan los empates en el nivel de borde.

## 2. Control propio y segunda vuelta

El [programa](revision_disenos_uniformes/bloques.py), con su
[registro](revision_disenos_uniformes/bloques.log), se preparó sin consultar
el programa del autor. Usa Python 3.12 y aserciones activas.

Se forman para $2\le n\le11$, $1\le h\le5$, $1\le H\le4$ los pedidos a partir
de todas las elecciones de saltos distintos con ceros hasta completar.
Para los bloques aplicables se comparan directamente las sumas de sufijos
del estado construido con las de cada estado admisible de la misma masa,
incluidos los que tienen holgura en los múltiplos del ancho. Hubo 85.113
comparaciones. Luego para parámetros enteros $2\le q\le18$,
$q+2\le R\le4(q+1)$ y $b$ entero se comprueba la abundancia de los 67.705
repartos de dos colores con al menos $2q$ rectas en ambos, salvo intercambio.
Para 2.537 repartos con minoría de ancho uno y 193 con minoría de ancho dos
se verifican los bloques y las condiciones de Interpolación sobre el hueco.

Releí la prueba y el control del autor y reproduje los dos registros.
No quedan objeciones. Los controles ilustran el argumento a mano.
