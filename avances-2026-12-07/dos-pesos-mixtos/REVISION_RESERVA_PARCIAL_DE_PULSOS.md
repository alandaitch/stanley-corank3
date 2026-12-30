# Revisión de la reserva parcial de pulsos

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Reserva parcial](RESERVA_PARCIAL_DE_PULSOS.md), RPP1, con
[Pulsos](PULSOS_EN_LA_TIRA.md), PET, y
[Pulsos con divisor](PULSOS_CON_DIVISOR.md), PDI1, como antecedentes.
En las dos vueltas no encontré objeciones.

## Primera vuelta

La reserva del ancho $W$ tiene inicialmente área $WRc+P\lambda c$ luego
de descontar las capas que permanecerán en el complemento.
La transformación de los $\beta$ productos del peso máximo y el retiro
de $Z$ copias de $[c]$ reducen esa área en $K\lambda c$.
El peso máximo puede estar fuera de $S$ porque $\lambda\ge\beta$.
Las demás separaciones se hacen en un unitario de $S$ distinto del
exterior anterior. Las cantidades retiradas o separadas son múltiplos
de $W$, incluso para $c$ par. Así se forman los grupos de $m$ copias,
con altura total del tercer tramo múltiplo de $c$. Esto da el balance
$Hc+T+J=(R-\lambda)c$.

Las protecciones tienen $P+2K$ contribuciones de cada edad positiva
menor que $a$. La banda que arranca los pulsos positivos tiene marcas
en todas las columnas necesarias de la fila previa, incluso con $f=0$.
Las capas del lado que se conserva coinciden en la primera zona con las
alturas ordinarias del otro lado. Las columnas modificadas por los pulsos
son solo las primeras $j+1\le c$, con una columna ordinaria a su derecha.
En los otros dos tramos se conserva el lado izquierdo. Para llegar a una
marca desde su borde derecho cruzando dentro de esos tramos hacen falta
al menos $c$ pasos, frente a edad propia de a lo sumo $c-1$.

Antes de ver el programa y el registro del autor escribí y ejecuté un
[control independiente](revision_reserva_parcial_de_pulsos/prueba.py).
Reutilicé mi propia recurrencia de la revisión de PDI1 para recorrer todas
las zonas de RPP1. Ajusté $M$ a un múltiplo de $2W$ suficiente para los
pulsos necesarios. Usé tres familias de rectas por patrón, incluyendo
casos de peso máximo dentro y fuera de $S$. Se compararon 18 tableros con
6 519 657 celdas. Hubo 132 pulsos de edades altas y 18 294 de las bajas.
El [registro](revision_reserva_parcial_de_pulsos/prueba.log) coincide con
las sumas por transversales.

## Segunda vuelta

Volví a los contactos entre los tramos segundo y tercero.
La primera franja de ancho $c$ tiene una marca en cada fila en el lado
derecho, alineada con los cortes del tramo siguiente. La banda final de
altura $b+c-1$ protege las otras $V$ columnas y queda fuera de los pulsos.
Si falta el segundo tramo, la protección ordinaria de altura $a$ da
margen para los dos anchos necesarios. La protección de salida cubre
todas las alturas arbitrarias de los centros simples no reservados.

Comprobé (3) cancelando los productos conservados y aplicando (1)
a las demás bandas excepcionales. Para $j\ge c$ solo hay posibles
diferencias hasta $b-2$ y en ese caso $V\ge b$. Para $1\le j<c$
la cantidad de pulsos se acota antes de fijar $H,R$ y PET2 cabe en
ancho $W$. El saldo de edad cero queda determinado por el área.
También reproduje el [registro del autor](reserva_parcial_de_pulsos.log)
con su [programa](control_reserva_parcial_de_pulsos.py), sin discrepancias.
