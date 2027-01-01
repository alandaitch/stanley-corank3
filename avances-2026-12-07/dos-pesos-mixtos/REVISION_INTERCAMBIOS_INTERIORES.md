# Revisión independiente de los intercambios interiores

25 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Intercambios interiores](INTERCAMBIOS_INTERIORES.md).
Preparé el [programa propio](revision_intercambios_interiores/control.py) y su
[registro](revision_intercambios_interiores/control.log) antes de consultar el programa del autor.

## 1. Primera lectura

**Criterio del §2.**
Fijé la cámara y los puestos de datos fijos.
Toda variación común a una clase respeta cualquier emparejamiento en esa clase.
Si hay datos fijos en ella, la variación común es cero.
Por tanto $H_*$ queda contenido en todos los espacios homogéneos admisibles.

Si un emparejamiento deja un espacio mayor, elija una variación fuera de $H_*$.
En alguna clase hay valores distintos.
Una clase sin entradas o sin duraciones solo tiene asignaciones fijas.
Las demás clases permiten comparar toda entrada con toda duración.
Si todas estas comparaciones dieran igualdad, la clase sería constante.
Además respetaría sus datos fijos, que ya poseen pareja.
Por ello existe una comparación transversal con variaciones distintas.
[Rigidificación](RIGIDIFICACION.md), §4, corta el espacio anterior en codimensión uno.
El corte contiene $H_*$ y conserva la configuración.
Iterando se obtiene exactamente $H_*$.
Es una prueba a mano.

**Paso a otras cámaras.**
La coincidencia de pendientes en cada empate coordenado permite conservar el empate localmente.
Las comparaciones estrictas tampoco cambian para desplazamientos suficientemente pequeños.
Por tanto todo orden estricto cuya clausura sirve en el punto sigue sirviendo por clausura.
No hace falta que los órdenes de la cámara auxiliar se conserven en los puntos nuevos.

Los candidatos estrictos para el predecesor de una duración no desaparecen al resolver empates.
Por eso un predecesor posible debe alcanzar al menos el máximo de esos candidatos.
El cero solo sirve cuando no hay candidato estricto.
Permitir comparaciones débiles en los otros dos ejes puede aumentar la lista.
Este aumento es admisible para probar la unicidad de la pendiente de cada valor.

La identidad del numerador en un intervalo exige que cada entrada coincida con alguna duración o recta.
El término de grado $n$ se cancela en ambos miembros.
A cada lado hay una cantidad finita de formas afines del parámetro.
Una forma sin coincidencia idéntica solo tendría un número finito de coincidencias puntuales.
Esto no alcanza para el intervalo.
Así la tabla de pendientes cubre también las entradas.
Las formas del dominio de incidencias coinciden con las de alguna cámara adyacente por
[Incidencias activas](INCIDENCIAS_ACTIVAS.md), §3.

**Recorridos.**
En cada punto entero interior, toda elección admisible conserva la dirección $T$.
Por la regla de dimensión, el espacio homogéneo siguiente debe ser exactamente esa recta.
Cada paso conserva los sitios rotulados en los cambios de sistema.
Por ello todos los desplazamientos permanecen sobre la misma recta afín.
Una trayectoria continua sobre ella no puede saltar los dos parámetros exteriores prohibidos.
El argumento exige cambios en puntos enteros y dimensión libre no creciente.

## 2. Cálculo independiente

Obtuve el numerador de la cámara auxiliar por inclusión y exclusión incremental.
Guardé las intersecciones por mínimos de coordenadas y sumé los signos de las repetidas.
Los términos negativos se identifican por las dos coordenadas que comparten con el sitio.
Recuperé 81 entradas, 120 duraciones y 240 incidencias.
Las multiplicidades sin emparejar son las indicadas en el §4.

Eliminé cada tercera coordenada por la suma común.
Las 165 filas restantes tienen rango 79 módulo 101.
La sustitución de la dirección no nula da cota superior 79 sobre los racionales.
Al restituir las cuarenta ecuaciones de suma, el rango es 119.
La intersección de las incidencias da exactamente $[-2,0]$.
La coordenada $85/2+t$ fuerza parámetro semientero no entero.

Para $t=-3/2,-1/2$ verifiqué todos los empates y la tabla de pendientes del §5.
En cada posición permití todo candidato débil que ningún candidato estricto supera.
Incluí también las masas de datos fijos con pendiente cero.
Para ambos parámetros, cada valor tuvo una sola pendiente.

Calculé el histograma completo en los dos puntos enteros y los dos exteriores siguientes.
Para cada proyección $(x,y)$ sumé el intervalo de grados de la fibra en $z$.
El numerador completo coincide en los dos puntos interiores.
En $t=-5/2,1/2$ obtuve en grados 137 a 140 los conteos
$$
 9576,\quad9700,\quad9820,\quad9928.
$$
La diferencia $9576-3\cdot9700+3\cdot9820-9928$ vale ocho.
Las nueve rectas de masa 47 requieren nueve.
Esto confirma el obstáculo de continuidad.

## 3. Segunda lectura

Revisé el [programa del autor](control_intercambios_interiores.py) y su
[registro](intercambios_interiores.log).
El programa reconstruye las formas por producto de cadenas.
En el cálculo de rango conserva las 120 variables y usa el módulo primo 1009.
Los controles de masas, pendientes, intervalos y grados exteriores coinciden con los míos.
Reproduje ambos registros sin diferencias.

**Dictamen.** Conforme sin observaciones pendientes.
El criterio de dimensión mínima es candidato a mano.
El ejemplo y la exclusión de los recorridos indicados se apoyan en los cálculos finitos.
Quedan fuera los cambios en puntos fraccionarios y los aumentos de dimensión.
