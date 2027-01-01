# Revisión independiente de las paredes para cuatro excepciones

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## CUATRO

La prueba de [CUATRO](CUATRO.md) pasa por lectura. La reducción a DEFICIT usa las cargas de BB y los valores de t en los anfitriones. Al juntar todos los tipos `t≥2`, las cargas de sus marcas siguen acotadas por `⌊(m−2)/2⌋`. Si h no alcanza la carga máxima que se quita, el conjunto retenido tiene exactamente m marcas reales y h es una de máxima carga. La partición de las paredes de tipo 1 usa solo la distinción entre cero y una pareja AA. En la lista donde se admiten ambas clases, AA solo aparece después de los dos sueltos y los cortes desaparecen al aumentar p.

Cada AA liberada que se coloca fuera de un extremo tiene carga uno y se usa en la primera fila por la monotonía de prefijos o sufijos de la tabla AA. En la última fila A todas las marcas reales se fusionan. Solo la altura A requiere a veces el ancho A de una AA libre; las otras alturas A son exactas hasta `(a−1)A`, y la de `aA` necesita la ficha B de la última A. Los pedidos ordinarios restantes son los de DEFICIT. La elección de fusiones no tiene que ser por sufijos. En la comparación de dos filas A, una apertura después de una fusión con diferencia inicial cero no puede incorporar una ficha A abajo, porque haría negativa la diferencia final. Las orientaciones de MARCAS cubren ese caso y el de diferencia inicial A con bordes de la misma columna.

## CUATRO_T2

La prueba de [CUATRO_T2](CUATRO_T2.md) pasa por lectura. El camino con un mixto pesado conserva las ventanas B en los primeros cortes que lo requieren y `2B` en la última A. Con mixtos livianos, el orden B, A, A, A, A da los cortes exactos o las ventanas indicadas. En particular, unir los A centrales del muro suprime `2A+B`, y exige una primera clase de masa A en `A₂`. Los cuatro despliegues reservados la producen. En la variante de auxiliar liviana, los cortes de `A,H,c` de la segunda A se siguen dentro de `c+A,H` con exceso c. La tercera A pierde la ficha inicial y mantiene los cortes de H por las fusiones. Con una AA en h, el corte `g+A` está presente en las dos primeras filas y se usa con exceso A para g en la siguiente si se vuelve a abrir.

Al anteponer Y, las fichas A que imitan las AA se ponen después de la base correspondiente y de una eventual fusión BB. Si el exceso de borde es `A−B`, el retraso de una ficha se resuelve en la misma marca y permite usar `g+B` para la apertura B con exceso `A−B+g`. Si la base supera B, la apertura al revés tiene testigo en el borde final. Cuando se muda la ficha Y a un donante posterior de un extremo, en esa marca se entra con exceso A y el borde previo cubre B. Los comienzos especiales de `A₁` se cubren también cuando la primera B asigna su ficha al lugar de c o de g: los cortes de la base más A tienen exceso B o cero y el corte adicional B se cubre con la ficha correspondiente o con el exceso A que ya estaba presente.

La reserva BB y el donante se imputan una sola vez. En particular, cuando el donante adicional es pesado y `b=0`, el préstamo permite que Y use una ficha sin consumir la primera ficha real de ese donante. En el paso de `j+B,g,c` a `j,v+B,u`, con v una de las dos bases livianas, si `v≤g` el corte correspondiente tiene exceso `g−v`. Si `v>g`, el final del bloque superior da exceso g. La ficha prestada se cubre con `j+B`. Tras desactivar, el corte después de j y la base mayor tiene exceso `B−max(g,c)`. Las clases vacías de estos bloques se pueden omitir. La cuenta se completa con las cuatro fichas A de la primera B tomadas como parejas mixtas libres, las AA de la tabla superior y las BB restituidas en todos los bloques.

## Despliegue completo de CUATRO

[control_cuatro_indep.py](control_cuatro_indep.py) genera geometrías por emparejamientos, resuelve ambas tablas con Z3, elige las fusiones AB entre las filas sin A y materializa los monomios de cada losa. Comprueba las dos proyecciones, clausura, pureza y vector h frente al cómputo independiente de Tutte por rectas.

Pasaron 48 ideales y 1.959.603 monomios, con 16 casos para cada `a=4,5,6`. Entre ellos hubo 24 con ambos extremos deficitarios, cinco sin déficit, 24 con h retenida en el tipo 1 y diez con AA libre en ambos bordes. Hubo 221 marcas cuyas filas fusionadas no formaron un sufijo. Para CUATRO_T2 se hizo la revisión teórica anterior.

Reproducción desde esta carpeta, mediante la cola: `python3 -B control_cuatro_indep.py --casos 48 --consulta-ms 3500 --tope 100`. El resultado está en [control_cuatro_indep.log](control_cuatro_indep.log).
