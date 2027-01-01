# Revisión de Parches con dobles

30 de diciembre de 2026. Revisión independiente por otro agente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Parches con dobles](PARCHES_CON_DOBLES.md), incluida la optimalidad del §5.
No encontré objeciones a PDC1, PDC2 ni PDC3.
Tomé PCD1 de [Períodos](PERIODOS_CON_DOBLES.md) como hipótesis previa.

**Operaciones enteras.**
Al borrar una marca diagonal, solo pueden cambiar edades en las dos semirrectas indicadas.
Una celda desplazada estrictamente en ambas coordenadas encuentra antes otra marca diagonal.
En el salto par, el último empate evita un aumento de uno.
Esto da (1) y (2), incluido el caso especial de (1) para $i=2$.
Tras anular la coordenada cero, la uno también desaparece.
Cada transferencia posterior corrige una cola con dos cambios por unidad.
El área fija determina la coordenada restante.

Agregar la marca del §3 aumenta en uno las cuentas cero y uno.
El borrado rectangular aumenta en dos las edades afectadas.
Hay una sola celda afectada con edad inicial $b-1$.
Los cambios tienen los efectos indicados sobre el déficit y la edad $b+1$.

**Pegado.**
La pérdida de incidencias cuenta cada predecesora duplicada una sola vez.
Proteger ambas incidencias de cada duplicación cuesta a lo sumo el doble del déficit.
Las edades superiores a $b$ están protegidas en cantidad y ubicación.
Una sucesora de edad baja conserva su edad dentro del margen protegido.
La inducción indicada evita tener que acotar las edades altas.
El relleno diagonal funciona desde $b=3$.
Todas las posiciones prohibidas para la nueva marca eran alcanzables en tres pasos.
Las marcas añadidas no crean incidencias malas.

Los cortes y el borde pierden área de orden $G$ para una lista fija.
Los otros sitios protegidos pierden área de orden $M$.
Los radios y períodos son fijos antes de elegir $C$.
La reserva positiva para cada patrón necesario crece al menos proporcionalmente a $\lambda$.
La normalización, los bloques descartados y las primeras correcciones cuestan $O(M)$.
Así puede elegirse una única constante para todas las operaciones.

**Umbral y geometría.**
Con $w_1=0$, la anulación en $E_d$ obliga a anular las primeras $d+1$ coordenadas.
Las diferencias negativas de los coeficientes del rectángulo alto terminan en $a-2$.
Cuando $a-2\le d$ sus sumas parciales asociadas son nulas.
Las últimas dos diferencias son positivas, incluso para $a=2$.
Esto obliga a la anulación en ambos ciclos finales.
La identidad $2R_b=C_{b-1}+C_b$ permite aplicar PCD1 de nuevo.

En (4), la prioridad por abscisa se conserva al avanzar hacia la marca asignada.
Cada conjunto de desplazamientos es cerrado hacia abajo.
La resta aleatoria da probabilidad $(j+2)/((j+2)(j+1))$ a cada desplazamiento final.
La regla periódica permite sumar los conjuntos por representantes de las marcas.
Para $a>d+2$ ambos histogramas dan igualdad en $j=d+1$.
El ciclo $C_b$ da desigualdad estricta.
La optimalidad concierne a la interioridad de esa suma.

En PDC3 cada lado de bloque se descompone en doses y treses.
Las marcas auxiliares interiores a los bloques satisfacen las separaciones requeridas.
El fondo tiene déficit cero y edad máxima a lo sumo tres.

## 2. Control independiente

Escribí y ejecuté el [programa](revision_parches_con_dobles/prueba.py) sin consultar el programa del autor.
El [registro](revision_parches_con_dobles/prueba.log) documenta estos controles auxiliares.

- Verifiqué (4) en las 65 535 marcaciones no vacías del toro de cuatro por cuatro.
- Verifiqué (1) hasta $i=25$ y (2) desde tres hasta 25.
- Corregí 1380 vectores enteros con semilla fija.
- Para $3\le b\le80$ comprobé 66 964 casos del criterio por sumas parciales.
  Comprobé 17 575 casos de igualdad en la cara propia.
- Para $3\le b\le7$ realicé pegados de tres patrones sobre 386 400 celdas.
  El fondo tiene déficit cuatro y edades superiores a $b+1$.
  Verifiqué el déficit y la cola alta después del pegado.
  Luego apliqué las dos operaciones del §3 y un borrado diagonal.
  Comprobé que sus ubicaciones quedan fuera del margen excluido.

Usé Python 3.10 o posterior, con aserciones activas.
Ejecutá desde la carpeta de esta nota.

~~~sh
python3 -B revision_parches_con_dobles/prueba.py
~~~

Los ensayos no calculan las constantes de existencia.

## 3. Segunda vuelta

No hubo cambios de enunciado ni de prueba entre las dos vueltas.
Revisé el margen de protección y la anulación de las dos últimas sumas parciales.
Reproduje el [registro del autor](parches_con_dobles.log) después de completar mi control.
No encontré objeciones nuevas.
