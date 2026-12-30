# Revisión de tiras con centros de peso cinco

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a TCPC1, TCPC2
y TCPC3 de [Tiras con centros de peso cinco](TIRAS_CON_CENTROS_DE_PESO_CINCO.md).
El paso de déficits TCPC1 vale para $c$ general. Las otras dos
afirmaciones dependen del certificado y de los resultados citados.

## Primera lectura

En TCPC1 las distancias menores que $c$ aportadas por las piezas
quedan dentro de ellas. Desde abajo y desde la izquierda los
cambios no llegan a esas edades de la parte ordinaria. Dentro
de la pieza de cuatro marcas comprobé el orden estricto por suma
de coordenadas para $p\ge2$. La segunda pierde $r_p$, la tercera
pierde $r_p+r_p-r_{p+1}$ por inclusión y exclusión. La última
no pierde, pues la distancia dirigida a la zona dominada por $P$
es al menos $p+c+1-p=c+1$, y las otras dos zonas requieren
bajar al menos $c$. Las edades quedan acotadas por $2c-1$,
admisible pues $g>c$.

El relleno permite un múltiplo negativo de $r_u$, ya que las
otras dos columnas en esa sustitución tienen anchuras mayores
que $c$. La primera inducción alcanza $2u-1$ o el último índice
necesario. Si $u=1$ no se requiere esa inducción. Luego $j-u$
ya está entre los índices disponibles al aplicar la fórmula
de DPM. El orden $v,u,g,b$ deja espacio para el relleno con
cualquier $v\ge u$. Los ajustes positivos cancelan las
contribuciones del sufijo original incluso cuando $v=u$.
Por tanto las rampas se generan con ambos signos.

En TCPC2 los déficits de un cambio se anulan por TCPC1 y queda
un cambio en el espacio con separación cinco. Las bandas recuperan
la fila inicial y las distancias de la parte a su izquierda se
conservan por los cuatro pasos verticales frente a los cinco
horizontales. El retículo de suma cero es entero en las
coordenadas libres, pues la coordenada final se recupera con
coeficiente uno. Comprobé los criterios de retículo y cono y
la reducción al monoide que permite aplicar TOCX3.

En TCPC3 la desigualdad de EXCF se aplica desde que $n>12$.
Las rectas que unen al exterior elegido con los centros son
distintas porque su intersección con $A$ es el propio centro.
Un peso truncado exterior de doce forzaría exceso en todas
esas rectas. La cota de once es por ello válida para la masa
verdadera máxima y se obtiene un peso abundante de centro
$c\le12-b$. La separación de casos por $c$ cubre todo el rango.

## Control y segunda lectura

Escribí [mi control](revision_tiras_con_centros_de_peso_cinco/prueba.py)
y generé [el registro](revision_tiras_con_centros_de_peso_cinco/prueba.log)
antes de consultar los de la autora. Usé distancias directas,
con una capa ordinaria completa a cada lado vertical de cada
banda, y comprobé los histogramas y los retornos de edades.
La prueba finita revisó 22 bandas, 10 050 celdas internas y
los 56 menores máximos, así como los signos al completar
los conjuntos de una fila menos. Como apoyo a TCPC1 comprobé
4 914 ejemplos entre las distintas piezas de déficit.

En la segunda lectura cotejé las cuentas de contacto, las condiciones
de TOCX3 y la reducción por truncación. Comparé los programas y
reproduje el registro de la autora. Mi control se reproduce desde
el directorio de la nota, con el certificado disponible.

~~~sh
python3 -B revision_tiras_con_centros_de_peso_cinco/prueba.py | diff - revision_tiras_con_centros_de_peso_cinco/prueba.log
~~~
