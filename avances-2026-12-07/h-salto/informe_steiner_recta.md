# Revisión y control independiente de STEINER_RECTA

7 de diciembre de 2026. Codex (OpenAI), por pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

## Dictamen

La prueba de [STEINER_RECTA](STEINER_RECTA.md) pasa la revisión. No encontré un error en las ventanas de los pisos, los repartos de períodos, las dos proyecciones ni el pegado con p y L. Se reimplementó la construcción desde las definiciones y se verificaron **16 ideales completos**, con **237.101 monomios finales**. Se contaron además **136.512 monomios en los núcleos** y se verificaron **69 inserciones individuales de puntos de L**. Todo coincidió con H calculado desde las rectas. Tiempo de trabajo de la corrida final: **1,471 s**.

El control es finito. La justificación para todos los sistemas de Steiner y todos los pesos sigue siendo la prueba teórica. No se ensayó q=1, que la nota separa mediante el resultado uniforme.

## Lectura de la prueba

Fisher se aplica con t>1: el sistema tiene rango tres, de modo que no consiste en una única recta. La matriz de incidencia es de rango n y da t≥q+1. Las rectas por p que encuentran L son exactamente q+1 y son distintas. Las demás evitan L. Al restringir al núcleo Q, estas rectas y las ajenas a p dan los tres tamaños q−1,q,q+1 y los conteos X,Y,Z de la nota. Para q=2 los tamaños uno se descartan correctamente de las rectas de Q.

La cabeza tiene masa fija q−1. La diferencia δ es el menor corte de B_p no inferior a s, menos s. Un reinicio a q−1 fusiona la cabeza y no introduce un corte nuevo; el siguiente valor q−2 usa como testigo el extremo anterior q−1. Los descensos de una unidad y las conservaciones también respetan la ventana. Las otras piezas comienzan siempre en posiciones fijas: un bloque completo termina de vivir al finalizar un período y luego queda la cola sin cortes interiores. Los bordes que desaparecen dejan de ser propios. Así no se pide un testigo inexistente en el último bloque.

Los períodos se cuentan con duraciones q,2q,…,(t−3)q. El número total es R. Un descenso completo usa q−1 cortes y deja un piso fusionado; una repetición ocupa ese piso restante. Un prefijo de descenso seguido de fusiones no introduce cortes adicionales. En el reinicio de un período, el extremo de masa q del bloque anterior cubre el nuevo corte q−1. Estas observaciones valen también para el período especial de D impar.

En el caso proyectivo, cambiar una repetición extrema por una interior agrega las dos partes complementarias y quita una de cada extremo. El tamaño medio de q par se cuenta dos veces; por eso usa la mitad de repeticiones. En el caso general, la identidad `(q−1)D/2+1=qR−X+1` fija exactamente el número de pisos abiertos y deja X−1 pisos fusionados. Si D≥2R, las repeticiones suman R−X+1; los emparejamientos complementarios requieren enteros porque D es par cuando q es par. Si D<2R, los esquemas par e impar emplean a lo sumo R períodos y dan las multiplicidades indicadas. Para q=2 sólo se cuentan los pisos abiertos y fusionados, sin tamaños interiores que emparejar.

En cada piso queda una masa positiva después de la cabeza: es K−(q−1) en el último. Por tanto hay al menos dos partes y las ventanas dan pureza. El conteo de partes se refiere a todas las rectas de Q, incluidas las de tamaño q−1, y resta la recta final cuando corresponde.

Tras dilatar, el desplazamiento en x por el peso de p agranda exactamente el primer bloque de B_L. La franja baja cabe porque la primera clase de B_p pesa (q−1)w. Al reinsertar L, su clase residual se coloca primero y su masa aumenta en cada paso, mientras la composición exterior queda fija. Esto preserva las inclusiones necesarias y usa las masas de las contracciones originales. No requiere que los pesos de L o de p sean mayores que w.

## Geometrías controladas

Se construyeron coordenadas y rectas completas sobre F₂,F₃,F₄,F₅, con F₄ implementado mediante `x²+x+1`. Se comprobó que cada pareja estuviera en una única recta. Los siete planos siguientes se ensayaron con w=1 y w=2:

* PG(2,2), PG(2,3), PG(2,4), PG(2,5).
* AG(2,3), AG(2,4), AG(2,5).

Los pesos de L siguen la sucesión 1,3,2,1,3,2 hasta completar la recta. El peso de p es 2 con w=1 y 1 con w=2. Así hay pesos excepcionales a ambos lados del peso común, incluidos a_p<w y puntos de L de peso menor que w.

Para cubrir las dos ramas D<2R se agregaron dos sistemas de Steiner: las rectas de AG(3,4) y PG(3,4), consideradas como **matroides truncados a rango tres**. No se atribuye rango tres a los espacios originales de dimensión tres. Sus rectas siguen formando espacios lineales válidos. Se usó w=1 en ambos:

| Sistema de rectas | n | q | t | R | D | Rama |
|---|---:|---:|---:|---:|---:|---|
| AG(3,4) truncado | 64 | 3 | 21 | 171 | 275 | D<2R impar |
| PG(3,4) truncado | 85 | 4 | 21 | 171 | 296 | D<2R par |

Los planos cubren además d=0, q=2 y la rama D≥2R. En particular PG(2,4) y PG(2,5) prueban repeticiones interiores, incluida la de tamaños medios complementarios iguales.

## Arquitectura del controlador

El [programa](control_steiner_recta.py) vuelve a calcular q,t,b,X,D,R y fabrica las secuencias de cortes de cada período. Asigna los períodos a bloques con las duraciones indicadas. Para cada piso construye la cabeza, los bloques completos y la cola. Exige masa W−s y al menos dos partes.

Antes de calcular H, comprueba directamente las multiplicidades de partes: para cada μ≥2 cuenta las partes de tamaño μ en todos los pisos y las compara con las rectas originales de Q de longitud mayor que μ, descontando la final cuando K>μ. Después enumera las cajas y exige inclusión literal entre pisos. Verifica cierre, pureza y ambas proyecciones por conjuntos de monomios.

No importa constructores históricos de pilas ni pegados. Sólo reutiliza de [control_ideales.py](control_ideales.py) los controles de incidencias y monomios y el cálculo de H por rectas. Esa dependencia tiene huella registrada.

Para w=1 y w=2 se dilatan G y B_p y se comprueban sus histogramas frente a Q y la contracción por p. Se agrega p por una franja en x, se verifica el ideal completo y se comprueba su proyección en la pared de L. Finalmente se reinserta cada punto de L por el eje z. En cada una de las 69 inserciones se comprueban inclusión, cierre, pureza y H de la restricción ponderada correspondiente.

El cálculo de H es independiente del conteo de partes y del pegado: usa las rectas de la geometría original, cuenta subconjuntos de clones que generan rango tres y transforma ese conteo en h. Para la pared de rango dos usa las clases originales de la contracción. Las comparaciones son grado a grado.

## Reproducción y huellas

El [resumen](resumen_steiner_recta.json) contiene las estadísticas, parámetros de cada caso y huellas de nota, código, dependencia y registro completo. Este último está en `$W/h-salto/control_final_steiner_recta.json` y conserva pisos y programas periódicos. Las [huellas](huellas_steiner_recta.txt) controlan el paquete.

Con R, W y COLA definidos fuera del repositorio:

```sh
cd "$R"
python3 "$COLA" --gb 1 --nombre ternas -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B avances-2026-12-07/h-salto/control_steiner_recta.py --salida "$W/h-salto/control_final_steiner_recta.json" --tope-total 90 > "$W/h-salto/control_final_steiner_recta.log" 2>&1
```

Un único núcleo, límite de 90 segundos y checkpoint atómico por ideal. No se hizo un barrido intensivo. No se editaron las notas originales ni se hicieron commits o pushes.
