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

## Segunda ronda

| Intento | Motivo del fallo |
|---|---|
| Regla «todo fino» (D′ firmado) con $b'<0$. | Falso por el lema 7.1: $x_1=b'$. Contraejemplo guardado en `contraejemplos_reglas.log` ($n=12$, $b'=-1$). |
| Regla «todo grueso». | Falso cuando $\sigma\ne0$ (proposición 9.1). Contraejemplo guardado ($n=12$, $H$ par, $\sigma=2$). |
| Construcción G: gruesos de partes 1 y 2 al fondo y D′ arriba. | Correcta pero débil: 8 de 262 perfiles con $b'<0$. Las rectas de masa tres y cuatro no alcanzan para compensar $b'$. |
| Poner los gruesos cortos arriba de D′. | El último piso de D′ puede tener ladrillos de tamaño mayor que tres. Entonces un piso grueso de partes 1 y 2 no anida sobre él. |
| Vida de D′ residual deducida de la geometría con $k'=k-2m$. | La cota $R_i-k\le2\binom s2-(i-1)s$ sólo absorbe $2m<s^2+2s$. Con $s=1$ exige $m\le1$. Por eso la vida quedó como hipótesis en la proposición 9.2. |
| Hecho 2 del coordinador tal como estaba escrito. | Un piso grueso aporta $r^{\ge2}-1$, no $f-1$: sus partes de tamaño uno cubren el nivel tres. |

## Tercera ronda

| Intento | Motivo del fallo |
|---|---|
| Regla M (máximo grosor) para todo perfil. | Falla en 27 de 120 perfiles, todos con $\sigma$ grande; 26 tienen todos los pesos uno. Las geometrías están en `regla_M_1.log` y `regla_M_2.log`. |
| Extender el teorema 10.1 a dos unidades entre dobles. | Tras insertar la unidad, la holgura del piso siguiente baja a dos. El primer ladrillo sólo ayuda en la primera inserción. |
| Usar la sección $x=0$ de D′ para el primer ladrillo. | Su holgura depende de la última parte de cada piso, que suele ser una unidad. Hay que apilar en la coordenada $y$. |
| Un D′ grueso con desperdicio acotado como en el lema 2. | Con $\sigma=0$ no hay unidades libres. Cualquier desperdicio rompe la cuenta. No encontré la contabilidad exacta. |

## Cuarta ronda

| Intento | Motivo del fallo |
|---|---|
| Cubrir las fallas de la cota $q_1+3$ con el perfil completo del primer ladrillo (teorema 10.1′). | En las tres fallas visibles de `sec10_cota.log` la condición (★) falla: hay tres o cuatro rectas de 7 u 8 puntos por $x$ y $\varphi$ es corta. Haría falta otro ladrillo al frente en pisos altos, y el orden de la sección 4 no lo permite. |

Las obstrucciones de esta tabla afectan a construcciones concretas. Ninguna es un contraejemplo a Stanley.
