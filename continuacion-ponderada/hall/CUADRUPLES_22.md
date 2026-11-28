# Dos pesos con rectas mixtas de cuatro puntos

Sea una geometría simple de rango tres, con $h$ puntos pesados y $l$ livianos.
Sus pesos respectivos son enteros $A\ge b>0$.
Las rectas monocromáticas tienen longitud libre.
Las mixtas contienen dos puntos, tres puntos, o dos pesados y dos livianos.
Sea $S$ la cantidad del último tipo.

**Teorema.** Si $S\le\lfloor h/2\rfloor\lfloor l/2\rfloor$, el dual ponderado satisface Stanley.
Si alguna cantidad $h,l$ es par, la desigualdad vale automáticamente.

## Incidencias y plazas

Sean $T_1,T_2$ las cantidades de triples con uno y dos pesados, respectivamente.
Cada cuádruple usa cuatro pares mixtos y cada triple usa dos.
Las rectas incidentes a un punto tienen conjuntos disjuntos fuera del punto.
Contando sus pares del color opuesto se obtiene

$$T_1+2S\le h\lfloor l/2\rfloor,\qquad T_2+2S\le l\lfloor h/2\rfloor,\qquad T_1+T_2+2S\le\lfloor hl/2\rfloor.$$

Las dos primeras implican la condición adicional cuando $h$ o $l$ es par.

Usamos los índices y el lema de alturas de DOS_PESOS_MIXTAS.md y PRIVADAS.md.
Ordenamos primero los pesados y conservamos los mismos certificados monocromáticos de DOS_PESOS_MIXTAS.md.
Sea $g=\lfloor h/2\rfloor$. Armamos $g$ parejas de filas $(i,i+1)$, con $i$ par.
Cada pareja admite $l$ columnas mixtas, contando la posición diagonal vacía si corresponde.
Repartimos $S$ cuádruples en cantidades $s_p\le\lfloor l/2\rfloor$, ocupando dos columnas por cuádruple.
Quedan $gl-2S\ge T_2$ columnas. Repartimos allí $T_2$ unidades, en cantidades $d_p$.
Si $l$ es impar, cada pareja conserva al menos una columna disponible.
En ese caso hacemos positivos exactamente $\min(g,T_2)$ valores $d_p$.
Primero damos una columna a esas parejas y distribuimos después el remanente.

## Pérdidas exactas

En cada pareja, colocamos primero los $s_p$ cuádruples, luego los $d_p$ triples HHL.
El prefijo empieza en $j=h-1$.
Para un cuádruple con columnas $j,j+1$, borramos tres posiciones:

$$ (i,j),\qquad(i,j+1),\qquad(i+1,j+1). $$

Conservamos $(i+1,j)$ cuando existe. Las alturas perdidas son respectivamente $A,A+b,b$.
Para $(i,j)$, un subintervalo retenido que empieza después de $i$ pierde al menos $A$.
Si empieza en $i$, debe terminar antes del prefijo, perdiendo también al menos $A$.
La guardia $(i+1,j)$ alcanza exactamente $A$. Si $j=i+1$, sirve el intervalo vacío.
Para $(i+1,j+1)$ sirve la misma guardia, con pérdida mínima $b$.
Si la guardia es vacía, el intervalo elemental tiene anchura $b$.

Para $(i,j+1)$, empezar después de $i+1$ cuesta al menos $A+b$.
Empezar en $i+1$ exige terminar antes de $j+1$, perdiendo además $b$.
Empezar en $i$ exige terminar antes de $h-1$, perdiendo al menos $A+b$.
El intervalo vacío también pierde al menos $A+b$.
La guardia retenida $(i+1,j)$ alcanza la cota, incluso cuando representa el intervalo vacío.

Después de esos pares de columnas, borramos $d_p$ celdas consecutivas en la primera fila.
Conservamos sus correspondientes guardias. El argumento anterior para $(i,j)$ vuelve a dar altura $A$.
Queda un sufijo de $u=l-2s_p-d_p$ columnas.
Si $d_p>0$, habilitamos alternadamente guardia, primera fila, guardia, empezando en la primera columna restante.
Si $d_p=0$, ambas filas habilitan las columnas pares, contando desde uno en el sufijo.
Cada celda habilitada conserva su vecino izquierdo o tiene intervalo elemental de anchura $b$.
Así cada borrado habilitado cuesta $b$. Una fila sobrante admite $\lfloor l/2\rfloor$ borrados iguales.

Cuando $l$ es par, las plazas totales son $\lfloor hl/2\rfloor-2S-T_2$.
Cuando $l$ es impar, son $h\lfloor l/2\rfloor+\min(g,T_2)-2S-T_2$.
Si $T_2\le g$, esta última cuenta alcanza por $T_1+2S\le h\lfloor l/2\rfloor$.
Si $T_2\ge g$, coincide con $\lfloor hl/2\rfloor-2S-T_2$.
En todos los casos borramos exactamente $T_1$ celdas habilitadas.

## Polinomio

Escribamos $[a]=1+t+\cdots+t^{a-1}$.
La contribución inversa de una celda mixta de altura $c$ vale $[A][b][c]$.
Cada cuádruple aporta $[A][b]([A]+[A+b]+[b])$.
Ese polinomio coincide con el inverso uniforme de la recta relajada de pesos $A,A,b,b$.
En efecto, los tres ápices uniformes tienen anchuras $(A,A,2b),(A,A+b,b),(2A,b,b)$.
Sus polinomios de caja suman $[A]^2[2b]+[A][A+b][b]+[2A][b]^2$.
Usamos aquí grados contados desde el ápice correspondiente.
Los dos solapamientos consecutivos son cajas, también la triple intersección.
La intersección de los extremos coincide con la triple y ambas se cancelan.
Los solapamientos restantes son $t^b[A]^2[b]$ y $t^A[A][b]^2$.
Restarlos da $[A][b]([A]+[A+b]+[b])$, por $[2c]=(1+t^c)[c]$.
Cada línea triple recupera su caja habitual. Las restricciones monocromáticas aportan sus polinomios requeridos.
El lema de relajación suma esas pérdidas disjuntas por recta.
El ideal de los ápices retenidos tiene por tanto el vector requerido.
Todos sus máximos tienen el mismo grado $hA+lb-3$.

## Controles

`cuadruples_22.py` reconstruye las incidencias, las alturas y los ideales explícitos.
`../local/rev_quad_cuadrado.py` realiza otra verificación independiente.
