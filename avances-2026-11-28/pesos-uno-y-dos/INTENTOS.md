# Intentos que no salieron

| Intento | Motivo del fallo |
|---|---|
| Pila fina tipo D′ cuando $b'<0$. | El lema 7.1 fuerza $x_1=b'$. Una cantidad negativa de unidades es imposible. Fano con seis dobles lo confirma: la búsqueda fina es infactible. |
| Borrar primero los dobles y apoyar D′ de las unidades arriba. | Exige anidar las contracciones de dobles distintos. Sus lápices son particiones sin relación. Sólo funciona con grupos livianos (teorema D). |
| Descomponer $H_N=y^tH_S+\sum_j y^{t-j}H_{P_j}$ duplicando de a un punto con espesor uno. | Los pisos quedan en grado $n-4$. La pureza exigiría pisos iguales y anidados a la vez. Hay que usar espesor dos, como en (15). |
| Orden lexicográfico para borrar los puntos afines de $\mathrm{PG}(2,q)$ con la recta del infinito doble. | Dentro de una fila los cortes coinciden. Al cambiar de fila, $q$ grupos bajan a la vez y el grupo horizontal sube a $q+1$. La regla de cortes falla para $q\ge3$. |
| Base degenerada de D con sólo dos unidades colineales. | La holgura de la base 3 es $|m|=2$. Un grupo $\{x,u\}$ pesa tres. Falló en tres de 28 casos. Por eso D pide tres unidades colineales. |
| D6 con base degenerada. | La recta $\{p^*,x,u\}$ da un grupo de peso tres en la primera inserción. El lema 2.1 sólo admite dos allí. |
| Aprovechar el primer ladrillo de D′ para dar holgura a la primera inserción. | Funciona sólo si $R_1\ge k$. Si $R_1<k$, el último piso de D′ es todo unidades y la sección tiene celdas de grado máximo. No se incluyó como teorema. |
| Apilar siempre por la coordenada corta inicial. | Tras una inserción, la sección por esa coordenada incluye celdas de grado máximo de la base. Se pierde la holgura $a_{j-1}+1$. El teorema I apila siempre en la coordenada de la inserción anterior. |
| Programación entera de pilas para $\mathrm{PG}(2,3)$ duplicado ($n=26$). | No terminó en 120 s. Ese caso lo cubre la dilatación. El modelo escala mal por encima de $n\approx22$. |

Las obstrucciones de esta tabla afectan a construcciones concretas. Ninguna es un contraejemplo a Stanley.
