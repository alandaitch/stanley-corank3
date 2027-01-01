# Revisión del límite de las dos sombras con tres unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Dictamen

Revisé [Tablero con tres unitarios](TABLERO_CON_TRES_UNITARIOS.md), incluida la construcción directa para los casos que violan la desigualdad. En la primera vuelta no encontré brecha. Propuse realizar toda partición de $s/4$ y distinguir los perfiles recuperando las multiplicidades desde el numerador. En la segunda comprobé la incorporación de ambos puntos. El resultado queda como prueba candidata a mano.

## 2. Las tres diagonales

Las marcas de la diagonal superior son forzosas por no haber niveles mayores. En la siguiente diagonal cada celda sin marcar necesita una marca un grado más arriba. Cada una de estas últimas paga a lo sumo dos faltantes. Este argumento solo usa que el conjunto es una segunda sombra. Si se agregan marcas, la diferencia entre tres veces la cantidad de marcas y el tamaño de su primera sombra no puede disminuir.

Sea $d,e,f$ el tamaño de las tres diagonales de mayor a menor grado. Por el cálculo de diferencias, $l=d$ y $c=2e-d-f$. La desigualdad que deben satisfacer las marcas es $3|S|-|\partial S|\ge2e-4d-f$. Es la misma que (1). No presupone cierre del tablero. El hecho de que esta desigualdad falle no excluye una realización fuera de ese modelo.

En la clasificación, tres unitarios no colineales aportan tres a la suma de los excesos $i_L-1$ positivos. Cada unitario posterior aumenta al menos dos sumandos pues los anteriores no están en una sola recta. Si todos están en una recta, solo puede quedar una unidad de déficit, que requiere $l=0$, masa cinco en la recta común y masa cinco en cada otra recta que toque un unitario. La alternativa de cinco unitarios agota más que el presupuesto de cortes. Para tres unitarios, los emparejamientos y la cuenta de las rectas sin unitarios fuerzan el múltiplo de cuatro y la suma de los $b_L$ indicados. El cálculo recíproco da exactamente el déficit uno.

## 3. Verificación de la construcción directa

El núcleo tiene rango tres. Una recta que contenga tres de sus puntos no podía llevar un unitario. Su exceso $\ell-2$ es a lo sumo $s/4$, insuficiente para contener a los $s+1$ puntos. Las hipótesis de la primera condición de [Clases excepcionales sobre una recta](../../continuacion-ponderada/geometry/COLINEALES.md) también se cumplen.

En el núcleo de peso uno, cada monomio prohibido de grado $s+1-\ell$ tiene sus múltiplos de grado a lo sumo $s-2$ en un intervalo de exactamente $\ell-2$ abscisas posibles. La separación permite contar cada múltiplo una sola vez. Si los tres aumentos de un monomio permitido quedaran prohibidos, los tres caerían bajo un mismo divisor prohibido por la separación. Su máximo común divisor es el monomio anterior, contradicción. Esto comprueba pureza y serie del núcleo.

La dilatación llena los ocho residuos de cada monomio. Sus maximales son exactamente los antiguos exponentes duplicados más uno en cada coordenada. Para cada maximal del núcleo simple se tiene $x+y+z=s-2$, así que el intervalo del primer corte tiene longitud $2(z+1)$. Contiene el primer entero congruente con dos módulo cuatro desde $2(x+1)$ inclusive. Ese entero es al menos dos y a lo sumo $2s-2$, porque $2s$ es múltiplo de cuatro. Los extremos son los exigidos por los exponentes de las dos variables proyectadas. Por ello se preserva el cierre al trasladar una unidad en la tercera variable. En los dos pasos restantes las escaleras se anidan, incrementando una unidad el exponente horizontal disponible y dejando fijo el vertical para cada corte.

Para el control del polinomio en una inserción, si el grupo era una recta de masa $q_j$, el exponente de su contribución se conserva y el nuevo término menos el previo multiplicado por $t$ es $-(1-t)t^{V-q_j}$. Si era un punto, la recta nueva y la incidencia adicional producen la misma expresión. Un grupo por cada recta por el punto nuevo da exactamente el aumento de $b-1$ en el último coeficiente. Así la diferencia de numeradores es la de la escalera de la nota. Cada escalera tiene maximales en el mismo grado que el ideal trasladado.

## 4. Segunda vuelta y control propio

Para $s=4m\ge8$ los tres emparejamientos por traslación se distinguen módulo $2m$. Usan únicamente pares entre las mitades. Ninguna recta interior de la partición puede repetirlos. Si fallara la colocación de una recta de tamaño $a$, las dos mitades tendrían ya una recta de tamaño al menos $a$ y les faltarían menos de $a$ lugares a cada una. Estas dos cotas dan a la vez $a\le m$ y una ocupación total requerida de al menos $3m+2$, imposible. Al fijar la partición se fijan las cantidades de rectas de todas las masas. Para $1\le j\le m$ el término en grado $n-4-2j$ detecta exactamente la cantidad de partes $j$ con signo negativo. Esto confirma la biyección entre particiones y vectores, sin afirmar unicidad de la geometría. El caso $s=4$ se excluye por la saturación de los pares exteriores.

Escribí [prueba.py](revision_tablero_con_tres_unitarios/prueba.py) antes de abrir el programa del autor. [Registro](revision_tablero_con_tres_unitarios/prueba.log). Usé Python 3.12.16 con aserciones activas.

~~~sh
python3 -B revision_tablero_con_tres_unitarios/prueba.py
~~~

Enumeré los 33 856 subconjuntos de los tres triángulos de lado 3, 4 y 5 mediante máscaras. Para las particiones reservé los intervalos a partir de la derecha y coloqué cada recta en la mitad con más espacio. Reconstruí el numerador desde las incidencias, extraje sus coeficientes por tres sumas acumuladas y calculé los divisores mediante filas de bits. Se comprobaron los 137 perfiles de $m=2$ a $10$, las cinco etapas por perfil y 40 465 coeficientes en total. El número de vectores distintos se comparó con la cuenta de particiones obtenida por recurrencia. Repetí ambos programas y las salidas coinciden con los respectivos registros.
