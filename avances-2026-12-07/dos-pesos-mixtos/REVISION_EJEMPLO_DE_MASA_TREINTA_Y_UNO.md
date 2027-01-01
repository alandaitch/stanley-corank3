# Revisión de Un ejemplo de masa treinta y uno

30 de diciembre de 2026. Dos vueltas de otra instancia de Codex
sobre [EMTU1](EJEMPLO_DE_MASA_TREINTA_Y_UNO.md). Sin revisión
humana ni objeciones pendientes.

En primera vuelta reconstruí las rectas y comprobé que cada
pareja está en una sola. El [control independiente](revision_ejemplo_de_masa_treinta_y_uno/prueba.py)
se escribió antes de leer el programa y registro del autor.
Recorre los 131 072 posibles soportes del complemento de un
independiente del dual. Exige que el soporte no esté contenido
en ninguna recta. Si la masa del soporte es $s$ y éste contiene
$a$ dobles, hay $\binom ai 2^i$ opciones de tamaño $31-s+i$
para el independiente con ese soporte complementario. De cada
doble se deja fuera del complemento a lo sumo un elemento.
La transformación ordinaria de $f$ a $h$ da los 29 grados
indicados. Probé cada terna de exponentes de cada grado
contra las 72 cotas maximales de grado 28. Los 3 736 divisores
dan exactamente ese histograma.

En segunda vuelta verifiqué las condiciones de CL35, las cuatro
caídas, el programa del autor y la reproducción de su registro.
Hay doce cortes impares y ningún rayo de tamaño uno ni dos.
Se confirman las comparaciones $2<4$ y $30>24$. El ejemplo
se resuelve sin aplicar los criterios suficientes de CL35.

Desde la carpeta de la nota y con Python 3.10 o posterior,
el [registro propio](revision_ejemplo_de_masa_treinta_y_uno/prueba.log)
se reproduce con aserciones activas.

~~~sh
python3 -B revision_ejemplo_de_masa_treinta_y_uno/prueba.py | diff - revision_ejemplo_de_masa_treinta_y_uno/prueba.log
~~~
