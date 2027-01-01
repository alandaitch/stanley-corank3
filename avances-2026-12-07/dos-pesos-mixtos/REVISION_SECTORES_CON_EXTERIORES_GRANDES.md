# Revisión de Sectores con exteriores grandes y una última lista sin nivelar

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](SECTORES_CON_EXTERIORES_GRANDES.md).
SEG1 y SEG2 se sostienen como candidatos a mano.

Dentro de un sector sirve TEG con todos los exteriores
de ese sector, incluido el caso de uno solo. El primer paso
ordinario posterior a los intercambios permite restablecer
el orden. En el borde derecho de cada sector las alturas de
las marcas coinciden con los niveles de referencia, omitiendo
la altura inicial si es cero. Ningún sector posterior tiene
marcas antes de su primer ancho, que es al menos $b_h$.
Por encima de la base se pagan a lo sumo $b_h-1$ pasos
verticales al ir a la siguiente marca de borde, incluidos
peso igual a $b_h$ y capa de cierre. Hasta la altura de la
base las marcas de los sectores posteriores tampoco quedan
más abajo de ese nivel. Para $h=0,1$ basta un solo sector.

### Control independiente

Preparé y ejecuté [un programa propio](revision_sectores_con_exteriores_grandes/prueba.py)
antes de consultar el programa o el registro del autor.
Adapté mi revisión de TEG1 para incluir sectores,
rotaciones RPDG3 y la última lista sin nivelar. Comparé los
histogramas y las edades de las celdas de sectores y de la
última lista con las de las marcas asignadas. Los apilados
son sintéticos. Se permiten repeticiones de parejas entre
listas y particiones generales para la base cero, con el
objeto de probar contactos. No se afirma que cada apilado
provenga de una matroide.

El [registro](revision_sectores_con_exteriores_grandes/prueba.log)
abarca 126 tableros, 1 134 sectores, 3 336 intercambios,
2 022 rotaciones y 1 274 563 celdas. Se reproduce con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_sectores_con_exteriores_grandes/prueba.py
~~~

## Segunda vuelta

Verifiqué que el primer índice permanece fijo durante los
cambios de orden y que el coste total de cada uno se acota
por $R(c)$ aun sin repetir los pesos de los centros.
Las entradas y salidas cumplen las desigualdades de RPDG3.
Al omitir los intercambios de la última lista quedan
exactamente los productos exteriores necesarios, incluidas
las parejas internas. Con lista final ficticia también se
respeta el máximo de $P$ cambios de orden.

La hipótesis del corolario deja, después de apartar los
centros no simples y $p$, la suma de las dos reservas
suficientes de TEG y SEG. Si no se aplica ya TEG, quedan
los pesos entre $b_3$ y $b_2$ para la construcción por
sectores y solo una pareja posible de grandes. Esto cubre
también los empates.

Reproduje el registro del autor en 1 741 429 celdas.
Los controles son auxiliares. No encontré objeciones pendientes.
