# Revisión de Dos marcas por bloque

30 de diciembre de 2026. Revisión independiente por otro agente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md).
No encontré objeciones a DMB1, DMB2 ni DMB3.

**Rectángulos.**
En (1) las dos marcas cubren el cuadrado inicial y las franjas restantes.
Las franjas pueden solaparse y se cuentan por diferencia respecto del rectángulo completo.
La identidad se obtiene usando $[r]+[s]-[a]=(1-t)[r][s]$.
Los triángulos iniciales permanecen dentro de cada pieza.

Para cada primo de los anchos, los tipos retenidos generan todas las alturas grandes.
Su mínimo común múltiplo de anchos excluye ese primo.
La segunda aplicación del argumento de residuos genera todos los anchos grandes.
Basta probar la condición cuando el primer primo divide $a$, salvo intercambio de ejes.
El único primo común posible a $2a-1,a+1$ es tres.
Las alternativas $r=2,3$ del texto evitan ese caso.
En DMB2 se prolonga exactamente la primera columna de piezas hasta la altura $P$.
La condición sobre $P-a$ también asegura que $P$ es múltiplo de $a$.

**Grupos y absorción.**
El resto pequeño no incorporable cuesta masa acotada por $U$.
Retirar los apartados cuesta $O(z+1)=o(E)$.
Toda masa agrupada supera o alcanza $U$.
Un grupo mayor que cualquier rayo individual tiene masa menor que $3U$.
Excluir temporalmente un rayo prescrito en ese caso cuesta menos que $3U$.
La masa restante salvo el mayor sigue siendo al menos $E-o(E)-O(1)$.

La suma de capacidades es al menos
$$
                 \frac{E-o(E)-O(1)}{4(N+T)}.
$$
En efecto, el posible grupo sin pareja es el menor.
Las masas derechas suman al menos la mitad de la masa emparejada.
Cada capacidad supera o alcanza $B/(2(N+T))$ porque $B\ge4N+2T$.
Así pueden distribuirse todos los rayos apartados.

La parte superior de cada franja añadida tiene altura múltiplo de $T$.
La parte superior anterior usa lados al menos $N$.
Elegir el menor múltiplo conserva $Y_i\ge B-i(N+T)\ge N$.
La unión pendiente es un rectángulo.
Los pasos intermedios caben en anchura $N+tU$ y altura $t(U+N+T)$.
Por tanto cuestan $O(t^2)$ para $t>0$.
Los dos rectángulos restantes tienen perímetro total $O(A+B+t)$.

**Cuadrícula.**
La suma de las pérdidas interiores es $O(G+z^2)$.
Para los escalones se usa $\sum t^2\le(\sum t)^2$.
Las bandas de frontera entre grupos son disjuntas porque $U>4P$.
Sus porciones tienen longitud al menos $P$.
Cada grupo corta a lo sumo tres intervalos.
El intervalo final no alineado cuesta a lo sumo $2PG$ contra intervalos sin grupo común.

Un intervalo comparte algún grupo con seis intervalos como máximo, contándose a sí mismo.
Si queda un producto entre grupos distintos, al menos un intervalo cruza una frontera.
Por tanto un lado mide a lo sumo $3P$.
Cargar el coste al intervalo mayor y sumar da $O(PG)$.
El mismo razonamiento cubre un intervalo contra sí mismo.
Invertir el segundo eje transporta la cuadrícula completa.
Finalmente $2h+2\ge D+3$ justifica la cuenta de pares del §6.

## 2. Control independiente

Escribí y ejecuté el [programa](revision_dos_marcas_por_bloque/prueba.py) antes de consultar el control del autor.
El [registro](revision_dos_marcas_por_bloque/prueba.log) documenta los siguientes ensayos.

- Verifiqué 300 pares de bloques para $2\le a\le25$.
- Comprobé la condición aritmética para $3\le a\le80$.
- Para $3\le a\le14$, comprobé 108 parejas con todas sus plazas ocupadas.
- Para esas separaciones ensayé 720 agrupaciones reproducibles.
  Hubo 240 exclusiones temporales.
  Verifiqué las áreas de las parejas y de los productos entre grupos.
  Comprobé los límites de incidencia y de pérdida para la cuadrícula común.

El control de agrupación usa longitudes enteras y áreas.
No enumera las celdas de esos tableros.
Ejecutá desde esta carpeta con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_dos_marcas_por_bloque/prueba.py
~~~

## 3. Segunda vuelta

No hubo cambios de prueba entre las vueltas.
Revisé la reserva del último rayo y la separación de intervalos coincidentes.
Reproduje el [registro del autor](dos_marcas_por_bloque.log) después de terminar mi control.
No encontré objeciones pendientes.
