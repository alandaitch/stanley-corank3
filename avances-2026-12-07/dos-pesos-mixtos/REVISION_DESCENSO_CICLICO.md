# Revisión independiente del descenso cíclico

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé el argumento de [Descenso cíclico](DESCENSO_CICLICO.md).
Preparé el control propio antes de leer el programa y el registro del autor.

**Signos a mano.**
Sea $b$ un exponente ausente con $|b|<n$.
Cuente las sustracciones de una, dos y tres coordenadas distintas que todavía quedan ausentes.
Denote los conteos respectivos por $v,e,t$.
Ignore las sustracciones con alguna coordenada negativa.
Entonces $g(b)=1-v+e-t$.
Tenemos $e\le\binom v2$ porque cada sustracción doble exige ambos vecinos ausentes.
Para $1\le v\le2$ resulta $g(b)\le0$.
Para $v=3$ solo puede ser positivo si $e=3$ y $t=0$.
En ese caso $b-(1,1,1)$ sería maximal de grado menor que $n-3$.
Queda $v=0$, precisamente un ausente mínimo.

Para $b=p-\lambda_i(p)e_i$ faltan los dos vecinos en las otras coordenadas.
La sustracción simultánea de ambas sí pertenece al ideal.
Si $v=2$, queda $e=0$.
Si $v=3$, tome un sitio que alcanza el máximo en la duración.
Ese sitio cubre otra sustracción doble, luego $e\le1$.
En ambos casos $g(b)<0$.

La desigualdad debe ser estricta sin exigir $g(b)=-1$.
Por ejemplo, tome todas las permutaciones de $(2,1,1)$.
Tres duraciones señalan $b=(1,1,1)$, donde $g(b)=-2$.
La nota distingue estas multiplicidades.

**Duraciones y ciclos.**
En un lado útil, las diferencias internas consecutivas son duraciones.
Los extremos restantes dan otras dos duraciones.
En efecto, cada extremo tiene respaldo del lado vecino si existe.
Si no existe, se usa la coordenada cero.
En total se obtienen al menos dos sumandos positivos de la masa.
La menor duración fuera del conjunto aditivo no admite esa descomposición.
Su coeficiente negativo requiere compensación en el grado agregado.
Todo ausente mínimo de esa masa debe entonces presentar el ciclo estricto.

**Perturbación.**
Con $q=2^s$ y $D=8nq$, toda representación de la masa elevada usa hasta $n$ términos.
Los residuos suman menos de $nq$.
Para $t$ términos, las potencias de dos suman $(t-s+1)q-1$.
Necesitamos $t\ge s$.
La combinación de potencias iguales hasta $q/2$ deja como mínimo $2t-s$ términos.
Esto obliga $t=s$ y cada punto aparece una vez.
Por tanto las coordenadas de cada sitio elevado dividen los puntos en tres bloques.
Las sumas de hasta tres mínimos tienen residuos menores que $3nq<D$.
Así, la parte entera conmuta con las sumas requeridas por inclusión y exclusión.

Sugerí evitar una referencia a coprimalidad.
Con pesos $(1,3,1)$ se obtiene $D=320$.
Los pesos elevados $(327,966,324)$ son múltiplos de tres.
La prueba no requiere coprimalidad.

## Ejemplos

**Seis puntos dobles.**
Los máximos proyectados son $(3,6),(5,5),(6,3)$.
Las secciones de mínimo cero y uno dan los dos polinomios planos indicados.
Después de restar dos a cada coordenada, queda un cubo de lado dos.
Cada eje agrega los exponentes dos y tres.
Así se recupera la última contribución $t^6([2]^3+3t^2[2])$.
La serie total es $(1,3,6,10,15,21,25,27,21,7)$.
Los seis ausentes mínimos cíclicos son las permutaciones de $(2,3,4)$.
Hay seis duraciones impares, todas de valor tres.

**Ejemplo del descenso por dilatación.**
También comprobé el [ejemplo previo](../../continuacion-ponderada/geometry/DESCENSO.md) de quince sitios.
Los pesos son $(4,2,2,2,2,2,2)$.
Tiene ocho ausentes mínimos cíclicos de masa tres.
En particular, para $b=(2,3,8)$ los lados son unitarios.
Contienen respectivamente $(2,5,9),(3,3,10),(4,4,8)$.
Cada una de las tres diferencias cíclicas de máximos vale $-1$.
Hay nueve duraciones de valor tres y dos de valor cinco.
Ninguna de esas once duraciones se expresa mediante los pesos.

## Control independiente

Use [recorrido.py](revision_descenso_ciclico/recorrido.py) con Python 3.10 o posterior y aserciones activas.
Vea el [registro](revision_descenso_ciclico/registro.txt).

- Para $3\le n\le7$, recorrí los 33861 conjuntos no vacíos de sitios.
  Calculé $g$ por diferencias de indicadores de ausencia.
  Incluí cada multigrado de suma menor que $n$.
  Verifiqué 753255 duraciones, 354367 ausentes mínimos sin ciclo y 1776 con ciclo.
  Para cada ausente sin ciclo comprobé la generación aditiva por duraciones menores.
  Tomé el conjunto aditivo generado por las masas con coeficiente agregado negativo.
  No hubo duraciones fuera de ese conjunto en este intervalo.
- Para los dos ejemplos ponderados comparé el numerador directo con el de las rectas.
  Probé las duraciones contra las sumas de los pesos.
- Para $3\le s\le8$ probé todas las multiplicidades con hasta $2s-2$ términos.
  Son 379698 vectores.
  La suma de residuos buscada es $(s-1)q+1$.
  Cada residuo mide al menos $q/2$, así que no caben más términos.
- Para las simplificaciones uniformes tomé $3\le s\le6$ y $s\le n\le8$.
  Probé las 210 listas ordenadas de pesos positivos.
  Usé los sitios de tres bloques consecutivos.
  Verifiqué la ausencia de ciclos y el descenso del numerador por inclusión y exclusión.

## Segunda vuelta

Comprobé la corrección del título sobre los pesos arbitrarios.
Revisé los cálculos explícitos del §5 y el certificado alternativo por dilatación.
Leí el [programa del autor](control_descenso_ciclico.py) tras finalizar el control propio.
Repetí la ejecución y comparé su salida con [el registro](descenso_ciclico.log).
Coincidieron línea por línea.
La segunda vuelta no detectó errores.
