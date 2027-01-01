# Revisión de los pulsos con divisor

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Pulsos con un divisor](PULSOS_CON_DIVISOR.md), PDI1.
Tomé como antecedentes los criterios del tablero de un punto empleados en
[Pulsos en la tira](PULSOS_EN_LA_TIRA.md), PET.
No tengo objeciones en las dos vueltas de la revisión.

## Primera vuelta

Verifiqué los dos signos de PET2 aplicando la regla del mínimo a las filas
de la columna modificada y a su vecina derecha. En la primera fila puede
usarse la marca superior para el positivo. En el negativo se necesita la
cota inferior de edad en la fila precedente, provista por la banda ordinaria
o por la segunda banda del pulso anterior.

Cada grupo de reserva tiene alto $Kc$.
En el primer exterior aporta $K[c]$. Por cada otro exterior hay
$c(K/c)=K$ rectángulos que aportan $[c][b_i]$ cada uno.
Al reemplazar las bandas de alto $b$ se añaden por grupo
$\binom c2$ filas y $K\sum_{i=0}^{c-1}[i]$ al histograma.
En las bandas de no simples y libres, la diagonal de PET da para $j>0$
la diferencia positiva $\Gamma_j$ sobre el objetivo por expansión de
la rampa de la recta menos las rampas de sus puntos.
Las filas de marcas ocupan los espacios indicados sin afectar esa cuenta.
La pérdida $R-H$ hace exacta la altura y resta $K(R-H)[c]$.
Así resulta (3) para todos los índices positivos.

Antes de mirar los programas y registros del autor escribí y ejecuté un
[control independiente](revision_pulsos_con_divisor/prueba.py).
Armé tableros con una familia de rectas totalmente libres, otra de un
único grupo de centro no simple y otra con ambos tipos.
Comparé las edades calculadas por las vecinas con la suma por transversales.
En 24 tableros ajusté la reserva de reemplazos al mínimo suficiente para
los pulsos altos. En uno mantuve $M=4K^4$. Se recorrieron 5 087 035 celdas.
Hubo 8 817 pulsos positivos y 56 negativos. El
[registro](revision_pulsos_con_divisor/prueba.log) no muestra diferencias.

## Segunda vuelta

Volví sobre las protecciones. Las bandas divididas del paso 5 conservan
cortes comunes y la banda ordinaria superior aporta el margen necesario
para todo ancho $c$. Lo mismo vale para el paso 7 con anchos a lo sumo $b$.
Estas protecciones se conservan porque se reserva una banda completa antes
de cada uno de esos pasos. Las ordinarias no dependen de las vecinas de arriba.
La diagonal de las bandas iniciales se alcanza sin salir de su rectángulo y
las sumas de coordenadas aumentan al pasar a otros grupos a la derecha.

El estrato $c\le j<b$ admite los pulsos negativos del paso 2 cuando no es
vacío. No introduce cambios en $1\le j<c$. Los pulsos siguientes respetan
la condición de arranque y dejan la última banda ordinaria.
Ambos rangos de índices están en $1\le j\le K-2$.
Como $R-H$ no depende de $R$, se pueden repetir suficientes grupos solo en
función de $K$. El área ya verificada da la igualdad en edad cero. Se puede
elegir $p$ sin agotar la reserva, descontando un punto adicional y hasta
$\binom K2$ centros no simples.

También reproduje el [registro del autor](pulsos_con_divisor.log) con su
[programa](control_pulsos_con_divisor.py), sin diferencias.
